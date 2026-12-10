"""Split one photo into a layer per light, from "this light turned off" edits of the same photo.

    python3 decompose.py config.json <images_dir> <out_dir>

Needs Python 3.10+, numpy, opencv-python-headless, scikit-image:
    pip install numpy opencv-python-headless scikit-image

Reads config.json (see example/config.json): the photo, one "off" edit per light, an optional all-off edit, a
depth map (white = near) and a normal map. Writes to out_dir: P.png (the photo), L_<name>.png per light,
L_spill.png, albedo.png, depth.png, normal.png and meta.json for relight.html. Layers are stored with a 1/2.2
curve and a per-layer scale, so P + sum(L) rebuilds the photo; the script prints the worst 8-bit error.
"""
import json
import sys
from pathlib import Path

try:
    import numpy as np
    import cv2
    from skimage.registration import phase_cross_correlation
    from skimage.measure import label
except ImportError as e:
    sys.exit(f"Missing dependency ({e.name}). Run: pip install numpy opencv-python-headless scikit-image")

if len(sys.argv) != 4:
    sys.exit(__doc__)
cfg = json.loads(Path(sys.argv[1]).read_text())
SRC, OUT = Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
W, H = cfg.get("out_size", [1080, 1920])
LIGHTS = cfg["lights"]


def load(name):
    p = SRC / name
    im = cv2.imread(str(p), cv2.IMREAD_COLOR)
    if im is None:
        sys.exit(f"Cannot read {p}")
    return im[:, :, ::-1].astype(np.float32) / 255


def lin(s):
    return np.where(s <= 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)


def srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - 0.055)


def lum(x):
    return x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722


def align(ref_l, im):
    """Sub-pixel shift with phase correlation on log luminance (upsample 50)."""
    shift, _, _ = phase_cross_correlation(np.log(ref_l + 1e-3), np.log(lum(im) + 1e-3), upsample_factor=50)
    M = np.float32([[1, 0, shift[1]], [0, 1, shift[0]]])
    return cv2.warpAffine(im, M, (im.shape[1], im.shape[0]), borderMode=cv2.BORDER_REFLECT), shift


P = lin(load(cfg["photo"]))
Pl = lum(P)
layers, report = {}, {}
for li in LIGHTS:
    n = li["name"]
    off = lin(load(li["off"]))
    if off.shape != P.shape:
        off = cv2.resize(off, (P.shape[1], P.shape[0]), interpolation=cv2.INTER_AREA)
    off, shift = align(Pl, off)
    # Image models change overall exposure on every edit: match it with the median ratio where the light is absent.
    gain = 1.0
    for _ in range(3):
        d = Pl - lum(off) * gain
        m = (np.abs(d) < np.percentile(np.abs(d), 60)) & (Pl > 0.003) & (lum(off) > 0.003)
        gain = float(np.median(Pl[m] / lum(off)[m]))
    L = np.clip(P - off * gain, 0, None)
    # Redrawn fine detail leaves weak, scattered differences. Keep only connected regions of high local energy.
    Ll = lum(L)
    loc = cv2.GaussianBlur(Ll, (0, 0), 10)
    m = np.clip((loc / (float(np.median(loc)) + 1e-5) - 4.0) / 6.0, 0, 1)
    lab = label(m > 0.05, connectivity=2)
    E = np.bincount(lab.ravel(), weights=(Ll * m).ravel())
    keep = np.zeros_like(E, bool)
    keep[1:] = E[1:] / (E[1:].sum() + 1e-9) > 0.02
    L = L * cv2.GaussianBlur(keep[lab].astype(np.float32) * m, (0, 0), 6)[..., None]
    layers[n] = L
    report[n] = dict(shift=[round(float(s), 3) for s in shift], exposure_gain=round(gain, 4))
    print(n, report[n])

# The layers together may not exceed the photo.
S = sum(layers.values())
scale = np.minimum(1.0, P / np.maximum(S, 1e-6))
for n in layers:
    layers[n] *= scale
base = np.clip(P - sum(layers.values()), 0, None)

# Optional all-off edit: light left in base above it becomes a shared "spill" layer.
if cfg.get("all_off"):
    A, _ = align(Pl, lin(load(cfg["all_off"])))
    dep0 = cv2.imread(str(SRC / cfg["depth"]), cv2.IMREAD_GRAYSCALE)
    sky = dep0 < 6 if dep0 is not None else np.ones_like(Pl, bool)
    if sky.sum() < 100:
        sky = Pl < np.percentile(Pl, 20)
    A = A * float(np.median(lum(base)[sky] / np.maximum(lum(A)[sky], 1e-4)))
    spill = np.minimum(cv2.GaussianBlur(np.clip(base - A, 0, None), (0, 0), 1.0), base)
else:
    spill = np.zeros_like(base)
base = base - spill

# Lamp cores often stay lit in every "off" edit. Move bright pixels near each lamp from base into its layer.
Hh, Ww = Pl.shape
yy, xx = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
bl = lum(base)
floor = float(cfg.get("core_floor", 0.012))
for li in LIGHTS:
    u, v = li["pos"]  # fraction of width, fraction of height from the top
    rad = np.clip(1 - np.hypot(xx - u * Ww, yy - v * Hh) / (li.get("core_radius", 0.045) * Ww), 0, 1) ** 0.5
    core = np.clip((bl - floor) / np.maximum(bl, 1e-5), 0, 1) * rad
    mv = base * core[..., None]
    layers[li["name"]] += mv
    base = base - mv

rec = base + spill + sum(layers.values())
err = float(np.abs(srgb(rec) - srgb(P)).max() * 255)
print(f"rebuild check: worst error {err:.4f} / 255 (all lights at 1 must give back the photo)")


def rs(x):
    return cv2.resize(x, (W, H), interpolation=cv2.INTER_AREA)


def save(name, x, maxv):
    enc = np.clip(x / maxv, 0, 1) ** (1 / 2.2)
    cv2.imwrite(str(OUT / f"{name}.png"), (enc[:, :, ::-1] * 255 + 0.5).astype(np.uint8))


meta = {"W": W, "H": H, "rebuild_error_255": err, "max_depth_m": cfg.get("max_depth_m", 40), "lights": []}
save("P", rs(P), 1.0)
for li in LIGHTS:
    L = rs(layers[li["name"]])
    mx = float(max(L.max(), 1e-4))
    save("L_" + li["name"], L, mx)
    meta["lights"].append(dict(li, scale=mx, **report[li["name"]]))
sp = rs(spill)
meta["spill_scale"] = float(max(sp.max(), 1e-4))
save("L_spill", sp, meta["spill_scale"])

dep = cv2.imread(str(SRC / cfg["depth"]), cv2.IMREAD_GRAYSCALE)
if dep is None:
    sys.exit(f"Cannot read depth map {cfg['depth']}")
dep = cv2.bilateralFilter(dep.astype(np.float32) / 255, 9, 0.05, 5)
cv2.imwrite(str(OUT / "depth.png"), (rs(dep) * 255).astype(np.uint8))  # white = near, as the image model drew it
nrm = cv2.imread(str(SRC / cfg["normal"]))
if nrm is None:
    sys.exit(f"Cannot read normal map {cfg['normal']}")
cv2.imwrite(str(OUT / "normal.png"), rs(cv2.GaussianBlur(nrm, (0, 0), 1.5)))
illum = cv2.GaussianBlur(lum(P), (0, 0), 25)[..., None]
save("albedo", rs(np.clip(P / (illum + 0.01) * 0.25, 0, 1)), 1.0)
(OUT / "meta.json").write_text(json.dumps(meta, indent=1))

tiles = [srgb(rs(P))] + [srgb(rs(layers[li["name"]]) * 3) for li in LIGHTS] + [srgb(rs(spill) * 3), srgb(rs(base) * 2)]
sheet = np.concatenate([cv2.resize(t, (W // 4, H // 4)) for t in tiles], 1)
cv2.imwrite(str(OUT / "layers-sheet.jpg"), (sheet[:, :, ::-1] * 255).astype(np.uint8))
print("wrote", OUT)

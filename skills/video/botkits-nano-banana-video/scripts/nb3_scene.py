#!/usr/bin/env python3
"""Animate one Nano Banana 3 scene in 2.5D: a depth map, a clean background and transparent object layers become a
vertical video with a moving camera and moving pieces. No video model: every frame is the same photo, re-projected.

    python3 nb3_scene.py scene.json --layers <dir> --out picture.mp4 [--times voice-times.json] [--stills 1,8.5,14]

<dir> holds, all the same size and pixel-aligned (bg + layers must rebuild the original photo):
    depth.jpg      depth map of the photo, white = near
    bg.jpg         the photo with every object layer removed and the hidden parts filled in
    <name>.png     one RGBA layer per object, listed in scene.json "layers" (drawn in that order, back to front),
                   plus any sprite source named by "sprites"[].from (cut into small pieces, not drawn whole)

scene.json (see ../example/scene.json and ../references/motions.md):
    size, fps, duration, layers, pivot, parallax_px, camera (keys), moves, sprites, end, hud
--times: voice-times.json ({"lines": [{"text", "start", "end"}]}) for burned-in captions; leave it out for none.
Needs numpy, opencv-python-headless, Pillow, ffmpeg. Runs on a CPU (about 0.35 s a 1080x1920 frame).
"""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WHITE, INK, ACCENT, LOSE = (255, 255, 255, 255), (20, 20, 22, 255), (255, 210, 63, 255), (235, 92, 78, 255)
FONTS = ["/System/Library/Fonts/Supplemental/Arial Black.ttf", "/Library/Fonts/Arial Black.ttf",
         "/usr/share/fonts/opentype/inter/Inter-Black.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


# ---------------------------------------------------------------- helpers
def font(size, _c={}):
    if size not in _c:
        _c[size] = next((ImageFont.truetype(f, int(size)) for f in FONTS if Path(f).exists()),
                        ImageFont.load_default())
    return _c[size]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smooth(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out_back(t, k=1.70158):
    t = clamp(t) - 1
    return 1 + (k + 1) * t ** 3 + k * t ** 2


def over(dst, rgba):
    a = rgba[..., 3:4] / 255.0
    dst[:] = dst * (1 - a) + rgba[..., :3] * a


# ---------------------------------------------------------------- scene
class Scene:
    def __init__(self, spec, d):
        d = Path(d)
        self.spec = spec
        self.bg = cv2.cvtColor(cv2.imread(str(d / "bg.jpg")), cv2.COLOR_BGR2RGB).astype(np.float32)
        self.sh, self.sw = self.bg.shape[:2]
        depth = cv2.resize(cv2.imread(str(d / "depth.jpg"), cv2.IMREAD_GRAYSCALE), (self.sw, self.sh))
        self.layers, union = {}, np.zeros((self.sh, self.sw), np.uint8)
        extra = [sp["from"] for sp in spec.get("sprites", []) if sp["from"] not in spec["layers"]]
        for name in list(spec["layers"]) + sorted(set(extra)):
            rgba = np.asarray(Image.open(d / f"{name}.png").convert("RGBA").resize((self.sw, self.sh)))
            rgba = rgba.astype(np.float32)
            a = rgba[..., 3] > 128
            if not a.any():
                sys.exit(f"layer {name} is empty")
            if name in spec["layers"]:
                union |= a.astype(np.uint8)
            ys, xs = np.where(a)
            self.layers[name] = {"rgba": rgba, "z": float(depth[a].mean()) / 255,
                                 "c": (float(xs.mean()), float(ys.mean())),
                                 "box": (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))}
        # depth of the background where objects were: fill from the surface around them
        hole = cv2.dilate(union * 255, np.ones((25, 25), np.uint8))
        k = 4
        small = cv2.inpaint(cv2.resize(depth, (self.sw // k, self.sh // k)),
                            cv2.resize(hole, (self.sw // k, self.sh // k)), 9, cv2.INPAINT_TELEA)
        filled = cv2.resize(small, (self.sw, self.sh))
        self.bgz = cv2.GaussianBlur(np.where(hole > 0, filled, depth).astype(np.float32) / 255, (0, 0), 3)
        self.sprites = {}
        for sp in spec.get("sprites", []):
            if sp["from"] not in self.sprites:
                self.sprites[sp["from"]] = cut_sprites(self.layers[sp["from"]]["rgba"])

    def anchor(self, name, where):
        L = self.layers[name]
        x0, y0, x1, y1 = L["box"]
        return {"center": ((x0 + x1) / 2, (y0 + y1) / 2), "top": ((x0 + x1) / 2, y0)}.get(where, ((x0 + x1) / 2, y1))


def cut_sprites(rgba, n=6):
    a = (rgba[..., 3] > 100).astype(np.uint8)
    count, _, stats, _ = cv2.connectedComponentsWithStats(a)
    order = sorted(range(1, count), key=lambda i: -stats[i, cv2.CC_STAT_AREA])[:n]
    out = []
    for i in order:
        x, y, w, h = stats[i, :4]
        if w * h < 64:
            continue
        p = 6
        out.append(Image.fromarray(rgba[max(0, y - p):y + h + p, max(0, x - p):x + w + p].astype(np.uint8)))
    return out


# ---------------------------------------------------------------- camera
def cam_at(keys, t):
    if t <= keys[0]["t"]:
        return dict(keys[0])
    for a, b in zip(keys, keys[1:]):
        if a["t"] <= t <= b["t"]:
            u = smooth((t - a["t"]) / max(1e-6, b["t"] - a["t"]))
            if b.get("cut"):
                u = 1.0
            return {k: a[k] + (b[k] - a[k]) * u for k in ("cx", "cy", "zoom", "par", "focus")}
    return dict(keys[-1])


def view(scene, cam, W, H):
    s = (W / scene.sw) * cam["zoom"]
    vw, vh = W / s, H / s
    cx = clamp(cam["cx"] * scene.sw, vw / 2, scene.sw - vw / 2)
    cy = clamp(cam["cy"] * scene.sh, vh / 2, scene.sh - vh / 2)
    return s, cx, cy


# ---------------------------------------------------------------- moves (references/motions.md)
def move_state(m, t):
    """Delta for one move at time t: sx, sy, dx, dy (source px), rot (deg), alpha, bright."""
    t0, dur, a = m["t"], m.get("dur", 0.6), m.get("amount", None)
    u = (t - t0) / dur
    kind = m["move"]
    st = dict(sx=1.0, sy=1.0, dx=0.0, dy=0.0, rot=0.0, alpha=1.0, bright=1.0)
    before, during, after = t < t0, 0 <= u < 1, u >= 1
    e = smooth(u)
    if kind == "pulse":                      # quick grow and back
        if during:
            p = math.sin(u * math.pi) * (a or 0.06)
            st["sx"] = st["sy"] = 1 + p
    elif kind == "bounce":                   # squash and stretch, settles
        if during:
            p = math.sin(u * math.pi * 3) * (1 - u) * (a or 0.10)
            st["sx"], st["sy"] = 1 - p * 0.6, 1 + p
    elif kind == "jump":                     # hop up and land with a squash
        if during:
            h = a or 120
            st["dy"] = -h * 4 * u * (1 - u)
            sq = (max(0, 0.15 - u) + max(0, u - 0.85)) / 0.15 * 0.08
            st["sx"], st["sy"] = 1 + sq, 1 - sq
    elif kind == "sag":                      # deflate and stay down (the loser)
        p = (a or 0.05) * (e if not before else 0)
        st["sx"], st["sy"] = 1 + p * 0.3, 1 - p
    elif kind == "grow":                     # zoom the piece and hold (the winner)
        st["sx"] = st["sy"] = 1 + (a or 0.12) * (e if not before else 0)
    elif kind == "shrink":
        st["sx"] = st["sy"] = 1 - (a or 0.12) * (e if not before else 0)
    elif kind == "drift":                    # slow slide and hold, amount = [dx, dy] source px
        dx, dy = a or [40, 0]
        st["dx"], st["dy"] = dx * (e if not before else 0), dy * (e if not before else 0)
    elif kind == "float":                    # idle bob while it runs
        if during:
            st["dy"] = (a or 10) * math.sin((t - t0) * 2 * math.pi / m.get("period", 2.0))
    elif kind == "wobble":                   # rock side to side, settles
        if during:
            st["rot"] = (a or 6) * math.sin(u * math.pi * 6) * (1 - u)
    elif kind == "shake":                    # a fast "no"
        if during:
            st["dx"] = (a or 18) * math.sin(u * math.pi * 14) * (1 - u)
    elif kind == "spin":                     # whole turns
        if during:
            st["rot"] = 360 * (a or 1) * smooth(u)
    elif kind == "tilt":                     # lean and hold
        st["rot"] = (a or 8) * (e if not before else 0)
    elif kind == "pop_in":                   # appears from nothing
        if before:
            st["alpha"] = 0
        else:
            k = ease_out_back(u)
            st["sx"] = st["sy"] = max(0.01, k)
            st["alpha"] = clamp(u * 4)
    elif kind == "pop_out":
        if after:
            st["alpha"] = 0
        elif during:
            st["sx"] = st["sy"] = max(0.01, 1 - smooth(u))
    elif kind == "slide_in":                 # amount = [dx, dy] start offset in source px
        dx, dy = a or [-600, 0]
        if before:
            st["alpha"] = 0
        k = 1 - ease_out_back(u) if not before else 1
        st["dx"], st["dy"] = dx * k, dy * k
    elif kind == "dim":                      # darken and hold
        st["bright"] = 1 - (a or 0.45) * (e if not before else 0)
    elif kind == "flash":                    # brighten once
        if during:
            st["bright"] = 1 + (a or 0.35) * math.sin(u * math.pi)
    else:
        sys.exit(f"unknown move {kind}")
    return st


def layer_state(spec, name, t):
    acc = dict(sx=1.0, sy=1.0, dx=0.0, dy=0.0, rot=0.0, alpha=1.0, bright=1.0, anchor="bottom")
    for m in spec.get("moves", []):
        if m["layer"] != name:
            continue
        s = move_state(m, t)
        acc["sx"] *= s["sx"]
        acc["sy"] *= s["sy"]
        acc["dx"] += s["dx"]
        acc["dy"] += s["dy"]
        acc["rot"] += s["rot"]
        acc["alpha"] *= s["alpha"]
        acc["bright"] *= s["bright"]
        if "anchor" in m:
            acc["anchor"] = m["anchor"]
    return acc


# ---------------------------------------------------------------- render
def render_scene(scene, t, W, H):
    spec = scene.spec
    cam = cam_at(spec["camera"], t)
    s, cx, cy = view(scene, cam, W, H)
    gx, gy = np.meshgrid((np.arange(W, dtype=np.float32) - W / 2) / s + cx,
                         (np.arange(H, dtype=np.float32) - H / 2) / s + cy)
    pivot, par = spec.get("pivot", 0.75), cam["par"] * spec.get("parallax_px", 70)
    z = cv2.remap(scene.bgz, gx, gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    frame = cv2.remap(scene.bg, gx - 2 * par * (z - pivot), gy - 0.25 * par * (z - pivot), cv2.INTER_LINEAR,
                      borderMode=cv2.BORDER_REFLECT)
    zmap = z
    for name in spec["layers"]:
        L = scene.layers[name]
        st = layer_state(spec, name, t)
        if st["alpha"] <= 0:
            continue
        ax, ay = scene.anchor(name, st["anchor"])
        px = gx + 2 * par * (L["z"] - pivot) - ax - st["dx"]
        py = gy + 0.25 * par * (L["z"] - pivot) - ay - st["dy"]
        r = math.radians(-st["rot"])
        c, si = math.cos(r), math.sin(r)
        lx = (c * px - si * py) / st["sx"] + ax
        ly = (si * px + c * py) / st["sy"] + ay
        rgba = cv2.remap(L["rgba"], lx, ly, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        if st["bright"] != 1:
            rgba[..., :3] *= st["bright"]
        if st["alpha"] < 1:
            rgba[..., 3] *= st["alpha"]
        over(frame, rgba)
        zmap = np.where(rgba[..., 3] > 128, L["z"], zmap)
    draw_sprites(scene, t, frame, s, cx, cy, par, pivot, W, H)
    d = np.clip(np.abs(zmap - cam["focus"]) * spec.get("dof", 4.0), 0, 1)[..., None]
    b1, b2 = cv2.GaussianBlur(frame, (0, 0), 3.5), cv2.GaussianBlur(frame, (0, 0), 9)
    w1, w2 = np.clip(d * 2, 0, 1), np.clip(d * 2 - 1, 0, 1)
    return frame * (1 - w1) + b1 * (w1 - w2) + b2 * w2


def draw_sprites(scene, t, frame, s, cx, cy, par, pivot, W, H):
    """Pieces cut from a layer that jump out of another layer and fall back (popcorn, crumbs, berries)."""
    for i, p in enumerate(scene.spec.get("sprites", [])):
        dur = p.get("dur", 1.0)
        u = (t - p["t"]) / dur
        if not 0 <= u < 1:
            continue
        pool = scene.sprites[p["from"]]
        if not pool:
            continue
        A = scene.layers[p["at"]]
        x0, y0 = A["c"][0] + p.get("x", 0), A["box"][1] + p.get("y", 60)
        x = x0 + p.get("dx", 0) * u
        y = y0 - p.get("h", 400) * 4 * u * (1 - u) + p.get("land", 40) * u
        spr = pool[p.get("sprite", i) % len(pool)]
        k = s * (1 + 0.25 * math.sin(u * math.pi))
        im = spr.resize((max(2, int(spr.width * k)), max(2, int(spr.height * k))), Image.LANCZOS)
        im = im.rotate(p.get("dx", 0) * u * 1.2, expand=True, resample=Image.BICUBIC)
        if u > 0.85:
            im.putalpha(im.getchannel("A").point(lambda v, f=(1 - u) / 0.15: int(v * f)))
        sx = (x - 2 * par * (A["z"] - pivot) - cx) * s + W / 2
        sy = (y - 0.25 * par * (A["z"] - pivot) - cy) * s + H / 2
        arr = np.asarray(im).astype(np.float32)
        X0, Y0 = int(sx - arr.shape[1] / 2), int(sy - arr.shape[0] / 2)
        xa, ya, xb, yb = max(0, X0), max(0, Y0), min(W, X0 + arr.shape[1]), min(H, Y0 + arr.shape[0])
        if xa < xb and ya < yb:
            over(frame[ya:yb, xa:xb], arr[ya - Y0:yb - Y0, xa - X0:xb - X0])


def vignette(W, H):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.75)) ** 2)
    return np.clip(1.08 - 0.35 * r ** 2, 0.6, 1.0)[..., None]


def end_still(e, t, W, H, _c={}):
    if "img" not in _c:
        im = Image.open(e["image"]).convert("RGB")
        sc = max(W / im.width, H / im.height)
        im = im.resize((math.ceil(im.width * sc), math.ceil(im.height * sc)), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2
        _c["img"] = im.crop((x, y, x + W, y + H))
    u = smooth((t - e["from"]) / (e["to"] - e["from"]))
    z = e.get("push", [1.25, 1.0])[0] + (e.get("push", [1.25, 1.0])[1] - e.get("push", [1.25, 1.0])[0]) * u
    w, h = int(W / z), int(H / z)
    fr = np.asarray(_c["img"].crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h))
                    .resize((W, H)), dtype=np.float32)
    flash = 1 - clamp((t - e["from"]) / 0.25)
    return fr * (1 - flash * 0.8) + 255 * flash * 0.8


# ---------------------------------------------------------------- HUD: versus bars, slams, captions
def text_layer(text, size, accent=None):
    f = font(size)
    box = f.getbbox(text, stroke_width=8)
    im = Image.new("RGBA", (box[2] - box[0] + 20, box[3] - box[1] + 20), (0, 0, 0, 0))
    d, x = ImageDraw.Draw(im), 10 - box[0]
    parts = [(text, WHITE)]
    if accent and accent in text:
        i = text.index(accent)
        parts = [(text[:i], WHITE), (accent, ACCENT), (text[i + len(accent):], WHITE)]
    for chunk, col in parts:
        d.text((x, 10 - box[1]), chunk, font=f, fill=col, stroke_width=8, stroke_fill=INK)
        x += f.getlength(chunk)
    return im


def draw_bars(frame, b, t, W):
    if not b or not b["show"][0] <= t < b["show"][1]:
        return
    right = int(W * 0.88)
    d = ImageDraw.Draw(frame)
    d.rounded_rectangle((36, 28, right - 20, 92 + 60 * len(b["rows"])), 22, fill=(16, 16, 18, 200))
    d.text((60, 40), b["title"], font=font(30), fill=(220, 220, 220, 255))
    x0, x1 = 300, right - 50
    for i, row in enumerate(b["rows"]):
        if t < row.get("from", 0):
            continue
        y = 88 + i * 60
        d.text((60, y + 7), row["label"], font=font(30), fill=WHITE)
        d.rounded_rectangle((x0, y, x1, y + 46), 10, fill=(60, 60, 64, 255))
        u = smooth((t - row["fill"][0]) / (row["fill"][1] - row["fill"][0]))
        if u <= 0:
            continue
        col = (200, 200, 200, 255) if row.get("neutral") else ACCENT
        if "lose" in row and t >= row["lose"]:
            col = LOSE
        if "win" in row and t >= row["win"] and int((t - row["win"]) * 6) % 2 == 0 and t - row["win"] < 1.0:
            col = WHITE
        xe = x0 + max(90, (x1 - x0) * row["value"] * u / b["max"])
        d.rounded_rectangle((x0, y, xe, y + 46), 10, fill=col)
        label = f"{round(row['value'] * u)}{b.get('unit', '')}"
        d.text((xe - font(34).getlength(label) - 12, y + 4), label, font=font(34), fill=INK)


def draw_slams(frame, slams, t, W, H):
    for s in slams or []:
        if not s["from"] <= t < s["to"]:
            continue
        age, left = t - s["from"], s["to"] - t
        scale, alpha = 0.4 + 0.6 * ease_out_back(age / 0.28), clamp(left / 0.15)
        layer = text_layer(s["text"], 60 if s.get("small") else 92, s.get("accent"))
        if layer.width > W - 80:
            k = (W - 80) / layer.width
            layer = layer.resize((int(layer.width * k), int(layer.height * k)), Image.LANCZOS)
        layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.LANCZOS)
        if alpha < 1:
            layer.putalpha(layer.getchannel("A").point(lambda a: int(a * alpha)))
        cx, cy = W // 2, int(H * s["y"])
        frame.alpha_composite(layer, (cx - layer.width // 2, cy - layer.height // 2))
        if s.get("ring"):
            u, d, r, ry = clamp(age / (s["to"] - s["from"])), ImageDraw.Draw(frame), 70, cy + 120
            d.ellipse((cx - r, ry - r, cx + r, ry + r), outline=(255, 255, 255, 120), width=10)
            d.arc((cx - r, ry - r, cx + r, ry + r), -90, -90 + 360 * (1 - u), fill=ACCENT, width=10)
            n = str(max(1, 3 - int(u * 3)))
            d.text((cx - font(64).getlength(n) / 2, ry - 40), n, font=font(64), fill=WHITE, stroke_width=5,
                   stroke_fill=INK)


def draw_caption(frame, times, t, y0, W):
    right = int(W * 0.88)
    for line in times or []:
        if line["start"] - 0.05 <= t < line["end"] + 0.25:
            f, d = font(54), ImageDraw.Draw(frame)
            rows, cur = [], ""
            for w in line["text"].split():
                nxt = (cur + " " + w).strip()
                if f.getlength(nxt) > right - 120 and cur:
                    rows.append(cur)
                    cur = w
                else:
                    cur = nxt
            for i, row in enumerate(rows + [cur]):
                d.text(((right + 40 - f.getlength(row)) / 2, y0 + i * 68), row, font=f, fill=WHITE, stroke_width=7,
                       stroke_fill=INK)
            return


# ---------------------------------------------------------------- main
def render_frame(scene, times, t, W, H, vig):
    spec, hud = scene.spec, scene.spec.get("hud", {})
    e = spec.get("end")
    arr = end_still(e, t, W, H) if e and t >= e["from"] else render_scene(scene, t, W, H) * vig
    frame = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    draw_bars(frame, hud.get("bars"), t, W)
    draw_slams(frame, hud.get("slams"), t, W, H)
    draw_caption(frame, times, t, int(H * hud.get("caption_y", 0.66)), W)
    return frame.convert("RGB")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scene")
    ap.add_argument("--layers", required=True)
    ap.add_argument("--times")
    ap.add_argument("--out")
    ap.add_argument("--stills")
    a = ap.parse_args()
    spec = json.loads(Path(a.scene).read_text())
    if spec.get("end", {}).get("image"):
        spec["end"]["image"] = str(Path(a.scene).parent / Path(spec["end"]["image"]).expanduser())
    W, H = spec.get("size", [1080, 1920])
    fps = spec.get("fps", 30)
    times = json.loads(Path(a.times).read_text())["lines"] if a.times else []
    scene = Scene(spec, a.layers)
    print("layer depths:", {k: round(v["z"], 3) for k, v in scene.layers.items()},
          "sprites:", {k: len(v) for k, v in scene.sprites.items()})
    vig = vignette(W, H)
    if a.stills:
        out = Path(a.out).parent if a.out else Path(".")
        out.mkdir(parents=True, exist_ok=True)
        for s in a.stills.split(","):
            f = out / f"still-{float(s):05.2f}.jpg"
            render_frame(scene, times, float(s), W, H, vig).save(f, quality=88)
            print("wrote", f)
        return
    if not a.out:
        sys.exit("--out or --stills needed")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    n = int(spec["duration"] * fps)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                          f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-colorspace", "bt709", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(render_frame(scene, times, i / fps, W, H, vig).tobytes())
        if i % 150 == 0:
            print(f"frame {i}/{n}", flush=True)
    p.stdin.close()
    if p.wait():
        sys.exit("ffmpeg failed")
    print("wrote", a.out)


if __name__ == "__main__":
    main()

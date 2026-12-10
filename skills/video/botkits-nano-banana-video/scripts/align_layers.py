#!/usr/bin/env python3
"""Put every layer back where it sits in the photo. Image models sometimes return an "isolated" object centred or
scaled up instead of in place. This finds each layer's object in hero.jpg (scale + shift search on the alpha-masked
pixels) and re-places it, so bg + layers rebuild the hero again.

    python3 align_layers.py <dir> [--hero hero.jpg] [--names a,b] [--min-score 0.8]

Rewrites <name>.png in place (the old one is kept as <name>.orig.png) only when it moved more than 2 px or 1%.
Prints scale, shift and match score per layer. A score under --min-score means the object was redrawn, not moved:
redo that edit instead.
"""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image


def best_fit(hero, rgba, k=4):
    H, W = hero.shape[:2]
    a = rgba[..., 3]
    ys, xs = np.where(a > 128)
    if not len(xs):
        return None
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    tpl, msk = rgba[y0:y1, x0:x1, :3], (a[y0:y1, x0:x1] > 128).astype(np.uint8)
    small = cv2.resize(hero, (W // k, H // k), interpolation=cv2.INTER_AREA)
    best = (-1, 1.0, x0, y0)
    for s in np.concatenate([np.arange(0.40, 1.30, 0.02)]):
        tw, th = int((x1 - x0) * s / k), int((y1 - y0) * s / k)
        if tw < 8 or th < 8 or tw >= small.shape[1] or th >= small.shape[0]:
            continue
        t = cv2.resize(tpl, (tw, th), interpolation=cv2.INTER_AREA)
        m = cv2.resize(msk, (tw, th), interpolation=cv2.INTER_NEAREST)
        r = cv2.matchTemplate(small, t, cv2.TM_CCORR_NORMED, mask=m)
        _, v, _, loc = cv2.minMaxLoc(np.nan_to_num(r, nan=-1))
        if v > best[0]:
            best = (v, s, loc[0] * k, loc[1] * k)
    v, s, bx, by = best
    # refine at full size around the coarse hit
    tw, th = int((x1 - x0) * s), int((y1 - y0) * s)
    for ds in (-0.01, 0, 0.01):
        s2 = s + ds
        tw2, th2 = int((x1 - x0) * s2), int((y1 - y0) * s2)
        t = cv2.resize(tpl, (tw2, th2), interpolation=cv2.INTER_AREA)
        m = cv2.resize(msk, (tw2, th2), interpolation=cv2.INTER_NEAREST)
        pad = 3 * k
        X0, Y0 = max(0, bx - pad), max(0, by - pad)
        win = hero[Y0:min(H, by + th2 + pad), X0:min(W, bx + tw2 + pad)]
        if win.shape[0] < th2 or win.shape[1] < tw2:
            continue
        r = cv2.matchTemplate(win, t, cv2.TM_CCORR_NORMED, mask=m)
        _, v2, _, loc = cv2.minMaxLoc(np.nan_to_num(r, nan=-1))
        if v2 >= v:
            v, s, bx, by = v2, s2, X0 + loc[0], Y0 + loc[1]
    return v, s, bx - x0 * s, by - y0 * s, (x0, y0, x1, y1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--hero", default="hero.jpg")
    ap.add_argument("--names")
    ap.add_argument("--min-score", type=float, default=0.8)
    a = ap.parse_args()
    d = Path(a.dir)
    hero = cv2.cvtColor(cv2.imread(str(d / a.hero)), cv2.COLOR_BGR2RGB).astype(np.float32)
    H, W = hero.shape[:2]
    names = a.names.split(",") if a.names else [p.stem for p in sorted(d.glob("*.png")) if ".orig" not in p.name]
    bad = []
    for n in names:
        p = d / f"{n}.png"
        im = Image.open(p).convert("RGBA")
        if im.size != (W, H):
            im = im.resize((W, H), Image.LANCZOS)
        rgba = np.asarray(im).astype(np.float32)
        fit = best_fit(hero, rgba)
        if fit is None:
            print(f"{n}: empty layer")
            bad.append(n)
            continue
        v, s, tx, ty, box = fit
        moved = abs(s - 1) > 0.01 or abs(tx) > 2 or abs(ty) > 2
        print(f"{n}: score {v:.3f} scale {s:.3f} shift ({tx:+.0f}, {ty:+.0f}) px {'-> re-placed' if moved else 'in place'}")
        if v < a.min_score:
            bad.append(n)
        if moved:
            M = np.float32([[s, 0, tx], [0, s, ty]])
            out = cv2.warpAffine(rgba, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
            if not (d / f"{n}.orig.png").exists():
                p.rename(d / f"{n}.orig.png")
            Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").save(p)
    if bad:
        raise SystemExit(f"low match, redo these edits: {bad}")


if __name__ == "__main__":
    main()

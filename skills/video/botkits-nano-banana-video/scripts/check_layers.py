#!/usr/bin/env python3
"""Check that Flow's layers line up: bg.jpg + every <name>.png must rebuild hero.jpg.

    python3 check_layers.py <dir> [--hero hero.jpg] [--sheet sheet.jpg]

Prints the mean difference (0-255) and each layer's size, depth and alpha coverage; writes a contact sheet.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("dir")
ap.add_argument("--hero", default="hero.jpg")
ap.add_argument("--sheet", default="sheet.jpg")
a = ap.parse_args()
d = Path(a.dir)
bg = Image.open(d / "bg.jpg").convert("RGB")
W, H = bg.size
depth = np.asarray(Image.open(d / "depth.jpg").convert("L").resize((W, H)), np.float32) / 255
comp = np.asarray(bg, np.float32)
tiles = [bg, Image.open(d / "depth.jpg").convert("RGB")]
for p in sorted(q for q in d.glob("*.png") if ".orig" not in q.name):
    im = Image.open(p).convert("RGBA")
    if im.size != (W, H):
        print(f"{p.name}: size {im.size} != bg {W, H}, resized")
        im = im.resize((W, H))
    rgba = np.asarray(im, np.float32)
    al = rgba[..., 3:4] / 255
    m = al[..., 0] > 0.5
    print(f"{p.name}: covers {m.mean() * 100:.1f}%, depth {depth[m].mean() if m.any() else 0:.3f}")
    comp = comp * (1 - al) + rgba[..., :3] * al
    chk = Image.new("RGB", (W, H), (255, 0, 255))
    chk.paste(im, mask=im.getchannel("A"))
    tiles.append(chk)
if (d / a.hero).exists():
    hero = np.asarray(Image.open(d / a.hero).convert("RGB").resize((W, H)), np.float32)
    diff = np.abs(comp - hero).mean()
    print(f"bg + layers vs hero: mean difference {diff:.1f}/255 ({'OK' if diff < 10 else 'CHECK ALIGNMENT'})")
    tiles.append(Image.fromarray(comp.clip(0, 255).astype(np.uint8)))
tw, th = 270, int(270 * H / W)
sheet = Image.new("RGB", (tw * len(tiles), th), (0, 0, 0))
for i, t in enumerate(tiles):
    sheet.paste(t.resize((tw, th)), (i * tw, 0))
sheet.save(d / a.sheet, quality=85)
print("wrote", d / a.sheet)

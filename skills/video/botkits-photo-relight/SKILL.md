---
name: botkits-photo-relight
description: >-
  Use this when you want a short video where one AI-made photo gets relit: its
  lights switch off one by one, glowing orbs light the dark, lamps come back
  on, with rain, fog and a security-cam mode. Turns one photo plus a few image
  edits into light layers, a three.js page and a 1080x1920 MP4. Needs an image
  model that edits a photo without moving it.
license: MIT
compatibility: Needs Python 3.10+ (numpy, opencv-python-headless, scikit-image), Node 18+ with Playwright Chromium, three.js 0.181, ffmpeg, and an image model with photo editing.
---
# Photo relight

One photo goes in. A video comes out where the photo's own lights turn off and on, and moving light orbs relight the scene from its depth and surface shape. Nothing is filmed and no video model is used. The motion comes from a shader that re-mixes layers cut out of the photo.

It works best on a night scene with 4 to 8 separate light sources: a street, a shop front, a kitchen, a room with lamps, a car park, a harbour.

## 1. Ask for the inputs

Ask once. Use the defaults for anything the user does not give.

| Input | Default | Options |
| --- | --- | --- |
| Scene | none, ask | Any night or dusk scene with separate lights |
| Shape | 9:16, 1080x1920 | 16:9 1920x1080 (change `out_size` and the page size) |
| Number of lights | 6 | 4 to 10 |
| Image model | the first that can edit a photo in place | Any model with image editing |
| Length | 30 s | 15 to 60 s |
| Captions | 5 short lines | none |

## 2. Make the images

All images come from one conversation with the image model, so they stay pixel-aligned.

1. **The photo.** Ask for a photoreal night scene and name every light, one by one, with its colour and where it sits ("a red paper lantern on the left near the camera", "an orange street lamp in the middle distance"). Ask for no people and no text.
2. **One "off" edit per light.** Start every edit from the original photo, never from the previous edit. Ask: "Turn off only the <light>. Its glow and its reflections are gone. Change nothing else: every other light, the framing and the exposure stay the same."
3. **One all-off edit.** Every light off, only the night sky glow left. The script uses it to catch light that no single edit removed.
4. **Depth map.** "Return the pixel-aligned depth map of this exact image: grayscale, white is nearest, black is farthest, sky is black."
5. **Normal map.** "Return the pixel-aligned surface normal map of this exact image in camera-space RGB (red right, green up, blue toward the camera)."

Download each at full size. Check by eye that the framing did not move. Write down each light's position as fractions of the width and height from the top-left; the script needs them.

## 3. Cut the light layers

Fill a `config.json` like [example/config.json](example/config.json): file names, and for each light a `name`, a `label` for the on-screen panel, a `kind` (`bulb`, `sodium`, `tube` or `led`), a `color` and its `pos`. Then:

```sh
python3 scripts/decompose.py config.json <images_dir> <site_dir>/assets
```

What it does, in linear light:

- Aligns each edit to the photo with sub-pixel phase correlation.
- Matches exposure. Image models brighten or darken the whole picture a little on every edit. The script takes the median brightness ratio where the light does not reach and divides it out.
- Subtracts: layer = photo minus the edit. Then it keeps only connected regions with real energy, which drops the speckle left where the model redrew fine detail.
- Uses the all-off edit to make a shared `spill` layer.
- Moves the bright core around each lamp into that lamp's layer, because image models often leave the bulb itself lit in the "off" edit.
- Prints a rebuild check. With every light at full, the layers must give back the photo with a worst error under 1/255. If not, fix the inputs before going on.

Open `layers-sheet.jpg`: one tile per light, then spill, then what is left. Each light tile should show that light and its spill on walls and ground, on black. If a tile shows the whole picture faintly, that edit changed more than one light: redo it.

## 4. Build the page

Copy [scripts/relight.html](scripts/relight.html) into `<site_dir>`, add a [timeline.json](example/timeline.json) to `assets/`, and install three.js next to it: `npm i three@0.181.0`. Serve the folder over http (`python3 -m http.server 8765`) and open `relight.html` to watch it live.

The page draws one full-screen shader:

- **Lights:** shown = photo + sum of (k x tint - 1) x layer, so every light at 1 is the photo, unchanged. Bulbs turn redder as they dim. Sodium lamps start red and warm to orange over about 3 s. Tubes and neon flicker a few times when they come on. LEDs switch at once.
- **Orbs:** each pixel's 3D position comes from the depth map and a 35 mm lens. Orbs light it with diffuse and GGX highlights (wet ground is very glossy), an 18-step contact shadow through the depth map, and a long vertical streak where they reflect in wet ground.
- **Rain:** 8 layers of streaks at depths from 1.6 to 15 m. Streak length matches a 1/50 s shutter. Drops away from the 6 m focus get softer. Lights make the rain glow most when they are behind it.
- **Fog:** thicker with distance, with a soft halo around each light.
- **Camera:** shot noise and vignette in photo mode. The security-cam mode drops to 360x640, bends the edges, drains the colour and adds scan lines and a time stamp.
- **Panel and cursor:** a real HTML panel shows each switch. A scripted cursor moves to each switch just before its event.

The timeline lists events as `[seconds, light name or "orbs" or "cctv", 0 or 1]` and captions as `[start, end, line, small line]`.

## 5. Render

```sh
node scripts/render.js http://localhost:8765/relight.html out 3
```

It steps time by exactly 1/30 s per frame (never real time), screenshots each frame, and encodes `out/relight.mp4`. It checks the size and the frame count at the end. On a laptop with no GPU in headless Chromium, 900 frames take a few minutes with 3 workers.

## 6. Add sound (optional)

The video is silent. Add a rain bed and a sound for each switch event at the event times in `timeline.json`. Use recorded sounds under a license that allows reuse (CC0 first) and list the source of each file. Mix to about -14 LUFS and mux with `-c:v copy` so the picture is untouched.

## Checks before you share it

- The rebuild check passed (under 1/255).
- At second 0 the video looks like the photo. Lights only change when their switch moves.
- No light tile in `layers-sheet.jpg` carries the whole picture.
- Orbs never shine through a wall that is in front of them. If they do, the depth map is wrong in that spot.
- Captions do not claim anything the video does not show.
- Label the video as AI-made where the platform asks.

## Limits

- The camera does not move. The depth map is a guess, so a moving camera would tear the picture.
- Light layers only dim or turn off a light. Brighter-than-the-photo needs the orbs.
- Image edits drift. Expect to redo one or two "off" edits per scene.

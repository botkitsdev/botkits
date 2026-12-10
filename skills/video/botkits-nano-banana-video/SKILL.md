---
name: botkits-nano-banana-video
description: >-
  Use this when you want a vertical Short that moves from one AI-made photo:
  the camera pushes and swings in 2.5D while the objects in it jump, bounce,
  sag, wobble, spin, pop in and throw small bits, with an optional "A or B"
  bar chart and captions. Turns a photo, its depth map, a clean plate and one
  transparent layer per object into a 1080x1920 MP4. No video model. Needs an
  image model that edits a photo without moving it.
license: MIT
compatibility: Needs Python 3.10+ (numpy, opencv-python-headless, Pillow, soundfile, kokoro-onnx for the voice) and ffmpeg. Tested with Nano Banana 3 in Google Flow.
---
# Nano Banana video

One photo goes in. A Short comes out where the camera moves through the photo in depth and each object in it moves on its own: the one the voice talks about jumps, the loser sags and dims, the winner grows and throws small pieces. Nothing is filmed and no video model is used.

It fits "A or B" Shorts (food, gadgets, habits), product shots and any scene with 2 to 4 separate objects on a plain surface.

## 1. Ask for the inputs

Ask once. Use the defaults for anything the user does not give.

| Input | Default | Options |
| --- | --- | --- |
| Question | none, ask | Any "A or B" with a checked number for each side |
| Objects | 2 | 1 to 4, not touching each other |
| Shape | 9:16, 1080x1920 | other sizes with `size` in scene.json |
| Length | 25 s | 10 to 60 s |
| Voice | a stock Kokoro voice | none (music only) |
| Bar chart | on | off |

## 2. Make the images

All images come from one conversation with the image model, so they stay pixel-aligned. With Nano Banana 3 in Google Flow (9:16, 2K) every image cost 0 credits on 10 Dec 2026. Start every edit from the original photo, never from the previous edit.

1. **The photo.** Each object on its own plate or spot, room around each, plain surface, soft light, shallow depth of field, no text, no people.
2. **Depth map.** "Return the pixel-aligned depth map of this exact image: smooth grayscale, nearest surfaces white, farthest wall black, same framing, no other changes."
3. **Clean plate.** "Remove <every object>. Show the empty surface where they were, hidden areas filled in naturally. Same framing, same light, no other changes."
4. **One layer per object.** "Isolate only <object> on a fully transparent background (transparent PNG). Remove everything else. Keep the same size and position, full canvas, pixel-aligned."
5. **Bits (optional).** The same edit for a few loose pieces (popcorn kernels, crumbs, berries). They fly out of an object later.

Asking for all layers in one edit ("split into layers") gave back only the clean plate. Ask for each layer on its own.

Save them in one folder as `hero.jpg`, `depth.jpg`, `bg.jpg` and `<object>.png`, then check:

```sh
python3 scripts/align_layers.py <layers_dir>
python3 scripts/check_layers.py <layers_dir>
```

Image models sometimes return an "isolated" object centred and enlarged instead of in place. `align_layers.py` finds the object in the photo (a scale and shift search) and puts it back. A match score under 0.8 means the model redrew the object: redo that edit.

The clean plate plus every layer must rebuild the photo. A mean difference under 10/255 is fine (our first run: 6.8). Over that, one layer moved: redo that edit. Open `sheet.jpg` to see each layer on magenta.

## 3. Write scene.json

Start from [example/scene.json](example/scene.json).

- `duration`, `voice` (`voice`, `speed`), `lines` (`text`, `slot` [start, end] in seconds).
- `layers`: objects drawn back to front.
- `camera`: keys of `t`, `cx`, `cy` (0 to 1 of the photo), `zoom`, `par` (parallax -1 to 1), `focus` (depth kept sharp).
- `moves`: one motion on one object at a time. The 17 moves, their defaults and when to use each are in [references/motions.md](references/motions.md): `pulse bounce jump sag grow shrink drift float wobble shake spin tilt pop_in pop_out slide_in dim flash`.
- `sprites`: bits cut from one layer that jump out of another and fall back.
- `hud` (optional): `bars` (a bar chart at the top, the loser turns red, the winner flashes), `slams` (big words that pop in, optional 3-2-1 ring), `caption_y` (0.66 keeps captions above the bottom fifth, where Shorts buttons sit).
- `end` (optional): a still with a push-in and a white flash, for example a frame of the long video the Short points to.

Plan it beat by beat with the voice. The object being talked about moves. The other one waits. A shape that worked:

1. 0-3 s: the question. One object slides in, the other pops in, the camera pushes in.
2. 3-5 s: "Pick one." Each object pulses in turn, a 3-2-1 ring counts down.
3. The yardstick in one line, the camera swings in parallax.
4. Object A's number: the camera zooms to it, it wobbles, then sags and dims if it loses.
5. Object B's number: the camera whips across, it jumps, grows, floats and throws bits.
6. The end still and a bigger open question.

## 4. Check stills, then build

```sh
python3 scripts/nb3_scene.py scene.json --layers <layers_dir> --out /tmp/x/p.mp4 --stills 0.5,3,8,12,16,21
bash scripts/build.sh scene.json <layers_dir> <out_dir> [music.wav] [music_start_s]
```

Look at every still before the full build. `build.sh` voices each line with Kokoro (it speaks a line faster if it overflows its slot, up to 1.2x), renders the picture, ducks the music under the voice, normalises to -14 LUFS in two passes and prints the size and loudness. A 25 s Short takes about 4 to 5 minutes on a laptop CPU.

## Checks before you share it

- The rebuild check passed (under 10/255).
- No text is cut off at the frame edge. Captions stay above the bottom fifth.
- No object edge or filled-in plate looks wrong under a big move. Keep moves under about 15% of the object's size.
- Every number on screen has a source you can name.
- The voice is a stock voice, not a cloned one. Label the video as AI-made where the platform asks.

## Limits

- Each object moves as one flat card at its own depth. It does not turn to show a new side.
- `pop_in`, `slide_in` and `jump` show the clean plate behind the object, so it must be really empty there.
- The depth map is a guess. Strong parallax (`par` past 1) tears thin edges.

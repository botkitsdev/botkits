# Visual QA loop and deterministic flyover video

A 3D scene is not done when the JavaScript compiles. It is done when you inspect rendered stills from fixed angles, confirm plan fidelity and camera clearance, and encode a smooth fixed-timestep MP4.

## 1. Required browser hooks in your Three.js page

Expose these globals so `scripts/render-flyover.mjs` can drive both QA stills and the flyover video deterministically:

```js
window.FLYOVER_DURATION = house.flyover.durationSec; // e.g. 24
window.QA_VIEWS = [
  "plan-top",
  "hero-front",
  "hero-rear",
  "side-elevation",
  "entry-eye",
  "interior-main"
];

window.renderView = (viewName) => {
  // Position camera for the named QA view, update matrices, render one frame.
  applyQaCamera(viewName);
  composer.render();
};

window.renderAt = (t) => {
  // Evaluate CatmullRomCurve3 position + target, mood blend, and water at exact time t (seconds).
  updateSceneAtTime(t);
  composer.render();
};

window.checkCameraClearance = () => {
  // Sample 100 points along the flyover spline and check distance to all wall AABBs.
  // Return { ok: boolean, minClearanceMeters: number, violations: [...] }
};

// Set only after geometry, procedural textures, and PMREM maps are ready:
window.ready = true;
```

## 2. Step-by-step visual QA pass

Start a local static server in the scene folder:

```sh
python3 -m http.server 8765
```

Run the QA pass:

```sh
node scripts/render-flyover.mjs http://127.0.0.1:8765/index.html ./out --qa
```

Inspect every image in `./out/qa/` (plus the auto-built contact sheet if ffmpeg is installed):

1. **`plan-top.png` (orthographic top-down, roof hidden):** compare directly against the source 2D floorplan. Verify room order, hallway width, exterior footprint proportions, and window/door openings.
2. **`hero-front.png` and `hero-rear.png`:** verify roof overhangs, facade material contrast, glazing reflections, shadow direction, and garden grounding.
3. **`side-elevation.png`:** verify floor-to-floor alignment, roof pitch or parapet height, and clean plinth contact with the ground plane (zero floating gaps).
4. **`entry-eye.png` (camera at `y = 1.65 m`, 35 mm lens):** verify human door scale, steps, overhang height, and material grain up close.
5. **`interior-main.png`:** verify daylight entering through windows, ceiling height, furniture grounding, and absence of z-fighting or backface holes.

Also verify `window.checkCameraClearance()` returns `ok: true` with at least `0.45 m` clearance from walls and `0.40 m` above floors. If any check fails, fix `house.json` or the Three.js scene code and re-run `--qa` before rendering video.

## 3. Flyover camera choreography

Use smooth `THREE.CatmullRomCurve3` (`"centripetal"` curve type prevents overshoot loops around tight corners) for both `cameraPath` and `targetPath`, eased with cubic smoothstep across beats:

- **Beat 1 (Establishing aerial reveal, 0 to 25%):** start high (`12 to 18 m` altitude, `20 to 26 m` radius) and descend smoothly toward the sun-lit front 3/4 hero view.
- **Beat 2 (Architectural orbit, 25 to 60%):** sweep 90 to 140 degrees around the building at `4.5 to 7 m` height so the viewer reads volume, roofline, terrace, and pool depth.
- **Beat 3 (Threshold approach, 60 to 85%):** lower toward eye level (`1.8 to 2.5 m`) approaching the main facade or open sliding terrace doors.
- **Beat 4 (Twilight or interior glide, 85 to 100%):** either crossfade the lighting preset from golden hour into warm glowing twilight, or glide cleanly inside the main living space through an open doorway.

Keep camera FOV between `32` and `42` degrees (roughly 28 to 40 mm full-frame equivalent). Avoid wide-angle distortion (`> 55 deg`) which bends vertical walls and makes houses look cheap.

## 4. Deterministic flyover render

```sh
node scripts/render-flyover.mjs http://127.0.0.1:8765/index.html ./out --flyover --fps 30 --width 1920 --height 1080 --workers 3
```

- Each worker opens headless Chromium with WebGL enabled (`--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist` on CPU boxes, or native GPU flags with `--gpu`).
- Every frame sets `t = frameIndex / fps`, invokes `window.renderAt(t)`, waits one animation frame for WebGL flush, and captures a lossless/high-quality still.
- `ffmpeg` encodes the numbered frames into `./out/flyover.mp4` using `libx264`, `yuv420p`, `crf 17`, and `-movflags +faststart` for crisp playback on web, mobile, and X.

## 5. Adding optional voiceover or ambient audio

If the user wants a narrated real estate walkthrough, time each narration sentence to the beat timestamps in `house.json`, verify the audio duration matches `FLYOVER_DURATION`, and mux with:

```sh
ffmpeg -y -i ./out/flyover.mp4 -i ./out/narration.wav -c:v copy -c:a aac -b:a 192k -shortest ./out/flyover-narrated.mp4
```

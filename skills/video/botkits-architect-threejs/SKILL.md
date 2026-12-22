---
name: botkits-architect-threejs
description: Use this when turning a 2D floorplan, blueprint, or property photos into a realistic Three.js 3D house and a deterministic flyover MP4 video. Builds a scaled architectural spec, photoreal WebGL2 scene, visual QA stills, and a fixed-timestep render. Needs Node.js, Playwright, three.js, and ffmpeg.
license: MIT
compatibility: Needs Node.js 18+, Playwright Chromium, three.js, and ffmpeg for headless QA stills and MP4 flyover rendering.
---

# Architectural floorplan to Three.js house and flyover

Turn 2D floorplans, architectural blueprints, or real estate listing photos into a scale-accurate, photorealistic Three.js house and a deterministic flyover MP4 video.

The secret is not a single prompt. It is a measured architectural spec, physically based Three.js lighting and materials, and a visual QA loop that inspects rendered stills against the source plan before filming.

Read the focused references as you reach each stage:

- Stage 1 (plan to spec): [references/floorplan-spec.md](references/floorplan-spec.md) and [example/house.json](example/house.json).
- Stage 2 (photoreal Three.js scene): [references/threejs-realism.md](references/threejs-realism.md).
- Stage 3 and 4 (visual QA loop and deterministic flyover MP4): [references/qa-and-flyover.md](references/qa-and-flyover.md) and [scripts/render-flyover.mjs](scripts/render-flyover.mjs).

## When to use this skill

Use this skill when the user gives you one or more of:

- A 2D floorplan image or PDF (architectural blueprint, CAD export, real estate marketing plan).
- Property listing photos or a listing link with room photos and dimensions.
- A LiDAR room scan or manual room measurements.
- A request for an interactive 3D house walkthrough in the browser plus an exterior/interior flyover video.

Do not use this skill for city-scale historical reconstructions from survey maps (use `botkits-city-reconstruction`) or single-photo 2.5D depth relighting (use `botkits-photo-relight`).

## Stage 1: Parse inputs into a measured architectural spec

Never jump straight from an image to Three.js coordinates. Extract every dimension into a single `house.json` file first.

1. **Calibrate scale.** Find one known reference on the plan: a written dimension line, a scale bar, or a standard interior door width (0.90 m) or exterior entry door (1.00 m). Convert all coordinates into metres with `+Y` up, `+X` east, and `+Z` south.
2. **Trace the footprint and walls.** Record exterior wall polygons with real thickness (typically 0.25 to 0.35 m) and interior partitions (0.10 to 0.15 m). Keep rooms contiguous so no gaps or overlapping wall faces appear.
3. **Record openings and levels.** For every door and window, record wall index, offset, width, sill height, and head height. Record slab thickness, floor-to-ceiling height (typically 2.70 to 3.20 m), stairs, and roof form (flat parapet, gable, hip, or pitched overhangs).
4. **Record materials and site.** Extract facade plaster, timber, brick, stone, tile, roof finish, and glazing ratios from photos or notes. Add a site pad, terrace, driveway, pool, and perimeter planting so the house sits on real ground, never in an empty void.
5. **Mark every guess.** If the source lacks elevations, roof pitch, or rear-facade photos, mark those fields as `"assumed"` in `house.json` and list them for the user before rendering the final video.

Follow the exact schema in [references/floorplan-spec.md](references/floorplan-spec.md).

## Stage 2: Build the photorealistic Three.js house

Generate a clean, modular WebGL2 Three.js scene (r170+ ES modules) driven directly by `house.json`.

1. **Color and exposure first.** Set `renderer.outputColorSpace = THREE.SRGBColorSpace`, `renderer.toneMapping = THREE.ACESFilmicToneMapping`, and `renderer.toneMappingExposure = 1.0` (tune between 0.9 and 1.15). Enable soft shadows (`THREE.PCFSoftShadowMap`).
2. **Physical sky and IBL.** Build an environment map with `PMREMGenerator` from a procedural `Sky` shader or an equirectangular HDRI. Align the primary sun `DirectionalLight` with the sky sun vector, tighten its shadow camera frustum to the site bounds, use a 2048 or 4096 shadow map, and tune `shadow.bias` and `shadow.normalBias` to remove acne and peter-panning.
3. **Architectural geometry, not flat boxes.** Extrude walls with real thickness and clean boolean or framed openings. Add recessed window jambs, sills, mullions, door frames, baseboards, roof eaves, fascias, and a foundation plinth.
4. **PBR materials with real roughness.** Use `MeshStandardMaterial` for matte plaster, brushed metal, stone, and timber (never pure `#ffffff` or `#000000`; keep albedo within realistic sRGB reflectance). Use `MeshPhysicalMaterial` for architectural glass (`transmission`, `ior: 1.5`, low roughness, clearcoat, `envMapIntensity`). Generate procedural canvas PBR maps (albedo, roughness, normal/bump) when photo textures are absent so the scene has zero broken external links.
5. **Atmosphere and presets.** Support at least three lighting moods: morning sun, golden hour, and twilight blue hour (with warm 2700K interior point/rect-area lights glowing through the glass). Optionally include a floorplan-to-3D fold-up intro and interactive room-chapter orbit controls.
6. **Expose a deterministic render hook.** Attach `window.renderAt(t)` (where `t` is seconds along the flyover) and `window.renderView(name)` (for named QA camera shots) and set `window.ready = true` only after all geometry, procedural textures, and PMREM maps finish compiling.

See [references/threejs-realism.md](references/threejs-realism.md) for concrete lighting, material, and post-processing settings.

## Stage 3: Run the visual QA loop before filming

Do not claim the house looks right until you render and inspect stills. Models catch scale errors, floating furniture, and clipping immediately when they look at their own renders.

1. **Render 6 verification stills** with `node scripts/render-flyover.mjs <url> <out_dir> --qa`:
   - `plan-top`: orthographic top-down view to compare directly against the source 2D floorplan.
   - `hero-front`: 3/4 exterior front elevation at 28 to 35 mm focal length.
   - `hero-rear`: 3/4 exterior rear, terrace, and garden view.
   - `side-elevation`: perpendicular side profile to check roof pitch, overhangs, and ground contact.
   - `entry-eye`: human eye-level (1.65 m) approach to check door proportions and materials.
   - `interior-main`: primary living space or kitchen to check window light, ceiling height, and room layout.
2. **Run a camera-clearance check.** Sample the flyover spline at 100 points and verify every point clears all wall bounding boxes by at least 0.45 m and stays above floor height + 0.40 m.
3. **Fix defects in code and re-check.** Check every still for:
   - Plan fidelity: room order, hallway connections, and opening placements match the source plan.
   - Contact and scale: walls meet slabs cleanly, furniture touches floors, and doors/windows have human scale.
   - Lighting and shading: no blown-out white plaster, no pitch-black shadows, no z-fighting or shadow banding.
   - Material realism: visible surface grain, crisp glass reflections, and natural garden edges.
4. Repeat the QA render until all 6 stills pass.

## Stage 4: Render the deterministic flyover video

Never screen-record a live browser window. Real-time capture drops frames, stutters under software WebGL, and breaks pacing.

1. **Choreograph the camera path.** Use `THREE.CatmullRomCurve3` for both camera position and look-at target across 3 to 5 beats (typically 18 to 30 seconds total):
   - Beat 1 (0 to 6 s): high aerial establishing reveal descending toward the front 3/4 hero angle.
   - Beat 2 (6 to 13 s): smooth 120-degree exterior orbit showing roofline, glazing, terrace, and site.
   - Beat 3 (13 to 19 s): slow push-in toward the entrance or terrace threshold.
   - Beat 4 (19 to 26 s, optional): twilight transition or steady interior glide through the main living space.
2. **Capture at a fixed timestep.** Run `node scripts/render-flyover.mjs <url> <out_dir> --flyover --fps 30 --width 1920 --height 1080 --workers 3`. Each frame calls `window.renderAt(frame / fps)` and waits for the WebGL draw before taking a screenshot.
3. **Encode with ffmpeg.** The script encodes PNG/JPEG frames into an H.264 MP4 (`yuv420p`, `crf 17`, `movflags +faststart`) and prints the output path, duration, and frame count.
4. **Optional voiceover or ambient audio.** If the user asks for narrated real estate walkthrough audio, time narration segments to the exact camera beat timestamps before muxing with ffmpeg.
5. **Deliver and ask before publishing.** Hand the user the interactive HTML scene, `house.json`, the QA stills, and the MP4 flyover. Never publish, upload, or post the video without the user's explicit approval.

## Limits and guardrails

- A 2D floorplan alone does not prove ceiling height, roof shape, or exterior cladding. State every assumption clearly.
- Keep all generated builds, renders, and MP4 files in a local output folder outside git unless the user asks to keep an example spec.
- Do not fabricate measurements or claim engineering/structural CAD precision from marketing floorplans.

## Inspired by

This skill synthesizes techniques from Dani Acosta's (@DaniAcostaAI) X research between November and December 2026 and open Three.js practices:

- **@venturetwins** (Zillow link to 3D house walkthrough): proved that turning a 2D floorplan into an accurate spatial room layout requires an explicit self-review loop where the agent inspects its own video/renders and fixes geometry errors. Missed a reusable open Three.js pipeline and deterministic browser capture.
- **@EhrlichMartin** (1:1 apartment in WebGL from architectural plans and photos): showed how combining plans with real photos nails room proportions and material tests (such as tile selection). Missed an automated spec schema and repeatable QA views.
- **@MSchwaibold** (Airbnb listing photos to interactive 3D with time-of-day lighting): demonstrated multi-time-of-day mood switching for real estate exploration. Missed floorplan scale calibration and flyover MP4 export.
- **@MengTo** ([3d-floorplan-intro](https://github.com/MengTo/Skills/tree/main/agent-skills/3d/3d-floorplan-intro) and [scroll-3d-scene-tour](https://github.com/MengTo/Skills/tree/main/agent-skills/3d/scroll-3d-scene-tour)): showed clean floorplan-to-3D fold-up transitions, PMREM mood caching, and Catmull-Rom camera choreography. Focused on landing-page scrollytelling rather than architectural QA and offline MP4 flyovers.
- **@anmoltukrel** (Opus 5.6 3D Manhattan) and **@semichenkko** (Claude + Blender 3D rules): reinforced splitting 3D work into measurable rules files, automated collision/stuck testers, and render-against-reference checks.
- **What this version adds:** one end-to-end MIT workflow for any agent that reads `SKILL.md`, pairing a scale-calibrated `house.json` schema, physically based Three.js rendering standards, a 6-angle visual QA gate + spline clearance check, and a multi-worker Playwright + ffmpeg deterministic flyover script.

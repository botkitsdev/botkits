# Photorealistic Three.js architectural rendering

Most AI-generated Three.js houses look like plastic toys because of four mistakes: flat uncalibrated colors, raw directional light without environment reflections, paper-thin walls with no window reveals, and a house floating on an infinite flat grid. Follow these standards to avoid all four.

## 1. Renderer, color management, and tone mapping

```js
const renderer = new THREE.WebGLRenderer({
  antialias: true,
  powerPreference: "high-performance",
  preserveDrawingBuffer: true // required for reliable headless screenshots
});
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.02;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
```

- Never use `NoToneMapping`. `ACESFilmicToneMapping` (or `AgXToneMapping` on r170+) rolls off bright sunlit plaster and sky highlights naturally without clipping to flat white.
- Keep exterior stucco/white wall albedo around `#e4dfd5` to `#ece8df` (never `#ffffff`) so sunlit faces still show subtle gradation and shadow contrast.

## 2. Physical sky, PMREM IBL, and sun shadows

- Build the environment map once per mood with `THREE.PMREMGenerator` from either a procedural `Sky` (`three/addons/objects/Sky.js`) or an equirectangular HDRI (`RGBELoader`). Set `scene.environment = envRT.texture` and `scene.background = skyMesh` (or the env texture).
- Pre-warm PMREM textures for `morning`, `golden-hour`, and `twilight` before setting `window.ready = true` so mood transitions never hitch during flyover capture.
- Align one primary sun `DirectionalLight` to the exact `sunPosition` used in the `Sky` shader:
  - `shadow.mapSize.set(2048, 2048)` (or `4096` on GPU).
  - Tighten the orthographic shadow camera to `siteBounds * 1.15` (for example `-20` to `20` m) instead of leaving default `-5` to `5` or huge `-200` to `200` bounds.
  - Set `shadow.bias = -0.0004` and `shadow.normalBias = 0.025` to eliminate shadow acne and detached wall shadows.
- Add one low-intensity `HemisphereLight(skyTint, groundBounce, 0.35)` to simulate sky fill and warm terrace bounce.
- For interior realism and twilight moods, place warm `2700K` (`#ffcf96`) `PointLight` or `RectAreaLight` fixtures inside key rooms with gentle distance falloff so windows glow warmly from outside.

## 3. Architectural geometry details that sell realism

Real buildings have depth, thickness, and crisp shadow lines. Build these parts procedurally from `house.json`:

1. **Solid walls with openings:** build walls with real thickness (`0.25 to 0.35 m`) using `THREE.ExtrudeGeometry` with `THREE.Path` holes for windows and doors, or framed lintel/sill/jamb segments around each opening.
2. **Recessed glazing assemblies:** inset every window frame `0.08 to 0.12 m` from the outer wall face. Include an outer frame, thin mullions (`0.04 to 0.06 m`), a projecting sill with a drip edge, and a separate glass pane mesh.
3. **Roofline and drainage:** add soffits, fascia boards, parapet coping caps (`0.05 m` overhang), or tiled pitched roof overhangs so shadows read cleanly under the eaves.
4. **Site grounding:** place the house on a `0.30 m` plinth over a textured site pad with paved terrace joints, pool coping + animated water shader, perimeter low walls or hedges, and instanced trees/shrubs (`THREE.InstancedMesh`) casting dappled shadows onto the facade.
5. **Interior visible through glass:** even for an exterior flyover, add interior walls, floors, ceilings, recessed ceiling slots, and simplified hero furniture (sofa, dining table, kitchen island, pendant lamps) so transparent windows reveal real depth instead of an empty box.

## 4. PBR materials with procedural canvas maps (zero external dependencies)

Generate small repeatable `CanvasTexture` maps (512x512, `RepeatWrapping`, `anisotropy = 8`) at startup so every surface has realistic micro-variation without relying on fragile remote URLs:

- **Stucco / plaster:** warm off-white base + fine Perlin/grain roughness map (`0.82 to 0.94`) + subtle bump map (`bumpScale: 0.008`).
- **Timber slats / decking:** directional wood grain with plank seams, roughness `0.65 to 0.80`, warm oil tint.
- **Travertine / stone tiles:** subtle grout lines and per-tile tonal variation (2 to 4% luminance jitter), roughness `0.70 to 0.85`.
- **Architectural glass:**
  ```js
  const glassMat = new THREE.MeshPhysicalMaterial({
    color: 0xdbe9ee,
    metalness: 0.0,
    roughness: 0.06,
    transmission: 0.86,
    ior: 1.5,
    thickness: 0.02,
    reflectivity: 0.9,
    envMapIntensity: 1.35,
    transparent: true
  });
  ```
- **Pool water:** subtle normal-perturbed `MeshPhysicalMaterial` (`transmission: 0.88`, `ior: 1.333`, `roughness: 0.05`, turquoise-tinted pool basin beneath) or a lightweight GLSL caustic/ripple shader driven by `t` (the deterministic render time, never `performance.now()`).

## 5. Post-processing and deterministic time

- Use `EffectComposer` with:
  - `RenderPass`
  - Subtle contact AO (`N8AO` or `GTAOPass` with radius `0.6 to 1.2 m`) so wall-to-floor and roof-eave junctions look grounded
  - Subtle `UnrealBloomPass` (high threshold `0.92`, low strength `0.18`) for sun glints and twilight interior lamps
  - `OutputPass` (applies tone mapping and sRGB conversion in the composer chain)
- **Deterministic animation rule:** every animated element (camera spline, water ripples, sun angle, tree sway, floorplan fold-up) must read only the explicit time parameter `t` passed into `window.renderAt(t)`. Never read `Date.now()` or `performance.now()` inside the render path, or parallel worker frames will flicker.

## 6. Mood presets

| Preset | Sun elevation | Sun color / intensity | Sky turbidity / rayleigh | Interior lights |
| --- | --- | --- | --- | --- |
| `morning` | 28 deg | `#fff3e0` / 2.6 | 4 / 1.8 | Off (0.0) |
| `golden-hour` | 14 to 20 deg | `#ffd09b` / 3.0 | 6 / 2.6 | Soft warm (0.4) |
| `twilight` | -2 to 3 deg | `#8fb2ff` / 0.55 | 2 / 3.2 | Full warm 2700K (1.0) |

# Floorplan to architectural spec (house.json)

Always parse 2D plans, blueprints, listing photos, or LiDAR measurements into a measured `house.json` file before writing Three.js code. Separating geometry data from rendering code prevents hallucinated room proportions and makes visual QA fixes fast.

## 1. Coordinate system and scale calibration

- **Units:** metres everywhere.
- **Axes:** right-handed Three.js space. `+X` is east (right on plan), `+Z` is south (down on plan), `+Y` is up. Ground level is `y = 0`.
- **Origin:** place `(0, 0, 0)` at the center of the main house footprint so orbit cameras and shadow frustums stay tight and symmetric.
- **Scale priority:**
  1. Written exterior dimension lines or room dimensions on the blueprint (most reliable).
  2. Printed graphic scale bar (for example `1:100` or `0 - 5 m`).
  3. Standard architectural anchors when dimensions are missing: exterior entry door width `1.00 m`, interior bedroom/living door `0.90 m`, bathroom door `0.75 m`, kitchen counter depth `0.60 m`, standard stair tread depth `0.28 m`.
- **Consistency check:** sum the interior room widths along each axis plus wall thicknesses (`0.30 m` exterior, `0.12 m` interior). Compare against the exterior bounding box. Resolve any drift above `0.15 m` before modeling.

## 2. Standard architectural defaults (mark as assumed when inferred)

| Element | Typical default | Notes |
| --- | --- | --- |
| Exterior wall thickness | `0.30 m` | `0.25 m` timber frame, `0.30 to 0.35 m` masonry/insulated |
| Interior partition thickness | `0.12 m` | `0.10 to 0.15 m` |
| Floor-to-ceiling height | `2.80 m` | `3.00 to 3.40 m` for modern villas or lofts |
| Structural slab thickness | `0.25 m` | Separates level N ceiling from level N+1 floor |
| Foundation plinth | `0.30 m` | Raises ground floor above grade to prevent floating walls |
| Interior door | `0.90 m` W x `2.10 m` H | Swing direction noted when visible |
| Exterior entry door | `1.05 m` W x `2.25 m` H | Recessed `0.12 m` into exterior wall |
| Standard window sill / head | `0.90 m` / `2.20 m` | Floor-to-ceiling sliders: sill `0.00 m`, head `2.60 m` |
| Roof overhang (pitched) | `0.60 m` | Flat roof parapet height: `0.45 to 0.60 m` |

## 3. house.json schema

```json
{
  "meta": {
    "name": "Project name",
    "units": "meters",
    "northDeg": 0,
    "scaleSource": "blueprint dimension line (14.4 m south facade)",
    "assumptions": [
      "Ceiling height assumed 2.90 m (plan has no section drawing).",
      "Rear parapet height assumed 0.50 m."
    ]
  },
  "site": {
    "width": 28,
    "depth": 24,
    "plinthHeight": 0.30,
    "terrace": { "x": 0, "z": 6.5, "w": 11.0, "d": 4.2, "material": "travertine" },
    "pool": { "x": 1.2, "z": 9.8, "w": 8.0, "d": 3.4, "depth": 1.4 },
    "trees": [
      { "x": -10.5, "z": -5.0, "height": 5.2, "species": "olive" }
    ]
  },
  "materials": {
    "exteriorStucco": { "color": "#e6e0d5", "roughness": 0.88, "metalness": 0.0, "pattern": "stucco" },
    "timberSlat": { "color": "#8c623d", "roughness": 0.72, "metalness": 0.0, "pattern": "wood" },
    "travertine": { "color": "#d8cebe", "roughness": 0.76, "metalness": 0.0, "pattern": "stone-tile" },
    "mullionDark": { "color": "#25282c", "roughness": 0.35, "metalness": 0.75, "pattern": "metal" },
    "glass": { "color": "#d8eaee", "transmission": 0.86, "ior": 1.5, "roughness": 0.06 }
  },
  "levels": [
    {
      "index": 0,
      "name": "Ground Floor",
      "elevation": 0.30,
      "ceilingHeight": 2.90,
      "slabThickness": 0.25,
      "footprint": [[-6.5, -4.5], [6.5, -4.5], [6.5, 4.5], [-6.5, 4.5]],
      "rooms": [
        { "name": "Living and Dining", "bounds": [-6.2, -0.5, 1.5, 4.2], "floorMaterial": "travertine" }
      ],
      "walls": [
        {
          "id": "w_south",
          "kind": "exterior",
          "from": [-6.5, 4.5],
          "to": [6.5, 4.5],
          "thickness": 0.30,
          "material": "exteriorStucco",
          "openings": [
            { "kind": "slider", "offset": 3.4, "width": 4.8, "sill": 0.0, "head": 2.6, "mullions": 3 }
          ]
        }
      ]
    }
  ],
  "roof": {
    "kind": "flat-parapet",
    "parapetHeight": 0.50,
    "overhang": 0.45,
    "material": "exteriorStucco"
  },
  "lighting": {
    "preset": "golden-hour",
    "sunAzimuthDeg": 235,
    "sunElevationDeg": 21
  },
  "flyover": {
    "durationSec": 24,
    "fps": 30,
    "beats": [
      { "t": 0, "pos": [20, 14, 22], "target": [0, 2.5, 0], "fov": 38, "mood": "golden-hour" },
      { "t": 8, "pos": [14, 6.5, 16], "target": [0, 2.2, 1.5], "fov": 36, "mood": "golden-hour" },
      { "t": 16, "pos": [-11, 4.2, 14], "target": [0, 2.0, 2.0], "fov": 34, "mood": "golden-hour" },
      { "t": 24, "pos": [-4, 2.2, 11.5], "target": [0.5, 1.9, 1.0], "fov": 35, "mood": "twilight" }
    ]
  }
}
```

## 4. Handling partial inputs

- **Only a 2D floorplan (no photos):** choose a restrained contemporary architectural palette (warm limestone stucco, dark bronze/anthracite aluminum mullions, natural oak flooring, pale travertine terrace) and list all style choices in `meta.assumptions`.
- **Listing photos without a floorplan:** reconstruct room adjacency from doorway sightlines across photos, verify window counts per wall, and flag the layout as `"inferred from photos"`.
- **Multi-story plans:** align vertical shafts (stairwell, plumbing stack, structural exterior corners) across levels so upper walls never cantilever unintentionally over empty air.

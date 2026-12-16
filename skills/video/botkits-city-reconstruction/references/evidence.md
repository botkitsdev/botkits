# Evidence and registration

## Turn a visual question into a search

Start with a change visible at the intended distance. “When was this park founded?” can yield a law, a design and a ceremony. “In which year can the camera first see a walkable strip, young trees, then a continuous canopy?” leads to earthworks records and dated aerials. Keep separate rows for each.

- Search in the local language with former street names, alternate spellings, historic names, institutions, catalogue numbers, architects and photographers. Try the local equivalents of *excavación, memoria, sondeo, ficha de protección, planta, alzado, sección, vuelo histórico, fototeca, plano general, replanteo, recepción de obras, derribo, restauración*. Follow references into figures, captions, plan legends, scales and minutes. A catalogue thumbnail may crop the very edge needed.
- Divide the work by overlapping questions. Archaeology supplies deposition, occupation and ground levels. Building history supplies surveyed fabric, plans and phases. Civil engineering supplies water, roads, reclamation and planting. Give each stream the same anchors and time bounds. Reconcile contradictions before accepting meshes.
- Find a pair of views bracketing each major change. Use contemporary works photos for scaffolding, surviving survey plans for footprint, sections for height and camera-matched obliques for silhouette. A photo reproduced in several catalogues counts as one observation. Check negative numbers, crops, mirrors, reused postcards, placeholder dates and EXIF if present.
- Record observation or exposure, publication, access and intended screen dates separately. Preserve the source URL, archive and shelf mark, page or sheet, author, viewing direction and local file hash. Keep the unaltered original separate from crops and tracings. Note reuse terms, required credit and whether it can appear in the deliverable.
- When a layer, coverage or API responds successfully, inspect its contents. An HTTP success may contain an XML error, all-black water, an incomplete JSON response or a warning. Decode images, check dimensions, extrema and geotags, validate feature counts and named controls, and compare a second survey. Cache valid responses and request parameters before proceeding.

Use one row per consequential claim. A compact ledger might use these fields.

| Claim and phase | Source locator and dates | What is visible or measured | Inference and competing evidence | Scene impact and test | Rights |
| --- | --- | --- | --- | --- | --- |
| First planting | Works register entry and first dated view | Sparse crowns and visible façades | Species unknown, approval predates planting | Sapling group after fill, compare occlusion at street and high views | Private plate, keep credit |

Mark evidence **measured**, **documented**, **inferred**, **illustrative** or **unresolved** per property. A measured footprint can carry an inferred height. Keep disagreements with reasons for preferring one account. A proposal establishes intent. A dated site photograph can support the installed part. A later completion report may apply to only one component. Unknown or unexcavated parcels can remain inhabited. Prefer a range, wider view or omitted insert when evidence cannot support close detail.

## One survey frame across dates

1. Choose a suitable local projected CRS in metres. Record horizontal and vertical datums, local origin, axis order, convergence angle and water reference. For geographic vectors request longitude then latitude explicitly, e.g. pyproj with `always_xy=True`. Check WMS version and CRS axis order separately. Subtract the projected origin before converting to float32. Rotate vectors by the grid-to-true angle and use the inverse rotation when sampling elevation.
2. Get a fine elevation grid for the centre and a coarser one beyond the visible skyline. Read the actual affine transform, nodata and raster dimensions. For a north-up raster with upper-left edge (E0,N0), pixel spacings dx,dy positive, continuous indices at a ground point are `column=(E-E0)/dx−0.5`, `row=(N0-N)/dy−0.5`. For a rotated raster invert its full affine. Confirm by projecting several known points both ways.
3. Check heights across the overlap before blending. A constant shift calls for checking origin, datum and units first. Interpolate the coarse boundary onto fine vertices, taper the last few fine rows to it and tuck the unused overlap below the visible surface. Inspect grazing reverse views and a lit side profile. Never use a blend to hide an unresolved survey offset.
4. Request historical orthophotos at identical bounds, CRS and output grid. Compare stable ground features across epochs. Account for roof displacement, true native resolution, flight date ranges and missing strips. A broad satellite pass can check land use and ridge cover. Reserve fine roof or street claims for adequately resolved evidence.
5. Repair invalid vector rings and inspect holes and multipolygons. Deduplicate overlapping extracts by ID. Exclude landmark footprints before generating surrounding blocks. Check lots against the historic street network, river, shore and known open space **for that date**. Watch for a later boulevard silently cutting through ancient fabric.

## Fitting a paper map

Use the uncropped scan, note its dimensions and read the map's own scale bar. Sample stable, well-separated landmarks across the working area. Prefer multiple independent ground checks outside the fit. Do not mix image sizes, trace a vanished shoreline as its own control or fit an oblique as a plan.

From the skill folder, run `python3 scripts/fit_plan.py plan.json`. The standard-library helper fits translation, rotation and uniform scale by least squares. The following synthetic input uses upper-left pixel coordinates followed by local east and north in metres. Optional checks are withheld from the fit. Traces are pixel pairs.

```json
{
  "controls": {"A": [0,0,10,20], "B": [100,0,60,20], "C": [0,100,10,-30]},
  "checks": {"D": [100,100,60,-30]},
  "traces": {"shore": [[10,10],[80,40]]}
}
```

Expect 0.5 m per pixel, zero rotation, zero check error and trace points (15,15) and (50,0). Report individual residuals in metres as well as RMS. Inspect the direction of misalignment across the sheet. Test for a mirrored scan, warped paper, wrong landmarks or altered plazas before considering a more flexible fit. Keep local residuals and outlying uncertainty distinct. Tiny errors inside a cluster cannot establish the position of a remote mole. Check extrapolation against other surveys. For unmatched photographs use labelled side-by-side comparisons, with explicit differences in date, projection and vantage.

## Reconstruct the ground before the skyline

Keep stable relief shared. Derive separate dated surfaces for palaeoshore, river mouth, alluvial accretion, constructed fill, street levels, burial and excavation. Use wall segments, cores, beach deposits and dated quay edges as local constraints. Draw alternate profiles where reconstructions compete. Model tidal range only if supported. Constrain water traffic against the changing wet polygon. A later pier, an old trading beach and a proposed harbour are distinct objects.

Before leaving research, record which surfaces and elevations are proxies, the minimum and maximum plausible dates, unresolved source conflicts, missing views and the comparison each milestone must pass. Preserve the exact input extracts. Re-querying a current mapping service can change the city.

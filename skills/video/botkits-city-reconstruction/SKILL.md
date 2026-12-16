---
name: botkits-city-reconstruction
description: Use this when you want to reconstruct a city or landmark in 3D from maps, terrain and historical evidence. Build a dated Blender scene and plan a film. Mark guesses where sources run out.
license: MIT
---

# Historical city reconstruction

Start by identifying the requested result. A source study can end with a defensible map and unresolved questions. A film commission continues through the edit, sound, render, playback and handoff. For restoration, check surviving files before rebuilding.

- For a worked example, see [Málaga at sunset](references/malaga.md). Run the [Blender starter](scripts/city.py) with the sample there before replacing it with local survey data.
- For **new research**, use [evidence and registration](references/evidence.md) to turn documents into dated model constraints. Use [the map fitter](scripts/fit_plan.py) for approximately planimetric scans with surveyed controls.
- For **building, directing, rendering or resuming**, use [production and verification](references/production.md). Adapt the reference implementation to the chosen site, hardware and brief.

## Decide what the viewer should discover

Read the entire brief and record site bounds, period, camera restrictions, output format, available compute, permitted costs and existing work. For a new film, choose a few changes the viewer can see from a returning viewpoint. A boat route becoming dry land, an ancient structure disappearing and reappearing, or a changing ridge silhouette gives time a visible scale. Define a stable landmark, an event and before/after evidence for each. Check the first and last composition before investing in detail.

For a long local build, check disk, RAM, Blender and the requested GPU backend at the outset. Benchmark cold and warm frames. Retain the requested rendering path unless the brief permits a change. Save versioned work, evidence and the next verified command where the next session can find them. On resumption, inspect active jobs, revisions and logs before launching another process.

## Connect evidence to geometry

1. Research in the local language and follow catalogue entries to plans, excavation reports, original photographs and dated works records. Split research by geographic or historical question when useful and permitted. Reconcile results on one map and timeline.
2. Keep a decision register with the source, depiction date, scale, viewpoint, rights, visible fact, inference, uncertainty and affected object or frame. Keep design, construction, use, abandonment, excavation and restoration distinct. A later view may control an axis while giving no evidence for an earlier elevation.
3. Establish local metric coordinates, true north, vertical datum and stable anchors. Fit historical shorelines, ground, street grades and property lines by era. Account for distortion and missing data. Let weaker evidence change the framing, precision and caption.
4. Build real geometry for visible structures, terrain and water edges. Date components individually. Retain inherited fabric across political transitions, stagger physically supported construction and remove elements in plausible order. Mark proxy parcels and invented details. Use repeatable seeds and preserve survey inputs.
5. Keep camera, captions, visibility, moving objects and audio on one frame clock. Lock the comparison camera, preserve occlusion and use other views to reveal what it hides. Check all dates with a full animatic before committing to expensive renders.

## Review and deliver

At every historical milestone save a numbered editable state, film angle, locked comparison, reverse angle and labelled reference. Log the discrepancy, fix, recheck and residual uncertainty. Test transitions in motion. Inspect both native and delivery renderers if different. Expose which one produced each output.

Render in recoverable units. Verify restored pixels before reclaiming scratch space. Reopen checkpoints, test a clean rebuild, decode the complete outputs, inspect cuts and play the final mix. Report what actually passed, what was sampled, and any missing evidence or unmet quality targets. A technically valid encode cannot establish a historical claim.

Deliver the requested formats with source paths, credits, rights restrictions, limitations and tested commands. Preserve earlier editions. Keep private reference material separate from shareable outputs. Prior publication and cleanup decisions apply only to the recorded project and confer no authority to publish or remove files in a future job.

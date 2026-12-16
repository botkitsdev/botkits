# Málaga at sunset

I wanted the Roman theatre, the cathedral and the Mediterranean in one shot. From some points on the hill the fortress hid the seats. I compared five views and used two of them as the ends of an eight-second pullback.

## Try the camera move

From the skill folder, run this with Blender on your PATH. Choose a new output file.

```sh
blender -b --factory-startup --python-exit-code 1 -P scripts/city.py -- references/site.json test.blend
```

Open the file in camera view. Scrub frames 1, 96 and 192. The boxes in [site.json](site.json) only test composition. The camera settings come from the film. The rectangles and heights are illustrative. This starter omits the detailed city mesh, Metal renderer and music.

## Bring your own city

1. Pick a local origin. Use metres east, north and up. Record the projection and height datum. For a scanned map, run the [registration example](evidence.md) with Python 3. Check independent errors against the smallest feature you want to show.
2. Copy the fitted traces_m into a new site JSON file. Use simple building polygons without holes. Exclude open paths like the sample shoreline. Give each footprint a matching levels entry with base elevation and height. Add a sources dictionary keyed by footprint name with dates and source links.
3. Replace both views. Each contains the camera XYZ, target XYZ and lens in millimetres on a 36 mm sensor. Aim just above the landmark to leave room for the skyline. Test intervening roofs and hills through the whole move.
4. Replace blocks with terrain, stepped seating, wall openings and street furniture in separate collections. Check people against door heights. Keep contact shadows tight around feet. Look for halos by comparing frames with occlusion enabled and disabled.
5. The film used Blender and Python for scene work, a custom Metal renderer for the sunset and water, and FFmpeg for the edit. The solar path was chosen for composition. For a dated reconstruction calculate it from the site and time. Use [production checks](production.md) before export.

## Evidence and credits

The [archaeological site guide](https://www.juntadeandalucia.es/aaiicc/enclaves/enclave-arqueologico-teatro-romano-de-malaga) and [municipal record](https://www.malaga.eu/la-ciudad/instalaciones-y-espacios/detalle-de-la-instalacion/?id=1181) inform the theatre setting. The project used [IGN terrain](https://datos.gob.es/es/catalogo/e00125901-spaignmdt) and PNOA orthophotos to check the slope, shoreline and street alignment. The sky, pedestrians and many façades are interpretations.

Film data credits include [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL, and MDT © Instituto Geográfico Nacional de España, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), scne.es. PNOA © Sistema Cartográfico Nacional. Obtain local data under its own terms.

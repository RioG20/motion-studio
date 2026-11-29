---
name: 13-style-geo-map-story
description: >-
  Documentary Geo-Map Storytelling visual style for HyperFrames (Johnny Harris,
  RealLifeLore, and viral viral map-explainer aesthetic): real Esri satellite or
  Carto dark basemaps, pixel-exact Natural Earth and historical empire GeoJSON
  overlays, animated cutout satellite landmasses that split/slide/rotate over
  the ocean, animated dashed routes and curved arrows, live ticking era/year
  counters, visual metaphor icons pinned to coordinates, 3D Globe-from-Space
  dives (bake-basemap.mjs), and 3D terrain flyovers. Use for history, Islamic
  history, geology, geopolitics, geography, travel, or route-based explainers.
---

# Style 13 — Geo-Map Documentary & Stage-Based Storytelling

Turns geographic, historical, geological, or geopolitical stories into viral high-retention map explainers — built 100% deterministically inside HyperFrames using real satellite imagery, real vector coastlines/borders, and smooth GSAP camera choreography.

## 1. Visual Grammar (The 7 Core Ingredients)

1. **Real Imagery First (Never Flat Cartoon Maps)**:
   - Use **Esri World Imagery** (`satellite`) for moody ocean + real terrain/coastlines, or **Carto Dark** (`dark`) for high-contrast geopolitical/economic data.
   - Always include small subtle imagery attribution (`Esri, Maxar` or `© CARTO, © OSM`) with `data-layout-ignore` so it never triggers text-size lint.
2. **Cutout Satellite Landmasses (Split / Slide / Rotate)**:
   - Use `scripts/fetch_map_plate.py --cutout` to clip any country, island, or tectonic block directly out of the real satellite plate along its exact coastline polygon (`RGBA PNG` or SVG `<clipPath>`).
   - Animate landmasses moving, splitting, rotating, or lifting with crisp `2–3 px` white outlines and soft drop shadows.
3. **Ghost Outlines, Territory Fills & Spotlights**:
   - Yellow dashed ghost paths (`stroke-dasharray: 12 10`) show former coastlines, borders, or empires.
   - Translucent colour-coded polygon fills (`#EF4444`, `#38BDF8`, `#F59E0B`, `#22C55E` at `0.32–0.45` opacity) highlight contrasting regions; add crisp white focus rings or red `✕` / green `✓` verdict marks.
4. **Live Ticking Era / Year Counter Pill**:
   - Bold dark glass pill with high-contrast accent border (e.g., gold `#FACC15`) ticking dynamically on timeline `t` (`منذ 20 مليون سنة` → `15 مليون سنة`, or `1 هـ` → `8 هـ`, or `1453 م`) so viewers feel historical progression visually.
5. **Animated Routes, Curved Arrows & Colour-Coded Pills**:
   - Draw trade routes, migrations, expeditions, or rotation arcs smoothly via GSAP `stroke-dashoffset` (`length -> 0`), paired with compact rounded Arabic pills matching the arrow's exact colour.
6. **Simple Visual Metaphors Pinned to Map Coordinates**:
   - Drop crisp iconic metaphors right on the map where they happen (opening double-doors for a tectonic split, rotating magnetic compasses for paleomagnetic proof, translucent blue ocean fill + wave badges for flooding, volcano icons, ships/caravans).
7. **Cinematic Camera Choreography + Unobstructed Captions**:
   - Wrap the basemap + SVG overlays inside one `#map-stage` container and ease smooth zooms/pans (`scale` + `x/y`, `power2.inOut`) to focus on straits, seams, or cities, then pull back for the final big-picture payoff.
   - On `9:16` Shorts, place crisp single-line Arabic captions (with strong dark outline/shadow) in the **upper safe zone** (`y: 295..380`) so the center map stays 100% clear!

## 2. Two Complementary Production Pipelines

| Pipeline | Best For | Engine |
| :--- | :--- | :--- |
| **A — High-Res Map Plate + Cutout Landmasses + Historical Borders** | Stage-by-stage explainers, moving/splitting islands/empires, routes, zooms, Shorts & long docs (works immediately with Python + PIL, zero browser overhead). | `scripts/fetch_map_plate.py` (Esri/Carto tiles + Natural Earth / `aourednik/historical-basemaps` GeoJSON) → `map_plate.png` + `map_vectors.json` + cutout PNGs. |
| **B — 3D Globe-from-Space Dive (`PROJECTION=globe`)** | Opening shot zooming from Earth in a starfield down to a specific country, strait, or city street. | HyperFrames built-in `scripts/bake-basemap.mjs` (MapLibre GL JS + Chrome + `puppeteer-core`) → all-intra MP4 + `<NAME>-coords.json`. |
| **C — 3D Pitched Mountain/Terrain Flyover (Optional)** | Dramatic mountain ridges, valleys, or battles over rugged topography. | MapLibre GL JS + free AWS Terrarium DEM (`elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`) + Esri satellite + hillshade baked via headless Chrome. |

## 3. Running `fetch_map_plate.py` (Pipeline A)

Fetch a deterministic offline map plate + pixel-accurate SVG vector paths + optional cutout landmass PNGs in one command:
```bash
python "<SKILL_DIR>/scripts/fetch_map_plate.py" \
  --center "135.5,36.5" --zoom 5 --size 1080x1920 --style satellite \
  --countries "Japan,South Korea,North Korea" \
  --points "tokyo:139.69,35.68;seoul:126.98,37.56" \
  --cutout "Japan" --out-dir 03-video/assets/map
```
- Supports `--scale 50m|10m` (`10m` for ultra-crisp zoomed-in islands/straits) and `--geojson <path_or_url>` for **historical empires** from `aourednik/historical-basemaps` (see [references/historical-datasets.md](./references/historical-datasets.md)).
- Outputs `map_plate.png`, `map_vectors.json` (SVG `<path d="...">` + projected point `(x, y)` pixels + bounding boxes), and `cutout_<Country>.png` (RGBA transparent satellite cutouts ready to animate independently!).

## 4. Historical Accuracy & Source Verification

- **Always pair with `08-core-sources` (Tier 2)** for historical dates, empire extents, geological timelines, distances, and city coordinates — never invent historical years or inaccurate borders.
- Read [references/geo-map-template.md](./references/geo-map-template.md) for the complete HyperFrames map composition template (cutout landmass animation, ticking year counter, SVG route draw-on, and camera zoom) and [references/historical-datasets.md](./references/historical-datasets.md) for verified open-source GeoJSON & historical empire URLs.

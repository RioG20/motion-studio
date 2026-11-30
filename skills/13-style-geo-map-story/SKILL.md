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

## 2. Three Flexible Camera & Map Pipelines (Creative Freedom — Never Lock to Space!)

**Important Creative Freedom Rule:** Do **NOT** force every geo-map video to open from Space (`3D Globe`). Choose the camera style that best serves the story — or combine multiple perspectives seamlessly:
- **Flat Aviation / Tactical Map (`pitch: 0°`)**: Like an aircraft flight-display or military command radar (clean horizontal flat map with grid coordinates, compass rose, radar sweeps, and crisp vector overlays) — ideal for battles, trade routes, real estate plots, or modern geopolitics.
- **2.5D / 3D Drone Terrain Perspective (`pitch: 55°–72°` + dynamic `bearing` orbit)**: Fly *inside* the map and tilt the camera to reveal real 3D mountains, ridges, and valleys using AWS Mapzen Terrarium DEM elevation, orbiting around key hills or flanking maneuvers!
- **3D Globe-from-Space Dive (`PROJECTION=globe`, Optional)**: Use only when global/continental scale genuinely elevates the hook.
- **Live JavaScript Tactical & Motion Layers**: Composite deterministic JS/Canvas/SVG/Three.js animations (army formations, archer firing arcs, sweeping flanking arrows, radar waves, 3D shields, particles) locked pixel-sharp to every frame via `coords_per_frame.json`!

| Pipeline | Best For | Engine |
| :--- | :--- | :--- |
| **A — High-Res Flat Map Plate + Cutout Landmasses + Historical Borders** | Stage-by-stage explainers, moving/splitting islands/empires, flat tactical routes, Shorts & long docs (fast Python + PIL, zero browser overhead). | `scripts/fetch_map_plate.py` (Esri/Carto tiles + Natural Earth / `aourednik/historical-basemaps` GeoJSON) → `map_plate.png` + `map_vectors.json` + cutout PNGs. |
| **B — 3D Globe-from-Space Dive (`PROJECTION=globe`, Optional)** | Optional opening shot zooming from Earth in space down to a country or region. | HyperFrames built-in `scripts/bake-basemap.mjs` (MapLibre GL JS + Chrome + `puppeteer-core`) → all-intra MP4 + `<NAME>-coords.json`. |
| **C — 2.5D/3D Drone Terrain Flyover + Historical-Relief Mode (`bake_terrain_drone.mjs`)** | Battles over real mountain ridges, valleys, coastal real estate drone reveals, dynamic `pitch` (`0° → 60°`) and `bearing` (`360°` orbit) moves with per-frame 3D terrain-locked JS overlays! Supports **`style: "historical-relief"`** (pure ancient roadless 3D DEM relief + parchment hillshade — ZERO modern highways/cities!) AND **`style: "satellite"`** (modern real-world satellite for cinematic Modern→Historical Time-Erosion reveals!). | `scripts/bake_terrain_drone.mjs --config camera_plan.json` (MapLibre GL JS v5 + free AWS Terrarium DEM + `color-relief` + Esri satellite/Carto dark + hillshade) → all-intra MP4 (`-g 1`) + `coords_per_frame.json` (exact 3D screen `(x, y)` per landmark on EVERY frame!). |
| **D — Full Cinema Blender 3D Battle / Terrain Diorama (`Blender 5.x + Cycles OptiX / EEVEE`)** | Highest-craft flagship historical battles, Western canyons, mountain sieges, or architectural/real-estate hero showcases requiring photoreal `Cycles OptiX` GI, scanned `Poly Haven` 2K/4K PBR textures + sunset HDRI + 3D GLTF boulders (`scripts/fetch_polyhaven_assets.py`), volumetric dust/mist, sculpted 3D cavalry/banners/villages, and cinema DOF bokeh. | `scripts/fetch_polyhaven_assets.py` (CC0 HDRI/PBR/GLTF) + `AWS Terrarium 16-bit DEM` → headless `blender -b --python ...` (`CYCLES OPTIX` or `BLENDER_EEVEE`, `AgX High Contrast`, `world_to_camera_view` JSON) → all-intra MP4 composited with crisp Arabic RTL overlays & optional 2.5D "Heart of the Battle" matte plates (via `image-generator` or local `C:\AI\WanGP` `FIBO 2` / `MOSS`). |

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

## 4. Pre-Flight Creative Questions & Mode Matrix (When Directing a New Map Video)

Before building a geo-map project (unless the user explicitly requested full autonomous mode), ask up to **3 concise questions** so the camera language matches the story:

1. **زاوية البداية والمنظور (Opening Perspective — Never Default-Lock to Space!)**:
   - **خريطة مسطحة تكتيكية (`Flat Aviation / Tactical`, `pitch: 0°`)** — مثل شاشة الطائرة أو خريطة القيادة الاستراتيجية.
   - **تضاريس ثلاثية الأبعاد بمنظور درون (`2.5D / 3D Drone Terrain`, `pitch: 55°–72°` + `bearing` orbit)** — لإبراز الجبال والأودية والالتفافات الميدانية أو الإعلانات العقارية.
   - **غوص من الفضاء (`3D Globe`, اختياري)** — فقط عندما يخدم البعد القاري أو العالمي.
2. **عمق الاستعراض من قلب الحدث (`In-Scene Immersion`)**:
   - **خريطة تكتيكية + محاكاة JavaScript حية (`Canvas / SVG / Three.js`)**: تشكيلات جيوش، أسهم رماة قوسية، موجات رادار، التفاف فرسان، حدود قطع أراضٍ ومسافات.
   - **هجين مع لقطة خاطفة من قلب الميدان (`Heart-of-Event Cutaway`)**: إدماج لوحة تاريخية/جوية `2.5D` أو مقطع فيديو قصير (عبر `Veo / WanGP / image-generator`) عند ذروة الحدث ثم العودة السلسة للخريطة ثلاثية الأبعاد.
3. **طابع الخريطة (`Map Aesthetic`)**:
   - **أقمار صناعية + تظليل تضاريس (`Satellite + DEM Hillshade`)** للغزوات والتاريخ والعقارات.
   - **رادار تكتيكي داكن (`Tactical Dark`)** للتحليل الجيوسياسي والعسكري.
   - **خريطة طيران فاتحة (`Aviation Light`)** للرحلات والمسارات والتقارير الاقتصادية.

## 5. Mandatory Battle & Historical Map Quality Rules (Hard Lessons Learned)

1. **Historical Era Integrity — Time-Erosion Reveal (`مراعاة الفروق الزمنية`)**:
   - **NEVER** leave modern 2026 asphalt highways, roundabouts, and concrete city blocks underneath a pre-modern historical battle (e.g., Battle of Uhud `3 AH / 625 CE`, medieval empires, ancient expeditions)!
   - **Best-in-Class Documentary Pattern**: Start briefly (`3–6 s`) on **Modern Satellite (`اليوم / 2026`)** so viewers recognize the real place today, then trigger a **Cinematic Time-Erosion Wipe (`تآكل زمني`)** — an organic burning/eroding parchment noise mask sweeping outward across the exact same camera coordinates — that strips away modern roads & buildings to reveal **`style: "historical-relief"`** (pure ancient roadless 3D DEM topography & parchment hillshade) while the era counter ticks backward (`٢٠٢٦ م ← ٣ هـ / ٦٢٥ م`)!
2. **Battlefield Clear-Center Rule (`عدم تغطية ساحة المعركة بالكلام`)**:
   - On `9:16` Shorts (`1080×1920`), the **center action zone (`y: 480..1280`) belongs exclusively to the map & moving units**.
   - **NEVER** place large opaque callout cards across active troop movements, hills, or flanking paths. Keep map labels ultra-compact (`font-size: 24–26 px`), cleanly offset from unit blocks, and place any explanatory strip strictly in the **top HUD (`y: 345..415`)** or leave the narrative to the top captions so the battle stays 100% unobstructed!
3. **Zero Black Horizon / Behind-Mountain Tile Gaps**:
   - Never use pure `#000`/`#070d12` background behind desert/mountain 3D DEM terrain; match `bgColor`, `skyColor`, and `fogColor` to the warm terrain haze (`#c2a880` / `#877660`), keep `pitch <= 60°` and `terrain.exaggeration` around `1.6–1.85`, and let `bake_terrain_drone.mjs` pre-warm intermediate tiles along the full camera path before recording frame 0.

## 6. Historical Accuracy & Source Verification

- **Always pair with `08-core-sources` (Tier 2)** for historical dates, empire extents, geological timelines, distances, and city coordinates — never invent historical years or inaccurate borders.
- Read [references/geo-map-template.md](./references/geo-map-template.md) for the complete HyperFrames map composition template (cutout landmass animation, ticking year counter, SVG route draw-on, and camera zoom) and [references/historical-datasets.md](./references/historical-datasets.md) for verified open-source GeoJSON & historical empire URLs.

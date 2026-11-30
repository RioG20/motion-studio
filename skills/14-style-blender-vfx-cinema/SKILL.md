---
name: 14-style-blender-vfx-cinema
description: >-
  Full Hollywood-grade Blender 5.x Cinema and Visual Effects (VFX) skill for
  HyperFrames Arabic and bilingual videos. Delivers silky 60 fps motion (native
  EEVEE Next 60 fps or Cycles OptiX 30 fps with local AI optical-flow RIFE
  interpolation to 60 fps), real rigged and animated 3D characters and crowds
  (GLB/FBX/Mixamo plus Geometry Nodes), Poly Haven CC0 4K PBR/HDRI/3D asset
  automation, multi-pass Hollywood Compositor (Ambient Occlusion, Mist Pass,
  Fog Glow, and AgX grading), volumetric smoke/dust/fire and stylized blasts
  (OpenVDB/Mantaflow), Camera Shakify realism, and live-action 3D VFX
  compositing (vertical 9:16 and 16:9 camera tracking, Shadow Catcher, and
  MatAnyone/SAM 3 foreground rotoscoping).
---

# Style 14 — Blender 5.x Cinema & Visual Effects (VFX) Studio

Produces Hollywood-grade 3D worlds, animated rigged characters/crowds, volumetric dust/smoke/fire, stylized VFX blasts, and live-action 3D compositing in Blender 5.x (`BLENDER_EEVEE` / `CYCLES OPTIX`), handing crisp `60 fps` all-intra plates + 3D screen coordinates to HyperFrames for Arabic RTL overlays (`07-core-arabic-rtl`).

## 1. Scope & Clean Separation from Other 3D Skills

| Skill | Use When | Engine |
| :--- | :--- | :--- |
| **`14-style-blender-vfx-cinema`** | Full 3D cinematic environments, historical epics with rigged moving characters/cavalry/crowds, volumetric smoke/dust/fire (`OpenVDB`), stylized anime/cinema blasts, Hollywood multi-pass Compositor lookdev, or 3D VFX tracked into real camera footage (`9:16` / `16:9`). | Blender 5.x (`BLENDER_EEVEE` / `CYCLES OPTIX`) + `RIFE` `60 fps` + HyperFrames |
| **`13-style-geo-map-story`** | Documentary maps: flat aviation/tactical maps, MapLibre `DEM` drone flyovers, Modern → Ancient Time-Erosion transitions, historical borders/cutouts, and real-estate/route maps. | MapLibre GL + `bake_terrain_drone.mjs` + HyperFrames |
| **`10-style-pro-3d`** | Lightweight web-native photoreal product reveals (watches, bottles, cars from `.glb`), `Gaussian Splats` captured from phone video, or brief browser-rendered 3D sections. | Three.js + `three-gpu-pathtracer` + Spark |

## 2. The 60 fps Smoothness Mandate (Zero Choppy 15/24 fps Motion)

Dynamic 3D camera sweeps, drone dives, character animation, and VFX shots must deliver **silky `60 fps`** motion (minimum `60 fps` final delivery; **never** step-duplicate `15 fps` to `24 fps`):
- **Tier A — Fast Native `60 fps` (`BLENDER_EEVEE`)**: Render natively at `60 fps` using Blender 5.x EEVEE Next with raytraced shadows, `AO`, Poly Haven `HDRI`, `Camera Shakify`, and the Hollywood Compositor. Ideal for long cuts and rapid iteration.
- **Tier B — Photoreal `Cycles OptiX → 60 fps`**: Render `CYCLES` (`OPTIX` GPU + `OPTIX` AI Denoiser + `Adaptive Sampling`) natively at `30 fps`, then double smoothly to **`60 fps`** via local GPU optical-flow (`RIFE` / `Practical-RIFE` on RTX 5060) before all-intra `-g 1` H.264 encoding for HyperFrames.
- **Mandatory 6-Frame Preview Gate**: Always render a fast `6-frame` preview sheet (`--preview`) across key story beats and inspect it visually **before** launching any full sequence render.

## 3. The 6 Core Production Pillars

### Pillar 1 — Real Rigged Characters & Animated Crowds
- **No Primitive Cubes for Hero Shots**: For battles, cavalry, soldiers, vehicles, or hero subjects, source real rigged `.glb` / `.fbx` models (e.g., **Mixamo**, **Sketchfab CC0**, **Poly Haven**, or user-provided assets) stored in the shared local 3D asset library (`C:\AI\Motions\assets_3d\`, overridable via `brand.md`).
- **Crowd Instancing**: Scatter animated squads/regiments along terrain slopes via `Geometry Nodes` (`Sample Nearest Surface` / height raycast) with randomized per-instance animation time offsets (`offset = seed * phase`) and distinct per-object material links (`slot.link = 'OBJECT'`) so opposing armies never march in robotic lockstep or overwrite faction colors.

### Pillar 2 — Photoreal Worlds, Terrains & Installed Blender 5.3 Extensions
Reuse installed official Blender extensions (`Edit > Preferences > Get Extensions` / CLI):
- **Terrains & Geography**: `erosion_terrain_extension` (hydraulic canyon/ridge erosion), `pterrain` / `srtm_terrain_importer` (real-world elevation), `BlenderGIS` / `Blosm` (when OpenStreetMap roads/buildings are required).
- **Foliage & Scattering**: `Bagapie` (Geometry Nodes scatter & ivy), `modular_tree` + `sapling_tree_gen` (rigged trees with wind sway), `GScatter`.
- **Camera, Sky & Lighting**: `camera_shakify` (captured handheld/helicopter motion weight), `add_camera_rigs` (crane/dolly), `easy_clouds` (volumetric clouds), `dynamic_sky`, `sun_position`.
- **Poly Haven CC0 Auto-Fetcher**: Automatically download `2K`/`4K` scanned `PBR` textures (`Diffuse`, `nor_gl`, `Rough`, `Displacement`), sunset/dawn `HDRI` domes, and photoscanned `GLTF` rocks/trees via `../13-style-geo-map-story/scripts/fetch_polyhaven_assets.py`.

### Pillar 3 — Hollywood Multi-Pass Compositor ("Viewport → Final Render" Magic)
Never deliver raw dry viewport renders. Always enable the Blender Compositor pipeline documented in [references/hollywood-compositor.md](./references/hollywood-compositor.md):
1. Enable `view_layer.use_pass_ambient_occlusion = True` (grounds crevices, feet, hooves, rocks, and tents in deep contact shadows).
2. Enable `view_layer.use_pass_mist = True` (adds atmospheric golden-amber or cool-slate depth haze over distant mountains).
3. Add **Glare (`FOG_GLOW`)** for natural sunrise rim, campfire hearths, gunfire flashes, and energy blasts.
4. Add subtle **Lens Distortion** (`dispersion ~0.003–0.005`), soft vignette, and **`AgX` (`AgX - High Contrast` or `Medium High Contrast`)** color management.

### Pillar 4 — Volumetric VFX (Dust Storms, Campfire Smoke, Fire & Stylized Blasts)
- Use `Principled Volume` + `OpenVDB` / `Mantaflow` smoke caches (stored cleanly inside `assets_3d/vdb/`) for rolling valley dust clouds, campfire smoke trails rising from tents, and backlit sunset silhouettes.
- For stylized energy/impact VFX (`anime blast`, magic shockwaves, dramatic battle strikes), layer Fresnel rim shaders, animated noise displacement spheres, volumetric shockwave rings, and Compositor `FOG_GLOW` + `Camera Shakify` impact jolts.

### Pillar 5 — Live-Action 3D VFX Compositing (`9:16` Vertical & `16:9` Horizontal)
For inserting 3D characters, vehicles, explosions, or holographic HUDs into real phone/camera video:
1. **3D Camera Track**: Solve camera motion inside Blender's Movie Clip Editor (adjusting sensor width/height correctly for vertical `9:16` clips to avoid vertical-track FOV distortion; set solve error `< 1.0 px`).
2. **Lighting & Grounding**: Match scene HDRI + Sun azimuth to the real footage and place a `Shadow Catcher` mesh (`obj.is_shadow_catcher = True` in Cycles) on the ground/table.
3. **Foreground Subject Occlusion**: Use local GPU rotoscoping (`MatAnyone` / `SAM 3` in `C:\AI\WanGP\env` or Blender `Mask` / Corridor Key green-screen pull) so real people/hands pass naturally in front of 3D elements.

### Pillar 6 — Local AI Generation Support & HyperFrames Arabic RTL Handoff
- **Local AI Assets (`C:\AI\WanGP`)**: Optionally leverage local `FIBO 2`, `MOSS Image / Edit HQ`, or `WanGP MCP` alongside `image-generator` to craft custom sky domes, displaced heightmaps, PBR decals, or brief `"Heart of the Battle"` cutaway plates.
- **HyperFrames Contract**: Render from Blender to an all-intra `60 fps` H.264 MP4 (`-g 1`) + `world_to_camera_view` per-frame screen JSON, then composite crisp **HTML/CSS Arabic RTL** unit pins, stage pills, word-by-word captions, `-14 LUFS` voiceover, and real studio Foley SFX inside HyperFrames (`07-core-arabic-rtl`). Never extrude 3D Arabic text inside Blender when crisp HUD callouts are needed.

## 4. Pre-Flight Creative Consultation (Max 3–4 Arabic Questions)

Unless running in autonomous no-stops mode, ask concise Arabic questions before building:
1. **نوع اللقطة والإنتاج:** عالم سينمائي كامل ببليندر (معركة تاريخية / ملحمة بشخصيات وخيول) أم دمج مؤثرات `VFX` داخل فيديو مصوّر بكاميرا حقيقية أم مؤثر طاقة وانفجار؟
2. **جودة الرندر ومعدل `60 fps`:** سريع وأصلي بـ `EEVEE Next 60 fps` أم فوتوريالستيك بـ `Cycles OptiX 30→60 fps`؟
3. **مصدر الشخصيات والأصول:** استخدام مجسمات متحركة حقيقية من مكتبة `assets_3d/` (`Mixamo / GLB`) أم تحميل أصول جديدة لهذه اللقطة؟
4. **الأجواء والمزاج البصري:** غبار غروب ذهبي أحمر، ضباب فجر، ليل بنيران مخيم، أم مطابقة إضاءة التصوير الواقعي؟

## 5. Mandatory Blender 5.x Gotchas (Never Repeat These Bugs)

- **Render Engine Enum**: Blender 5.x uses `"BLENDER_EEVEE"` (not `"BLENDER_EEVEE_NEXT"`) and `"CYCLES"`.
- **Slotted Actions API**: `action.fcurves` does not exist in Blender 5.x; iterate `action.layers -> strip.channelbag(ad.action_slot).fcurves` instead.
- **Separate Mesh Material Assignment**: Link faction/variant materials per object (`slot.link = 'OBJECT'`) or keep separate mesh datablocks (`HERO_MESH_A` vs `HERO_MESH_B`) so changing one army's color never alters another.
- **AgX Emission Discipline**: Never crank armor/ribbon emission to `5.0–14.0` under `AgX` (it washes colors into pale white/pastel). Keep armor glow `0.15–0.45` and arrow/tracer glow `1.1–2.4`; let the Compositor `FOG_GLOW` handle bloom naturally!

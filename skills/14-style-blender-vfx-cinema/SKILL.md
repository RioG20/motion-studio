---
name: 14-style-blender-vfx-cinema
description: >-
  Full Hollywood-grade Blender 5.x Cinema and Visual Effects (VFX) skill for
  HyperFrames Arabic and bilingual videos. Delivers silky 60 fps motion (native
  EEVEE Next 60 fps or Cycles OptiX 30 fps with local AI optical-flow RIFE
  interpolation to 60 fps), real rigged and animated 3D characters and crowds
  (GLB/FBX/Mixamo/Tripo/Hunyuan3D, Spring Bones, Rokoko, HairMesh + Geometry
  Nodes), Poly Haven CC0 4K PBR/HDRI/3D asset automation, multi-pass Hollywood
  Compositor (Ambient Occlusion, Mist Pass, Fog Glow, and AgX grading),
  volumetric smoke/dust/fire and stylized blasts (OpenVDB/Mantaflow), Camera
  Shakify realism, and live-action 3D VFX compositing (vertical 9:16 and 16:9
  camera tracking, Shadow Catcher, and MatAnyone/SAM 3 foreground rotoscoping).
---

# Style 14 — Blender 5.x Cinema & Visual Effects (VFX) Studio

<p align="center">
  <img src="assets/logo.png" alt="Blender VFX & Cinema Skill Logo" width="128" />
</p>

Produces Hollywood-grade 3D worlds, rigged & animated characters/crowds, volumetric dust/smoke/fire, stylized VFX blasts, and live-action 3D compositing in Blender 5.x (`BLENDER_EEVEE` / `CYCLES OPTIX`), handing silky `60 fps` all-intra plates + 3D screen coordinates to HyperFrames for Arabic RTL overlays (`07-core-arabic-rtl`).

## 1. Scope & Clean Separation from Other 3D Skills

| Skill | Use When | Engine |
| :--- | :--- | :--- |
| **`14-style-blender-vfx-cinema`** | Full 3D cinematic environments, historical epics with rigged moving characters/cavalry/crowds, volumetric smoke/dust/fire (`OpenVDB`), stylized anime/cinema blasts, Hollywood multi-pass Compositor lookdev, or 3D VFX tracked into real camera footage (`9:16` / `16:9`). | Blender 5.x (`BLENDER_EEVEE` / `CYCLES OPTIX`) + `RIFE` `60 fps` + HyperFrames |
| **`13-style-geo-map-story`** | Documentary maps: flat aviation/tactical maps, MapLibre `DEM` drone flyovers, Modern → Ancient Time-Erosion transitions, historical borders/cutouts, and real-estate/route maps. | MapLibre GL + `bake_terrain_drone.mjs` + HyperFrames |
| **`10-style-pro-3d`** | Lightweight web-native photoreal product reveals (watches, bottles, cars from `.glb`), `Gaussian Splats` captured from phone video, or brief browser-rendered 3D sections. | Three.js + `three-gpu-pathtracer` + Spark |

## 2. Two Execution Routes & The Golden Build Rule

- **Route 1 — Interactive Live MCP (`mcp-for-blender` / `blender-mcp-bridge`)**: Connect directly to an open Blender window when iterating interactively on hero proportions, placement, or lookdev (`Blender-MCP-Assembly-Skill` checks overlaps & rotations). *(Only one MCP client session can attach at a time; always save `.blend` first.)*
- **Route 2 — Headless Background Python (`blender -b --python`)**: Default for reproducible `60 fps` animation renders, real DEM terrains, crowd instancing, and unattended builds.
- **Code vs. 3D Generator Rule**:
  - **Use Python / Geometry Nodes** for anything you can **measure with a ruler**: terrain DEMs, fortresses, streets/villages, props, rigs, lights, cameras, and VDB volumes. Never stretch square-ish AI 3D meshes along streets/walls.
  - **Use 3D Generators (`Tripo` / `Hunyuan3D`)** from **flat orthogonal front/side turnaround sheets** for organic sculpted heroes (warriors, horses, creatures), then retopologize/decimate cleanly before rigging.
- **Real Numbers Before Geometry**: Always write a physical dimensions table (`human ~1.75 m`, `warhorse ~1.55 m`, `door ~2.0 m`, `tipi ~4.5 m`) before coding or placing assets so nothing floats or scales absurdly. Build complex hard-surface assets one sub-part per pass.

## 3. The 60 fps Smoothness Mandate (Zero Choppy 15/24 fps Motion)

Dynamic 3D camera sweeps, drone glides, character animation, and VFX shots must deliver **silky `60 fps`** motion (minimum `60 fps` final delivery; **never** step-duplicate `15 fps` to `24 fps`):
- **Tier A — Fast Native `60 fps` (`BLENDER_EEVEE`)**: Render natively at `60 fps` using Blender 5.x EEVEE Next with raytraced shadows, `AO`, Poly Haven `HDRI`, `Camera Shakify`, and the Hollywood Compositor. Ideal for long cuts and rapid iteration.
- **Tier B — Photoreal `Cycles OptiX → 60 fps`**: Render `CYCLES` (`OPTIX` GPU + `OPTIX` AI Denoiser + `Adaptive Sampling`) natively at `30 fps`, then double smoothly to **`60 fps`** via local GPU optical-flow (`RIFE` on RTX 5060) before all-intra `-g 1` H.264 encoding for HyperFrames.
- **Mandatory 6-Frame Preview Gate**: Always render a fast `6-frame` preview sheet (`--preview`) across key story beats and inspect it visually **before** launching any full sequence render.

## 4. The 6 Core Production Pillars

### Pillar 1 — Real Rigged Characters, Mocap, Secondary Physics & Crowds
- **No Primitive Cubes for Hero Shots**: Source real rigged `.glb` / `.fbx` characters (**Mixamo**, **Sketchfab CC0**, **Poly Haven**, or orthogonal **Tripo / Hunyuan3D** retopo meshes in `C:\AI\Motions\assets_3d\`), binding clean per-body-part vertex weights so armor/clothes never stretch or tear on limb movement.
- **Secondary Physics & Stylized Hair**: Use **Spring Bones** (`artellblender/springbones`) for effortless wind flutter on cloaks, torn capes, samurai `Sashimono` banners, tails, and reins; use **HairMesh** for clean non-destructive quad stylized hair.
- **Cause-and-Effect Motion & Retargeting**: Every character motion reacts to an external target or force (dodging, riding a slope, recoil, wind). Capture custom motion via **FreeMoCap**, retarget cleanly via **Rokoko Studio Live**, and polish timing curves with **AnimAide**.
- **Crowd Instancing**: Scatter animated squads via `Geometry Nodes` (`Sample Nearest Surface`) with randomized animation time offsets (`offset = seed * phase`) and per-object material links (`slot.link = 'OBJECT'`).

### Pillar 2 — Photoreal Worlds, Terrains & Installed Blender 5.3 Extensions
Reuse installed official Blender extensions (`Edit > Preferences > Get Extensions` / CLI):
- **Terrains & Geography**: `erosion_terrain_extension` (hydraulic canyon/ridge erosion), `pterrain` / `srtm_terrain_importer` (real-world elevation), `BlenderGIS` / `Blosm` (when OpenStreetMap roads/buildings are needed).
- **Foliage, Texture & Detail**: `Bagapie` (Geometry Nodes scatter & ivy), `modular_tree` + `sapling_tree_gen` (rigged trees with wind sway), `GScatter`; plus `Ucupaint` (layered grime/wear texture painting), `UVgami`, `Material Combiner`, and `Tissue` / `Sverchok` (stored in Skill Memory).
- **Camera, Sky & Studio Lighting**: `camera_shakify`, `add_camera_rigs`, `easy_clouds`, `dynamic_sky`, `sun_position`, and `LeoMoon LightStudio`. Iterate lighting one focused adjustment at a time (`"key light warmer & lower"` / `"boost rim"`).
- **Poly Haven CC0 Auto-Fetcher**: Automatically download `2K`/`4K` scanned `PBR` textures (`Diffuse`, `nor_gl`, `Rough`, `Displacement`), sunset/dawn `HDRI` domes, and photoscanned `GLTF` rocks/trees via `../13-style-geo-map-story/scripts/fetch_polyhaven_assets.py`.

### Pillar 3 — Hollywood Multi-Pass Compositor ("Viewport → Final Render" Magic)
Never deliver dry viewport renders. Enable the Blender Compositor pipeline documented in [references/hollywood-compositor.md](./references/hollywood-compositor.md):
1. `view_layer.use_pass_ambient_occlusion = True` (anchors feet, hooves, rocks & tents in deep contact shadows).
2. `view_layer.use_pass_mist = True` (atmospheric golden-amber sunset or cool dawn depth haze over distant ridges).
3. **Glare (`FOG_GLOW`)** for sunrise rim, campfires, muzzle flashes, and energy blasts.
4. Subtle **Lens Distortion** (`dispersion ~0.003–0.005`), soft vignette, and **`AgX` (`AgX - High Contrast` or `Medium High Contrast`)**.

### Pillar 4 — Volumetric VFX (Dust Storms, Campfire Smoke, Fire & Stylized Blasts)
- Use `Principled Volume` + `OpenVDB` / `Mantaflow` smoke caches (`assets_3d/vdb/`) for rolling valley dust clouds, campfire smoke plumes, and backlit sunset silhouettes.
- For stylized energy/impact VFX (`anime blast`, shockwaves, strikes), layer Fresnel rim shaders, animated noise displacement spheres, volumetric rings, Compositor `FOG_GLOW`, and `Camera Shakify` impact jolts.

### Pillar 5 — Live-Action 3D VFX Compositing (`9:16` Vertical & `16:9` Horizontal)
For inserting 3D characters, vehicles, explosions, or HUDs into real footage:
1. **3D Camera Track**: Solve camera motion inside Blender's Movie Clip Editor (adjusting vertical `9:16` sensor dimensions properly; solve error `< 1.0 px`).
2. **Grounding**: Match scene HDRI + Sun azimuth to the real clip and place a `Shadow Catcher` plane (`obj.is_shadow_catcher = True`).
3. **Foreground Occlusion**: Use local GPU rotoscoping (`MatAnyone` / `SAM 3` in `C:\AI\WanGP\env`) or Blender Mask / key pull so real people/hands pass in front of 3D objects.

### Pillar 6 — Local AI Support & HyperFrames Arabic RTL Handoff
- **Local AI Assets (`C:\AI\WanGP`)**: Optionally use local `FIBO 2`, `MOSS Image / Edit HQ`, or `WanGP MCP` alongside `image-generator` for custom skies, orthogonal turnaround sheets, PBR decals, or brief `"Heart of the Battle"` cutaway plates.
- **HyperFrames Contract**: Export all-intra `60 fps` H.264 MP4 (`-g 1`) + `world_to_camera_view` per-frame screen JSON, then composite crisp **HTML/CSS Arabic RTL** unit pins, captions, `-14 LUFS` narration, and Foley SFX inside HyperFrames (`07-core-arabic-rtl`).

## 5. Skill Memory Vault (Full Repo & Workflow Index)

Read [references/ecosystem-and-memory.md](./references/ecosystem-and-memory.md) whenever you need the full catalog of curated GitHub bridges, character/cloak rigging repos (`springbones`, `freemocap`, `rokoko-studio-live-blender`, `animaide`, `ActionPoser`, `HairMesh`), texture/UV tools (`ucupaint`, `UVgami`, `material-combiner-addon`, `sverchok`, `tissue`), studio lighting (`leomoon-lightstudio`), Unreal/Roblox/3D-print export rules, or detailed 2027 prompting checklists.

## 6. Pre-Flight Creative Consultation (Max 3–4 Arabic Questions)

Unless running in autonomous no-stops mode, ask concise Arabic questions before building:
1. **نوع اللقطة والإنتاج:** عالم سينمائي كامل ببليندر (معركة تاريخية / ملحمة بشخصيات وخيول) أم دمج مؤثرات `VFX` داخل فيديو مصوّر بكاميرا حقيقية أم مؤثر طاقة وانفجار؟
2. **جودة الرندر ومعدل `60 fps`:** سريع وأصلي بـ `EEVEE Next 60 fps` أم فوتوريالستيك بـ `Cycles OptiX 30→60 fps`؟
3. **مصدر الشخصيات والأصول:** استخدام مجسمات متحركة حقيقية من مكتبة `assets_3d/` (`Mixamo / GLB / Spring Bones`) أم تحميل/توليد أصول جديدة لهذه اللقطة؟
4. **الأجواء والمزاج البصري:** غبار غروب ذهبي أحمر، ضباب فجر، ليل بنيران مخيم، أم مطابقة إضاءة التصوير الواقعي؟

## 7. Mandatory Blender 5.x Gotchas (Never Repeat These Bugs)

- **Render Engine Enum**: Blender 5.x uses `"BLENDER_EEVEE"` (not `"BLENDER_EEVEE_NEXT"`) and `"CYCLES"`.
- **Slotted Actions API**: `action.fcurves` is replaced in Blender 5.x by `action.layers -> strip.channelbag(ad.action_slot).fcurves`.
- **Separate Mesh Material Assignment**: Link faction/variant materials per object (`slot.link = 'OBJECT'`) or keep separate mesh datablocks so instanced squads never overwrite each other's colors.
- **AgX Emission Discipline**: Never crank armor/ribbon emission to `5.0–14.0` under `AgX` (causes pastel/white washout). Keep armor glow `0.15–0.45` and tracer glow `1.1–2.4`; let Compositor `FOG_GLOW` create bloom.

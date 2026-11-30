# Blender 3D, VFX & Character Pipeline Ecosystem Memory Vault

Curated open-source GitHub stack, add-ons, and 3D AI methodologies organized for rapid recall inside **`14-style-blender-vfx-cinema`** (and compatible `10-style-pro-3d` / game / web pipelines).

---

## 1. AI-to-Blender Bridges & Scene Assembly

| Tool / Repository | Purpose | When to Load |
| :--- | :--- | :--- |
| **`mcp-for-blender`** (`github.com/ahujasid/mcp-for-blender`) | Official Route 1 live viewport MCP bridge (`N` panel → BlenderMCP → Connect). Supports live scene inspection, viewport screenshots, and Python execution. **Gotcha:** Only one MCP client session can connect to Blender at a time; always save `.blend` before live edits. | Interactive modeling, lookdev iteration, or lighting tweaks while watching the Blender UI. |
| **`blender-mcp-bridge`** (`github.com/seehiong/blender-mcp-bridge`) | Extended 98-tool MCP server exposing granular geometry, material, modifier, and render controls. | When fine-grained tool schemas are preferred over raw `execute_blender_code`. |
| **`Blender-MCP-Assembly-Skill`** (`github.com/ProfRino/Blender-MCP-Assembly-Skill`) | Placement & scale verification discipline: catches floating geometry, inverted rotations, wrong real-world scales, and mesh intersections automatically. | Complex multi-part machines, vehicles, weapons, or multi-prop environments. |
| **Route 2 — Headless Background Python (`blender -b --python`)** | Runs pure headless Blender builds without relying on an open GUI window; exports `.blend`, `world_to_camera_view` JSON, preview strips, and full `60 fps` frame sequences deterministically. | Default production engine for long renders, DEM terrains, batch simulations, and HyperFrames pipelines. |

---

## 2. Character Generation, Rigging, Motion Capture & Hair

| Tool / Repository | Purpose | Notes |
| :--- | :--- | :--- |
| **HairMesh for Blender** (`cgbox.jp/2026/11/23/news-addon-hairmesh/`, by Riel — free `$0` Ko-fi port) | Curve-to-quad stylized anime/hero hair generator directly on head meshes with non-destructive curve tweaking, mirror editing, twist/curl/thickness sliders, and strand splitting/branching. | Ideal for stylized animated characters without brittle hair-particle overhead. |
| **`Spring Bones`** (`github.com/artellblender/springbones`) | Fast spring & bounce secondary motion on any bone chain. | Essential cheap/fast dynamic flutter for torn cloaks, samurai banners (`Sashimono`), capes, hair tails, and reins. |
| **`FreeMoCap`** (`github.com/freemocap/freemocap`) | Free multi-camera / webcam human motion capture outputting skeletal motion. | Recording bespoke actor/fighter movements without expensive suits. |
| **`Rokoko Studio Live Blender`** (`github.com/Rokoko/rokoko-studio-live-blender`) | Free retargeting addon to map FreeMoCap/Mixamo/bvh motion onto any custom rigged character skeleton, clean foot sliding, and fix pose offsets. | Retargeting cavalry riders, duelists, and background infantry squads cleanly. |
| **`AnimAide`** (`github.com/aresdevo/animaide`) | Free Graph Editor helpers for keyframe easing, blending, and curve sculpting. | Polishing snappy animation beats and camera timing. |
| **`ActionPoser`** (`github.com/Arminando/ActionPoser`) | Action-constraint driven rigs where one master control bone drives an entire complex pose/motion cycle. | Rapidly staging repeatable shields, stances, or mechanical deployments. |
| **Character Gen + Retopo Rule** | Draw/generate flat orthographic front/side turnaround sheets first → run organic sculpt generation (**Tripo** / **Hunyuan3D** — note: avoid stretching square-ish AI-3D outputs onto long trains/streets) → retopologize/decimate (e.g., `395k → 80k` triangles) → bind clean per-body-part bone weights (`@0xKense1` rule) so clothes do not tear/stretch when arms raise. | Hero 3D creatures, horsemen, warriors, and anime/stylized characters. |

---

## 3. Texturing, Layer Painting, UVs & Procedural Detail

| Tool / Repository | Purpose | Notes |
| :--- | :--- | :--- |
| **`Ucupaint`** (`github.com/ucupumar/ucupaint`) | Photoshop-style non-destructive texture layer stack inside Blender (masks, wear, dirt, grunge, bump/roughness baking). | Weathering hero armor, shields, leather saddles, wood, and torn fabric. |
| **`UVgami`** (`github.com/DanielBoxer/UVgami`) | Automated fast UV unwrapping helper. | Preparing Tripo/Hunyuan3D generated meshes or multi-part props for clean painting. |
| **`Material Combiner`** (`github.com/Grim-es/material-combiner-addon`) | Consolidates many fragmented materials/textures into one optimized texture atlas to slash draw calls. | Exporting characters/buildings cleanly to **Three.js** (`10-style-pro-3d`), Unity, Unreal, or Roblox. |
| **`Sverchok`** (`github.com/nortikin/sverchok`) | Heavy node-based parametric & algorithmic geometry engine inside Blender. | Architectural bridges, trusses, kinetic sculptures, and procedural fortification walls. |
| **`Tissue`** (`github.com/alessandro-zomparelli/tissue`) | Computational surface tessellation & pattern repetition over arbitrary 3D surfaces. | Samurai scale armor (`O-yoroi`), chainmail, reptile scales, perforated facades, and roofs. |

---

## 4. Studio Lighting, Camera Realism & Multi-Target Export

| Tool / Repository | Purpose | Notes |
| :--- | :--- | :--- |
| **`LeoMoon LightStudio`** (`github.com/leomoon-studios/leomoon-lightstudio`) | Free studio lighting controller for positioning crisp softboxes, rim lights, and reflections fast. | Hero character turntables, armor lookdev, and product showcases (`10-style-pro-3d`). |
| **`Camera Shakify`** (`github.com/EatTheFuture/camera_shakify`) | Real captured camera shake profiles (`Handheld`, `Helicopter`, `Turntable`). *(Installed in Blender 5.3)* | Eliminates stiff synthetic CG camera glides on both flyovers and close-ups. |
| **`PSK/PSA Importer/Exporter`** (`github.com/DarklightGames/io_scene_psk_psa`) | Native `.psk`/`.psa` mesh and skeletal animation bridge for Unreal Engine. | Future game-engine pipelines alongside UE5 / Godot. |
| **Target Export Guardrails** | **Three.js / Web:** compress to `.glb` (`Material Combiner` + Draco). **Roblox:** keep each mesh `< 20,000` triangles and double-check unit scale after import. **3D Printing:** verify manifold watertight geometry and real `mm` dimensions. **Unreal / Unity:** apply transforms (`Ctrl+A`), pack textures or export `.fbx` / `.gltf`. | Multi-platform shipping outside linear video. |

---

## 5. Golden AI-Driven 3D Methodology ("2027 3D Playbook")

1. **Code vs. 3D Generator Split**:
   - **Write Python / Geometry Nodes** for anything you can **measure with a ruler** (terrain DEMs, buildings, whole streets/villages, shields, weapons, bridges, fortresses, lights, cameras, particle/VDB rigs). Generated 3D models fail when stretched along long paths (e.g., streets/fences turn flat and blurry).
   - **Use a 3D Generator (`Tripo` / `Hunyuan3D`)** for organic **sculpted** silhouettes (horses, warriors, faces, foliage heroes, creatures) — always starting from **flat orthographic front/side views**, not angled perspective photos.
2. **Real Numbers Before Geometry**:
   - Establish an exact real-world dimensions table before writing a single vertex (anchor to known sizes: human `~1.75 m`, warhorse height at withers `~1.55 m`, door `2.0 m`, tipi `~4.5 m` tall, canyon ridge `100–300 m`). Inspect numeric bounding boxes alongside visual renders after each build step.
3. **One Part / One Light Change Per Iteration**:
   - For complex hard-surface hero assemblies, build and check one sub-assembly per focused pass so nothing drifts or floats.
   - When fixing flat lighting, apply **one targeted adjustment at a time** (e.g., *"key light warmer & lower grazing angle"* or *"boost rim light separation"*) and compare previews before continuing.
4. **Cause-and-Effect Motion & Split-View Proofing**:
   - Every character or camera motion must react to a physical cause (dodging a strike, bracing against wind, riding down a sloped ridge, shaking from an overhead drone/blast). When debugging rigs, optionally inspect side-by-side **wireframe/armature skeleton vs. shaded material** renders.

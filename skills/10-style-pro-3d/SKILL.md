---
name: 10-style-pro-3d
description: >-
  Professional cinematic 3D for HyperFrames videos: photoreal product and car
  renders (PBR clearcoat paint, HDRI studio light, path-traced export), real
  objects captured as 3D Gaussian Splats from a phone video and flown through
  with a deterministic camera (Spark renderer), and Blender hero shots via
  Blender MCP. Use when a video needs premium 3D beyond the lightweight
  05-style-3d-threejs pack: car/product reveals, showroom turntables, exploded
  hardware, architecture fly-throughs, or a real place/object rebuilt in 3D.
---

# Style 10 — Professional Cinematic 3D

`05-style-3d-threejs` is the light, fast 3D layer (diagrams, stacks, simple devices). This pack is for **premium hero 3D** that must look like a real product film. Pick the lowest tier that delivers the shot; every tier keeps the HyperFrames contract (everything a pure function of `t`, no loops, seeded randomness, `window.__hf.buildReady`, local assets only).

## Tier selection

| Tier | Engine | Best for | Cost |
| :--- | :--- | :--- | :--- |
| **A — Photoreal PBR** | Three.js + glTF + HDRI, raster preview → path-traced export (`three-gpu-pathtracer`) | Cars, gadgets, bottles, watches from a real `.glb` model | Raster: ms/frame. Path: minutes per second of video |
| **B — Gaussian Splat of reality** | Spark (`@sparkjsdev/spark`) inside Three.js | The user's *actual* car / room / showroom / landmark captured from a phone orbit video | Fast once trained; training needs a GPU (local RTX OK) |
| **C — Blender hero shot** | Blender + `ahujasid/mcp-for-blender` (Cycles/EEVEE) → PNG/EXR sequence | 3–8 s cinematic money shots: studio car reveal, liquid, cloth, complex lighting | Slowest; needs Blender installed |

Default: **A** for any product with a real model, **B** when the user filmed the real object/place, **C** only for a few hero seconds the user approves in `Phase 1.5`.

## Tier A — Photoreal PBR (see [references/pbr-pathtrace.md](./references/pbr-pathtrace.md))
- Start from `npx hyperframes init <dir> --example path-traced-3d` (vendored three + tracer + bvh, raster preview, opt-in path export: `render --variables '{"renderer":"path","samples":64}'`).
- Real models only: the brand's official model, Sketchfab/Poly Haven CC0/CC-BY, or the user's file. Never invent a car's design; for a real car model name, use a licensed model or Tier B capture. Credit CC-BY in `CREDITS.md`.
- Car paint = `MeshPhysicalMaterial` with `clearcoat: 1`, `clearcoatRoughness: 0.03–0.08`, base `roughness 0.25–0.4`, `metalness 0.6–0.9`; glass `transmission: 1`, `ior: 1.5`; tyres roughness `0.85+`.
- Light: one HDRI studio map (Poly Haven, local `.hdr`) + a large softbox strip for the long paint highlight + contact shadow / shadow catcher floor. Sweep the light, not the car, for the "expensive" highlight travel.
- Camera language (pick 2–3 per shot list): low 3/4 front hero, slow push along the body line, wheel macro with rack focus, top-down reveal, 180° orbit ending on the badge. One camera move per shot, eased `power2.inOut`.

## Tier B — Gaussian Splats of real objects (see [references/gaussian-splats.md](./references/gaussian-splats.md))
- Capture: the user films a slow, steady 360° orbit (2–3 heights) around the car/object, locked exposure, 4K, no motion blur.
- Train: frames via FFmpeg → camera poses (COLMAP/GLOMAP, or Brush's own pipeline) → `ArthurBrussee/brush` (Windows binary, WebGPU) or nerfstudio `splatfacto` → export `.ply` → compress to `.spz`.
- Render: Spark `SplatMesh` in a HyperFrames sub-composition; camera path keyed on `t` in the `hf-seek` listener; await the splat load inside `buildReady`; `preserveDrawingBuffer: true`.
- Mix with meshes: Spark composites splats with normal Three.js meshes, so add clean HTML/CSS Arabic callouts or simple mesh labels over the real captured car.

## Tier C — Blender via MCP (see [references/blender-mcp.md](./references/blender-mcp.md))
- Only when Blender is installed and the MCP server is configured; check first, never assume.
- Build/lighting/camera via MCP, render a PNG sequence (alpha when compositing) at the exact project fps and resolution, then mount it in HyperFrames as a `<video>` (encode ProRes 4444 / VP9 alpha) or image sequence clip. Keep it to short hero seconds.

## Always
- Read `hyperframes/references/types/3d.md` and `path-tracing.md` before building.
- Check the registry first: `vfx-iphone-device`, `macos-tahoe-liquid-glass`, `ios26-liquid-glass`, `camera-dolly-zoom`, `rack-focus`, `light-sweep-pass`, `code-3d-extrude`.
- Arabic text stays in the HTML/CSS overlay layer (never extruded 3D Arabic); labels with leader lines pinned to projected 3D points (`vector.project(camera)` each seek).
- Colours and fonts from `MOTION.md` / `brand.md`; transitions per `01-video-director/references/transitions-and-sfx.md`.
- QA: snapshot `--at 4,0,4 --no-end` must give byte-identical stills; check one path-traced frame for noise and black NaN pixels before the full render.

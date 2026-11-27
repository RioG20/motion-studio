---
name: 05-style-3d-threejs
description: >-
  Lightweight deterministic 3D scenes inside HyperFrames using Three.js driven
  by the hf-seek protocol. Ideal for spatial explanations, floating devices or
  product mockups, exploded/cutaway object dives, 3D data nodes, and subtle
  depth backdrops inside standalone or hybrid long-form videos without Blender
  render overhead.
---

# Style 3 — Lightweight 3D Scenes (Three.js in HyperFrames)

Fast, crisp, browser-native 3D scenes rendered directly inside HyperFrames sub-compositions via **Three.js + `hf-seek`**. Designed to drop seamlessly into long-form videos alongside UI-Card and Whiteboard Sketch scenes while sharing the exact same `MOTION.md` colour identity.

## 1. When to Use 3D (Earn Every 3D Second)

Use `05-style-3d-threejs` ONLY when depth genuinely explains or elevates the beat:
- **Hero object & cutaway / exploded view**: Showing layers of a stack, hardware components, neural network layers, or an architecture cube splitting apart as each layer is named.
- **Spatial / physical metaphors**: A globe/network, camera flying *into* a lens/chip/pipeline, or a 3D timeline corridor.
- **Product or device showcase**: Clean floating phone/laptop/hardware shell with subtle lighting sweeps (never tilt flat UI screenshots unnecessarily into awkward 3D angles).
- **Chapter anchor / payoff shot**: A short `4–8 s` 3D visual payoff breaking up a long 2D video to reset viewer retention.

## 2. Deterministic HyperFrames Contract (Critical)

1. **Zero `requestAnimationFrame` loops**: Drive EVERY rotation, camera position, exploded offset, and shader uniform purely from `t = e.detail.time` inside `window.addEventListener('hf-seek', ...)`.
2. **Pre-compute simulations**: If using particles or physics, pre-simulate once at load with a **seeded PRNG** (e.g., `mulberry32`), store positions in arrays, and interpolate purely from `t`.
3. **Register heavy setup**: Wrap geometry/texture/shader compilation in `window.__hf.buildReady["scene-3d-id"] = initPromise;` so HyperFrames waits until the GPU is ready before capturing frame 0.
4. **Bundle Three.js locally**: Copy `three.module.min.js` into `lib/three/` inside the project. Never load Three.js from an external CDN at render time.

## 3. Visual & Lighting Standards (Synced to `MOTION.md`)

- **Palette cohesion**:
  - Background: match `MOTION.md` — either clean light studio (`--bg-light-from` with subtle fog and soft contact shadow) OR deep tinted dark stage (`--bg-dark-from` with warm key + cool rim) depending on scene contrast.
  - Accent lights / emissive highlights: pull directly from `--accent` and `--accent-2`.
- **Studio lighting rig**:
  - Warm key directional light + cool rim light (`--accent-2` tinted) + soft hemisphere fill + contact shadow plane underneath the hero object.
  - Sweep the light or environment slightly instead of endlessly spinning the object; **one deliberate camera dive beats ten aimless orbits**.
- **Material & Bloom safety**:
  - Keep metallic roughness `>= 0.42` so low lights don't produce harsh white streaks.
  - Clamp divisions/math to prevent `NaN` pixels (one `NaN` pixel turns an entire post-processed frame solid black).
- **Arabic Overlay Layer**:
  - Always place Arabic titles, numbered callouts, leader lines, and captions in a crisp **HTML/CSS RTL layer positioned above the `<canvas>`**, synced to the same `t` timeline (via `hf-seek` or a synchronized GSAP timeline). Never rely on 3D extruded Arabic text geometry.

## 4. Technical Implementation

Read [references/threejs-hyperframes.md](./references/threejs-hyperframes.md) for the complete offline Three.js + `hf-seek` + `window.__hf.buildReady` sub-composition template and hybrid transition tips.

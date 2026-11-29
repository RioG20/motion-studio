# Tier B — Real Objects as 3D Gaussian Splats

Turn the user's own phone footage of a car, room, showroom, or landmark into a navigable photoreal 3D scene, then fly a scripted camera through it inside HyperFrames.

## 1. Capture guide (tell the user before they shoot)
- One slow 360° orbit at chest height, a second at knee height, a third high (arm raised); 60–90 s total.
- Lock exposure and focus (Pro mode), 4K 30/60 fps, shutter ≥ 1/120 s to avoid blur.
- Overcast or even showroom light; avoid people walking through; keep the whole object in frame.
- Reflective car paint and glass are the hardest: more frames and more heights help.

## 2. Train (Windows, local RTX GPU)
```bash
ffmpeg -i orbit.mp4 -vf "fps=3,scale=1600:-1" frames/f_%04d.jpg
```
- **Brush** (`github.com/ArthurBrussee/brush`): download the Windows release, run `brush --with-viewer` and load the frames folder or a COLMAP/nerfstudio dataset; export `.ply`.
- Alternative: COLMAP + GLOMAP (`github.com/colmap/glomap`) for poses → nerfstudio `ns-train splatfacto` → `ns-export gaussian-splat`.
- Compress to `.spz` (smaller, loads faster) with Spark's or Niantic's `spz` tooling; place in `assets/splats/`.

## 3. Render in HyperFrames with Spark
Bundle `three.module.js` and `spark.module.js` locally under `lib/` (no CDN at render time).
```html
<template>
  <style>#root{width:100%;height:100%;position:relative;overflow:hidden;background:#000}
    canvas#stage{position:absolute;inset:0;width:100%;height:100%}</style>
  <div id="root"><canvas id="stage"></canvas></div>
  <script type="module">
    import * as THREE from './lib/three/three.module.js';
    import { SparkRenderer, SplatMesh } from './lib/spark/spark.module.js';

    const root = document.getElementById('root');
    const W = root.clientWidth || 1080, H = root.clientHeight || 1920;
    const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('stage'), antialias: false, preserveDrawingBuffer: true });
    renderer.setPixelRatio(1); renderer.setSize(W, H, false);
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(45, W / H, 0.01, 200);
    const spark = new SparkRenderer({ renderer });
    scene.add(spark);

    const splat = new SplatMesh({ url: 'assets/splats/car.spz' });
    scene.add(splat);

    const ease = x => x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
    function renderAt(t) {
      const k = ease(Math.min(1, t / 6));          // 6 s orbit
      const a = -0.6 + k * 2.2;                     // radians
      camera.position.set(Math.sin(a) * 4.2, 1.1 - k * 0.3, Math.cos(a) * 4.2);
      camera.lookAt(0, 0.6, 0);
      renderer.render(scene, camera);
    }

    window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
    window.__hf.buildReady['scene-splat-car'] = splat.initialized.then(() => renderAt(0));
    window.addEventListener('hf-seek', e => renderAt(e.detail.time));
  </script>
</template>
```
- Orient/scale the splat once (`splat.quaternion`, `splat.scale`) so the ground is y = 0.
- If Spark sorts splats asynchronously, wait for its sort promise inside `waitUntil` per seek; verify with `snapshot --at 3,0,3 --no-end` (identical stills) before rendering.
- Arabic labels: HTML overlay pinned to projected points, as in `pbr-pathtrace.md`.

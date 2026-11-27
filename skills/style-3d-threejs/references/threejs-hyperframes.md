# Deterministic Three.js inside HyperFrames (`hf-seek`)

Use this pattern for every `05-style-3d-threejs` sub-composition so out-of-order frame rendering produces zero flicker, zero blank first frames, and exact A/V sync.

## 1. Local Bundle Setup

Install `three` in the project (`npm i three`) and copy `node_modules/three/build/three.module.min.js` (and any needed addons like `RoundedBoxGeometry.js`) into `lib/three/`.

## 2. Deterministic Sub-Composition Template

```html
<template>
  <style>
    #root {
      width: 100%;
      height: 100%;
      position: relative;
      overflow: hidden;
      direction: rtl;
      background: linear-gradient(145deg, var(--bg-dark-from), var(--bg-dark-to));
      font-family: 'IBM Plex Sans Arabic', sans-serif;
    }
    canvas#stage {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      display: block;
    }
    .overlay-layer {
      position: absolute;
      inset: 96px;
      pointer-events: none;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }
    .scene-title {
      font-family: 'Cairo', sans-serif;
      font-weight: 900;
      font-size: 76px;
      line-height: 1.32;
      color: #F8FAFC;
      max-width: 900px;
      opacity: 0;
    }
    .callout-chip {
      align-self: flex-start;
      background: rgba(255, 255, 255, 0.12);
      border: 1px solid rgba(255, 255, 255, 0.22);
      backdrop-filter: blur(12px);
      color: #F8FAFC;
      padding: 14px 28px;
      border-radius: 999px;
      font-size: 36px;
      font-weight: 700;
      opacity: 0;
    }
  </style>

  <div id="root">
    <canvas id="stage"></canvas>
    <div class="overlay-layer">
      <div id="title" class="scene-title">طبقات النظام من الداخل</div>
      <div id="chip-1" class="callout-chip">الطبقة الأولى: المعالجة</div>
    </div>
  </div>

  <script type="module">
    import * as THREE from './lib/three/three.module.min.js';

    const clamp01 = (v) => Math.max(0, Math.min(1, v));
    const easeOutCubic = (x) => 1 - Math.pow(1 - clamp01(x), 3);
    const progress = (t, start, dur) => clamp01((t - start) / Math.max(0.001, dur));

    const root = document.getElementById('root');
    const canvas = document.getElementById('stage');
    const titleEl = document.getElementById('title');
    const chip1El = document.getElementById('chip-1');

    const styles = getComputedStyle(document.documentElement);
    const accent = new THREE.Color(styles.getPropertyValue('--accent').trim() || '#F59E0B');
    const accent2 = new THREE.Color(styles.getPropertyValue('--accent-2').trim() || '#38BDF8');

    const width = root.clientWidth || 1920;
    const height = root.clientHeight || 1080;

    const renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: true,
      preserveDrawingBuffer: true,
    });
    renderer.setSize(width, height, false);
    renderer.setPixelRatio(1);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.08;

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 100);

    // Studio lighting rig: warm key + cool rim + soft fill
    const hemi = new THREE.HemisphereLight(0xffffff, 0x1e293b, 0.7);
    scene.add(hemi);

    const keyLight = new THREE.DirectionalLight(0xfff3e0, 2.2);
    keyLight.position.set(5, 8, 6);
    scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(accent2, 1.8);
    rimLight.position.set(-6, 4, -5);
    scene.add(rimLight);

    // Hero exploded stack (3 layers driven purely by timeline t)
    const stackGroup = new THREE.Group();
    scene.add(stackGroup);

    const layerColors = [accent, accent2, new THREE.Color('#E2E8F0')];
    const layers = layerColors.map((col, idx) => {
      const geo = new THREE.BoxGeometry(3.6, 0.28, 2.4);
      const mat = new THREE.MeshStandardMaterial({
        color: col,
        roughness: 0.48,
        metalness: 0.22,
      });
      const mesh = new THREE.Mesh(geo, mat);
      mesh.position.y = (idx - 1) * 0.34;
      stackGroup.add(mesh);
      return mesh;
    });

    function renderAt(t) {
      // 1. Camera dive from wide overview into hero stack
      const dive = easeOutCubic(progress(t, 0.0, 2.2));
      camera.position.set(
        3.2 - dive * 1.4,
        2.6 - dive * 0.7,
        8.5 - dive * 2.6
      );
      camera.lookAt(0, 0, 0);

      // 2. Explode layers on trigger word at t = 1.6s
      const explode = easeOutCubic(progress(t, 1.6, 0.9));
      layers.forEach((mesh, idx) => {
        mesh.position.y = (idx - 1) * (0.34 + explode * 0.95);
      });

      // 3. Subtle continuous sweep so frame is never static
      stackGroup.rotation.y = -0.35 + t * 0.12;
      keyLight.position.x = 5 + Math.sin(t * 0.7) * 1.5;

      // 4. Crisp HTML Arabic overlays driven by same t
      const titleP = easeOutCubic(progress(t, 0.2, 0.45));
      titleEl.style.opacity = `${titleP}`;
      titleEl.style.transform = `translateY(${(1 - titleP) * 20}px)`;

      const chipP = easeOutCubic(progress(t, 1.7, 0.4));
      chip1El.style.opacity = `${chipP}`;
      chip1El.style.transform = `translateY(${(1 - chipP) * 16}px)`;

      renderer.render(scene, camera);
    }

    // Wait for fonts + shader compile before HyperFrames snapshots frame 0
    window.__hf = window.__hf || {};
    window.__hf.buildReady = window.__hf.buildReady || {};
    window.__hf.buildReady['scene-3d-stack'] = Promise.all([
      document.fonts.ready,
      renderer.compileAsync ? renderer.compileAsync(scene, camera) : Promise.resolve(),
    ]).then(() => {
      renderAt(0);
    });

    window.addEventListener('hf-seek', (e) => {
      renderAt(e.detail.time);
    });
  </script>
</template>
```

## 3. Performance & Quality Guardrails

- Always set `preserveDrawingBuffer: true` on `WebGLRenderer` so HyperFrames frame grabs never read an empty cleared WebGL buffer.
- Keep triangle counts lean (`< 50k` triangles per scene) so every frame renders in `< 20 ms`.
- Profile the heaviest single frame once (`npx hyperframes snapshot --at <peak_sec>`) before full render.
- When transitioning back to a 2D UI-Card or Whiteboard scene, cross-fade over `0.4–0.5 s` or match the final camera color/accent into the next scene's background.

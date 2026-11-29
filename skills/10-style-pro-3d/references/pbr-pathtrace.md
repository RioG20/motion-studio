# Tier A — Photoreal PBR + Path-Traced Export

## Project start
```bash
node "<SKILLS>/hyperframes/scripts/plugin-cli.mjs" init <dir> --example path-traced-3d --skip-skills
```
Edit `assets/scene.js` (scene) and keep `assets/render.js` (contract). Preview in raster; export once in path mode:
```bash
node "<SKILLS>/hyperframes/scripts/plugin-cli.mjs" render --variables '{"renderer":"path","samples":64}'
```
On a laptop RTX GPU, test path mode on a 2–3 s range first (`--start/--end`), then render the full clip.

## Loading a real model deterministically
```js
import { GLTFLoader } from './lib/three/addons/loaders/GLTFLoader.js';
import { RGBELoader } from './lib/three/addons/loaders/RGBELoader.js';

// Inside the buildReady promise, with Math.random seeded (see path-tracing.md)
const [gltf, hdr] = await Promise.all([
  new GLTFLoader().loadAsync('assets/models/car.glb'),
  new RGBELoader().loadAsync('assets/hdri/studio_small_09_2k.hdr'),
]);
hdr.mapping = THREE.EquirectangularReflectionMapping;
scene.environment = hdr;
scene.environmentIntensity = 0.6;
scene.add(gltf.scene);
```

## Material recipes
| Part | Material |
| :--- | :--- |
| Car paint | `MeshPhysicalMaterial({ color, metalness: 0.75, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.05 })` |
| Chrome trim | `metalness: 1, roughness: 0.12` (never 0: white streaks) |
| Glass | `transmission: 1, ior: 1.5, roughness: 0.02, thickness: 0.4` |
| Tyre rubber | `color #111, roughness: 0.9, metalness: 0` |
| Studio floor | dark, `roughness: 0.35` for a soft reflection, or `ShadowMaterial({ opacity: 0.35 })` over footage |

## Shot list grammar (car / product)
1. **Silhouette reveal** — dark stage, one rim light paints the body line from rear to front (light x keyed on `t`).
2. **Low 3/4 hero** — camera at bumper height, 35–50 mm, slow push 0.3 m over 4 s.
3. **Detail macro** — wheel / headlight / badge, `rack-focus` registry block or DOF, 1.5–2.5 s.
4. **Orbit to badge** — 120–180° orbit, ease `power2.inOut`, land on the logo for the end card.
5. **Spec callouts** — HTML labels with leader lines pinned to projected points (`p.clone().project(camera)` → screen px each seek).

## Arabic callouts pinned to 3D points
```js
function placeLabel(el, worldPoint, camera, W, H) {
  const p = worldPoint.clone().project(camera);
  el.style.transform = `translate(${(p.x * 0.5 + 0.5) * W}px, ${(-p.y * 0.5 + 0.5) * H}px)`;
  el.style.opacity = p.z < 1 ? '1' : '0';
}
```
Call it inside the same `renderAt(t)` that moves the camera, so labels never drift.

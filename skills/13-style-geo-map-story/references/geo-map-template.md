# Geo-Map Storytelling — HyperFrames Composition Template

Combine the stitched satellite plate (`map_plate.png`), transparent satellite landmass cutout(s) (`cutout_<Country>.png`), projected SVG borders/routes (`map_vectors.json`), live era counter, and smooth camera zoom — all 100% deterministic and offline inside HyperFrames.

```html
<template>
  <style>
    #root {
      width: 100%;
      height: 100%;
      position: relative;
      overflow: hidden;
      background: #08121E;
      direction: rtl;
      font-family: 'IBM Plex Sans Arabic', sans-serif;
    }
    /* Camera stage: holds basemap, cutouts, and SVG vectors in exact pixel lockstep */
    #map-stage {
      position: absolute;
      inset: 0;
      transform-origin: 540px 960px;
    }
    .map-layer {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      display: block;
    }
    #landmass-cutout {
      filter: drop-shadow(0 12px 24px rgba(0, 0, 0, 0.55));
      transform-origin: 620px 1040px; /* set to region centroid from map_vectors.json */
    }
    svg#map-svg {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      overflow: visible;
    }
    .ghost-border {
      fill: none;
      stroke: #FACC15;
      stroke-width: 4;
      stroke-dasharray: 14 10;
      opacity: 0;
    }
    .region-fill {
      fill: rgba(239, 68, 68, 0.42);
      stroke: #FFFFFF;
      stroke-width: 2.5;
      opacity: 0;
    }
    .route-arc {
      fill: none;
      stroke: #38BDF8;
      stroke-width: 8;
      stroke-linecap: round;
    }
    /* Live Ticking Historical / Geological Era Pill (inside 9:16 safe zone) */
    #era-pill {
      position: absolute;
      top: 430px;
      right: 110px;
      z-index: 30;
      background: rgba(15, 23, 42, 0.88);
      border: 3px solid #FACC15;
      border-radius: 18px;
      padding: 14px 28px;
      text-align: center;
      color: #FACC15;
      box-shadow: 0 14px 36px rgba(0, 0, 0, 0.45);
      opacity: 0;
    }
    #era-value {
      font-family: 'Alexandria', 'Cairo', sans-serif;
      font-weight: 800;
      font-size: 52px;
      line-height: 1.2;
    }
    #era-sub {
      font-size: 24px;
      color: #E2E8F0;
      margin-top: 4px;
    }
    /* Crisp Map Pill Label */
    .map-pill {
      position: absolute;
      z-index: 25;
      padding: 8px 20px;
      border-radius: 999px;
      font-weight: 700;
      font-size: 28px;
      color: #FFFFFF;
      box-shadow: 0 8px 22px rgba(0, 0, 0, 0.4);
      opacity: 0;
    }
    .attribution {
      position: absolute;
      bottom: 24px;
      left: 24px;
      z-index: 40;
      font-size: 16px;
      color: rgba(255, 255, 255, 0.72);
      background: rgba(0, 0, 0, 0.45);
      padding: 4px 10px;
      border-radius: 6px;
    }
  </style>

  <div id="root">
    <div id="map-stage">
      <!-- Base real satellite imagery plate -->
      <img class="map-layer" src="assets/map/map_plate.png" alt="" />

      <!-- SVG Vector Overlays: ghost outline, region highlights, animated curved arrows -->
      <svg id="map-svg" viewBox="0 0 1080 1920">
        <path id="ghost-outline" class="ghost-border" d="" />
        <path id="region-highlight" class="region-fill" d="" />
        <path id="curved-arrow" class="route-arc" d="M 460 1120 Q 590 960 720 1080" />
      </svg>

      <!-- Independent satellite landmass cutout that can slide/split/rotate over the ocean -->
      <img id="landmass-cutout" class="map-layer" src="assets/map/cutout_Japan.png" alt="" />
    </div>

    <!-- Live Era / Year Counter -->
    <div id="era-pill">
      <div id="era-value">منذ 20 مليون سنة</div>
      <div id="era-sub">عندما نعيد الزمن للوراء</div>
    </div>

    <div id="pill-dir" class="map-pill" style="top: 1020px; left: 420px; background: #0284C7;">
      باتجاه عقارب الساعة
    </div>

    <div class="attribution" data-layout-ignore="true">Esri, Maxar, Earthstar Geographics</div>
  </div>

  <script>
    // Inject projected SVG paths from map_vectors.json at build time
    const arrow = document.getElementById('curved-arrow');
    const arrowLen = arrow.getTotalLength();
    arrow.style.strokeDasharray = `${arrowLen}`;
    arrow.style.strokeDashoffset = `${arrowLen}`;

    const eraVal = document.getElementById('era-value');
    const eraState = { million: 20 };

    document.fonts.ready.then(() => {
      const tl = gsap.timeline({ paused: true });

      // 1. Show ghost coastline outline at 0.3s
      tl.to('#ghost-outline', { opacity: 0.95, duration: 0.5, ease: 'power2.out' }, 0.3);

      // 2. Pop era counter and tick 20 -> 15 million years while landmass rotates & drifts
      tl.fromTo('#era-pill', { opacity: 0, y: -18 }, { opacity: 1, y: 0, duration: 0.4, ease: 'power3.out' }, 1.0);
      tl.to(eraState, {
        million: 15,
        duration: 4.5,
        ease: 'none',
        onUpdate: () => {
          eraVal.textContent = `منذ ${Math.round(eraState.million)} مليون سنة`;
        },
      }, 1.4);

      tl.to('#landmass-cutout', {
        x: 65,
        y: 35,
        rotation: 18,
        duration: 4.5,
        ease: 'power2.inOut',
      }, 1.4);

      // 3. Draw curved arrow + label pill
      tl.to(arrow, { strokeDashoffset: 0, duration: 0.7, ease: 'power2.out' }, 2.2);
      tl.fromTo('#pill-dir', { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.35, ease: 'back.out(1.4)' }, 2.5);

      // 4. Smooth documentary camera push-in to examine the seam
      tl.to('#map-stage', { scale: 1.32, x: -60, y: -40, duration: 3.0, ease: 'power2.inOut' }, 4.2);

      // Register LAST (HyperFrames contract)
      window.__timelines['scene-geo-map'] = tl;
    });
  </script>
</template>
```

## 3D Globe-from-Space Dive (Pipeline B via `bake-basemap.mjs`)

For opening shots that spin Earth in space and dive to a city or strait:
```bash
NAME=globe-dive PROJECTION=globe STYLE=satellite \
  FROM="18,22" CENTER="39.8262,21.4225" ZSTART=1.85 ZEND=13 \
  PITCH=35 DUR=8 HOLD=0.85 FPS=30 OUT=03-video/assets/map \
  node "<SKILLS>/hyperframes/scripts/bake-basemap.mjs"
```
Mount `assets/map/globe-dive.mp4` as a muted `<video class="clip">` on Track 0 and animate crisp Arabic SVG borders/pins from `globe-dive-coords.json` once the camera holds!

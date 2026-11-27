# Deterministic Rough.js inside HyperFrames

HyperFrames renders frames out of order and offline. Follow this exact pattern so hand-drawn strokes are 100% identical across preview and render.

## 1. Bundle Rough.js Locally (No CDN at Render Time)

Copy the browser ESM or UMD build of `roughjs` into `lib/roughjs/rough.esm.js` (install once via `npm i roughjs` in the project or copy from `node_modules/roughjs/bundled/rough.esm.js`). Never link to `unpkg.com` or `cdn.jsdelivr.net` in final compositions.

## 2. Deterministic Draw-On Pattern (SVG + GSAP)

Generate all Rough.js shapes **once** on initialization with explicit integer `seed` values, measure each `<path>`'s length, hide it with `strokeDasharray` / `strokeDashoffset`, and drive the reveal with GSAP tweens on `window.__timelines`:

```html
<template>
  <style>
    #root {
      width: 100%;
      height: 100%;
      position: relative;
      direction: rtl;
      background:
        radial-gradient(circle, rgba(15, 23, 42, 0.08) 1.5px, transparent 1.5px),
        linear-gradient(135deg, var(--bg-light-from), var(--bg-light-to));
      background-size: 32px 32px, 100% 100%;
      font-family: 'IBM Plex Sans Arabic', sans-serif;
      color: var(--ink);
    }
    #board {
      position: absolute;
      inset: 0;
      transform-origin: center center;
    }
    svg#sketch {
      width: 100%;
      height: 100%;
      overflow: visible;
    }
    .sketch-label {
      position: absolute;
      font-family: 'Cairo', sans-serif;
      font-weight: 800;
      font-size: 42px;
      line-height: 1.35;
      opacity: 0;
    }
  </style>

  <div id="root">
    <div id="board">
      <svg id="sketch" viewBox="0 0 1920 1080"></svg>
      <div id="lbl-1" class="sketch-label" style="right: 260px; top: 340px;">
        الفكرة الأساسية
      </div>
    </div>
  </div>

  <script type="module">
    import rough from './lib/roughjs/rough.esm.js';

    const svg = document.getElementById('sketch');
    const rc = rough.svg(svg);
    const styles = getComputedStyle(document.documentElement);
    const ink = styles.getPropertyValue('--ink').trim() || '#111827';
    const accent = styles.getPropertyValue('--accent').trim() || '#D97706';

    function prepareStrokeDraw(node) {
      const paths = node.querySelectorAll('path');
      paths.forEach((p) => {
        const len = p.getTotalLength();
        p.style.strokeDasharray = `${len}`;
        p.style.strokeDashoffset = `${len}`;
      });
      return paths;
    }

    // Fixed integer seeds guarantee zero jitter across out-of-order renders
    const box1 = rc.rectangle(1320, 290, 420, 160, {
      seed: 101,
      stroke: ink,
      strokeWidth: 3.5,
      roughness: 1.5,
      fill: accent,
      fillStyle: 'hachure',
      fillWeight: 1.2,
      hachureGap: 12,
    });
    box1.setAttribute('opacity', '1');
    svg.appendChild(box1);
    const box1Paths = prepareStrokeDraw(box1);

    const arrow1 = rc.linearPath([[1310, 370], [1060, 370]], {
      seed: 102,
      stroke: accent,
      strokeWidth: 4,
      roughness: 1.4,
    });
    svg.appendChild(arrow1);
    const arrow1Paths = prepareStrokeDraw(arrow1);

    // Build paused GSAP timeline AFTER fonts and SVG paths are ready
    document.fonts.ready.then(() => {
      const tl = gsap.timeline({ paused: true });

      // Trigger word 1 at 0.3s
      tl.to(box1Paths, {
        strokeDashoffset: 0,
        duration: 0.55,
        stagger: 0.06,
        ease: 'power2.out',
      }, 0.3);

      tl.fromTo('#lbl-1',
        { opacity: 0, y: 14 },
        { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' },
        0.55
      );

      // Trigger word 2 at 1.8s
      tl.to(arrow1Paths, {
        strokeDashoffset: 0,
        duration: 0.45,
        ease: 'power2.out',
      }, 1.8);

      // Gentle board push to keep canvas alive (respects Hold Limit)
      tl.to('#board', { scale: 1.04, duration: 5.0, ease: 'none' }, 0);

      // Register LAST (HyperFrames contract)
      window.__timelines['scene-sketch-01'] = tl;
    });
  </script>
</template>
```

## 3. Useful Sketch Primitives

- **Highlighter underline**: `rc.line(x1, y, x2, y, { seed, stroke: accent, strokeWidth: 12, roughness: 1.8 })` placed behind text (`z-index: 0`).
- **Hand-drawn circle emphasis**: `rc.ellipse(cx, cy, w, h, { seed, stroke: accent, strokeWidth: 4, roughness: 1.7 })`.
- **Strike-through myth**: `rc.line(x1, y1, x2, y2, { seed, stroke: error, strokeWidth: 5 })` animated across wrong text, followed by the truth drawn above it.
- **Keep density clean**: Max `4–6` major sketched nodes visible per board view; pan the `#board` camera rather than shrinking text below `32 px`.

---
name: 04-style-whiteboard
description: >-
  Hand-drawn Whiteboard and Sketch Explainer visual style for HyperFrames using
  deterministic seeded Rough.js and Excalidraw-style SVG diagrams. Ideal for
  mental models, system architectures, step-by-step concepts, storytelling
  analogies, and visual thinking beats — either as a full video style or mixed
  into a hybrid long-form explainer video.
---

# Style 2 — Whiteboard & Hand-Drawn Sketch Explainer

Warm, tactile, "smart notebook / Excalidraw" aesthetic that explains complex ideas through **progressive hand-drawn diagrams** instead of rigid UI boxes. Everything runs natively inside HyperFrames using deterministic **Rough.js** + GSAP SVG stroke animation — zero frame jitter, 100% synced to speech.

## 1. When to Use This Style (Especially in Hybrid Videos)

Reach for `04-style-whiteboard` whenever a beat calls for **conceptual understanding** rather than product UI:
- **System architecture & pipelines**: How A talks to B talks to C (agents, APIs, databases, mental workflows).
- **Mental models & analogies**: Simple stick/icon metaphors, Venn overlaps, funnels, timelines, or cause-and-effect maps.
- **Big-picture recaps**: Zooming out from UI details to sketch the whole map on one growing board.
- **Myth vs Reality strike-throughs**: Hand-drawn red cross-out over a misconception + circled green/accent truth.

## 2. Visual DNA (Synced to `MOTION.md`)

- **Surface**: Warm paper or subtly tinted dot-grid canvas built from `MOTION.md`'s `--bg-light-from` (default light mode) or deep slate chalkboard (`--bg-dark-from` in dark mode) with faint `1.5 px` dot grid (`opacity: 0.08`).
- **Ink & Strokes**:
  - Primary sketch ink = `var(--ink)` (never raw `#000000`).
  - Emphasis circles, arrows, highlighter swooshes = `var(--accent)` and `var(--accent-2)`.
  - Semantic marks = `var(--success)` checkmarks, `var(--error)` strike-throughs, `var(--warning)` callouts.
  - Stroke weight: `2.5–4 px` at 1080p, `roughness: 1.3–1.8`, `bowing: 1.0–1.5`, soft `hachure` fills at low opacity (`0.12–0.22`) so Arabic text stays crystal clear.
- **Typography**:
  - Keep Arabic headlines and labels in `Cairo` / `IBM Plex Sans Arabic` (never broken Arabic handwriting fonts). Create the hand-drawn feel through **Rough.js frames, underlines, arrows, brackets, and highlighter sweeps** surrounding sharp Arabic text.
- **Speaker Integration**:
  - In talking-head videos, keep the speaker card in the **exact same corner slot** as `03-style-ui-card` (or use a thin hand-drawn Rough.js frame around the speaker card!) so switching between UI-Card and Sketch feels seamless.

## 3. Core Rules of Sketch Motion

1. **One Diagram That Grows**: Never drop a finished 10-node diagram on screen all at once. Start empty or with node 1, then draw each box, arrow, and label **right when the speaker names it**.
2. **True Draw-On Reveals**: Animate Rough.js SVG `<path>` elements with GSAP `stroke-dashoffset` (`length -> 0`) over `0.35–0.65 s` (`power2.out`) so lines visibly draw themselves in real time.
3. **100% Deterministic Seeds (Zero Frame Flicker)**:
   - ALWAYS pass a fixed integer `seed` (e.g., `seed: 101`, `seed: 102`) to every `rc.rectangle()`, `rc.ellipse()`, `rc.line()`, `rc.curve()`, or `rc.linearPath()` call.
   - Build all Rough.js SVG paths **once at scene load** (before registering `window.__timelines["..."]`), never inside an `onUpdate` or `hf-seek` loop — otherwise strokes randomly re-jitter on out-of-order render frames!
4. **Camera Pan & Zoom on Large Boards**:
   - Wrap the entire sketch board in a `<g id="camera">` or `<div id="board">` and smoothly tween its `x`, `y`, and `scale` with GSAP to pan from one part of the diagram to the next, then zoom out at the end to show the complete map.
5. **Excalidraw Asset Support**:
   - If the user provides an `.excalidraw` or exported `.svg` sketch, clean and inline the SVG paths inside the sub-composition, assign semantic IDs per group, and reveal groups sequentially on trigger words.

## 4. Technical Implementation

Read [references/roughjs-hyperframes.md](./references/roughjs-hyperframes.md) for the exact offline `rough.js` bundling path, deterministic SVG draw-on helper, and HyperFrames sub-composition template.

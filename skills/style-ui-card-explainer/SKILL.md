---
name: 03-style-ui-card
description: >-
  Smart UI-Card Explainer visual style for HyperFrames: clean light or tinted
  dark canvas, rounded white UI cards with soft shadows, shared-element Speaker
  Scene to Explainer Scene spring morph, 12 beat-driven modules, and calm
  high-retention product-explainer motion language. Use as the primary style for
  talking-head tutorials, Shorts/Reels, tech explainers, or as the backbone
  style inside a hybrid long-form video.
---

# Style 1 — Smart UI-Card Explainer

Clean, bright, editorial product-explainer aesthetic: soft tinted mesh canvas derived from `MOTION.md`, crisp white UI cards (`28–36 px` radius, `1 px` hairline border, soft layered shadow), bold Arabic headlines, pill chips, numbered badges, highlighter-marker sweeps, and rebuilt UI/terminal windows. Calm, precise, modern — never noisy neon "AI slop".

## 1. Two Alternating Scene Modes

- **SPEAKER SCENE**:
  - Graded full-screen speaker video + `1–3` floating chips or keyword callouts popping on trigger words.
  - Use for the hook, opinions, stories, emotional beats, chapter openers, and CTAs.
  - Keep at least `20%` of total runtime as full-screen speaker breathing room (`>= 1` full-screen moment every `60–90 s` in long-form).
- **EXPLAINER SCENE**:
  - Soft two-hue mesh gradient (`--bg-light-from` → `--bg-light-to`, `L >= 94%`) + subtle `4%` grid (or tinted dark theme when set in `MOTION.md`).
  - Speaker shrinks into a rounded video card with a crisp white border and soft shadow:
    - `16:9`: placed cleanly on the **left side** (natural RTL reading flow puts the Arabic hero module on the right/center).
    - `9:16`: placed in the **lower safe area**, never overlapping the hero module or captions.
  - Canvas content: ONE short headline (`<= 6 words`) + ONE hero module + at most `2` helper chips.
- **Signature Transition (Mandatory)**:
  - Speaker video **MORPHS** smoothly between full-screen and card via shared-element scale/radius/position tween (`~0.5 s`, spring `power3.out` / `back.out(1.2)`). No jarring hard cuts between Speaker and Explainer modes.
- **Audio-Only Adaptation**:
  - Omit the speaker card; place a subtle, deterministic voice-reactive waveform pill in the lower corner as the "voice anchor", enlarge hero modules and kinetic typography, and keep the background gradient gently drifting.

## 2. Motion Language & Pacing

- **Easings**: `power3.out`, `back.out(1.4)` for springy entrances; `power2.in` for brisk exits.
- **Timings**: Entrances `0.35–0.50 s`, stagger `0.06–0.10 s`, exits `0.20 s`.
- **Micro-motions**: Highlighter marker sweeps behind keywords, number count-ups, SVG checkmark/underline draws, gentle `±6 px` card float, subtle `3–5%` camera push across a scene, drifting mesh gradient.
- **Forbidden**: Stop-motion jitter, cheap neon glow, spinning text, full static slides.
- **Pacing & Hold Limits**:
  - **Shorts (`9:16`)**: First motion `<= 1.2 s`, hook promise `<= 3.0 s`, new visual event every `<= 2.0 s`.
  - **Long-form (`16:9`)**: Hook `<= 5.0 s`, new visual event every `<= 5.0 s`, Hold Limit `<= 7.0 s`.
- **Registry First**: Always check `/hyperframes-registry` before hand-coding common cards, charts, kinetic type, or transitions. Pick at most `2–3` signature effects per video and reuse them consistently.

## 3. Beat-to-Module Library

Read [references/module-library.md](./references/module-library.md) for the exact 12-module mapping (numbered lists, A vs B comparisons, definitions, real logos via `media-use`, count-ups/charts, LTR terminal/prompt windows, node flows, score bars, alerts, Q&A, chapter cards, and speaker callouts).

## 4. Hybrid Handoff Rules (Mixing with Sketch & 3D)

When switching from `03-style-ui-card` into another style in a long-form video:
- **UI-Card → Whiteboard Sketch**: Keep the speaker card pinned in the same corner (or morph smoothly out), cross-dissolve the mesh background into the warm sketch canvas using the **same `--accent` and `--ink`**, and draw the first Rough.js stroke on the trigger word.
- **UI-Card → 3D Three.js**: Expand a clean viewport frame or cross-fade (`0.45 s`) into the Three.js stage lit with `MOTION.md`'s `--accent` / `--accent-2`, keeping the same Arabic overlay typography and safe zones.

# Five Proven Vertical Patterns for Long-to-Shorts (9:16)

Choose the pattern that best serves the **specific clip's narrative** — or combine 2 complementary patterns inside one 45–60 s Short for variety. Never force every Short into the exact same layout.

---

## Pattern A — Split-Stage Explainer (`Top Visual Module + Bottom Speaker Card`)

- **Best for**: Numbered tips ("3 أخطاء..."), before/after comparisons, tool breakdowns, numbers/stats, prompts/commands, quick tutorials.
- **Core Style**: `03-style-ui-card` recomposed vertically.
- **Vertical Layout (`1080×1920`)**:
  - `y: 288..820` → Clean headline (`<= 5 words`) + **ONE vertical hero UI module** (stacked A/B cards, 3-row numbered list, big count-up, or LTR terminal card).
  - `y: 840..1040` → Word-by-word captions band (compact, centered, `x: 120..780`).
  - `y: 1060..1460` → Rounded speaker video card with crisp white border & soft shadow (morphs to full-screen on the opening hook or closing punchline!).
- **Motion Signature**: Speaker morphs from full-screen at `t = 1.5 s` into bottom card; each spoken point pops in at `±2 frames` with subtle SFX.

---

## Pattern B — Full-Bleed Speaker + Kinetic Pop-Ins (`Punch-In Storytelling`)

- **Best for**: Strong opinions, emotional moments, stories, podcast/interview clips, advice, and charismatic delivery where the speaker's face IS the hook.
- **Core Style**: Full-screen reframed vertical speaker + minimal editorial overlays.
- **Vertical Layout (`1080×1920`)**:
  - Full-frame `9:16` face-centered speaker crop (light grade matching `MOTION.md`).
  - `100% -> 112%` subtle punch-ins on emphasis words or cut points.
  - `1–2` floating glass/white **Evidence Chips** (logo, stat badge, mini screenshot, or keyword highlight) popping in the upper safe zone (`y: 300..520`) for `1.5–2.5 s`, then cleanly exiting.
  - Bold, rhythmic **word-by-word Arabic captions** positioned cleanly below chin level (`y: 1050..1240`) with a subtle local text scrim (`30–40%` opacity behind text only, never a full-width black bar).
  - *Optional (`CUTOUT: on`)*: Text-behind-speaker depth effect on big 1–2 word chapter hits (using `media-use` cutout + `data-layout-allow-occlusion`).

---

## Pattern C — Vertical Sketch Journey (`Camera-Panning Whiteboard`)

- **Best for**: Mental models, "how this system actually works", analogies, cause-and-effect chains, myth vs reality strike-throughs.
- **Core Style**: `04-style-whiteboard` (`Rough.js` with fixed integer seeds).
- **Vertical Layout (`1080×1920`)**:
  - Warm tinted dot-grid canvas using `MOTION.md` tokens.
  - Build a **vertical top-to-bottom path** (Node 1 → Arrow → Node 2 → Arrow → Node 3) instead of a wide horizontal diagram.
  - Smoothly pan the `#board` camera vertically as each stroke draws itself via GSAP `stroke-dashoffset`, then pull back slightly at the payoff to reveal the completed mental model.
  - Compact circular or rounded speaker PiP tucked cleanly at the bottom-left safe corner (`x: 120..360`) so the right action rail stays completely clear.

---

## Pattern D — 3D Micro-Dive (`Visual Payoff Hook`)

- **Best for**: Explaining layered systems, hardware/AI architecture, spatial comparisons, or creating a scroll-stopping Frame 0 visual hook.
- **Core Style**: `05-style-3d-threejs` (`hf-seek` deterministic camera + lighting).
- **Vertical Layout (`1080×1920`)**:
  - Frame 0 opens IMMEDIATELY on the hero 3D object centered in the portrait viewport (`y: 340..1020`, `aspect = 1080/1920`).
  - Keep geometry tall/stacked vertically (exploded vertical layers, floating vertical device, rising 3D bars) rather than wide horizontal arrays.
  - Crisp Arabic HTML/CSS callout pills pinned in the upper safe zone (`y: 290..440`), captions in `y: 1080..1240`.
  - Transition cleanly back to full-screen speaker for the closing takeaway (`0.4 s` cross-fade).

---

## Pattern E — Quote / Scripture / Evidence Spotlight (`Dignified Editorial Card`)

- **Best for**: Quranic verses, Hadith, Tafsir passages, Bible/Torah scriptures, famous verified book quotes, or landmark scientific study results.
- **Core Style**: `08-core-sources` + calm editorial typography.
- **Vertical Layout (`1080×1920`)**:
  - Clean warm parchment or deep tinted editorial canvas with subtle framing ornament.
  - Centered verified quote block inside `x: 130..860`, `y: 340..1060` using dedicated Arabic scripture font (`Amiri Quran` / `Amiri` / `Scheherazade New`, `line-height: 1.9`) and exact source citation pill underneath (`سورة ...` / `صحيح ...` / `Nature 2024`).
  - Serene fade/mask reveal ONLY — **zero bounce, zero shake, zero gimmicky pop-ins** on sacred texts.
  - Speaker appears full-screen for commentary before/after, or in a quiet rounded card below the quote.
  - Disable competing word-by-word captions while the full verified verse itself is on screen so the text is never duplicated twice!

---

## Pattern Selection Quick Matrix

| Clip Content | Primary Pattern | Optional Secondary Mix |
| :--- | :--- | :--- |
| Actionable tips / Steps / Tool demo | **A (Split-Stage UI)** | B (Speaker hook/outro) |
| Hot take / Story / Podcast clip | **B (Full-Bleed Speaker)** | A (1–2 pop-in evidence cards) |
| Concept / Analogy / Workflow | **C (Vertical Sketch)** | B (Speaker hook) |
| Tech stack / Spatial / Hardware | **D (3D Micro-Dive)** | A or B (Takeaway) |
| Religious verse / Tafsir / Study quote | **E (Dignified Spotlight)** | B (Speaker explanation) |

---
name: 09-core-qa-gate
description: >-
  Run Phase 6 proof-frame generation and Phase 8 final visual/audio QA
  inspection for HyperFrames videos: contact sheets, transition frames,
  first-3-second frame-by-frame audit, 0-10 rubric scoring, hard-fail checks,
  and targeted scene repair loops. Never declare a video "done" until this gate
  passes.
---

# Core Video QA Gate (Phases 6 & 8)

Visual verification is mandatory. Never assume HTML/CSS/SVG/WebGL looks right from code alone — render real frames, inspect them with `read_file`, score every criterion, and fix failures before delivery.

## Phase 6 — Proof Frames & Review Gate

Before building every scene in a long video, validate the visual system first:

1. Render **at least 3 proof stills** at final resolution (plus 1 still per additional style if mixing styles in a hybrid video):
   - **Hook frame** (within first `1.5–2.5 s`)
   - **Primary Explainer frame** (UI-Card)
   - **Speaker Scene frame** (or Audio-only Waveform frame)
   - **Hybrid bonus stills** (when used): 1 Whiteboard Sketch frame and/or 1 Three.js 3D frame so the user verifies visual harmony across all styles on the same palette.
2. Use `npx hyperframes snapshot --at <sec>` (via the HyperFrames launcher) or FFmpeg frame grabs.
3. Self-critique every proof still against the Phase 8 rubric below and fix issues BEFORE showing the user.
4. Show the proof frames + colour palette swatches to the user.
   - If `REVIEW_GATE: on`: stop ONCE and wait for the user's `"go"` or notes (one review round only), then proceed autonomously through Phases 7–8.

## Phase 8 — Final QA Gate

After rendering the candidate MP4 (or chapter MP4s):

1. **Extract visual audit assets** (FFmpeg):
   - **Contact sheet** sampling 1 frame every `2 s` across the entire video.
   - **Transition frames**: 3 frames (`t - 0.15 s`, `t`, `t + 0.15 s`) around every scene or style transition (especially Speaker ↔ Card morphs and UI ↔ Sketch ↔ 3D handoffs).
   - **Hook audit**: frame-by-frame (or every `0.25 s`) for the first `3 s`.
2. **Audio & delivery audit** (FFmpeg):
   - Run `loudnorm` measurement pass: verify integrated loudness is `-14 ± 1 LUFS` and true peak `<= -1.5 dBTP`.
   - Verify exact output resolution, `30 fps`, clean H.264/AAC encoding, zero frozen black frames, and A/V duration match.
3. **Inspect the generated images** using `read_file` and score each category `0–10`:

| Criterion | What to verify |
| :--- | :--- |
| **Hook** | Visual payoff & motion land within `<= 3 s` (Shorts) / `<= 5 s` (Long-form). |
| **Variety & Pacing** | No module repeated back-to-back; Hold Limit respected; smooth hybrid transitions. |
| **Explanation Clarity** | Every graphic clarifies spoken meaning; zero empty decoration. |
| **Audio-Visual Sync** | Visual entrances land within `±2 frames` of trigger words. |
| **Legibility & Safe Zones** | Comfortable font sizes, `>= 4.5:1` contrast, strictly inside safe zones. |
| **Arabic Shaping** | Connected glyphs, proper RTL flow, isolated LTR English terms, `الـterm`. |
| **Colour Harmony** | Unified `MOTION.md` tokens across UI, Sketch, and 3D scenes + footage match. |
| **Motion Polish** | Springy/intentional motion, zero jarring pops, zero NaN/black WebGL frames. |
| **Audio Master** | `-14 ± 1 LUFS`, zero clipping, balanced subtle SFX ducked under voice. |

## Hard Fails (Mandatory Fix — Zero Exceptions)

Fail the gate immediately and fix if ANY of these occur:
- Overlapping, truncated, or clipped text/cards.
- Disconnected, reversed, or letter-spaced Arabic text.
- Text or captions covering the speaker's face or overlapping the hero module.
- Essential content outside `9:16` (`x 60..1020`, `y 250..1500`) or `16:9` (`96 px` margins) safe zones.
- Hold Limit broken (`> 2 s` static in Shorts / `> 7 s` static in Long-form) or same layout 3 times in a row.
- A/V sync drift `> 2 frames`.
- Loudness outside `-14 ± 1 LUFS` or clipping above `-1.0 dBTP`.
- Hook landing later than `3 s` (Shorts) / `5 s` (Long-form).
- Any fact, number, name, price, or claim on screen that does NOT come from the transcript.
- **Source, Citation & Scripture Verification Error (Zero Tolerance)**: Any religious text (from any faith) or commentary quote copied from Whisper/memory without `verified_sources.json` verification, any altered letter or missing/colliding diacritic (`تشكيل`), any fabricated or unverified study/book/stat citation, any wrong Surah/Ayah/Book/Chapter/Verse/year attribution, or disrespectful/gimmicky animation on sacred text.
- **Blank-Frame "AI Slideshow" Transition Fail**: Any scene seam in `transitions_audit.jpg` that flashes an empty blank background between outgoing and incoming scenes, OR repeating the exact same plain fade-out/fade-in transition across every cut instead of overlapping causal transitions (`01-video-director/references/transitions-and-sfx.md`).
- **Synthetic White-Noise SFX Fail**: Any sound effect synthesized via Python/NumPy/SciPy white noise or sine tones instead of real recorded foley from `<workspace>/sfx/`, `media-use` Openverse, or the bundled studio SFX library.
- Any blank/NaN WebGL frame in a 3D scene or unseeded jitter in a Sketch scene.

## Repair Loop Policy

- Any score `< 8` or any Hard Fail → patch ONLY the affected sub-compositions, re-run `npx hyperframes check --json`, re-render affected scenes/chapters, and re-verify.
- Cap at **2 repair loops**; if a non-fatal constraint persists, report it transparently in the final delivery report.

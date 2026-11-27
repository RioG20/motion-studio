---
name: 02-long-to-shorts
description: >-
  Transform long-form horizontal (16:9) videos or podcasts into high-retention
  vertical (9:16) YouTube Shorts, Instagram Reels, and TikTok clips inside
  HyperFrames. Mines standalone high-retention clip candidates, presents Arabic
  proposals with tailored vertical visual patterns (Split-Stage UI, Full-Bleed
  Speaker Punch-Ins, Vertical Sketch Pan, 3D Micro-Dive, or Dignified Quote/
  Scripture Spotlight), reuses existing MOTION.md and verified_sources.json,
  and enforces cross-platform 9:16 safe zones and word-by-word captions.
---

# Long-Form to High-Retention Shorts Workflow (16:9 → 9:16)

Turning a long horizontal video into vertical Shorts is **re-direction and vertical recomposition**, NEVER a blind 60-second crop. Every Short must hook at Frame 0, stay self-contained, respect mobile UI overlays, and deliver a clear payoff before the swipe.

Always follow the **Language Split Rule** from `01-video-director`: internal analysis, code, and layout engineering in English; all clip proposals, creative questions, and delivery summaries in clear Arabic (First-Strong RTL).

## 1. Asset Reuse (Zero Redundant Work)

Before probing or transcribing from scratch, check if the parent long-form project or workspace root already has:
- `brand.md` (`./brand.md` or `../brand.md`) → automatically load the channel logo (`LOGO.png`), active publishing platforms (e.g., Facebook & TikTok safe zones), and brand colour tokens without asking the user to repeat them.
- `transcript.json` / `transcript_cut.json` → reuse directly for clip mining.
- `MOTION.md` & `assets/fonts/` → reuse the exact same brand/footage palette and local fonts so Shorts feel visually tied to the main episode.
- `verified_sources.json` → reuse all verified Tier 1 (religious/tafsir) and Tier 2 (studies/books/stats) citations verbatim.

If given a standalone raw long video with no prior files, run Phase 1 of `06-core-editorial` first (probe + word-level transcription + automatic palette extraction).

## 2. Step 1 — Smart Clip Mining & Arabic Proposal Gate

Scan the full transcript for **3 to 7 high-retention, standalone clip candidates** scored on:
1. **Self-Contained Arc**: Makes complete sense without prior episode context (`28–58 s` target; up to `85 s` only if user wants longer Reels/Shorts).
2. **Hook Power (First 1–3 s)**: Opens on a sharp question, surprising claim, concrete number, contrarian angle, or emotional peak.
3. **Clear Payoff**: Lands a memorable takeaway, punchline, or visual reveal before ending.
4. **Source Integrity**: Flag any religious/tafsir or factual claims inside the clip so `08-core-sources` verifies them verbatim.
5. **Best-Fit Vertical Pattern**: Match each candidate to one of the **5 Vertical Shorts Patterns** in [references/shorts-patterns.md](./references/shorts-patterns.md).

### Present Candidates to the User in Arabic (`ask_question` / Proposal Table)
Show a crisp Arabic table of candidates (`رقم المقطع | التوقيت في الفيديو الأصلي | المدة | العنوان والهوك المقترح | النمط البصري الأنسب | لماذا ينجح كشورت؟`), then ask `2–3` focused Arabic questions via `ask_question`:
- Which clip(s) to produce (single best clip, selected numbers, or batch)?
- Target platform priority (`جميع المنصات — منطقة الأمان الصارمة`, `YouTube Shorts`, `Instagram Reels`, `TikTok`)?
- Optional creative tweaks (e.g., Cold-Open punchline hook vs linear start, background music mood, or overriding the suggested visual pattern).

## 3. Step 2 — Shorts-Specific Editorial & Vertical Recomposition

For each approved clip, place it inside the workspace project structure (`المشاريع/<NN>-[Shorts-Pack]-<اسم-المشروع>/short-01/`, `short-02/`, ... with `05-out/` holding all finished MP4s), and strictly follow `01-video-director/references/transitions-and-sfx.md` (overlapping YouTube-grade transitions with zero blank frames + real recorded Foley/CC0 SFX, never Python-synthesized white noise):

1. **Tighter Shorts Cut**:
   - Trim pauses `> 0.30 s` down to `~0.10–0.12 s` (keep `0.20 s` before punchlines; cut cleanly on word boundaries with `15 ms` crossfades).
   - Remove filler words and back-references (`"زي ما قلنا قبل شوية"` → cleanly excised without altering meaning).
   - Master audio to `-14 LUFS / -1.5 dBTP`.
   - **Cold-Open Hook (only if approved)**: Pull a `1.5–2.5 s` peak line to `t = 0.0 s` with a crisp SFX sting, then cut into the main body.
2. **Frame 0 Rule (Non-Negotiable)**:
   - Frame 0 is the thumbnail and the hook: show the speaker's face, the visual payoff, or one bold Arabic hook headline (`<= 5 words`) immediately at `t = 0.0 s`. NEVER start on black or a logo splash.
3. **True Vertical Recomposition (`1080×1920`, `30 fps`)**:
   - Never shrink wide `16:9` graphics into a tiny strip in the middle of a vertical frame.
   - Rebuild horizontal layouts vertically according to the chosen pattern in [references/shorts-patterns.md](./references/shorts-patterns.md):
     - Side-by-side comparisons → **top/bottom vertical stack** or rapid sequential flip.
     - Wide Whiteboard diagrams → **vertical scrolling/panning board** revealing 1 node per beat.
     - Wide 3D scenes → **tight portrait camera framing** (`FOV 42–48`, centered vertical stack/dive).
   - When cropping horizontal speaker footage into `9:16`, center accurately on the speaker's face (use gentle `100% -> 112%` punch-ins on emphasis, never cutting off head/eyes).
4. **Cross-Platform Safe Zones (`1080×1920`)**:
   - Follow HyperFrames' verified universal safe band so TikTok, Reels, and Shorts UI chrome never obscure content:
     - **Universal cross-platform**: `y: 288..1248`, `x: 120..888` (narrowing to `x <= 780` below `y = 840` to clear the right-side like/comment/share rail).
     - Validate with `npx hyperframes check --json --safe-zone <tiktok|reels|shorts>` (or universal defaults).
5. **High-Retention Pacing**:
   - First visual event `<= 1.2 s`, hook promise `<= 3.0 s`, new visual beat/event every `1.5–2.5 s`, Hold Limit `<= 2.5 s` (except calm reading holds for verified Tier 1 sacred texts).
6. **Word-by-Word Arabic Captions**:
   - Dedicated `data-track-kind="captions"` sub-composition.
   - `2–3` words per group for energetic hooks, `3–5` words conversational, max `2` lines, current spoken word highlighted in `var(--accent)` (or highlighter pill behind `var(--ink)` if contrast `< 4.5:1`).
   - Place cleanly in the lower safe band (`bottom >= 672 px` / `y <= 1248`), never over the speaker's face or hero card.
   - Use `window.__hyperframes.fitTextFontSize(..., { maxWidth: 820 })`, `overflow: visible`, full-width centered block, and a hard `tl.set(group, { opacity: 0, visibility: "hidden" }, end)` kill at each group's end.
   - Enlarge typography `~15–25%` over `16:9` equivalents; never shrink text below `34 px` — shorten copy instead.

## 4. Step 3 — Proof Frame, Render & QA Gate

1. Render **2 proof stills per Short** (Frame 0 Hook + Peak Visual Beat with Captions) and verify safe zones + Arabic shaping before full render.
2. Run `npx hyperframes check --json` + Phase 8 QA (`09-core-qa-gate`) verifying:
   - Zero platform UI overlap (safe zones clean).
   - Zero stale lingering captions or disconnected Arabic glyphs.
   - Exact A/V sync (`±2 frames`), `-14 ± 1 LUFS`, and 100% source accuracy for any quoted scripture/study/stat.
3. Deliver final MP4(s) in `out/shorts/` along with suggested Arabic titles, captions, and verified sources summary.

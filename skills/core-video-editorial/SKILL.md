---
name: 06-core-editorial
description: >-
  Probe raw video/audio footage, transcribe with word-level timestamps using
  faster-whisper or HyperFrames media-use, perform tight semantic editorial cuts
  with crossfades, master voice audio to -14 LUFS, apply subtle colour grading,
  and extract automatic footage-driven colour tokens. Use for Phase 1, Phase 2,
  and Phase 3 of any Motion Studio video production.
---

# Core Video Editorial Pipeline (Phases 1–3)

Turns raw footage (talking-head video, screen recording, or voice-only audio) into a clean, tightly cut timeline, word-accurate transcript, mastered voice track, and footage-derived colour palette.

## Optional — Generating Arabic Voiceover via Google AI Studio (`gemini-3.8-flash-tts`)

When producing a **script-only** or **text/source-based** video (such as a verified Hadith, Tafsir, or explainer script with no raw voice recording):
1. Read [references/gemini-tts-director.md](./references/gemini-tts-director.md) and `gemini-api-dev` / `gemini-api-cli`. Always use **`gemini-3.8-flash-tts`** (with **Voice Design** `voices.create` + line-by-line `speech_metadata.style` delivery control) and **`gemini-3.5-transcribe`** — never deprecated `2.5-*` models.
2. Enforce **100% full Arabic diacritics (`تشكيل كامل`)** and expanded phrases (e.g., `صلَّى اللهُ عليهِ وسلَّم` instead of `ﷺ`) to guarantee accurate articulation (`مخارج الحروف والإعراب`).
3. Verify pronunciation by transcribing the generated WAV against `verified_sources.json`, master to `-14 LUFS / -1.5 dBTP`, and extract word-level timestamps so every visual beat lands within `±2 frames`.

## Phase 1 — Probe, Transcribe, Understand

1. **Probe input** with `ffprobe`:
   - Capture `width`, `height`, `fps`, `duration`, audio sample rate/channels.
   - Auto-select format:
     - Vertical (`height > width`) → `9:16` **Shorts mode** (`1080x1920`, 30 fps)
     - Horizontal (`width >= height`) → `16:9` **Long-form mode** (`1920x1080`, 30 fps)
     - Audio-only → ask ONE question (`16:9` or `9:16`, default `16:9`) unless specified.
2. **Word-level transcription**:
   - Prefer `faster-whisper` (`large-v3` if hardware allows, else `medium`, `word_timestamps=True`, language auto) or `media-use` transcribe (`npx hyperframes transcribe`).
   - Save full word-level output to `transcript.json`.
   - Extract a **Terminology Glossary** of every English product, model, library, or CLI command spoken in the transcript and lock its exact spelling across every scene.
3. **Write `brief.md`** (max 12 lines):
   - Topic, target audience, tone, 3–7 core messages, chapters with timestamps, emotional/opinion peaks, and CTA moments.

## Phase 2 — Editorial Cut & Audio Master

Keep the speaker's natural personality and rhythm while removing dead air and friction:

1. **Pause tightening**:
   - Pauses `> 0.40 s` → trim down to `~0.15 s`.
   - Preserve at least `0.25 s` after complete sentences and right before punchlines.
   - Remove isolated loud breaths and mouth clicks.
2. **Semantic cuts**:
   - Cut false starts, repeated takes (keep the final confident take), empty filler words (e.g., Egyptian Arabic `"يعني"`, `"اممم"`, `"آه"`, `"تمام"` when used purely as filler), and zero-value tangents.
   - **Golden rule:** when in doubt, keep it. Never alter meaning or invent statements.
3. **Clean cut mechanics**:
   - Cut ONLY on word boundaries from `transcript.json`, snapped to zero-crossings with `15–20 ms` audio crossfades. Never slice inside a word.
   - Hide jump cuts under a scene/style switch whenever possible; otherwise apply a subtle `100% -> 112%` punch-in on the speaker.
4. **Write `cut_report.md`**:
   - Show `original duration -> new duration`.
   - Include a table of removed ranges (`Original Time | Reason | Removed Text`).
   - Remap `transcript.json` to `transcript_cut.json` on the **NEW timeline**. Every downstream timestamp uses the NEW timeline exclusively.
5. **Voice master chain (FFmpeg)**:
   - `highpass=f=80` → gentle denoise (never metallic/"underwater") → light de-ess → subtle warm EQ → gentle compression → two-pass `loudnorm=I=-14:TP=-1.5:LRA=11`.
   - Output ONE continuous mastered voice track (`assets/voice_master.wav` or `.m4a`) that plays across the whole root composition; mute the speaker `<video>` inside compositions.
6. **Footage treatment (video inputs)**:
   - If footage is flat or dark, apply a natural, light grade via `npx hyperframes media-treatment` (or subtle FFmpeg grade if offline). Preserve natural room warmth and skin tones; never blow out highlights.

## Phase 3 — Automatic Footage Theme & `MOTION.md`

1. **Video inputs**: Run the bundled palette extractor script:
   ```bash
   python "<SKILL_DIR>/scripts/extract_palette.py" "<input_video>" --out palette.json
   ```
   It samples at least 12 frames across the footage, masks skin tones and near-black/near-white pixels, runs deterministic k-means (`k=6`), and checks WCAG `>= 4.5:1` contrast.
2. **Audio-only inputs**: Use `brand.md` if present in the project; otherwise choose a purposeful, high-contrast accent matching the topic mood and document why.
3. **Generate `MOTION.md`** (single source of truth for ALL styles in the video):
   - Colour tokens: `--accent`, `--accent-2`, `--bg-from`, `--bg-to`, `--grid-color`, `--ink`, `--muted`, `--card`, `--card-border`, `--success`, `--error`, `--warning`.
   - Theme mode: default `light` (`L >= 94%` tinted mesh + faint `4%` grid). Switch to tinted `dark` only if footage is very bright/high-key or user requests dark mode.
   - Contrast rule: if `--accent` text fails `4.5:1` on white, use `--accent` as a highlighter-marker background behind `--ink` text.
   - Typography tokens: imported from `07-core-arabic-rtl`.
   - Motion tokens: spring easings, entrance/exit durations, hold limits.
4. **Sound design baseline (when SFX is on)**:
   - **STRICT BAN on synthetic Python/NumPy white-noise SFX**: NEVER generate fake SFX with `np.random` / `scipy` / `np.sin`.
   - Always follow the **3-Tier Real SFX Sourcing Order** in `01-video-director/references/transitions-and-sfx.md`: (1) user's custom library `<workspace>/sfx/` if populated, (2) real recorded CC0/CC-BY foley via `npx hyperframes media-use resolve --type sfx`, (3) bundled studio SFX in `~/.gemini/config/skills/media-use/audio/assets/sfx/` (filtering out melodic chimes when `MUSIC: off` or on religious content).
   - Align whoosh/transition peaks slightly before the visual cut (J-cut), keep sparse (`<= 1 SFX per 1.5 s`), `-20` to `-26 dB` below voice peaks, ducked under speech.
   - Finish final muxed audio with a verification check ensuring `-14 ± 1 LUFS` and `<= -1.5 dBTP`.

---
name: 07-core-arabic-rtl
description: >-
  Enforce sacred Arabic RTL layout, local font loading, mixed Arabic/English
  bidirectional isolation, word/line-only typography animation, caption rules,
  and 9:16 / 16:9 safe zones across every HyperFrames composition and visual
  style. Always load alongside any style skill when producing Arabic or
  bilingual Arabic/English videos.
---

# Core Arabic Motion & Typography Rules

Arabic typography breaks silently in web-to-video engines when treated like Latin text. These rules are **non-negotiable** across UI-Card, Whiteboard Sketch, and 3D Three.js overlay scenes.

## 1. Sacred Arabic Shaping & Direction

- **Global RTL**: Set `dir="rtl"` and `lang="ar"` on `#root` (and on every Arabic container).
- **NEVER animate Arabic letter-by-letter**: Splitting Arabic characters breaks cursive ligatures and turns words into disconnected glyphs. Animate **per word**, **per phrase**, or **per line** only.
- **NEVER add `letter-spacing` to Arabic**: Always keep `letter-spacing: 0` on Arabic runs.
- **Isolate English technical terms**: Wrap every inline English word, model name, library, number+unit, or command inside `<span dir="ltr" class="en-term">...</span>` with `unicode-bidi: isolate; display: inline-block;`.
- **Arabic definite article + English term**: Always format as `الـprompt` (`ال` + tatweel `ـ` + `<span dir="ltr">prompt</span>`).
- **Line height**: Always keep Arabic `line-height >= 1.32` (never tight Latin `1.0–1.1`) so diacritics and descenders never clip.
- **Code / Terminal / Prompt boxes**: Always set `dir="ltr"` and `text-align: left` inside the code viewport, even when the surrounding title and card are RTL.

## 2. Local Typography System — Two Curated Packs (Zero Network Fetch)

Check for a pre-downloaded local font library first (`./fonts/`, `../fonts/`, or `<plugin_root>/fonts/` inside `motion-studio/fonts/`) and copy the needed font files directly into the project's `assets/fonts/` with `@font-face` rules so HyperFrames renders offline and identically every frame.

**Visual Harmony & Flexibility Rule:** Pack A and Pack B below are **modular starting palettes, NOT rigid either/or walls**. Based on the conversation, available assets, and the video's mood, you may stick to one pack OR tastefully **blend** elements across them (e.g., `Amiri` for classical quotes + `Alexandria` / `IBM Plex Sans Arabic` for modern commentary), keeping at most **2–3 harmonious font families** per scene so the frame stays refined.

### Pack A — Heritage, Spiritual & Editorial (`تزكية، أحاديث، قرآن، قصص، تاريخ`)
| Role | Family | Files / Weights |
| :--- | :--- | :--- |
| Quranic Verses (Uthmani/Tashkeel) | `Amiri Quran` | `AmiriQuran-Regular.ttf` (`400`, `line-height >= 2.0`) |
| Hadith, Tafsir & Classical Prose | `Amiri` | `Amiri-Regular.ttf` (`400`), `Amiri-Bold.ttf` (`700`, `line-height >= 1.85`) |
| Short Artistic Hook / Chapter Titles (`2–4` words) | `Aref Ruqaa` | `ArefRuqaa-Regular.ttf` (`400`), `ArefRuqaa-Bold.ttf` (`700`) |
| Captions, Citations & Clean Body | `IBM Plex Sans Arabic` | `500`, `600`, `700` |

### Pack B — Modern, Tech & UI-Card Explainer (`شروحات، تقنية، برمجة، أعمال`)
| Role | Family | Files / Weights |
| :--- | :--- | :--- |
| Arabic Display / Headlines (Preferred) | `Alexandria` *(modern, cleaner than Cairo)* | `Alexandria-Variable.ttf` (`700`, `800`) |
| Arabic Display (Optional Alternative) | `Cairo` | `Cairo-Variable.ttf` (`800`, `900`) |
| Arabic UI / Body / Captions | `IBM Plex Sans Arabic` | `500`, `600`, `700` |
| Latin UI / Numbers | `Inter` | `Inter-Variable.ttf` (`500`, `700`, `800`) |
| Code / Prompts / CLI | `JetBrains Mono` | `JetBrainsMono-Variable.ttf` (`500`, `600`) |

### Size Scale (1080p Reference)
- **16:9 (`1920x1080`)**: Hero `110–150 px`, Scene Titles `72–96 px`, Body/Cards `40–52 px`, Labels/Chips `>= 32 px`.
- **9:16 (`1080x1920`)**: Increase sizes by `~10%` for mobile legibility.
- **Word density limits**: Scene headline `<= 6 words`; card body `<= 12 words`; on-screen text must **summarize/visualize**, never copy the spoken caption word for word.

## 3. Captions Contract

- **Shorts (`9:16`)**: Word-by-word captions ON by default — max `2 lines`, `3–5 words` per chunk, active word highlighted in `var(--accent)` (or highlighter pill behind `var(--ink)` if contrast `< 4.5:1`). Place inside the safe zone, never over the speaker's face or hero module.
- **Long-form (`16:9`)**: Keyword callouts only by default (full captions only if the Control Panel sets `CAPTIONS: on`).

## 4. Safe Zones (Enforced in QA Gate)

- **Shorts (`9:16`, `1080x1920`)**: Keep all essential text, captions, and modules inside `x: 60..1020`, `y: 250..1500` (avoids TikTok/Reels/Shorts UI chrome).
- **Long-form (`16:9`, `1920x1080`)**: Maintain `>= 96 px` outer margins on all four sides (`x: 96..1824`, `y: 96..984`).

## 5. Arabic Sketch & 3D Overlay Notes

- In **Whiteboard Sketch** scenes, do NOT rely on Latin handwriting fonts for Arabic; keep `Cairo` / `IBM Plex Sans Arabic` with organic hand-drawn Rough.js underlines, circles, boxes, and arrows around clean Arabic typography.
- In **3D Three.js** scenes, render crisp Arabic callouts/labels in the HTML/CSS overlay layer on top of the `<canvas>` (or via high-DPI canvas texture only when pinned onto a 3D surface) so Arabic shaping stays razor-sharp.

## 6. Arabic TTS Pronunciation & Pause Hygiene (Zero `-at` Slip Rule)

- Whenever generating Arabic voiceover with TTS (e.g., `gemini-3.8-flash-tts`), **NEVER** place a period (`.`) or long pause right after an un-diacritized word ending in `ة` (*taa marbuta*, such as `المدينة المنورة` or `الهجرة`), which can cause TTS models to mispronounce the stop as `-at` (`المنورتْ` instead of `المنوَّرَه`).
- **Always** add explicit pronunciation guidance in the TTS prompt (*"تُلفظ التاء المربوطة عند الوقف هاءً ساكنةً واضحةً، كقولنا: المنوّرة = المنوّرَه، وليس المنوّرت، مع التزام التشكيل الفصيح"*) AND diacritize key proper nouns and pause-adjacent words (`الْمَدِينَةِ الْمُنَوَّرَةِ`, `جَبَلِ أُحُدٍ`, `جَبَلِ الرُّمَاةِ`).
- **Mandatory Post-TTS Audit**: Check `faster-whisper` word timestamps + pause gaps AND inspect any `ة`-ending proper nouns before locking the final mix.

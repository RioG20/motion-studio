# Creative Director Consultation Gate (Phase 1.5)

Never interrogate the user blindly before understanding their material, and never trap a video inside rigid presets when the topic deserves something fresher.

## 1. Language Split Rule (Strict)

- **Internal & Technical Work → English**: All reasoning, probing, transcription processing, design tokens (`MOTION.md`), code, CSS/GSAP/Rough.js/Three.js implementations, FFmpeg commands, and web/registry research stay in English.
- **User-Facing Communication → Arabic**: Every creative summary, recommendation, `ask_question` prompt/option, review checkpoint, and final delivery report is written in clear, natural Arabic following the First-Strong RTL formatting rule.

## 2. When to Trigger Phase 1.5

Trigger **right after Phase 1 (Probe + Transcribe + Topic Analysis)** — once you actually understand:
- What the video/audio/script is about, its emotional tone, and target audience.
- Whether it is vertical (`9:16`), horizontal (`16:9`), or audio-only.
- Which concrete moments in the transcript naturally invite specific visual treatments (e.g., an architecture explanation, a dramatic comparison, a number payoff, a story anecdote, a spatial/3D concept, or something outside our 3 default packs).

*Skip this consultation ONLY if the user explicitly asked for fully autonomous / zero-questions execution (e.g. "اشتغل أوتوماتيك بدون أسئلة" or "no stops").*

## 3. How to Think Beyond the 3 Built-In Styles (Open Creative Horizon)

Our 3 core Style Packs (`03-style-ui-card`, `04-style-whiteboard`, `05-style-3d-threejs`) are a strong foundation, **NOT a closed wall**. Because you have live web access (`search_web`), `hyperframes-registry` (~450 blocks), `style-sampling`, and full HTML/CSS/SVG/Canvas/WebGL freedom:

1. **Analyze what this specific topic truly wants**:
   - Tech / AI tutorial or tool breakdown → UI-Card + Whiteboard Architecture + subtle 3D stack cutaway.
   - History, documentary, news, or dramatic story → Editorial / Paper Collage, archival newspaper highlights, animated timeline maps, kinetic quotes (`style-sampling` / custom HTML+SVG).
   - Finance, economy, or data-heavy analysis → Crisp Data-Journalism charts, animated ticker callouts, dark editorial contrast.
   - Philosophy, storytelling, or book summary → Atmospheric Whiteboard Sketch + warm kinetic typography + minimal metaphor scenes.
   - Science / hardware / spatial concept → Three.js interactive cutaway + labeled technical blueprint overlays.
2. **Use online research when valuable**:
   - If the topic benefits from a fresh visual language, modern motion reference, real-world asset, or lightweight JS visualization library (e.g., D3, Chart.js, Leaflet/TopoJSON map animations, custom shaders, Lottie), proactively research or inspect `/hyperframes-registry` and propose it as an option to the user!
   - Always verify any proposed external library can be bundled locally inside `video/lib/` and driven deterministically via `window.__timelines` or `hf-seek` (zero runtime network fetch at render time).

## 4. Crafting Dynamic Project-Specific Questions (`ask_question`)

Before calling `ask_question`, present a short **Arabic Creative Read (3–5 bullet summary)** proving you understood the content:
- Core subject & vibe you detected from the video/audio/topic.
- Key visual moments you spotted (with approximate timestamps if from footage/audio).
- Your **recommended creative direction** and *why* it fits this specific piece.

Then ask **2 to 4 dynamic, high-impact questions** tailored ONLY to decisions that matter for *this* project (never ask boilerplate questions whose answer is already obvious from the input):

### Dynamic Question Menu (Pick & Adapt Only What Fits This Project)
1. **Visual Direction & Style Mix** *(almost always worth asking)*:
   - Option 1 `(Recommended)`: Your custom-tailored recommendation for *this* video (e.g., exact hybrid mix of UI-Card + Whiteboard + 3D for specific chapters, OR a fresh bespoke direction like Editorial Documentary / Data-Journalism if the topic demands it).
   - Option 2: Clean single-style focus (e.g., pure Smart UI-Card or pure Whiteboard Sketch).
   - Option 3: A bold alternative creative angle tailored to the topic (e.g., dark cinematic explainer, collage documentary, or data-first motion).
2. **Pacing, Energy & Format** *(when audio-only, or when tone could go either calm/educational or punchy/fast)*:
   - Ask `16:9` vs `9:16` ONLY for audio-only or script-only inputs.
   - Ask pacing/vibe when genuinely ambiguous (e.g., calm deep-dive vs fast high-retention social rhythm).
3. **Audio Mood & Captions** *(when not already specified by user)*:
   - Subtle SFX only vs SFX + low-volume mood-matched background music (`media-use`).
   - Captions preference when ambiguous (e.g., keyword callouts vs full styled subtitles).
4. **Special Topic-Specific Creative Hook** *(optional 1 question when the content has a unique decision)*:
   - Example: *"في الدقيقة 02:15 بتشرح مقارنة بين 3 نماذج — تحب نعرضها كـ مشهد 3D تفاعلي ولا جدول مقارنة سريع؟"*
   - Example: *"هل تحب أبحث عن مراجع بصرية/خرائط حقيقية للموضوع ده وأدمجها في المشاهد؟"*

## 5. Respecting User Autonomy

- Always put your best recommendation first with `(Recommended)`.
- Make it effortless for the user to either pick an option in one click OR type their own completely different vision in "Other".
- Once the user answers, lock their choices into `brief.md` and `MOTION.md`, and execute Phases 2–6 smoothly without further interruptions until the Phase 6 Proof Frames Review Gate.

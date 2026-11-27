# Motion Studio — استوديو المونتاج والموشن جرافيك العربي لـ Antigravity

<p align="center">
  <img src="assets/logo.png" alt="Motion Studio Logo" width="128" />
</p>

حزمة مهارات احترافية ومنظّمة (**Antigravity Plugin** + متوافقة مع وكلاء الذكاء الاصطناعي الآخرين) لتحويل الفيديوهات الخام، التسجيلات الصوتية، السكريبتات، أو الفيديوهات الطويلة إلى فيديوهات عربية أو ثنائية اللغة عالية الجودة وجاهزة للنشر باستخدام **HyperFrames** و **FFmpeg** و **Rough.js** و **Three.js** و **Gemini 3.8 Flash TTS**.

---

## المميزات الأساسية

- **توجيه إبداعي مرن بالعربي (`Phase 1.5`):** يفهم الوكيل الفيديو أو الصوت أو الفكرة أولاً (بالتحليل التقني الإنجليزي الدقيق)، ثم يعرض عليك خلاصة فهمه واقتراحاته الإبداعية وأسئلة مخصّصة بالعربية لتختار أو تمزج الأنماط بحرية بدون قوالب جامدة.
- **ثلاثة أنماط بصرية قابلة للدمج في فيديو واحد طويل (`Hybrid`):**
  1. **`03-style-ui-card`** — كروت الواجهات الذكية (`Smart UI-Card Explainer`) مع `12` موديول شرح وانتقال `Morph` سلس.
  2. **`04-style-whiteboard`** — السبورة والرسم اليدوي المتزامن بـ `Rough.js` / `Excalidraw` ببذور ثابتة بدون اهتزاز.
  3. **`05-style-3d-threejs`** — مشاهد ثلاثية الأبعاد خفيفة بـ `Three.js` متزامنة بدقة فريم بفريم عبر `hf-seek`.
- **تحويل الفيديوهات الطويلة إلى شورتس (`02-long-to-shorts`):** استخراج أفضل المقاطع المكتفية بذاتها وإعادة إخراجها عمودياً (`9:16`) عبر `5` أنماط احترافية مع مناطق أمان `YouTube Shorts / TikTok / Reels` وكابشن كلمة بكلمة.
- **تدقيق صارم للمصادر والنصوص الدينية (`08-core-sources`):**
  - **المستوى الأول:** تحقق حرفي `100%` من النصوص الدينية من أي دين (القرآن الكريم، الحديث، التفاسير، الكتاب المقدس، التوراة...) من المصادر الأصلية بالتشكيل الكامل ومنع الاعتماد على الذاكرة أو `Whisper`.
  - **المستوى الثاني:** التحقق من الدراسات العلمية والكتب والإحصائيات والتواريخ والمصادر التقنية مع إنشاء سجل `verified_sources.json`.
- **تنقلات يوتيوب حقيقية وفولي مسجّل (`transitions-and-sfx.md`):** تداخل مشاهد بدون فريمات فارغة، وتوظيف فولي حقيقي من `Openverse` أو مكتبتك الخاصة مع حظر مؤثرات الضوضاء الاصطناعية.
- **عربي سليم ومكتبة خطوط محلية جاهزة (`fonts/`):** تضم الحزمة `12` خطاً مفتوح المصدر (`Amiri Quran`, `Amiri`, `Aref Ruqaa`, `IBM Plex Sans Arabic`, `Alexandria`, `Cairo`, `Inter`, `JetBrains Mono`) جاهزة للعمل أوفلاين، مع قواعد `RTL` الصارمة.
- **دعم التعليق الصوتي بـ `Gemini 3.8 Flash TTS`:** تصميم صوت عربي مخصّص (`Voice Design`) وإخراج الإلقاء سطراً بسطر مع ضبط التشكيل ومخارج الحروف.
- **بوابة جودة بصرية وصوتية (`09-core-qa-gate`):** فريمات معاينة (`Phase 6`) وفحص نهائي بالـ Contact Sheets ومستوى صوت `-14 LUFS` قبل التسليم.

---

## التثبيت السريع (خطوة واحدة في Antigravity)

### 1. تثبيت حزمة `Motion Studio`

**على Windows (PowerShell):**
```powershell
git clone https://github.com/RioG20/motion-studio.git "$env:USERPROFILE\.gemini\config\plugins\motion-studio"
```

**على macOS / Linux:**
```bash
git clone https://github.com/RioG20/motion-studio.git ~/.gemini/config/plugins/motion-studio
```

> **لتحديث الحزمة لاحقاً عند صدور أي تحسينات:**
> ```bash
> git -C ~/.gemini/config/plugins/motion-studio pull
> ```

### 2. المتطلبات الأساسية (مرة واحدة فقط على جهازك)

1. **الأدوات الأساسية:** `Node.js 22+` و `FFmpeg` (`ffmpeg` / `ffprobe`) و `Python 3.10+`.
2. **حزم Python:**
   ```bash
   pip install pillow faster-whisper google-genai
   ```
3. **مهارات محرك `HyperFrames`:**
   ```bash
   npx hyperframes skills update
   ```
   *(تأكد أن مجلدات `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` موجودة داخل `~/.gemini/config/skills/` ليتعرف عليها Antigravity عالمياً.)*
4. **لتوليد التعليق الصوتي عبر `Gemini 3.8 Flash TTS` (اختياري):**
   - ثبّت إضافة **Gemini API** من Marketplace داخل Antigravity.
   - احصل على مفتاح API من [Google AI Studio](https://aistudio.google.com/apikey) واحفظه في متغير البيئة `GEMINI_API_KEY`:
     ```powershell
     # Windows PowerShell
     [Environment]::SetEnvironmentVariable("GEMINI_API_KEY", "YOUR_API_KEY_HERE", "User")
     ```

### 3. تخصيص هوية قناتك (اختياري)

انسخ القالب [`templates/brand.template.md`](templates/brand.template.md) إلى مجلد مشاريع الفيديو الخاص بك باسم `brand.md` وعدّل اسم قناتك، مسار الشعار، الألوان، والمنصات.

> **استخدام المهارات مع وكلاء آخرين (Claude Code / Cursor / Codex):**
> يمكنك نسخ مجلد `skills/` مباشرةً إلى مجلد مهارات الوكيل الذي تستخدمه (مثل `.agents/skills/` أو `.claude/skills/`).

---

## قائمة المهارات (`01` → `09` في أعلى قائمة `/`)

| الرقم | المهارة | الوظيفة |
| :--- | :--- | :--- |
| `01` | `01-video-director` | المخرج الرئيسي، القائمة التفاعلية، والاستشارة الإبداعية |
| `02` | `02-long-to-shorts` | استخراج وإعادة إخراج الشورتس من الفيديوهات الطويلة (`5` أنماط) |
| `03` | `03-style-ui-card` | نمط الشرح بكروت الواجهات الذكية (`12` موديول) |
| `04` | `04-style-whiteboard` | نمط السبورة والرسم اليدوي (`Rough.js`) |
| `05` | `05-style-3d-threejs` | نمط المشاهد ثلاثية الأبعاد الخفيفة (`Three.js` عبر `hf-seek`) |
| `06` | `06-core-editorial` | المونتاج، التفريغ، قص الصمت، صوت `-14 LUFS`، و `Gemini TTS` |
| `07` | `07-core-arabic-rtl` | قواعد العربي `RTL`، الخطوط المحلية، الكابشن، ومناطق الأمان |
| `08` | `08-core-sources` | التدقيق الصارم في النصوص الدينية والتفاسير والمصادر العامة |
| `09` | `09-core-qa-gate` | فريمات المعاينة (`Phase 6`) وبوابة الجودة النهائية (`Phase 8`) |

---

## كيف تبدأ أول فيديو؟

افتح محادثة جديدة في مجلد مشاريعك واكتب:
- **فيديو جديد (تصوير أو صوت أو فكرة):**
  > `/01-video-director` حلّل الملف المرفق واعرض اقتراحاتك الإبداعية والأسئلة المناسبة قبل البدء.
- **تحويل فيديو طويل إلى شورتس:**
  > `/02-long-to-shorts` استخرج أفضل مقاطع الشورتس من الفيديو المرفق واقترح النمط الأنسب لكل مقطع.
- **استعراض كل الخيارات في أي وقت:**
  > اعرض لي قائمة المونتاج المتاحة في `Motion Studio`.

---

## الترخيص (License)

المشروع مرخّص تحت رخصة **MIT** (انظر [`LICENSE`](LICENSE))؛ الخطوط المرفقة في مجلد `fonts/` هي خطوط Google Fonts مفتوحة المصدر وتخضع لرخصة **SIL OFL 1.1**.

# هوية القناة — Channel Brand Identity Template (`brand.md`)

> انسخ هذا الملف إلى جذر مجلد مشاريع الفيديو الخاص بك باسم `brand.md` وعدّل القيم التالية لهوية قناتك. سيلتقطه `01-video-director` و `02-long-to-shorts` تلقائياً في كل فيديو جديد.
>
> **مبدأ المرونة:** هذه الإعدادات هي المرجع الافتراضي لقناتك وليست قيداً صارماً؛ يمكن للمخرج دمج عناصر أو اقتراح اتجاهات بديلة حسب موضوع كل فيديو وحوارك معه في `Phase 1.5`.

## 1. Channel Profile
- **Channel Name**: `اسم قناتك هنا`
- **Active Publishing Platforms**: `YouTube / TikTok / Facebook Reels / Instagram Reels` *(عدّلها للمنصات التي تنشر عليها فعلياً)*
- **Tone & Editorial Voice**: `هادئ ووقور / تعليمي سريع / تقني عملي ...`

## 2. Official Channel Logo Assets (Optional)
- **Primary Transparent Logo (PNG)**: `./LOGO.png` *(يفضل PNG بخلفية شفافة بدون حواف مربعة)*
- **Placement Preference**:
  - `Frame 0`: ممنوع وضع شاشة شعار فارغة في الفريم `0` (ابدأ بالخطاف مباشرةً).
  - `Watermark`: شعار صغير وهادئ داخل منطقة الأمان (`88–108 px` على `1080×1920`).
  - `End Card`: لقطة ختام هادئة (`1.5–2.2` ثانية) في نهاية الفيديو.

## 3. Brand Colour Tokens (Optional — Leave Blank for Auto Footage Extraction)
| Token | Hex / Value | Role |
| :--- | :--- | :--- |
| `--accent` | `#2563EB` | اللون الأساسي المميز |
| `--accent-2` | `#F59E0B` | اللون الثانوي الداعم |
| `--bg-light-from` | `#F8FAFC` | بداية الخلفية الفاتحة |
| `--bg-light-to` | `#EEF2FF` | نهاية الخلفية الفاتحة |
| `--bg-dark-from` | `#0F172A` | بداية الخلفية الداكنة (اختياري) |
| `--bg-dark-to` | `#1E293B` | نهاية الخلفية الداكنة (اختياري) |
| `--ink` | `#0F172A` | لون النص الأساسي |
| `--muted` | `#475569` | لون النصوص الفرعية والمصادر |

## 4. Typography Pack Preference
- اختر الباقة الافتراضية أو اسمح بالدمج بينهما:
  - **Pack A (تراثي / روحي / قصصي):** `Amiri Quran` + `Amiri` + `Aref Ruqaa` + `IBM Plex Sans Arabic`
  - **Pack B (عصري / تقني / شروحات):** `Alexandria` (أو `Cairo`) + `IBM Plex Sans Arabic` + `Inter` + `JetBrains Mono`

## 5. Default Voice (`Gemini 3.8 Flash TTS` — Optional)
- **Saved Voice ID (`DEFAULT_VOICE_ID`)**: `` *(اتركه فارغاً ليصمّم لك الوكيل صوتاً مخصّصاً في أول مشروع عبر `voices.create` ثم احفظ معرّفه `voice_...` هنا)*
- **Model**: `gemini-3.8-flash-tts`

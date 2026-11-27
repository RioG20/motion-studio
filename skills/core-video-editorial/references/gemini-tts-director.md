# Gemini 3.8 Flash TTS — Arabic Voice Design & Line-by-Line Delivery Director

Always use **`gemini-3.8-flash-tts`** (flagship TTS with Voice Design and per-line `speech_metadata` direction) and **`gemini-3.5-transcribe`** for specialized transcription via the official `google-genai` SDK (`v1beta` Interactions API) or `gemini-api` CLI. Never use deprecated `gemini-2.5-*` or `gemini-2.0-*` models.

## 1. Arabic Articulation & Diacritics Prep (`ضبط مخارج الحروف والتشكيل`)

Before sending ANY Arabic text (especially Hadith, Tafsir, classical prose, or formal narration) to `gemini-3.8-flash-tts`:

1. **Full diacritics (`تشكيل كامل`)**: Always pass fully voweled text (`فتحة، ضمة، كسرة، سكون، شدة، تنوين`) verified by `08-core-sources`. Unvoweled Arabic causes grammatical case errors (`إعراب`) and misread verbs (`مبني للمعلوم/للمجهول`).
2. **Expand ligature symbols into full voweled words**:
   - Replace `ﷺ` with `صلَّى اللهُ عليهِ وسلَّم`
   - Replace `رضي الله عنه` / `ؓ` with `رَضِيَ اللهُ عَنهُ`
   - Never leave abbreviations (`ص`، `ع`، `ج`) in TTS input.
3. **Natural breath & phrasing punctuation**: Place commas (`،`), periods (`.`), and em-dashes carefully at clause boundaries so `gemini-3.8-flash-tts` pauses cleanly without cutting mid-phrase.

## 2. Channel Voice Reuse & Flexible Multi-Voice Direction (`voices.create`)

**Check `./brand.md` or `../brand.md` for a saved `DEFAULT_VOICE_ID` (`voice_...`) first — treat it as the default anchor, not a rigid restriction:**
- For standard single-narrator channel videos, reuse the saved `voice_id` (e.g., `voice_YOUR_SAVED_VOICE_ID`) directly in `speech_config: [{"voice": voice_id}]` for vocal consistency.
- When the conversation, script, or genre calls for variety (e.g., a **two-speaker dialogue**, dramatic contrast, a completely different series, or a custom vibe the user mentions), freely propose or blend a complementary designed voice (`voices.create`) alongside or instead of the default voice!

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

created_voice = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "prompted",
        "display_name": "Dignified Classical Arabic Narrator",
        "gender": "male",
        "language_code": "ar-EG",  # or "ar-SA" / "ar-XA" per project dialect
        "prompted": {
            "input": (
                "A warm, dignified male Classical Arabic narrator in his 40s with "
                "deep resonance, studio clarity, crystal-clear Arabic articulation "
                "(Makharij al-Huruf), and a calm, measured scholarly cadence."
            )
        },
    },
)

voice_id = created_voice.id
if created_voice.sample_audio and created_voice.sample_audio.data:
    with open("voice_preview.wav", "wb") as f:
        f.write(base64.b64decode(created_voice.sample_audio.data))
```

## 3. Line-by-Line Delivery Control (`speech_metadata.style`)

Split the script into **emotional/narrative beats** inside `input[0]["content"]` so every sentence receives tailored tone, pace, and gravitas — rather than flat monotone reading:

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "سَأَلتُ رَسُولَ اللهِ صلَّى اللهُ عليهِ وسلَّم فَأَعطاني، ثُمَّ سَأَلتُهُ فَأَعطاني، ثُمَّ سَأَلتُهُ فَأَعطاني، ثُمَّ قال:",
                "annotations": [{
                    "type": "speech_metadata",
                    "style": "calm, clear Classical Arabic storytelling, crisp articulation, measured pace",
                }],
            },
            {
                "type": "text",
                "text": "يا حَكِيمُ، إنَّ هذا المالَ خَضِرَةٌ حُلوَةٌ، فَمَن أَخَذَهُ بِسَخاوَةِ نَفسٍ بُورِكَ لَهُ فِيهِ، ومَن أَخَذَهُ بِإِشرافِ نَفسٍ لَم يُبارَك لَهُ فِيهِ، كالَّذي يَأكُلُ ولا يَشبَعُ، اليَدُ العُليا خَيرٌ مِنَ اليَدِ السُّفلى.",
                "annotations": [{
                    "type": "speech_metadata",
                    "style": "warm, wise, deeply serene and resonant counsel, slightly slower with brief thoughtful pauses",
                }],
            },
        ],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [{"voice": "voice_YOUR_DESIGNED_VOICE_ID"}],
    },
)

with open("narration_raw.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

## 4. Mandatory Articulation & Loudness Verification

1. **Pronunciation check**: Transcribe `narration_raw.wav` using `gemini-3.5-transcribe` (or `faster-whisper` `large-v3`) and compare every word against `verified_sources.json`. If any classical word or case ending (`إعراب`) was mispronounced, refine the diacritics on that exact line and regenerate ONLY that segment.
2. **Audio master**: Pass the approved WAV through Phase 2 FFmpeg `loudnorm=I=-14:TP=-1.5:LRA=11` to produce `assets/voice_master.wav`.
3. **Word-level sync**: Extract word timestamps from the final mastered WAV so every HyperFrames caption/text reveal lands within `±2 frames`.

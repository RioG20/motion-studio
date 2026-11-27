---
name: 08-core-sources
description: >-
  Verify all primary sources, quotes, and citations before displaying them in a
  video: Tier 1 (100% verbatim zero-tolerance verification for religious texts
  of any faith, Quran, Hadith, Bible, Torah, and classical tafsir/commentaries)
  and Tier 2 (rigorous fact/citation verification for books, scientific studies,
  historical dates, statistics, public quotes, and technical docs). Builds a
  verified_sources.json ledger and blocks unverified or guessed citations.
---

# Core Source & Citation Verification

Every quoted text, study, book excerpt, statistic, historical reference, or sacred scripture displayed on screen must be **verified against its primary source** — never guessed from model memory and never blindly copied from Whisper/ASR transcripts.

## Two Rigor Tiers

### Tier 1 — Religious Texts, Scriptures & Classical Commentaries (100% Verbatim, Zero Tolerance)

Applies to the **Noble Quran, Hadith, Tafsir books, Bible, Torah, Talmud, Hindu/Buddhist canons, and classical theological commentaries**:

1. **Never trust ASR (`Whisper`) or LLM memory**: ASR drops diacritics (`تشكيل`) and alters wording; model memory conflates similar verses (`متشابهات`) or mixes Hadith narrations (`تداخل الروايات`).
2. **Fetch verbatim from authoritative primary sources** (see [references/authoritative-sources.md](./references/authoritative-sources.md)):
   - **Quran**: Fetch byte-for-byte via verified JSON APIs (`api.alquran.cloud` / `api.quran.com`) in Uthmani (`الرسم العثماني`) or fully voweled standard script (`الإملائي المشكول بالكامل`). Wrap in `﴿ ... ﴾` with exact Surah + Ayah citation.
   - **Hadith**: Verify exact wording (`المتن`), book, number, and grading (`صحيح / حسن / ضعيف`) via `dorar.net`, `sunnah.com`, or `shamela.ws`. Never frame a paraphrase (`رواية بالمعنى`) inside verbatim quote marks.
   - **Tafsir & Classical Books**: Verify exact passage, book title, and author (`tafsir.app`, `quran.ksu.edu.sa`, `shamela.ws`, `islamweb.net`).
   - **Bible / Torah / Talmud / Other Faiths**: Verify verbatim text AND exact translation/edition (`فانديك`, `كتاب الحياة`, `اليسوعية`, `KJV`, `ESV`, `Sefaria`, `St-Takla`, `SuttaCentral`, `Gita Supersite`) with exact Book/Chapter/Verse.
3. **Dignified rendering**:
   - Load dedicated Arabic scripture fonts (`Amiri Quran`, `Amiri`, or `Scheherazade New`) locally in `assets/fonts/` with `line-height >= 1.85` so diacritics never clip or collide.
   - Use serene fade/reveal motion ONLY — never bouncy springs, shakes, glitch, or letter-by-letter animation on sacred text.

### Tier 2 — General Primary Sources (Books, Studies, Stats, History, Quotes & Tech Docs)

Applies whenever a video cites **academic papers, books, statistics, reports, historical dates/events, public quotes, benchmarks, or technical documentation**:

1. **Verify against primary sources first**: Check the original paper (DOI / PubMed / arXiv / journal), official report/organization, original book quote, or official documentation via live web search (`search_web`) or user-provided files — avoid unreliable secondary blogs or unsourced social posts.
2. **Never fabricate a citation**: Never invent an author name, study year, journal title, page number, URL, or quote attribution to fill a visual badge.
3. **Discrepancy handling (Flag, Never Silently Alter)**:
   - If the speaker's audio mentions a date, number, quote, or attribution that **conflicts** with the verified primary source, do NOT silently fabricate a matching citation or alter their spoken meaning.
   - Flag the exact discrepancy clearly in Arabic during Phase 1.5 (with the primary source link) so the user decides whether to show a clarifying on-screen note, omit the citation badge, or update the audio/script.
4. **Clean on-screen attribution**: Show concise, readable source badges (e.g., `المصدر: Nature (2024)` or `ابن كثير — تفسير سورة ...`) without cluttering the hero module.

## Universal Workflow & Zero-Guessing Rule

1. **Detect all citable spans** during Phase 1 analysis (religious texts, book quotes, named studies, statistics, dates, named figures' quotes).
2. **User-provided sources take priority** (still sanity-check numbering, spelling, and diacritics).
3. **Zero guessing / mandatory escalation**: If ANY Tier 1 text or critical Tier 2 source cannot be reliably verified (offline, ambiguous quote, multiple editions/translations, or conflicting data), **STOP and ask the user in Arabic**, showing what was heard vs candidate source match(es).
4. **Lock `verified_sources.json` & `verified_sources.md`** before Phase 5 Storyboard:
   - Log every verified quote/citation (`id`, `tier`, `timestamp`, `citation`, `edition_or_source`, `source_url`, `verbatim_text`, `verified: true`).
   - Copy verified text directly from `verified_sources.json` into HyperFrames HTML compositions (zero manual retyping).
   - Include a clean **Sources & References Summary** from `verified_sources.md` in the final Delivery report (ready for the user's YouTube/video description).

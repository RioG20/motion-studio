# Authoritative Primary Sources & Verification Reference

Use these primary sources and APIs to verify **Tier 1 (Sacred & Classical)** and **Tier 2 (General Academic, Historical, Data & Technical)** claims before rendering. Record every used source in `verified_sources.json`.

---

## Tier 1 — Religious Texts, Scriptures & Commentaries

> **Access Strategy (Live-Verified):**
> 1. Prefer the **direct JSON APIs** below first (instant `200 OK`, exact UTF-8 Arabic diacritics).
> 2. Sites protected against raw `curl`/`urllib` scripts (`HTTP 403`) — specifically **`dorar.net`**, **`sunnah.com`**, and **`sefaria.org`** — load cleanly via Antigravity's built-in **`browser` subagent** (`Model: "flash"`). Delegate to `browser` whenever checking Dorar grading/sharh or opening a direct link there (and always stop immediately if a CAPTCHA ever appears).

### 1. Islam — The Noble Quran (`القرآن الكريم`)
Direct `200 OK` JSON APIs (byte-for-byte UTF-8 diacritics):
- **AlQuran Cloud API (Tanzil / King Fahd editions)**:
  - Uthmani: `https://api.alquran.cloud/v1/ayah/<surah>:<ayah>/quran-uthmani`
  - Standard voweled: `https://api.alquran.cloud/v1/ayah/<surah>:<ayah>/quran-simple`
  - Tafsir Muyassar: `https://api.alquran.cloud/v1/ayah/<surah>:<ayah>/ar.muyassar`
- **Quran.com API v4**:
  - `https://api.quran.com/api/v4/quran/verses/uthmani?verse_key=<surah>:<ayah>`
  - `https://api.quran.com/api/v4/quran/verses/imlaei?verse_key=<surah>:<ayah>`
- **Web fallback**: `https://quran.com/<surah>/<ayah>`, `https://quran.ksu.edu.sa/`

### 2. Islam — Hadith (`الحديث النبوي`)
- **Direct `200 OK` Hadith JSON API (`fawazahmed0/hadith-api` on jsDelivr CDN)**:
  - `https://cdn.jsdelivr.net/gh/fawazahmed0/hadith-api@1/editions/ara-<book>/<num>.json`
  - Supported Arabic editions: `ara-bukhari`, `ara-muslim`, `ara-abudawud`, `ara-tirmidhi`, `ara-nasai`, `ara-ibnmajah`, `ara-malik`.
- **Dorar Hadith Encyclopedia (`الدرر السنية — الموسوعة الحديثية والشروح`)**: `https://dorar.net/hadith` (exact wording, Sharh, and scholar grading — **open via `browser` subagent**, since raw `curl`/`urllib` receives `403`).
- **Sunnah.com**: `https://sunnah.com/` (**open via `browser` subagent** or `search_web`).
- **Shamela (`المكتبة الشاملة`)**: `https://shamela.ws/`

### 3. Islam — Tafsir & Classical Books (`كتب التفسير والتراث`)
- **Direct `200 OK` Tafsir JSON API (`spa5k/tafsir_api` on jsDelivr CDN)**:
  - `https://cdn.jsdelivr.net/gh/spa5k/tafsir_api@main/tafsir/<slug>/<surah>/<ayah>.json` (e.g., `ar-tafsir-ibn-kathir`, `ar-tafsir-al-tabari`, `ar-tafseer-al-qurtubi`, `ar-tafseer-al-saddi`, `ar-tafsir-al-baghawi`).
- **Tafsir.app (`الباحث القرآني`)**: `https://tafsir.app/<tafsir>/<surah>/<ayah>` (`200 OK` direct HTTP + web).
- **King Saud University Quran Project**: `https://quran.ksu.edu.sa/`
- **Shamela**: `https://shamela.ws/` | **IslamWeb**: `https://www.islamweb.net/`

### 4. Christianity — Bible & Commentaries
Always lock & cite the exact translation (`فانديك SVD`, `كتاب الحياة`, `اليسوعية`, `KJV`, `ESV`, `NIV`, `NRSV`):
- **Direct `200 OK` Arabic Bible API (`Bolls.life`)**: `https://bolls.life/get-verse/SVD/<book_num>/<chapter>/<verse>/` (Van Dyck `SVD` with full Arabic tashkeel).
- **Direct `200 OK` English Bible API**: `https://bible-api.com/<book>+<chapter>:<verse>?translation=kjv`
- **Web / Browser**: `https://www.biblegateway.com/`, `https://st-takla.org/`, `https://biblehub.com/`

### 5. Judaism — Torah, Tanakh, Talmud & Commentaries
- **Sefaria**: `https://www.sefaria.org/` (use `browser` subagent if direct API call gets `403`).

### 6. Other World Faiths
- **Hindu Canons**: `https://www.gitasupersite.iitk.ac.in/`, `https://www.wisdomlib.org/`, `https://sacred-texts.com/`
- **Buddhist Canons**: `https://suttacentral.net/`

---

## Tier 2 — General Primary Sources

### 1. Scientific & Medical Studies
- **Peer-reviewed journals / DOIs**: Crossref (`doi.org`), PubMed (`pubmed.ncbi.nlm.nih.gov`), Europe PMC, Nature, Science, NEJM, Lancet, arXiv (`arxiv.org`), OpenAlex.
- Always note whether a cited paper is a **peer-reviewed study** vs a **preprint**.

### 2. Statistics, Economics & Official Data
- **Primary institutions**: World Bank (`data.worldbank.org`), IMF, UN Data, WHO, OECD, official government statistical agencies, SEC filings / official company investor reports.
- Always record the **year** of the statistic on screen (`2024`, `2025`, etc.) so numbers aren't presented timelessly.

### 3. History, Books & Public Quotes
- Verify book quotes against digitized primary editions (Archive.org, Google Books preview, Wikisource, Shamela, official publisher excerpts) — never rely on viral quote-image websites (which frequently misattribute quotes).
- For historical dates and encyclopedic facts, cross-check primary records, Britannica, academic histories, or verified archival sources.

### 4. Technology, AI Models & Documentation
- Verify version numbers, pricing, specs, benchmarks, and CLI flags strictly against **official vendor docs, release blogs, GitHub repos, or official model cards**.

---

## `verified_sources.json` Schema

```json
[
  {
    "id": "src-01",
    "tier": 1,
    "timestamp": "00:42.5-00:51.0",
    "category": "islam-quran",
    "citation": "سورة البقرة: 255",
    "edition_or_source": "quran-uthmani",
    "source_url": "https://api.alquran.cloud/v1/ayah/2:255/quran-uthmani",
    "verbatim_text": "...",
    "verified": true,
    "notes": ""
  },
  {
    "id": "src-02",
    "tier": 2,
    "timestamp": "02:10.0-02:18.5",
    "category": "study",
    "citation": "Author et al., Nature (2024)",
    "edition_or_source": "DOI: 10.xxxx/xxxxx",
    "source_url": "https://doi.org/10.xxxx/xxxxx",
    "verbatim_text": "Key verified metric or quote",
    "verified": true,
    "notes": "Matches speaker claim"
  }
]
```

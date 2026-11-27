# Real-World Transitions & Organic SFX Craft Guide (Anti-"AI Slop")

AI-generated videos almost always betray themselves in two places:
1. **Empty fade-out → blank frame → fade-in slide-up** on every single scene cut.
2. **Synthesized Python/NumPy white-noise whooshes and sine beeps** instead of real recorded foley.

Follow this craft guide in every Motion Studio project so transitions feel like top human YouTube / documentary / Apple editors.

---

## 1. Visual Transitions — Zero Blank Frames Between Scenes

### Banned Default ("AI Slideshow" Tell)
- NEVER end Scene A by fading everything to `opacity: 0` onto a blank background, leaving an empty frame at the seam, and fading Scene B in from `opacity: 0, y: +20`.
- NEVER use the exact same transition between every pair of scenes.

### Mandatory Mechanics
1. **Overlap Scenes on Alternating Tracks (`0.35–0.55 s`)**:
   - Mount odd scenes on `data-track-index="0"` and even scenes on `data-track-index="1"` (with higher `z-index` on the incoming scene when revealing over the outgoing one) so Scene A and Scene B **overlap across the seam** — guaranteeing zero blank frames in `transitions_audit.jpg`.
2. **Check `hyperframes-registry` First**:
   - Run `npx hyperframes catalog --tag transition --json` before hand-coding transitions (`cinematic-zoom`, `chromatic-radial-split`, `beat-freeze-cut`, `code-slice-hero`, wipes, camera primitives).
3. **Use `3–5` Distinct Causal Transitions per Video — Mix Freely by Beat & Mood (Never Rigid Either/Or)**:
   - Palettes A and B below are **modular building blocks**, NOT mutually exclusive boxes! Depending on the conversation, pacing, and beat energy, freely **blend** them (for example: a punchy `Zoom-Through` or `Whip Slide` on a Reel's opening hook, followed by calm `Scroll Unroll`, `Shared-Element Morph`, and `Colour Flood` transitions during the deeper explanation) — always mirroring eases across the seam (`power3.in` exit → `power3.out` arrival) and opting into `data-motion-blur="on"` on fast moves.

### Curated Transition Palette A — Dignified / Heritage / Spiritual / Editorial
*(Ideal for Hadith, Tafsir, Quran, History, and Calm Storytelling — respectful, fluid, never frantic)*
- **Manuscript / Scroll Unroll (`clip-path: inset`)**: Incoming scene unrolls smoothly top-to-bottom (`inset(0 0 100% 0) -> inset(0 0 0% 0)`) or RTL right-to-left (`inset(0 0 0 100%) -> inset(0 0 0 0)`) over the outgoing scene over `0.45 s` (`power3.inOut`) with a thin gold/accent leading hairline.
- **Shared-Element Container Morph**: Keep the card/quote frame alive across the seam — widen, shift, or split the existing card into the next layout instead of deleting it and spawning a new box.
- **Soft Depth Push-Through**: Outgoing scene gently pushes forward (`scale: 1 -> 1.09`, `filter: blur(0px) -> blur(8px)`, `opacity: 1 -> 0`) while incoming scene settles smoothly from `scale: 0.94 -> 1.0`, `blur(6px) -> 0` over `0.45 s`.
- **Stage Colour Flood**: Keep the central quote or focal badge anchored while the background smoothly floods from warm parchment (`#FAF6EF`) to deep emerald (`#0E1A13`) — powerful for emotional climaxes or sacred quotes.
- **Ink / Light Iris Reveal**: `clip-path: circle(0% at 50% 45%) -> circle(140% at 50% 45%)` (`0.5 s`, `power2.inOut`) radiating smoothly from the focal element.

### Curated Transition Palette B — Modern YouTube / Tech / High-Retention Shorts
*(Ideal for UI-Card Explainers, Tutorials, SaaS, Data & Fast Shorts)*
- **Motion-Blur Whip Slide (`data-motion-blur="on"`)**: Outgoing scene whips cleanly horizontally (`x: 0 -> 1080` or `-1080`, `0.22 s`, `power3.in`) while incoming scene arrives from the opposite side (`0.32 s`, `power3.out`) with matching velocity at the cut frame.
- **Zoom-Through Focal Object**: Camera pushes rapidly into a button, chip, or keyword (`scale: 1 -> 2.2`, `0.30 s`, `power3.in`), cutting at peak speed into the next scene settling from `scale: 0.85 -> 1.0`.
- **Card-Becomes-World**: A small rounded pill or UI card expands past frame edges (`scale` + `border-radius -> 0`) to become the background canvas of the next scene.
- **Split-Screen / Diagonal Curtain Wipe**: Crisp geometric `clip-path: polygon(...)` wipe synced to a real percussive whoosh.
- **Dip Cut (3-frame intentional beat)**: Darken outgoing frame `~35%` for `0.10 s` right into a crisp matched arrival — signals a chapter shift cleanly.

---

## 2. Real Recorded SFX — Never Synthesize White-Noise Beeps

### Strict Ban
- **NEVER synthesize SFX with Python/NumPy (`np.random` / `scipy.signal.butter` / `np.sin`)** — filtered white noise sounds metallic, flat, and unmistakably "AI-generated".

### Mandatory 3-Tier Real SFX Sourcing Order
1. **Tier 1 — User's Custom Local SFX Library (`<workspace>/sfx/` or `./sfx/`)**:
   - Check this folder first! If the user placed curated YouTube/Premiere foley packs here, prefer them above all else.
2. **Tier 2 — Real Recorded CC0/CC-BY Foley via `media-use` Openverse (Free, No Account Required)**:
   - Retrieve genuine human-recorded foley from Freesound/Openverse via:
     ```bash
     node "<SKILLS>/hyperframes/scripts/plugin-cli.mjs" media-use resolve --type sfx --intent "<concrete foley description>" --project "<video_dir>"
     ```
   - Always use **concrete physical foley queries** (never vague words like `"dramatic"`):
     - *Heritage / Dignified (Non-Musical)*: `"real book page turn"`, `"soft air whoosh transition"`, `"gentle wood knock tap"`, `"fountain pen writing paper"`, `"soft cloth swoosh"`.
     - *Modern / YouTube / UI*: `"fast camera whip whoosh"`, `"crisp mechanical ui click"`, `"soft bubble pop"`, `"deep cinematic bass hit"`, `"keyboard typing short"`.
   - Keep `CREDITS.md` for any CC-BY clip (prefer CC0 whenever close).
3. **Tier 3 — Bundled Studio SFX Library (Offline Fallback)**:
   - Located at `~/.gemini/config/skills/media-use/audio/assets/sfx/` (`19` real studio `.mp3` files indexed in `manifest.json`: `whoosh-short.mp3`, `whoosh.mp3`, `whoosh-cinematic.mp3`, `click-soft.mp3`, `click.mp3`, `pop.mp3`, `impact-bass-1.mp3`, `riser.mp3`, `typing.mp3`, `chime.mp3`, etc.).
   - **Respect `MUSIC: off` / Islamic Non-Musical Rule**: When music is OFF or on religious/Hadith content, NEVER use melodic tones (`chime.mp3`, `sparkle.mp3`, `notification.mp3`, `ping.mp3`); use ONLY pure physical/air foley (`whoosh-short.mp3`, `click-soft.mp3`, or Openverse page-turn / wood / air foley).

### SFX Mixing Craft
- Align the **peak** of every whoosh/swoosh to the exact cut/overlap midpoint (start `0.15–0.25 s` *before* the cut as a J-cut so the sound pulls the eye into the transition!).
- Keep volume tasteful (`-20` to `-26 dB` under voice peaks; roughly `data-volume="0.22"` to `"0.35"`), sparse (`<= 1 SFX per 1.5 s`), and ducked under speech.

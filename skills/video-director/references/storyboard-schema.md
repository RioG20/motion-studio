# Hybrid Director's Storyboard Schema (Phase 5)

Use this unified table format in `storyboard.md` for every single-style or multi-style video. Every timestamp is on the **NEW cut timeline** (`transcript_cut.json`).

## Table Format

| Time | الجملة (Spoken Line) | Beat Type | Style Pack | Scene Mode / Module | Exact On-Screen Text | Trigger Word | SFX | Transition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `00:00.0–00:03.2` | ... | Hook | `ui-card` | Speaker + Floating Chips | ... | ... | subtle whoosh | Speaker morph -> Card |
| `00:03.2–00:11.5` | ... | Steps (3) | `ui-card` | Numbered List Card | ... | ... | soft pop ×3 | Cross-dissolve -> Sketch |
| `00:11.5–00:24.0` | ... | System Flow | `whiteboard` | Growing Rough.js Diagram | ... | ... | pencil stroke | Zoom-in -> 3D Stage |
| `00:24.0–00:31.0` | ... | Layer Cutaway | `3d-threejs` | Exploded 3-Layer Stack | ... | ... | low riser | Cross-fade -> Speaker |

## Pre-Build Verification Checklist

Before building `./video/`, verify every box:
- [ ] **Zero timeline gaps**: Every second from `00:00.0` to `duration` is covered.
- [ ] **Spoken order locked**: No visual reveals a concept before the speaker reaches its `Trigger Word` (`±2 frames`).
- [ ] **No consecutive module repeats**: Never place the same UI module twice in a row.
- [ ] **Hold Limits respected**: `<= 2 s` static in Shorts; `<= 7 s` static in Long-form; full-screen Speaker breather every `60–90 s`.
- [ ] **Reading time valid**: Every text element stays visible at least `0.25 s × word_count + 0.4 s`.
- [ ] **Hybrid cohesion**: Style switches happen on natural **beat/chapter boundaries** (never mid-sentence) and keep the speaker card position consistent when switching between `ui-card` and `whiteboard`.
- [ ] **Hook strength**: Opens with the strongest spoken line; if the opening is soft, add a distilled kinetic hook headline + sound cue without altering spoken words.

---
name: 11-style-on-location
description: >-
  On-location real-footage style for videos shot in car showrooms, exhibitions,
  malls, events, real estate, restaurants, streets and other public places.
  Turns handheld or gimbal footage into a premium commercial/vlog edit with
  object-tracked Arabic callouts and spec HUDs pinned to the car or product
  (CoTracker3 / SAM 2), 3D objects and text inserted into the scene via camera
  tracking (VGGT / GLOMAP), 2.5D parallax from stills (Depth Anything V2),
  cutouts and text-behind-subject, speed ramps, light sweeps and reveal
  transitions. Use whenever the main material is real footage of a place or
  physical product rather than a talking head or pure motion graphics.
---

# Style 11 — On-Location Real Footage (Showrooms, Exhibitions, Public Places)

The footage is the hero. Graphics live **inside** the scene (tracked, occluded, lit like it) instead of floating on top like stickers. Combine with `10-style-pro-3d` for 3D inserts and with `02-long-to-shorts` for vertical cuts.

## 0. Before or right after the shoot — capture guide (send it to the user in Arabic)
Read [references/shooting-guide.md](./references/shooting-guide.md). Key points: lock exposure, 4K 60 fps for speed ramps, slow steady moves, 3–5 s clean holds on every detail (badge, wheel, interior, screen), one 360° orbit if a 3D splat is wanted, record 30 s of room tone.

## 1. Footage analysis (Phase 1, internal)
- Probe, transcribe any speech, then build a **shot log** (`02-plan/shot_log.md`): per clip → subject (car exterior, wheel, interior, crowd, signage), camera move, stability, best 1–3 s, usable for tracking? (enough texture/parallax).
- Pick the strongest 2–3 shots as hero moments; the rest becomes B-roll rhythm.

## 2. Technique menu (choose per beat; mix freely)

| Technique | When | How (details in references) |
| :--- | :--- | :--- |
| **Tracked callout / spec HUD** | Name a part while the camera moves (engine, wheel, screen, price tag) | `scripts/track_points.py` (CoTracker3) → `tracks.json` → HTML label + leader line positioned per frame. [tracking.md](./references/tracking.md) |
| **Mask-tracked highlight** | Outline/glow a whole car or person | SAM 2 masks → feathered highlight or `yt-feather-highlight` spotlight following the mask centroid |
| **Text behind subject** | Big model name behind the car | `npx hyperframes remove-background` cutout above the text layer (`captions.md` "Text behind the speaker") |
| **3D insert via camera solve** | A 3D logo, arrow, floor graphic or floating spec panel that sits in the real space | VGGT (fast) or COLMAP/GLOMAP (static scenes) → camera path JSON → Three.js camera over the footage with a shadow-catcher floor. [camera-solve.md](./references/camera-solve.md) |
| **2.5D parallax still** | A photo of the car/venue that must move | `scripts/depth_map.py` (Depth Anything V2) → displaced plane in Three.js or the `camera-dolly-zoom` block |
| **Speed ramp** | Walk-up, door opening, drive-by | `data-automation` rate lane (fast → 0.3× on the detail → fast), from 60 fps sources |
| **Light sweep** | Paint gloss, badge, product shine | `light-sweep-pass` block or a masked gradient band over the cutout |
| **Reveal transitions** | Between locations/angles | Whip pan matched on motion, object wipe (a pillar/person crossing frame as the cut), zoom-through the badge, match cut on shape (wheel → wheel) |
| **Location card** | Opening a new place | Minimal Arabic location chip + map pin or venue name, `lt-mask-reveal` / `lt-kicker-name` style |
| **Rack focus / dolly zoom** | Emotional hero beat | `rack-focus`, `camera-dolly-zoom` registry blocks |

## 3. Rules that make it look professional
- Graphics obey the scene: tracked labels move with the object, get occluded by foreground (cutout above them), and match the light (warm showroom → warm whites, slight blur when the camera moves fast: `data-motion-blur="on"`).
- One idea per shot: one callout or one HUD at a time, max 2 chips; never cover the product's face (headlights/grille/badge).
- Real colour first: grade footage with `npx hyperframes media-treatment` (`media-use`), never CSS filters; keep car paint colour true.
- Sound: real ambience (room tone, crowd murmur, engine, door thunk) + sparse real foley on reveals; follow `transitions-and-sfx.md`. Music only if `MUSIC: on`.
- Facts on spec HUDs (price, hp, range, dates) must be verified (`08-core-sources`, Tier 2) or come verbatim from the user/brand sheet.
- Privacy in public places: blur faces of bystanders and licence plates unless they are the subject (SAM 2 mask → blur treatment).
- Vertical: reframe with the subject centred, callouts inside `y: 288..1248`.

## 4. Tooling setup (reuse existing GPU env first — never reinstall blindly)
- **Check existing Conda / venv environments & local VFX toolkits FIRST** (`conda env list --json`, plus any `GPU_PYTHON` / local preprocessing modules listed in `brand.md`): reuse pre-installed CUDA `torch`, `MatAnyone`, `SAM 3`/`SAM 2`, `BiRefNet`, `Depth Anything V3/V2`, `DWPose`, `RAFT`, and `Roformer` freely instead of downloading duplicate multi-GB models!
- Only if NO CUDA-enabled environment exists anywhere on the machine: install PyTorch with CUDA matching the GPU (RTX 50-series needs CUDA 12.8+ builds), then `pip install imageio[ffmpeg] av transformers`.
- CoTracker3 and Depth Anything V2 download their weights on first run (internet needed once).
- SAM 2 (`facebookresearch/sam2`) and VGGT (`facebookresearch/vggt`) are optional heavier installs; offer them only when the beat needs them.
- If a tool cannot be installed, fall back: manual keyframed labels (from 3–5 hand-picked positions, eased), static 2D callouts on held frames, or a cutout + text-behind.

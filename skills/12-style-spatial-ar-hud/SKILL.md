---
name: 12-style-spatial-ar-hud
description: >-
  Spatial AR and Mixed Reality HUD visual style over real footage (Apple Vision
  Pro / Meta Quest passthrough aesthetic) for HyperFrames: floating perspective-
  tilted glass Arabic UI panels, 4-point planar Corner Pin tracking via
  CoTracker3 + OpenCV Homography to CSS matrix3d (plus direct Mocha AE Corner
  Pin .txt import), and foreground hand/object occlusion mattes so hands or
  subjects pass naturally in front of floating virtual menus and buttons. Use
  for POV tech/desk videos, car interior/showroom AR overlays, interactive
  product reviews, or futuristic spatial UI over live action.
---

# Style 12 — Spatial AR / Mixed Reality HUD Over Real Footage

Creates the unmistakable **Mixed Reality passthrough** look (like Meta Quest 3 or Apple Vision Pro): translucent, perspective-tilted UI panels, interactive buttons, and live Arabic spec boards floating in 3D space over real footage — with real hands, styluses, or foreground objects passing **in front of** the virtual UI (`Foreground Occlusion`).

## 1. The 3-Layer Depth Sandwich (What Makes It Look Real)

Never just slap flat 2D boxes on top of footage. Build every spatial shot in **3 strict `z-index` layers**:

1. **Layer 1 (`z-index: 10`) — Real Footage**: Graded background `<video muted>` (`npx hyperframes media-treatment`, never CSS filters).
2. **Layer 2 (`z-index: 20`) — Spatial AR Glass HUD**: Perspective-tilted or `matrix3d`-pinned Arabic/bilingual glass UI panels (`backdrop-filter: blur(18px)`, subtle specular `1 px` top/edge rim, soft depth shadow, responsive micro-glow on hover/touch).
3. **Layer 3 (`z-index: 30`) — Foreground Occlusion Matte**: Transparent WebM (`yuva420p`) isolating the user's hand, stylus, person, or foreground car edge, marked with `data-layout-allow-occlusion` so `npx hyperframes check` allows HUD panels behind it. When the hand reaches over a floating button, the hand physically covers the button just like real mixed reality!

## 2. Four Spatial Modes (Pick or Combine per Shot)

| Mode | Visual Effect | Tracking Engine |
| :--- | :--- | :--- |
| **A — Planar Locked (`4-Point Corner Pin`)** | Pins a crisp Arabic UI, dashboard, leaderboard, or screen replacement flush onto a real wall, desk, car screen, or glass surface as the camera moves. | `scripts/planar_track.py` (`CoTracker3` → `OpenCV` homography → per-frame `CSS matrix3d`) **OR** direct **Mocha AE** Corner Pin `.txt` import (`--from-mocha`). |
| **B — Floating Spatial Panel (`3D Perspective`)** | Tilted glass panels hovering in mid-air (floating menus, angled side leaderboards, floating stat cards) anchored smoothly to 1–2 tracked points with subtle `perspective(1200px) rotateY(...) rotateX(...)`. | `11-style-on-location/scripts/track_points.py` (1-point smooth anchor) + CSS 3D tilt. |
| **C — Interactive Hand / Pointer Trigger** | When a hand, finger, or stylus enters a floating button's region, trigger a hover glow, gentle `1 -> 1.04` scale pop, crisp `click-soft.mp3` foley, and state transition synced to the exact touch frame. | Keyed on `t` at the observed touch frame + Layer 3 hand occlusion above the button. |
| **D — Multi-Depth Spatial Stack** | Near primary action bar + mid floating glass card + far angled sidebar reacting with subtle depth offsets to camera pan. | Multiple Layer-2 planes at staggered `translateZ` / parallax multipliers. |

## 3. Running Planar Tracking (CoTracker3 or Mocha AE)

Reuse an existing CUDA Conda/venv Python environment first (`conda env list --json` / `GPU_PYTHON` in local `brand.md`) — never reinstall PyTorch if a CUDA env already exists.

### Option 1 — Automatic 4-Point Tracking (`CoTracker3` + `OpenCV`)
Pick the 4 plane corners (`TL;TR;BR;BL`) in source pixels at timestamp `t` from a frame snapshot:
```bash
python "<SKILL_DIR>/scripts/planar_track.py" --video clip.mp4 \
  --time 1.0 --corners "420,310;1280,290;1310,820;390,850" \
  --panel-size 800x450 --out-size 1920x1080 --out 02-plan/planar_track.json
```

### Option 2 — Direct Mocha AE Corner Pin Import (Highest Precision for Reflections)
If the user tracked a glossy car screen, windshield, or hard surface in **Mocha AE** and exported `After Effects Corner Pin` data to `mocha_pin.txt`:
```bash
python "<SKILL_DIR>/scripts/planar_track.py" --from-mocha mocha_pin.txt \
  --panel-size 800x450 --out-size 1920x1080 --out 02-plan/planar_track.json
```

Both produce the exact same `planar_track.json` containing per-frame `CSS matrix3d(...)` strings ready to inline into a HyperFrames composition.

## 4. Foreground Occlusion Matte (Hand / Subject in Front of HUD)

Check `brand.md` and existing local GPU environments FIRST for pre-installed video matting/segmentation tools before installing anything new:
- **Best quality (if installed locally, e.g., in an AI video toolkit)**: **`MatAnyone`** (flicker-free temporal video alpha matting) or **`SAM 3` / `SAM 2`** (text- or click-prompted mask for `"hand"`, `"stylus"`, `"car"`, `"person"`) → export binary/alpha masks → compose RGBA VP9 WebM via FFmpeg (`alphamerge` + `-c:v libvpx-vp9 -pix_fmt yuva420p`) and mount on Layer 3 (`z-index: 30`, `data-layout-allow-occlusion`).
- **Fast frame/subject cutout**: `BiRefNet` / `rembg` (if installed locally) OR `npx hyperframes remove-background` (`/media-use`).
- **Fallback (if occlusion isn't needed on a shot)**: Place floating AR panels cleanly in open airspace next to the subject so nothing awkwardly clips through them.

## 5. Design & Arabic Legibility Guardrails

- **Frosted dark glass over bright footage**: `background: rgba(14, 18, 28, 0.72)`, `backdrop-filter: blur(18px)`, `border: 1px solid rgba(255, 255, 255, 0.22)`, crisp high-contrast `#F8FAFC` text + `var(--accent)` active states.
- **Sacred Arabic RTL (`07-core-arabic-rtl`)**: Set `dir="rtl"` inside every HUD card, isolate numbers/units/English terms in `<span dir="ltr">`, and keep labels concise (`<= 5 words` per HUD card).
- **Motion realism**: Enable `data-motion-blur="on"` on fast camera pans, mirror real camera smoothness (light 5-frame track smoothing), and pair UI interactions with subtle real foley (`click-soft.mp3`, `whoosh-short.mp3`, zero synthetic Python noise).
- **Safe zones**: Keep readable HUD text inside `9:16` (`y: 288..1248`, `x: 120..780` below `840`) or `16:9` (`96 px` margins).

Read [references/spatial-hud-template.md](./references/spatial-hud-template.md) for the complete 3-layer HyperFrames composition template and FFmpeg alpha-mask recipe.

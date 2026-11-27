# Motion Studio — Extension Guide (Adding Future Styles)

Motion Studio separates **Core Pipeline Skills** (`06-core-editorial`, `07-core-arabic-rtl`, `09-core-qa-gate`) from **Style Packs** (`style-*`). Adding a new visual style later never requires rewriting the editorial, Arabic, audio, or QA pipeline.

## How to Add a New Style Pack Later

1. Create a new folder inside this plugin:
   `~/.gemini/config/plugins/motion-studio/skills/style-<name>/SKILL.md`
2. Define these 4 sections in its `SKILL.md`:
   - **When to use it** (which beat types or video goals trigger it)
   - **Token mapping** (how it reads colours and fonts from `MOTION.md`)
   - **Deterministic render contract** (how it outputs synced frames or clips at `30 fps`, exact resolution)
   - **Hybrid handoff rule** (how it transitions cleanly into/out of `03-style-ui-card`)
3. Add one row for the new style in `01-video-director/SKILL.md` under **Style Packs**.

## Planned Future Style Packs (Ready When Needed)

### A. `style-math-manim` (Mathematical & Algorithmic Visualizations)
- **Engine**: Python `Manim Community` (`manim -qh` / `30 fps`, `1920x1080` or `1080x1920`).
- **Integration**: Render individual math scenes as clean MP4/WebM clips synced to the exact beat duration from `storyboard.md`, colour-matched to `MOTION.md`, and mount them directly as `<video muted>` clips inside a HyperFrames sub-composition alongside Arabic HTML overlay callouts.

### B. `style-saas-launch` (High-Energy Product & App Launch Films)
- **Engine**: `Remotion` (+ `remotion-dev/skills` + `Magic UI`) OR HyperFrames `references/types/launch.md`.
- **Integration**: Beat-synced music bed (`media-use`), rapid kinetic product UI showcases, and optional Three.js device hero reveals.

### C. `style-blender-3d` (Cinematic 3D Product Shots)
- **Engine**: `Blender MCP` for short `3–6 s` hero shots rendered to PNG sequence / MP4 and composited into the HyperFrames root timeline via FFmpeg.

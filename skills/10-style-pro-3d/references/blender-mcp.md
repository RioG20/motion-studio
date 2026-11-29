# Tier C — Blender Hero Shots via MCP

## Preconditions (check, never assume)
1. Blender 4.x installed (`blender --version`).
2. Addon from `github.com/ahujasid/mcp-for-blender` enabled in Blender, server started from its N-panel.
3. MCP server added to Antigravity's `mcp_config.json` (e.g. `{"command":"uvx","args":["mcp-for-blender"]}`), user-approved.
If any is missing, tell the user in Arabic what to install and fall back to Tier A.

## Workflow
1. Scene: import the real model (or Poly Haven/Sketchfab asset via the addon), studio HDRI, curved cyclorama floor, 3-light setup (large top softbox, rim, low fill strip for the paint line).
2. Camera: one move per shot, keyframed at the project fps; focal 35–85 mm; DOF on macro shots.
3. Ask MCP for viewport screenshots to self-check framing and reflections before rendering.
4. Render: Cycles (final) or EEVEE (drafts), exact width/height/fps, PNG sequence with alpha if compositing over footage, else 16-bit PNG.
5. Encode and mount:
   ```bash
   ffmpeg -framerate 30 -i hero_%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 18 hero.webm
   ```
   Mount `hero.webm` as a muted `<video class="clip">` in its own sub-composition; Arabic text stays in HTML above it.
6. Keep Blender shots short (3–8 s) and few; they are the money shots, not the whole film.

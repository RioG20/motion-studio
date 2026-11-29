# 3D Inserts via Camera Solve (Matchmove)

Goal: a 3D object, floor graphic, floating Arabic spec panel or brand logo that stays locked in the real space while the camera moves.

## 1. Solve the camera
- **Static scene, good parallax (showroom walk-around):** FFmpeg frames → COLMAP features → `glomap mapper` (fast global SfM) → cameras + sparse points. Community "AutoTracker" scripts chain FFmpeg + COLMAP + GLOMAP + Blender.
- **Casual handheld / moving people:** `facebookresearch/vggt` (feed-forward camera + depth in seconds) or `mega-sam` for dynamic scenes.
- Export per-frame camera: position, quaternion, focal length (px) → `camera_path.json` `{fps, width, height, fov_y_deg, frames:[{p:[x,y,z], q:[x,y,z,w]}]}`.

## 2. Place the ground and scale
Fit a plane to sparse points on the floor; set it as y = 0 and scale so a known size matches (a car is ~4.5 m long, a wheel ~0.65 m).

## 3. Render over the footage in HyperFrames
- Layer order: footage `<video>` (muted) → Three.js canvas with transparent background → cutout of foreground (if the object must pass behind something) → Arabic HTML labels.
- In `hf-seek`, compute the frame index from the clip time, set `camera.position`/`quaternion` from `camera_path.json`, `camera.fov` from focal length, render.
- Shadow catcher: a plane with `ShadowMaterial({ opacity: 0.3 })` at y = 0 and one directional light matched to the venue's main light direction.
- Match the look: slight motion blur on fast pans, add footage grain over the 3D, match white balance.

## 4. When the solve is not worth it
For short shots or weak parallax, use a planar track (4 corner points tracked with `track_points.py`) and a CSS `matrix3d` homography to stick a flat graphic to a wall, floor or screen.

# Object-Tracked Callouts (CoTracker3 → HyperFrames)

## 1. Pick query points
Choose the frame where the part is clearest and its pixel position (from a snapshot or contact sheet). One point per label (badge centre, wheel hub, screen centre). Query format: `t_seconds,x,y` in source-video pixels.

## 2. Track
```bash
python "<SKILL_DIR>/scripts/track_points.py" clip.mp4 --points "1.2,812,640;1.2,1430,900" --names "badge,wheel" --out 02-plan/tracks.json --max-side 960
```
Output (`tracks.json`):
```json
{ "fps": 30, "width": 3840, "height": 2160, "frames": 180,
  "tracks": { "badge": [[x, y, visible], ...], "wheel": [[x, y, visible], ...] } }
```
Coordinates are in **source pixels**, one entry per source frame; `visible` is 0/1 (occlusion).

## 3. Drive HTML labels in the composition
Copy `tracks.json` into `assets/`, embed it at build time (no fetch at render) by inlining it into a `<script type="application/json" id="tracks">` tag, then:
```js
const data = JSON.parse(document.getElementById('tracks').textContent);
const sx = W / data.width, sy = H / data.height;   // match the video's object-fit/scale
function labelAt(name, t, el, offset = [60, -90]) {
  const f = Math.min(data.frames - 1, Math.max(0, Math.round(t * data.fps)));
  const [x, y, vis] = data.tracks[name][f];
  el.style.transform = `translate(${x * sx + offset[0]}px, ${y * sy + offset[1]}px)`;
  el.style.opacity = vis ? 1 : 0;
}
```
- Call `labelAt` from the scene timeline's `onUpdate` with the scene-local time, or from an `hf-seek` listener (`e.detail.time` minus the clip's `data-start`).
- Draw the leader line as an SVG `<line>` from the tracked point to the label card, updated in the same function.
- If the video is cropped/reframed (9:16 from 16:9), apply the same crop offset and scale before `sx/sy`.
- Smooth jitter: average ±2 frames when building the JSON (the script does a light 5-frame moving average by default).

## 4. Mask tracking (SAM 2, optional)
For a glow/outline around the whole car or person, run `facebookresearch/sam2` video predictor with one click prompt, export per-frame masks as PNG, encode them as a grayscale WebM, and use it as a CSS `mask-image` for a highlight layer — or just use the mask centroid as a track for `yt-feather-highlight`.

## 5. Blur bystanders and plates
Same SAM 2 masks (or a face detector) → blur only those regions via an FFmpeg pre-pass (`boxblur` with an alpha mask overlay), before the clip enters HyperFrames.

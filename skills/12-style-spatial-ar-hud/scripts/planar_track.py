#!/usr/bin/env python3
"""
4-Point Planar Corner Pin Tracker -> Per-Frame CSS matrix3d() JSON for HyperFrames.

Supports TWO modes:
  1. Automatic CoTracker3 GPU tracking from video (--video + --time + --corners)
  2. Direct import of Adobe After Effects / Mocha AE Corner Pin export (--from-mocha)

Math:
  Computes 3x3 perspective homography H mapping HTML element corners
  (0,0), (W,0), (W,H), (0,H) -> tracked destination corners (TL, TR, BR, BL)
  in target composition pixel coordinates, then packs H into column-major CSS
  matrix3d(h00,h10,0,h20, h01,h11,0,h21, 0,0,1,0, h02,h12,0,h22).

Usage (CoTracker3):
  python planar_track.py --video clip.mp4 --time 1.0 \
      --corners "420,310;1280,290;1310,820;390,850" \
      --panel-size 800x450 --out-size 1920x1080 --out planar_track.json

Usage (Mocha AE Corner Pin .txt):
  python planar_track.py --from-mocha mocha_pin.txt \
      --panel-size 800x450 --out-size 1920x1080 --out planar_track.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np


def parse_size(text: str) -> tuple[float, float]:
    parts = re.split(r"[xX×,]", text.strip())
    if len(parts) != 2:
        raise ValueError(f"Expected WxH size, got: {text}")
    return float(parts[0]), float(parts[1])


def solve_homography(src_pts: np.ndarray, dst_pts: np.ndarray) -> np.ndarray:
    """Solve 3x3 planar homography H (normalized with H[2,2] = 1) using pure NumPy DLT."""
    A = []
    for (x, y), (u, v) in zip(src_pts, dst_pts):
        A.append([-x, -y, -1.0, 0.0, 0.0, 0.0, u * x, u * y, u])
        A.append([0.0, 0.0, 0.0, -x, -y, -1.0, v * x, v * y, v])
    A = np.asarray(A, dtype=np.float64)
    _, _, vt = np.linalg.svd(A)
    H = vt[-1].reshape(3, 3)
    if abs(H[2, 2]) > 1e-12:
        H = H / H[2, 2]
    return H


def homography_to_matrix3d(H: np.ndarray) -> str:
    """Pack 3x3 homography H into column-major CSS matrix3d(...) string."""
    vals = [
        H[0, 0], H[1, 0], 0.0, H[2, 0],
        H[0, 1], H[1, 1], 0.0, H[2, 1],
        0.0,     0.0,     1.0, 0.0,
        H[0, 2], H[1, 2], 0.0, H[2, 2],
    ]
    return "matrix3d(" + ",".join(f"{v:.10g}" for v in vals) + ")"


def moving_average_3d(arr: np.ndarray, k: int) -> np.ndarray:
    """Smooth (T, 4, 2) corner array along time axis."""
    if k <= 1 or arr.shape[0] < 3:
        return arr
    pad = k // 2
    kernel = np.ones(k, dtype=np.float64) / k
    out = np.empty_like(arr, dtype=np.float64)
    for c in range(arr.shape[1]):
        for d in range(arr.shape[2]):
            padded = np.pad(arr[:, c, d], (pad, pad), mode="edge")
            out[:, c, d] = np.convolve(padded, kernel, mode="valid")
    return out


def track_with_cotracker(video_path: str, t_sec: float, corners_str: str, max_side: int):
    import imageio.v3 as iio
    import torch
    import torch.nn.functional as F

    pts = [tuple(float(v) for v in p.split(",")) for p in corners_str.split(";")]
    if len(pts) != 4:
        sys.exit("Expected exactly 4 corners: 'xTL,yTL;xTR,yTR;xBR,yBR;xBL,yBL'")

    meta = iio.immeta(video_path, plugin="pyav")
    fps = float(meta.get("fps", 30.0))
    frames = iio.imread(video_path, plugin="pyav")  # (T, H, W, 3)
    T, H, W, _ = frames.shape
    scale = min(1.0, max_side / max(H, W))
    if scale < 1.0:
        t_vid = torch.from_numpy(frames).permute(0, 3, 1, 2).float()
        t_vid = F.interpolate(t_vid, scale_factor=scale, mode="bilinear", align_corners=False)
        small = t_vid.permute(0, 2, 3, 1).clamp(0, 255).byte().numpy()
    else:
        small = frames

    device = "cuda" if torch.cuda.is_available() else "cpu"
    vid_tensor = torch.from_numpy(small).permute(0, 3, 1, 2)[None].float().to(device)
    f0 = min(T - 1, max(0, round(t_sec * fps)))
    queries = torch.tensor(
        [[f0, x * scale, y * scale] for (x, y) in pts],
        dtype=torch.float32,
        device=device,
    )[None]

    model = torch.hub.load("facebookresearch/co-tracker", "cotracker3_offline").to(device)
    with torch.no_grad():
        tracks, vis = model(vid_tensor, queries=queries)

    corners = tracks[0].cpu().numpy() / scale  # (T, 4, 2)
    visible = (vis[0].cpu().numpy().mean(axis=1) >= 0.5).astype(int).tolist()
    return corners, visible, fps, float(W), float(H), device


def parse_mocha_corner_pin(path: str):
    """
    Parse Adobe After Effects / Mocha AE Corner Pin keyframe export (.txt).
    Extracts Frames Per Second, Source Width/Height, and Upper Left, Upper Right,
    Lower Right, Lower Left corner tracks (mapped to TL, TR, BR, BL).
    """
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    fps_m = re.search(r"Units Per Second\s+([\d.]+)", text)
    w_m = re.search(r"Source Width\s+([\d.]+)", text)
    h_m = re.search(r"Source Height\s+([\d.]+)", text)
    fps = float(fps_m.group(1)) if fps_m else 30.0
    src_w = float(w_m.group(1)) if w_m else 1920.0
    src_h = float(h_m.group(1)) if h_m else 1080.0

    section_map = {
        "Upper Left": 0,   # TL
        "Upper Right": 1,  # TR
        "Lower Right": 2,  # BR
        "Lower Left": 3,   # BL
    }
    raw = {0: {}, 1: {}, 2: {}, 3: {}}
    current = None
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        matched_header = False
        for key, idx in section_map.items():
            if key in s and ("Corner Pin" in s or "Effects" in s or s.endswith(key)):
                current = idx
                matched_header = True
                break
        if matched_header:
            continue
        if current is not None:
            parts = s.split()
            if len(parts) >= 3:
                try:
                    frame_idx = int(float(parts[0]))
                    x = float(parts[1])
                    y = float(parts[2])
                    raw[current][frame_idx] = (x, y)
                except ValueError:
                    pass

    all_frames = sorted(set().union(*(d.keys() for d in raw.values())))
    if not all_frames:
        sys.exit(f"No Corner Pin keyframes found in Mocha file: {path}")

    max_f = max(all_frames)
    corners = np.zeros((max_f + 1, 4, 2), dtype=np.float64)
    for c in range(4):
        keys = sorted(raw[c].keys())
        if not keys:
            sys.exit(f"Missing corner {c} in Mocha file: {path}")
        xs = np.interp(range(max_f + 1), keys, [raw[c][k][0] for k in keys])
        ys = np.interp(range(max_f + 1), keys, [raw[c][k][1] for k in keys])
        corners[:, c, 0] = xs
        corners[:, c, 1] = ys

    visible = [1] * (max_f + 1)
    return corners, visible, fps, src_w, src_h, "mocha-ae"


def build_planar_json(corners, visible, fps, src_w, src_h, panel_w, panel_h, out_w, out_h, smooth):
    corners = moving_average_3d(corners, smooth)
    sx = out_w / src_w
    sy = out_h / src_h
    src_quad = np.array(
        [[0.0, 0.0], [panel_w, 0.0], [panel_w, panel_h], [0.0, panel_h]],
        dtype=np.float64,
    )
    matrices = []
    for f in range(corners.shape[0]):
        dst_quad = corners[f].copy()
        dst_quad[:, 0] *= sx
        dst_quad[:, 1] *= sy
        H = solve_homography(src_quad, dst_quad)
        matrices.append(homography_to_matrix3d(H))

    return {
        "fps": fps,
        "source_width": int(src_w),
        "source_height": int(src_h),
        "output_width": int(out_w),
        "output_height": int(out_h),
        "panel_width": int(panel_w),
        "panel_height": int(panel_h),
        "frames": int(corners.shape[0]),
        "visible": visible,
        "matrix3d": matrices,
    }


def main():
    ap = argparse.ArgumentParser(description="4-Point Planar Tracker -> CSS matrix3d JSON")
    ap.add_argument("--video", help="Source video path (CoTracker3 mode)")
    ap.add_argument("--time", type=float, default=0.0, help="Query timestamp in seconds")
    ap.add_argument("--corners", help="'xTL,yTL;xTR,yTR;xBR,yBR;xBL,yBL' in source pixels")
    ap.add_argument("--from-mocha", help="Mocha AE / After Effects Corner Pin .txt export")
    ap.add_argument("--panel-size", default="800x450", help="Nominal HTML panel WxH in CSS px")
    ap.add_argument("--out-size", default="1920x1080", help="Target HyperFrames composition WxH")
    ap.add_argument("--max-side", type=int, default=960, help="CoTracker3 downscale max side")
    ap.add_argument("--smooth", type=int, default=5, help="Temporal smoothing window (frames)")
    ap.add_argument("--out", required=True, help="Output planar_track.json path")
    args = ap.parse_args()

    panel_w, panel_h = parse_size(args.panel_size)
    out_w, out_h = parse_size(args.out_size)

    if args.from_mocha:
        corners, visible, fps, src_w, src_h, engine = parse_mocha_corner_pin(args.from_mocha)
    elif args.video and args.corners:
        corners, visible, fps, src_w, src_h, engine = track_with_cotracker(
            args.video, args.time, args.corners, args.max_side
        )
    else:
        sys.exit("Specify either (--video + --corners) or (--from-mocha <file.txt>).")

    payload = build_planar_json(
        corners, visible, fps, src_w, src_h, panel_w, panel_h, out_w, out_h, args.smooth
    )
    payload["engine"] = engine
    Path(args.out).write_text(json.dumps(payload), encoding="utf-8")
    print(f"Wrote {payload['frames']} matrix3d frames ({engine}) -> {args.out}")


if __name__ == "__main__":
    main()

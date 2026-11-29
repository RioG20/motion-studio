#!/usr/bin/env python3
"""
Track named points through a video with CoTracker3 (offline) and write
HyperFrames-ready JSON: per-frame [x, y, visible] in SOURCE pixels.

Usage:
  python track_points.py clip.mp4 --points "1.2,812,640;1.2,1430,900" \
      --names "badge,wheel" --out tracks.json [--max-side 960] [--smooth 5]

Requires: torch (CUDA build recommended), imageio[ffmpeg], numpy.
First run downloads the model via torch.hub (facebookresearch/co-tracker).
"""
import argparse
import json
import sys

import numpy as np


def load_video(path, max_side):
    import imageio.v3 as iio

    meta = iio.immeta(path, plugin="pyav")
    fps = float(meta.get("fps", 30.0))
    frames = iio.imread(path, plugin="pyav")  # (T, H, W, 3)
    T, H, W, _ = frames.shape
    scale = min(1.0, max_side / max(H, W))
    if scale < 1.0:
        import torch
        import torch.nn.functional as F

        t = torch.from_numpy(frames).permute(0, 3, 1, 2).float()
        t = F.interpolate(t, scale_factor=scale, mode="bilinear", align_corners=False)
        small = t.permute(0, 2, 3, 1).clamp(0, 255).byte().numpy()
    else:
        small = frames
    return small, fps, W, H, scale


def moving_average(arr, k):
    if k <= 1:
        return arr
    pad = k // 2
    padded = np.pad(arr, ((pad, pad), (0, 0)), mode="edge")
    kernel = np.ones(k) / k
    return np.stack([np.convolve(padded[:, i], kernel, mode="valid") for i in range(arr.shape[1])], axis=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--points", required=True, help='"t,x,y;t,x,y" in seconds and source pixels')
    ap.add_argument("--names", required=True, help='"name1,name2"')
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-side", type=int, default=960)
    ap.add_argument("--smooth", type=int, default=5)
    args = ap.parse_args()

    import torch

    names = [n.strip() for n in args.names.split(",")]
    pts = [tuple(float(v) for v in p.split(",")) for p in args.points.split(";")]
    if len(names) != len(pts):
        sys.exit("names and points count differ")

    frames, fps, W, H, scale = load_video(args.video, args.max_side)
    T = frames.shape[0]
    device = "cuda" if torch.cuda.is_available() else "cpu"
    video = torch.from_numpy(frames).permute(0, 3, 1, 2)[None].float().to(device)  # B T C H W

    queries = torch.tensor(
        [[min(T - 1, round(t * fps)), x * scale, y * scale] for (t, x, y) in pts],
        dtype=torch.float32,
        device=device,
    )[None]

    model = torch.hub.load("facebookresearch/co-tracker", "cotracker3_offline").to(device)
    with torch.no_grad():
        tracks, vis = model(video, queries=queries)  # (1,T,N,2), (1,T,N)

    tracks = tracks[0].cpu().numpy() / scale
    vis = vis[0].cpu().numpy()
    out = {"fps": fps, "width": W, "height": H, "frames": int(T), "tracks": {}}
    for i, name in enumerate(names):
        xy = moving_average(tracks[:, i, :], args.smooth)
        out["tracks"][name] = [[round(float(x), 1), round(float(y), 1), int(bool(v))] for (x, y), v in zip(xy, vis[:, i])]

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f)
    print(f"Tracked {len(names)} points over {T} frames on {device} -> {args.out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Deterministic footage colour palette extractor for Motion Studio (Phase 3).
Samples >=12 evenly spaced frames via ffmpeg, masks skin tones and extremes,
runs deterministic k-means (k=6) in pure Python + PIL, and outputs MOTION.md
ready colour tokens with WCAG contrast checks.
"""

import argparse
import colorsys
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image


def run_ffprobe_duration(video_path: str) -> float:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        video_path,
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


def sample_frames(video_path: str, count: int, tmpdir: str) -> list[Path]:
    duration = run_ffprobe_duration(video_path)
    frames: list[Path] = []
    start = min(0.5, duration * 0.05)
    end = max(start + 0.1, duration * 0.95)
    step = (end - start) / max(1, count - 1)
    for i in range(count):
        ts = start + i * step
        out_file = Path(tmpdir) / f"frame_{i:02d}.jpg"
        cmd = [
            "ffmpeg",
            "-y",
            "-ss",
            f"{ts:.3f}",
            "-i",
            video_path,
            "-frames:v",
            "1",
            "-vf",
            "scale=96:-1",
            "-q:v",
            "4",
            str(out_file),
        ]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        if out_file.exists():
            frames.append(out_file)
    return frames


def is_skin_tone(h: float, s: float, v: float) -> bool:
    deg = h * 360.0
    return (0.0 <= deg <= 42.0 or deg >= 345.0) and (0.18 <= s <= 0.72) and (0.30 <= v <= 0.92)


def collect_pixels(frames: list[Path]) -> list[tuple[int, int, int]]:
    pixels: list[tuple[int, int, int]] = []
    for f in frames:
        with Image.open(f) as img:
            rgb = img.convert("RGB")
            for r, g, b in rgb.getdata():
                h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
                if v < 0.14 or v > 0.93 or s < 0.14:
                    continue
                if is_skin_tone(h, s, v):
                    continue
                pixels.append((r, g, b))
    return pixels


def kmeans(pixels: list[tuple[int, int, int]], k: int = 6, iters: int = 20, seed: int = 42):
    rng = random.Random(seed)
    if len(pixels) < k:
        return [((37, 99, 235), 1.0)]
    sample = pixels if len(pixels) <= 4000 else rng.sample(pixels, 4000)
    centroids = [list(p) for p in rng.sample(sample, k)]
    counts = [0] * k

    for _ in range(iters):
        sums = [[0.0, 0.0, 0.0] for _ in range(k)]
        counts = [0] * k
        for r, g, b in sample:
            best_i = 0
            best_d = 1e18
            for i, c in enumerate(centroids):
                d = (r - c[0]) ** 2 + (g - c[1]) ** 2 + (b - c[2]) ** 2
                if d < best_d:
                    best_d = d
                    best_i = i
            sums[best_i][0] += r
            sums[best_i][1] += g
            sums[best_i][2] += b
            counts[best_i] += 1
        for i in range(k):
            if counts[i] > 0:
                centroids[i] = [sums[i][0] / counts[i], sums[i][1] / counts[i], sums[i][2] / counts[i]]

    total = max(1, sum(counts))
    results = []
    for i in range(k):
        if counts[i] > 0:
            rgb = tuple(int(round(x)) for x in centroids[i])
            results.append((rgb, counts[i] / total))
    return results


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def hsl_to_hex(h: float, s: float, l: float) -> str:
    r, g, b = colorsys.hls_to_rgb(h % 1.0, max(0.0, min(1.0, l)), max(0.0, min(1.0, s)))
    return rgb_to_hex((int(round(r * 255)), int(round(g * 255)), int(round(b * 255))))


def rel_luminance(rgb: tuple[int, int, int]) -> float:
    def ch(c: int) -> float:
        x = c / 255.0
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4

    return 0.2126 * ch(rgb[0]) + 0.7152 * ch(rgb[1]) + 0.0722 * ch(rgb[2])


def contrast_ratio(c1: tuple[int, int, int], c2: tuple[int, int, int]) -> float:
    l1, l2 = rel_luminance(c1), rel_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def hue_distance_deg(h1: float, h2: float) -> float:
    d = abs(h1 - h2) * 360.0
    return min(d, 360.0 - d)


def build_tokens(clusters: list[tuple[tuple[int, int, int], float]]) -> dict:
    scored = []
    for rgb, weight in clusters:
        h, l, s = colorsys.rgb_to_hls(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0)
        score = s * (0.4 + min(weight * 2.0, 0.6))
        scored.append((score, rgb, h, l, s, weight))
    scored.sort(key=lambda x: x[0], reverse=True)

    _, accent_rgb, h1, l1, s1, _ = scored[0]
    # Keep accent vibrant and legible
    accent_l = max(0.36, min(0.54, l1))
    accent_s = max(0.58, min(0.88, s1))
    ar, ag, ab = colorsys.hls_to_rgb(h1, accent_l, accent_s)
    accent_rgb = (int(round(ar * 255)), int(round(ag * 255)), int(round(ab * 255)))

    # Pick accent-2 from a distinct cluster or harmonious +35 deg neighbor
    h2 = (h1 + 35.0 / 360.0) % 1.0
    s2 = max(0.45, accent_s * 0.82)
    l2 = max(0.40, min(0.56, accent_l))
    for _, _, ch, cl, cs, _ in scored[1:]:
        if hue_distance_deg(h1, ch) >= 28.0:
            h2, l2, s2 = ch, max(0.38, min(0.56, cl)), max(0.48, min(0.82, cs))
            break

    accent_hex = rgb_to_hex(accent_rgb)
    accent2_hex = hsl_to_hex(h2, s2, l2)
    bg_from = hsl_to_hex(h1, 0.35, 0.96)
    bg_to = hsl_to_hex(h2, 0.30, 0.95)
    dark_bg_from = hsl_to_hex(h1, 0.28, 0.09)
    dark_bg_to = hsl_to_hex(h2, 0.24, 0.13)
    ink_hex = hsl_to_hex(h1, 0.22, 0.11)
    muted_hex = hsl_to_hex(h1, 0.12, 0.42)

    accent_on_white = contrast_ratio(accent_rgb, (255, 255, 255))
    return {
        "clusters": [
            {"hex": rgb_to_hex(rgb), "weight": round(w, 3)} for _, rgb, _, _, _, w in scored
        ],
        "tokens": {
            "accent": accent_hex,
            "accent_2": accent2_hex,
            "bg_light_from": bg_from,
            "bg_light_to": bg_to,
            "bg_dark_from": dark_bg_from,
            "bg_dark_to": dark_bg_to,
            "ink": ink_hex,
            "muted": muted_hex,
            "card": "#FFFFFF",
            "card_border": "rgba(15, 23, 42, 0.08)",
            "success": "#16A34A",
            "error": "#DC2626",
            "warning": "#D97706",
        },
        "contrast": {
            "accent_on_white": accent_on_white,
            "use_accent_as_highlighter": accent_on_white < 4.5,
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Extract footage palette tokens for MOTION.md")
    parser.add_argument("video", help="Path to input video file")
    parser.add_argument("--frames", type=int, default=14, help="Number of frames to sample (>=12)")
    parser.add_argument("--out", help="Optional JSON output file path")
    args = parser.parse_args()

    if not os.path.exists(args.video):
        print(f"Error: video file not found: {args.video}", file=sys.stderr)
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmpdir:
        frames = sample_frames(args.video, max(12, args.frames), tmpdir)
        pixels = collect_pixels(frames)
        clusters = kmeans(pixels, k=6, iters=20, seed=42)
        result = build_tokens(clusters)
        result["frames_sampled"] = len(frames)

    text = json.dumps(result, indent=2)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

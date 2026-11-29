#!/usr/bin/env python3
"""
Depth map from a single image with Depth Anything V2 (for 2.5D parallax).

Usage:
  python depth_map.py photo.jpg --out photo_depth.png [--model small|base|large]

Output: 16-bit grayscale PNG, near = bright. Use it as a displacement map on a
subdivided Three.js plane (or layered cards) and move the camera on t.
Requires: torch, transformers, pillow, numpy.
"""
import argparse

import numpy as np
from PIL import Image

MODELS = {
    "small": "depth-anything/Depth-Anything-V2-Small-hf",
    "base": "depth-anything/Depth-Anything-V2-Base-hf",
    "large": "depth-anything/Depth-Anything-V2-Large-hf",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default="small", choices=MODELS.keys())
    args = ap.parse_args()

    import torch
    from transformers import pipeline

    device = 0 if torch.cuda.is_available() else -1
    pipe = pipeline("depth-estimation", model=MODELS[args.model], device=device)
    img = Image.open(args.image).convert("RGB")
    depth = np.array(pipe(img)["predicted_depth"].squeeze().cpu(), dtype=np.float32)
    depth = (depth - depth.min()) / max(1e-6, depth.max() - depth.min())
    d16 = Image.fromarray((depth * 65535).astype(np.uint16)).resize(img.size, Image.BICUBIC)
    d16.save(args.out)
    print(f"Saved depth map -> {args.out} ({img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()

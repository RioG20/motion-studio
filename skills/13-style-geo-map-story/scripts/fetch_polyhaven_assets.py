# -*- coding: utf-8 -*-
"""
fetch_polyhaven_assets.py — Permanent Motion Studio CC0 3D Asset Auto-Fetcher (Poly Haven API)
Automatically downloads CC0 HDRIs (.exr/.hdr), 2K/4K PBR Texture sets (diff/nor/rough/disp),
and real Photoscanned 3D Models (.gltf + textures) directly into a project's blender assets folder!

Usage:
  python fetch_polyhaven_assets.py --out-dir <dir> --hdri aarfontein_dusk --textures aerial_rocks_04,aerial_grass_rock --models boulder_01,dry_grass_01 --res 2k
"""
import argparse, json, urllib.request
from pathlib import Path

UA = {"User-Agent": "MotionStudioPolyHaven/2.1"}

def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode("utf-8"))

def download(url: str, dest: Path):
    if dest.exists() and dest.stat().st_size > 1000:
        print(f"  [cached] {dest.name}")
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as r:
        dest.write_bytes(r.read())
    print(f"  [downloaded] {dest.name} ({dest.stat().st_size // 1024} KB)")

def fetch_hdri(asset_id: str, res: str, out_dir: Path) -> Path:
    files = get_json(f"https://api.polyhaven.com/files/{asset_id}")
    hdri_node = files.get("hdri", {})
    chosen_res = res if res in hdri_node else sorted(hdri_node.keys())[0]
    fmt = "hdr" if "hdr" in hdri_node[chosen_res] else "exr"
    url = hdri_node[chosen_res][fmt]["url"]
    dest = out_dir / "hdri" / f"{asset_id}_{chosen_res}.{fmt}"
    download(url, dest)
    return dest

def fetch_texture(asset_id: str, res: str, out_dir: Path) -> dict:
    files = get_json(f"https://api.polyhaven.com/files/{asset_id}")
    tdir = out_dir / "textures" / asset_id
    result = {}
    for ch in ("Diffuse", "nor_gl", "Rough", "Displacement"):
        node = files.get(ch)
        if not node:
            continue
        r_key = res if res in node else sorted(node.keys())[0]
        fmt = "jpg" if "jpg" in node[r_key] else ("png" if "png" in node[r_key] else list(node[r_key].keys())[0])
        url = node[r_key][fmt]["url"]
        dest = tdir / f"{asset_id}_{ch}.{fmt}"
        download(url, dest)
        result[ch] = str(dest)
    return result

def fetch_model(asset_id: str, res: str, out_dir: Path) -> Path:
    files = get_json(f"https://api.polyhaven.com/files/{asset_id}")
    gltf_node = files.get("gltf", {})
    if not gltf_node:
        raise RuntimeError(f"Model {asset_id} has no gltf node")
    r_key = res if res in gltf_node else sorted(gltf_node.keys())[0]
    entry = gltf_node[r_key]["gltf"]
    mdir = out_dir / "models" / asset_id
    main_dest = mdir / f"{asset_id}.gltf"
    download(entry["url"], main_dest)
    for rel, inc in (entry.get("include") or {}).items():
        download(inc["url"], mdir / rel)
    return main_dest

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--hdri", default="")
    ap.add_argument("--textures", default="")
    ap.add_argument("--models", default="")
    ap.add_argument("--res", default="2k")
    args = ap.parse_args()
    out = Path(args.out_dir)
    manifest = {"hdri": None, "textures": {}, "models": {}}

    if args.hdri:
        print("Fetching HDRI:", args.hdri)
        manifest["hdri"] = str(fetch_hdri(args.hdri, args.res, out))
    for t in [x.strip() for x in args.textures.split(",") if x.strip()]:
        print("Fetching PBR Texture:", t)
        manifest["textures"][t] = fetch_texture(t, args.res, out)
    for m in [x.strip() for x in args.models.split(",") if x.strip()]:
        print("Fetching 3D Model:", m)
        manifest["models"][m] = str(fetch_model(m, "1k", out))

    (out / "polyhaven_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("POLYHAVEN_MANIFEST_READY:", out / "polyhaven_manifest.json")

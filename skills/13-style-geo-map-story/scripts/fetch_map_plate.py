#!/usr/bin/env python3
"""
Deterministic Satellite/Dark Map Plate + Exact SVG Vector & Landmass Cutout Builder
for Motion Studio (13-style-geo-map-story) inside HyperFrames.

Stitches real Esri World Imagery (satellite) or Carto Dark/Light map tiles into an
exact WxH offline PNG using Web Mercator math, projects Natural Earth (or custom
historical GeoJSON) country/empire polygons into pixel-exact SVG paths, projects
named (lng, lat) waypoints to exact pixels, and optionally clips transparent RGBA
satellite cutout PNGs of individual landmasses so HyperFrames can split, slide,
and rotate real landmasses over the ocean!

Usage:
  python fetch_map_plate.py --center "135.5,36.5" --zoom 5 --size 1080x1920 \
      --style satellite --countries "Japan,South Korea" \
      --points "tokyo:139.69,35.68;seoul:126.98,37.56" \
      --cutout "Japan" --out-dir ./assets/map

Requires only Python stdlib + Pillow (PIL).
"""
import argparse
import json
import math
import re
import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw

TILE_TEMPLATES = {
    "satellite": "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    "dark": "https://a.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}.png",
    "light": "https://a.basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png",
    "dark_nolabels": "https://a.basemaps.cartocdn.com/dark_nolabels/{z}/{x}/{y}.png",
    "light_nolabels": "https://a.basemaps.cartocdn.com/light_nolabels/{z}/{x}/{y}.png",
}

NATURAL_EARTH_URLS = {
    "50m": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson",
    "10m": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson",
}

CACHE_DIR = Path.home() / ".cache" / "motion-studio-maps"


def parse_size(text: str) -> tuple[int, int]:
    parts = re.split(r"[xX×,]", text.strip())
    if len(parts) != 2:
        raise ValueError(f"Expected WxH size, got: {text}")
    return int(parts[0]), int(parts[1])


def lnglat_to_world_px(lng: float, lat: float, zoom: float) -> tuple[float, float]:
    """Web Mercator projection to global pixel coordinates (256 * 2^zoom)."""
    lat = max(-85.05112878, min(85.05112878, lat))
    scale = 256.0 * (2.0 ** zoom)
    x = (lng + 180.0) / 360.0 * scale
    sin_lat = math.sin(math.radians(lat))
    y = (0.5 - math.log((1.0 + sin_lat) / (1.0 - sin_lat)) / (4.0 * math.pi)) * scale
    return x, y


def fetch_bytes(url: str, cache_path: Path | None = None) -> bytes:
    if cache_path and cache_path.exists() and cache_path.stat().st_size > 100:
        return cache_path.read_bytes()
    req = urllib.request.Request(url, headers={"User-Agent": "MotionStudio/1.7 (HyperFrames)"})
    with urllib.request.urlopen(req, timeout=25) as r:
        data = r.read()
    if cache_path:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_bytes(data)
    return data


def stitch_basemap(center_lng: float, center_lat: float, zoom: int, width: int, height: int, style: str) -> tuple[Image.Image, float, float]:
    tmpl = TILE_TEMPLATES.get(style, style)
    cx, cy = lnglat_to_world_px(center_lng, center_lat, zoom)
    top_left_x = cx - width / 2.0
    top_left_y = cy - height / 2.0

    min_tx = int(math.floor(top_left_x / 256.0))
    max_tx = int(math.floor((top_left_x + width - 1) / 256.0))
    min_ty = int(math.floor(top_left_y / 256.0))
    max_ty = int(math.floor((top_left_y + height - 1) / 256.0))

    n_tiles = 1 << zoom
    canvas = Image.new("RGBA", (width, height), (8, 16, 28, 255))
    safe_style = re.sub(r"[^a-zA-Z0-9_-]", "_", style)[:24]

    for tx in range(min_tx, max_tx + 1):
        for ty in range(min_ty, max_ty + 1):
            if ty < 0 or ty >= n_tiles:
                continue
            wrap_tx = tx % n_tiles
            url = tmpl.format(z=zoom, x=wrap_tx, y=ty)
            cache_file = CACHE_DIR / "tiles" / safe_style / f"{zoom}_{wrap_tx}_{ty}.img"
            try:
                raw = fetch_bytes(url, cache_file)
                from io import BytesIO
                tile = Image.open(BytesIO(raw)).convert("RGBA")
                paste_x = int(round(tx * 256 - top_left_x))
                paste_y = int(round(ty * 256 - top_left_y))
                canvas.paste(tile, (paste_x, paste_y))
            except Exception as e:
                print(f"Warn: tile {zoom}/{wrap_tx}/{ty} failed: {e}", file=sys.stderr)

    return canvas, top_left_x, top_left_y


def load_geojson(source: str | None, scale: str) -> dict:
    if source:
        p = Path(source)
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
        cache_name = re.sub(r"[^a-zA-Z0-9._-]", "_", source.split("/")[-1])
        raw = fetch_bytes(source, CACHE_DIR / "geojson" / cache_name)
        return json.loads(raw.decode("utf-8"))
    url = NATURAL_EARTH_URLS[scale]
    raw = fetch_bytes(url, CACHE_DIR / "geojson" / f"ne_{scale}_countries.geojson")
    return json.loads(raw.decode("utf-8"))


def match_feature_name(props: dict, query: str) -> bool:
    q = query.strip().lower()
    for key in ("ADMIN", "NAME", "NAME_LONG", "SOVEREIGNT", "NAME_EN", "ISO_A2", "ISO_A3", "SUBJECTO", "NAME_AR"):
        val = props.get(key)
        if isinstance(val, str) and val.strip().lower() == q:
            return True
    # Substring fallback for historical empire names
    for key in ("NAME", "ADMIN", "SUBJECTO"):
        val = props.get(key)
        if isinstance(val, str) and q in val.strip().lower():
            return True
    return False


def project_ring(ring: list, zoom: int, tl_x: float, tl_y: float) -> list[tuple[float, float]]:
    pts = []
    for coord in ring:
        wx, wy = lnglat_to_world_px(float(coord[0]), float(coord[1]), zoom)
        pts.append((wx - tl_x, wy - tl_y))
    return pts


def rings_to_svg_d(polygons_px: list[list[list[tuple[float, float]]]]) -> str:
    cmds = []
    for poly in polygons_px:
        for ring in poly:
            if len(ring) < 3:
                continue
            parts = [f"M{ring[0][0]:.1f},{ring[0][1]:.1f}"]
            for x, y in ring[1:]:
                parts.append(f"L{x:.1f},{y:.1f}")
            parts.append("Z")
            cmds.append(" ".join(parts))
    return " ".join(cmds)


def extract_polygons(geom: dict, zoom: int, tl_x: float, tl_y: float) -> list[list[list[tuple[float, float]]]]:
    gtype = geom.get("type")
    coords = geom.get("coordinates", [])
    polys = []
    if gtype == "Polygon":
        polys.append([project_ring(r, zoom, tl_x, tl_y) for r in coords])
    elif gtype == "MultiPolygon":
        for p in coords:
            polys.append([project_ring(r, zoom, tl_x, tl_y) for r in p])
    return polys


def make_cutout_png(basemap: Image.Image, polygons_px: list, out_path: Path, outline_width: int = 3):
    """Clip a transparent RGBA satellite cutout of the landmass with crisp white coastline outline."""
    w, h = basemap.size
    mask = Image.new("L", (w, h), 0)
    mdraw = ImageDraw.Draw(mask)
    for poly in polygons_px:
        if poly:
            outer = [(x, y) for x, y in poly[0]]
            if len(outer) >= 3:
                mdraw.polygon(outer, fill=255)
            for hole in poly[1:]:
                if len(hole) >= 3:
                    mdraw.polygon([(x, y) for x, y in hole], fill=0)

    cutout = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    cutout.paste(basemap, (0, 0), mask)

    if outline_width > 0:
        cdraw = ImageDraw.Draw(cutout)
        for poly in polygons_px:
            for ring in poly:
                if len(ring) >= 3:
                    pts = [(x, y) for x, y in ring] + [(ring[0][0], ring[0][1])]
                    cdraw.line(pts, fill=(255, 255, 255, 235), width=outline_width, joint="curve")

    cutout.save(out_path, "PNG", optimize=True)


def main():
    ap = argparse.ArgumentParser(description="Fetch offline satellite/dark map plate + SVG paths + landmass cutouts")
    ap.add_argument("--center", required=True, help="'lng,lat' map center")
    ap.add_argument("--zoom", type=int, default=5, help="Integer Web Mercator zoom level (2..16)")
    ap.add_argument("--size", default="1080x1920", help="Output WxH pixels")
    ap.add_argument("--style", default="satellite", help="satellite | dark | light | dark_nolabels | custom {z}/{x}/{y} URL")
    ap.add_argument("--scale", default="50m", choices=["50m", "10m"], help="Natural Earth vector scale")
    ap.add_argument("--geojson", help="Optional local path or URL to custom/historical GeoJSON")
    ap.add_argument("--countries", default="", help="Comma-separated country/empire names to project")
    ap.add_argument("--cutout", default="", help="Comma-separated names (subset of --countries) to export as RGBA satellite cutout PNGs")
    ap.add_argument("--points", default="", help="Semicolon-separated 'id:lng,lat;id2:lng,lat' waypoints to project")
    ap.add_argument("--out-dir", required=True, help="Output directory")
    args = ap.parse_args()

    lng_s, lat_s = args.center.split(",")
    center_lng, center_lat = float(lng_s), float(lat_s)
    width, height = parse_size(args.size)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    basemap, tl_x, tl_y = stitch_basemap(center_lng, center_lat, args.zoom, width, height, args.style)
    plate_path = out_dir / "map_plate.png"
    basemap.convert("RGB").save(plate_path, "PNG", optimize=True)

    result = {
        "center": [center_lng, center_lat],
        "zoom": args.zoom,
        "width": width,
        "height": height,
        "style": args.style,
        "attribution": "Esri, Maxar, Earthstar Geographics" if args.style == "satellite" else "© CARTO, © OpenStreetMap",
        "plate": "map_plate.png",
        "regions": {},
        "points": {},
        "cutouts": {},
    }

    # Project named waypoints
    if args.points.strip():
        for entry in args.points.split(";"):
            entry = entry.strip()
            if not entry or ":" not in entry:
                continue
            pid, coords = entry.split(":", 1)
            plng, plat = [float(v) for v in coords.split(",")]
            wx, wy = lnglat_to_world_px(plng, plat, args.zoom)
            result["points"][pid.strip()] = {
                "lng": plng,
                "lat": plat,
                "x": round(wx - tl_x, 1),
                "y": round(wy - tl_y, 1),
            }

    # Project countries / historical regions + optional RGBA satellite cutouts
    wanted = [c.strip() for c in args.countries.split(",") if c.strip()]
    cutout_set = {c.strip().lower() for c in args.cutout.split(",") if c.strip()}
    if wanted:
        gj = load_geojson(args.geojson, args.scale)
        features = gj.get("features", [])
        for name in wanted:
            all_polys = []
            for feat in features:
                if match_feature_name(feat.get("properties") or {}, name):
                    all_polys.extend(extract_polygons(feat.get("geometry") or {}, args.zoom, tl_x, tl_y))
            if not all_polys:
                print(f"Warn: no GeoJSON match found for '{name}'", file=sys.stderr)
                continue
            flat_pts = [pt for poly in all_polys for ring in poly for pt in ring]
            xs = [p[0] for p in flat_pts]
            ys = [p[1] for p in flat_pts]
            bbox = [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)]
            result["regions"][name] = {
                "svg_d": rings_to_svg_d(all_polys),
                "bbox": bbox,
                "centroid": [round((bbox[0] + bbox[2]) / 2.0, 1), round((bbox[1] + bbox[3]) / 2.0, 1)],
                "polygon_count": len(all_polys),
            }
            if name.lower() in cutout_set:
                slug = re.sub(r"[^a-zA-Z0-9_-]", "_", name)
                cfile = f"cutout_{slug}.png"
                make_cutout_png(basemap, all_polys, out_dir / cfile, outline_width=3)
                result["cutouts"][name] = cfile

    vec_path = out_dir / "map_vectors.json"
    vec_path.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {plate_path} ({width}x{height}), {len(result['regions'])} regions, {len(result['cutouts'])} cutouts, {len(result['points'])} points -> {vec_path}")


if __name__ == "__main__":
    main()

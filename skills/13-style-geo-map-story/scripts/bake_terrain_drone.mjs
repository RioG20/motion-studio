#!/usr/bin/env node
/**
 * bake_terrain_drone.mjs — Deterministic 2.5D / 3D Drone Terrain & Flat Tactical Map Baker
 *
 * Bakes a real-imagery MapLibre GL JS v5 camera choreography (Flat Tactical Aviation Map,
 * 2.5D/3D Pitched Mountain Terrain Flyover with real AWS Mapzen Terrarium DEM elevation,
 * dynamic pitch/bearing drone orbits, and atmospheric sky) into an all-intra MP4 (-g 1)
 * PLUS per-frame 3D terrain-projected screen coordinates (`coords_per_frame.json`) so
 * HyperFrames JS/Canvas/SVG tactical overlays stick pixel-sharp to 3D mountains & valleys!
 *
 * Usage:
 *   node bake_terrain_drone.mjs --config path/to/camera_plan.json
 */

import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { homedir } from "node:os";
import { pathToFileURL } from "node:url";
import { execSync, spawn } from "node:child_process";

const args = process.argv.slice(2);
const cfgIdx = args.indexOf("--config");
if (cfgIdx === -1 || !args[cfgIdx + 1]) {
  console.error("Usage: node bake_terrain_drone.mjs --config <camera_plan.json> [--software]");
  process.exit(1);
}
const useSoftware = args.includes("--software");
const cfgPath = resolve(args[cfgIdx + 1]);
const cfg = JSON.parse(readFileSync(cfgPath, "utf8"));

// --- Resolve puppeteer-core ---
async function loadPuppeteer() {
  const candidates = [];
  if (process.env.HYPERFRAMES_PUPPETEER_CORE) {
    candidates.push(process.env.HYPERFRAMES_PUPPETEER_CORE);
  }
  try {
    const globalRoot = execSync("npm root -g", { encoding: "utf8" }).trim();
    if (globalRoot) candidates.push(join(globalRoot, "puppeteer-core"));
  } catch {}
  if (process.platform === "win32" && process.env.APPDATA) {
    candidates.push(join(process.env.APPDATA, "npm", "node_modules", "puppeteer-core"));
  }
  candidates.push(join(homedir(), "node_modules", "puppeteer-core"));

  for (const dir of candidates) {
    const pkgJsonPath = join(dir, "package.json");
    if (existsSync(pkgJsonPath)) {
      const pkg = JSON.parse(readFileSync(pkgJsonPath, "utf8"));
      const entry =
        (pkg.exports && pkg.exports["."] && (pkg.exports["."].import || pkg.exports["."].default)) ||
        pkg.module ||
        pkg.main ||
        "lib/esm/puppeteer/puppeteer-core.js";
      const fullEntry = join(dir, entry);
      if (existsSync(fullEntry)) {
        const mod = await import(pathToFileURL(fullEntry).href);
        return mod.default || mod;
      }
    }
  }
  throw new Error(
    "puppeteer-core not found. Install globally: npm install -g puppeteer-core"
  );
}

// --- Resolve Chrome ---
function resolveChrome() {
  if (process.env.CHROME && existsSync(process.env.CHROME)) return process.env.CHROME;
  const winPaths = [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    join(homedir(), "AppData", "Local", "Google", "Chrome", "Application", "chrome.exe"),
  ];
  for (const p of winPaths) if (existsSync(p)) return p;

  const exe = process.platform === "win32" ? "chrome-headless-shell.exe" : "chrome-headless-shell";
  const cacheBase = join(homedir(), ".cache", "puppeteer", "chrome-headless-shell");
  if (existsSync(cacheBase)) {
    for (const v of readdirSync(cacheBase).sort().reverse()) {
      try {
        for (const inner of readdirSync(join(cacheBase, v))) {
          const bin = join(cacheBase, v, inner, exe);
          if (existsSync(bin)) return bin;
        }
      } catch {}
    }
  }
  for (const p of [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
  ]) {
    if (existsSync(p)) return p;
  }
  throw new Error("Chrome binary not found. Set CHROME env var.");
}

const WIDTH = cfg.width || 1080;
const HEIGHT = cfg.height || 1920;
const FPS = cfg.fps || 30;
const DURATION = cfg.duration || 10;
const TOTAL_FRAMES = Math.max(1, Math.round(FPS * DURATION));
const STYLE = cfg.style || "satellite";
const TERRAIN = cfg.terrain || { enabled: true, exaggeration: 2.2, hillshade: true };
const KEYFRAMES = cfg.keyframes || [];
const POINTS = cfg.points || {};
const OUT_VIDEO = resolve(dirname(cfgPath), cfg.outVideo || "terrain_drone.mp4");
const OUT_COORDS = resolve(dirname(cfgPath), cfg.outCoords || "terrain_coords.json");

if (!KEYFRAMES.length) {
  throw new Error("camera_plan.json must contain at least one keyframe.");
}

mkdirSync(dirname(OUT_VIDEO), { recursive: true });
mkdirSync(dirname(OUT_COORDS), { recursive: true });

const TILE_TEMPLATES = {
  satellite: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
  "tactical-dark": "https://a.basemaps.cartocdn.com/dark_nolabels/{z}/{x}/{y}@2x.png",
  "tactical-light": "https://a.basemaps.cartocdn.com/light_nolabels/{z}/{x}/{y}@2x.png",
  topo: "https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}",
};
const TILES = TILE_TEMPLATES[STYLE] || STYLE;
const DEM_TILES = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png";

const PAGE = `<!doctype html>
<html>
<head>
<meta charset="UTF-8" />
<link href="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: ${WIDTH}px; height: ${HEIGHT}px; overflow: hidden; background: #070d12; }
  #map { position: absolute; inset: 0; width: ${WIDTH}px; height: ${HEIGHT}px; }
  .maplibregl-control-container { display: none !important; }
</style>
</head>
<body>
<div id="map"></div>
<script>
  const KEYFRAMES = ${JSON.stringify(KEYFRAMES)};
  const POINTS = ${JSON.stringify(POINTS)};
  const TERRAIN = ${JSON.stringify(TERRAIN)};
  const STYLE_NAME = ${JSON.stringify(STYLE)};

  function easeFn(name, x) {
    x = Math.max(0, Math.min(1, x));
    if (name === "linear") return x;
    if (name === "sine") return -(Math.cos(Math.PI * x) - 1) / 2;
    if (name === "out") return 1 - Math.pow(1 - x, 3);
    if (name === "in") return x * x * x;
    // default cubic inOut
    return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
  }

  function camAtTime(t) {
    if (t <= KEYFRAMES[0].t) return KEYFRAMES[0];
    const last = KEYFRAMES[KEYFRAMES.length - 1];
    if (t >= last.t) return last;
    for (let i = 0; i < KEYFRAMES.length - 1; i++) {
      const a = KEYFRAMES[i], b = KEYFRAMES[i + 1];
      if (t >= a.t && t <= b.t) {
        const raw = b.t === a.t ? 1 : (t - a.t) / (b.t - a.t);
        const k = easeFn(b.ease || "cubic", raw);
        return {
          lng: a.lng + (b.lng - a.lng) * k,
          lat: a.lat + (b.lat - a.lat) * k,
          zoom: a.zoom + (b.zoom - a.zoom) * k,
          pitch: a.pitch + (b.pitch - a.pitch) * k,
          bearing: a.bearing + (b.bearing - a.bearing) * k,
        };
      }
    }
    return last;
  }

  const sources = {
    base: {
      type: "raster",
      tiles: [${JSON.stringify(TILES)}],
      tileSize: 256,
      maxzoom: 18
    }
  };
  const layers = [
    { id: "bg", type: "background", paint: { "background-color": "#070d12" } },
    {
      id: "base",
      type: "raster",
      source: "base",
      paint: STYLE_NAME === "satellite"
        ? { "raster-contrast": 0.08, "raster-saturation": -0.05, "raster-brightness-max": 0.96 }
        : {}
    }
  ];

  if (TERRAIN.enabled) {
    sources.dem = {
      type: "raster-dem",
      tiles: [${JSON.stringify(DEM_TILES)}],
      encoding: "terrarium",
      tileSize: 256,
      maxzoom: 14
    };
    if (TERRAIN.hillshade !== false) {
      sources.hilldem = {
        type: "raster-dem",
        tiles: [${JSON.stringify(DEM_TILES)}],
        encoding: "terrarium",
        tileSize: 256,
        maxzoom: 14
      };
      layers.push({
        id: "hillshade",
        type: "hillshade",
        source: "hilldem",
        paint: {
          "hillshade-exaggeration": TERRAIN.hillshadeExaggeration ?? 0.42,
          "hillshade-shadow-color": "#0c141c",
          "hillshade-highlight-color": "#fff5dc",
          "hillshade-accent-color": "#2b2114",
          "hillshade-illumination-direction": 315
        }
      });
    }
  }

  const first = KEYFRAMES[0];
  const map = new maplibregl.Map({
    container: "map",
    style: {
      version: 8,
      sources,
      layers,
      terrain: TERRAIN.enabled ? { source: "dem", exaggeration: TERRAIN.exaggeration ?? 2.2 } : undefined,
      sky: {
        "sky-color": ${JSON.stringify(cfg.skyColor || "#0b1926")},
        "horizon-color": ${JSON.stringify(cfg.horizonColor || "#3a3226")},
        "fog-color": ${JSON.stringify(cfg.fogColor || "#2a241b")},
        "sky-horizon-blend": 0.65,
        "horizon-fog-blend": 0.55,
        "fog-ground-blend": 0.72
      }
    },
    center: [first.lng, first.lat],
    zoom: first.zoom,
    pitch: first.pitch,
    bearing: first.bearing,
    maxPitch: 85,
    interactive: false,
    attributionControl: false,
    fadeDuration: 0,
    preserveDrawingBuffer: true,
    maxTileCacheSize: 8000,
    canvasContextAttributes: { preserveDrawingBuffer: true, antialias: true }
  });

  window.__ready = new Promise((res) => map.on("load", () => res(true)));

  window.__setTime = (t) => {
    const c = camAtTime(t);
    map.jumpTo({
      center: [c.lng, c.lat],
      zoom: c.zoom,
      pitch: c.pitch,
      bearing: c.bearing
    });
    return c;
  };

  window.__waitIdle = (ms = 8000) => new Promise((res) => {
    const t0 = performance.now();
    (function poll() {
      if (map.loaded() && map.areTilesLoaded()) {
        map.triggerRepaint();
        requestAnimationFrame(() => requestAnimationFrame(() => res(false)));
        return;
      }
      if (performance.now() - t0 > ms) {
        map.triggerRepaint();
        requestAnimationFrame(() => res(true));
        return;
      }
      setTimeout(poll, 35);
    })();
  });

  window.__projectAll = () => {
    const out = {};
    for (const [id, coord] of Object.entries(POINTS)) {
      const p = map.project(coord);
      out[id] = [Math.round(p.x * 10) / 10, Math.round(p.y * 10) / 10];
    }
    return out;
  };
</script>
</body>
</html>`;

const puppeteer = await loadPuppeteer();
const chromePath = resolveChrome();
console.log(`[terrain-drone] Chrome: ${chromePath}`);
console.log(`[terrain-drone] Baking ${TOTAL_FRAMES} frames (${DURATION}s @ ${FPS}fps, ${WIDTH}x${HEIGHT}) -> ${OUT_VIDEO}`);

const launchArgs = [
  "--no-sandbox",
  "--hide-scrollbars",
  "--enable-webgl",
  "--ignore-gpu-blocklist",
  `--window-size=${WIDTH},${HEIGHT}`,
];
if (useSoftware) {
  launchArgs.push("--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader");
} else {
  launchArgs.push("--use-gl=angle");
}

const browser = await puppeteer.launch({
  executablePath: chromePath,
  headless: "new",
  args: launchArgs,
});

// Spawn FFmpeg stdin pipe for all-intra H.264 MP4 (-g 1 for instant seeking in HyperFrames)
const ff = spawn("ffmpeg", [
  "-y",
  "-hide_banner",
  "-loglevel", "warning",
  "-f", "image2pipe",
  "-vcodec", "mjpeg",
  "-r", String(FPS),
  "-i", "-",
  "-c:v", "libx264",
  "-pix_fmt", "yuv420p",
  "-g", "1",
  "-crf", "17",
  "-preset", "fast",
  "-movflags", "+faststart",
  OUT_VIDEO,
], { stdio: ["pipe", "inherit", "inherit"] });

const ffDone = new Promise((res, rej) => {
  ff.on("close", (code) => (code === 0 ? res() : rej(new Error(`ffmpeg exited ${code}`))));
  ff.on("error", rej);
});

const frameCoords = [];
const tStart = Date.now();
let timedOutFrames = 0;

try {
  const page = await browser.newPage();
  await page.setViewport({ width: WIDTH, height: HEIGHT, deviceScaleFactor: 1 });
  await page.setContent(PAGE, { waitUntil: "load" });
  await page.evaluate(() => window.__ready);

  // Pre-warm tiles at keyframe positions so tiles cache immediately
  for (const kf of KEYFRAMES) {
    await page.evaluate((t) => window.__setTime(t), kf.t);
    await page.evaluate(() => window.__waitIdle(12000));
  }

  for (let i = 0; i < TOTAL_FRAMES; i++) {
    const t = i / FPS;
    await page.evaluate((tt) => window.__setTime(tt), t);
    const timedOut = await page.evaluate((ms) => window.__waitIdle(ms), i === 0 ? 12000 : 4500);
    if (timedOut) timedOutFrames++;

    const pts = await page.evaluate(() => window.__projectAll());
    frameCoords.push(pts);

    const imgBuf = await page.screenshot({ type: "jpeg", quality: 94 });
    if (!ff.stdin.write(imgBuf)) {
      await new Promise((r) => ff.stdin.once("drain", r));
    }

    if ((i + 1) % 30 === 0 || i === TOTAL_FRAMES - 1) {
      const elapsed = (Date.now() - tStart) / 1000;
      const fpsRate = (i + 1) / elapsed;
      const eta = (TOTAL_FRAMES - i - 1) / Math.max(0.01, fpsRate);
      console.log(
        `[terrain-drone] ${i + 1}/${TOTAL_FRAMES} (${Math.round(((i + 1) / TOTAL_FRAMES) * 100)}%) · ${fpsRate.toFixed(1)} fr/s · ETA ${eta.toFixed(0)}s`
      );
    }
  }
} finally {
  ff.stdin.end();
  await browser.close();
}

await ffDone;
writeFileSync(
  OUT_COORDS,
  JSON.stringify({ width: WIDTH, height: HEIGHT, fps: FPS, duration: DURATION, totalFrames: TOTAL_FRAMES, frames: frameCoords }),
  "utf8"
);
console.log(
  `[terrain-drone] DONE in ${((Date.now() - tStart) / 1000).toFixed(1)}s (timeouts: ${timedOutFrames}). Coords -> ${OUT_COORDS}`
);

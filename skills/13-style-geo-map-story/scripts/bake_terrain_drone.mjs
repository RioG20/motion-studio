#!/usr/bin/env node
/**
 * bake_terrain_drone.mjs — Deterministic 2.5D / 3D Drone Terrain, Flat Tactical & Historical-Relief Baker
 *
 * Supports:
 *  - "satellite"          : Modern Esri World Imagery + 3D AWS Terrarium DEM + Hillshade
 *  - "historical-relief"  : ZERO modern roads/cities! Pure real 3D AWS Terrarium DEM
 *                           with MapLibre v5 color-relief hypsometric desert/parchment elevation
 *                           + strong hillshade (authentic ancient/historical topography!)
 *  - "tactical-dark"      : Carto Dark + optional 3D DEM
 *  - "tactical-light"     : Carto Light (aviation flight-display) + optional 3D DEM
 *
 * Hardened against distant black unloaded tiles & steep-cliff backface gaps:
 *  - Matches background/fog/sky to terrain palette (never black behind desert mountains)
 *  - Pre-warms tiles every ~1.5s along the entire camera path before recording frame 0
 *  - Waits for full WebGL tile decode before capturing every frame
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

async function loadPuppeteer() {
  const candidates = [];
  if (process.env.HYPERFRAMES_PUPPETEER_CORE) candidates.push(process.env.HYPERFRAMES_PUPPETEER_CORE);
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
  throw new Error("puppeteer-core not found. Install globally: npm install -g puppeteer-core");
}

function resolveChrome() {
  if (process.env.CHROME && existsSync(process.env.CHROME)) return process.env.CHROME;
  const winPaths = [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    join(homedir(), "AppData", "Local", "Google\\Chrome\\Application\\chrome.exe"),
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
  for (const p of ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium"]) {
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
const TERRAIN = cfg.terrain || { enabled: true, exaggeration: 1.75, hillshade: true };
const KEYFRAMES = cfg.keyframes || [];
const POINTS = cfg.points || {};
const OUT_VIDEO = resolve(dirname(cfgPath), cfg.outVideo || "terrain_drone.mp4");
const OUT_COORDS = resolve(dirname(cfgPath), cfg.outCoords || "terrain_coords.json");

// Elevation color ramp for historical-relief (overridable in config for sea-level vs highland regions!)
const RELIEF_RAMP = cfg.reliefColors || [
  "interpolate", ["linear"], ["elevation"],
  -50,  "#2a4654",
  0,    "#3b5d6c",
  10,   "#d7c29e",
  580,  "#cfb892",
  625,  "#c6ab81",
  670,  "#b9986d",
  740,  "#a47e54",
  840,  "#8b623f",
  960,  "#6f4a2e",
  1120, "#593822"
];

if (!KEYFRAMES.length) throw new Error("camera_plan.json must contain at least one keyframe.");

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
const BG_COLOR =
  cfg.bgColor ||
  (STYLE === "historical-relief" ? "#c2a880" : STYLE === "tactical-dark" ? "#0b1117" : "#7d6d58");

const PAGE = `<!doctype html>
<html>
<head>
<meta charset="UTF-8" />
<link href="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/maplibre-gl@5.24.0/dist/maplibre-gl.js"></script>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: ${WIDTH}px; height: ${HEIGHT}px; overflow: hidden; background: ${BG_COLOR}; }
  #map { position: absolute; inset: 0; width: ${WIDTH}px; height: ${HEIGHT}px; }
  .maplibregl-control-container { display: none !important; }
  /* Subtle warm antique parchment grain for historical-relief mode */
  ${STYLE === "historical-relief" ? `
  #parchment-tint {
    position: absolute; inset: 0; pointer-events: none; z-index: 5;
    background:
      radial-gradient(circle at 50% 48%, rgba(255, 244, 214, 0.06) 0%, rgba(72, 46, 20, 0.22) 100%);
    mix-blend-mode: multiply;
  }` : ""}
</style>
</head>
<body>
<div id="map"></div>
${STYLE === "historical-relief" ? '<div id="parchment-tint"></div>' : ""}
<script>
  const KEYFRAMES = ${JSON.stringify(KEYFRAMES)};
  const POINTS = ${JSON.stringify(POINTS)};
  const TERRAIN = ${JSON.stringify(TERRAIN)};
  const STYLE_NAME = ${JSON.stringify(STYLE)};
  const RELIEF_RAMP = ${JSON.stringify(RELIEF_RAMP)};

  function easeFn(name, x) {
    x = Math.max(0, Math.min(1, x));
    if (name === "linear") return x;
    if (name === "sine") return -(Math.cos(Math.PI * x) - 1) / 2;
    if (name === "out") return 1 - Math.pow(1 - x, 3);
    if (name === "in") return x * x * x;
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

  const sources = {};
  const layers = [
    { id: "bg", type: "background", paint: { "background-color": ${JSON.stringify(BG_COLOR)} } }
  ];

  if (STYLE_NAME === "historical-relief") {
    // Pure historical 3D relief: ZERO modern roads, ZERO modern cities!
    sources.dem = { type: "raster-dem", tiles: [${JSON.stringify(DEM_TILES)}], encoding: "terrarium", tileSize: 256, maxzoom: 14 };
    sources.reliefdem = { type: "raster-dem", tiles: [${JSON.stringify(DEM_TILES)}], encoding: "terrarium", tileSize: 256, maxzoom: 14 };
    sources.hilldem = { type: "raster-dem", tiles: [${JSON.stringify(DEM_TILES)}], encoding: "terrarium", tileSize: 256, maxzoom: 14 };
    layers.push({
      id: "color-relief",
      type: "color-relief",
      source: "reliefdem",
      paint: { "color-relief-color": RELIEF_RAMP, "color-relief-opacity": 1 }
    });
    layers.push({
      id: "hillshade",
      type: "hillshade",
      source: "hilldem",
      paint: {
        "hillshade-exaggeration": TERRAIN.hillshadeExaggeration ?? 0.72,
        "hillshade-shadow-color": "#3d2817",
        "hillshade-highlight-color": "#fff4d6",
        "hillshade-accent-color": "#6b4827",
        "hillshade-illumination-direction": 310
      }
    });
  } else {
    sources.base = { type: "raster", tiles: [${JSON.stringify(TILES)}], tileSize: 256, maxzoom: 18 };
    layers.push({
      id: "base",
      type: "raster",
      source: "base",
      paint: STYLE_NAME === "satellite"
        ? { "raster-contrast": 0.06, "raster-saturation": -0.04, "raster-brightness-max": 0.96 }
        : {}
    });
    if (TERRAIN.enabled) {
      sources.dem = { type: "raster-dem", tiles: [${JSON.stringify(DEM_TILES)}], encoding: "terrarium", tileSize: 256, maxzoom: 14 };
      if (TERRAIN.hillshade !== false) {
        sources.hilldem = { type: "raster-dem", tiles: [${JSON.stringify(DEM_TILES)}], encoding: "terrarium", tileSize: 256, maxzoom: 14 };
        layers.push({
          id: "hillshade",
          type: "hillshade",
          source: "hilldem",
          paint: {
            "hillshade-exaggeration": TERRAIN.hillshadeExaggeration ?? 0.42,
            "hillshade-shadow-color": "#2b2116",
            "hillshade-highlight-color": "#fff5dc",
            "hillshade-accent-color": "#4a3925",
            "hillshade-illumination-direction": 315
          }
        });
      }
    }
  }

  const first = KEYFRAMES[0];
  const map = new maplibregl.Map({
    container: "map",
    style: {
      version: 8,
      sources,
      layers,
      terrain: TERRAIN.enabled ? { source: "dem", exaggeration: TERRAIN.exaggeration ?? 1.75 } : undefined,
      sky: {
        "sky-color": ${JSON.stringify(cfg.skyColor || (STYLE === "historical-relief" ? "#4e4132" : "#22303c"))},
        "horizon-color": ${JSON.stringify(cfg.horizonColor || (STYLE === "historical-relief" ? "#c9b087" : "#9c886f"))},
        "fog-color": ${JSON.stringify(cfg.fogColor || (STYLE === "historical-relief" ? "#bfa67e" : "#877660"))},
        "sky-horizon-blend": 0.72,
        "horizon-fog-blend": 0.75,
        "fog-ground-blend": 0.85
      }
    },
    center: [first.lng, first.lat],
    zoom: first.zoom,
    pitch: first.pitch,
    bearing: first.bearing,
    maxPitch: 75,
    interactive: false,
    attributionControl: false,
    fadeDuration: 0,
    preserveDrawingBuffer: true,
    maxTileCacheSize: 10000,
    canvasContextAttributes: { preserveDrawingBuffer: true, antialias: true }
  });

  window.__ready = new Promise((res) => map.on("load", () => res(true)));

  window.__setTime = (t) => {
    const c = camAtTime(t);
    map.jumpTo({ center: [c.lng, c.lat], zoom: c.zoom, pitch: c.pitch, bearing: c.bearing });
    return c;
  };

  window.__waitIdle = (ms = 9000, settleMs = 45) => new Promise((res) => {
    const t0 = performance.now();
    (function poll() {
      if (map.loaded() && map.areTilesLoaded()) {
        map.triggerRepaint();
        requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => res(false), settleMs)));
        return;
      }
      if (performance.now() - t0 > ms) {
        map.triggerRepaint();
        requestAnimationFrame(() => res(true));
        return;
      }
      setTimeout(poll, 40);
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
console.log(`[terrain-drone] Style=${STYLE} | ${TOTAL_FRAMES} frames (${DURATION}s @ ${FPS}fps, ${WIDTH}x${HEIGHT}) -> ${OUT_VIDEO}`);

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

  // Pre-warm tiles every 1.5s across the ENTIRE camera path so distant horizon tiles behind mountains are 100% cached!
  const step = Math.max(1.5, DURATION / 16);
  for (let wt = 0; wt <= DURATION; wt += step) {
    await page.evaluate((t) => window.__setTime(t), Math.min(wt, DURATION));
    await page.evaluate(() => window.__waitIdle(12000, 120));
  }
  await page.evaluate(() => window.__setTime(0));
  await page.evaluate(() => window.__waitIdle(12000, 150));

  for (let i = 0; i < TOTAL_FRAMES; i++) {
    const t = i / FPS;
    await page.evaluate((tt) => window.__setTime(tt), t);
    const timedOut = await page.evaluate((ms) => window.__waitIdle(ms, 20), i === 0 ? 12000 : 6000);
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

# Verified Open-Source Map, Historical Empire & Terrain Datasets

All sources below are free, open, and compatible with `fetch_map_plate.py --geojson <url>` or MapLibre GL JS. Always verify historical dates and territorial claims with `08-core-sources`.

## 1. Modern Countries, Provinces & High-Res Coastlines (`Natural Earth`)
- **Countries (`50m` — fast, clean continental/regional views)**:
  `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson`
- **Countries (`10m` — high-res islands, straits, zoomed-in coasts)**:
  `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson`
- **States / Provinces (`10m`)**:
  `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_1_states_provinces.geojson`
- **Coastlines (`10m`)**:
  `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_coastline.geojson`

## 2. Historical World Borders & Empires (`aourednik/historical-basemaps`)
Pass any historical year directly to `fetch_map_plate.py --geojson <url>` to project real historical empire boundaries onto satellite imagery:
- Base URL pattern:
  `https://raw.githubusercontent.com/aourednik/historical-basemaps/master/geojson/<file>.geojson`
- Notable snapshots (check repo for full index of 50+ eras):
  - Ancient: `world_bc2000.geojson`, `world_bc500.geojson`, `world_bc323.geojson`, `world_bc1.geojson`
  - Early & Classical Islamic Eras: `world_600.geojson`, `world_700.geojson`, `world_800.geojson`, `world_1000.geojson`, `world_1200.geojson`, `world_1279.geojson`
  - Ottoman & Early Modern: `world_1492.geojson`, `world_1500.geojson`, `world_1600.geojson`, `world_1700.geojson`, `world_1815.geojson`
  - Modern History: `world_1914.geojson`, `world_1938.geojson`, `world_1945.geojson`, `world_1994.geojson`, `world_2010.geojson`

## 3. Free Basemap Raster Tiles & 3D Elevation DEM
- **Esri World Imagery (Satellite)**:
  `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}` *(Credit: `Esri, Maxar, Earthstar Geographics`)*
- **Carto Dark (No Labels — ultra-clean for Arabic overlays!)**:
  `https://a.basemaps.cartocdn.com/dark_nolabels/{z}/{x}/{y}.png` *(Credit: `© CARTO, © OpenStreetMap`)*
- **Carto Light (No Labels — warm editorial/paper blends)**:
  `https://a.basemaps.cartocdn.com/light_nolabels/{z}/{x}/{y}.png`
- **AWS Open Data 3D Elevation Tiles (`Terrarium DEM` for MapLibre 3D terrain + hillshade)**:
  `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png` (`encoding: 'terrarium'`)

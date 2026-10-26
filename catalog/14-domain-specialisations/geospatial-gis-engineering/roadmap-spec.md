# Geospatial / GIS Engineering Roadmap

*Shelf 14: Domain Specialisations · branch `geospatial-gis-engineering` · prefix `gis`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Coordinate systems and projections come first; most GIS bugs are data in the wrong projection.
- Desktop GIS (QGIS) comes before code, so spatial operations are understood visually first.
- Spatial databases and Python come next, as they are how GIS is done at scale.
- Remote sensing and web mapping are separate blocks, since they are different specialisations.
- Open data sources include India's Bhuvan alongside OpenStreetMap for this audience.

---

## Stage 1: Foundations

### Parent Block: GIS Fundamentals
- **Block ID:** `block-gis-fundamentals`
- **Type:** Core
- **Description:** How location is represented in data.
- **Sub-blocks:**
  - `Coordinate systems & projections` | **Sub-block ID:** `concept-coordinate-systems` | **Status:** Required
  - `Vector vs raster data` | **Sub-block ID:** `concept-vector-raster` | **Status:** Required
  - `Spatial formats (Shapefile, GeoJSON, GeoTIFF, GeoParquet)` | **Sub-block ID:** `concept-spatial-data-formats` | **Status:** Required
  - `Open geodata (OpenStreetMap, Bhuvan)` | **Sub-block ID:** `concept-open-geodata` | **Status:** Required

### Parent Block: Desktop GIS
- **Block ID:** `block-desktop-gis`
- **Type:** Choice
- **Description:** Explore and analyse spatial data visually.
- **Sub-blocks:**
  - `QGIS` | **Sub-block ID:** `tool-qgis` | **Status:** Recommended
  - `ArcGIS Pro` | **Sub-block ID:** `tool-arcgis-pro` | **Status:** Alternative

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-gis-beginner-projects`
- **Type:** Checkpoint
- **Description:** Make a map of your city in QGIS from OpenStreetMap data, with a clear legend and the right projection.

---

## Stage 2: Spatial Analysis

### Parent Block: Spatial Analysis
- **Block ID:** `block-spatial-analysis`
- **Type:** Core
- **Description:** Answer questions with location.
- **Sub-blocks:**
  - `Buffers, overlays & geoprocessing` | **Sub-block ID:** `concept-geoprocessing` | **Status:** Required
  - `Spatial statistics` | **Sub-block ID:** `concept-spatial-statistics` | **Status:** Required
  - `Network & routing analysis` | **Sub-block ID:** `concept-network-analysis-gis` | **Status:** Required

### Parent Block: Spatial Databases
- **Block ID:** `block-spatial-databases`
- **Type:** Core
- **Description:** Store and query spatial data at scale.
- **Sub-blocks:**
  - `PostGIS` | **Sub-block ID:** `tool-postgis` | **Status:** Required
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Spatial indexes` | **Sub-block ID:** `concept-spatial-indexes` | **Status:** Required

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: GIS in Python
- **Block ID:** `block-python-gis`
- **Type:** Core
- **Description:** Automate spatial work in code.
- **Sub-blocks:**
  - `GeoPandas` | **Sub-block ID:** `tool-geopandas` | **Status:** Required
  - `GDAL / Rasterio` | **Sub-block ID:** `tool-gdal-rasterio` | **Status:** Required
  - `Shapely` | **Sub-block ID:** `tool-shapely` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-gis-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Find the areas of a city farthest from hospitals with PostGIS or GeoPandas, and map the result.

---

## Stage 3: Specialisations

### Parent Block: Remote Sensing
- **Block ID:** `block-remote-sensing`
- **Type:** Core
- **Description:** Analyse satellite and aerial imagery.
- **Sub-blocks:**
  - `Satellite imagery & spectral bands` | **Sub-block ID:** `concept-satellite-imagery` | **Status:** Required
  - `Image classification` | **Sub-block ID:** `concept-image-classification` | **Status:** Required | **Shared with:** 1 other branch
  - `Google Earth Engine` | **Sub-block ID:** `tool-google-earth-engine` | **Status:** Required

### Parent Block: Web Mapping
- **Block ID:** `block-web-mapping`
- **Type:** Core
- **Description:** Put interactive maps on the web.
- **Sub-blocks:**
  - `Leaflet / MapLibre` | **Sub-block ID:** `tool-leaflet-maplibre` | **Status:** Required
  - `Map tiles & services (WMS, vector tiles)` | **Sub-block ID:** `concept-tile-services` | **Status:** Required
  - `JavaScript` | **Sub-block ID:** `block-javascript` | **Status:** Optional | **Linked block** | **Shared with:** 3 other branches

### Parent Block: GeoAI
- **Block ID:** `block-geoai`
- **Type:** Optional
- **Description:** Machine learning on spatial data.
- **Sub-blocks:**
  - `GeoAI methods` | **Sub-block ID:** `concept-geoai-methods` | **Status:** Required
  - `Machine Learning Fundamentals` | **Sub-block ID:** `block-ml-fundamentals` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-gis-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a web map that shows land-cover change over five years from satellite imagery, with a short methods note.

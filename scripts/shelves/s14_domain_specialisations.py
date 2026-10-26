"""Shelf 14: Domain Specialisations.

Boundaries:
- Quantitative Development = software and models for trading and financial risk.
- Health Informatics = software and data for healthcare, built on its standards and regulations.
- Geospatial / GIS Engineering = location data: maps, spatial analysis and remote sensing.
- Scientific Computing = simulation and numerical software for science and engineering.

Each branch reuses the Data, AI and Systems blocks for its technical core and adds the domain
knowledge on top.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import VCS
from shelves.s04_data import PYTHON, STATS, PANDAS, SQL_ANALYSIS, MATH_ML, BI
from shelves.s08_systems_and_low_level import CPP, NUMERICAL

BRANCHES = []

# ---------- 1. Quantitative Development ----------
BRANCHES.append(dict(slug="quantitative-development-finance", name="Quantitative Development (Finance)", prefix="quant",
  notes=[
    "Maths, probability and statistics come first; quantitative finance is applied probability.",
    "Finance basics come before strategies, so you know what instruments and risks you are modelling.",
    "Backtesting has its own stage, because most strategies that look good fail from look-ahead bias or overfitting.",
    "C++ and low-latency systems are core for quant developers, who build the trading systems, not only the models.",
    "This is a career roadmap, not investment advice."],
  stages=[
    ("Foundations", [MATH_ML, STATS, PYTHON, PANDAS]),
    ("Finance", [
        B("finance-basics", "Markets & Instruments", "Core", "What is traded and how prices behave.",
          c("markets-instruments", "Markets & instruments (equities, bonds, derivatives)"),
          c("options-pricing", "Options & pricing (Black-Scholes)"),
          c("risk-return", "Risk & return"),
          c("stochastic-calculus", "Stochastic calculus", "Optional")),
        B("market-data", "Market Data", "Core", "The data that strategies and risk models run on.",
          c("market-data-types", "Market & tick data"),
          c("time-series-analysis", "Time series analysis"),
          c("data-cleaning", "Data cleaning (missing values, duplicates, types)")),
        CP("quant-beginner-projects", "Beginner Project Ideas",
           "Price options with Black-Scholes and Monte Carlo in Python, and compare the results with market prices.")]),
    ("Research & Backtesting", [
        B("backtesting", "Backtesting", "Core", "Test ideas on history without fooling yourself.",
          c("backtesting-concepts", "Backtesting"),
          c("backtest-pitfalls", "Overfitting & look-ahead bias"),
          t("backtesting-libraries", "Backtesting libraries (vectorbt, Backtrader)")),
        B("strategies-portfolios", "Strategies & Portfolios", "Core", "Common approaches and how they are combined.",
          c("strategy-types", "Strategy types (momentum, mean reversion, statistical arbitrage)"),
          c("portfolio-optimization", "Portfolio optimisation"),
          c("risk-management-quant", "Risk management (VaR, drawdowns)")),
        B("quant-ml-link", "Machine Learning in Finance", "Optional", "Taught in full in the Machine Learning branch.",
          L("ml-fundamentals", "Machine Learning Fundamentals")),
        CP("quant-intermediate-projects", "Intermediate Project Ideas",
           "Backtest a simple strategy correctly (out-of-sample, costs included) and write up why it would or would not work.")]),
    ("Trading Systems", [
        CPP,
        B("trading-systems", "Trading Systems", "Core", "Build fast, reliable systems that trade.",
          c("market-microstructure", "Market microstructure & order books"),
          c("low-latency-systems", "Low-latency systems"),
          c("trading-regulation", "Regulation & compliance basics")),
        B("quant-careers", "Quant Interviews", "Optional", "What quant firms test for.",
          c("quant-interview-prep", "Probability puzzles & brainteasers"),
          L("complexity-analysis", "Complexity Analysis")),
        CP("quant-advanced-projects", "Advanced Project Ideas",
           "Build a C++ order book and matching engine, measure its latency, and connect a simple strategy to it in simulation.")]),
  ]))

# ---------- 2. Health Informatics ----------
BRANCHES.append(dict(slug="health-informatics", name="Health Informatics", prefix="health",
  notes=[
    "How healthcare works comes first; health software fails when it ignores clinical workflows.",
    "Data standards (HL7, FHIR, SNOMED CT, DICOM) are core, because interoperability is the main technical problem in health IT.",
    "Privacy and regulation come early, since patient data has the strictest rules of any domain.",
    "India's digital health stack (ABDM) is included alongside international standards for this audience.",
    "Clinical AI is covered with its regulatory status (software as a medical device)."],
  stages=[
    ("Healthcare Foundations", [
        B("healthcare-basics", "How Healthcare Works", "Core", "The systems, people and workflows health software serves.",
          c("healthcare-systems", "Healthcare systems & payers"),
          c("clinical-workflows", "Clinical workflows"),
          c("medical-terminology", "Medical terminology")),
        B("health-privacy", "Privacy & Regulation", "Core", "The rules for patient data.",
          c("hipaa", "HIPAA"),
          c("data-protection-laws", "Data protection laws (GDPR, India's DPDP Act)"),
          c("de-identification", "De-identification & anonymisation"))]),
    ("Health Data Standards", [
        B("health-data-standards", "Interoperability Standards", "Core", "How health systems exchange data.",
          c("hl7-v2", "HL7 v2"),
          c("fhir", "FHIR"),
          c("clinical-terminologies", "Clinical terminologies (SNOMED CT, ICD, LOINC)"),
          c("dicom", "DICOM imaging")),
        B("ehr-systems", "Electronic Health Records", "Core", "The core system of a hospital.",
          c("ehr", "Electronic health records"),
          t("ehr-platforms", "EHR platforms (Epic, Oracle Health, OpenMRS)"),
          c("abdm", "India's ABDM & health IDs")),
        CP("health-beginner-projects", "Beginner Project Ideas",
           "Build a small app that reads and writes patient records on a public FHIR test server.")]),
    ("Health Data & Analytics", [
        SQL_ANALYSIS, PYTHON, BI,
        B("clinical-analytics", "Clinical Analytics", "Core", "Use health data to improve care.",
          c("clinical-data-analysis", "Clinical data analysis"),
          c("population-health", "Population health metrics"),
          c("real-world-evidence", "Real-world evidence")),
        CP("health-intermediate-projects", "Intermediate Project Ideas",
           "Analyse a public de-identified clinical dataset (e.g. MIMIC demo) and build a dashboard of quality-of-care measures.")]),
    ("Digital Health & AI", [
        B("digital-health", "Digital Health Products", "Core", "Software that patients and clinicians use directly.",
          c("telehealth", "Telehealth & digital health apps"),
          c("samd", "Software as a Medical Device (SaMD)"),
          c("iec-62304", "IEC 62304", "Optional")),
        B("clinical-ai", "Clinical AI", "Optional", "AI in diagnosis, imaging and documentation.",
          L("ml-fundamentals", "Machine Learning Fundamentals"),
          c("medical-imaging-ai", "Medical imaging AI"),
          c("clinical-llm-safety", "LLMs in clinical settings & their risks")),
        CP("health-advanced-projects", "Advanced Project Ideas",
           "Design a FHIR-based app for a real clinical workflow, with a privacy assessment and a regulatory classification.")]),
  ]))

# ---------- 3. Geospatial / GIS ----------
BRANCHES.append(dict(slug="geospatial-gis-engineering", name="Geospatial / GIS Engineering", prefix="gis",
  notes=[
    "Coordinate systems and projections come first; most GIS bugs are data in the wrong projection.",
    "Desktop GIS (QGIS) comes before code, so spatial operations are understood visually first.",
    "Spatial databases and Python come next, as they are how GIS is done at scale.",
    "Remote sensing and web mapping are separate blocks, since they are different specialisations.",
    "Open data sources include India's Bhuvan alongside OpenStreetMap for this audience."],
  stages=[
    ("Foundations", [
        B("gis-fundamentals", "GIS Fundamentals", "Core", "How location is represented in data.",
          c("coordinate-systems", "Coordinate systems & projections"),
          c("vector-raster", "Vector vs raster data"),
          c("spatial-data-formats", "Spatial formats (Shapefile, GeoJSON, GeoTIFF, GeoParquet)"),
          c("open-geodata", "Open geodata (OpenStreetMap, Bhuvan)")),
        B("desktop-gis", "Desktop GIS", "Choice", "Explore and analyse spatial data visually.",
          t("qgis", "QGIS", "Recommended"),
          t("arcgis-pro", "ArcGIS Pro", "Alternative")),
        CP("gis-beginner-projects", "Beginner Project Ideas",
           "Make a map of your city in QGIS from OpenStreetMap data, with a clear legend and the right projection.")]),
    ("Spatial Analysis", [
        B("spatial-analysis", "Spatial Analysis", "Core", "Answer questions with location.",
          c("geoprocessing", "Buffers, overlays & geoprocessing"),
          c("spatial-statistics", "Spatial statistics"),
          c("network-analysis-gis", "Network & routing analysis")),
        B("spatial-databases", "Spatial Databases", "Core", "Store and query spatial data at scale.",
          t("postgis", "PostGIS"),
          c("sql", "SQL"),
          c("spatial-indexes", "Spatial indexes")),
        PYTHON,
        B("python-gis", "GIS in Python", "Core", "Automate spatial work in code.",
          t("geopandas", "GeoPandas"),
          t("gdal-rasterio", "GDAL / Rasterio"),
          t("shapely", "Shapely")),
        CP("gis-intermediate-projects", "Intermediate Project Ideas",
           "Find the areas of a city farthest from hospitals with PostGIS or GeoPandas, and map the result.")]),
    ("Specialisations", [
        B("remote-sensing", "Remote Sensing", "Core", "Analyse satellite and aerial imagery.",
          c("satellite-imagery", "Satellite imagery & spectral bands"),
          c("image-classification", "Image classification"),
          t("google-earth-engine", "Google Earth Engine")),
        B("web-mapping", "Web Mapping", "Core", "Put interactive maps on the web.",
          t("leaflet-maplibre", "Leaflet / MapLibre"),
          c("tile-services", "Map tiles & services (WMS, vector tiles)"),
          L("javascript", "JavaScript", "Optional")),
        B("geoai", "GeoAI", "Optional", "Machine learning on spatial data.",
          c("geoai-methods", "GeoAI methods"),
          L("ml-fundamentals", "Machine Learning Fundamentals")),
        CP("gis-advanced-projects", "Advanced Project Ideas",
           "Build a web map that shows land-cover change over five years from satellite imagery, with a short methods note.")]),
  ]))

# ---------- 4. Scientific Computing ----------
BRANCHES.append(dict(slug="scientific-computing", name="Scientific Computing", prefix="scicomp",
  notes=[
    "Python and the scientific Python stack come first; they are the default tools across most sciences.",
    "Numerical methods are shared with HPC: accuracy and stability matter before speed.",
    "Simulation methods (ODEs, PDEs, Monte Carlo) are the core of the branch.",
    "Reproducibility is a full block, because results that cannot be rerun are not science.",
    "HPC and faster languages (C++, Julia, Fortran) come last, once a code is correct and needs to scale."],
  stages=[
    ("Foundations", [PYTHON, MATH_ML, VCS]),
    ("Scientific Python", [
        B("scientific-python", "Scientific Python Stack", "Core", "The libraries most scientific code is built on.",
          t("numpy", "NumPy"),
          t("scipy", "SciPy"),
          t("matplotlib-seaborn", "Matplotlib & seaborn"),
          t("jupyter", "Jupyter notebooks")),
        NUMERICAL,
        CP("scicomp-beginner-projects", "Beginner Project Ideas",
           "Simulate a pendulum or orbit with an ODE solver, check energy conservation and plot the error against step size.")]),
    ("Simulation & Modelling", [
        B("simulation-methods", "Simulation Methods", "Core", "Model physical systems on a computer.",
          c("odes-pdes", "ODEs & PDEs"),
          c("finite-difference-element", "Finite difference & finite element methods"),
          c("monte-carlo", "Monte Carlo methods"),
          c("optimization-gradient-descent", "Optimization & gradient descent")),
        B("scientific-data", "Scientific Data", "Core", "Store and visualise large scientific datasets.",
          c("hdf5-netcdf", "HDF5 & NetCDF"),
          t("paraview", "ParaView", "Optional")),
        CP("scicomp-intermediate-projects", "Intermediate Project Ideas",
           "Solve the heat or wave equation with finite differences, validate against an analytic solution and visualise it.")]),
    ("Reproducibility & Scale", [
        B("reproducible-research", "Reproducible Research", "Core", "Make results others can rerun.",
          c("reproducible-workflows", "Reproducible workflows & environments"),
          t("conda", "Conda"),
          c("research-software-testing", "Testing research software")),
        B("faster-scientific-code", "Faster Scientific Code", "Choice", "A compiled language for performance-critical parts.",
          L("modern-cpp", "Modern C++", "Alternative"),
          t("julia", "Julia", "Alternative"),
          t("fortran", "Fortran", "Alternative"),
          t("numba", "Numba", "Alternative")),
        B("scicomp-hpc-link", "Running at Scale", "Optional", "Taught in full in the High-Performance Computing branch.",
          L("hpc-clusters", "HPC Clusters"),
          L("mpi", "Distributed-Memory Parallelism")),
        B("scientific-ml", "Scientific Machine Learning", "Optional", "ML combined with physical models.",
          c("physics-informed-ml", "Physics-informed neural networks"),
          c("surrogate-models", "Surrogate models")),
        CP("scicomp-advanced-projects", "Advanced Project Ideas",
           "Package a simulation as a tested, documented, reproducible project and scale one run up on a cluster.")]),
  ]))

SHELF = dict(number=14, dir="14-domain-specialisations", name="Domain Specialisations", branches=BRANCHES)

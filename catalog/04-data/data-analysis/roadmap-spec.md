# Data Analysis Roadmap

*Shelf 4: Data · branch `data-analysis` · prefix `da`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Spreadsheets come first: they teach cleaning, summarising and charting with instant feedback, before any code.
- SQL comes second because most company data lives in databases, and SQL is the skill employers test most for analyst roles.
- Statistics and business acumen sit together, since an analysis is only useful if it answers a real business question correctly.
- Python comes after BI tools: it is increasingly expected, but analysts can deliver value with SQL and dashboards first.
- SQL, Python, statistics and visualization are the same blocks as Data Science, so moving into DS later keeps that progress.

---

## Stage 1: Getting Started

### Parent Block: How Data Analysis Works
- **Block ID:** `block-analytics-basics`
- **Type:** Core
- **Description:** The analyst's job, from question to decision.
- **Sub-blocks:**
  - `The analysis process (ask, prepare, process, analyse, share, act)` | **Sub-block ID:** `concept-analysis-process` | **Status:** Required
  - `Types of data & data sources` | **Sub-block ID:** `concept-data-types-sources` | **Status:** Required
  - `Data ethics & privacy` | **Sub-block ID:** `concept-data-ethics-privacy` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Spreadsheets
- **Block ID:** `block-spreadsheets`
- **Type:** Core
- **Description:** The fastest way to explore and summarise small datasets.
- **Shared with:** finops, rpa, lowcode
- **Sub-blocks:**
  - `Microsoft Excel` | **Sub-block ID:** `tool-excel` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Google Sheets` | **Sub-block ID:** `tool-google-sheets` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Formulas & lookups (XLOOKUP, VLOOKUP)` | **Sub-block ID:** `concept-formulas-lookups` | **Status:** Required | **Shared with:** 3 other branches
  - `Pivot tables` | **Sub-block ID:** `concept-pivot-tables` | **Status:** Required | **Shared with:** 3 other branches
  - `Cleaning data in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Charts in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-charts` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-da-beginner-projects`
- **Type:** Checkpoint
- **Description:** Clean a messy public dataset in Excel or Sheets and answer three questions with pivot tables and charts.

---

## Stage 2: SQL

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** ds, de, ae, dba, finops, lowcode, health, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

---

## Stage 3: Statistics & Business

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** ds, ml, nlp, uxr, bioinfo, quant
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Business Acumen
- **Block ID:** `block-business-acumen`
- **Type:** Core
- **Description:** Turn vague questions into measurable ones.
- **Shared with:** ds, ae
- **Sub-blocks:**
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Presenting results to non-technical audiences` | **Sub-block ID:** `concept-presenting-results` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 4: Visualization & BI

### Parent Block: Data Visualization
- **Block ID:** `block-data-visualization`
- **Type:** Core
- **Description:** Show data so the point is obvious.
- **Shared with:** ds, ml
- **Sub-blocks:**
  - `Choosing the right chart` | **Sub-block ID:** `concept-chart-selection` | **Status:** Required | **Shared with:** 2 other branches
  - `Visual design for charts` | **Sub-block ID:** `concept-visual-design-charts` | **Status:** Required | **Shared with:** 2 other branches
  - `Matplotlib & seaborn` | **Sub-block ID:** `tool-matplotlib-seaborn` | **Status:** Required | **Shared with:** 3 other branches
  - `Plotly` | **Sub-block ID:** `tool-plotly` | **Status:** Optional | **Shared with:** 2 other branches
  - `Data storytelling` | **Sub-block ID:** `concept-data-storytelling` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: BI & Dashboards
- **Block ID:** `block-bi-tools`
- **Type:** Core
- **Description:** Self-serve dashboards that people actually use.
- **Shared with:** ae, finops, health
- **Sub-blocks:**
  - `Power BI` | **Sub-block ID:** `tool-power-bi` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Tableau` | **Sub-block ID:** `tool-tableau` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Looker Studio` | **Sub-block ID:** `tool-looker-studio` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Dashboard design` | **Sub-block ID:** `concept-dashboard-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Dimensional modeling (star schema)` | **Sub-block ID:** `concept-dimensional-modeling` | **Status:** Required | **Shared with:** 4 other branches
  - `Calculated measures (DAX, LOD)` | **Sub-block ID:** `concept-dax-calculations` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-da-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build an interactive sales dashboard in Power BI or Tableau on top of your own SQL queries, with a one-page summary of findings.

---

## Stage 5: Python for Analysis

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Data Wrangling in Python
- **Block ID:** `block-data-wrangling-python`
- **Type:** Core
- **Description:** Load, clean and reshape data in code.
- **Shared with:** ds, ml, quant
- **Sub-blocks:**
  - `NumPy` | **Sub-block ID:** `tool-numpy` | **Status:** Required | **Shared with:** 4 other branches
  - `pandas` | **Sub-block ID:** `tool-pandas` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Polars` | **Sub-block ID:** `tool-polars` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Data cleaning (missing values, duplicates, types)` | **Sub-block ID:** `concept-data-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Reshaping & merging data` | **Sub-block ID:** `concept-reshaping-merging` | **Status:** Required | **Shared with:** 3 other branches
  - `File formats (CSV, JSON, Parquet)` | **Sub-block ID:** `concept-data-file-formats` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 6: AI & Advanced Analytics

### Parent Block: AI for Data Work
- **Block ID:** `block-ai-for-data-work`
- **Type:** Core
- **Description:** Use AI assistants for data tasks, and check what they produce.
- **Shared with:** ds, de, ae, dba
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI assistants for SQL, code & analysis` | **Sub-block ID:** `concept-ai-assisted-analysis` | **Status:** Required | **Shared with:** 4 other branches
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Advanced Analytics
- **Block ID:** `block-advanced-analytics`
- **Type:** Optional
- **Description:** Go beyond reporting what happened.
- **Sub-blocks:**
  - `Cohort & funnel analysis` | **Sub-block ID:** `concept-cohort-funnel-analysis` | **Status:** Required | **Shared with:** 3 other branches
  - `Forecasting basics` | **Sub-block ID:** `concept-forecasting-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `Customer segmentation` | **Sub-block ID:** `concept-customer-segmentation` | **Status:** Required

### Parent Block: Analyst Workflow
- **Block ID:** `block-analyst-workflow`
- **Type:** Optional
- **Description:** Work like the engineers you share data with.
- **Sub-blocks:**
  - `Version Control` | **Sub-block ID:** `block-version-control` | **Status:** Required | **Linked block** | **Shared with:** 26 other branches
  - `Documenting analyses for reuse` | **Sub-block ID:** `concept-documentation-analysis` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-da-advanced-projects`
- **Type:** Checkpoint
- **Description:** Publish a portfolio case study: a real question, SQL and Python analysis, a dashboard and a recommendation backed by statistics.

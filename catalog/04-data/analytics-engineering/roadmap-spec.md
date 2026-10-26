# Analytics Engineering Roadmap

*Shelf 4: Data · branch `analytics-engineering` · prefix `ae`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- SQL comes first and goes deep: analytics engineering is mostly SQL written with software engineering discipline.
- Git and the command line come early because dbt projects are code, reviewed and deployed like code.
- Modeling and dbt are the centre of the role; warehouses, modeling and dbt are shared blocks with Data Engineering.
- The semantic layer and BI come after modeling, because metrics are only trustworthy on well-modeled tables.
- Stakeholder skills are core: the job is turning business definitions into code everyone agrees on.

---

## Stage 1: Foundations

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, de, dba, finops, lowcode, health, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Modeling in the Warehouse

### Parent Block: Data Warehouses
- **Block ID:** `block-data-warehouses`
- **Type:** Core
- **Description:** Analytical databases built for large queries.
- **Shared with:** de
- **Sub-blocks:**
  - `OLTP vs OLAP` | **Sub-block ID:** `concept-oltp-vs-olap` | **Status:** Required | **Shared with:** 1 other branch
  - `Columnar storage` | **Sub-block ID:** `concept-columnar-storage` | **Status:** Required | **Shared with:** 1 other branch
  - `Snowflake` | **Sub-block ID:** `tool-snowflake` | **Status:** Recommended | **Shared with:** 1 other branch
  - `BigQuery` | **Sub-block ID:** `tool-bigquery` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Amazon Redshift` | **Sub-block ID:** `tool-redshift` | **Status:** Alternative | **Shared with:** 1 other branch
  - `DuckDB` | **Sub-block ID:** `tool-duckdb` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Data Modeling
- **Block ID:** `block-data-modeling`
- **Type:** Core
- **Description:** Design tables that are easy to query and hard to get wrong.
- **Shared with:** de
- **Sub-blocks:**
  - `Dimensional modeling (star schema)` | **Sub-block ID:** `concept-dimensional-modeling` | **Status:** Required | **Shared with:** 4 other branches
  - `Facts, dimensions & grain` | **Sub-block ID:** `concept-facts-dimensions` | **Status:** Required | **Shared with:** 1 other branch
  - `Slowly changing dimensions` | **Sub-block ID:** `concept-slowly-changing-dimensions` | **Status:** Required | **Shared with:** 1 other branch
  - `Schema design & normalization` | **Sub-block ID:** `concept-schema-design` | **Status:** Required | **Shared with:** 4 other branches
  - `Data Vault` | **Sub-block ID:** `concept-data-vault` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Transformations with dbt
- **Block ID:** `block-dbt-transformations`
- **Type:** Core
- **Description:** Version-controlled, tested SQL transformations.
- **Shared with:** de
- **Sub-blocks:**
  - `dbt` | **Sub-block ID:** `tool-dbt` | **Status:** Required | **Shared with:** 1 other branch
  - `Models, tests & documentation` | **Sub-block ID:** `concept-dbt-models-tests` | **Status:** Required | **Shared with:** 1 other branch
  - `Incremental models` | **Sub-block ID:** `concept-incremental-models` | **Status:** Required | **Shared with:** 1 other branch
  - `Data lineage` | **Sub-block ID:** `concept-data-lineage` | **Status:** Required | **Shared with:** 1 other branch
  - `Jinja & macros` | **Sub-block ID:** `concept-jinja-macros` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ae-beginner-projects`
- **Type:** Checkpoint
- **Description:** Model a public e-commerce dataset in dbt (staging, intermediate and mart layers) on DuckDB or BigQuery, with tests.

---

## Stage 3: Engineering Practices

### Parent Block: Software Practices for Analytics
- **Block ID:** `block-analytics-eng-practices`
- **Type:** Core
- **Description:** Bring code review, testing and environments to analytics.
- **Sub-blocks:**
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Staging & production environments` | **Sub-block ID:** `concept-environments` | **Status:** Required | **Shared with:** 3 other branches
  - `SQL style guides & linting (SQLFluff)` | **Sub-block ID:** `concept-sql-style-guides` | **Status:** Required

### Parent Block: Data Quality & Observability
- **Block ID:** `block-data-quality`
- **Type:** Core
- **Description:** Catch bad data before anyone makes a decision on it.
- **Shared with:** de
- **Sub-blocks:**
  - `Data quality tests` | **Sub-block ID:** `concept-data-quality-tests` | **Status:** Required | **Shared with:** 2 other branches
  - `Great Expectations / Soda` | **Sub-block ID:** `tool-great-expectations-soda` | **Status:** Required | **Shared with:** 1 other branch
  - `Data observability & freshness` | **Sub-block ID:** `concept-data-observability` | **Status:** Required | **Shared with:** 1 other branch
  - `Data contracts` | **Sub-block ID:** `concept-data-contracts` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Workflow Orchestration
- **Block ID:** `block-orchestration`
- **Type:** Core
- **Description:** Schedule pipelines and recover when they fail.
- **Shared with:** de
- **Sub-blocks:**
  - `DAGs, scheduling & dependencies` | **Sub-block ID:** `concept-dags-scheduling` | **Status:** Required | **Shared with:** 1 other branch
  - `Apache Airflow` | **Sub-block ID:** `tool-airflow` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Dagster` | **Sub-block ID:** `tool-dagster` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Prefect` | **Sub-block ID:** `tool-prefect` | **Status:** Alternative | **Shared with:** 1 other branch

---

## Stage 4: Metrics & BI

### Parent Block: Semantic Layer & Metrics
- **Block ID:** `block-semantic-layer`
- **Type:** Core
- **Description:** Define each metric once so every dashboard agrees.
- **Sub-blocks:**
  - `Semantic / metrics layer` | **Sub-block ID:** `concept-metrics-layer` | **Status:** Required
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Cube` | **Sub-block ID:** `tool-cube` | **Status:** Optional

### Parent Block: BI & Dashboards
- **Block ID:** `block-bi-tools`
- **Type:** Core
- **Description:** Self-serve dashboards that people actually use.
- **Shared with:** da, finops, health
- **Sub-blocks:**
  - `Power BI` | **Sub-block ID:** `tool-power-bi` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Tableau` | **Sub-block ID:** `tool-tableau` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Looker Studio` | **Sub-block ID:** `tool-looker-studio` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Dashboard design` | **Sub-block ID:** `concept-dashboard-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Dimensional modeling (star schema)` | **Sub-block ID:** `concept-dimensional-modeling` | **Status:** Required | **Shared with:** 4 other branches
  - `Calculated measures (DAX, LOD)` | **Sub-block ID:** `concept-dax-calculations` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Business Acumen
- **Block ID:** `block-business-acumen`
- **Type:** Core
- **Description:** Turn vague questions into measurable ones.
- **Shared with:** da, ds
- **Sub-blocks:**
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Presenting results to non-technical audiences` | **Sub-block ID:** `concept-presenting-results` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-ae-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a tested dbt project with a metrics layer feeding a BI dashboard, and CI that runs tests on every pull request.

---

## Stage 5: AI & Going Further

### Parent Block: AI for Data Work
- **Block ID:** `block-ai-for-data-work`
- **Type:** Core
- **Description:** Use AI assistants for data tasks, and check what they produce.
- **Shared with:** da, ds, de, dba
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI assistants for SQL, code & analysis` | **Sub-block ID:** `concept-ai-assisted-analysis` | **Status:** Required | **Shared with:** 4 other branches
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ae-advanced-projects`
- **Type:** Checkpoint
- **Description:** Own the data model for a real team or open dataset: documented marts, data contracts with sources, freshness alerts and agreed metric definitions.

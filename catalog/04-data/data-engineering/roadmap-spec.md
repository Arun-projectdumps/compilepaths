# Data Engineering Roadmap

*Shelf 4: Data · branch `data-engineering` · prefix `de`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Programming (Python), SQL, the command line and Git come first: data engineering is software engineering for data.
- Database fundamentals and data modeling come before pipelines, because a pipeline is only as good as the tables it fills.
- Batch pipelines and orchestration come before streaming: most companies need reliable batch first, and streaming adds a lot of complexity.
- Data quality, governance and CI are core, not extras; untrusted data is worse than no data.
- Warehouse, dbt, orchestration and modeling blocks are shared with Analytics Engineering.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, ae, dba, finops, lowcode, health, pm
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
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Databases & Modeling

### Parent Block: Databases for Data Engineers
- **Block ID:** `block-de-databases`
- **Type:** Core
- **Description:** How operational databases store data, so you can extract it safely.
- **Sub-blocks:**
  - `PostgreSQL` | **Sub-block ID:** `tool-postgresql` | **Status:** Required | **Shared with:** 3 other branches
  - `Indexes & query performance` | **Sub-block ID:** `concept-indexes` | **Status:** Required | **Shared with:** 4 other branches
  - `Transactions & ACID` | **Sub-block ID:** `concept-transactions-acid` | **Status:** Required | **Shared with:** 3 other branches
  - `Document, key-value & wide-column models` | **Sub-block ID:** `concept-nosql-models` | **Status:** Required | **Shared with:** 2 other branches
  - `OLTP vs OLAP` | **Sub-block ID:** `concept-oltp-vs-olap` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Data Modeling
- **Block ID:** `block-data-modeling`
- **Type:** Core
- **Description:** Design tables that are easy to query and hard to get wrong.
- **Shared with:** ae
- **Sub-blocks:**
  - `Dimensional modeling (star schema)` | **Sub-block ID:** `concept-dimensional-modeling` | **Status:** Required | **Shared with:** 4 other branches
  - `Facts, dimensions & grain` | **Sub-block ID:** `concept-facts-dimensions` | **Status:** Required | **Shared with:** 1 other branch
  - `Slowly changing dimensions` | **Sub-block ID:** `concept-slowly-changing-dimensions` | **Status:** Required | **Shared with:** 1 other branch
  - `Schema design & normalization` | **Sub-block ID:** `concept-schema-design` | **Status:** Required | **Shared with:** 4 other branches
  - `Data Vault` | **Sub-block ID:** `concept-data-vault` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Data Warehouses
- **Block ID:** `block-data-warehouses`
- **Type:** Core
- **Description:** Analytical databases built for large queries.
- **Shared with:** ae
- **Sub-blocks:**
  - `OLTP vs OLAP` | **Sub-block ID:** `concept-oltp-vs-olap` | **Status:** Required | **Shared with:** 1 other branch
  - `Columnar storage` | **Sub-block ID:** `concept-columnar-storage` | **Status:** Required | **Shared with:** 1 other branch
  - `Snowflake` | **Sub-block ID:** `tool-snowflake` | **Status:** Recommended | **Shared with:** 1 other branch
  - `BigQuery` | **Sub-block ID:** `tool-bigquery` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Amazon Redshift` | **Sub-block ID:** `tool-redshift` | **Status:** Alternative | **Shared with:** 1 other branch
  - `DuckDB` | **Sub-block ID:** `tool-duckdb` | **Status:** Optional | **Shared with:** 1 other branch

---

## Stage 3: Batch Pipelines

### Parent Block: ETL & ELT Pipelines
- **Block ID:** `block-etl-elt`
- **Type:** Core
- **Description:** Move data reliably from sources to the warehouse.
- **Sub-blocks:**
  - `ETL vs ELT` | **Sub-block ID:** `concept-etl-vs-elt` | **Status:** Required
  - `Batch processing` | **Sub-block ID:** `concept-batch-processing` | **Status:** Required
  - `Incremental loads & change data capture` | **Sub-block ID:** `concept-incremental-loads-cdc` | **Status:** Required
  - `Idempotency & retries` | **Sub-block ID:** `concept-idempotency-retries` | **Status:** Required | **Shared with:** 2 other branches
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches
  - `Fivetran / Airbyte` | **Sub-block ID:** `tool-fivetran-airbyte` | **Status:** Optional

### Parent Block: Workflow Orchestration
- **Block ID:** `block-orchestration`
- **Type:** Core
- **Description:** Schedule pipelines and recover when they fail.
- **Shared with:** ae
- **Sub-blocks:**
  - `DAGs, scheduling & dependencies` | **Sub-block ID:** `concept-dags-scheduling` | **Status:** Required | **Shared with:** 1 other branch
  - `Apache Airflow` | **Sub-block ID:** `tool-airflow` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Dagster` | **Sub-block ID:** `tool-dagster` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Prefect` | **Sub-block ID:** `tool-prefect` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Transformations with dbt
- **Block ID:** `block-dbt-transformations`
- **Type:** Core
- **Description:** Version-controlled, tested SQL transformations.
- **Shared with:** ae
- **Sub-blocks:**
  - `dbt` | **Sub-block ID:** `tool-dbt` | **Status:** Required | **Shared with:** 1 other branch
  - `Models, tests & documentation` | **Sub-block ID:** `concept-dbt-models-tests` | **Status:** Required | **Shared with:** 1 other branch
  - `Incremental models` | **Sub-block ID:** `concept-incremental-models` | **Status:** Required | **Shared with:** 1 other branch
  - `Data lineage` | **Sub-block ID:** `concept-data-lineage` | **Status:** Required | **Shared with:** 1 other branch
  - `Jinja & macros` | **Sub-block ID:** `concept-jinja-macros` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-de-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a daily pipeline that pulls data from a public API into PostgreSQL or DuckDB, orchestrated with Airflow or Dagster.

---

## Stage 4: Big Data & Streaming

### Parent Block: Data Lakes & Lakehouses
- **Block ID:** `block-lakehouse`
- **Type:** Core
- **Description:** Store huge amounts of data cheaply and query it like a warehouse.
- **Sub-blocks:**
  - `Data lakes & object storage` | **Sub-block ID:** `concept-data-lakes` | **Status:** Required
  - `File formats (CSV, JSON, Parquet)` | **Sub-block ID:** `concept-data-file-formats` | **Status:** Required | **Shared with:** 4 other branches
  - `Delta Lake / Apache Iceberg` | **Sub-block ID:** `tool-delta-iceberg` | **Status:** Required
  - `Databricks` | **Sub-block ID:** `tool-databricks` | **Status:** Optional

### Parent Block: Distributed Processing with Spark
- **Block ID:** `block-spark`
- **Type:** Core
- **Description:** Process data that does not fit on one machine.
- **Sub-blocks:**
  - `Apache Spark` | **Sub-block ID:** `tool-apache-spark` | **Status:** Required
  - `Distributed data processing` | **Sub-block ID:** `concept-distributed-processing` | **Status:** Required
  - `Partitioning & shuffles` | **Sub-block ID:** `concept-partitioning-shuffles` | **Status:** Required

### Parent Block: Stream Processing
- **Block ID:** `block-streaming`
- **Type:** Core
- **Description:** Process events as they happen.
- **Sub-blocks:**
  - `Event-driven design` | **Sub-block ID:** `concept-event-driven` | **Status:** Required | **Shared with:** 3 other branches
  - `Kafka` | **Sub-block ID:** `tool-kafka` | **Status:** Required | **Shared with:** 1 other branch
  - `Stream processing (windows, watermarks)` | **Sub-block ID:** `concept-stream-processing` | **Status:** Required
  - `Apache Flink` | **Sub-block ID:** `tool-flink` | **Status:** Alternative
  - `Spark Structured Streaming` | **Sub-block ID:** `tool-spark-streaming` | **Status:** Alternative

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-de-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a lakehouse pipeline: raw files in object storage, Spark transformations, dbt models and a dashboard on top.

---

## Stage 5: Cloud, Quality & Operations

### Parent Block: Cloud Data Platforms
- **Block ID:** `block-cloud-data-platforms`
- **Type:** Core
- **Description:** Run data infrastructure on a cloud provider.
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Managed data services (Glue, Dataflow, Data Factory)` | **Sub-block ID:** `concept-cloud-data-services` | **Status:** Required
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Optional | **Shared with:** 8 other branches

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Data Quality & Observability
- **Block ID:** `block-data-quality`
- **Type:** Core
- **Description:** Catch bad data before anyone makes a decision on it.
- **Shared with:** ae
- **Sub-blocks:**
  - `Data quality tests` | **Sub-block ID:** `concept-data-quality-tests` | **Status:** Required | **Shared with:** 2 other branches
  - `Great Expectations / Soda` | **Sub-block ID:** `tool-great-expectations-soda` | **Status:** Required | **Shared with:** 1 other branch
  - `Data observability & freshness` | **Sub-block ID:** `concept-data-observability` | **Status:** Required | **Shared with:** 1 other branch
  - `Data contracts` | **Sub-block ID:** `concept-data-contracts` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Data Governance & Security
- **Block ID:** `block-data-governance`
- **Type:** Core
- **Description:** Know what data exists, who can use it and how it is protected.
- **Sub-blocks:**
  - `Data catalogs & metadata` | **Sub-block ID:** `concept-data-catalogs` | **Status:** Required
  - `Data lineage` | **Sub-block ID:** `concept-data-lineage` | **Status:** Required | **Shared with:** 1 other branch
  - `Access control & PII handling` | **Sub-block ID:** `concept-access-control-pii` | **Status:** Required | **Shared with:** 1 other branch
  - `Data ethics & privacy` | **Sub-block ID:** `concept-data-ethics-privacy` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: CI/CD for Data
- **Block ID:** `block-de-ci-cd`
- **Type:** Core
- **Description:** Test and deploy pipelines like any other code.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches
  - `Staging & production environments` | **Sub-block ID:** `concept-environments` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 6: AI & Going Further

### Parent Block: AI for Data Work
- **Block ID:** `block-ai-for-data-work`
- **Type:** Core
- **Description:** Use AI assistants for data tasks, and check what they produce.
- **Shared with:** da, ds, ae, dba
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI assistants for SQL, code & analysis` | **Sub-block ID:** `concept-ai-assisted-analysis` | **Status:** Required | **Shared with:** 4 other branches
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Data Pipelines for AI
- **Block ID:** `block-data-for-ai`
- **Type:** Optional
- **Description:** Feed ML models and LLM applications with good data.
- **Sub-blocks:**
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Vector databases (pgvector)` | **Sub-block ID:** `tool-vector-databases` | **Status:** Required | **Shared with:** 4 other branches
  - `Processing unstructured data (PDFs, text)` | **Sub-block ID:** `concept-unstructured-data` | **Status:** Required
  - `Feature stores` | **Sub-block ID:** `concept-feature-stores` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-de-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a production-style platform: CDC from a database, streaming plus batch, tested dbt models, data contracts, CI and monitoring.

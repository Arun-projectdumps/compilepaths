"""Shelf 4: Data.

Boundaries:
- Data Analysis = answer business questions with spreadsheets, SQL, statistics and BI.
- Data Science = statistics, experimentation and machine learning on data, in Python.
- Data Engineering = build and run the pipelines and platforms that move and store data.
- Analytics Engineering = model clean, tested, documented data in the warehouse (dbt), between DE and DA.
- Database Administration = install, secure, tune, back up and keep databases available.

Blocks defined here (Python, SQL, statistics, ML core) are reused by later shelves.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import CLI, VCS, VCS_HOST, CONTAINERS

# ---------- shared building blocks ----------
SPREADSHEETS = B("spreadsheets", "Spreadsheets", "Core", "The fastest way to explore and summarise small datasets.",
    t("excel", "Microsoft Excel", "Recommended"),
    t("google-sheets", "Google Sheets", "Alternative"),
    c("formulas-lookups", "Formulas & lookups (XLOOKUP, VLOOKUP)"),
    c("pivot-tables", "Pivot tables"),
    c("spreadsheet-cleaning", "Cleaning data in spreadsheets"),
    c("spreadsheet-charts", "Charts in spreadsheets"))
SQL_ANALYSIS = B("sql-for-analysis", "SQL for Data", "Core", "Query, join and summarise data where it lives.",
    c("sql", "SQL"),
    c("filtering-sorting", "Filtering & sorting"),
    c("joins", "Joins"),
    c("aggregations-group-by", "Aggregations & GROUP BY"),
    c("subqueries-ctes", "Subqueries & CTEs"),
    c("window-functions", "Window functions"),
    c("query-readability", "Writing readable, reusable queries"))
PYTHON = B("python-programming", "Python Programming", "Core", "The main language of data and AI work.",
    t("python", "Python"),
    c("python-basics", "Data types, control flow & functions"),
    c("python-data-structures", "Lists, dicts, sets & tuples"),
    c("python-modules-packages", "Modules, packages & virtual environments (pip, uv)"),
    c("python-files-errors", "Files & error handling"),
    c("python-oop", "Classes & OOP in Python"),
    t("jupyter", "Jupyter notebooks"))
STATS = B("statistics-fundamentals", "Statistics Fundamentals", "Core", "Describe data and draw conclusions you can defend.",
    c("descriptive-statistics", "Descriptive statistics"),
    c("probability-distributions", "Probability & distributions"),
    c("sampling-clt", "Sampling & the central limit theorem"),
    c("hypothesis-testing", "Hypothesis testing & p-values"),
    c("confidence-intervals", "Confidence intervals"),
    c("correlation-regression", "Correlation & simple regression"))
PANDAS = B("data-wrangling-python", "Data Wrangling in Python", "Core", "Load, clean and reshape data in code.",
    t("numpy", "NumPy"),
    t("pandas", "pandas", "Recommended"),
    t("polars", "Polars", "Alternative"),
    c("data-cleaning", "Data cleaning (missing values, duplicates, types)"),
    c("reshaping-merging", "Reshaping & merging data"),
    c("data-file-formats", "File formats (CSV, JSON, Parquet)"))
DATAVIZ = B("data-visualization", "Data Visualization", "Core", "Show data so the point is obvious.",
    c("chart-selection", "Choosing the right chart"),
    c("visual-design-charts", "Visual design for charts"),
    t("matplotlib-seaborn", "Matplotlib & seaborn"),
    t("plotly", "Plotly", "Optional"),
    c("data-storytelling", "Data storytelling"))
BI = B("bi-tools", "BI & Dashboards", "Core", "Self-serve dashboards that people actually use.",
    t("power-bi", "Power BI", "Recommended"),
    t("tableau", "Tableau", "Alternative"),
    t("looker-studio", "Looker Studio", "Alternative"),
    c("dashboard-design", "Dashboard design"),
    c("dimensional-modeling", "Dimensional modeling (star schema)"),
    c("dax-calculations", "Calculated measures (DAX, LOD)"))
BUSINESS = B("business-acumen", "Business Acumen", "Core", "Turn vague questions into measurable ones.",
    c("kpis-metrics", "KPIs & business metrics"),
    c("stakeholder-requirements", "Gathering requirements from stakeholders"),
    c("ab-testing", "A/B testing"),
    c("presenting-results", "Presenting results to non-technical audiences"))
AI_DATA = B("ai-for-data-work", "AI for Data Work", "Core", "Use AI assistants for data tasks, and check what they produce.",
    c("how-llms-work", "How LLMs work"),
    c("ai-assisted-analysis", "AI assistants for SQL, code & analysis"),
    c("verifying-ai-output", "Verifying AI-generated queries & numbers"),
    c("reviewing-ai-code", "Reviewing & testing AI-written code"))

# ---------- maths and machine learning core (also used by Shelf 5) ----------
MATH_ML = B("math-for-ml", "Mathematics for ML", "Core", "The maths that machine learning is built on.",
    c("linear-algebra", "Linear algebra"),
    c("calculus-basics", "Calculus (derivatives & gradients)"),
    c("probability-theory", "Probability theory"),
    c("optimization-gradient-descent", "Optimization & gradient descent"))
ML_FUNDAMENTALS = B("ml-fundamentals", "Machine Learning Fundamentals", "Core", "What learning from data means and how it goes wrong.",
    c("what-is-ml", "What machine learning is (and isn't)"),
    c("supervised-vs-unsupervised", "Supervised vs unsupervised learning"),
    c("train-test-split", "Train, validation & test splits"),
    c("overfitting", "Overfitting & underfitting"),
    c("bias-variance", "Bias-variance trade-off"),
    t("scikit-learn", "scikit-learn"))
SUPERVISED = B("supervised-learning", "Supervised Learning", "Core", "Predict labels and numbers from examples.",
    c("linear-regression", "Linear regression"),
    c("logistic-regression", "Logistic regression"),
    c("decision-trees-ensembles", "Decision trees, random forests & gradient boosting"),
    t("xgboost-lightgbm", "XGBoost / LightGBM"),
    c("knn-svm", "k-NN & SVMs", "Optional"))
UNSUPERVISED = B("unsupervised-learning", "Unsupervised Learning", "Core", "Find structure in data without labels.",
    c("clustering", "Clustering (k-means, DBSCAN)"),
    c("dimensionality-reduction", "Dimensionality reduction (PCA)"),
    c("anomaly-detection", "Anomaly detection"))
FEATURE_ENG = B("feature-engineering", "Feature Engineering", "Core", "Turn raw data into inputs a model can learn from.",
    c("encoding-scaling", "Encoding & scaling"),
    c("feature-selection", "Feature selection"),
    c("data-leakage", "Data leakage"),
    c("imbalanced-data", "Imbalanced data"))
MODEL_EVAL = B("model-evaluation", "Model Evaluation", "Core", "Know how good a model really is.",
    c("classification-metrics", "Classification metrics (precision, recall, F1, ROC-AUC)"),
    c("regression-metrics", "Regression metrics (MAE, RMSE, R²)"),
    c("cross-validation", "Cross-validation"),
    c("hyperparameter-tuning", "Hyperparameter tuning"))
MODEL_DEPLOY = B("model-deployment", "Shipping a Model", "Core", "Get a model out of the notebook and into use.",
    c("model-serialization", "Saving & loading models"),
    c("model-as-api", "Serving a model as an API"),
    t("fastapi", "FastAPI"),
    t("streamlit", "Streamlit / Gradio"),
    L("containers", "Containers"))

# ---------- warehouse and pipeline blocks (DE + AE) ----------
DIM_MODEL = B("data-modeling", "Data Modeling", "Core", "Design tables that are easy to query and hard to get wrong.",
    c("dimensional-modeling", "Dimensional modeling (star schema)"),
    c("facts-dimensions", "Facts, dimensions & grain"),
    c("slowly-changing-dimensions", "Slowly changing dimensions"),
    c("schema-design", "Schema design & normalization"),
    c("data-vault", "Data Vault", "Optional"))
WAREHOUSE = B("data-warehouses", "Data Warehouses", "Core", "Analytical databases built for large queries.",
    c("oltp-vs-olap", "OLTP vs OLAP"),
    c("columnar-storage", "Columnar storage"),
    t("snowflake", "Snowflake", "Recommended"),
    t("bigquery", "BigQuery", "Recommended"),
    t("redshift", "Amazon Redshift", "Alternative"),
    t("duckdb", "DuckDB", "Optional"))
DBT = B("dbt-transformations", "Transformations with dbt", "Core", "Version-controlled, tested SQL transformations.",
    t("dbt", "dbt"),
    c("dbt-models-tests", "Models, tests & documentation"),
    c("incremental-models", "Incremental models"),
    c("data-lineage", "Data lineage"),
    c("jinja-macros", "Jinja & macros", "Optional"))
ORCH = B("orchestration", "Workflow Orchestration", "Core", "Schedule pipelines and recover when they fail.",
    c("dags-scheduling", "DAGs, scheduling & dependencies"),
    t("airflow", "Apache Airflow", "Recommended"),
    t("dagster", "Dagster", "Alternative"),
    t("prefect", "Prefect", "Alternative"))
DATA_QUALITY = B("data-quality", "Data Quality & Observability", "Core", "Catch bad data before anyone makes a decision on it.",
    c("data-quality-tests", "Data quality tests"),
    t("great-expectations-soda", "Great Expectations / Soda"),
    c("data-observability", "Data observability & freshness"),
    c("data-contracts", "Data contracts"))

BRANCHES = []

# ---------- 1. Data Analysis ----------
BRANCHES.append(dict(slug="data-analysis", name="Data Analysis", prefix="da",
  notes=[
    "Spreadsheets come first: they teach cleaning, summarising and charting with instant feedback, before any code.",
    "SQL comes second because most company data lives in databases, and SQL is the skill employers test most for analyst roles.",
    "Statistics and business acumen sit together, since an analysis is only useful if it answers a real business question correctly.",
    "Python comes after BI tools: it is increasingly expected, but analysts can deliver value with SQL and dashboards first.",
    "SQL, Python, statistics and visualization are the same blocks as Data Science, so moving into DS later keeps that progress."],
  stages=[
    ("Getting Started", [
        B("analytics-basics", "How Data Analysis Works", "Core", "The analyst's job, from question to decision.",
          c("analysis-process", "The analysis process (ask, prepare, process, analyse, share, act)"),
          c("data-types-sources", "Types of data & data sources"),
          c("data-ethics-privacy", "Data ethics & privacy")),
        SPREADSHEETS,
        CP("da-beginner-projects", "Beginner Project Ideas",
           "Clean a messy public dataset in Excel or Sheets and answer three questions with pivot tables and charts.")]),
    ("SQL", [SQL_ANALYSIS]),
    ("Statistics & Business", [STATS, BUSINESS]),
    ("Visualization & BI", [
        DATAVIZ, BI,
        CP("da-intermediate-projects", "Intermediate Project Ideas",
           "Build an interactive sales dashboard in Power BI or Tableau on top of your own SQL queries, with a one-page summary of findings.")]),
    ("Python for Analysis", [PYTHON, PANDAS]),
    ("AI & Advanced Analytics", [
        AI_DATA,
        B("advanced-analytics", "Advanced Analytics", "Optional", "Go beyond reporting what happened.",
          c("cohort-funnel-analysis", "Cohort & funnel analysis"),
          c("forecasting-basics", "Forecasting basics"),
          c("customer-segmentation", "Customer segmentation")),
        B("analyst-workflow", "Analyst Workflow", "Optional", "Work like the engineers you share data with.",
          L("version-control", "Version Control"),
          c("documentation-analysis", "Documenting analyses for reuse")),
        CP("da-advanced-projects", "Advanced Project Ideas",
           "Publish a portfolio case study: a real question, SQL and Python analysis, a dashboard and a recommendation backed by statistics.")]),
  ]))

# ---------- 2. Data Science ----------
BRANCHES.append(dict(slug="data-science", name="Data Science", prefix="ds",
  notes=[
    "Python, the command line and Git come first; data science is code, and notebooks alone do not survive real projects.",
    "Maths and statistics come before machine learning so models are understood, not just called.",
    "Exploratory analysis and visualization come before modeling: most of the insight, and most of the bugs, are found there.",
    "The ML blocks are the same as the Machine Learning branch in Shelf 5, so progress carries over in both directions.",
    "Deep learning is linked rather than repeated; it lives in its own branch."],
  stages=[
    ("Foundations", [PYTHON, CLI, VCS, MATH_ML, STATS]),
    ("Working with Data", [
        SQL_ANALYSIS, PANDAS,
        B("data-collection", "Collecting Data", "Core", "Get data from where it is into your analysis.",
          c("rest-apis-json", "Consuming REST APIs & JSON"),
          c("web-scraping", "Web scraping"),
          c("data-file-formats", "File formats (CSV, JSON, Parquet)"))]),
    ("Exploration & Statistics", [
        DATAVIZ,
        B("exploratory-data-analysis", "Exploratory Data Analysis", "Core", "Understand a dataset before modeling it.",
          c("eda", "Exploratory data analysis"),
          c("outliers-patterns", "Finding patterns, outliers & data issues")),
        B("advanced-statistics", "Advanced Statistics & Experimentation", "Core", "Design experiments and reason about cause and uncertainty.",
          c("ab-testing", "A/B testing"),
          c("experiment-design", "Experiment design & power analysis"),
          c("bayesian-statistics", "Bayesian statistics"),
          c("time-series-analysis", "Time series analysis"),
          c("causal-inference", "Causal inference basics", "Optional")),
        CP("ds-beginner-projects", "Beginner Project Ideas",
           "Write an exploratory analysis report on a public dataset (e.g. from Kaggle) with charts, statistics and clear conclusions.")]),
    ("Machine Learning", [
        ML_FUNDAMENTALS, SUPERVISED, UNSUPERVISED, FEATURE_ENG, MODEL_EVAL,
        CP("ds-intermediate-projects", "Intermediate Project Ideas",
           "Build an end-to-end prediction project (e.g. churn or house prices): cleaning, features, several models, evaluation and a write-up.")]),
    ("Communicating & Shipping", [
        BUSINESS, MODEL_DEPLOY,
        B("r-for-data", "R for Data Science", "Optional", "R is still common in statistics, research and pharma.",
          t("r-language", "R"),
          t("tidyverse", "tidyverse"))]),
    ("AI & Going Further", [
        AI_DATA,
        B("ds-deep-learning-link", "Deep Learning", "Optional", "Taught in full in the Deep Learning branch.",
          L("neural-network-basics", "Neural Networks")),
        CP("ds-advanced-projects", "Advanced Project Ideas",
           "Run a complete data science project for a real problem: question, data collection, experiment or model, deployed demo and stakeholder presentation.")]),
  ]))

# ---------- 3. Data Engineering ----------
BRANCHES.append(dict(slug="data-engineering", name="Data Engineering", prefix="de",
  notes=[
    "Programming (Python), SQL, the command line and Git come first: data engineering is software engineering for data.",
    "Database fundamentals and data modeling come before pipelines, because a pipeline is only as good as the tables it fills.",
    "Batch pipelines and orchestration come before streaming: most companies need reliable batch first, and streaming adds a lot of complexity.",
    "Data quality, governance and CI are core, not extras; untrusted data is worse than no data.",
    "Warehouse, dbt, orchestration and modeling blocks are shared with Analytics Engineering."],
  stages=[
    ("Foundations", [PYTHON, SQL_ANALYSIS, CLI, VCS, VCS_HOST]),
    ("Databases & Modeling", [
        B("de-databases", "Databases for Data Engineers", "Core", "How operational databases store data, so you can extract it safely.",
          t("postgresql", "PostgreSQL"),
          c("indexes", "Indexes & query performance"),
          c("transactions-acid", "Transactions & ACID"),
          c("nosql-models", "Document, key-value & wide-column models"),
          c("oltp-vs-olap", "OLTP vs OLAP")),
        DIM_MODEL, WAREHOUSE]),
    ("Batch Pipelines", [
        B("etl-elt", "ETL & ELT Pipelines", "Core", "Move data reliably from sources to the warehouse.",
          c("etl-vs-elt", "ETL vs ELT"),
          c("batch-processing", "Batch processing"),
          c("incremental-loads-cdc", "Incremental loads & change data capture"),
          c("idempotency-retries", "Idempotency & retries"),
          c("rest-apis-json", "Consuming REST APIs & JSON"),
          t("fivetran-airbyte", "Fivetran / Airbyte", "Optional")),
        ORCH, DBT,
        CP("de-beginner-projects", "Beginner Project Ideas",
           "Build a daily pipeline that pulls data from a public API into PostgreSQL or DuckDB, orchestrated with Airflow or Dagster.")]),
    ("Big Data & Streaming", [
        B("lakehouse", "Data Lakes & Lakehouses", "Core", "Store huge amounts of data cheaply and query it like a warehouse.",
          c("data-lakes", "Data lakes & object storage"),
          c("data-file-formats", "File formats (CSV, JSON, Parquet)"),
          t("delta-iceberg", "Delta Lake / Apache Iceberg"),
          t("databricks", "Databricks", "Optional")),
        B("spark", "Distributed Processing with Spark", "Core", "Process data that does not fit on one machine.",
          t("apache-spark", "Apache Spark"),
          c("distributed-processing", "Distributed data processing"),
          c("partitioning-shuffles", "Partitioning & shuffles")),
        B("streaming", "Stream Processing", "Core", "Process events as they happen.",
          c("event-driven", "Event-driven design"),
          t("kafka", "Kafka"),
          c("stream-processing", "Stream processing (windows, watermarks)"),
          t("flink", "Apache Flink", "Alternative"),
          t("spark-streaming", "Spark Structured Streaming", "Alternative")),
        CP("de-intermediate-projects", "Intermediate Project Ideas",
           "Build a lakehouse pipeline: raw files in object storage, Spark transformations, dbt models and a dashboard on top.")]),
    ("Cloud, Quality & Operations", [
        B("cloud-data-platforms", "Cloud Data Platforms", "Core", "Run data infrastructure on a cloud provider.",
          t("aws", "AWS", "Recommended"),
          t("gcp", "Google Cloud", "Alternative"),
          t("azure", "Azure", "Alternative"),
          c("cloud-data-services", "Managed data services (Glue, Dataflow, Data Factory)"),
          t("terraform", "Terraform", "Optional")),
        CONTAINERS, DATA_QUALITY,
        B("data-governance", "Data Governance & Security", "Core", "Know what data exists, who can use it and how it is protected.",
          c("data-catalogs", "Data catalogs & metadata"),
          c("data-lineage", "Data lineage"),
          c("access-control-pii", "Access control & PII handling"),
          c("data-ethics-privacy", "Data ethics & privacy")),
        B("de-ci-cd", "CI/CD for Data", "Core", "Test and deploy pipelines like any other code.",
          c("ci-cd-basics", "CI/CD basics"),
          t("github-actions", "GitHub Actions"),
          c("environments", "Staging & production environments"))]),
    ("AI & Going Further", [
        AI_DATA,
        B("data-for-ai", "Data Pipelines for AI", "Optional", "Feed ML models and LLM applications with good data.",
          c("embeddings", "Embeddings"),
          t("vector-databases", "Vector databases (pgvector)"),
          c("unstructured-data", "Processing unstructured data (PDFs, text)"),
          c("feature-stores", "Feature stores")),
        CP("de-advanced-projects", "Advanced Project Ideas",
           "Build a production-style platform: CDC from a database, streaming plus batch, tested dbt models, data contracts, CI and monitoring.")]),
  ]))

# ---------- 4. Analytics Engineering ----------
BRANCHES.append(dict(slug="analytics-engineering", name="Analytics Engineering", prefix="ae",
  notes=[
    "SQL comes first and goes deep: analytics engineering is mostly SQL written with software engineering discipline.",
    "Git and the command line come early because dbt projects are code, reviewed and deployed like code.",
    "Modeling and dbt are the centre of the role; warehouses, modeling and dbt are shared blocks with Data Engineering.",
    "The semantic layer and BI come after modeling, because metrics are only trustworthy on well-modeled tables.",
    "Stakeholder skills are core: the job is turning business definitions into code everyone agrees on."],
  stages=[
    ("Foundations", [SQL_ANALYSIS, CLI, VCS, VCS_HOST]),
    ("Modeling in the Warehouse", [
        WAREHOUSE, DIM_MODEL, DBT,
        CP("ae-beginner-projects", "Beginner Project Ideas",
           "Model a public e-commerce dataset in dbt (staging, intermediate and mart layers) on DuckDB or BigQuery, with tests.")]),
    ("Engineering Practices", [
        B("analytics-eng-practices", "Software Practices for Analytics", "Core", "Bring code review, testing and environments to analytics.",
          c("pull-requests", "Pull requests & code review"),
          c("ci-cd-basics", "CI/CD basics"),
          c("environments", "Staging & production environments"),
          c("sql-style-guides", "SQL style guides & linting (SQLFluff)")),
        DATA_QUALITY, ORCH]),
    ("Metrics & BI", [
        B("semantic-layer", "Semantic Layer & Metrics", "Core", "Define each metric once so every dashboard agrees.",
          c("metrics-layer", "Semantic / metrics layer"),
          c("kpis-metrics", "KPIs & business metrics"),
          t("cube", "Cube", "Optional")),
        BI, BUSINESS,
        CP("ae-intermediate-projects", "Intermediate Project Ideas",
           "Build a tested dbt project with a metrics layer feeding a BI dashboard, and CI that runs tests on every pull request.")]),
    ("AI & Going Further", [
        AI_DATA, PYTHON,
        CP("ae-advanced-projects", "Advanced Project Ideas",
           "Own the data model for a real team or open dataset: documented marts, data contracts with sources, freshness alerts and agreed metric definitions.")]),
  ]))

# ---------- 5. Database Administration ----------
BRANCHES.append(dict(slug="database-administration", name="Database Administration", prefix="dba",
  notes=[
    "Operating system and server basics come first, because a database is a server process that lives on disks, memory and the network.",
    "SQL and database internals come before administration: you cannot tune or recover what you do not understand.",
    "Pick one engine and learn it deeply; PostgreSQL is recommended as free, popular and close to the SQL standard.",
    "Backup and recovery come before performance tuning, since losing data is worse than being slow.",
    "Cloud-managed databases and automation are core now; much DBA work is on RDS, Cloud SQL or Azure SQL, managed with code."],
  stages=[
    ("Foundations", [
        CLI,
        B("dba-os-basics", "Servers & Operating Systems", "Core", "The machine a database runs on.",
          t("linux-server", "Linux for servers"),
          c("processes-threads", "Processes & threads"),
          c("memory-cpu", "Memory & CPU basics"),
          c("storage-io", "Disks, storage & I/O"))]),
    ("SQL & Internals", [
        SQL_ANALYSIS,
        B("database-internals", "Database Internals", "Core", "How a database stores, finds and protects data.",
          c("storage-engines", "B-trees & storage engines"),
          c("indexes", "Indexes & query performance"),
          c("transactions-acid", "Transactions & ACID"),
          c("isolation-levels", "Isolation levels & concurrency control"),
          c("mvcc-locking", "MVCC & locking"),
          c("query-planner", "Query planner & execution plans")),
        B("dba-engine", "Database Engine", "Choice", "Specialise in one engine.",
          t("postgresql", "PostgreSQL", "Recommended"),
          t("mysql", "MySQL", "Alternative"),
          t("sql-server", "Microsoft SQL Server", "Alternative"),
          t("oracle-database", "Oracle Database", "Alternative"),
          t("mongodb", "MongoDB", "Optional")),
        CP("dba-beginner-projects", "Beginner Project Ideas",
           "Install your chosen database on a Linux VM, load a sample dataset, create users and roles, and explain three query plans.")]),
    ("Core Administration", [
        B("db-setup-access", "Installation, Configuration & Access", "Core", "Run a database safely for many users and apps.",
          c("db-installation-config", "Installation & configuration"),
          c("users-roles-permissions", "Users, roles & permissions"),
          c("connection-pooling", "Connection pooling"),
          c("migrations", "Schema migrations")),
        B("backup-recovery", "Backup & Recovery", "Core", "Make sure no data is ever lost for good.",
          c("backup-strategies", "Backup strategies (full, incremental, logical)"),
          c("point-in-time-recovery", "Point-in-time recovery"),
          c("restore-testing", "Testing restores regularly"),
          c("disaster-recovery", "Disaster recovery planning")),
        B("replication-ha", "Replication & High Availability", "Core", "Keep the database up when a server fails.",
          c("replication-partitioning", "Replication & partitioning"),
          c("read-replicas", "Read replicas"),
          c("failover-ha", "Failover & high availability"),
          c("sharding", "Sharding"))]),
    ("Performance & Security", [
        B("db-performance-tuning", "Performance Tuning", "Core", "Find and fix what makes the database slow.",
          c("slow-query-analysis", "Slow query analysis"),
          c("query-planner", "Query planner & execution plans"),
          c("db-configuration-tuning", "Memory & configuration tuning"),
          c("db-monitoring", "Database monitoring & metrics"),
          t("prometheus-grafana", "Prometheus & Grafana")),
        B("db-security", "Database Security", "Core", "Protect data from leaks, attacks and mistakes.",
          c("users-roles-permissions", "Users, roles & permissions"),
          c("encryption-at-rest", "Encryption at rest & in transit"),
          c("auditing-compliance", "Auditing & compliance"),
          c("owasp-top-10", "OWASP Top 10 (XSS, CSRF, injection)")),
        CP("dba-intermediate-projects", "Intermediate Project Ideas",
           "Set up primary-replica replication with automated backups, then simulate a failure and recover to a point in time.")]),
    ("Cloud & Automation", [
        B("managed-databases", "Cloud & Managed Databases", "Core", "Run databases as a managed service, and automate the rest.",
          t("aws-rds", "Amazon RDS / Aurora", "Recommended"),
          t("cloud-sql-azure-sql", "Cloud SQL / Azure SQL", "Alternative"),
          c("zero-downtime-migrations", "Zero-downtime migrations & upgrades"),
          t("terraform", "Terraform"),
          L("containers", "Containers", "Optional")),
        AI_DATA,
        CP("dba-advanced-projects", "Advanced Project Ideas",
           "Migrate a database to a managed cloud service with zero downtime, infrastructure as code, monitoring and a tested DR runbook.")]),
  ]))

SHELF = dict(number=4, dir="04-data", name="Data", branches=BRANCHES)

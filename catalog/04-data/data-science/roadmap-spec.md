# Data Science Roadmap

*Shelf 4: Data · branch `data-science` · prefix `ds`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Python, the command line and Git come first; data science is code, and notebooks alone do not survive real projects.
- Maths and statistics come before machine learning so models are understood, not just called.
- Exploratory analysis and visualization come before modeling: most of the insight, and most of the bugs, are found there.
- The ML blocks are the same as the Machine Learning branch in Shelf 5, so progress carries over in both directions.
- Deep learning is linked rather than repeated; it lives in its own branch.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: Mathematics for ML
- **Block ID:** `block-math-for-ml`
- **Type:** Core
- **Description:** The maths that machine learning is built on.
- **Shared with:** ml, dl, cv, rl, air, quant, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** da, ml, nlp, uxr, bioinfo, quant
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

---

## Stage 2: Working with Data

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, de, ae, dba, finops, lowcode, health, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Data Wrangling in Python
- **Block ID:** `block-data-wrangling-python`
- **Type:** Core
- **Description:** Load, clean and reshape data in code.
- **Shared with:** da, ml, quant
- **Sub-blocks:**
  - `NumPy` | **Sub-block ID:** `tool-numpy` | **Status:** Required | **Shared with:** 4 other branches
  - `pandas` | **Sub-block ID:** `tool-pandas` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Polars` | **Sub-block ID:** `tool-polars` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Data cleaning (missing values, duplicates, types)` | **Sub-block ID:** `concept-data-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Reshaping & merging data` | **Sub-block ID:** `concept-reshaping-merging` | **Status:** Required | **Shared with:** 3 other branches
  - `File formats (CSV, JSON, Parquet)` | **Sub-block ID:** `concept-data-file-formats` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Collecting Data
- **Block ID:** `block-data-collection`
- **Type:** Core
- **Description:** Get data from where it is into your analysis.
- **Sub-blocks:**
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches
  - `Web scraping` | **Sub-block ID:** `concept-web-scraping` | **Status:** Required
  - `File formats (CSV, JSON, Parquet)` | **Sub-block ID:** `concept-data-file-formats` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 3: Exploration & Statistics

### Parent Block: Data Visualization
- **Block ID:** `block-data-visualization`
- **Type:** Core
- **Description:** Show data so the point is obvious.
- **Shared with:** da, ml
- **Sub-blocks:**
  - `Choosing the right chart` | **Sub-block ID:** `concept-chart-selection` | **Status:** Required | **Shared with:** 2 other branches
  - `Visual design for charts` | **Sub-block ID:** `concept-visual-design-charts` | **Status:** Required | **Shared with:** 2 other branches
  - `Matplotlib & seaborn` | **Sub-block ID:** `tool-matplotlib-seaborn` | **Status:** Required | **Shared with:** 3 other branches
  - `Plotly` | **Sub-block ID:** `tool-plotly` | **Status:** Optional | **Shared with:** 2 other branches
  - `Data storytelling` | **Sub-block ID:** `concept-data-storytelling` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Exploratory Data Analysis
- **Block ID:** `block-exploratory-data-analysis`
- **Type:** Core
- **Description:** Understand a dataset before modeling it.
- **Sub-blocks:**
  - `Exploratory data analysis` | **Sub-block ID:** `concept-eda` | **Status:** Required
  - `Finding patterns, outliers & data issues` | **Sub-block ID:** `concept-outliers-patterns` | **Status:** Required

### Parent Block: Advanced Statistics & Experimentation
- **Block ID:** `block-advanced-statistics`
- **Type:** Core
- **Description:** Design experiments and reason about cause and uncertainty.
- **Sub-blocks:**
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Experiment design & power analysis` | **Sub-block ID:** `concept-experiment-design` | **Status:** Required
  - `Bayesian statistics` | **Sub-block ID:** `concept-bayesian-statistics` | **Status:** Required
  - `Time series analysis` | **Sub-block ID:** `concept-time-series-analysis` | **Status:** Required | **Shared with:** 1 other branch
  - `Causal inference basics` | **Sub-block ID:** `concept-causal-inference` | **Status:** Optional

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ds-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write an exploratory analysis report on a public dataset (e.g. from Kaggle) with charts, statistics and clear conclusions.

---

## Stage 4: Machine Learning

### Parent Block: Machine Learning Fundamentals
- **Block ID:** `block-ml-fundamentals`
- **Type:** Core
- **Description:** What learning from data means and how it goes wrong.
- **Shared with:** ml, dl, nlp, cv, mlops, autonomous, bioinfo, quant, health, gis
- **Sub-blocks:**
  - `What machine learning is (and isn't)` | **Sub-block ID:** `concept-what-is-ml` | **Status:** Required | **Shared with:** 5 other branches
  - `Supervised vs unsupervised learning` | **Sub-block ID:** `concept-supervised-vs-unsupervised` | **Status:** Required | **Shared with:** 5 other branches
  - `Train, validation & test splits` | **Sub-block ID:** `concept-train-test-split` | **Status:** Required | **Shared with:** 5 other branches
  - `Overfitting & underfitting` | **Sub-block ID:** `concept-overfitting` | **Status:** Required | **Shared with:** 5 other branches
  - `Bias-variance trade-off` | **Sub-block ID:** `concept-bias-variance` | **Status:** Required | **Shared with:** 5 other branches
  - `scikit-learn` | **Sub-block ID:** `tool-scikit-learn` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Supervised Learning
- **Block ID:** `block-supervised-learning`
- **Type:** Core
- **Description:** Predict labels and numbers from examples.
- **Shared with:** ml
- **Sub-blocks:**
  - `Linear regression` | **Sub-block ID:** `concept-linear-regression` | **Status:** Required | **Shared with:** 1 other branch
  - `Logistic regression` | **Sub-block ID:** `concept-logistic-regression` | **Status:** Required | **Shared with:** 1 other branch
  - `Decision trees, random forests & gradient boosting` | **Sub-block ID:** `concept-decision-trees-ensembles` | **Status:** Required | **Shared with:** 1 other branch
  - `XGBoost / LightGBM` | **Sub-block ID:** `tool-xgboost-lightgbm` | **Status:** Required | **Shared with:** 1 other branch
  - `k-NN & SVMs` | **Sub-block ID:** `concept-knn-svm` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Unsupervised Learning
- **Block ID:** `block-unsupervised-learning`
- **Type:** Core
- **Description:** Find structure in data without labels.
- **Shared with:** ml
- **Sub-blocks:**
  - `Clustering (k-means, DBSCAN)` | **Sub-block ID:** `concept-clustering` | **Status:** Required | **Shared with:** 1 other branch
  - `Dimensionality reduction (PCA)` | **Sub-block ID:** `concept-dimensionality-reduction` | **Status:** Required | **Shared with:** 1 other branch
  - `Anomaly detection` | **Sub-block ID:** `concept-anomaly-detection` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Feature Engineering
- **Block ID:** `block-feature-engineering`
- **Type:** Core
- **Description:** Turn raw data into inputs a model can learn from.
- **Shared with:** ml
- **Sub-blocks:**
  - `Encoding & scaling` | **Sub-block ID:** `concept-encoding-scaling` | **Status:** Required | **Shared with:** 1 other branch
  - `Feature selection` | **Sub-block ID:** `concept-feature-selection` | **Status:** Required | **Shared with:** 1 other branch
  - `Data leakage` | **Sub-block ID:** `concept-data-leakage` | **Status:** Required | **Shared with:** 1 other branch
  - `Imbalanced data` | **Sub-block ID:** `concept-imbalanced-data` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Model Evaluation
- **Block ID:** `block-model-evaluation`
- **Type:** Core
- **Description:** Know how good a model really is.
- **Shared with:** ml, dl, nlp, mlops
- **Sub-blocks:**
  - `Classification metrics (precision, recall, F1, ROC-AUC)` | **Sub-block ID:** `concept-classification-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Regression metrics (MAE, RMSE, R²)` | **Sub-block ID:** `concept-regression-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Cross-validation` | **Sub-block ID:** `concept-cross-validation` | **Status:** Required | **Shared with:** 3 other branches
  - `Hyperparameter tuning` | **Sub-block ID:** `concept-hyperparameter-tuning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-ds-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build an end-to-end prediction project (e.g. churn or house prices): cleaning, features, several models, evaluation and a write-up.

---

## Stage 5: Communicating & Shipping

### Parent Block: Business Acumen
- **Block ID:** `block-business-acumen`
- **Type:** Core
- **Description:** Turn vague questions into measurable ones.
- **Shared with:** da, ae
- **Sub-blocks:**
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Presenting results to non-technical audiences` | **Sub-block ID:** `concept-presenting-results` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Shipping a Model
- **Block ID:** `block-model-deployment`
- **Type:** Core
- **Description:** Get a model out of the notebook and into use.
- **Shared with:** ml
- **Sub-blocks:**
  - `Saving & loading models` | **Sub-block ID:** `concept-model-serialization` | **Status:** Required | **Shared with:** 1 other branch
  - `Serving a model as an API` | **Sub-block ID:** `concept-model-as-api` | **Status:** Required | **Shared with:** 2 other branches
  - `FastAPI` | **Sub-block ID:** `tool-fastapi` | **Status:** Required | **Shared with:** 3 other branches
  - `Streamlit / Gradio` | **Sub-block ID:** `tool-streamlit` | **Status:** Required | **Shared with:** 1 other branch
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches

### Parent Block: R for Data Science
- **Block ID:** `block-r-for-data`
- **Type:** Optional
- **Description:** R is still common in statistics, research and pharma.
- **Sub-blocks:**
  - `R` | **Sub-block ID:** `tool-r-language` | **Status:** Required | **Shared with:** 1 other branch
  - `tidyverse` | **Sub-block ID:** `tool-tidyverse` | **Status:** Required

---

## Stage 6: AI & Going Further

### Parent Block: AI for Data Work
- **Block ID:** `block-ai-for-data-work`
- **Type:** Core
- **Description:** Use AI assistants for data tasks, and check what they produce.
- **Shared with:** da, de, ae, dba
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI assistants for SQL, code & analysis` | **Sub-block ID:** `concept-ai-assisted-analysis` | **Status:** Required | **Shared with:** 4 other branches
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Deep Learning
- **Block ID:** `block-ds-deep-learning-link`
- **Type:** Optional
- **Description:** Taught in full in the Deep Learning branch.
- **Sub-blocks:**
  - `Neural Networks` | **Sub-block ID:** `block-neural-network-basics` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ds-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a complete data science project for a real problem: question, data collection, experiment or model, deployed demo and stakeholder presentation.

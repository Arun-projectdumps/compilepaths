# Machine Learning Roadmap

*Shelf 5: Artificial Intelligence · branch `machine-learning` · prefix `ml`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Python, maths and statistics come before any model, so algorithms are understood rather than copied.
- Data wrangling and visualization come next: real ML work is mostly preparing data.
- Classical ML (regression, trees, boosting, clustering) comes before deep learning; it still wins on most tabular problems.
- Feature engineering and evaluation are their own blocks because they decide whether a model can be trusted.
- The ML core blocks are shared with Data Science, and neural networks are shared with Deep Learning.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Mathematics for ML
- **Block ID:** `block-math-for-ml`
- **Type:** Core
- **Description:** The maths that machine learning is built on.
- **Shared with:** ds, dl, cv, rl, air, quant, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** da, ds, nlp, uxr, bioinfo, quant
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

---

## Stage 2: Working with Data

### Parent Block: Data Wrangling in Python
- **Block ID:** `block-data-wrangling-python`
- **Type:** Core
- **Description:** Load, clean and reshape data in code.
- **Shared with:** da, ds, quant
- **Sub-blocks:**
  - `NumPy` | **Sub-block ID:** `tool-numpy` | **Status:** Required | **Shared with:** 4 other branches
  - `pandas` | **Sub-block ID:** `tool-pandas` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Polars` | **Sub-block ID:** `tool-polars` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Data cleaning (missing values, duplicates, types)` | **Sub-block ID:** `concept-data-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Reshaping & merging data` | **Sub-block ID:** `concept-reshaping-merging` | **Status:** Required | **Shared with:** 3 other branches
  - `File formats (CSV, JSON, Parquet)` | **Sub-block ID:** `concept-data-file-formats` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Data Visualization
- **Block ID:** `block-data-visualization`
- **Type:** Core
- **Description:** Show data so the point is obvious.
- **Shared with:** da, ds
- **Sub-blocks:**
  - `Choosing the right chart` | **Sub-block ID:** `concept-chart-selection` | **Status:** Required | **Shared with:** 2 other branches
  - `Visual design for charts` | **Sub-block ID:** `concept-visual-design-charts` | **Status:** Required | **Shared with:** 2 other branches
  - `Matplotlib & seaborn` | **Sub-block ID:** `tool-matplotlib-seaborn` | **Status:** Required | **Shared with:** 3 other branches
  - `Plotly` | **Sub-block ID:** `tool-plotly` | **Status:** Optional | **Shared with:** 2 other branches
  - `Data storytelling` | **Sub-block ID:** `concept-data-storytelling` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 3: Classical Machine Learning

### Parent Block: Machine Learning Fundamentals
- **Block ID:** `block-ml-fundamentals`
- **Type:** Core
- **Description:** What learning from data means and how it goes wrong.
- **Shared with:** ds, dl, nlp, cv, mlops, autonomous, bioinfo, quant, health, gis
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
- **Shared with:** ds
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
- **Shared with:** ds
- **Sub-blocks:**
  - `Clustering (k-means, DBSCAN)` | **Sub-block ID:** `concept-clustering` | **Status:** Required | **Shared with:** 1 other branch
  - `Dimensionality reduction (PCA)` | **Sub-block ID:** `concept-dimensionality-reduction` | **Status:** Required | **Shared with:** 1 other branch
  - `Anomaly detection` | **Sub-block ID:** `concept-anomaly-detection` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ml-beginner-projects`
- **Type:** Checkpoint
- **Description:** Train and compare three models on a tabular dataset (e.g. Titanic or house prices) with scikit-learn, and explain the winner.

---

## Stage 4: Making Models Good

### Parent Block: Feature Engineering
- **Block ID:** `block-feature-engineering`
- **Type:** Core
- **Description:** Turn raw data into inputs a model can learn from.
- **Shared with:** ds
- **Sub-blocks:**
  - `Encoding & scaling` | **Sub-block ID:** `concept-encoding-scaling` | **Status:** Required | **Shared with:** 1 other branch
  - `Feature selection` | **Sub-block ID:** `concept-feature-selection` | **Status:** Required | **Shared with:** 1 other branch
  - `Data leakage` | **Sub-block ID:** `concept-data-leakage` | **Status:** Required | **Shared with:** 1 other branch
  - `Imbalanced data` | **Sub-block ID:** `concept-imbalanced-data` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Model Evaluation
- **Block ID:** `block-model-evaluation`
- **Type:** Core
- **Description:** Know how good a model really is.
- **Shared with:** ds, dl, nlp, mlops
- **Sub-blocks:**
  - `Classification metrics (precision, recall, F1, ROC-AUC)` | **Sub-block ID:** `concept-classification-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Regression metrics (MAE, RMSE, R²)` | **Sub-block ID:** `concept-regression-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Cross-validation` | **Sub-block ID:** `concept-cross-validation` | **Status:** Required | **Shared with:** 3 other branches
  - `Hyperparameter tuning` | **Sub-block ID:** `concept-hyperparameter-tuning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: ML Applications
- **Block ID:** `block-ml-applications`
- **Type:** Core
- **Description:** Common problem types beyond plain classification.
- **Sub-blocks:**
  - `Recommender systems` | **Sub-block ID:** `concept-recommender-systems` | **Status:** Required
  - `Time series forecasting` | **Sub-block ID:** `concept-time-series-forecasting` | **Status:** Required
  - `Ranking & search` | **Sub-block ID:** `concept-ranking-search` | **Status:** Optional

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-ml-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a recommender or forecasting system with a proper validation strategy and an error analysis.

---

## Stage 5: Deep Learning & Production

### Parent Block: Neural Networks
- **Block ID:** `block-neural-network-basics`
- **Type:** Core
- **Description:** How neural networks learn, from a single neuron to a deep network.
- **Shared with:** ds, dl, nlp, cv, rl, air
- **Sub-blocks:**
  - `Neurons, layers & activations` | **Sub-block ID:** `concept-neurons-layers-activations` | **Status:** Required | **Shared with:** 5 other branches
  - `Backpropagation` | **Sub-block ID:** `concept-backpropagation` | **Status:** Required | **Shared with:** 5 other branches
  - `Loss functions` | **Sub-block ID:** `concept-loss-functions` | **Status:** Required | **Shared with:** 5 other branches
  - `Optimizers (SGD, Adam)` | **Sub-block ID:** `concept-optimizers` | **Status:** Required | **Shared with:** 5 other branches
  - `Regularization (dropout, weight decay)` | **Sub-block ID:** `concept-regularization-dl` | **Status:** Required | **Shared with:** 5 other branches
  - `Batch & layer normalization` | **Sub-block ID:** `concept-batch-layer-norm` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Deep Learning Framework
- **Block ID:** `block-dl-framework`
- **Type:** Choice
- **Description:** One framework to build and train models in.
- **Shared with:** dl, nlp, cv, rl, air
- **Sub-blocks:**
  - `PyTorch` | **Sub-block ID:** `tool-pytorch` | **Status:** Recommended | **Shared with:** 5 other branches
  - `TensorFlow / Keras` | **Sub-block ID:** `tool-tensorflow-keras` | **Status:** Alternative | **Shared with:** 5 other branches
  - `JAX` | **Sub-block ID:** `tool-jax` | **Status:** Optional | **Shared with:** 5 other branches
  - `Training loops & data loaders` | **Sub-block ID:** `concept-training-loops` | **Status:** Required | **Shared with:** 5 other branches
  - `Training on GPUs` | **Sub-block ID:** `concept-gpus-training` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Shipping a Model
- **Block ID:** `block-model-deployment`
- **Type:** Core
- **Description:** Get a model out of the notebook and into use.
- **Shared with:** ds
- **Sub-blocks:**
  - `Saving & loading models` | **Sub-block ID:** `concept-model-serialization` | **Status:** Required | **Shared with:** 1 other branch
  - `Serving a model as an API` | **Sub-block ID:** `concept-model-as-api` | **Status:** Required | **Shared with:** 2 other branches
  - `FastAPI` | **Sub-block ID:** `tool-fastapi` | **Status:** Required | **Shared with:** 3 other branches
  - `Streamlit / Gradio` | **Sub-block ID:** `tool-streamlit` | **Status:** Required | **Shared with:** 1 other branch
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches

### Parent Block: Running ML in Production
- **Block ID:** `block-ml-mlops-link`
- **Type:** Optional
- **Description:** Taught in full in the MLOps branch.
- **Sub-blocks:**
  - `Experiment Tracking` | **Sub-block ID:** `block-experiment-tracking` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches
  - `Model Monitoring` | **Sub-block ID:** `block-ml-monitoring` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

---

## Stage 6: Responsible & AI-Assisted Work

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** dl, nlp, cv, genai, aie, rl, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, desktop, sdet, aie, devops, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ml-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship an ML service end to end: data pipeline, tuned model, API, monitoring for drift, and a fairness check.

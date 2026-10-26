# MLOps Roadmap

*Shelf 5: Artificial Intelligence · branch `mlops` · prefix `mlops`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Software and ops foundations (Linux, Git, containers) come first; MLOps is DevOps applied to models and data.
- ML basics are linked rather than repeated, so you know what a model and an evaluation are before automating them.
- Tracking and versioning come before pipelines: you cannot automate what you cannot reproduce.
- Serving and monitoring are separate blocks because a model that is deployed but unwatched silently degrades.
- LLMOps is part of the path, since many production ML systems now include foundation models.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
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
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, de, dba, ml, aie, devops, sre, plat, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: ML You Need for MLOps
- **Block ID:** `block-mlops-ml-prereqs`
- **Type:** Core
- **Description:** Taught in full in the Machine Learning branch.
- **Sub-blocks:**
  - `Machine Learning Fundamentals` | **Sub-block ID:** `block-ml-fundamentals` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches
  - `Model Evaluation` | **Sub-block ID:** `block-model-evaluation` | **Status:** Required | **Linked block** | **Shared with:** 4 other branches

---

## Stage 2: Reproducible ML

### Parent Block: Experiment Tracking
- **Block ID:** `block-experiment-tracking`
- **Type:** Core
- **Description:** Keep every run reproducible and comparable.
- **Shared with:** ml, dl, air
- **Sub-blocks:**
  - `Tracking runs, parameters & metrics` | **Sub-block ID:** `concept-experiment-tracking-concepts` | **Status:** Required | **Shared with:** 2 other branches
  - `MLflow` | **Sub-block ID:** `tool-mlflow` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Weights & Biases` | **Sub-block ID:** `tool-weights-biases` | **Status:** Alternative | **Shared with:** 2 other branches
  - `Data & model versioning` | **Sub-block ID:** `concept-data-model-versioning` | **Status:** Required | **Shared with:** 2 other branches
  - `DVC` | **Sub-block ID:** `tool-dvc` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: ML Pipelines
- **Block ID:** `block-ml-pipelines`
- **Type:** Core
- **Description:** Turn notebooks into repeatable training pipelines.
- **Sub-blocks:**
  - `Training pipeline design` | **Sub-block ID:** `concept-training-pipelines` | **Status:** Required
  - `Feature stores` | **Sub-block ID:** `concept-feature-stores` | **Status:** Required | **Shared with:** 1 other branch
  - `Kubeflow Pipelines` | **Sub-block ID:** `tool-kubeflow` | **Status:** Alternative
  - `Apache Airflow` | **Sub-block ID:** `tool-airflow` | **Status:** Alternative | **Shared with:** 2 other branches
  - `ZenML / Metaflow` | **Sub-block ID:** `tool-zenml-metaflow` | **Status:** Optional

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-mlops-beginner-projects`
- **Type:** Checkpoint
- **Description:** Turn a notebook model into a versioned training pipeline with tracked experiments that anyone can rerun.

---

## Stage 3: Deployment

### Parent Block: Model Serving
- **Block ID:** `block-model-serving`
- **Type:** Core
- **Description:** Make predictions available to applications.
- **Sub-blocks:**
  - `Batch vs online inference` | **Sub-block ID:** `concept-batch-vs-online` | **Status:** Required
  - `Serving a model as an API` | **Sub-block ID:** `concept-model-as-api` | **Status:** Required | **Shared with:** 2 other branches
  - `BentoML / Ray Serve` | **Sub-block ID:** `tool-bentoml-ray-serve` | **Status:** Required
  - `Model registry` | **Sub-block ID:** `concept-model-registry` | **Status:** Required
  - `Shadow, canary & A/B model deployments` | **Sub-block ID:** `concept-deployment-strategies-ml` | **Status:** Required

### Parent Block: CI/CD for ML
- **Block ID:** `block-ml-ci-cd`
- **Type:** Core
- **Description:** Test and release models and pipelines automatically.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches
  - `Testing ML code, data & models` | **Sub-block ID:** `concept-ml-testing` | **Status:** Required
  - `Continuous training` | **Sub-block ID:** `concept-continuous-training` | **Status:** Required

### Parent Block: ML Infrastructure
- **Block ID:** `block-ml-infrastructure`
- **Type:** Core
- **Description:** Run training and serving on shared infrastructure.
- **Sub-blocks:**
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Required | **Shared with:** 8 other branches
  - `GPU scheduling & cost` | **Sub-block ID:** `concept-gpu-scheduling` | **Status:** Required | **Shared with:** 2 other branches
  - `Cloud ML platforms (SageMaker, Vertex AI, Azure ML)` | **Sub-block ID:** `tool-cloud-ml-platforms` | **Status:** Required

---

## Stage 4: Monitoring

### Parent Block: Model Monitoring
- **Block ID:** `block-ml-monitoring`
- **Type:** Core
- **Description:** Notice when a model stops working in the real world.
- **Shared with:** ml
- **Sub-blocks:**
  - `Data & concept drift` | **Sub-block ID:** `concept-model-drift` | **Status:** Required
  - `Data quality tests` | **Sub-block ID:** `concept-data-quality-tests` | **Status:** Required | **Shared with:** 2 other branches
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Retraining triggers` | **Sub-block ID:** `concept-retraining-triggers` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-mlops-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Deploy a model behind an API on Kubernetes with CI/CD, a model registry and drift monitoring that triggers retraining.

---

## Stage 5: LLMOps & Governance

### Parent Block: LLMOps
- **Block ID:** `block-llmops`
- **Type:** Core
- **Description:** Operate applications built on foundation models.
- **Sub-blocks:**
  - `Tracing & observability for LLM apps` | **Sub-block ID:** `concept-llm-observability` | **Status:** Required | **Shared with:** 3 other branches
  - `Prompt versioning` | **Sub-block ID:** `concept-prompt-versioning` | **Status:** Required | **Shared with:** 1 other branch
  - `Serving open LLMs (vLLM, TGI)` | **Sub-block ID:** `concept-serving-llms` | **Status:** Required | **Shared with:** 1 other branch
  - `Quantization` | **Sub-block ID:** `concept-quantization` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Evaluating LLM Systems
- **Block ID:** `block-llm-evaluation`
- **Type:** Core
- **Description:** Measure quality before and after you ship.
- **Shared with:** nlp, genai, aie
- **Sub-blocks:**
  - `Eval datasets & benchmarks` | **Sub-block ID:** `concept-eval-datasets` | **Status:** Required | **Shared with:** 4 other branches
  - `LLM-as-a-judge` | **Sub-block ID:** `concept-llm-as-judge` | **Status:** Required | **Shared with:** 3 other branches
  - `Hallucinations & grounding` | **Sub-block ID:** `concept-hallucination-grounding` | **Status:** Required | **Shared with:** 3 other branches
  - `Tracing & observability for LLM apps` | **Sub-block ID:** `concept-llm-observability` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, nlp, cv, genai, aie, rl, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Model Governance
- **Block ID:** `block-model-governance`
- **Type:** Core
- **Description:** Keep a record of what was deployed, why and with what data.
- **Sub-blocks:**
  - `Model cards & documentation` | **Sub-block ID:** `concept-model-cards` | **Status:** Required | **Shared with:** 1 other branch
  - `Audit trails & approvals` | **Sub-block ID:** `concept-audit-trails-ml` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-mlops-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a production LLM or ML platform: automated evals in CI, tracing, cost dashboards, canary releases and documented governance.

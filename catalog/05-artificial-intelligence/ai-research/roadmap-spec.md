# AI Research Roadmap

*Shelf 5: Artificial Intelligence · branch `ai-research` · prefix `air`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Maths goes deeper here than anywhere else on the shelf: probability, information theory and optimization are the language of papers.
- The deep learning core is shared with the Deep Learning branch, so research starts from strong engineering.
- Reading and reproducing papers comes before original work; reproduction is how researchers learn what actually matters.
- Writing, reviewing and releasing work is a full stage, because research that is not communicated does not count.
- Frontier topics are optional and will change; the skills above them do not.

---

## Stage 1: Mathematical Foundations

### Parent Block: Mathematics for ML
- **Block ID:** `block-math-for-ml`
- **Type:** Core
- **Description:** The maths that machine learning is built on.
- **Shared with:** ds, ml, dl, cv, rl, quant, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Advanced Mathematics
- **Block ID:** `block-research-math`
- **Type:** Core
- **Description:** The maths that research papers assume.
- **Sub-blocks:**
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Information theory` | **Sub-block ID:** `concept-information-theory` | **Status:** Required
  - `Convex & non-convex optimization` | **Sub-block ID:** `concept-convex-optimization` | **Status:** Required
  - `Matrix calculus` | **Sub-block ID:** `concept-matrix-calculus` | **Status:** Required

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

---

## Stage 2: Deep Learning Core

### Parent Block: Neural Networks
- **Block ID:** `block-neural-network-basics`
- **Type:** Core
- **Description:** How neural networks learn, from a single neuron to a deep network.
- **Shared with:** ds, ml, dl, nlp, cv, rl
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
- **Shared with:** ml, dl, nlp, cv, rl
- **Sub-blocks:**
  - `PyTorch` | **Sub-block ID:** `tool-pytorch` | **Status:** Recommended | **Shared with:** 5 other branches
  - `TensorFlow / Keras` | **Sub-block ID:** `tool-tensorflow-keras` | **Status:** Alternative | **Shared with:** 5 other branches
  - `JAX` | **Sub-block ID:** `tool-jax` | **Status:** Optional | **Shared with:** 5 other branches
  - `Training loops & data loaders` | **Sub-block ID:** `concept-training-loops` | **Status:** Required | **Shared with:** 5 other branches
  - `Training on GPUs` | **Sub-block ID:** `concept-gpus-training` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Core Architectures
- **Block ID:** `block-dl-architectures`
- **Type:** Core
- **Description:** The main families of deep networks and what each is good at.
- **Shared with:** dl, nlp, cv
- **Sub-blocks:**
  - `Convolutional neural networks (CNNs)` | **Sub-block ID:** `concept-cnns` | **Status:** Required | **Shared with:** 3 other branches
  - `RNNs & LSTMs` | **Sub-block ID:** `concept-rnns-lstms` | **Status:** Required | **Shared with:** 3 other branches
  - `Attention & transformers` | **Sub-block ID:** `concept-attention-transformers` | **Status:** Required | **Shared with:** 3 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Transfer learning & fine-tuning` | **Sub-block ID:** `concept-transfer-learning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Experiment Tracking
- **Block ID:** `block-experiment-tracking`
- **Type:** Core
- **Description:** Keep every run reproducible and comparable.
- **Shared with:** ml, dl, mlops
- **Sub-blocks:**
  - `Tracking runs, parameters & metrics` | **Sub-block ID:** `concept-experiment-tracking-concepts` | **Status:** Required | **Shared with:** 2 other branches
  - `MLflow` | **Sub-block ID:** `tool-mlflow` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Weights & Biases` | **Sub-block ID:** `tool-weights-biases` | **Status:** Alternative | **Shared with:** 2 other branches
  - `Data & model versioning` | **Sub-block ID:** `concept-data-model-versioning` | **Status:** Required | **Shared with:** 2 other branches
  - `DVC` | **Sub-block ID:** `tool-dvc` | **Status:** Optional | **Shared with:** 2 other branches

---

## Stage 3: Research Practice

### Parent Block: Research Skills
- **Block ID:** `block-research-skills`
- **Type:** Core
- **Description:** How research questions are asked and answered.
- **Sub-blocks:**
  - `Reading research papers` | **Sub-block ID:** `concept-reading-papers` | **Status:** Required
  - `Reproducing published results` | **Sub-block ID:** `concept-reproducing-papers` | **Status:** Required
  - `Designing rigorous experiments` | **Sub-block ID:** `concept-research-experiment-design` | **Status:** Required
  - `Ablations & strong baselines` | **Sub-block ID:** `concept-ablations-baselines` | **Status:** Required
  - `arXiv & paper trackers` | **Sub-block ID:** `tool-arxiv` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-air-beginner-projects`
- **Type:** Checkpoint
- **Description:** Reproduce the main result of a recent paper from scratch and write up where your numbers differ and why.

---

## Stage 4: Compute & Scale

### Parent Block: Research at Scale
- **Block ID:** `block-research-compute`
- **Type:** Core
- **Description:** Run large experiments efficiently.
- **Sub-blocks:**
  - `Distributed & multi-GPU training` | **Sub-block ID:** `concept-distributed-training` | **Status:** Required | **Shared with:** 2 other branches
  - `JAX` | **Sub-block ID:** `tool-jax` | **Status:** Required | **Shared with:** 5 other branches
  - `Scaling laws` | **Sub-block ID:** `concept-scaling-laws` | **Status:** Required
  - `Planning experiments on a compute budget` | **Sub-block ID:** `concept-compute-budgeting` | **Status:** Required

---

## Stage 5: Publishing

### Parent Block: Writing & Publishing
- **Block ID:** `block-research-communication`
- **Type:** Core
- **Description:** Share results so others can build on them.
- **Sub-blocks:**
  - `LaTeX` | **Sub-block ID:** `tool-latex` | **Status:** Required
  - `Writing papers` | **Sub-block ID:** `concept-paper-writing` | **Status:** Required
  - `Peer review & conferences (NeurIPS, ICML, ICLR)` | **Sub-block ID:** `concept-peer-review` | **Status:** Required
  - `Releasing code, models & data` | **Sub-block ID:** `concept-open-research` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-air-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Write a workshop-style paper on a small original idea, with ablations, released code and feedback from a reviewer.

---

## Stage 6: Frontiers

### Parent Block: Frontier Topics
- **Block ID:** `block-research-frontiers`
- **Type:** Optional
- **Description:** Active research areas to explore.
- **Sub-blocks:**
  - `Mechanistic interpretability` | **Sub-block ID:** `concept-interpretability` | **Status:** Required
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches
  - `Efficient architectures (MoE, state-space models)` | **Sub-block ID:** `concept-efficient-architectures` | **Status:** Required
  - `Multimodal models` | **Sub-block ID:** `concept-multimodal-research` | **Status:** Required
  - `Reasoning & test-time compute` | **Sub-block ID:** `concept-reasoning-models` | **Status:** Required

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, nlp, cv, genai, aie, rl, mlops
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-air-advanced-projects`
- **Type:** Checkpoint
- **Description:** Submit a paper to a workshop or conference, or contribute a significant result to an open research project.

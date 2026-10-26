# Deep Learning Roadmap

*Shelf 5: Artificial Intelligence · branch `deep-learning` · prefix `dl`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Python, linear algebra and calculus come first; backpropagation is the chain rule, and it should feel that way.
- ML fundamentals (splits, overfitting, metrics) come before neural networks because every deep learning mistake is first an ML mistake.
- One framework is learned well (PyTorch recommended) before the architecture tour.
- Training craft (tracking, tuning, debugging) is its own stage, since it is where most real time goes.
- Generative models and scale come last; they build on everything before.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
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
- **Shared with:** ds, ml, cv, rl, air, quant, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Machine Learning Fundamentals
- **Block ID:** `block-ml-fundamentals`
- **Type:** Core
- **Description:** What learning from data means and how it goes wrong.
- **Shared with:** ds, ml, nlp, cv, mlops, autonomous, bioinfo, quant, health, gis
- **Sub-blocks:**
  - `What machine learning is (and isn't)` | **Sub-block ID:** `concept-what-is-ml` | **Status:** Required | **Shared with:** 5 other branches
  - `Supervised vs unsupervised learning` | **Sub-block ID:** `concept-supervised-vs-unsupervised` | **Status:** Required | **Shared with:** 5 other branches
  - `Train, validation & test splits` | **Sub-block ID:** `concept-train-test-split` | **Status:** Required | **Shared with:** 5 other branches
  - `Overfitting & underfitting` | **Sub-block ID:** `concept-overfitting` | **Status:** Required | **Shared with:** 5 other branches
  - `Bias-variance trade-off` | **Sub-block ID:** `concept-bias-variance` | **Status:** Required | **Shared with:** 5 other branches
  - `scikit-learn` | **Sub-block ID:** `tool-scikit-learn` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Model Evaluation
- **Block ID:** `block-model-evaluation`
- **Type:** Core
- **Description:** Know how good a model really is.
- **Shared with:** ds, ml, nlp, mlops
- **Sub-blocks:**
  - `Classification metrics (precision, recall, F1, ROC-AUC)` | **Sub-block ID:** `concept-classification-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Regression metrics (MAE, RMSE, R²)` | **Sub-block ID:** `concept-regression-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Cross-validation` | **Sub-block ID:** `concept-cross-validation` | **Status:** Required | **Shared with:** 3 other branches
  - `Hyperparameter tuning` | **Sub-block ID:** `concept-hyperparameter-tuning` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 2: Neural Networks

### Parent Block: Neural Networks
- **Block ID:** `block-neural-network-basics`
- **Type:** Core
- **Description:** How neural networks learn, from a single neuron to a deep network.
- **Shared with:** ds, ml, nlp, cv, rl, air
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
- **Shared with:** ml, nlp, cv, rl, air
- **Sub-blocks:**
  - `PyTorch` | **Sub-block ID:** `tool-pytorch` | **Status:** Recommended | **Shared with:** 5 other branches
  - `TensorFlow / Keras` | **Sub-block ID:** `tool-tensorflow-keras` | **Status:** Alternative | **Shared with:** 5 other branches
  - `JAX` | **Sub-block ID:** `tool-jax` | **Status:** Optional | **Shared with:** 5 other branches
  - `Training loops & data loaders` | **Sub-block ID:** `concept-training-loops` | **Status:** Required | **Shared with:** 5 other branches
  - `Training on GPUs` | **Sub-block ID:** `concept-gpus-training` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-dl-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a small neural network from scratch in NumPy, then the same model in PyTorch, and train both on MNIST.

---

## Stage 3: Architectures

### Parent Block: Core Architectures
- **Block ID:** `block-dl-architectures`
- **Type:** Core
- **Description:** The main families of deep networks and what each is good at.
- **Shared with:** nlp, cv, air
- **Sub-blocks:**
  - `Convolutional neural networks (CNNs)` | **Sub-block ID:** `concept-cnns` | **Status:** Required | **Shared with:** 3 other branches
  - `RNNs & LSTMs` | **Sub-block ID:** `concept-rnns-lstms` | **Status:** Required | **Shared with:** 3 other branches
  - `Attention & transformers` | **Sub-block ID:** `concept-attention-transformers` | **Status:** Required | **Shared with:** 3 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Transfer learning & fine-tuning` | **Sub-block ID:** `concept-transfer-learning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Sequences & Attention in Depth
- **Block ID:** `block-dl-sequence-attention`
- **Type:** Core
- **Description:** How modern sequence models handle long context.
- **Sub-blocks:**
  - `Positional encodings` | **Sub-block ID:** `concept-positional-encoding` | **Status:** Required
  - `Self-attention, step by step` | **Sub-block ID:** `concept-self-attention-math` | **Status:** Required
  - `Encoder, decoder & encoder-decoder models` | **Sub-block ID:** `concept-encoder-decoder` | **Status:** Required

---

## Stage 4: Training in Practice

### Parent Block: Experiment Tracking
- **Block ID:** `block-experiment-tracking`
- **Type:** Core
- **Description:** Keep every run reproducible and comparable.
- **Shared with:** ml, mlops, air
- **Sub-blocks:**
  - `Tracking runs, parameters & metrics` | **Sub-block ID:** `concept-experiment-tracking-concepts` | **Status:** Required | **Shared with:** 2 other branches
  - `MLflow` | **Sub-block ID:** `tool-mlflow` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Weights & Biases` | **Sub-block ID:** `tool-weights-biases` | **Status:** Alternative | **Shared with:** 2 other branches
  - `Data & model versioning` | **Sub-block ID:** `concept-data-model-versioning` | **Status:** Required | **Shared with:** 2 other branches
  - `DVC` | **Sub-block ID:** `tool-dvc` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Training Craft
- **Block ID:** `block-training-craft`
- **Type:** Core
- **Description:** Make training stable, fast and reproducible.
- **Sub-blocks:**
  - `Hyperparameter tuning` | **Sub-block ID:** `concept-hyperparameter-tuning` | **Status:** Required | **Shared with:** 3 other branches
  - `Learning-rate schedules` | **Sub-block ID:** `concept-learning-rate-schedules` | **Status:** Required
  - `Debugging training (loss curves, gradients)` | **Sub-block ID:** `concept-debugging-training` | **Status:** Required
  - `Mixed precision training` | **Sub-block ID:** `concept-mixed-precision` | **Status:** Required
  - `Data augmentation` | **Sub-block ID:** `concept-data-augmentation` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-dl-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Fine-tune a pretrained CNN or transformer on your own dataset, track experiments and beat a baseline you set.

---

## Stage 5: Generative Models & Scale

### Parent Block: Generative Models
- **Block ID:** `block-generative-models`
- **Type:** Core
- **Description:** Models that create new images, audio and text.
- **Shared with:** genai
- **Sub-blocks:**
  - `Autoencoders & VAEs` | **Sub-block ID:** `concept-autoencoders-vaes` | **Status:** Required | **Shared with:** 1 other branch
  - `GANs` | **Sub-block ID:** `concept-gans` | **Status:** Required | **Shared with:** 1 other branch
  - `Diffusion models` | **Sub-block ID:** `concept-diffusion-models` | **Status:** Required | **Shared with:** 2 other branches
  - `Autoregressive language models` | **Sub-block ID:** `concept-autoregressive-models` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Deep Learning at Scale
- **Block ID:** `block-dl-at-scale`
- **Type:** Core
- **Description:** Train bigger models and run them cheaply.
- **Sub-blocks:**
  - `Distributed & multi-GPU training` | **Sub-block ID:** `concept-distributed-training` | **Status:** Required | **Shared with:** 2 other branches
  - `Quantization` | **Sub-block ID:** `concept-quantization` | **Status:** Required | **Shared with:** 2 other branches
  - `Pruning & distillation` | **Sub-block ID:** `concept-model-compression` | **Status:** Required
  - `ONNX` | **Sub-block ID:** `tool-onnx` | **Status:** Optional | **Shared with:** 1 other branch

---

## Stage 6: Responsible AI

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, nlp, cv, genai, aie, rl, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-dl-advanced-projects`
- **Type:** Checkpoint
- **Description:** Reproduce a well-known paper's result (e.g. a ViT or small GPT), then improve one part and measure the effect.

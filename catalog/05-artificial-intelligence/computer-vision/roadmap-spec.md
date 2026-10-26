# Computer Vision Roadmap

*Shelf 5: Artificial Intelligence · branch `computer-vision` · prefix `cv`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Classical image processing with OpenCV comes first: filters, edges and color spaces explain what CNNs later learn.
- ML and deep learning basics are shared blocks with the ML and Deep Learning branches.
- Tasks (classification, detection, segmentation) form their own stage because each has its own models, data and metrics.
- Vision transformers and vision-language models come after CNNs, since they are now standard but build on the same ideas.
- Deployment to edge devices is core: much vision runs on cameras and phones, not servers.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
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
- **Shared with:** ds, ml, dl, rl, air, quant, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Machine Learning Fundamentals
- **Block ID:** `block-ml-fundamentals`
- **Type:** Core
- **Description:** What learning from data means and how it goes wrong.
- **Shared with:** ds, ml, dl, nlp, mlops, autonomous, bioinfo, quant, health, gis
- **Sub-blocks:**
  - `What machine learning is (and isn't)` | **Sub-block ID:** `concept-what-is-ml` | **Status:** Required | **Shared with:** 5 other branches
  - `Supervised vs unsupervised learning` | **Sub-block ID:** `concept-supervised-vs-unsupervised` | **Status:** Required | **Shared with:** 5 other branches
  - `Train, validation & test splits` | **Sub-block ID:** `concept-train-test-split` | **Status:** Required | **Shared with:** 5 other branches
  - `Overfitting & underfitting` | **Sub-block ID:** `concept-overfitting` | **Status:** Required | **Shared with:** 5 other branches
  - `Bias-variance trade-off` | **Sub-block ID:** `concept-bias-variance` | **Status:** Required | **Shared with:** 5 other branches
  - `scikit-learn` | **Sub-block ID:** `tool-scikit-learn` | **Status:** Required | **Shared with:** 5 other branches

---

## Stage 2: Classical Computer Vision

### Parent Block: Image Processing
- **Block ID:** `block-image-processing`
- **Type:** Core
- **Description:** How images are represented and transformed.
- **Shared with:** robotics
- **Sub-blocks:**
  - `Images as arrays & color spaces` | **Sub-block ID:** `concept-images-as-arrays` | **Status:** Required
  - `Filters, convolutions & edge detection` | **Sub-block ID:** `concept-filters-convolutions` | **Status:** Required
  - `Geometric transforms` | **Sub-block ID:** `concept-geometric-transforms` | **Status:** Required
  - `Feature detection & matching` | **Sub-block ID:** `concept-feature-detection` | **Status:** Required
  - `OpenCV` | **Sub-block ID:** `tool-opencv` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-cv-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a document scanner with OpenCV: detect the page edges, fix perspective and clean up the image.

---

## Stage 3: Deep Learning for Vision

### Parent Block: Neural Networks
- **Block ID:** `block-neural-network-basics`
- **Type:** Core
- **Description:** How neural networks learn, from a single neuron to a deep network.
- **Shared with:** ds, ml, dl, nlp, rl, air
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
- **Shared with:** ml, dl, nlp, rl, air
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
- **Shared with:** dl, nlp, air
- **Sub-blocks:**
  - `Convolutional neural networks (CNNs)` | **Sub-block ID:** `concept-cnns` | **Status:** Required | **Shared with:** 3 other branches
  - `RNNs & LSTMs` | **Sub-block ID:** `concept-rnns-lstms` | **Status:** Required | **Shared with:** 3 other branches
  - `Attention & transformers` | **Sub-block ID:** `concept-attention-transformers` | **Status:** Required | **Shared with:** 3 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Transfer learning & fine-tuning` | **Sub-block ID:** `concept-transfer-learning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Vision Tasks
- **Block ID:** `block-cv-tasks`
- **Type:** Core
- **Description:** The standard problems and the models that solve them.
- **Sub-blocks:**
  - `Image classification` | **Sub-block ID:** `concept-image-classification` | **Status:** Required | **Shared with:** 1 other branch
  - `Object detection (YOLO family, DETR)` | **Sub-block ID:** `concept-object-detection` | **Status:** Required | **Shared with:** 2 other branches
  - `Image segmentation` | **Sub-block ID:** `concept-segmentation` | **Status:** Required
  - `OCR` | **Sub-block ID:** `concept-ocr` | **Status:** Required
  - `Pose estimation & tracking` | **Sub-block ID:** `concept-pose-tracking` | **Status:** Optional
  - `Data augmentation` | **Sub-block ID:** `concept-data-augmentation` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-cv-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Train an object detector on a custom dataset you label yourself, and report precision and recall per class.

---

## Stage 4: Modern Vision

### Parent Block: Vision Transformers & Multimodal Models
- **Block ID:** `block-modern-vision`
- **Type:** Core
- **Description:** Today's strongest vision models.
- **Sub-blocks:**
  - `Vision transformers` | **Sub-block ID:** `concept-vision-transformers` | **Status:** Required
  - `Vision-language models (CLIP and successors)` | **Sub-block ID:** `concept-vision-language-models` | **Status:** Required
  - `Promptable segmentation (SAM)` | **Sub-block ID:** `concept-foundation-segmentation` | **Status:** Required
  - `Diffusion models` | **Sub-block ID:** `concept-diffusion-models` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Video & 3D Vision
- **Block ID:** `block-video-3d-vision`
- **Type:** Optional
- **Description:** Vision beyond single images.
- **Sub-blocks:**
  - `Video understanding & tracking` | **Sub-block ID:** `concept-video-analytics` | **Status:** Required
  - `3D vision & depth estimation` | **Sub-block ID:** `concept-3d-vision-depth` | **Status:** Required
  - `Point clouds` | **Sub-block ID:** `concept-point-clouds` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 5: Deployment

### Parent Block: Deploying Vision Models
- **Block ID:** `block-cv-deployment`
- **Type:** Core
- **Description:** Run models fast on servers, phones and cameras.
- **Sub-blocks:**
  - `Edge deployment (ONNX, TensorRT, mobile)` | **Sub-block ID:** `concept-edge-deployment` | **Status:** Required | **Shared with:** 1 other branch
  - `ONNX` | **Sub-block ID:** `tool-onnx` | **Status:** Required | **Shared with:** 1 other branch
  - `Quantization` | **Sub-block ID:** `concept-quantization` | **Status:** Required | **Shared with:** 2 other branches
  - `Real-time inference` | **Sub-block ID:** `concept-real-time-inference` | **Status:** Required

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, nlp, genai, aie, rl, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-cv-advanced-projects`
- **Type:** Checkpoint
- **Description:** Deploy a real-time detection app on a phone or Raspberry Pi, measuring speed and accuracy after quantization.

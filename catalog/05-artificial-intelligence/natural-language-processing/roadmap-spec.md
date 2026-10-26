# Natural Language Processing Roadmap

*Shelf 5: Artificial Intelligence · branch `natural-language-processing` · prefix `nlp`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Text processing and classical NLP come before neural models: tokenization, TF-IDF and regex still solve many real problems cheaply.
- ML and neural network basics are shared blocks with the ML and Deep Learning branches.
- Transformers are the centre of modern NLP, so encoder models and sequence-to-sequence tasks get their own stage.
- LLMs and prompting come after transformers, so they are understood as transformers, not magic.
- Multilingual NLP is called out on purpose, including Indian languages, which most English-first courses skip.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** da, ds, ml, uxr, bioinfo, quant
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Machine Learning Fundamentals
- **Block ID:** `block-ml-fundamentals`
- **Type:** Core
- **Description:** What learning from data means and how it goes wrong.
- **Shared with:** ds, ml, dl, cv, mlops, autonomous, bioinfo, quant, health, gis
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
- **Shared with:** ds, ml, dl, mlops
- **Sub-blocks:**
  - `Classification metrics (precision, recall, F1, ROC-AUC)` | **Sub-block ID:** `concept-classification-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Regression metrics (MAE, RMSE, R²)` | **Sub-block ID:** `concept-regression-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Cross-validation` | **Sub-block ID:** `concept-cross-validation` | **Status:** Required | **Shared with:** 3 other branches
  - `Hyperparameter tuning` | **Sub-block ID:** `concept-hyperparameter-tuning` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 2: Working with Text

### Parent Block: Text Processing
- **Block ID:** `block-text-processing`
- **Type:** Core
- **Description:** Turn raw text into something a program can use.
- **Sub-blocks:**
  - `Text cleaning & normalization` | **Sub-block ID:** `concept-text-preprocessing` | **Status:** Required
  - `Tokenization` | **Sub-block ID:** `concept-tokenization` | **Status:** Required | **Shared with:** 2 other branches
  - `Regular expressions` | **Sub-block ID:** `concept-regular-expressions` | **Status:** Required
  - `spaCy / NLTK` | **Sub-block ID:** `tool-spacy-nltk` | **Status:** Required

### Parent Block: Classical NLP
- **Block ID:** `block-classical-nlp`
- **Type:** Core
- **Description:** Methods that work without deep learning.
- **Sub-blocks:**
  - `Bag of words & TF-IDF` | **Sub-block ID:** `concept-bag-of-words-tfidf` | **Status:** Required
  - `Word embeddings (word2vec, GloVe)` | **Sub-block ID:** `concept-word-embeddings` | **Status:** Required
  - `Text classification` | **Sub-block ID:** `concept-text-classification` | **Status:** Required
  - `Named-entity recognition & POS tagging` | **Sub-block ID:** `concept-ner-pos` | **Status:** Required
  - `Sentiment analysis` | **Sub-block ID:** `concept-sentiment-analysis` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-nlp-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a spam or sentiment classifier with TF-IDF and logistic regression, and analyse the errors it makes.

---

## Stage 3: Neural NLP

### Parent Block: Neural Networks
- **Block ID:** `block-neural-network-basics`
- **Type:** Core
- **Description:** How neural networks learn, from a single neuron to a deep network.
- **Shared with:** ds, ml, dl, cv, rl, air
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
- **Shared with:** ml, dl, cv, rl, air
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
- **Shared with:** dl, cv, air
- **Sub-blocks:**
  - `Convolutional neural networks (CNNs)` | **Sub-block ID:** `concept-cnns` | **Status:** Required | **Shared with:** 3 other branches
  - `RNNs & LSTMs` | **Sub-block ID:** `concept-rnns-lstms` | **Status:** Required | **Shared with:** 3 other branches
  - `Attention & transformers` | **Sub-block ID:** `concept-attention-transformers` | **Status:** Required | **Shared with:** 3 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Transfer learning & fine-tuning` | **Sub-block ID:** `concept-transfer-learning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Transformers for NLP
- **Block ID:** `block-transformer-nlp`
- **Type:** Core
- **Description:** Use pretrained transformers for real language tasks.
- **Sub-blocks:**
  - `Hugging Face` | **Sub-block ID:** `tool-hugging-face` | **Status:** Required | **Shared with:** 2 other branches
  - `Encoder models (BERT family)` | **Sub-block ID:** `concept-encoder-models` | **Status:** Required
  - `Sequence-to-sequence & translation` | **Sub-block ID:** `concept-seq2seq` | **Status:** Required
  - `Summarization & question answering` | **Sub-block ID:** `concept-summarization-qa` | **Status:** Required
  - `NLP metrics (BLEU, ROUGE, perplexity)` | **Sub-block ID:** `concept-nlp-metrics` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-nlp-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Fine-tune a BERT-style model for classification or NER in a language you speak, and compare it to your classical baseline.

---

## Stage 4: LLMs

### Parent Block: LLM Fundamentals
- **Block ID:** `block-llm-fundamentals`
- **Type:** Core
- **Description:** What large language models are and how they produce text.
- **Shared with:** genai, aie
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Tokenization` | **Sub-block ID:** `concept-tokenization` | **Status:** Required | **Shared with:** 2 other branches
  - `Pre-training, fine-tuning & alignment` | **Sub-block ID:** `concept-pretraining-alignment` | **Status:** Required | **Shared with:** 2 other branches
  - `Context windows & sampling (temperature, top-p)` | **Sub-block ID:** `concept-context-windows-sampling` | **Status:** Required | **Shared with:** 2 other branches
  - `Model landscape (open vs closed models)` | **Sub-block ID:** `concept-model-landscape` | **Status:** Required | **Shared with:** 2 other branches
  - `Hugging Face` | **Sub-block ID:** `tool-hugging-face` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Prompt Engineering
- **Block ID:** `block-prompt-engineering`
- **Type:** Core
- **Description:** Get reliable output from a model by how you ask.
- **Shared with:** genai, aie
- **Sub-blocks:**
  - `Prompting techniques` | **Sub-block ID:** `concept-prompting-techniques` | **Status:** Required | **Shared with:** 2 other branches
  - `Few-shot & chain-of-thought prompting` | **Sub-block ID:** `concept-few-shot-cot` | **Status:** Required | **Shared with:** 2 other branches
  - `System prompts & roles` | **Sub-block ID:** `concept-system-prompts` | **Status:** Required | **Shared with:** 2 other branches
  - `Structured outputs` | **Sub-block ID:** `concept-structured-outputs` | **Status:** Required | **Shared with:** 5 other branches
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Retrieval-Augmented Generation
- **Block ID:** `block-rag-systems`
- **Type:** Core
- **Description:** Ground model answers in your own documents and data.
- **Shared with:** genai, aie
- **Sub-blocks:**
  - `Retrieval-augmented generation (RAG)` | **Sub-block ID:** `concept-rag` | **Status:** Required | **Shared with:** 5 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Vector databases (pgvector)` | **Sub-block ID:** `tool-vector-databases` | **Status:** Required | **Shared with:** 4 other branches
  - `Chunking & retrieval strategies` | **Sub-block ID:** `concept-chunking-retrieval` | **Status:** Required | **Shared with:** 2 other branches
  - `Hybrid search & re-ranking` | **Sub-block ID:** `concept-hybrid-search-reranking` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Evaluating LLM Systems
- **Block ID:** `block-llm-evaluation`
- **Type:** Core
- **Description:** Measure quality before and after you ship.
- **Shared with:** genai, aie, mlops
- **Sub-blocks:**
  - `Eval datasets & benchmarks` | **Sub-block ID:** `concept-eval-datasets` | **Status:** Required | **Shared with:** 4 other branches
  - `LLM-as-a-judge` | **Sub-block ID:** `concept-llm-as-judge` | **Status:** Required | **Shared with:** 3 other branches
  - `Hallucinations & grounding` | **Sub-block ID:** `concept-hallucination-grounding` | **Status:** Required | **Shared with:** 3 other branches
  - `Tracing & observability for LLM apps` | **Sub-block ID:** `concept-llm-observability` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Fine-Tuning LLMs
- **Block ID:** `block-llm-fine-tuning`
- **Type:** Optional
- **Description:** Adapt an open model to your task or style.
- **Shared with:** genai, aie
- **Sub-blocks:**
  - `Supervised fine-tuning (SFT)` | **Sub-block ID:** `concept-supervised-fine-tuning` | **Status:** Required | **Shared with:** 2 other branches
  - `LoRA & parameter-efficient fine-tuning` | **Sub-block ID:** `concept-lora-peft` | **Status:** Required | **Shared with:** 2 other branches
  - `RLHF & DPO` | **Sub-block ID:** `concept-rlhf-dpo` | **Status:** Required | **Shared with:** 3 other branches
  - `Dataset curation` | **Sub-block ID:** `concept-dataset-curation` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 5: Going Further

### Parent Block: Multilingual NLP
- **Block ID:** `block-multilingual-nlp`
- **Type:** Optional
- **Description:** NLP beyond English.
- **Sub-blocks:**
  - `Multilingual models & cross-lingual transfer` | **Sub-block ID:** `concept-multilingual-models` | **Status:** Required
  - `Indian-language NLP (scripts, transliteration, code-mixing)` | **Sub-block ID:** `concept-indic-nlp` | **Status:** Required
  - `Speech recognition basics` | **Sub-block ID:** `concept-speech-to-text` | **Status:** Optional

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, cv, genai, aie, rl, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-nlp-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a question-answering system over a document collection in two languages, with retrieval, evaluation and error analysis.

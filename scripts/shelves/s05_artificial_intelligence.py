"""Shelf 5: Artificial Intelligence.

Boundaries:
- Machine Learning = classical ML end to end (shares its core blocks with Data Science).
- Deep Learning = neural networks, training and architectures in depth.
- NLP / Computer Vision = the two big application areas, each from classical methods to transformers.
- Generative AI = how generative models work and how to use and adapt them (less software engineering).
- AI Engineering = building production software on top of foundation models (APIs, RAG, agents, evals).
- Reinforcement Learning = learning from rewards, from bandits to deep RL and RLHF.
- MLOps = running ML and LLM systems in production.
- AI Research = the maths, research practice and frontier topics for doing new work.

Most branches share the same Python, maths, ML and deep-learning blocks, so one learner moving
between them keeps their progress.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import CLI, VCS, VCS_HOST, CONTAINERS, ai_assist
from shelves.s04_data import (PYTHON, STATS, PANDAS, DATAVIZ, MATH_ML, ML_FUNDAMENTALS, SUPERVISED,
                              UNSUPERVISED, FEATURE_ENG, MODEL_EVAL, MODEL_DEPLOY, SQL_ANALYSIS)

# ---------- deep learning core ----------
NN_BASICS = B("neural-network-basics", "Neural Networks", "Core", "How neural networks learn, from a single neuron to a deep network.",
    c("neurons-layers-activations", "Neurons, layers & activations"),
    c("backpropagation", "Backpropagation"),
    c("loss-functions", "Loss functions"),
    c("optimizers", "Optimizers (SGD, Adam)"),
    c("regularization-dl", "Regularization (dropout, weight decay)"),
    c("batch-layer-norm", "Batch & layer normalization"))
DL_FRAMEWORK = B("dl-framework", "Deep Learning Framework", "Choice", "One framework to build and train models in.",
    t("pytorch", "PyTorch", "Recommended"),
    t("tensorflow-keras", "TensorFlow / Keras", "Alternative"),
    t("jax", "JAX", "Optional"),
    c("training-loops", "Training loops & data loaders"),
    c("gpus-training", "Training on GPUs"))
DL_ARCH = B("dl-architectures", "Core Architectures", "Core", "The main families of deep networks and what each is good at.",
    c("cnns", "Convolutional neural networks (CNNs)"),
    c("rnns-lstms", "RNNs & LSTMs"),
    c("attention-transformers", "Attention & transformers"),
    c("embeddings", "Embeddings"),
    c("transfer-learning", "Transfer learning & fine-tuning"))
EXPERIMENT_TRACKING = B("experiment-tracking", "Experiment Tracking", "Core", "Keep every run reproducible and comparable.",
    c("experiment-tracking-concepts", "Tracking runs, parameters & metrics"),
    t("mlflow", "MLflow", "Recommended"),
    t("weights-biases", "Weights & Biases", "Alternative"),
    c("data-model-versioning", "Data & model versioning"),
    t("dvc", "DVC", "Optional"))
GEN_MODELS = B("generative-models", "Generative Models", "Core", "Models that create new images, audio and text.",
    c("autoencoders-vaes", "Autoencoders & VAEs"),
    c("gans", "GANs"),
    c("diffusion-models", "Diffusion models"),
    c("autoregressive-models", "Autoregressive language models"))

# ---------- LLM core ----------
LLM_BASICS = B("llm-fundamentals", "LLM Fundamentals", "Core", "What large language models are and how they produce text.",
    c("how-llms-work", "How LLMs work"),
    c("tokenization", "Tokenization"),
    c("pretraining-alignment", "Pre-training, fine-tuning & alignment"),
    c("context-windows-sampling", "Context windows & sampling (temperature, top-p)"),
    c("model-landscape", "Model landscape (open vs closed models)"),
    t("hugging-face", "Hugging Face"))
PROMPTING = B("prompt-engineering", "Prompt Engineering", "Core", "Get reliable output from a model by how you ask.",
    c("prompting-techniques", "Prompting techniques"),
    c("few-shot-cot", "Few-shot & chain-of-thought prompting"),
    c("system-prompts", "System prompts & roles"),
    c("structured-outputs", "Structured outputs"),
    c("prompt-injection", "Prompt injection risks"))
LLM_APIS = B("llm-apis", "Building with LLM APIs", "Core", "Call foundation models from your own code.",
    t("anthropic-api", "Anthropic API", "Alternative"),
    t("openai-api", "OpenAI API", "Alternative"),
    t("gemini-api", "Gemini API", "Alternative"),
    c("tool-calling", "Tool calling"),
    c("streaming-responses", "Streaming responses"),
    c("open-model-hosting", "Running open models (Ollama, vLLM)", "Optional"))
RAG_SYS = B("rag-systems", "Retrieval-Augmented Generation", "Core", "Ground model answers in your own documents and data.",
    c("rag", "Retrieval-augmented generation (RAG)"),
    c("embeddings", "Embeddings"),
    t("vector-databases", "Vector databases (pgvector)"),
    c("chunking-retrieval", "Chunking & retrieval strategies"),
    c("hybrid-search-reranking", "Hybrid search & re-ranking"))
AGENTS = B("ai-agents", "AI Agents", "Core", "Systems where a model plans, uses tools and acts over many steps.",
    c("agents-mcp", "Agents, MCP & skills"),
    c("tool-calling", "Tool calling"),
    c("mcp-servers", "Building MCP servers"),
    c("agent-orchestration", "Multi-step & multi-agent orchestration"),
    t("agent-sdks", "Agent SDKs (Claude Agent SDK, OpenAI Agents SDK, LangGraph)"),
    c("human-in-the-loop", "Guardrails & human-in-the-loop"))
LLM_EVAL = B("llm-evaluation", "Evaluating LLM Systems", "Core", "Measure quality before and after you ship.",
    c("eval-datasets", "Eval datasets & benchmarks"),
    c("llm-as-judge", "LLM-as-a-judge"),
    c("hallucination-grounding", "Hallucinations & grounding"),
    c("llm-observability", "Tracing & observability for LLM apps"))
FINE_TUNE = B("llm-fine-tuning", "Fine-Tuning LLMs", "Optional", "Adapt an open model to your task or style.",
    c("supervised-fine-tuning", "Supervised fine-tuning (SFT)"),
    c("lora-peft", "LoRA & parameter-efficient fine-tuning"),
    c("rlhf-dpo", "RLHF & DPO"),
    c("dataset-curation", "Dataset curation"))
RESPONSIBLE_AI = B("responsible-ai", "Responsible AI", "Core", "Build AI that is fair, explainable, private and safe.",
    c("bias-fairness", "Bias & fairness"),
    c("explainability", "Explainability (SHAP, LIME)"),
    c("ai-privacy", "Privacy & data protection in AI"),
    c("ai-regulation", "AI regulation (EU AI Act, India's AI guidelines)"),
    c("ai-safety-basics", "AI safety & alignment basics"))

BRANCHES = []

# ---------- 1. Machine Learning ----------
BRANCHES.append(dict(slug="machine-learning", name="Machine Learning", prefix="ml",
  notes=[
    "Python, maths and statistics come before any model, so algorithms are understood rather than copied.",
    "Data wrangling and visualization come next: real ML work is mostly preparing data.",
    "Classical ML (regression, trees, boosting, clustering) comes before deep learning; it still wins on most tabular problems.",
    "Feature engineering and evaluation are their own blocks because they decide whether a model can be trusted.",
    "The ML core blocks are shared with Data Science, and neural networks are shared with Deep Learning."],
  stages=[
    ("Foundations", [PYTHON, MATH_ML, STATS, CLI, VCS]),
    ("Working with Data", [PANDAS, DATAVIZ]),
    ("Classical Machine Learning", [
        ML_FUNDAMENTALS, SUPERVISED, UNSUPERVISED,
        CP("ml-beginner-projects", "Beginner Project Ideas",
           "Train and compare three models on a tabular dataset (e.g. Titanic or house prices) with scikit-learn, and explain the winner.")]),
    ("Making Models Good", [
        FEATURE_ENG, MODEL_EVAL,
        B("ml-applications", "ML Applications", "Core", "Common problem types beyond plain classification.",
          c("recommender-systems", "Recommender systems"),
          c("time-series-forecasting", "Time series forecasting"),
          c("ranking-search", "Ranking & search", "Optional")),
        CP("ml-intermediate-projects", "Intermediate Project Ideas",
           "Build a recommender or forecasting system with a proper validation strategy and an error analysis.")]),
    ("Deep Learning & Production", [
        NN_BASICS, DL_FRAMEWORK, MODEL_DEPLOY,
        B("ml-mlops-link", "Running ML in Production", "Optional", "Taught in full in the MLOps branch.",
          L("experiment-tracking", "Experiment Tracking"),
          L("ml-monitoring", "Model Monitoring"))]),
    ("Responsible & AI-Assisted Work", [
        RESPONSIBLE_AI, ai_assist(),
        CP("ml-advanced-projects", "Advanced Project Ideas",
           "Ship an ML service end to end: data pipeline, tuned model, API, monitoring for drift, and a fairness check.")]),
  ]))

# ---------- 2. Deep Learning ----------
BRANCHES.append(dict(slug="deep-learning", name="Deep Learning", prefix="dl",
  notes=[
    "Python, linear algebra and calculus come first; backpropagation is the chain rule, and it should feel that way.",
    "ML fundamentals (splits, overfitting, metrics) come before neural networks because every deep learning mistake is first an ML mistake.",
    "One framework is learned well (PyTorch recommended) before the architecture tour.",
    "Training craft (tracking, tuning, debugging) is its own stage, since it is where most real time goes.",
    "Generative models and scale come last; they build on everything before."],
  stages=[
    ("Foundations", [PYTHON, MATH_ML, ML_FUNDAMENTALS, MODEL_EVAL]),
    ("Neural Networks", [
        NN_BASICS, DL_FRAMEWORK,
        CP("dl-beginner-projects", "Beginner Project Ideas",
           "Build a small neural network from scratch in NumPy, then the same model in PyTorch, and train both on MNIST.")]),
    ("Architectures", [
        DL_ARCH,
        B("dl-sequence-attention", "Sequences & Attention in Depth", "Core", "How modern sequence models handle long context.",
          c("positional-encoding", "Positional encodings"),
          c("self-attention-math", "Self-attention, step by step"),
          c("encoder-decoder", "Encoder, decoder & encoder-decoder models"))]),
    ("Training in Practice", [
        EXPERIMENT_TRACKING,
        B("training-craft", "Training Craft", "Core", "Make training stable, fast and reproducible.",
          c("hyperparameter-tuning", "Hyperparameter tuning"),
          c("learning-rate-schedules", "Learning-rate schedules"),
          c("debugging-training", "Debugging training (loss curves, gradients)"),
          c("mixed-precision", "Mixed precision training"),
          c("data-augmentation", "Data augmentation")),
        CP("dl-intermediate-projects", "Intermediate Project Ideas",
           "Fine-tune a pretrained CNN or transformer on your own dataset, track experiments and beat a baseline you set.")]),
    ("Generative Models & Scale", [
        GEN_MODELS,
        B("dl-at-scale", "Deep Learning at Scale", "Core", "Train bigger models and run them cheaply.",
          c("distributed-training", "Distributed & multi-GPU training"),
          c("quantization", "Quantization"),
          c("model-compression", "Pruning & distillation"),
          t("onnx", "ONNX", "Optional"))]),
    ("Responsible AI", [
        RESPONSIBLE_AI,
        CP("dl-advanced-projects", "Advanced Project Ideas",
           "Reproduce a well-known paper's result (e.g. a ViT or small GPT), then improve one part and measure the effect.")]),
  ]))

# ---------- 3. NLP ----------
BRANCHES.append(dict(slug="natural-language-processing", name="Natural Language Processing", prefix="nlp",
  notes=[
    "Text processing and classical NLP come before neural models: tokenization, TF-IDF and regex still solve many real problems cheaply.",
    "ML and neural network basics are shared blocks with the ML and Deep Learning branches.",
    "Transformers are the centre of modern NLP, so encoder models and sequence-to-sequence tasks get their own stage.",
    "LLMs and prompting come after transformers, so they are understood as transformers, not magic.",
    "Multilingual NLP is called out on purpose, including Indian languages, which most English-first courses skip."],
  stages=[
    ("Foundations", [PYTHON, STATS, ML_FUNDAMENTALS, MODEL_EVAL]),
    ("Working with Text", [
        B("text-processing", "Text Processing", "Core", "Turn raw text into something a program can use.",
          c("text-preprocessing", "Text cleaning & normalization"),
          c("tokenization", "Tokenization"),
          c("regular-expressions", "Regular expressions"),
          t("spacy-nltk", "spaCy / NLTK")),
        B("classical-nlp", "Classical NLP", "Core", "Methods that work without deep learning.",
          c("bag-of-words-tfidf", "Bag of words & TF-IDF"),
          c("word-embeddings", "Word embeddings (word2vec, GloVe)"),
          c("text-classification", "Text classification"),
          c("ner-pos", "Named-entity recognition & POS tagging"),
          c("sentiment-analysis", "Sentiment analysis")),
        CP("nlp-beginner-projects", "Beginner Project Ideas",
           "Build a spam or sentiment classifier with TF-IDF and logistic regression, and analyse the errors it makes.")]),
    ("Neural NLP", [
        NN_BASICS, DL_FRAMEWORK, DL_ARCH,
        B("transformer-nlp", "Transformers for NLP", "Core", "Use pretrained transformers for real language tasks.",
          t("hugging-face", "Hugging Face"),
          c("encoder-models", "Encoder models (BERT family)"),
          c("seq2seq", "Sequence-to-sequence & translation"),
          c("summarization-qa", "Summarization & question answering"),
          c("nlp-metrics", "NLP metrics (BLEU, ROUGE, perplexity)")),
        CP("nlp-intermediate-projects", "Intermediate Project Ideas",
           "Fine-tune a BERT-style model for classification or NER in a language you speak, and compare it to your classical baseline.")]),
    ("LLMs", [LLM_BASICS, PROMPTING, RAG_SYS, LLM_EVAL, FINE_TUNE]),
    ("Going Further", [
        B("multilingual-nlp", "Multilingual NLP", "Optional", "NLP beyond English.",
          c("multilingual-models", "Multilingual models & cross-lingual transfer"),
          c("indic-nlp", "Indian-language NLP (scripts, transliteration, code-mixing)"),
          c("speech-to-text", "Speech recognition basics", "Optional")),
        RESPONSIBLE_AI,
        CP("nlp-advanced-projects", "Advanced Project Ideas",
           "Build a question-answering system over a document collection in two languages, with retrieval, evaluation and error analysis.")]),
  ]))

# ---------- 4. Computer Vision ----------
BRANCHES.append(dict(slug="computer-vision", name="Computer Vision", prefix="cv",
  notes=[
    "Classical image processing with OpenCV comes first: filters, edges and color spaces explain what CNNs later learn.",
    "ML and deep learning basics are shared blocks with the ML and Deep Learning branches.",
    "Tasks (classification, detection, segmentation) form their own stage because each has its own models, data and metrics.",
    "Vision transformers and vision-language models come after CNNs, since they are now standard but build on the same ideas.",
    "Deployment to edge devices is core: much vision runs on cameras and phones, not servers."],
  stages=[
    ("Foundations", [PYTHON, MATH_ML, ML_FUNDAMENTALS]),
    ("Classical Computer Vision", [
        B("image-processing", "Image Processing", "Core", "How images are represented and transformed.",
          c("images-as-arrays", "Images as arrays & color spaces"),
          c("filters-convolutions", "Filters, convolutions & edge detection"),
          c("geometric-transforms", "Geometric transforms"),
          c("feature-detection", "Feature detection & matching"),
          t("opencv", "OpenCV")),
        CP("cv-beginner-projects", "Beginner Project Ideas",
           "Build a document scanner with OpenCV: detect the page edges, fix perspective and clean up the image.")]),
    ("Deep Learning for Vision", [
        NN_BASICS, DL_FRAMEWORK, DL_ARCH,
        B("cv-tasks", "Vision Tasks", "Core", "The standard problems and the models that solve them.",
          c("image-classification", "Image classification"),
          c("object-detection", "Object detection (YOLO family, DETR)"),
          c("segmentation", "Image segmentation"),
          c("ocr", "OCR"),
          c("pose-tracking", "Pose estimation & tracking", "Optional"),
          c("data-augmentation", "Data augmentation")),
        CP("cv-intermediate-projects", "Intermediate Project Ideas",
           "Train an object detector on a custom dataset you label yourself, and report precision and recall per class.")]),
    ("Modern Vision", [
        B("modern-vision", "Vision Transformers & Multimodal Models", "Core", "Today's strongest vision models.",
          c("vision-transformers", "Vision transformers"),
          c("vision-language-models", "Vision-language models (CLIP and successors)"),
          c("foundation-segmentation", "Promptable segmentation (SAM)"),
          c("diffusion-models", "Diffusion models", "Optional")),
        B("video-3d-vision", "Video & 3D Vision", "Optional", "Vision beyond single images.",
          c("video-analytics", "Video understanding & tracking"),
          c("3d-vision-depth", "3D vision & depth estimation"),
          c("point-clouds", "Point clouds"))]),
    ("Deployment", [
        B("cv-deployment", "Deploying Vision Models", "Core", "Run models fast on servers, phones and cameras.",
          c("edge-deployment", "Edge deployment (ONNX, TensorRT, mobile)"),
          t("onnx", "ONNX"),
          c("quantization", "Quantization"),
          c("real-time-inference", "Real-time inference")),
        RESPONSIBLE_AI,
        CP("cv-advanced-projects", "Advanced Project Ideas",
           "Deploy a real-time detection app on a phone or Raspberry Pi, measuring speed and accuracy after quantization.")]),
  ]))

# ---------- 5. Generative AI ----------
BRANCHES.append(dict(slug="generative-ai", name="Generative AI", prefix="genai",
  notes=[
    "The branch starts with how generative models work, so tools are used with an accurate picture of their strengths and failure modes.",
    "Prompting and multimodal generation come before building, because many useful results need no code.",
    "Building with APIs, RAG and agents uses the same blocks as AI Engineering, which goes further into production software.",
    "Evaluation and responsible AI are core: generative output is non-deterministic and can be wrong, biased or unsafe.",
    "Fine-tuning is optional; most problems are solved with prompting and retrieval first."],
  stages=[
    ("How Generative AI Works", [
        B("genai-foundations", "Generative AI Foundations", "Core", "What generative AI is and where it fits.",
          c("what-is-genai", "What generative AI is"),
          c("genai-capabilities-limits", "Capabilities & limits"),
          c("genai-use-cases", "Finding good use cases")),
        LLM_BASICS, GEN_MODELS]),
    ("Using Generative AI", [
        PROMPTING,
        B("multimodal-generation", "Images, Audio & Video", "Core", "Generate and edit media beyond text.",
          c("image-generation", "Image generation & editing"),
          c("speech-audio-generation", "Speech & audio generation"),
          c("video-generation", "Video generation"),
          c("multimodal-input", "Multimodal input (images & documents to text)")),
        B("genai-tools", "Generative AI Tools", "Core", "The everyday tools and how to choose between them.",
          t("chat-assistants", "Chat assistants (Claude, ChatGPT, Gemini)"),
          t("image-tools", "Image tools (Midjourney, Stable Diffusion, Firefly)"),
          c("ai-workflows", "Building repeatable AI workflows")),
        CP("genai-beginner-projects", "Beginner Project Ideas",
           "Build a prompt library for a real task (e.g. study notes in Hindi and English), with tested prompts and examples of failures.")]),
    ("Building with Generative AI", [
        PYTHON, LLM_APIS, RAG_SYS, AGENTS,
        CP("genai-intermediate-projects", "Intermediate Project Ideas",
           "Build a chat app over your own documents using an LLM API and RAG, with source citations.")]),
    ("Quality, Safety & Customisation", [
        LLM_EVAL, RESPONSIBLE_AI,
        B("genai-ip-ethics", "Copyright, Ethics & Disclosure", "Core", "Use generated content responsibly.",
          c("copyright-genai", "Copyright & licensing of generated content"),
          c("deepfakes-misuse", "Deepfakes & misuse"),
          c("ai-disclosure", "Disclosure & watermarking")),
        FINE_TUNE,
        CP("genai-advanced-projects", "Advanced Project Ideas",
           "Build a multimodal assistant (text plus images or speech) with an evaluation set, safety checks and a usage write-up.")]),
  ]))

# ---------- 6. AI Engineering ----------
BRANCHES.append(dict(slug="ai-engineering", name="AI Engineering", prefix="aie",
  notes=[
    "Software foundations (Python, Git, APIs, containers) come first: AI engineering is software engineering where one component is a model.",
    "How LLMs work and prompting come before APIs, so failures can be reasoned about instead of patched.",
    "RAG comes before agents; most products need good retrieval long before they need autonomy.",
    "Evaluation is a full stage right after building, because without evals you cannot tell if a change made things better.",
    "Production concerns (cost, latency, caching, guardrails, observability) close the path; they decide whether a demo becomes a product."],
  stages=[
    ("Software Foundations", [
        PYTHON, CLI, VCS, VCS_HOST,
        B("aie-backend-basics", "Backend Basics for AI Apps", "Core", "Enough backend to put a model behind a real product.",
          c("rest", "REST"),
          t("fastapi", "FastAPI"),
          L("containers", "Containers"),
          L("typescript", "TypeScript", "Optional")),
        ai_assist()]),
    ("Working with Models", [
        LLM_BASICS, PROMPTING, LLM_APIS,
        CP("aie-beginner-projects", "Beginner Project Ideas",
           "Build a command-line or web tool that uses an LLM API with structured outputs and tool calling for a real task.")]),
    ("Retrieval & Agents", [
        RAG_SYS, AGENTS,
        CP("aie-intermediate-projects", "Intermediate Project Ideas",
           "Build a RAG app over real documents, then add an agent that can take one action through an MCP server.")]),
    ("Evaluation", [LLM_EVAL]),
    ("Production AI Systems", [
        B("llm-production", "LLM Apps in Production", "Core", "Make AI features fast, affordable and safe.",
          c("llm-caching", "Prompt & response caching"),
          c("cost-latency-optimization", "Cost & latency optimization"),
          c("model-routing-fallbacks", "Model routing & fallbacks"),
          c("guardrails", "Guardrails & content filtering"),
          c("prompt-versioning", "Prompt versioning")),
        B("ai-ux", "AI Product UX", "Core", "Design interfaces that set the right expectations.",
          c("streaming-ui", "Streaming responses in the UI"),
          t("vercel-ai-sdk", "Vercel AI SDK", "Optional"),
          c("designing-ai-experiences", "Designing AI experiences (uncertainty, feedback, undo)")),
        RESPONSIBLE_AI, FINE_TUNE,
        CP("aie-advanced-projects", "Advanced Project Ideas",
           "Ship an AI feature to real users with an eval suite in CI, tracing, cost tracking, guardrails and a fallback model.")]),
  ]))

# ---------- 7. Reinforcement Learning ----------
BRANCHES.append(dict(slug="reinforcement-learning", name="Reinforcement Learning", prefix="rl",
  notes=[
    "Probability and linear algebra come first; RL is built on expectations and Markov processes.",
    "Bandits and tabular methods come before deep RL, so value functions and policies are clear before neural networks hide them.",
    "Neural network basics are the shared block with Deep Learning.",
    "Tools and custom environments are core: most RL difficulty is in the environment and the reward, not the algorithm.",
    "RLHF is included because it is how today's language models are aligned."],
  stages=[
    ("Foundations", [PYTHON, MATH_ML]),
    ("RL Fundamentals", [
        B("rl-foundations", "RL Foundations", "Core", "The framework: agents, environments and rewards.",
          c("mdps", "Markov decision processes"),
          c("rewards-returns", "Rewards, returns & discounting"),
          c("bellman-equations", "Bellman equations"),
          c("exploration-exploitation", "Exploration vs exploitation (bandits)")),
        B("tabular-rl", "Tabular Methods", "Core", "Exact solutions for small problems.",
          c("policy-value-iteration", "Policy & value iteration"),
          c("monte-carlo-td", "Monte Carlo & temporal-difference learning"),
          c("q-learning-sarsa", "Q-learning & SARSA")),
        CP("rl-beginner-projects", "Beginner Project Ideas",
           "Implement Q-learning from scratch for a grid world or FrozenLake, and plot how learning changes with exploration rate.")]),
    ("Deep Reinforcement Learning", [
        NN_BASICS, DL_FRAMEWORK,
        B("deep-rl", "Deep RL Algorithms", "Core", "Combine RL with neural networks for large problems.",
          c("dqn", "Deep Q-networks (DQN)"),
          c("policy-gradients", "Policy gradients & REINFORCE"),
          c("actor-critic-ppo", "Actor-critic methods & PPO"),
          c("sac-td3", "SAC & TD3", "Optional")),
        B("rl-tools", "RL Tools & Environments", "Core", "Where agents are trained and tested.",
          t("gymnasium", "Gymnasium"),
          t("stable-baselines3", "Stable-Baselines3"),
          c("custom-environments", "Building custom environments"),
          c("reward-design", "Reward design & reward hacking")),
        CP("rl-intermediate-projects", "Intermediate Project Ideas",
           "Train a PPO agent on a continuous-control task, then build your own environment and get an agent to solve it.")]),
    ("Applications", [
        B("rl-applications", "RL in the Real World", "Core", "Where RL is used today.",
          c("rlhf-dpo", "RLHF & DPO"),
          c("game-playing-agents", "Game-playing agents"),
          c("sim-to-real", "Robotics & sim-to-real"),
          c("multi-agent-rl", "Multi-agent RL", "Optional"),
          c("offline-rl", "Offline RL", "Optional")),
        RESPONSIBLE_AI,
        CP("rl-advanced-projects", "Advanced Project Ideas",
           "Reproduce a published RL result, or train an agent in a simulator and test how well it transfers to a changed environment.")]),
  ]))

# ---------- 8. MLOps ----------
BRANCHES.append(dict(slug="mlops", name="MLOps", prefix="mlops",
  notes=[
    "Software and ops foundations (Linux, Git, containers) come first; MLOps is DevOps applied to models and data.",
    "ML basics are linked rather than repeated, so you know what a model and an evaluation are before automating them.",
    "Tracking and versioning come before pipelines: you cannot automate what you cannot reproduce.",
    "Serving and monitoring are separate blocks because a model that is deployed but unwatched silently degrades.",
    "LLMOps is part of the path, since many production ML systems now include foundation models."],
  stages=[
    ("Foundations", [
        PYTHON, CLI, VCS, VCS_HOST, CONTAINERS,
        B("mlops-ml-prereqs", "ML You Need for MLOps", "Core", "Taught in full in the Machine Learning branch.",
          L("ml-fundamentals", "Machine Learning Fundamentals"),
          L("model-evaluation", "Model Evaluation"))]),
    ("Reproducible ML", [
        EXPERIMENT_TRACKING,
        B("ml-pipelines", "ML Pipelines", "Core", "Turn notebooks into repeatable training pipelines.",
          c("training-pipelines", "Training pipeline design"),
          c("feature-stores", "Feature stores"),
          t("kubeflow", "Kubeflow Pipelines", "Alternative"),
          t("airflow", "Apache Airflow", "Alternative"),
          t("zenml-metaflow", "ZenML / Metaflow", "Optional")),
        CP("mlops-beginner-projects", "Beginner Project Ideas",
           "Turn a notebook model into a versioned training pipeline with tracked experiments that anyone can rerun.")]),
    ("Deployment", [
        B("model-serving", "Model Serving", "Core", "Make predictions available to applications.",
          c("batch-vs-online", "Batch vs online inference"),
          c("model-as-api", "Serving a model as an API"),
          t("bentoml-ray-serve", "BentoML / Ray Serve"),
          c("model-registry", "Model registry"),
          c("deployment-strategies-ml", "Shadow, canary & A/B model deployments")),
        B("ml-ci-cd", "CI/CD for ML", "Core", "Test and release models and pipelines automatically.",
          c("ci-cd-basics", "CI/CD basics"),
          t("github-actions", "GitHub Actions"),
          c("ml-testing", "Testing ML code, data & models"),
          c("continuous-training", "Continuous training")),
        B("ml-infrastructure", "ML Infrastructure", "Core", "Run training and serving on shared infrastructure.",
          t("kubernetes", "Kubernetes"),
          c("gpu-scheduling", "GPU scheduling & cost"),
          t("cloud-ml-platforms", "Cloud ML platforms (SageMaker, Vertex AI, Azure ML)"))]),
    ("Monitoring", [
        B("ml-monitoring", "Model Monitoring", "Core", "Notice when a model stops working in the real world.",
          c("model-drift", "Data & concept drift"),
          c("data-quality-tests", "Data quality tests"),
          c("metrics", "Metrics"),
          c("retraining-triggers", "Retraining triggers")),
        CP("mlops-intermediate-projects", "Intermediate Project Ideas",
           "Deploy a model behind an API on Kubernetes with CI/CD, a model registry and drift monitoring that triggers retraining.")]),
    ("LLMOps & Governance", [
        B("llmops", "LLMOps", "Core", "Operate applications built on foundation models.",
          c("llm-observability", "Tracing & observability for LLM apps"),
          c("prompt-versioning", "Prompt versioning"),
          c("serving-llms", "Serving open LLMs (vLLM, TGI)"),
          c("quantization", "Quantization")),
        LLM_EVAL, RESPONSIBLE_AI,
        B("model-governance", "Model Governance", "Core", "Keep a record of what was deployed, why and with what data.",
          c("model-cards", "Model cards & documentation"),
          c("audit-trails-ml", "Audit trails & approvals")),
        CP("mlops-advanced-projects", "Advanced Project Ideas",
           "Run a production LLM or ML platform: automated evals in CI, tracing, cost dashboards, canary releases and documented governance.")]),
  ]))

# ---------- 9. AI Research ----------
BRANCHES.append(dict(slug="ai-research", name="AI Research", prefix="air",
  notes=[
    "Maths goes deeper here than anywhere else on the shelf: probability, information theory and optimization are the language of papers.",
    "The deep learning core is shared with the Deep Learning branch, so research starts from strong engineering.",
    "Reading and reproducing papers comes before original work; reproduction is how researchers learn what actually matters.",
    "Writing, reviewing and releasing work is a full stage, because research that is not communicated does not count.",
    "Frontier topics are optional and will change; the skills above them do not."],
  stages=[
    ("Mathematical Foundations", [
        MATH_ML,
        B("research-math", "Advanced Mathematics", "Core", "The maths that research papers assume.",
          c("probability-theory", "Probability theory"),
          c("information-theory", "Information theory"),
          c("convex-optimization", "Convex & non-convex optimization"),
          c("matrix-calculus", "Matrix calculus")),
        PYTHON]),
    ("Deep Learning Core", [NN_BASICS, DL_FRAMEWORK, DL_ARCH, EXPERIMENT_TRACKING]),
    ("Research Practice", [
        B("research-skills", "Research Skills", "Core", "How research questions are asked and answered.",
          c("reading-papers", "Reading research papers"),
          c("reproducing-papers", "Reproducing published results"),
          c("research-experiment-design", "Designing rigorous experiments"),
          c("ablations-baselines", "Ablations & strong baselines"),
          t("arxiv", "arXiv & paper trackers")),
        CP("air-beginner-projects", "Beginner Project Ideas",
           "Reproduce the main result of a recent paper from scratch and write up where your numbers differ and why.")]),
    ("Compute & Scale", [
        B("research-compute", "Research at Scale", "Core", "Run large experiments efficiently.",
          c("distributed-training", "Distributed & multi-GPU training"),
          t("jax", "JAX"),
          c("scaling-laws", "Scaling laws"),
          c("compute-budgeting", "Planning experiments on a compute budget"))]),
    ("Publishing", [
        B("research-communication", "Writing & Publishing", "Core", "Share results so others can build on them.",
          t("latex", "LaTeX"),
          c("paper-writing", "Writing papers"),
          c("peer-review", "Peer review & conferences (NeurIPS, ICML, ICLR)"),
          c("open-research", "Releasing code, models & data")),
        CP("air-intermediate-projects", "Intermediate Project Ideas",
           "Write a workshop-style paper on a small original idea, with ablations, released code and feedback from a reviewer.")]),
    ("Frontiers", [
        B("research-frontiers", "Frontier Topics", "Optional", "Active research areas to explore.",
          c("interpretability", "Mechanistic interpretability"),
          c("ai-safety-basics", "AI safety & alignment basics"),
          c("efficient-architectures", "Efficient architectures (MoE, state-space models)"),
          c("multimodal-research", "Multimodal models"),
          c("reasoning-models", "Reasoning & test-time compute")),
        RESPONSIBLE_AI,
        CP("air-advanced-projects", "Advanced Project Ideas",
           "Submit a paper to a workshop or conference, or contribute a significant result to an open research project.")]),
  ]))

SHELF = dict(number=5, dir="05-artificial-intelligence", name="Artificial Intelligence", branches=BRANCHES)

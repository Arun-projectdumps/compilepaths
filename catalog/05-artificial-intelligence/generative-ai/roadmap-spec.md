# Generative AI Roadmap

*Shelf 5: Artificial Intelligence · branch `generative-ai` · prefix `genai`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The branch starts with how generative models work, so tools are used with an accurate picture of their strengths and failure modes.
- Prompting and multimodal generation come before building, because many useful results need no code.
- Building with APIs, RAG and agents uses the same blocks as AI Engineering, which goes further into production software.
- Evaluation and responsible AI are core: generative output is non-deterministic and can be wrong, biased or unsafe.
- Fine-tuning is optional; most problems are solved with prompting and retrieval first.

---

## Stage 1: How Generative AI Works

### Parent Block: Generative AI Foundations
- **Block ID:** `block-genai-foundations`
- **Type:** Core
- **Description:** What generative AI is and where it fits.
- **Sub-blocks:**
  - `What generative AI is` | **Sub-block ID:** `concept-what-is-genai` | **Status:** Required
  - `Capabilities & limits` | **Sub-block ID:** `concept-genai-capabilities-limits` | **Status:** Required
  - `Finding good use cases` | **Sub-block ID:** `concept-genai-use-cases` | **Status:** Required

### Parent Block: LLM Fundamentals
- **Block ID:** `block-llm-fundamentals`
- **Type:** Core
- **Description:** What large language models are and how they produce text.
- **Shared with:** nlp, aie
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Tokenization` | **Sub-block ID:** `concept-tokenization` | **Status:** Required | **Shared with:** 2 other branches
  - `Pre-training, fine-tuning & alignment` | **Sub-block ID:** `concept-pretraining-alignment` | **Status:** Required | **Shared with:** 2 other branches
  - `Context windows & sampling (temperature, top-p)` | **Sub-block ID:** `concept-context-windows-sampling` | **Status:** Required | **Shared with:** 2 other branches
  - `Model landscape (open vs closed models)` | **Sub-block ID:** `concept-model-landscape` | **Status:** Required | **Shared with:** 2 other branches
  - `Hugging Face` | **Sub-block ID:** `tool-hugging-face` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Generative Models
- **Block ID:** `block-generative-models`
- **Type:** Core
- **Description:** Models that create new images, audio and text.
- **Shared with:** dl
- **Sub-blocks:**
  - `Autoencoders & VAEs` | **Sub-block ID:** `concept-autoencoders-vaes` | **Status:** Required | **Shared with:** 1 other branch
  - `GANs` | **Sub-block ID:** `concept-gans` | **Status:** Required | **Shared with:** 1 other branch
  - `Diffusion models` | **Sub-block ID:** `concept-diffusion-models` | **Status:** Required | **Shared with:** 2 other branches
  - `Autoregressive language models` | **Sub-block ID:** `concept-autoregressive-models` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Using Generative AI

### Parent Block: Prompt Engineering
- **Block ID:** `block-prompt-engineering`
- **Type:** Core
- **Description:** Get reliable output from a model by how you ask.
- **Shared with:** nlp, aie
- **Sub-blocks:**
  - `Prompting techniques` | **Sub-block ID:** `concept-prompting-techniques` | **Status:** Required | **Shared with:** 2 other branches
  - `Few-shot & chain-of-thought prompting` | **Sub-block ID:** `concept-few-shot-cot` | **Status:** Required | **Shared with:** 2 other branches
  - `System prompts & roles` | **Sub-block ID:** `concept-system-prompts` | **Status:** Required | **Shared with:** 2 other branches
  - `Structured outputs` | **Sub-block ID:** `concept-structured-outputs` | **Status:** Required | **Shared with:** 5 other branches
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Images, Audio & Video
- **Block ID:** `block-multimodal-generation`
- **Type:** Core
- **Description:** Generate and edit media beyond text.
- **Sub-blocks:**
  - `Image generation & editing` | **Sub-block ID:** `concept-image-generation` | **Status:** Required
  - `Speech & audio generation` | **Sub-block ID:** `concept-speech-audio-generation` | **Status:** Required
  - `Video generation` | **Sub-block ID:** `concept-video-generation` | **Status:** Required
  - `Multimodal input (images & documents to text)` | **Sub-block ID:** `concept-multimodal-input` | **Status:** Required

### Parent Block: Generative AI Tools
- **Block ID:** `block-genai-tools`
- **Type:** Core
- **Description:** The everyday tools and how to choose between them.
- **Sub-blocks:**
  - `Chat assistants (Claude, ChatGPT, Gemini)` | **Sub-block ID:** `tool-chat-assistants` | **Status:** Required
  - `Image tools (Midjourney, Stable Diffusion, Firefly)` | **Sub-block ID:** `tool-image-tools` | **Status:** Required
  - `Building repeatable AI workflows` | **Sub-block ID:** `concept-ai-workflows` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-genai-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a prompt library for a real task (e.g. study notes in Hindi and English), with tested prompts and examples of failures.

---

## Stage 3: Building with Generative AI

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Building with LLM APIs
- **Block ID:** `block-llm-apis`
- **Type:** Core
- **Description:** Call foundation models from your own code.
- **Shared with:** aie
- **Sub-blocks:**
  - `Anthropic API` | **Sub-block ID:** `tool-anthropic-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `OpenAI API` | **Sub-block ID:** `tool-openai-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Gemini API` | **Sub-block ID:** `tool-gemini-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Tool calling` | **Sub-block ID:** `concept-tool-calling` | **Status:** Required | **Shared with:** 3 other branches
  - `Streaming responses` | **Sub-block ID:** `concept-streaming-responses` | **Status:** Required | **Shared with:** 1 other branch
  - `Running open models (Ollama, vLLM)` | **Sub-block ID:** `concept-open-model-hosting` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Retrieval-Augmented Generation
- **Block ID:** `block-rag-systems`
- **Type:** Core
- **Description:** Ground model answers in your own documents and data.
- **Shared with:** nlp, aie
- **Sub-blocks:**
  - `Retrieval-augmented generation (RAG)` | **Sub-block ID:** `concept-rag` | **Status:** Required | **Shared with:** 5 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Vector databases (pgvector)` | **Sub-block ID:** `tool-vector-databases` | **Status:** Required | **Shared with:** 4 other branches
  - `Chunking & retrieval strategies` | **Sub-block ID:** `concept-chunking-retrieval` | **Status:** Required | **Shared with:** 2 other branches
  - `Hybrid search & re-ranking` | **Sub-block ID:** `concept-hybrid-search-reranking` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: AI Agents
- **Block ID:** `block-ai-agents`
- **Type:** Core
- **Description:** Systems where a model plans, uses tools and acts over many steps.
- **Shared with:** aie
- **Sub-blocks:**
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Tool calling` | **Sub-block ID:** `concept-tool-calling` | **Status:** Required | **Shared with:** 3 other branches
  - `Building MCP servers` | **Sub-block ID:** `concept-mcp-servers` | **Status:** Required | **Shared with:** 2 other branches
  - `Multi-step & multi-agent orchestration` | **Sub-block ID:** `concept-agent-orchestration` | **Status:** Required | **Shared with:** 1 other branch
  - `Agent SDKs (Claude Agent SDK, OpenAI Agents SDK, LangGraph)` | **Sub-block ID:** `tool-agent-sdks` | **Status:** Required | **Shared with:** 1 other branch
  - `Guardrails & human-in-the-loop` | **Sub-block ID:** `concept-human-in-the-loop` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-genai-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a chat app over your own documents using an LLM API and RAG, with source citations.

---

## Stage 4: Quality, Safety & Customisation

### Parent Block: Evaluating LLM Systems
- **Block ID:** `block-llm-evaluation`
- **Type:** Core
- **Description:** Measure quality before and after you ship.
- **Shared with:** nlp, aie, mlops
- **Sub-blocks:**
  - `Eval datasets & benchmarks` | **Sub-block ID:** `concept-eval-datasets` | **Status:** Required | **Shared with:** 4 other branches
  - `LLM-as-a-judge` | **Sub-block ID:** `concept-llm-as-judge` | **Status:** Required | **Shared with:** 3 other branches
  - `Hallucinations & grounding` | **Sub-block ID:** `concept-hallucination-grounding` | **Status:** Required | **Shared with:** 3 other branches
  - `Tracing & observability for LLM apps` | **Sub-block ID:** `concept-llm-observability` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, nlp, cv, aie, rl, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Copyright, Ethics & Disclosure
- **Block ID:** `block-genai-ip-ethics`
- **Type:** Core
- **Description:** Use generated content responsibly.
- **Sub-blocks:**
  - `Copyright & licensing of generated content` | **Sub-block ID:** `concept-copyright-genai` | **Status:** Required
  - `Deepfakes & misuse` | **Sub-block ID:** `concept-deepfakes-misuse` | **Status:** Required
  - `Disclosure & watermarking` | **Sub-block ID:** `concept-ai-disclosure` | **Status:** Required

### Parent Block: Fine-Tuning LLMs
- **Block ID:** `block-llm-fine-tuning`
- **Type:** Optional
- **Description:** Adapt an open model to your task or style.
- **Shared with:** nlp, aie
- **Sub-blocks:**
  - `Supervised fine-tuning (SFT)` | **Sub-block ID:** `concept-supervised-fine-tuning` | **Status:** Required | **Shared with:** 2 other branches
  - `LoRA & parameter-efficient fine-tuning` | **Sub-block ID:** `concept-lora-peft` | **Status:** Required | **Shared with:** 2 other branches
  - `RLHF & DPO` | **Sub-block ID:** `concept-rlhf-dpo` | **Status:** Required | **Shared with:** 3 other branches
  - `Dataset curation` | **Sub-block ID:** `concept-dataset-curation` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-genai-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a multimodal assistant (text plus images or speech) with an evaluation set, safety checks and a usage write-up.

# AI Engineering Roadmap

*Shelf 5: Artificial Intelligence · branch `ai-engineering` · prefix `aie`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Software foundations (Python, Git, APIs, containers) come first: AI engineering is software engineering where one component is a model.
- How LLMs work and prompting come before APIs, so failures can be reasoned about instead of patched.
- RAG comes before agents; most products need good retrieval long before they need autonomy.
- Evaluation is a full stage right after building, because without evals you cannot tell if a change made things better.
- Production concerns (cost, latency, caching, guardrails, observability) close the path; they decide whether a demo becomes a product.

---

## Stage 1: Software Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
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
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Backend Basics for AI Apps
- **Block ID:** `block-aie-backend-basics`
- **Type:** Core
- **Description:** Enough backend to put a model behind a real product.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `FastAPI` | **Sub-block ID:** `tool-fastapi` | **Status:** Required | **Shared with:** 3 other branches
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches
  - `TypeScript` | **Sub-block ID:** `block-typescript` | **Status:** Optional | **Linked block** | **Shared with:** 5 other branches

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, desktop, sdet, ml, devops, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

---

## Stage 2: Working with Models

### Parent Block: LLM Fundamentals
- **Block ID:** `block-llm-fundamentals`
- **Type:** Core
- **Description:** What large language models are and how they produce text.
- **Shared with:** nlp, genai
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
- **Shared with:** nlp, genai
- **Sub-blocks:**
  - `Prompting techniques` | **Sub-block ID:** `concept-prompting-techniques` | **Status:** Required | **Shared with:** 2 other branches
  - `Few-shot & chain-of-thought prompting` | **Sub-block ID:** `concept-few-shot-cot` | **Status:** Required | **Shared with:** 2 other branches
  - `System prompts & roles` | **Sub-block ID:** `concept-system-prompts` | **Status:** Required | **Shared with:** 2 other branches
  - `Structured outputs` | **Sub-block ID:** `concept-structured-outputs` | **Status:** Required | **Shared with:** 5 other branches
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Building with LLM APIs
- **Block ID:** `block-llm-apis`
- **Type:** Core
- **Description:** Call foundation models from your own code.
- **Shared with:** genai
- **Sub-blocks:**
  - `Anthropic API` | **Sub-block ID:** `tool-anthropic-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `OpenAI API` | **Sub-block ID:** `tool-openai-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Gemini API` | **Sub-block ID:** `tool-gemini-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Tool calling` | **Sub-block ID:** `concept-tool-calling` | **Status:** Required | **Shared with:** 3 other branches
  - `Streaming responses` | **Sub-block ID:** `concept-streaming-responses` | **Status:** Required | **Shared with:** 1 other branch
  - `Running open models (Ollama, vLLM)` | **Sub-block ID:** `concept-open-model-hosting` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-aie-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a command-line or web tool that uses an LLM API with structured outputs and tool calling for a real task.

---

## Stage 3: Retrieval & Agents

### Parent Block: Retrieval-Augmented Generation
- **Block ID:** `block-rag-systems`
- **Type:** Core
- **Description:** Ground model answers in your own documents and data.
- **Shared with:** nlp, genai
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
- **Shared with:** genai
- **Sub-blocks:**
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Tool calling` | **Sub-block ID:** `concept-tool-calling` | **Status:** Required | **Shared with:** 3 other branches
  - `Building MCP servers` | **Sub-block ID:** `concept-mcp-servers` | **Status:** Required | **Shared with:** 2 other branches
  - `Multi-step & multi-agent orchestration` | **Sub-block ID:** `concept-agent-orchestration` | **Status:** Required | **Shared with:** 1 other branch
  - `Agent SDKs (Claude Agent SDK, OpenAI Agents SDK, LangGraph)` | **Sub-block ID:** `tool-agent-sdks` | **Status:** Required | **Shared with:** 1 other branch
  - `Guardrails & human-in-the-loop` | **Sub-block ID:** `concept-human-in-the-loop` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-aie-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a RAG app over real documents, then add an agent that can take one action through an MCP server.

---

## Stage 4: Evaluation

### Parent Block: Evaluating LLM Systems
- **Block ID:** `block-llm-evaluation`
- **Type:** Core
- **Description:** Measure quality before and after you ship.
- **Shared with:** nlp, genai, mlops
- **Sub-blocks:**
  - `Eval datasets & benchmarks` | **Sub-block ID:** `concept-eval-datasets` | **Status:** Required | **Shared with:** 4 other branches
  - `LLM-as-a-judge` | **Sub-block ID:** `concept-llm-as-judge` | **Status:** Required | **Shared with:** 3 other branches
  - `Hallucinations & grounding` | **Sub-block ID:** `concept-hallucination-grounding` | **Status:** Required | **Shared with:** 3 other branches
  - `Tracing & observability for LLM apps` | **Sub-block ID:** `concept-llm-observability` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 5: Production AI Systems

### Parent Block: LLM Apps in Production
- **Block ID:** `block-llm-production`
- **Type:** Core
- **Description:** Make AI features fast, affordable and safe.
- **Sub-blocks:**
  - `Prompt & response caching` | **Sub-block ID:** `concept-llm-caching` | **Status:** Required
  - `Cost & latency optimization` | **Sub-block ID:** `concept-cost-latency-optimization` | **Status:** Required | **Shared with:** 1 other branch
  - `Model routing & fallbacks` | **Sub-block ID:** `concept-model-routing-fallbacks` | **Status:** Required
  - `Guardrails & content filtering` | **Sub-block ID:** `concept-guardrails` | **Status:** Required
  - `Prompt versioning` | **Sub-block ID:** `concept-prompt-versioning` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: AI Product UX
- **Block ID:** `block-ai-ux`
- **Type:** Core
- **Description:** Design interfaces that set the right expectations.
- **Sub-blocks:**
  - `Streaming responses in the UI` | **Sub-block ID:** `concept-streaming-ui` | **Status:** Required | **Shared with:** 2 other branches
  - `Vercel AI SDK` | **Sub-block ID:** `tool-vercel-ai-sdk` | **Status:** Optional | **Shared with:** 2 other branches
  - `Designing AI experiences (uncertainty, feedback, undo)` | **Sub-block ID:** `concept-designing-ai-experiences` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, nlp, cv, genai, rl, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Fine-Tuning LLMs
- **Block ID:** `block-llm-fine-tuning`
- **Type:** Optional
- **Description:** Adapt an open model to your task or style.
- **Shared with:** nlp, genai
- **Sub-blocks:**
  - `Supervised fine-tuning (SFT)` | **Sub-block ID:** `concept-supervised-fine-tuning` | **Status:** Required | **Shared with:** 2 other branches
  - `LoRA & parameter-efficient fine-tuning` | **Sub-block ID:** `concept-lora-peft` | **Status:** Required | **Shared with:** 2 other branches
  - `RLHF & DPO` | **Sub-block ID:** `concept-rlhf-dpo` | **Status:** Required | **Shared with:** 3 other branches
  - `Dataset curation` | **Sub-block ID:** `concept-dataset-curation` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-aie-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship an AI feature to real users with an eval suite in CI, tracing, cost tracking, guardrails and a fallback model.

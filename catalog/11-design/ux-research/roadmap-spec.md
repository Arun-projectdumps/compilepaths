# UX Research Roadmap

*Shelf 11: Design · branch `ux-research` · prefix `uxr`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Research foundations (planning, ethics, choosing methods) come before any method, so studies answer the right question.
- Qualitative methods come before quantitative ones; most product questions start with understanding why.
- Statistics is shared with the Data shelf, so survey and experiment results can be trusted.
- Synthesis and communication are full blocks, because research that does not change decisions has failed.
- Research operations close the path, for researchers supporting many teams.

---

## Stage 1: Foundations

### Parent Block: UX Foundations
- **Block ID:** `block-ux-foundations`
- **Type:** Core
- **Description:** How people use products, and how design helps them.
- **Shared with:** ui, ux, pd
- **Sub-blocks:**
  - `UX principles & Nielsen's heuristics` | **Sub-block ID:** `concept-ux-heuristics` | **Status:** Required | **Shared with:** 3 other branches
  - `Design thinking` | **Sub-block ID:** `concept-design-thinking` | **Status:** Required | **Shared with:** 3 other branches
  - `User-centred design` | **Sub-block ID:** `concept-user-centered-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Cognitive psychology for design` | **Sub-block ID:** `concept-cognitive-psychology-ux` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Research Foundations
- **Block ID:** `block-research-foundations`
- **Type:** Core
- **Description:** Plan studies that answer real questions.
- **Sub-blocks:**
  - `Choosing research methods (qualitative vs quantitative)` | **Sub-block ID:** `concept-research-methods-overview` | **Status:** Required
  - `Research planning & questions` | **Sub-block ID:** `concept-research-planning` | **Status:** Required
  - `Research ethics & consent` | **Sub-block ID:** `concept-research-ethics` | **Status:** Required

---

## Stage 2: Qualitative Research

### Parent Block: Qualitative Methods
- **Block ID:** `block-qualitative-methods`
- **Type:** Core
- **Description:** Understand behaviour and motivation in depth.
- **Sub-blocks:**
  - `User interviews` | **Sub-block ID:** `concept-user-interviews` | **Status:** Required | **Shared with:** 3 other branches
  - `Usability testing` | **Sub-block ID:** `concept-usability-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Contextual inquiry & field studies` | **Sub-block ID:** `concept-contextual-inquiry` | **Status:** Required
  - `Diary studies` | **Sub-block ID:** `concept-diary-studies` | **Status:** Required

### Parent Block: Synthesis
- **Block ID:** `block-synthesis`
- **Type:** Core
- **Description:** Turn raw notes into insights.
- **Sub-blocks:**
  - `Affinity mapping & thematic analysis` | **Sub-block ID:** `concept-affinity-mapping` | **Status:** Required
  - `Personas & journey maps` | **Sub-block ID:** `concept-personas-journeys` | **Status:** Required | **Shared with:** 2 other branches
  - `From insights to recommendations` | **Sub-block ID:** `concept-insights-recommendations` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-uxr-beginner-projects`
- **Type:** Checkpoint
- **Description:** Plan and run an interview study with six participants, synthesise the findings and present three insights.

---

## Stage 3: Quantitative Research

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** da, ds, ml, nlp, bioinfo, quant
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Quantitative Methods
- **Block ID:** `block-quantitative-methods`
- **Type:** Core
- **Description:** Measure behaviour and attitudes at scale.
- **Sub-blocks:**
  - `Survey design` | **Sub-block ID:** `concept-survey-design` | **Status:** Required
  - `UX metrics (task success, SUS)` | **Sub-block ID:** `concept-ux-metrics` | **Status:** Required | **Shared with:** 2 other branches
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Using product analytics in research` | **Sub-block ID:** `concept-product-analytics-research` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-uxr-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Run a mixed-methods study: a survey to size a problem and interviews to explain it, in one combined report.

---

## Stage 4: Impact & Operations

### Parent Block: Communicating Research
- **Block ID:** `block-communicating-research`
- **Type:** Core
- **Description:** Make findings change decisions.
- **Sub-blocks:**
  - `Research reports & presentations` | **Sub-block ID:** `concept-research-reports` | **Status:** Required
  - `Stakeholder communication` | **Sub-block ID:** `concept-stakeholder-communication` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Research Operations
- **Block ID:** `block-research-ops`
- **Type:** Core
- **Description:** Make research efficient across a company.
- **Sub-blocks:**
  - `Participant recruitment` | **Sub-block ID:** `concept-participant-recruitment` | **Status:** Required
  - `Research repositories` | **Sub-block ID:** `concept-research-repositories` | **Status:** Required
  - `Research tools (Dovetail, Maze, UserTesting)` | **Sub-block ID:** `tool-research-tools` | **Status:** Required

### Parent Block: AI in Research
- **Block ID:** `block-ai-in-research`
- **Type:** Optional
- **Description:** Use AI to speed up research, without losing rigour.
- **Sub-blocks:**
  - `AI-assisted synthesis & its limits` | **Sub-block ID:** `concept-ai-research-synthesis` | **Status:** Required
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-uxr-advanced-projects`
- **Type:** Checkpoint
- **Description:** Lead a research programme for a product area over a quarter: plan, studies, repository and decisions it changed.

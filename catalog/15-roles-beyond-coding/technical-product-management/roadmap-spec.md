# Technical Product Management Roadmap

*Shelf 15: Roles Beyond Coding · branch `technical-product-management` · prefix `pm`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The path starts with what a PM is responsible for, since the role is easy to confuse with project management.
- Discovery comes before delivery: building the right thing matters more than building it fast.
- Technical depth (APIs, system design, SQL) is a full stage, because technical PMs are trusted only if they understand trade-offs.
- Analytics is shared with the Data shelf so PMs can answer their own questions.
- AI products get their own block, as evaluation and failure modes change how products are specified.

---

## Stage 1: Foundations

### Parent Block: What Product Managers Do
- **Block ID:** `block-pm-foundations`
- **Type:** Core
- **Description:** The product manager's role and responsibilities.
- **Sub-blocks:**
  - `The product manager role` | **Sub-block ID:** `concept-pm-role` | **Status:** Required
  - `Product lifecycle` | **Sub-block ID:** `concept-product-lifecycle` | **Status:** Required

### Parent Block: Communication
- **Block ID:** `block-professional-communication`
- **Type:** Core
- **Description:** Explain clearly to people with different backgrounds.
- **Shared with:** em
- **Sub-blocks:**
  - `Writing clearly & concisely` | **Sub-block ID:** `concept-writing-clearly` | **Status:** Required | **Shared with:** 2 other branches
  - `Stakeholder communication` | **Sub-block ID:** `concept-stakeholder-communication` | **Status:** Required | **Shared with:** 5 other branches
  - `Presenting results to non-technical audiences` | **Sub-block ID:** `concept-presenting-results` | **Status:** Required | **Shared with:** 4 other branches
  - `Facilitating meetings` | **Sub-block ID:** `concept-meeting-facilitation` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Discovery

### Parent Block: Product Discovery
- **Block ID:** `block-product-discovery`
- **Type:** Core
- **Description:** Find problems worth solving.
- **Sub-blocks:**
  - `User interviews` | **Sub-block ID:** `concept-user-interviews` | **Status:** Required | **Shared with:** 3 other branches
  - `Jobs to be done` | **Sub-block ID:** `concept-jobs-to-be-done` | **Status:** Required
  - `Problem framing` | **Sub-block ID:** `concept-problem-framing` | **Status:** Required | **Shared with:** 1 other branch
  - `Market & competitor research` | **Sub-block ID:** `concept-market-competitor-research` | **Status:** Required

### Parent Block: Product Strategy
- **Block ID:** `block-product-strategy`
- **Type:** Core
- **Description:** Decide where the product is going.
- **Sub-blocks:**
  - `Product strategy basics` | **Sub-block ID:** `concept-product-strategy-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `Vision & roadmaps` | **Sub-block ID:** `concept-vision-roadmaps` | **Status:** Required
  - `Prioritisation frameworks (RICE, MoSCoW)` | **Sub-block ID:** `concept-prioritization-frameworks` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-pm-beginner-projects`
- **Type:** Checkpoint
- **Description:** Pick a product you use, interview five users and write a product brief with a prioritised list of opportunities.

---

## Stage 3: Delivery

### Parent Block: Specs & Requirements
- **Block ID:** `block-product-specs`
- **Type:** Core
- **Description:** Describe what to build clearly enough to build it.
- **Sub-blocks:**
  - `PRDs & user stories` | **Sub-block ID:** `concept-prds-user-stories` | **Status:** Required
  - `Acceptance criteria` | **Sub-block ID:** `concept-acceptance-criteria` | **Status:** Required

### Parent Block: Agile Delivery
- **Block ID:** `block-agile-delivery`
- **Type:** Core
- **Description:** How software teams plan and ship work.
- **Shared with:** em
- **Sub-blocks:**
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches
  - `Planning & estimation` | **Sub-block ID:** `concept-planning-estimation` | **Status:** Required | **Shared with:** 1 other branch
  - `Jira` | **Sub-block ID:** `tool-jira` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Linear / Asana` | **Sub-block ID:** `tool-linear-asana` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Launches & Go-to-Market
- **Block ID:** `block-launches`
- **Type:** Core
- **Description:** Get what you built into users' hands.
- **Sub-blocks:**
  - `Go-to-market & launches` | **Sub-block ID:** `concept-go-to-market` | **Status:** Required
  - `Pricing & packaging` | **Sub-block ID:** `concept-pricing` | **Status:** Optional

---

## Stage 4: Technical Depth

### Parent Block: Technical Depth for PMs
- **Block ID:** `block-pm-technical-depth`
- **Type:** Core
- **Description:** Understand how the product is built.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `System design basics` | **Sub-block ID:** `concept-system-design-basics` | **Status:** Required | **Shared with:** 2 other branches
  - `Managing technical debt` | **Sub-block ID:** `concept-technical-debt` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, de, ae, dba, finops, lowcode, health
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Product Analytics
- **Block ID:** `block-product-analytics`
- **Type:** Core
- **Description:** Measure what users do and what changed.
- **Sub-blocks:**
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Cohort & funnel analysis` | **Sub-block ID:** `concept-cohort-funnel-analysis` | **Status:** Required | **Shared with:** 3 other branches
  - `Analytics tools (Mixpanel, Amplitude, PostHog)` | **Sub-block ID:** `tool-product-analytics-tools` | **Status:** Required

### Parent Block: Goals & Metrics
- **Block ID:** `block-goals-metrics`
- **Type:** Core
- **Description:** Set direction and know whether you got there.
- **Shared with:** em
- **Sub-blocks:**
  - `OKRs & goal setting` | **Sub-block ID:** `concept-okrs` | **Status:** Required | **Shared with:** 1 other branch
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-pm-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Write a PRD for a technical feature (e.g. a public API), with success metrics you can query yourself in SQL.

---

## Stage 5: AI Products

### Parent Block: Managing AI Products
- **Block ID:** `block-ai-product-management`
- **Type:** Core
- **Description:** Specify, evaluate and ship products built on AI.
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Eval datasets & benchmarks` | **Sub-block ID:** `concept-eval-datasets` | **Status:** Required | **Shared with:** 4 other branches
  - `Designing AI experiences (uncertainty, feedback, undo)` | **Sub-block ID:** `concept-designing-ai-experiences` | **Status:** Required | **Shared with:** 4 other branches
  - `AI product risks & failure modes` | **Sub-block ID:** `concept-ai-product-risks` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-pm-advanced-projects`
- **Type:** Checkpoint
- **Description:** Take an AI feature from idea to launch plan: discovery, PRD with an evaluation set, success metrics and a rollout plan.

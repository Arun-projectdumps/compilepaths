# Product Design Roadmap

*Shelf 11: Design · branch `product-design` · prefix `pd`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Product design combines UI and UX; their foundation blocks are shared, so either branch carries over.
- Product thinking comes early, because product designers are expected to shape what gets built, not just how it looks.
- Research basics, design systems and measurement are shared blocks with the other design branches.
- The path ends with leading design work across a team, which is where product design careers go.

---

## Stage 1: Foundations

### Parent Block: UX Foundations
- **Block ID:** `block-ux-foundations`
- **Type:** Core
- **Description:** How people use products, and how design helps them.
- **Shared with:** ui, ux, uxr
- **Sub-blocks:**
  - `UX principles & Nielsen's heuristics` | **Sub-block ID:** `concept-ux-heuristics` | **Status:** Required | **Shared with:** 3 other branches
  - `Design thinking` | **Sub-block ID:** `concept-design-thinking` | **Status:** Required | **Shared with:** 3 other branches
  - `User-centred design` | **Sub-block ID:** `concept-user-centered-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Cognitive psychology for design` | **Sub-block ID:** `concept-cognitive-psychology-ux` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Visual Design Foundations
- **Block ID:** `block-visual-design-foundations`
- **Type:** Core
- **Description:** The visual rules behind every good interface.
- **Shared with:** ui, ux
- **Sub-blocks:**
  - `Visual hierarchy` | **Sub-block ID:** `concept-visual-hierarchy` | **Status:** Required | **Shared with:** 2 other branches
  - `Typography` | **Sub-block ID:** `concept-typography` | **Status:** Required | **Shared with:** 2 other branches
  - `Color theory` | **Sub-block ID:** `concept-color-theory` | **Status:** Required | **Shared with:** 2 other branches
  - `Layout, grids & spacing` | **Sub-block ID:** `concept-layout-grids-spacing` | **Status:** Required | **Shared with:** 2 other branches
  - `Gestalt principles` | **Sub-block ID:** `concept-gestalt-principles` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Figma
- **Block ID:** `block-figma`
- **Type:** Core
- **Description:** The main tool for interface design and prototyping.
- **Shared with:** ui, ux
- **Sub-blocks:**
  - `Figma` | **Sub-block ID:** `tool-figma` | **Status:** Required | **Shared with:** 2 other branches
  - `Components, variants & auto layout` | **Sub-block ID:** `concept-figma-components-auto-layout` | **Status:** Required | **Shared with:** 2 other branches
  - `Prototyping in Figma` | **Sub-block ID:** `concept-figma-prototyping` | **Status:** Required | **Shared with:** 2 other branches
  - `Collaboration & dev mode` | **Sub-block ID:** `concept-figma-collaboration` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Product Thinking

### Parent Block: Product Thinking
- **Block ID:** `block-product-thinking`
- **Type:** Core
- **Description:** Decide which problems are worth solving.
- **Sub-blocks:**
  - `Problem framing` | **Sub-block ID:** `concept-problem-framing` | **Status:** Required | **Shared with:** 1 other branch
  - `Product strategy basics` | **Sub-block ID:** `concept-product-strategy-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `Prioritisation frameworks (RICE, MoSCoW)` | **Sub-block ID:** `concept-prioritization-frameworks` | **Status:** Required | **Shared with:** 1 other branch
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Research Basics for Designers
- **Block ID:** `block-research-basics`
- **Type:** Core
- **Description:** Talk to users and test designs with them.
- **Shared with:** ux
- **Sub-blocks:**
  - `User interviews` | **Sub-block ID:** `concept-user-interviews` | **Status:** Required | **Shared with:** 3 other branches
  - `Usability testing` | **Sub-block ID:** `concept-usability-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Personas & journey maps` | **Sub-block ID:** `concept-personas-journeys` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-pd-beginner-projects`
- **Type:** Checkpoint
- **Description:** Pick a real product problem, research it with users and write a one-page problem brief with success metrics.

---

## Stage 3: Designing the Product

### Parent Block: End-to-End Design
- **Block ID:** `block-end-to-end-design`
- **Type:** Core
- **Description:** Take a feature from idea to a tested design.
- **Sub-blocks:**
  - `User flows` | **Sub-block ID:** `concept-user-flows` | **Status:** Required | **Shared with:** 1 other branch
  - `Wireframing` | **Sub-block ID:** `concept-wireframing` | **Status:** Required | **Shared with:** 1 other branch
  - `Common UI components & states` | **Sub-block ID:** `concept-ui-components-states` | **Status:** Required | **Shared with:** 1 other branch
  - `UX writing & microcopy` | **Sub-block ID:** `concept-ux-writing` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Design Systems
- **Block ID:** `block-design-systems`
- **Type:** Core
- **Description:** Reusable components and rules that keep products consistent.
- **Shared with:** ui
- **Sub-blocks:**
  - `Design tokens` | **Sub-block ID:** `concept-design-tokens` | **Status:** Required | **Shared with:** 1 other branch
  - `Component libraries` | **Sub-block ID:** `concept-component-libraries-design` | **Status:** Required | **Shared with:** 1 other branch
  - `Documenting a design system` | **Sub-block ID:** `concept-design-system-docs` | **Status:** Required | **Shared with:** 1 other branch
  - `Material Design 3` | **Sub-block ID:** `tool-material-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Human Interface Guidelines` | **Sub-block ID:** `tool-human-interface-guidelines` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Accessible Design
- **Block ID:** `block-accessible-design`
- **Type:** Core
- **Description:** Design that works for everyone, including disabled users.
- **Shared with:** ui, ux
- **Sub-blocks:**
  - `WCAG guidelines` | **Sub-block ID:** `concept-wcag` | **Status:** Required | **Shared with:** 4 other branches
  - `Color contrast` | **Sub-block ID:** `concept-color-contrast` | **Status:** Required | **Shared with:** 2 other branches
  - `Scalable text & touch targets` | **Sub-block ID:** `concept-dynamic-text` | **Status:** Required | **Shared with:** 4 other branches
  - `Inclusive design` | **Sub-block ID:** `concept-inclusive-design` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-pd-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Design a complete feature end to end, from research to a tested high-fidelity prototype built on a design system.

---

## Stage 4: Shipping & Leading

### Parent Block: Working with Engineers
- **Block ID:** `block-design-handoff`
- **Type:** Core
- **Description:** Get designs built as intended.
- **Shared with:** ui, ux
- **Sub-blocks:**
  - `Developer handoff & specs` | **Sub-block ID:** `concept-dev-handoff` | **Status:** Required | **Shared with:** 2 other branches
  - `Design QA` | **Sub-block ID:** `concept-design-qa` | **Status:** Required | **Shared with:** 2 other branches
  - `HTML` | **Sub-block ID:** `block-html` | **Status:** Optional | **Linked block** | **Shared with:** 4 other branches
  - `CSS` | **Sub-block ID:** `block-css` | **Status:** Optional | **Linked block** | **Shared with:** 4 other branches

### Parent Block: Measuring UX
- **Block ID:** `block-measuring-ux`
- **Type:** Core
- **Description:** Show whether a design actually works.
- **Shared with:** ux
- **Sub-blocks:**
  - `UX metrics (task success, SUS)` | **Sub-block ID:** `concept-ux-metrics` | **Status:** Required | **Shared with:** 2 other branches
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Cohort & funnel analysis` | **Sub-block ID:** `concept-cohort-funnel-analysis` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Leading Design Work
- **Block ID:** `block-design-leadership`
- **Type:** Core
- **Description:** Lead design across a product team.
- **Sub-blocks:**
  - `Design critique` | **Sub-block ID:** `concept-design-critique` | **Status:** Required | **Shared with:** 1 other branch
  - `Stakeholder communication` | **Sub-block ID:** `concept-stakeholder-communication` | **Status:** Required | **Shared with:** 5 other branches
  - `Portfolio & case studies` | **Sub-block ID:** `concept-design-portfolio` | **Status:** Required

### Parent Block: AI and Design
- **Block ID:** `block-ai-and-design`
- **Type:** Optional
- **Description:** Design with AI tools, and design AI products.
- **Shared with:** ui, ux
- **Sub-blocks:**
  - `AI design tools` | **Sub-block ID:** `concept-ai-design-tools` | **Status:** Required | **Shared with:** 2 other branches
  - `Designing AI experiences (uncertainty, feedback, undo)` | **Sub-block ID:** `concept-designing-ai-experiences` | **Status:** Required | **Shared with:** 4 other branches
  - `Conversational & voice UI design` | **Sub-block ID:** `concept-conversational-design` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-pd-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a portfolio case study of a shipped feature, showing the problem, decisions, trade-offs and measured outcome.

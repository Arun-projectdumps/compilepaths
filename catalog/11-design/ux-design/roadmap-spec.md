# UX Design Roadmap

*Shelf 11: Design · branch `ux-design` · prefix `ux`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- UX foundations and research basics come first: UX starts from understanding users, not from screens.
- Information architecture and user flows come before wireframes, because structure decides layout.
- Prototyping and testing go together, so every design is checked with real people.
- Measuring UX is core, since product teams expect design decisions backed by evidence.
- Visual design is shared with UI Design but lighter here; UX designers need to be competent, not specialists.

---

## Stage 1: Foundations

### Parent Block: UX Foundations
- **Block ID:** `block-ux-foundations`
- **Type:** Core
- **Description:** How people use products, and how design helps them.
- **Shared with:** ui, uxr, pd
- **Sub-blocks:**
  - `UX principles & Nielsen's heuristics` | **Sub-block ID:** `concept-ux-heuristics` | **Status:** Required | **Shared with:** 3 other branches
  - `Design thinking` | **Sub-block ID:** `concept-design-thinking` | **Status:** Required | **Shared with:** 3 other branches
  - `User-centred design` | **Sub-block ID:** `concept-user-centered-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Cognitive psychology for design` | **Sub-block ID:** `concept-cognitive-psychology-ux` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Research Basics for Designers
- **Block ID:** `block-research-basics`
- **Type:** Core
- **Description:** Talk to users and test designs with them.
- **Shared with:** pd
- **Sub-blocks:**
  - `User interviews` | **Sub-block ID:** `concept-user-interviews` | **Status:** Required | **Shared with:** 3 other branches
  - `Usability testing` | **Sub-block ID:** `concept-usability-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Personas & journey maps` | **Sub-block ID:** `concept-personas-journeys` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Structure & Interaction

### Parent Block: Information Architecture
- **Block ID:** `block-information-architecture`
- **Type:** Core
- **Description:** Organise content so people can find it.
- **Sub-blocks:**
  - `Information architecture` | **Sub-block ID:** `concept-ia-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `Card sorting & tree testing` | **Sub-block ID:** `concept-card-sorting-tree-testing` | **Status:** Required
  - `User flows` | **Sub-block ID:** `concept-user-flows` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Interaction Design
- **Block ID:** `block-interaction-design`
- **Type:** Core
- **Description:** Design how people and products behave together.
- **Sub-blocks:**
  - `Wireframing` | **Sub-block ID:** `concept-wireframing` | **Status:** Required | **Shared with:** 1 other branch
  - `Interaction patterns` | **Sub-block ID:** `concept-interaction-patterns` | **Status:** Required
  - `Micro-interactions` | **Sub-block ID:** `concept-micro-interactions` | **Status:** Required | **Shared with:** 1 other branch
  - `UX writing & microcopy` | **Sub-block ID:** `concept-ux-writing` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ux-beginner-projects`
- **Type:** Checkpoint
- **Description:** Run five user interviews about a real problem, then map the journey and sketch three possible solutions.

---

## Stage 3: Prototype & Test

### Parent Block: Figma
- **Block ID:** `block-figma`
- **Type:** Core
- **Description:** The main tool for interface design and prototyping.
- **Shared with:** ui, pd
- **Sub-blocks:**
  - `Figma` | **Sub-block ID:** `tool-figma` | **Status:** Required | **Shared with:** 2 other branches
  - `Components, variants & auto layout` | **Sub-block ID:** `concept-figma-components-auto-layout` | **Status:** Required | **Shared with:** 2 other branches
  - `Prototyping in Figma` | **Sub-block ID:** `concept-figma-prototyping` | **Status:** Required | **Shared with:** 2 other branches
  - `Collaboration & dev mode` | **Sub-block ID:** `concept-figma-collaboration` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Visual Design Foundations
- **Block ID:** `block-visual-design-foundations`
- **Type:** Core
- **Description:** The visual rules behind every good interface.
- **Shared with:** ui, pd
- **Sub-blocks:**
  - `Visual hierarchy` | **Sub-block ID:** `concept-visual-hierarchy` | **Status:** Required | **Shared with:** 2 other branches
  - `Typography` | **Sub-block ID:** `concept-typography` | **Status:** Required | **Shared with:** 2 other branches
  - `Color theory` | **Sub-block ID:** `concept-color-theory` | **Status:** Required | **Shared with:** 2 other branches
  - `Layout, grids & spacing` | **Sub-block ID:** `concept-layout-grids-spacing` | **Status:** Required | **Shared with:** 2 other branches
  - `Gestalt principles` | **Sub-block ID:** `concept-gestalt-principles` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Accessible Design
- **Block ID:** `block-accessible-design`
- **Type:** Core
- **Description:** Design that works for everyone, including disabled users.
- **Shared with:** ui, pd
- **Sub-blocks:**
  - `WCAG guidelines` | **Sub-block ID:** `concept-wcag` | **Status:** Required | **Shared with:** 4 other branches
  - `Color contrast` | **Sub-block ID:** `concept-color-contrast` | **Status:** Required | **Shared with:** 2 other branches
  - `Scalable text & touch targets` | **Sub-block ID:** `concept-dynamic-text` | **Status:** Required | **Shared with:** 4 other branches
  - `Inclusive design` | **Sub-block ID:** `concept-inclusive-design` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-ux-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Prototype one of your solutions in Figma, usability-test it with five people and iterate twice.

---

## Stage 4: Working in Product Teams

### Parent Block: Measuring UX
- **Block ID:** `block-measuring-ux`
- **Type:** Core
- **Description:** Show whether a design actually works.
- **Shared with:** pd
- **Sub-blocks:**
  - `UX metrics (task success, SUS)` | **Sub-block ID:** `concept-ux-metrics` | **Status:** Required | **Shared with:** 2 other branches
  - `A/B testing` | **Sub-block ID:** `concept-ab-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Cohort & funnel analysis` | **Sub-block ID:** `concept-cohort-funnel-analysis` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Working with Engineers
- **Block ID:** `block-design-handoff`
- **Type:** Core
- **Description:** Get designs built as intended.
- **Shared with:** ui, pd
- **Sub-blocks:**
  - `Developer handoff & specs` | **Sub-block ID:** `concept-dev-handoff` | **Status:** Required | **Shared with:** 2 other branches
  - `Design QA` | **Sub-block ID:** `concept-design-qa` | **Status:** Required | **Shared with:** 2 other branches
  - `HTML` | **Sub-block ID:** `block-html` | **Status:** Optional | **Linked block** | **Shared with:** 4 other branches
  - `CSS` | **Sub-block ID:** `block-css` | **Status:** Optional | **Linked block** | **Shared with:** 4 other branches

### Parent Block: Collaboration
- **Block ID:** `block-ux-collaboration`
- **Type:** Core
- **Description:** Design as part of a cross-functional team.
- **Sub-blocks:**
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches
  - `Stakeholder communication` | **Sub-block ID:** `concept-stakeholder-communication` | **Status:** Required | **Shared with:** 5 other branches
  - `Design critique` | **Sub-block ID:** `concept-design-critique` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: AI and Design
- **Block ID:** `block-ai-and-design`
- **Type:** Optional
- **Description:** Design with AI tools, and design AI products.
- **Shared with:** ui, pd
- **Sub-blocks:**
  - `AI design tools` | **Sub-block ID:** `concept-ai-design-tools` | **Status:** Required | **Shared with:** 2 other branches
  - `Designing AI experiences (uncertainty, feedback, undo)` | **Sub-block ID:** `concept-designing-ai-experiences` | **Status:** Required | **Shared with:** 4 other branches
  - `Conversational & voice UI design` | **Sub-block ID:** `concept-conversational-design` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ux-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a full case study: research, problem framing, flows, prototype, testing rounds and measured results.

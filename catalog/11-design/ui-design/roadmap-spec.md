# UI Design Roadmap

*Shelf 11: Design · branch `ui-design` · prefix `ui`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Visual foundations (hierarchy, type, colour, grids) come before any tool, because Figma only executes decisions.
- UI patterns and platform guidelines come next, so designs feel familiar on the web, Android and iOS.
- Accessibility is core and early: contrast and text size are visual decisions.
- Design systems follow component work, as they are the same components made consistent at scale.
- Handoff closes the path, because a UI is only finished once it is built.

---

## Stage 1: Foundations

### Parent Block: Visual Design Foundations
- **Block ID:** `block-visual-design-foundations`
- **Type:** Core
- **Description:** The visual rules behind every good interface.
- **Shared with:** ux, pd
- **Sub-blocks:**
  - `Visual hierarchy` | **Sub-block ID:** `concept-visual-hierarchy` | **Status:** Required | **Shared with:** 2 other branches
  - `Typography` | **Sub-block ID:** `concept-typography` | **Status:** Required | **Shared with:** 2 other branches
  - `Color theory` | **Sub-block ID:** `concept-color-theory` | **Status:** Required | **Shared with:** 2 other branches
  - `Layout, grids & spacing` | **Sub-block ID:** `concept-layout-grids-spacing` | **Status:** Required | **Shared with:** 2 other branches
  - `Gestalt principles` | **Sub-block ID:** `concept-gestalt-principles` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: UX Foundations
- **Block ID:** `block-ux-foundations`
- **Type:** Core
- **Description:** How people use products, and how design helps them.
- **Shared with:** ux, uxr, pd
- **Sub-blocks:**
  - `UX principles & Nielsen's heuristics` | **Sub-block ID:** `concept-ux-heuristics` | **Status:** Required | **Shared with:** 3 other branches
  - `Design thinking` | **Sub-block ID:** `concept-design-thinking` | **Status:** Required | **Shared with:** 3 other branches
  - `User-centred design` | **Sub-block ID:** `concept-user-centered-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Cognitive psychology for design` | **Sub-block ID:** `concept-cognitive-psychology-ux` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Figma
- **Block ID:** `block-figma`
- **Type:** Core
- **Description:** The main tool for interface design and prototyping.
- **Shared with:** ux, pd
- **Sub-blocks:**
  - `Figma` | **Sub-block ID:** `tool-figma` | **Status:** Required | **Shared with:** 2 other branches
  - `Components, variants & auto layout` | **Sub-block ID:** `concept-figma-components-auto-layout` | **Status:** Required | **Shared with:** 2 other branches
  - `Prototyping in Figma` | **Sub-block ID:** `concept-figma-prototyping` | **Status:** Required | **Shared with:** 2 other branches
  - `Collaboration & dev mode` | **Sub-block ID:** `concept-figma-collaboration` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Interface Design

### Parent Block: UI Patterns & Components
- **Block ID:** `block-ui-patterns`
- **Type:** Core
- **Description:** The building blocks of interfaces and their states.
- **Sub-blocks:**
  - `Common UI components & states` | **Sub-block ID:** `concept-ui-components-states` | **Status:** Required | **Shared with:** 1 other branch
  - `Form design` | **Sub-block ID:** `concept-forms-design` | **Status:** Required
  - `Navigation patterns (tabs, stacks, drawers)` | **Sub-block ID:** `concept-navigation-patterns` | **Status:** Required | **Shared with:** 3 other branches
  - `Responsive design & media queries` | **Sub-block ID:** `concept-responsive-design` | **Status:** Required | **Shared with:** 2 other branches
  - `Iconography & imagery` | **Sub-block ID:** `concept-iconography-imagery` | **Status:** Required

### Parent Block: Accessible Design
- **Block ID:** `block-accessible-design`
- **Type:** Core
- **Description:** Design that works for everyone, including disabled users.
- **Shared with:** ux, pd
- **Sub-blocks:**
  - `WCAG guidelines` | **Sub-block ID:** `concept-wcag` | **Status:** Required | **Shared with:** 4 other branches
  - `Color contrast` | **Sub-block ID:** `concept-color-contrast` | **Status:** Required | **Shared with:** 2 other branches
  - `Scalable text & touch targets` | **Sub-block ID:** `concept-dynamic-text` | **Status:** Required | **Shared with:** 4 other branches
  - `Inclusive design` | **Sub-block ID:** `concept-inclusive-design` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ui-beginner-projects`
- **Type:** Checkpoint
- **Description:** Redesign three screens of an app you use, with a clear visual hierarchy, and explain each decision.

---

## Stage 3: Systems & Motion

### Parent Block: Design Systems
- **Block ID:** `block-design-systems`
- **Type:** Core
- **Description:** Reusable components and rules that keep products consistent.
- **Shared with:** pd
- **Sub-blocks:**
  - `Design tokens` | **Sub-block ID:** `concept-design-tokens` | **Status:** Required | **Shared with:** 1 other branch
  - `Component libraries` | **Sub-block ID:** `concept-component-libraries-design` | **Status:** Required | **Shared with:** 1 other branch
  - `Documenting a design system` | **Sub-block ID:** `concept-design-system-docs` | **Status:** Required | **Shared with:** 1 other branch
  - `Material Design 3` | **Sub-block ID:** `tool-material-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Human Interface Guidelines` | **Sub-block ID:** `tool-human-interface-guidelines` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Motion Design
- **Block ID:** `block-motion-design`
- **Type:** Core
- **Description:** Use movement to explain and delight.
- **Sub-blocks:**
  - `Motion principles` | **Sub-block ID:** `concept-motion-principles` | **Status:** Required
  - `Micro-interactions` | **Sub-block ID:** `concept-micro-interactions` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-ui-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a small design system in Figma (tokens, 15 components with states) and design an app with it.

---

## Stage 4: Delivery

### Parent Block: Working with Engineers
- **Block ID:** `block-design-handoff`
- **Type:** Core
- **Description:** Get designs built as intended.
- **Shared with:** ux, pd
- **Sub-blocks:**
  - `Developer handoff & specs` | **Sub-block ID:** `concept-dev-handoff` | **Status:** Required | **Shared with:** 2 other branches
  - `Design QA` | **Sub-block ID:** `concept-design-qa` | **Status:** Required | **Shared with:** 2 other branches
  - `HTML` | **Sub-block ID:** `block-html` | **Status:** Optional | **Linked block** | **Shared with:** 4 other branches
  - `CSS` | **Sub-block ID:** `block-css` | **Status:** Optional | **Linked block** | **Shared with:** 4 other branches

### Parent Block: AI and Design
- **Block ID:** `block-ai-and-design`
- **Type:** Optional
- **Description:** Design with AI tools, and design AI products.
- **Shared with:** ux, pd
- **Sub-blocks:**
  - `AI design tools` | **Sub-block ID:** `concept-ai-design-tools` | **Status:** Required | **Shared with:** 2 other branches
  - `Designing AI experiences (uncertainty, feedback, undo)` | **Sub-block ID:** `concept-designing-ai-experiences` | **Status:** Required | **Shared with:** 4 other branches
  - `Conversational & voice UI design` | **Sub-block ID:** `concept-conversational-design` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ui-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design and hand off a complete feature with a developer, then run design QA on the built version.

# Technical Writing Roadmap

*Shelf 15: Roles Beyond Coding · branch `technical-writing` · prefix `tw`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Clear writing and audience analysis come first; every other technical writing skill depends on them.
- Documentation types (tutorials, how-tos, reference, explanation) come before tools, so content fits what readers need.
- Docs-as-code is core, because most software documentation now lives in Git next to the code.
- API documentation gets its own block, as it is the most in-demand technical writing skill.
- Writing for AI agents is included, since docs are now read by LLMs as well as people.

---

## Stage 1: Writing Foundations

### Parent Block: Technical Writing Foundations
- **Block ID:** `block-tw-foundations`
- **Type:** Core
- **Description:** Write so readers can act on it.
- **Sub-blocks:**
  - `Writing clearly & concisely` | **Sub-block ID:** `concept-writing-clearly` | **Status:** Required | **Shared with:** 2 other branches
  - `Audience analysis` | **Sub-block ID:** `concept-audience-analysis` | **Status:** Required
  - `Style guides (Google, Microsoft)` | **Sub-block ID:** `concept-style-guides` | **Status:** Required

### Parent Block: Types of Documentation
- **Block ID:** `block-documentation-types`
- **Type:** Core
- **Description:** Match the document to the reader's need.
- **Sub-blocks:**
  - `Diátaxis framework` | **Sub-block ID:** `concept-diataxis` | **Status:** Required
  - `Tutorials & how-to guides` | **Sub-block ID:** `concept-tutorials-howtos` | **Status:** Required | **Shared with:** 1 other branch
  - `Reference documentation` | **Sub-block ID:** `concept-reference-docs` | **Status:** Required
  - `Conceptual documentation` | **Sub-block ID:** `concept-conceptual-docs` | **Status:** Required
  - `Release notes & changelogs` | **Sub-block ID:** `concept-release-notes` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-tw-beginner-projects`
- **Type:** Checkpoint
- **Description:** Rewrite the README and getting-started guide of a small open-source project and get your changes merged.

---

## Stage 2: Docs as Code

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Docs as Code
- **Block ID:** `block-docs-as-code`
- **Type:** Core
- **Description:** Write, review and publish docs like software.
- **Shared with:** devrel
- **Sub-blocks:**
  - `Markdown` | **Sub-block ID:** `tool-markdown` | **Status:** Required
  - `Docs site generators (Docusaurus, MkDocs)` | **Sub-block ID:** `concept-docs-site-generators` | **Status:** Required
  - `Docs CI (linting, link checks)` | **Sub-block ID:** `concept-docs-ci` | **Status:** Required
  - `Vale` | **Sub-block ID:** `tool-vale` | **Status:** Required
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 3: Developer Documentation

### Parent Block: API Documentation
- **Block ID:** `block-api-documentation`
- **Type:** Core
- **Description:** Document APIs developers can use without help.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `OpenAPI documentation` | **Sub-block ID:** `concept-openapi` | **Status:** Required | **Shared with:** 1 other branch
  - `Writing API references` | **Sub-block ID:** `concept-api-reference-writing` | **Status:** Required
  - `Code samples that work` | **Sub-block ID:** `concept-code-samples` | **Status:** Required

### Parent Block: Structure & Visuals
- **Block ID:** `block-docs-information-design`
- **Type:** Core
- **Description:** Make docs easy to navigate and understand.
- **Sub-blocks:**
  - `Information architecture` | **Sub-block ID:** `concept-ia-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `Diagrams & screenshots` | **Sub-block ID:** `concept-diagrams-screenshots` | **Status:** Required
  - `Diagrams as code (Mermaid, PlantUML, Structurizr)` | **Sub-block ID:** `tool-diagrams-as-code` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-tw-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Write a complete docs site for a public API: quickstart, tutorials, OpenAPI reference and working code samples.

---

## Stage 4: Working in Teams

### Parent Block: Working with Engineers
- **Block ID:** `block-tw-collaboration`
- **Type:** Core
- **Description:** Get accurate information and keep docs current.
- **Sub-blocks:**
  - `Interviewing subject-matter experts` | **Sub-block ID:** `concept-sme-interviews` | **Status:** Required
  - `Keeping docs up to date` | **Sub-block ID:** `concept-docs-maintenance` | **Status:** Required
  - `Docs metrics & reader feedback` | **Sub-block ID:** `concept-docs-metrics` | **Status:** Required

### Parent Block: AI and Documentation
- **Block ID:** `block-ai-and-docs`
- **Type:** Core
- **Description:** Write with AI, and write for AI.
- **Sub-blocks:**
  - `Using AI to draft & maintain docs` | **Sub-block ID:** `concept-ai-drafting-docs` | **Status:** Required
  - `Writing docs for AI agents (llms.txt)` | **Sub-block ID:** `concept-docs-for-llms` | **Status:** Required
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-tw-advanced-projects`
- **Type:** Checkpoint
- **Description:** Own the documentation of an open-source project for three months: docs plan, contributions, CI checks and reader feedback.

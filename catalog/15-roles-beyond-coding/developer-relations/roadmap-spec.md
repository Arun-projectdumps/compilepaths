# Developer Relations Roadmap

*Shelf 15: Roles Beyond Coding · branch `developer-relations` · prefix `devrel`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Technical credibility comes first: developer advocates must build with the product they talk about.
- Content and speaking come next, as they are the most visible parts of the job.
- Community is a full stage, since lasting adoption comes from developers helping each other.
- Product feedback and metrics close the path, because DevRel has to show its value to the company.
- Docs-as-code is shared with Technical Writing; many DevRel teams own documentation.

---

## Stage 1: Technical Credibility

### Parent Block: What DevRel Is
- **Block ID:** `block-devrel-foundations`
- **Type:** Core
- **Description:** The goals and pillars of developer relations.
- **Sub-blocks:**
  - `DevRel pillars (community, content, product)` | **Sub-block ID:** `concept-devrel-pillars` | **Status:** Required
  - `Developer journey & personas` | **Sub-block ID:** `concept-developer-journey` | **Status:** Required

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Building Demos & Samples
- **Block ID:** `block-demo-building`
- **Type:** Core
- **Description:** Show the product working in real code.
- **Sub-blocks:**
  - `Building demo apps & sample code` | **Sub-block ID:** `concept-demo-apps` | **Status:** Required
  - `AI-Assisted Coding` | **Sub-block ID:** `block-ai-assisted-coding` | **Status:** Required | **Linked block** | **Shared with:** 11 other branches

---

## Stage 2: Content & Speaking

### Parent Block: Developer Content
- **Block ID:** `block-developer-content`
- **Type:** Core
- **Description:** Teach developers through writing and video.
- **Sub-blocks:**
  - `Technical blogging` | **Sub-block ID:** `concept-technical-blogging` | **Status:** Required
  - `Video & livestreams` | **Sub-block ID:** `concept-video-livestreams` | **Status:** Required
  - `Tutorials & how-to guides` | **Sub-block ID:** `concept-tutorials-howtos` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Public Speaking
- **Block ID:** `block-public-speaking`
- **Type:** Core
- **Description:** Give talks and workshops developers remember.
- **Sub-blocks:**
  - `Conference talks` | **Sub-block ID:** `concept-conference-talks` | **Status:** Required
  - `Running workshops` | **Sub-block ID:** `concept-workshops` | **Status:** Required
  - `Live coding` | **Sub-block ID:** `concept-live-coding` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-devrel-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a demo app with an open-source tool, write a tutorial about it and give a short talk at a local meetup.

---

## Stage 3: Community

### Parent Block: Community Building
- **Block ID:** `block-community-building`
- **Type:** Core
- **Description:** Grow a community developers want to be part of.
- **Sub-blocks:**
  - `Community platforms (Discord, forums, GitHub)` | **Sub-block ID:** `concept-community-platforms` | **Status:** Required
  - `Events & meetups` | **Sub-block ID:** `concept-events-meetups` | **Status:** Required
  - `Open-source community management` | **Sub-block ID:** `concept-open-source-community` | **Status:** Required
  - `Codes of conduct & moderation` | **Sub-block ID:** `concept-code-of-conduct` | **Status:** Required

### Parent Block: Documentation
- **Block ID:** `block-docs-as-code-link`
- **Type:** Core
- **Description:** Taught in full in the Technical Writing branch.
- **Sub-blocks:**
  - `Docs as Code` | **Sub-block ID:** `block-docs-as-code` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

---

## Stage 4: Impact

### Parent Block: Feedback & Metrics
- **Block ID:** `block-devrel-impact`
- **Type:** Core
- **Description:** Show DevRel's value and improve the product.
- **Sub-blocks:**
  - `Product feedback loops` | **Sub-block ID:** `concept-product-feedback-loops` | **Status:** Required
  - `Measuring DevRel` | **Sub-block ID:** `concept-devrel-metrics` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-devrel-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a developer programme for a quarter (real or open source): content plan, events, community growth and a metrics report.

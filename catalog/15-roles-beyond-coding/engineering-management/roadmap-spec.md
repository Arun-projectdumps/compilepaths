# Engineering Management Roadmap

*Shelf 15: Roles Beyond Coding · branch `engineering-management` · prefix `em`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The path starts with the move from individual contributor to manager, since it is a change of job, not a promotion.
- One-on-ones and feedback come first: they are the manager's most frequent and most important tools.
- People management comes before delivery, because teams deliver through people.
- Technical leadership is linked from Software Architecture; managers still need to judge technical decisions.
- AI adoption is core now, as managers decide how their teams use AI tools.

---

## Stage 1: Becoming a Manager

### Parent Block: Becoming a Manager
- **Block ID:** `block-em-foundations`
- **Type:** Core
- **Description:** What changes when you start managing people.
- **Sub-blocks:**
  - `From individual contributor to manager` | **Sub-block ID:** `concept-ic-to-manager` | **Status:** Required
  - `One-on-ones` | **Sub-block ID:** `concept-one-on-ones` | **Status:** Required
  - `Giving & receiving feedback` | **Sub-block ID:** `concept-giving-feedback` | **Status:** Required
  - `Delegation` | **Sub-block ID:** `concept-delegation` | **Status:** Required

### Parent Block: Communication
- **Block ID:** `block-professional-communication`
- **Type:** Core
- **Description:** Explain clearly to people with different backgrounds.
- **Shared with:** pm
- **Sub-blocks:**
  - `Writing clearly & concisely` | **Sub-block ID:** `concept-writing-clearly` | **Status:** Required | **Shared with:** 2 other branches
  - `Stakeholder communication` | **Sub-block ID:** `concept-stakeholder-communication` | **Status:** Required | **Shared with:** 5 other branches
  - `Presenting results to non-technical audiences` | **Sub-block ID:** `concept-presenting-results` | **Status:** Required | **Shared with:** 4 other branches
  - `Facilitating meetings` | **Sub-block ID:** `concept-meeting-facilitation` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Managing People

### Parent Block: People Management
- **Block ID:** `block-people-management`
- **Type:** Core
- **Description:** Hire, grow and support engineers.
- **Sub-blocks:**
  - `Hiring & interviewing` | **Sub-block ID:** `concept-hiring-interviewing` | **Status:** Required
  - `Onboarding` | **Sub-block ID:** `concept-onboarding` | **Status:** Required
  - `Performance reviews & growth plans` | **Sub-block ID:** `concept-performance-reviews` | **Status:** Required
  - `Career ladders` | **Sub-block ID:** `concept-career-ladders` | **Status:** Required
  - `Difficult conversations` | **Sub-block ID:** `concept-difficult-conversations` | **Status:** Required

### Parent Block: Team Health
- **Block ID:** `block-team-health`
- **Type:** Core
- **Description:** Build a team people want to stay in.
- **Sub-blocks:**
  - `Psychological safety` | **Sub-block ID:** `concept-psychological-safety` | **Status:** Required
  - `Burnout & wellbeing` | **Sub-block ID:** `concept-burnout-wellbeing` | **Status:** Required
  - `Inclusive teams` | **Sub-block ID:** `concept-inclusive-teams` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-em-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write your one-on-one template, a 30-60-90 day onboarding plan and a feedback example using a clear model (e.g. SBI).

---

## Stage 3: Delivery & Technical Leadership

### Parent Block: Agile Delivery
- **Block ID:** `block-agile-delivery`
- **Type:** Core
- **Description:** How software teams plan and ship work.
- **Shared with:** pm
- **Sub-blocks:**
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches
  - `Planning & estimation` | **Sub-block ID:** `concept-planning-estimation` | **Status:** Required | **Shared with:** 1 other branch
  - `Jira` | **Sub-block ID:** `tool-jira` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Linear / Asana` | **Sub-block ID:** `tool-linear-asana` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Engineering Delivery
- **Block ID:** `block-engineering-delivery`
- **Type:** Core
- **Description:** Help the team ship reliably.
- **Sub-blocks:**
  - `DORA metrics` | **Sub-block ID:** `concept-dora-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Managing technical debt` | **Sub-block ID:** `concept-technical-debt` | **Status:** Required | **Shared with:** 2 other branches
  - `Blameless postmortems` | **Sub-block ID:** `concept-blameless-postmortems` | **Status:** Required | **Shared with:** 3 other branches
  - `Cross-team dependencies` | **Sub-block ID:** `concept-cross-team-dependencies` | **Status:** Required

### Parent Block: Technical Leadership
- **Block ID:** `block-em-technical-link`
- **Type:** Core
- **Description:** Taught in full in the Software Architecture branch.
- **Sub-blocks:**
  - `Documenting Architecture` | **Sub-block ID:** `block-architecture-documentation` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Running architecture reviews` | **Sub-block ID:** `concept-architecture-reviews` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-em-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Run a quarter's planning for a (real or simulated) team: goals, estimates, risks and a delivery report afterwards.

---

## Stage 4: Organisation & Strategy

### Parent Block: Goals & Metrics
- **Block ID:** `block-goals-metrics`
- **Type:** Core
- **Description:** Set direction and know whether you got there.
- **Shared with:** pm
- **Sub-blocks:**
  - `OKRs & goal setting` | **Sub-block ID:** `concept-okrs` | **Status:** Required | **Shared with:** 1 other branch
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Organisation & Budget
- **Block ID:** `block-org-strategy`
- **Type:** Core
- **Description:** Manage at the organisation level.
- **Sub-blocks:**
  - `Headcount & budgets` | **Sub-block ID:** `concept-headcount-budget` | **Status:** Required
  - `Team structures (Team Topologies)` | **Sub-block ID:** `concept-team-topologies` | **Status:** Required
  - `Managing managers` | **Sub-block ID:** `concept-managing-managers` | **Status:** Optional

### Parent Block: AI in Teams
- **Block ID:** `block-ai-in-teams`
- **Type:** Core
- **Description:** Help a team adopt AI tools well.
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Adopting AI tools in a team` | **Sub-block ID:** `concept-ai-adoption-teams` | **Status:** Required
  - `AI usage policies & guidelines` | **Sub-block ID:** `concept-ai-policy-guidelines` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-em-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write an engineering strategy for a team of 10-20: structure, hiring plan, technical priorities and success metrics.

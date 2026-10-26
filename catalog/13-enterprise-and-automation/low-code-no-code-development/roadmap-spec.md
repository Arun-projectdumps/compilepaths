# Low-Code / No-Code Development Roadmap

*Shelf 13: Enterprise & Automation · branch `low-code-no-code-development` · prefix `lowcode`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Understanding what low-code is good and bad at comes first, so the right tool is picked for each problem.
- Data modelling comes before building screens: every app is a front end on data.
- Spreadsheets and SQL are shared with the Data shelf, since most low-code apps start from a spreadsheet.
- AI app builders are included because they are changing what 'no-code' means.
- Governance and knowing when to move to code close the path.

---

## Stage 1: Foundations

### Parent Block: Low-Code Fundamentals
- **Block ID:** `block-lowcode-basics`
- **Type:** Core
- **Description:** What visual development platforms are.
- **Sub-blocks:**
  - `Low-code vs no-code vs code` | **Sub-block ID:** `concept-lowcode-vs-code` | **Status:** Required
  - `Data modelling for apps` | **Sub-block ID:** `concept-app-data-modeling` | **Status:** Required

### Parent Block: Spreadsheets
- **Block ID:** `block-spreadsheets`
- **Type:** Core
- **Description:** The fastest way to explore and summarise small datasets.
- **Shared with:** da, finops, rpa
- **Sub-blocks:**
  - `Microsoft Excel` | **Sub-block ID:** `tool-excel` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Google Sheets` | **Sub-block ID:** `tool-google-sheets` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Formulas & lookups (XLOOKUP, VLOOKUP)` | **Sub-block ID:** `concept-formulas-lookups` | **Status:** Required | **Shared with:** 3 other branches
  - `Pivot tables` | **Sub-block ID:** `concept-pivot-tables` | **Status:** Required | **Shared with:** 3 other branches
  - `Cleaning data in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Charts in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-charts` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Business Process Analysis
- **Block ID:** `block-process-analysis`
- **Type:** Core
- **Description:** Understand a process before automating or rebuilding it.
- **Shared with:** erp, rpa
- **Sub-blocks:**
  - `Process mapping (BPMN)` | **Sub-block ID:** `concept-process-mapping` | **Status:** Required | **Shared with:** 2 other branches
  - `Choosing what to automate` | **Sub-block ID:** `concept-automation-candidates` | **Status:** Required | **Shared with:** 2 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `Process mining` | **Sub-block ID:** `concept-process-mining` | **Status:** Optional | **Shared with:** 2 other branches

---

## Stage 2: Building Apps

### Parent Block: Platform
- **Block ID:** `block-lowcode-platform`
- **Type:** Choice
- **Description:** One platform to build with.
- **Sub-blocks:**
  - `Power Apps` | **Sub-block ID:** `tool-power-apps` | **Status:** Recommended
  - `Bubble` | **Sub-block ID:** `tool-bubble` | **Status:** Alternative
  - `Retool` | **Sub-block ID:** `tool-retool` | **Status:** Alternative
  - `AppSheet` | **Sub-block ID:** `tool-appsheet` | **Status:** Alternative
  - `FlutterFlow` | **Sub-block ID:** `tool-flutterflow` | **Status:** Optional
  - `Webflow` | **Sub-block ID:** `tool-webflow` | **Status:** Alternative

### Parent Block: Building Apps
- **Block ID:** `block-lowcode-app-building`
- **Type:** Core
- **Description:** Screens, logic and data.
- **Sub-blocks:**
  - `Drag-and-drop UI builders` | **Sub-block ID:** `concept-ui-builders` | **Status:** Required
  - `Formulas & app logic` | **Sub-block ID:** `concept-formulas-app-logic` | **Status:** Required
  - `Connecting data sources (sheets, databases, APIs)` | **Sub-block ID:** `concept-lowcode-data-sources` | **Status:** Required
  - `App users, roles & access` | **Sub-block ID:** `concept-lowcode-auth-roles` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-lowcode-beginner-projects`
- **Type:** Checkpoint
- **Description:** Turn a team spreadsheet (e.g. leave requests or inventory) into an app with forms, roles and an approval step.

---

## Stage 3: Automate & Extend

### Parent Block: Workflow Automation
- **Block ID:** `block-workflow-automation`
- **Type:** Core
- **Description:** Connect apps so work flows between them automatically.
- **Shared with:** rpa
- **Sub-blocks:**
  - `n8n / Zapier / Make` | **Sub-block ID:** `tool-workflow-tools` | **Status:** Required | **Shared with:** 1 other branch
  - `Triggers, actions & schedules` | **Sub-block ID:** `concept-triggers-actions` | **Status:** Required | **Shared with:** 1 other branch
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, de, ae, dba, finops, health, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: AI App Builders
- **Block ID:** `block-ai-app-builders`
- **Type:** Core
- **Description:** Build software by describing it.
- **Sub-blocks:**
  - `AI app builders (Lovable, Bolt, v0)` | **Sub-block ID:** `concept-ai-app-builder-tools` | **Status:** Required
  - `Adding AI steps to workflows` | **Sub-block ID:** `concept-ai-workflow-steps` | **Status:** Required | **Shared with:** 1 other branch
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-lowcode-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a customer-facing app with a database, user accounts and an automated workflow that sends notifications.

---

## Stage 4: Going to Production

### Parent Block: Governance
- **Block ID:** `block-automation-governance`
- **Type:** Core
- **Description:** Keep automations secure, owned and maintainable.
- **Shared with:** rpa
- **Sub-blocks:**
  - `Centre of excellence & ownership` | **Sub-block ID:** `concept-automation-coe` | **Status:** Required | **Shared with:** 1 other branch
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `Change management` | **Sub-block ID:** `concept-change-management` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Limits & Next Steps
- **Block ID:** `block-lowcode-limits`
- **Type:** Core
- **Description:** Know when an app has outgrown its platform.
- **Sub-blocks:**
  - `Performance, cost & lock-in limits` | **Sub-block ID:** `concept-lowcode-scaling-limits` | **Status:** Required
  - `When to move to code` | **Sub-block ID:** `concept-when-to-move-to-code` | **Status:** Required
  - `Version Control` | **Sub-block ID:** `block-version-control` | **Status:** Optional | **Linked block** | **Shared with:** 26 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-lowcode-advanced-projects`
- **Type:** Checkpoint
- **Description:** Deliver an internal tool used by a real team, with documentation, access control and an owner after you.

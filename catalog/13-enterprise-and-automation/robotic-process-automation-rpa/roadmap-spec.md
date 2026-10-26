# Robotic Process Automation (RPA) Roadmap

*Shelf 13: Enterprise & Automation · branch `robotic-process-automation-rpa` · prefix `rpa`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Process analysis comes first: automating a bad process just makes mistakes faster.
- One RPA platform is chosen early, with UiPath recommended for its free community edition and job market.
- Exception handling and orchestration are core, because bots fail when the applications they drive change.
- AI (document understanding, agents) is now part of most automation work, so it is core, not optional.
- Process analysis, workflow automation and governance are shared with Low-Code.

---

## Stage 1: Foundations

### Parent Block: Business Process Analysis
- **Block ID:** `block-process-analysis`
- **Type:** Core
- **Description:** Understand a process before automating or rebuilding it.
- **Shared with:** erp, lowcode
- **Sub-blocks:**
  - `Process mapping (BPMN)` | **Sub-block ID:** `concept-process-mapping` | **Status:** Required | **Shared with:** 2 other branches
  - `Choosing what to automate` | **Sub-block ID:** `concept-automation-candidates` | **Status:** Required | **Shared with:** 2 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `Process mining` | **Sub-block ID:** `concept-process-mining` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Spreadsheets
- **Block ID:** `block-spreadsheets`
- **Type:** Core
- **Description:** The fastest way to explore and summarise small datasets.
- **Shared with:** da, finops, lowcode
- **Sub-blocks:**
  - `Microsoft Excel` | **Sub-block ID:** `tool-excel` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Google Sheets` | **Sub-block ID:** `tool-google-sheets` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Formulas & lookups (XLOOKUP, VLOOKUP)` | **Sub-block ID:** `concept-formulas-lookups` | **Status:** Required | **Shared with:** 3 other branches
  - `Pivot tables` | **Sub-block ID:** `concept-pivot-tables` | **Status:** Required | **Shared with:** 3 other branches
  - `Cleaning data in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Charts in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-charts` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 2: Building Bots

### Parent Block: RPA Platform
- **Block ID:** `block-rpa-platform`
- **Type:** Choice
- **Description:** One platform to build bots in.
- **Sub-blocks:**
  - `UiPath` | **Sub-block ID:** `tool-uipath` | **Status:** Recommended
  - `Power Automate` | **Sub-block ID:** `tool-power-automate` | **Status:** Alternative
  - `Automation Anywhere` | **Sub-block ID:** `tool-automation-anywhere` | **Status:** Alternative

### Parent Block: Bot Development
- **Block ID:** `block-bot-development`
- **Type:** Core
- **Description:** Automate work in desktop and web apps.
- **Sub-blocks:**
  - `UI automation & selectors` | **Sub-block ID:** `concept-ui-automation-selectors` | **Status:** Required
  - `Excel, email & PDF automation` | **Sub-block ID:** `concept-excel-email-pdf-automation` | **Status:** Required
  - `Variables, logic & data tables` | **Sub-block ID:** `concept-rpa-variables-logic` | **Status:** Required
  - `Exception handling & retries` | **Sub-block ID:** `concept-rpa-exception-handling` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-rpa-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a bot that reads invoices from email, extracts totals into Excel and sends a daily summary.

---

## Stage 3: Scaling Automation

### Parent Block: Orchestration
- **Block ID:** `block-rpa-orchestration`
- **Type:** Core
- **Description:** Run many bots reliably.
- **Sub-blocks:**
  - `Attended vs unattended bots` | **Sub-block ID:** `concept-attended-unattended` | **Status:** Required
  - `Orchestrators & work queues` | **Sub-block ID:** `concept-orchestrators-queues` | **Status:** Required
  - `Monitoring & logging` | **Sub-block ID:** `concept-bot-monitoring` | **Status:** Required

### Parent Block: Workflow Automation
- **Block ID:** `block-workflow-automation`
- **Type:** Core
- **Description:** Connect apps so work flows between them automatically.
- **Shared with:** lowcode
- **Sub-blocks:**
  - `n8n / Zapier / Make` | **Sub-block ID:** `tool-workflow-tools` | **Status:** Required | **Shared with:** 1 other branch
  - `Triggers, actions & schedules` | **Sub-block ID:** `concept-triggers-actions` | **Status:** Required | **Shared with:** 1 other branch
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: AI in Automation
- **Block ID:** `block-ai-in-automation`
- **Type:** Core
- **Description:** Add AI steps to business processes, with human checks.
- **Sub-blocks:**
  - `Adding AI steps to workflows` | **Sub-block ID:** `concept-ai-workflow-steps` | **Status:** Required | **Shared with:** 1 other branch
  - `Document understanding & OCR` | **Sub-block ID:** `concept-document-understanding` | **Status:** Required
  - `Agentic automation with LLMs` | **Sub-block ID:** `concept-agentic-automation` | **Status:** Required
  - `Guardrails & human-in-the-loop` | **Sub-block ID:** `concept-human-in-the-loop` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-rpa-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build an unattended bot with a work queue, retries and alerting, plus an AI step that reads scanned documents.

---

## Stage 4: Running an Automation Programme

### Parent Block: Governance
- **Block ID:** `block-automation-governance`
- **Type:** Core
- **Description:** Keep automations secure, owned and maintainable.
- **Shared with:** lowcode
- **Sub-blocks:**
  - `Centre of excellence & ownership` | **Sub-block ID:** `concept-automation-coe` | **Status:** Required | **Shared with:** 1 other branch
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `Change management` | **Sub-block ID:** `concept-change-management` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Scripting for Automation
- **Block ID:** `block-rpa-scripting`
- **Type:** Optional
- **Description:** Code for the cases visual tools cannot handle.
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `PowerShell` | **Sub-block ID:** `tool-powershell` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-rpa-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run an automation project for a real team: process analysis, business case, bot, handover and measured hours saved.

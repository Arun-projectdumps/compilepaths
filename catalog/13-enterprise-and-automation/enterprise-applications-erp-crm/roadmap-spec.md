# Enterprise Applications (ERP/CRM) Roadmap

*Shelf 13: Enterprise & Automation · branch `enterprise-applications-erp-crm` · prefix `erp`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Business processes come before any platform; ERP and CRM systems are models of how a company works.
- One platform is chosen early, with Salesforce and SAP recommended as the largest job markets.
- Configuration comes before code: most requirements should be met without custom development.
- Integration and data migration are full blocks, because enterprise projects succeed or fail on them.
- AI agents inside these platforms are included, as every major vendor now ships them.

---

## Stage 1: Business Foundations

### Parent Block: How Enterprise Systems Work
- **Block ID:** `block-enterprise-app-basics`
- **Type:** Core
- **Description:** What ERP and CRM systems do for a business.
- **Sub-blocks:**
  - `What ERP & CRM systems do` | **Sub-block ID:** `concept-erp-crm-concepts` | **Status:** Required
  - `Core processes (order-to-cash, procure-to-pay, lead-to-cash)` | **Sub-block ID:** `concept-core-business-processes` | **Status:** Required
  - `Master data` | **Sub-block ID:** `concept-master-data` | **Status:** Required

### Parent Block: Business Process Analysis
- **Block ID:** `block-process-analysis`
- **Type:** Core
- **Description:** Understand a process before automating or rebuilding it.
- **Shared with:** rpa, lowcode
- **Sub-blocks:**
  - `Process mapping (BPMN)` | **Sub-block ID:** `concept-process-mapping` | **Status:** Required | **Shared with:** 2 other branches
  - `Choosing what to automate` | **Sub-block ID:** `concept-automation-candidates` | **Status:** Required | **Shared with:** 2 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `Process mining` | **Sub-block ID:** `concept-process-mining` | **Status:** Optional | **Shared with:** 2 other branches

---

## Stage 2: Platform

### Parent Block: Platform
- **Block ID:** `block-enterprise-platform`
- **Type:** Choice
- **Description:** Specialise in one platform.
- **Sub-blocks:**
  - `Salesforce` | **Sub-block ID:** `tool-salesforce` | **Status:** Recommended
  - `SAP S/4HANA` | **Sub-block ID:** `tool-sap-s4hana` | **Status:** Recommended
  - `Microsoft Dynamics 365` | **Sub-block ID:** `tool-dynamics-365` | **Status:** Alternative
  - `ServiceNow` | **Sub-block ID:** `tool-servicenow` | **Status:** Alternative
  - `Oracle Fusion / NetSuite` | **Sub-block ID:** `tool-oracle-netsuite` | **Status:** Alternative
  - `Odoo` | **Sub-block ID:** `tool-odoo` | **Status:** Optional

### Parent Block: Configuration & Administration
- **Block ID:** `block-platform-configuration`
- **Type:** Core
- **Description:** Meet requirements without code first.
- **Sub-blocks:**
  - `Configuration vs customisation` | **Sub-block ID:** `concept-configuration-vs-customization` | **Status:** Required
  - `Objects, fields & relationships` | **Sub-block ID:** `concept-objects-fields-relationships` | **Status:** Required
  - `Workflows & approvals` | **Sub-block ID:** `concept-workflows-approvals` | **Status:** Required
  - `Roles, profiles & sharing` | **Sub-block ID:** `concept-roles-profiles-sharing` | **Status:** Required
  - `Reports & dashboards` | **Sub-block ID:** `concept-enterprise-reports-dashboards` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-erp-beginner-projects`
- **Type:** Checkpoint
- **Description:** In a free developer org or trial, configure a simple sales process: objects, a workflow, an approval and a dashboard.

---

## Stage 3: Development & Integration

### Parent Block: Platform Development
- **Block ID:** `block-platform-development`
- **Type:** Core
- **Description:** Extend the platform with code when configuration is not enough.
- **Sub-blocks:**
  - `Apex & Lightning Web Components (Salesforce)` | **Sub-block ID:** `tool-apex-lwc` | **Status:** Alternative
  - `ABAP (SAP)` | **Sub-block ID:** `tool-abap` | **Status:** Alternative
  - `JavaScript` | **Sub-block ID:** `block-javascript` | **Status:** Optional | **Linked block** | **Shared with:** 3 other branches

### Parent Block: Integration
- **Block ID:** `block-enterprise-integration`
- **Type:** Core
- **Description:** Connect the platform to everything else.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches
  - `Middleware & iPaaS (MuleSoft, SAP Integration Suite)` | **Sub-block ID:** `concept-middleware-ipaas` | **Status:** Required

### Parent Block: Data Migration
- **Block ID:** `block-data-migration-enterprise`
- **Type:** Core
- **Description:** Move data in without breaking anything.
- **Sub-blocks:**
  - `Data migration & cleansing` | **Sub-block ID:** `concept-data-migration-cleansing` | **Status:** Required
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-erp-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a custom app on your platform with code, an integration to an external API and a data import with validation.

---

## Stage 4: Delivery & AI

### Parent Block: Release & Delivery
- **Block ID:** `block-enterprise-delivery`
- **Type:** Core
- **Description:** Ship changes safely on a shared platform.
- **Sub-blocks:**
  - `Sandboxes & release management` | **Sub-block ID:** `concept-sandboxes-release-management` | **Status:** Required
  - `Staging & production environments` | **Sub-block ID:** `concept-environments` | **Status:** Required | **Shared with:** 3 other branches
  - `User training & adoption` | **Sub-block ID:** `concept-user-training-adoption` | **Status:** Required

### Parent Block: AI in Enterprise Apps
- **Block ID:** `block-enterprise-ai`
- **Type:** Core
- **Description:** Use the AI built into enterprise platforms.
- **Sub-blocks:**
  - `AI agents in enterprise apps (Agentforce, Joule, Copilot)` | **Sub-block ID:** `concept-enterprise-ai-agents` | **Status:** Required
  - `Guardrails & human-in-the-loop` | **Sub-block ID:** `concept-human-in-the-loop` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-erp-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a mini implementation: requirements, configuration, one integration, data migration, testing and user training.

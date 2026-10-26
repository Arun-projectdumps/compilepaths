# FinOps Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `finops` · prefix `finops`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- FinOps starts with how the cloud works and how it is priced; you cannot optimise a bill you cannot read.
- Visibility (tagging, allocation, showback) comes before optimisation, because savings need owners.
- Data skills (spreadsheets, SQL, dashboards) are shared blocks with the Data shelf: FinOps is analysis of billing data.
- Optimisation is followed by forecasting and unit economics, which turn cost control into business planning.
- AI and GPU spend has its own block; it is now one of the fastest-growing cloud costs.

---

## Stage 1: Foundations

### Parent Block: Cloud Fundamentals
- **Block ID:** `block-cloud-fundamentals`
- **Type:** Core
- **Description:** How cloud providers work and what they give you.
- **Shared with:** devops, sre, cloud, carch, sysadmin, cloudsec
- **Sub-blocks:**
  - `IaaS, PaaS & SaaS` | **Sub-block ID:** `concept-cloud-service-models` | **Status:** Required | **Shared with:** 6 other branches
  - `Regions & availability zones` | **Sub-block ID:** `concept-regions-availability-zones` | **Status:** Required | **Shared with:** 5 other branches
  - `Shared responsibility model` | **Sub-block ID:** `concept-shared-responsibility` | **Status:** Required | **Shared with:** 5 other branches
  - `Cloud identity & access management (IAM)` | **Sub-block ID:** `concept-cloud-iam` | **Status:** Required | **Shared with:** 6 other branches
  - `Compute (VMs, containers, functions)` | **Sub-block ID:** `concept-cloud-compute` | **Status:** Required | **Shared with:** 5 other branches
  - `Storage (object, block, file)` | **Sub-block ID:** `concept-cloud-storage-services` | **Status:** Required | **Shared with:** 5 other branches
  - `Cloud networking (VPC, subnets, gateways)` | **Sub-block ID:** `concept-cloud-networking` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: FinOps Foundations
- **Block ID:** `block-finops-foundations`
- **Type:** Core
- **Description:** The practice and who does what.
- **Sub-blocks:**
  - `FinOps principles & lifecycle (inform, optimise, operate)` | **Sub-block ID:** `concept-finops-principles` | **Status:** Required
  - `Pricing models (on-demand, reserved, spot)` | **Sub-block ID:** `concept-cloud-pricing-models` | **Status:** Required | **Shared with:** 2 other branches
  - `Reading cloud bills & cost data` | **Sub-block ID:** `concept-cloud-billing-data` | **Status:** Required
  - `FOCUS billing data standard` | **Sub-block ID:** `concept-focus-spec` | **Status:** Optional

---

## Stage 2: Data Skills

### Parent Block: Spreadsheets
- **Block ID:** `block-spreadsheets`
- **Type:** Core
- **Description:** The fastest way to explore and summarise small datasets.
- **Shared with:** da, rpa, lowcode
- **Sub-blocks:**
  - `Microsoft Excel` | **Sub-block ID:** `tool-excel` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Google Sheets` | **Sub-block ID:** `tool-google-sheets` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Formulas & lookups (XLOOKUP, VLOOKUP)` | **Sub-block ID:** `concept-formulas-lookups` | **Status:** Required | **Shared with:** 3 other branches
  - `Pivot tables` | **Sub-block ID:** `concept-pivot-tables` | **Status:** Required | **Shared with:** 3 other branches
  - `Cleaning data in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Charts in spreadsheets` | **Sub-block ID:** `concept-spreadsheet-charts` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, de, ae, dba, lowcode, health, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: BI & Dashboards
- **Block ID:** `block-bi-tools`
- **Type:** Core
- **Description:** Self-serve dashboards that people actually use.
- **Shared with:** da, ae, health
- **Sub-blocks:**
  - `Power BI` | **Sub-block ID:** `tool-power-bi` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Tableau` | **Sub-block ID:** `tool-tableau` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Looker Studio` | **Sub-block ID:** `tool-looker-studio` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Dashboard design` | **Sub-block ID:** `concept-dashboard-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Dimensional modeling (star schema)` | **Sub-block ID:** `concept-dimensional-modeling` | **Status:** Required | **Shared with:** 4 other branches
  - `Calculated measures (DAX, LOD)` | **Sub-block ID:** `concept-dax-calculations` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 3: Inform: Visibility

### Parent Block: Cost Visibility & Allocation
- **Block ID:** `block-cost-visibility`
- **Type:** Core
- **Description:** Show every team what it spends.
- **Sub-blocks:**
  - `Tagging & cost allocation` | **Sub-block ID:** `concept-tagging-allocation` | **Status:** Required | **Shared with:** 2 other branches
  - `Showback & chargeback` | **Sub-block ID:** `concept-showback-chargeback` | **Status:** Required
  - `Cloud cost tools (AWS Cost Explorer, Azure Cost Management)` | **Sub-block ID:** `tool-cloud-cost-tools` | **Status:** Required
  - `FinOps platforms (Kubecost, Vantage, CloudZero)` | **Sub-block ID:** `tool-finops-platforms` | **Status:** Optional

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-finops-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a cost dashboard from a cloud billing export, broken down by team and service, with untagged spend highlighted.

---

## Stage 4: Optimise

### Parent Block: Cost Optimisation
- **Block ID:** `block-cost-optimization`
- **Type:** Core
- **Description:** Cut waste without hurting reliability.
- **Sub-blocks:**
  - `Rightsizing` | **Sub-block ID:** `concept-rightsizing` | **Status:** Required | **Shared with:** 1 other branch
  - `Savings plans & reserved instances` | **Sub-block ID:** `concept-commitment-discounts` | **Status:** Required
  - `Spot & preemptible capacity` | **Sub-block ID:** `concept-spot-usage` | **Status:** Required
  - `Storage tiering & lifecycle` | **Sub-block ID:** `concept-storage-lifecycle` | **Status:** Required
  - `Kubernetes cost management` | **Sub-block ID:** `concept-k8s-cost` | **Status:** Required

### Parent Block: AI & GPU Costs
- **Block ID:** `block-ai-cost-management`
- **Type:** Core
- **Description:** Control the cost of models, GPUs and LLM APIs.
- **Sub-blocks:**
  - `GPU scheduling & cost` | **Sub-block ID:** `concept-gpu-scheduling` | **Status:** Required | **Shared with:** 2 other branches
  - `LLM token & API costs` | **Sub-block ID:** `concept-llm-token-costs` | **Status:** Required
  - `Cost & latency optimization` | **Sub-block ID:** `concept-cost-latency-optimization` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 5: Operate: Planning & Culture

### Parent Block: Forecasting & Budgeting
- **Block ID:** `block-forecasting-budgeting`
- **Type:** Core
- **Description:** Predict spend and tie it to business value.
- **Sub-blocks:**
  - `Forecasting basics` | **Sub-block ID:** `concept-forecasting-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `Budgets & anomaly alerts` | **Sub-block ID:** `concept-budgets-anomaly-alerts` | **Status:** Required
  - `Unit economics` | **Sub-block ID:** `concept-unit-economics` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: FinOps Culture
- **Block ID:** `block-finops-culture`
- **Type:** Core
- **Description:** Make cost everyone's shared responsibility.
- **Sub-blocks:**
  - `KPIs & business metrics` | **Sub-block ID:** `concept-kpis-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Gathering requirements from stakeholders` | **Sub-block ID:** `concept-stakeholder-requirements` | **Status:** Required | **Shared with:** 6 other branches
  - `Working between engineering and finance` | **Sub-block ID:** `concept-engineering-finance-collaboration` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-finops-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Find and deliver savings on a real or sample account: rightsizing, commitments and storage lifecycle, with a before-and-after report.

---

## Stage 6: Going Further

### Parent Block: Automating FinOps
- **Block ID:** `block-finops-automation`
- **Type:** Optional
- **Description:** Turn recurring cost work into code.
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Required | **Shared with:** 8 other branches
  - `Automated cost policies & cleanup` | **Sub-block ID:** `concept-cost-policy-automation` | **Status:** Required
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-finops-advanced-projects`
- **Type:** Checkpoint
- **Description:** Set up a FinOps practice for a company: allocation, forecasts, unit economics, commitment strategy and a monthly review process.

# Health Informatics Roadmap

*Shelf 14: Domain Specialisations · branch `health-informatics` · prefix `health`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- How healthcare works comes first; health software fails when it ignores clinical workflows.
- Data standards (HL7, FHIR, SNOMED CT, DICOM) are core, because interoperability is the main technical problem in health IT.
- Privacy and regulation come early, since patient data has the strictest rules of any domain.
- India's digital health stack (ABDM) is included alongside international standards for this audience.
- Clinical AI is covered with its regulatory status (software as a medical device).

---

## Stage 1: Healthcare Foundations

### Parent Block: How Healthcare Works
- **Block ID:** `block-healthcare-basics`
- **Type:** Core
- **Description:** The systems, people and workflows health software serves.
- **Sub-blocks:**
  - `Healthcare systems & payers` | **Sub-block ID:** `concept-healthcare-systems` | **Status:** Required
  - `Clinical workflows` | **Sub-block ID:** `concept-clinical-workflows` | **Status:** Required
  - `Medical terminology` | **Sub-block ID:** `concept-medical-terminology` | **Status:** Required

### Parent Block: Privacy & Regulation
- **Block ID:** `block-health-privacy`
- **Type:** Core
- **Description:** The rules for patient data.
- **Sub-blocks:**
  - `HIPAA` | **Sub-block ID:** `concept-hipaa` | **Status:** Required
  - `Data protection laws (GDPR, India's DPDP Act)` | **Sub-block ID:** `concept-data-protection-laws` | **Status:** Required | **Shared with:** 1 other branch
  - `De-identification & anonymisation` | **Sub-block ID:** `concept-de-identification` | **Status:** Required

---

## Stage 2: Health Data Standards

### Parent Block: Interoperability Standards
- **Block ID:** `block-health-data-standards`
- **Type:** Core
- **Description:** How health systems exchange data.
- **Sub-blocks:**
  - `HL7 v2` | **Sub-block ID:** `concept-hl7-v2` | **Status:** Required
  - `FHIR` | **Sub-block ID:** `concept-fhir` | **Status:** Required
  - `Clinical terminologies (SNOMED CT, ICD, LOINC)` | **Sub-block ID:** `concept-clinical-terminologies` | **Status:** Required
  - `DICOM imaging` | **Sub-block ID:** `concept-dicom` | **Status:** Required

### Parent Block: Electronic Health Records
- **Block ID:** `block-ehr-systems`
- **Type:** Core
- **Description:** The core system of a hospital.
- **Sub-blocks:**
  - `Electronic health records` | **Sub-block ID:** `concept-ehr` | **Status:** Required
  - `EHR platforms (Epic, Oracle Health, OpenMRS)` | **Sub-block ID:** `tool-ehr-platforms` | **Status:** Required
  - `India's ABDM & health IDs` | **Sub-block ID:** `concept-abdm` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-health-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a small app that reads and writes patient records on a public FHIR test server.

---

## Stage 3: Health Data & Analytics

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, de, ae, dba, finops, lowcode, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: BI & Dashboards
- **Block ID:** `block-bi-tools`
- **Type:** Core
- **Description:** Self-serve dashboards that people actually use.
- **Shared with:** da, ae, finops
- **Sub-blocks:**
  - `Power BI` | **Sub-block ID:** `tool-power-bi` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Tableau` | **Sub-block ID:** `tool-tableau` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Looker Studio` | **Sub-block ID:** `tool-looker-studio` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Dashboard design` | **Sub-block ID:** `concept-dashboard-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Dimensional modeling (star schema)` | **Sub-block ID:** `concept-dimensional-modeling` | **Status:** Required | **Shared with:** 4 other branches
  - `Calculated measures (DAX, LOD)` | **Sub-block ID:** `concept-dax-calculations` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Clinical Analytics
- **Block ID:** `block-clinical-analytics`
- **Type:** Core
- **Description:** Use health data to improve care.
- **Sub-blocks:**
  - `Clinical data analysis` | **Sub-block ID:** `concept-clinical-data-analysis` | **Status:** Required
  - `Population health metrics` | **Sub-block ID:** `concept-population-health` | **Status:** Required
  - `Real-world evidence` | **Sub-block ID:** `concept-real-world-evidence` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-health-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Analyse a public de-identified clinical dataset (e.g. MIMIC demo) and build a dashboard of quality-of-care measures.

---

## Stage 4: Digital Health & AI

### Parent Block: Digital Health Products
- **Block ID:** `block-digital-health`
- **Type:** Core
- **Description:** Software that patients and clinicians use directly.
- **Sub-blocks:**
  - `Telehealth & digital health apps` | **Sub-block ID:** `concept-telehealth` | **Status:** Required
  - `Software as a Medical Device (SaMD)` | **Sub-block ID:** `concept-samd` | **Status:** Required
  - `IEC 62304` | **Sub-block ID:** `concept-iec-62304` | **Status:** Optional

### Parent Block: Clinical AI
- **Block ID:** `block-clinical-ai`
- **Type:** Optional
- **Description:** AI in diagnosis, imaging and documentation.
- **Sub-blocks:**
  - `Machine Learning Fundamentals` | **Sub-block ID:** `block-ml-fundamentals` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches
  - `Medical imaging AI` | **Sub-block ID:** `concept-medical-imaging-ai` | **Status:** Required
  - `LLMs in clinical settings & their risks` | **Sub-block ID:** `concept-clinical-llm-safety` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-health-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design a FHIR-based app for a real clinical workflow, with a privacy assessment and a regulatory classification.

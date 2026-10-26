# Governance, Risk & Compliance (GRC) Roadmap

*Shelf 7: Cybersecurity · branch `governance-risk-and-compliance-grc` · prefix `grc`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Security fundamentals come first; GRC people must understand the controls they assess.
- Risk management comes before frameworks, because frameworks are ways of managing risk.
- Major frameworks and laws (ISO 27001, SOC 2, GDPR, India's DPDP Act) each get named items, since jobs ask for them by name.
- AI governance is included because AI regulation now affects most organisations.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, dfir, malware, appsec, cloudsec, netsec, cti, ot
- **Sub-blocks:**
  - `CIA triad` | **Sub-block ID:** `concept-cia-triad` | **Status:** Required | **Shared with:** 9 other branches
  - `Threats, vulnerabilities & risk` | **Sub-block ID:** `concept-threats-vulnerabilities-risk` | **Status:** Required | **Shared with:** 9 other branches
  - `Authentication vs authorization` | **Sub-block ID:** `concept-authn-authz` | **Status:** Required | **Shared with:** 9 other branches
  - `Defense in depth` | **Sub-block ID:** `concept-defense-in-depth` | **Status:** Required | **Shared with:** 9 other branches
  - `Cryptography basics (hashing, symmetric, asymmetric)` | **Sub-block ID:** `concept-cryptography-basics` | **Status:** Required | **Shared with:** 11 other branches
  - `Security frameworks (NIST CSF, CIS Controls)` | **Sub-block ID:** `concept-security-frameworks` | **Status:** Required | **Shared with:** 10 other branches

---

## Stage 2: Governance & Risk

### Parent Block: Security Governance
- **Block ID:** `block-grc-governance`
- **Type:** Core
- **Description:** Decide how security is run and who is accountable.
- **Sub-blocks:**
  - `Security policies & standards` | **Sub-block ID:** `concept-security-policies` | **Status:** Required
  - `Security roles & responsibilities` | **Sub-block ID:** `concept-security-roles` | **Status:** Required
  - `Security awareness training` | **Sub-block ID:** `concept-security-awareness` | **Status:** Required

### Parent Block: Risk Management
- **Block ID:** `block-risk-management`
- **Type:** Core
- **Description:** Identify, measure and treat risk.
- **Sub-blocks:**
  - `Risk assessment & treatment` | **Sub-block ID:** `concept-risk-assessment` | **Status:** Required
  - `Risk registers` | **Sub-block ID:** `concept-risk-registers` | **Status:** Required
  - `Third-party & vendor risk` | **Sub-block ID:** `concept-third-party-risk` | **Status:** Required
  - `Business continuity planning` | **Sub-block ID:** `concept-business-continuity` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-grc-beginner-projects`
- **Type:** Checkpoint
- **Description:** Run a risk assessment for a small (real or fictional) business and write its first three security policies.

---

## Stage 3: Compliance

### Parent Block: Frameworks & Standards
- **Block ID:** `block-compliance-frameworks`
- **Type:** Core
- **Description:** The frameworks organisations are certified against.
- **Sub-blocks:**
  - `ISO 27001` | **Sub-block ID:** `concept-iso-27001` | **Status:** Required
  - `SOC 2` | **Sub-block ID:** `concept-soc-2` | **Status:** Required
  - `Security frameworks (NIST CSF, CIS Controls)` | **Sub-block ID:** `concept-security-frameworks` | **Status:** Required | **Shared with:** 10 other branches
  - `PCI DSS` | **Sub-block ID:** `concept-pci-dss` | **Status:** Optional

### Parent Block: Privacy & Data Protection Law
- **Block ID:** `block-privacy-laws`
- **Type:** Core
- **Description:** Rules for handling personal data.
- **Sub-blocks:**
  - `Data protection laws (GDPR, India's DPDP Act)` | **Sub-block ID:** `concept-data-protection-laws` | **Status:** Required | **Shared with:** 1 other branch
  - `Privacy by design` | **Sub-block ID:** `concept-privacy-by-design` | **Status:** Required
  - `Data ethics & privacy` | **Sub-block ID:** `concept-data-ethics-privacy` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Audits & Evidence
- **Block ID:** `block-audits`
- **Type:** Core
- **Description:** Prove that controls work.
- **Sub-blocks:**
  - `Internal audits` | **Sub-block ID:** `concept-internal-audits` | **Status:** Required
  - `Control testing & evidence collection` | **Sub-block ID:** `concept-control-testing` | **Status:** Required
  - `GRC platforms (Vanta, Drata, ServiceNow GRC)` | **Sub-block ID:** `tool-grc-platforms` | **Status:** Required

---

## Stage 4: AI Governance

### Parent Block: AI Governance
- **Block ID:** `block-ai-governance`
- **Type:** Core
- **Description:** Govern how an organisation builds and uses AI.
- **Sub-blocks:**
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `ISO/IEC 42001 AI management systems` | **Sub-block ID:** `concept-iso-42001` | **Status:** Required
  - `Model cards & documentation` | **Sub-block ID:** `concept-model-cards` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-grc-advanced-projects`
- **Type:** Checkpoint
- **Description:** Prepare a mock ISO 27001 or SOC 2 readiness assessment: scope, risk assessment, control mapping, gaps and an evidence plan.

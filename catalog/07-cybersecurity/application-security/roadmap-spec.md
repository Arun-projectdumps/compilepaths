# Application Security Roadmap

*Shelf 7: Cybersecurity · branch `application-security` · prefix `appsec`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- AppSec assumes you can build software; the path starts with how web apps and authentication work.
- Threat modeling comes before testing, so effort goes to the riskiest parts of a design.
- Secure coding comes before security testing, since prevention is cheaper than detection.
- Testing tools are shared with DevSecOps (SAST, SCA, DAST), so both branches carry progress.
- Running an AppSec programme (champions, vulnerability management) is the senior end of the role.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, dfir, malware, cloudsec, netsec, cti, grc, ot
- **Sub-blocks:**
  - `CIA triad` | **Sub-block ID:** `concept-cia-triad` | **Status:** Required | **Shared with:** 9 other branches
  - `Threats, vulnerabilities & risk` | **Sub-block ID:** `concept-threats-vulnerabilities-risk` | **Status:** Required | **Shared with:** 9 other branches
  - `Authentication vs authorization` | **Sub-block ID:** `concept-authn-authz` | **Status:** Required | **Shared with:** 9 other branches
  - `Defense in depth` | **Sub-block ID:** `concept-defense-in-depth` | **Status:** Required | **Shared with:** 9 other branches
  - `Cryptography basics (hashing, symmetric, asymmetric)` | **Sub-block ID:** `concept-cryptography-basics` | **Status:** Required | **Shared with:** 11 other branches
  - `Security frameworks (NIST CSF, CIS Controls)` | **Sub-block ID:** `concept-security-frameworks` | **Status:** Required | **Shared with:** 10 other branches

### Parent Block: Authentication
- **Block ID:** `block-authentication`
- **Type:** Core
- **Description:** Log users in safely and keep sessions secure.
- **Shared with:** fe, be, fs
- **Sub-blocks:**
  - `Sessions & cookies` | **Sub-block ID:** `concept-sessions-cookies` | **Status:** Required | **Shared with:** 3 other branches
  - `JWT` | **Sub-block ID:** `concept-jwt` | **Status:** Required | **Shared with:** 3 other branches
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Auth providers (Auth.js, Clerk, Supabase Auth)` | **Sub-block ID:** `tool-auth-providers` | **Status:** Optional | **Shared with:** 3 other branches

### Parent Block: How Web Apps Work
- **Block ID:** `block-appsec-web-basics`
- **Type:** Core
- **Description:** Taught in full in the Backend branch.
- **Sub-blocks:**
  - `API Design` | **Sub-block ID:** `block-be-api-design` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `CORS` | **Sub-block ID:** `concept-cors` | **Status:** Required | **Shared with:** 3 other branches
  - `Content Security Policy` | **Sub-block ID:** `concept-csp` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Design & Code

### Parent Block: Threat Modeling
- **Block ID:** `block-threat-modeling-block`
- **Type:** Core
- **Description:** Find design weaknesses before they are built.
- **Sub-blocks:**
  - `Threat modeling` | **Sub-block ID:** `concept-threat-modeling` | **Status:** Required | **Shared with:** 1 other branch
  - `STRIDE` | **Sub-block ID:** `concept-stride` | **Status:** Required
  - `Attack trees & data-flow diagrams` | **Sub-block ID:** `concept-attack-trees` | **Status:** Required

### Parent Block: Secure Coding
- **Block ID:** `block-secure-coding`
- **Type:** Core
- **Description:** Write code that resists common attacks.
- **Sub-blocks:**
  - `Input validation & output encoding` | **Sub-block ID:** `concept-input-validation` | **Status:** Required
  - `Password hashing (bcrypt, Argon2)` | **Sub-block ID:** `concept-password-hashing` | **Status:** Required | **Shared with:** 3 other branches
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `Dependency & supply-chain safety` | **Sub-block ID:** `concept-dependency-security` | **Status:** Required | **Shared with:** 4 other branches
  - `Secure code review` | **Sub-block ID:** `concept-secure-code-review` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-appsec-beginner-projects`
- **Type:** Checkpoint
- **Description:** Threat-model a small web app you built, fix the top risks you find, and document each fix.

---

## Stage 3: Testing

### Parent Block: Web Application Security Testing
- **Block ID:** `block-web-security-testing`
- **Type:** Core
- **Description:** Find the common web weaknesses so they can be fixed.
- **Shared with:** pentest
- **Sub-blocks:**
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches
  - `Burp Suite` | **Sub-block ID:** `tool-burp-suite` | **Status:** Required | **Shared with:** 1 other branch
  - `API security testing` | **Sub-block ID:** `concept-api-security-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `OWASP Web Security Testing Guide` | **Sub-block ID:** `concept-owasp-testing-guide` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Security Testing Tools
- **Block ID:** `block-appsec-testing`
- **Type:** Core
- **Description:** Automate finding vulnerabilities in code and running apps.
- **Sub-blocks:**
  - `Static analysis (SAST)` | **Sub-block ID:** `concept-sast` | **Status:** Required | **Shared with:** 1 other branch
  - `Dependency scanning (SCA)` | **Sub-block ID:** `concept-sca-dependency-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Secret scanning` | **Sub-block ID:** `concept-secret-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Automated security scans (DAST)` | **Sub-block ID:** `concept-dast-basics` | **Status:** Required | **Shared with:** 2 other branches
  - `Semgrep` | **Sub-block ID:** `tool-semgrep` | **Status:** Required | **Shared with:** 1 other branch
  - `OWASP ZAP` | **Sub-block ID:** `tool-owasp-zap` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-appsec-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Add SAST, SCA and DAST to a project's CI, triage the results and fix or document every high finding.

---

## Stage 4: Programme & AI

### Parent Block: Running an AppSec Programme
- **Block ID:** `block-appsec-program`
- **Type:** Core
- **Description:** Scale security across many teams.
- **Sub-blocks:**
  - `Secure software development lifecycle` | **Sub-block ID:** `concept-secure-sdlc` | **Status:** Required | **Shared with:** 1 other branch
  - `Security champions` | **Sub-block ID:** `concept-security-champions` | **Status:** Required
  - `Risk-based prioritisation` | **Sub-block ID:** `concept-risk-based-prioritization` | **Status:** Required | **Shared with:** 1 other branch
  - `Bug bounty & disclosure programmes` | **Sub-block ID:** `concept-bug-bounty-programs` | **Status:** Required

### Parent Block: AI & LLM Security
- **Block ID:** `block-ai-security`
- **Type:** Core
- **Description:** Defend the new risks that AI systems bring.
- **Shared with:** pentest, cloudsec
- **Sub-blocks:**
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches
  - `OWASP Top 10 for LLM applications` | **Sub-block ID:** `concept-owasp-llm-top-10` | **Status:** Required | **Shared with:** 2 other branches
  - `Guardrails & monitoring for AI systems` | **Sub-block ID:** `concept-ai-guardrails-security` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-appsec-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design an AppSec programme for a 50-developer company: threat modeling process, tooling, champions and metrics.

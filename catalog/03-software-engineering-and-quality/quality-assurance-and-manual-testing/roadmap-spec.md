# Quality Assurance & Manual Testing Roadmap

*Shelf 3: Software Engineering & Quality · branch `quality-assurance-and-manual-testing` · prefix `qa`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- No coding is needed. The path starts with how the web works and how software is built, because you cannot test what you do not understand.
- Test design techniques (boundary values, equivalence classes) come before test types, since they are how good test cases are written for any type.
- Bug reporting is its own stage: a clear, reproducible report is the main thing a tester delivers.
- Testing fundamentals and AI in testing are the same blocks as the SDET branch, so moving into automation later keeps that progress.
- Automation is introduced at the end as optional, as a bridge to the Test Automation (SDET) branch.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, devops, sre, cloud, sysadmin
- **Sub-blocks:**
  - `How does the internet work?` | **Sub-block ID:** `concept-how-internet-works` | **Status:** Required | **Shared with:** 12 other branches
  - `What is HTTP/HTTPS?` | **Sub-block ID:** `concept-http` | **Status:** Required | **Shared with:** 12 other branches
  - `DNS & domain names` | **Sub-block ID:** `concept-dns` | **Status:** Required | **Shared with:** 12 other branches
  - `What is hosting?` | **Sub-block ID:** `concept-hosting` | **Status:** Required | **Shared with:** 12 other branches
  - `Browsers & how they work` | **Sub-block ID:** `concept-browsers` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Testing Fundamentals
- **Block ID:** `block-testing-fundamentals`
- **Type:** Core
- **Description:** Why we test, how testing fits into building software, and the levels of testing.
- **Shared with:** sdet
- **Sub-blocks:**
  - `The seven testing principles` | **Sub-block ID:** `concept-testing-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `SDLC & STLC` | **Sub-block ID:** `concept-sdlc-stlc` | **Status:** Required | **Shared with:** 1 other branch
  - `Verification vs validation` | **Sub-block ID:** `concept-verification-validation` | **Status:** Required | **Shared with:** 1 other branch
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Integration testing` | **Sub-block ID:** `concept-integration-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `System testing` | **Sub-block ID:** `concept-system-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `User acceptance testing (UAT)` | **Sub-block ID:** `concept-acceptance-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Technical Basics for Testers
- **Block ID:** `block-qa-tech-basics`
- **Type:** Core
- **Description:** The technical skills that make a tester faster and more credible.
- **Sub-blocks:**
  - `Browser DevTools` | **Sub-block ID:** `concept-browser-devtools` | **Status:** Required
  - `HTTP methods & status codes` | **Sub-block ID:** `concept-http-status-codes` | **Status:** Required
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Emulators, simulators & real devices` | **Sub-block ID:** `concept-emulators-devices` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 2: Test Design

### Parent Block: Test Design Techniques
- **Block ID:** `block-test-design-techniques`
- **Type:** Core
- **Description:** Write few test cases that find many bugs.
- **Sub-blocks:**
  - `Equivalence partitioning` | **Sub-block ID:** `concept-equivalence-partitioning` | **Status:** Required
  - `Boundary value analysis` | **Sub-block ID:** `concept-boundary-value-analysis` | **Status:** Required
  - `Decision tables` | **Sub-block ID:** `concept-decision-tables` | **Status:** Required
  - `State transition testing` | **Sub-block ID:** `concept-state-transition-testing` | **Status:** Required
  - `Exploratory testing` | **Sub-block ID:** `concept-exploratory-testing` | **Status:** Required
  - `Error guessing` | **Sub-block ID:** `concept-error-guessing` | **Status:** Required

### Parent Block: Test Documentation
- **Block ID:** `block-test-documentation`
- **Type:** Core
- **Description:** Plan testing and show what was covered.
- **Sub-blocks:**
  - `Test plans & strategy` | **Sub-block ID:** `concept-test-plans` | **Status:** Required
  - `Test cases & scenarios` | **Sub-block ID:** `concept-test-cases-scenarios` | **Status:** Required
  - `Requirements traceability matrix` | **Sub-block ID:** `concept-traceability-matrix` | **Status:** Required
  - `Test summary reports` | **Sub-block ID:** `concept-test-reports` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-qa-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write a test plan and about 30 test cases for a real web app (e.g. an online store), run them and log the results.

---

## Stage 3: Types of Testing

### Parent Block: Functional Testing
- **Block ID:** `block-functional-testing`
- **Type:** Core
- **Description:** Check that features do what they should.
- **Sub-blocks:**
  - `Smoke & sanity testing` | **Sub-block ID:** `concept-smoke-sanity` | **Status:** Required
  - `Regression testing` | **Sub-block ID:** `concept-regression-testing` | **Status:** Required
  - `Cross-browser testing` | **Sub-block ID:** `concept-cross-browser-testing` | **Status:** Required
  - `Mobile app testing` | **Sub-block ID:** `concept-mobile-app-testing` | **Status:** Required
  - `Localization testing` | **Sub-block ID:** `concept-localization-testing` | **Status:** Optional

### Parent Block: Non-Functional Testing
- **Block ID:** `block-non-functional-testing`
- **Type:** Core
- **Description:** Check speed, usability, accessibility and basic security.
- **Sub-blocks:**
  - `Load testing` | **Sub-block ID:** `concept-load-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Usability testing` | **Sub-block ID:** `concept-usability-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `WCAG guidelines` | **Sub-block ID:** `concept-wcag` | **Status:** Required | **Shared with:** 4 other branches
  - `Screen reader testing` | **Sub-block ID:** `concept-screen-reader-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: API Testing
- **Block ID:** `block-manual-api-testing`
- **Type:** Core
- **Description:** Test the layer under the UI.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `API testing` | **Sub-block ID:** `concept-api-testing` | **Status:** Required | **Shared with:** 2 other branches
  - `Postman / Bruno` | **Sub-block ID:** `tool-postman-bruno` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 4: Defects & Tools

### Parent Block: Defect Management
- **Block ID:** `block-defect-management`
- **Type:** Core
- **Description:** Report bugs so developers can fix them fast.
- **Sub-blocks:**
  - `Writing clear, reproducible bug reports` | **Sub-block ID:** `concept-bug-reports` | **Status:** Required
  - `Severity vs priority` | **Sub-block ID:** `concept-severity-priority` | **Status:** Required
  - `Defect lifecycle` | **Sub-block ID:** `concept-defect-lifecycle` | **Status:** Required
  - `Root cause analysis` | **Sub-block ID:** `concept-root-cause-analysis` | **Status:** Required

### Parent Block: QA Tools
- **Block ID:** `block-qa-tools`
- **Type:** Core
- **Description:** Where tests, bugs and evidence are tracked.
- **Sub-blocks:**
  - `Jira` | **Sub-block ID:** `tool-jira` | **Status:** Recommended | **Shared with:** 2 other branches
  - `TestRail` | **Sub-block ID:** `tool-testrail` | **Status:** Alternative
  - `Screenshots, recordings & logs as evidence` | **Sub-block ID:** `concept-screen-recording-evidence` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-qa-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Run a full test cycle on an open-source app: plan, cases, execution, bug reports filed upstream and a summary report.

---

## Stage 5: QA in a Team

### Parent Block: QA in Agile Teams
- **Block ID:** `block-qa-in-agile`
- **Type:** Core
- **Description:** Test continuously alongside developers instead of at the end.
- **Sub-blocks:**
  - `Shift-left testing` | **Sub-block ID:** `concept-shift-left` | **Status:** Required | **Shared with:** 1 other branch
  - `Test estimation` | **Sub-block ID:** `concept-test-estimation` | **Status:** Required
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Release testing & sign-off` | **Sub-block ID:** `concept-release-signoff` | **Status:** Required
  - `Risk-based testing` | **Sub-block ID:** `concept-risk-based-testing` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-qa-advanced-projects`
- **Type:** Checkpoint
- **Description:** Own testing for a release of an open-source project: risk-based plan, exploratory sessions, regression and accessibility passes.

---

## Stage 6: Going Further

### Parent Block: AI in Testing
- **Block ID:** `block-ai-in-testing`
- **Type:** Optional
- **Description:** Use AI to speed up test design, and learn to test AI features themselves.
- **Shared with:** sdet
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI-assisted test design & generation` | **Sub-block ID:** `concept-ai-test-generation` | **Status:** Required | **Shared with:** 1 other branch
  - `Testing AI/LLM features (non-deterministic output)` | **Sub-block ID:** `concept-testing-llm-features` | **Status:** Required | **Shared with:** 1 other branch
  - `Self-healing locators` | **Sub-block ID:** `concept-self-healing-tests` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Intro to Test Automation
- **Block ID:** `block-intro-to-automation`
- **Type:** Optional
- **Description:** A first look at automation, leading into the SDET branch.
- **Sub-blocks:**
  - `Deciding what to automate` | **Sub-block ID:** `concept-what-to-automate` | **Status:** Required
  - `Playwright` | **Sub-block ID:** `tool-playwright` | **Status:** Required | **Shared with:** 4 other branches
  - `Selenium` | **Sub-block ID:** `tool-selenium` | **Status:** Required | **Shared with:** 1 other branch

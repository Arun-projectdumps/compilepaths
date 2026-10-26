# Test Automation (SDET) Roadmap

*Shelf 3: Software Engineering & Quality · branch `test-automation-sdet` · prefix `sdet`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Testing fundamentals come first and are the same block as the QA branch: automation multiplies good test design, it does not replace it.
- A real programming language and unit testing come before UI automation, because good test frameworks are good code.
- UI automation is followed straight away by test architecture (page objects, test data, parallel runs), which is where most frameworks fail.
- API and contract testing come before CI because fast, reliable lower-level tests are what make a pipeline trustworthy.
- Quality strategy (test pyramid, flaky tests, metrics) is last: it needs experience of all the layers below.

---

## Stage 1: Foundations

### Parent Block: Testing Fundamentals
- **Block ID:** `block-testing-fundamentals`
- **Type:** Core
- **Description:** Why we test, how testing fits into building software, and the levels of testing.
- **Shared with:** qa
- **Sub-blocks:**
  - `The seven testing principles` | **Sub-block ID:** `concept-testing-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `SDLC & STLC` | **Sub-block ID:** `concept-sdlc-stlc` | **Status:** Required | **Shared with:** 1 other branch
  - `Verification vs validation` | **Sub-block ID:** `concept-verification-validation` | **Status:** Required | **Shared with:** 1 other branch
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Integration testing` | **Sub-block ID:** `concept-integration-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `System testing` | **Sub-block ID:** `concept-system-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `User acceptance testing (UAT)` | **Sub-block ID:** `concept-acceptance-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Programming Language
- **Block ID:** `block-sdet-language`
- **Type:** Choice
- **Description:** One language to write tests and frameworks in.
- **Sub-blocks:**
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Recommended | **Shared with:** 6 other branches
  - `TypeScript` | **Sub-block ID:** `block-typescript` | **Status:** Recommended | **Linked block** | **Shared with:** 5 other branches
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Alternative | **Shared with:** 40 other branches
  - `C#` | **Sub-block ID:** `tool-csharp` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Object-oriented programming (encapsulation, inheritance, polymorphism)` | **Sub-block ID:** `concept-oop-principles` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Code-Level Testing

### Parent Block: Unit Testing in Code
- **Block ID:** `block-sdet-unit-testing`
- **Type:** Core
- **Description:** Test code directly, fast and in isolation.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `JUnit` | **Sub-block ID:** `tool-junit` | **Status:** Alternative | **Shared with:** 1 other branch
  - `pytest` | **Sub-block ID:** `tool-pytest` | **Status:** Alternative
  - `Vitest` | **Sub-block ID:** `tool-vitest` | **Status:** Alternative | **Shared with:** 2 other branches
  - `Mocks, stubs & fakes` | **Sub-block ID:** `concept-test-doubles` | **Status:** Required
  - `Test-driven development` | **Sub-block ID:** `concept-tdd` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-sdet-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write a unit-tested library (e.g. a shopping-cart price calculator) using TDD, with more than 90% coverage.

---

## Stage 3: UI Automation

### Parent Block: Web UI Automation
- **Block ID:** `block-web-ui-automation`
- **Type:** Core
- **Description:** Drive a real browser like a user would.
- **Sub-blocks:**
  - `Locators & selectors` | **Sub-block ID:** `concept-locators-selectors` | **Status:** Required
  - `Waits & flaky tests` | **Sub-block ID:** `concept-waits-flakiness` | **Status:** Required
  - `Playwright` | **Sub-block ID:** `tool-playwright` | **Status:** Recommended | **Shared with:** 4 other branches
  - `Selenium` | **Sub-block ID:** `tool-selenium` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Cypress` | **Sub-block ID:** `tool-cypress` | **Status:** Alternative | **Shared with:** 1 other branch
  - `WebdriverIO` | **Sub-block ID:** `tool-webdriverio` | **Status:** Optional

### Parent Block: Test Framework Design
- **Block ID:** `block-test-framework-design`
- **Type:** Core
- **Description:** Structure tests so they stay fast and maintainable.
- **Sub-blocks:**
  - `Page object model` | **Sub-block ID:** `concept-page-object-model` | **Status:** Required
  - `Test data management` | **Sub-block ID:** `concept-test-data-management` | **Status:** Required
  - `Fixtures, setup & teardown` | **Sub-block ID:** `concept-fixtures-setup` | **Status:** Required
  - `Parallel test execution` | **Sub-block ID:** `concept-parallel-execution` | **Status:** Required
  - `Test reports (Allure, HTML)` | **Sub-block ID:** `concept-test-reporting` | **Status:** Required

### Parent Block: Mobile Test Automation
- **Block ID:** `block-mobile-automation`
- **Type:** Optional
- **Description:** Automate native and cross-platform apps.
- **Sub-blocks:**
  - `Appium` | **Sub-block ID:** `tool-appium` | **Status:** Required
  - `Maestro` | **Sub-block ID:** `tool-maestro` | **Status:** Required | **Shared with:** 2 other branches
  - `Espresso` | **Sub-block ID:** `tool-espresso` | **Status:** Required | **Shared with:** 1 other branch
  - `XCUITest` | **Sub-block ID:** `tool-xcuitest` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 4: API & Contract Testing

### Parent Block: API Test Automation
- **Block ID:** `block-api-automation`
- **Type:** Core
- **Description:** Test services directly, faster and more reliably than through the UI.
- **Sub-blocks:**
  - `API testing` | **Sub-block ID:** `concept-api-testing` | **Status:** Required | **Shared with:** 2 other branches
  - `REST Assured` | **Sub-block ID:** `tool-rest-assured` | **Status:** Alternative
  - `Postman / Bruno` | **Sub-block ID:** `tool-postman-bruno` | **Status:** Alternative | **Shared with:** 2 other branches
  - `Schema validation` | **Sub-block ID:** `concept-schema-validation` | **Status:** Required
  - `Contract testing (Pact)` | **Sub-block ID:** `concept-contract-testing` | **Status:** Required

### Parent Block: Behaviour-Driven Development
- **Block ID:** `block-bdd`
- **Type:** Optional
- **Description:** Write tests in a language the whole team can read.
- **Sub-blocks:**
  - `BDD & Gherkin` | **Sub-block ID:** `concept-bdd-gherkin` | **Status:** Required
  - `Cucumber` | **Sub-block ID:** `tool-cucumber` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-sdet-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a Playwright framework with page objects plus an API test suite for a demo shop, both running on every push.

---

## Stage 5: Tests in CI/CD

### Parent Block: Tests in CI/CD
- **Block ID:** `block-test-pipelines`
- **Type:** Core
- **Description:** Run the right tests automatically at the right time.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Recommended | **Shared with:** 13 other branches
  - `Jenkins` | **Sub-block ID:** `tool-jenkins` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches
  - `Test environments & data seeding` | **Sub-block ID:** `concept-test-environments` | **Status:** Required
  - `Mocking external services` | **Sub-block ID:** `concept-service-virtualization` | **Status:** Required

### Parent Block: Performance, Visual & Accessibility Automation
- **Block ID:** `block-non-functional-automation`
- **Type:** Core
- **Description:** Automate the checks beyond functionality.
- **Sub-blocks:**
  - `Load testing` | **Sub-block ID:** `concept-load-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `k6` | **Sub-block ID:** `tool-k6` | **Status:** Recommended | **Shared with:** 1 other branch
  - `JMeter` | **Sub-block ID:** `tool-jmeter` | **Status:** Alternative
  - `Visual regression testing` | **Sub-block ID:** `concept-visual-regression` | **Status:** Required
  - `axe-core (accessibility)` | **Sub-block ID:** `tool-axe-core` | **Status:** Required
  - `Automated security scans (DAST)` | **Sub-block ID:** `concept-dast-basics` | **Status:** Optional | **Shared with:** 2 other branches

---

## Stage 6: Quality Engineering

### Parent Block: Quality Strategy
- **Block ID:** `block-quality-strategy`
- **Type:** Core
- **Description:** Decide what to test, where, and how to know it is working.
- **Sub-blocks:**
  - `Test pyramid & testing trophy` | **Sub-block ID:** `concept-test-pyramid` | **Status:** Required
  - `Shift-left testing` | **Sub-block ID:** `concept-shift-left` | **Status:** Required | **Shared with:** 1 other branch
  - `Managing flaky tests` | **Sub-block ID:** `concept-flaky-test-management` | **Status:** Required
  - `Quality metrics & coverage` | **Sub-block ID:** `concept-quality-metrics` | **Status:** Required
  - `Chaos engineering` | **Sub-block ID:** `concept-chaos-engineering` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, desktop, ml, aie, devops, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: AI in Testing
- **Block ID:** `block-ai-in-testing`
- **Type:** Optional
- **Description:** Use AI to speed up test design, and learn to test AI features themselves.
- **Shared with:** qa
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI-assisted test design & generation` | **Sub-block ID:** `concept-ai-test-generation` | **Status:** Required | **Shared with:** 1 other branch
  - `Testing AI/LLM features (non-deterministic output)` | **Sub-block ID:** `concept-testing-llm-features` | **Status:** Required | **Shared with:** 1 other branch
  - `Self-healing locators` | **Sub-block ID:** `concept-self-healing-tests` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-sdet-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design the test strategy for a microservice app: unit, contract, API, UI and load tests in one pipeline, with flaky-test tracking.

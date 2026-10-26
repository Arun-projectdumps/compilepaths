# Software Architecture Roadmap

*Shelf 3: Software Engineering & Quality · branch `software-architecture` · prefix `arch`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- This branch assumes you already build software (any Shelf 1 branch); it starts at code-level design because good architecture grows from good modules.
- Design principles and patterns come before architecture styles: styles like hexagonal or microservices are those same principles applied at a larger scale.
- Quality attributes (scalability, availability, security) sit in the middle, because every architecture decision is a trade-off between them.
- Documenting and communicating decisions (C4, ADRs, design docs) is a full stage: an architecture nobody understands does not get built.
- Shelf 1 and 2 concepts (REST, caching, CAP theorem, observability) reuse their IDs, so what you learned as a developer already counts here.

---

## Stage 1: Code-Level Design

### Parent Block: Design Principles
- **Block ID:** `block-design-principles`
- **Type:** Core
- **Description:** The rules of thumb that keep code easy to change.
- **Sub-blocks:**
  - `Object-oriented programming (encapsulation, inheritance, polymorphism)` | **Sub-block ID:** `concept-oop-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `SOLID principles` | **Sub-block ID:** `concept-solid-principles` | **Status:** Required
  - `DRY, KISS & YAGNI` | **Sub-block ID:** `concept-dry-kiss-yagni` | **Status:** Required
  - `Coupling & cohesion` | **Sub-block ID:** `concept-coupling-cohesion` | **Status:** Required
  - `Separation of concerns` | **Sub-block ID:** `concept-separation-of-concerns` | **Status:** Required
  - `Composition over inheritance` | **Sub-block ID:** `concept-composition-over-inheritance` | **Status:** Required

### Parent Block: Design Patterns
- **Block ID:** `block-design-patterns`
- **Type:** Core
- **Description:** Proven solutions to recurring design problems.
- **Sub-blocks:**
  - `Creational patterns (factory, builder, singleton)` | **Sub-block ID:** `concept-creational-patterns` | **Status:** Required
  - `Structural patterns (adapter, decorator, facade)` | **Sub-block ID:** `concept-structural-patterns` | **Status:** Required
  - `Behavioural patterns (strategy, observer, command)` | **Sub-block ID:** `concept-behavioral-patterns` | **Status:** Required
  - `Anti-patterns` | **Sub-block ID:** `concept-anti-patterns` | **Status:** Required

### Parent Block: Clean Code & Refactoring
- **Block ID:** `block-clean-code-refactoring`
- **Type:** Core
- **Description:** Keep a codebase healthy as it grows.
- **Sub-blocks:**
  - `Readable code & naming` | **Sub-block ID:** `concept-readable-code` | **Status:** Required
  - `Code smells` | **Sub-block ID:** `concept-code-smells` | **Status:** Required
  - `Refactoring techniques` | **Sub-block ID:** `concept-refactoring-techniques` | **Status:** Required
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches
  - `Managing technical debt` | **Sub-block ID:** `concept-technical-debt` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Architecture Styles

### Parent Block: Architecture Styles
- **Block ID:** `block-architecture-styles`
- **Type:** Core
- **Description:** The main ways to structure a whole application.
- **Shared with:** carch
- **Sub-blocks:**
  - `Layered (n-tier) architecture` | **Sub-block ID:** `concept-layered-architecture` | **Status:** Required
  - `Hexagonal & clean architecture` | **Sub-block ID:** `concept-hexagonal-clean-architecture` | **Status:** Required
  - `Monolith vs microservices` | **Sub-block ID:** `concept-monolith-vs-microservices` | **Status:** Required | **Shared with:** 1 other branch
  - `Modular monolith` | **Sub-block ID:** `concept-modular-monolith` | **Status:** Required
  - `Event-driven design` | **Sub-block ID:** `concept-event-driven` | **Status:** Required | **Shared with:** 3 other branches
  - `Serverless functions` | **Sub-block ID:** `concept-serverless` | **Status:** Required | **Shared with:** 3 other branches
  - `Plugin & extension systems` | **Sub-block ID:** `concept-plugin-architecture` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Domain-Driven Design
- **Block ID:** `block-domain-driven-design`
- **Type:** Core
- **Description:** Shape the software around the business it serves.
- **Sub-blocks:**
  - `Ubiquitous language` | **Sub-block ID:** `concept-ubiquitous-language` | **Status:** Required
  - `Bounded contexts & context mapping` | **Sub-block ID:** `concept-bounded-contexts` | **Status:** Required
  - `Entities, value objects & aggregates` | **Sub-block ID:** `concept-aggregates-entities` | **Status:** Required
  - `Domain events` | **Sub-block ID:** `concept-domain-events` | **Status:** Required
  - `Event storming` | **Sub-block ID:** `concept-event-storming` | **Status:** Optional

### Parent Block: Distributed Architecture
- **Block ID:** `block-distributed-architecture`
- **Type:** Core
- **Description:** What changes when parts of the system run on different machines.
- **Shared with:** carch
- **Sub-blocks:**
  - `CAP theorem & consistency` | **Sub-block ID:** `concept-cap-theorem` | **Status:** Required | **Shared with:** 2 other branches
  - `Replication & partitioning` | **Sub-block ID:** `concept-replication-partitioning` | **Status:** Required | **Shared with:** 2 other branches
  - `Sagas & distributed transactions` | **Sub-block ID:** `concept-sagas` | **Status:** Required
  - `Idempotency & retries` | **Sub-block ID:** `concept-idempotency-retries` | **Status:** Required | **Shared with:** 2 other branches
  - `Service discovery & API gateways` | **Sub-block ID:** `concept-service-discovery-gateways` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-arch-beginner-projects`
- **Type:** Checkpoint
- **Description:** Take an app you have built and refactor it into a clean, layered or hexagonal structure, explaining each boundary you drew.

---

## Stage 3: System Design & Quality Attributes

### Parent Block: Quality Attributes
- **Block ID:** `block-quality-attributes`
- **Type:** Core
- **Description:** The non-functional requirements every design is judged on.
- **Sub-blocks:**
  - `Scalability` | **Sub-block ID:** `concept-scalability` | **Status:** Required
  - `Availability & reliability` | **Sub-block ID:** `concept-availability-reliability` | **Status:** Required
  - `Performance & latency` | **Sub-block ID:** `concept-performance-latency` | **Status:** Required
  - `Security by design` | **Sub-block ID:** `concept-security-by-design` | **Status:** Required | **Shared with:** 1 other branch
  - `Maintainability & evolvability` | **Sub-block ID:** `concept-maintainability` | **Status:** Required
  - `Trade-off analysis (ATAM)` | **Sub-block ID:** `concept-tradeoff-analysis` | **Status:** Required

### Parent Block: System Design
- **Block ID:** `block-system-design`
- **Type:** Core
- **Description:** Design large systems from known building blocks.
- **Shared with:** carch
- **Sub-blocks:**
  - `System design basics` | **Sub-block ID:** `concept-system-design-basics` | **Status:** Required | **Shared with:** 2 other branches
  - `Horizontal scaling & load balancing` | **Sub-block ID:** `concept-horizontal-scaling` | **Status:** Required | **Shared with:** 1 other branch
  - `Cache invalidation` | **Sub-block ID:** `concept-cache-invalidation` | **Status:** Required | **Shared with:** 1 other branch
  - `CDN` | **Sub-block ID:** `tool-cdn` | **Status:** Required | **Shared with:** 2 other branches
  - `Message queues & pub/sub` | **Sub-block ID:** `concept-message-queues` | **Status:** Required
  - `Rate limiting` | **Sub-block ID:** `concept-rate-limiting` | **Status:** Required | **Shared with:** 1 other branch
  - `Back-of-the-envelope estimation` | **Sub-block ID:** `concept-back-of-envelope` | **Status:** Required

### Parent Block: Data Architecture
- **Block ID:** `block-data-architecture`
- **Type:** Core
- **Description:** Choose where data lives and how it stays consistent.
- **Sub-blocks:**
  - `Document, key-value & wide-column models` | **Sub-block ID:** `concept-nosql-models` | **Status:** Required | **Shared with:** 2 other branches
  - `Polyglot persistence` | **Sub-block ID:** `concept-polyglot-persistence` | **Status:** Required
  - `CQRS & event sourcing` | **Sub-block ID:** `concept-cqrs-event-sourcing` | **Status:** Required | **Shared with:** 1 other branch
  - `Consistency patterns (outbox, eventual consistency)` | **Sub-block ID:** `concept-data-consistency-patterns` | **Status:** Required

### Parent Block: Integration & APIs
- **Block ID:** `block-integration-architecture`
- **Type:** Core
- **Description:** Connect services and systems reliably.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `GraphQL` | **Sub-block ID:** `concept-graphql` | **Status:** Required | **Shared with:** 2 other branches
  - `gRPC` | **Sub-block ID:** `concept-grpc` | **Status:** Required | **Shared with:** 1 other branch
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches
  - `API gateways` | **Sub-block ID:** `concept-api-gateways` | **Status:** Required
  - `API versioning & backward compatibility` | **Sub-block ID:** `concept-api-versioning-strategy` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-arch-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Design a URL shortener, a chat system and a news feed on paper, with capacity estimates and the trade-offs you chose.

---

## Stage 4: Cloud & Operations for Architects

### Parent Block: Cloud Architecture Basics
- **Block ID:** `block-cloud-for-architects`
- **Type:** Core
- **Description:** The cloud building blocks most architectures now run on.
- **Sub-blocks:**
  - `IaaS, PaaS & SaaS` | **Sub-block ID:** `concept-cloud-service-models` | **Status:** Required | **Shared with:** 6 other branches
  - `Well-Architected frameworks` | **Sub-block ID:** `concept-well-architected-framework` | **Status:** Required | **Shared with:** 1 other branch
  - `Multi-region & disaster recovery` | **Sub-block ID:** `concept-multi-region` | **Status:** Required | **Shared with:** 2 other branches
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Optional | **Shared with:** 8 other branches

### Parent Block: Operability & Observability
- **Block ID:** `block-operability`
- **Type:** Core
- **Description:** Design systems that can be run, watched and fixed.
- **Sub-blocks:**
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Distributed tracing` | **Sub-block ID:** `concept-tracing` | **Status:** Required | **Shared with:** 5 other branches
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `SLIs, SLOs & error budgets` | **Sub-block ID:** `concept-slos-slis` | **Status:** Required | **Shared with:** 1 other branch
  - `Feature flags` | **Sub-block ID:** `concept-feature-flags` | **Status:** Required

---

## Stage 5: Documenting & Leading

### Parent Block: Documenting Architecture
- **Block ID:** `block-architecture-documentation`
- **Type:** Core
- **Description:** Record decisions so others can understand and challenge them.
- **Shared with:** carch, em
- **Sub-blocks:**
  - `C4 model` | **Sub-block ID:** `concept-c4-model` | **Status:** Required
  - `Architecture decision records (ADRs)` | **Sub-block ID:** `concept-adrs` | **Status:** Required
  - `Design docs & RFCs` | **Sub-block ID:** `concept-design-docs` | **Status:** Required
  - `Diagrams as code (Mermaid, PlantUML, Structurizr)` | **Sub-block ID:** `tool-diagrams-as-code` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Architectural Leadership
- **Block ID:** `block-architect-leadership`
- **Type:** Core
- **Description:** Get a design agreed, built and kept healthy.
- **Shared with:** carch
- **Sub-blocks:**
  - `Stakeholder communication` | **Sub-block ID:** `concept-stakeholder-communication` | **Status:** Required | **Shared with:** 5 other branches
  - `Running architecture reviews` | **Sub-block ID:** `concept-architecture-reviews` | **Status:** Required | **Shared with:** 1 other branch
  - `Build vs buy decisions` | **Sub-block ID:** `concept-build-vs-buy` | **Status:** Required
  - `Mentoring engineers` | **Sub-block ID:** `concept-mentoring` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-arch-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a full design doc for a real system (e.g. ride-hailing) with C4 diagrams, ADRs, capacity estimates and risks, and get it reviewed.

---

## Stage 6: Going Further

### Parent Block: Evolving Architecture
- **Block ID:** `block-evolutionary-architecture`
- **Type:** Optional
- **Description:** Change a running system safely over years.
- **Sub-blocks:**
  - `Fitness functions` | **Sub-block ID:** `concept-fitness-functions` | **Status:** Required
  - `Strangler fig migrations` | **Sub-block ID:** `concept-strangler-fig` | **Status:** Required
  - `Legacy modernization` | **Sub-block ID:** `concept-legacy-modernization` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Architecting AI Systems
- **Block ID:** `block-ai-system-architecture`
- **Type:** Optional
- **Description:** Where LLMs and agents fit in a system design.
- **Sub-blocks:**
  - `Architecting LLM applications` | **Sub-block ID:** `concept-llm-app-architecture` | **Status:** Required
  - `Retrieval-augmented generation (RAG)` | **Sub-block ID:** `concept-rag` | **Status:** Required | **Shared with:** 5 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Cost, latency & reliability trade-offs for AI` | **Sub-block ID:** `concept-ai-cost-latency-tradeoffs` | **Status:** Required

# Backend Development Roadmap

*Shelf 1: Software Development · branch `backend-development` · prefix `be`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Before any language, learn how servers and operating systems work (processes, ports, Linux), since all backend code runs there.
- One language is learned properly before frameworks; the language choice is open, with Node.js and Python recommended.
- Data comes before APIs: an API is mostly a safe doorway to a database, so SQL and schema design are learned first.
- AI arrives after APIs and covers both coding with AI and building AI features (RAG, embeddings, MCP servers), which is now everyday backend work.
- Containers, CI/CD, cloud and observability come before scaling, because you cannot scale what you cannot deploy and watch.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, fs, android, ios, xmobile, desktop, csf, qa, devops, sre, cloud, sysadmin
- **Sub-blocks:**
  - `How does the internet work?` | **Sub-block ID:** `concept-how-internet-works` | **Status:** Required | **Shared with:** 12 other branches
  - `What is HTTP/HTTPS?` | **Sub-block ID:** `concept-http` | **Status:** Required | **Shared with:** 12 other branches
  - `DNS & domain names` | **Sub-block ID:** `concept-dns` | **Status:** Required | **Shared with:** 12 other branches
  - `What is hosting?` | **Sub-block ID:** `concept-hosting` | **Status:** Required | **Shared with:** 12 other branches
  - `Browsers & how they work` | **Sub-block ID:** `concept-browsers` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: How Servers & Operating Systems Work
- **Block ID:** `block-os-basics`
- **Type:** Core
- **Description:** What a server actually is and how programs run on it.
- **Sub-blocks:**
  - `Processes & threads` | **Sub-block ID:** `concept-processes-threads` | **Status:** Required | **Shared with:** 3 other branches
  - `Memory & CPU basics` | **Sub-block ID:** `concept-memory-cpu` | **Status:** Required | **Shared with:** 2 other branches
  - `Ports, sockets & TCP/UDP` | **Sub-block ID:** `concept-ports-sockets` | **Status:** Required | **Shared with:** 2 other branches
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches

---

## Stage 2: Pick a Language

### Parent Block: Backend Language
- **Block ID:** `block-backend-language`
- **Type:** Choice
- **Description:** One server language, learned properly before any framework.
- **Sub-blocks:**
  - `Node.js (JavaScript/TypeScript)` | **Sub-block ID:** `tool-nodejs` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Alternative | **Shared with:** 6 other branches
  - `C#` | **Sub-block ID:** `tool-csharp` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Rust` | **Sub-block ID:** `tool-rust` | **Status:** Optional | **Shared with:** 2 other branches
  - `PHP` | **Sub-block ID:** `tool-php` | **Status:** Optional

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-be-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a command-line tool and a tiny HTTP server with no framework, e.g. a URL shortener that saves to a file.

---

## Stage 3: Databases

### Parent Block: Relational Databases
- **Block ID:** `block-be-relational-databases`
- **Type:** Core
- **Description:** Store data safely and query it fast.
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `PostgreSQL` | **Sub-block ID:** `tool-postgresql` | **Status:** Recommended | **Shared with:** 3 other branches
  - `MySQL` | **Sub-block ID:** `tool-mysql` | **Status:** Alternative | **Shared with:** 1 other branch
  - `SQLite` | **Sub-block ID:** `tool-sqlite` | **Status:** Optional | **Shared with:** 5 other branches
  - `Schema design & normalization` | **Sub-block ID:** `concept-schema-design` | **Status:** Required | **Shared with:** 4 other branches
  - `Indexes & query performance` | **Sub-block ID:** `concept-indexes` | **Status:** Required | **Shared with:** 4 other branches
  - `Transactions & ACID` | **Sub-block ID:** `concept-transactions-acid` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: ORMs & Migrations
- **Block ID:** `block-be-orms-migrations`
- **Type:** Core
- **Description:** Work with the database from code and change it safely over time.
- **Sub-blocks:**
  - `Schema migrations` | **Sub-block ID:** `concept-migrations` | **Status:** Required | **Shared with:** 2 other branches
  - `The N+1 query problem` | **Sub-block ID:** `concept-n-plus-one` | **Status:** Required | **Shared with:** 1 other branch
  - `Prisma` | **Sub-block ID:** `tool-prisma` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Drizzle` | **Sub-block ID:** `tool-drizzle` | **Status:** Alternative | **Shared with:** 1 other branch
  - `SQLAlchemy` | **Sub-block ID:** `tool-sqlalchemy` | **Status:** Alternative
  - `Entity Framework Core` | **Sub-block ID:** `tool-ef-core` | **Status:** Alternative

### Parent Block: NoSQL Databases
- **Block ID:** `block-be-nosql`
- **Type:** Core
- **Description:** Other data models and when to pick them over SQL.
- **Sub-blocks:**
  - `Document, key-value & wide-column models` | **Sub-block ID:** `concept-nosql-models` | **Status:** Required | **Shared with:** 2 other branches
  - `MongoDB` | **Sub-block ID:** `tool-mongodb` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Redis` | **Sub-block ID:** `tool-redis` | **Status:** Recommended | **Shared with:** 1 other branch
  - `DynamoDB` | **Sub-block ID:** `tool-dynamodb` | **Status:** Optional

---

## Stage 4: Building APIs

### Parent Block: Web Framework
- **Block ID:** `block-be-backend-framework`
- **Type:** Choice
- **Description:** The framework for your chosen language.
- **Sub-blocks:**
  - `Express / Fastify` | **Sub-block ID:** `tool-express-fastify` | **Status:** Recommended | **Shared with:** 1 other branch
  - `NestJS` | **Sub-block ID:** `tool-nestjs` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Hono` | **Sub-block ID:** `tool-hono` | **Status:** Alternative | **Shared with:** 1 other branch
  - `FastAPI` | **Sub-block ID:** `tool-fastapi` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Django` | **Sub-block ID:** `tool-django` | **Status:** Alternative
  - `Spring Boot` | **Sub-block ID:** `tool-spring-boot` | **Status:** Alternative
  - `ASP.NET Core` | **Sub-block ID:** `tool-aspnet-core` | **Status:** Alternative
  - `Go net/http & Gin` | **Sub-block ID:** `tool-gin` | **Status:** Alternative

### Parent Block: API Design
- **Block ID:** `block-be-api-design`
- **Type:** Core
- **Description:** Design APIs other people can understand and rely on.
- **Shared with:** appsec
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `OpenAPI documentation` | **Sub-block ID:** `concept-openapi` | **Status:** Required | **Shared with:** 1 other branch
  - `Pagination, filtering & versioning` | **Sub-block ID:** `concept-pagination-versioning` | **Status:** Required
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches
  - `GraphQL` | **Sub-block ID:** `concept-graphql` | **Status:** Optional | **Shared with:** 2 other branches
  - `gRPC` | **Sub-block ID:** `concept-grpc` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Authentication
- **Block ID:** `block-authentication`
- **Type:** Core
- **Description:** Log users in safely and keep sessions secure.
- **Shared with:** fe, fs, appsec
- **Sub-blocks:**
  - `Sessions & cookies` | **Sub-block ID:** `concept-sessions-cookies` | **Status:** Required | **Shared with:** 3 other branches
  - `JWT` | **Sub-block ID:** `concept-jwt` | **Status:** Required | **Shared with:** 3 other branches
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Auth providers (Auth.js, Clerk, Supabase Auth)` | **Sub-block ID:** `tool-auth-providers` | **Status:** Optional | **Shared with:** 3 other branches

### Parent Block: Web Security
- **Block ID:** `block-be-web-security`
- **Type:** Core
- **Description:** Defend the server, the data and the users.
- **Sub-blocks:**
  - `CORS` | **Sub-block ID:** `concept-cors` | **Status:** Required | **Shared with:** 3 other branches
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches
  - `Password hashing (bcrypt, Argon2)` | **Sub-block ID:** `concept-password-hashing` | **Status:** Required | **Shared with:** 3 other branches
  - `Rate limiting` | **Sub-block ID:** `concept-rate-limiting` | **Status:** Required | **Shared with:** 1 other branch
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `Dependency & supply-chain safety` | **Sub-block ID:** `concept-dependency-security` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-be-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a documented REST API with auth, a database and tests, e.g. a blogging or booking API.

---

## Stage 5: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, fs, xmobile, desktop, sdet, ml, aie, devops, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Building AI Features
- **Block ID:** `block-be-building-ai-features`
- **Type:** Core
- **Description:** Call LLMs from the server and ground them in your own data.
- **Sub-blocks:**
  - `OpenAI API` | **Sub-block ID:** `tool-openai-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Anthropic API` | **Sub-block ID:** `tool-anthropic-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Gemini API` | **Sub-block ID:** `tool-gemini-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Structured outputs` | **Sub-block ID:** `concept-structured-outputs` | **Status:** Required | **Shared with:** 5 other branches
  - `Tool calling` | **Sub-block ID:** `concept-tool-calling` | **Status:** Required | **Shared with:** 3 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Vector databases (pgvector)` | **Sub-block ID:** `tool-vector-databases` | **Status:** Required | **Shared with:** 4 other branches
  - `Retrieval-augmented generation (RAG)` | **Sub-block ID:** `concept-rag` | **Status:** Required | **Shared with:** 5 other branches
  - `Building MCP servers` | **Sub-block ID:** `concept-mcp-servers` | **Status:** Optional | **Shared with:** 2 other branches

---

## Stage 6: Shipping to Production

### Parent Block: Testing
- **Block ID:** `block-be-testing`
- **Type:** Core
- **Description:** Catch bugs before users do, from single functions to the whole API.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Integration testing` | **Sub-block ID:** `concept-integration-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `API testing` | **Sub-block ID:** `concept-api-testing` | **Status:** Required | **Shared with:** 2 other branches
  - `Postman / Bruno` | **Sub-block ID:** `tool-postman-bruno` | **Status:** Required | **Shared with:** 2 other branches
  - `Load testing` | **Sub-block ID:** `concept-load-testing` | **Status:** Optional | **Shared with:** 4 other branches
  - `k6` | **Sub-block ID:** `tool-k6` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** fs, arch, sdet, ds, de, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: CI/CD
- **Block ID:** `block-ci-cd`
- **Type:** Core
- **Description:** Test and deploy automatically on every change.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches
  - `Staging & production environments` | **Sub-block ID:** `concept-environments` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Cloud & Deployment
- **Block ID:** `block-cloud-deployment`
- **Type:** Core
- **Description:** Run the service on real infrastructure.
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Render / Fly.io / Railway` | **Sub-block ID:** `tool-render-fly` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Serverless functions` | **Sub-block ID:** `concept-serverless` | **Status:** Required | **Shared with:** 3 other branches
  - `Nginx & reverse proxies` | **Sub-block ID:** `tool-nginx` | **Status:** Required

### Parent Block: Observability
- **Block ID:** `block-be-observability`
- **Type:** Core
- **Description:** Know what the system is doing and why it broke.
- **Sub-blocks:**
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Distributed tracing` | **Sub-block ID:** `concept-tracing` | **Status:** Required | **Shared with:** 5 other branches
  - `OpenTelemetry` | **Sub-block ID:** `tool-opentelemetry` | **Status:** Required | **Shared with:** 4 other branches
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Required | **Shared with:** 7 other branches
  - `Sentry (error tracking)` | **Sub-block ID:** `tool-sentry` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 7: Scaling & Architecture

### Parent Block: Caching
- **Block ID:** `block-caching`
- **Type:** Core
- **Description:** Serve repeated work fast without hitting the database.
- **Sub-blocks:**
  - `HTTP caching headers` | **Sub-block ID:** `concept-http-caching` | **Status:** Required
  - `Redis` | **Sub-block ID:** `tool-redis` | **Status:** Required | **Shared with:** 1 other branch
  - `CDN` | **Sub-block ID:** `tool-cdn` | **Status:** Required | **Shared with:** 2 other branches
  - `Cache invalidation` | **Sub-block ID:** `concept-cache-invalidation` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Message Queues & Background Jobs
- **Block ID:** `block-queues-async`
- **Type:** Core
- **Description:** Move slow work out of the request path.
- **Sub-blocks:**
  - `Background jobs` | **Sub-block ID:** `concept-background-jobs` | **Status:** Required
  - `RabbitMQ` | **Sub-block ID:** `tool-rabbitmq` | **Status:** Alternative
  - `Kafka` | **Sub-block ID:** `tool-kafka` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Event-driven design` | **Sub-block ID:** `concept-event-driven` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Real-Time Communication
- **Block ID:** `block-real-time`
- **Type:** Optional
- **Description:** Push live updates instead of waiting for the user to refresh.
- **Shared with:** fe, fs
- **Sub-blocks:**
  - `WebSockets` | **Sub-block ID:** `concept-websockets` | **Status:** Required | **Shared with:** 3 other branches
  - `Server-Sent Events` | **Sub-block ID:** `concept-sse` | **Status:** Required | **Shared with:** 2 other branches
  - `WebRTC` | **Sub-block ID:** `concept-webrtc` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Architecture & Scaling
- **Block ID:** `block-architecture-scaling`
- **Type:** Core
- **Description:** Design systems that stay up as traffic grows.
- **Sub-blocks:**
  - `Monolith vs microservices` | **Sub-block ID:** `concept-monolith-vs-microservices` | **Status:** Required | **Shared with:** 1 other branch
  - `Horizontal scaling & load balancing` | **Sub-block ID:** `concept-horizontal-scaling` | **Status:** Required | **Shared with:** 1 other branch
  - `CAP theorem & consistency` | **Sub-block ID:** `concept-cap-theorem` | **Status:** Required | **Shared with:** 2 other branches
  - `System design basics` | **Sub-block ID:** `concept-system-design-basics` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-be-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build and deploy a service with caching, a job queue, metrics and CI/CD, e.g. a notification service.

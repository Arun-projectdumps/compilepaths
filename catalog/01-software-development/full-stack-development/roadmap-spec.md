# Full-Stack Development Roadmap

*Shelf 1: Software Development · branch `full-stack-development` · prefix `fs`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The frontend half reuses the Frontend branch's blocks and IDs exactly, so anything ticked there is already done here.
- The backend half stays in TypeScript (Node.js + a TS framework) so the learner uses one language end to end; other languages live in the Backend branch.
- Data and auth come right after the server basics, since almost every full-stack project needs users and storage.
- Containers and deployment close the loop: a full-stack developer is expected to ship the whole app, not only write it.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, android, ios, xmobile, desktop, csf, qa, devops, sre, cloud, sysadmin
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
- **Shared with:** fe, be, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Web Building Blocks

### Parent Block: HTML
- **Block ID:** `block-html`
- **Type:** Core
- **Description:** The structure and meaning of every web page.
- **Shared with:** fe, ui, ux, pd
- **Sub-blocks:**
  - `Semantic HTML` | **Sub-block ID:** `concept-semantic-html` | **Status:** Required | **Shared with:** 1 other branch
  - `Forms & validation` | **Sub-block ID:** `concept-forms-validation` | **Status:** Required | **Shared with:** 1 other branch
  - `Accessibility basics` | **Sub-block ID:** `concept-a11y-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `SEO basics` | **Sub-block ID:** `concept-seo-basics` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: CSS
- **Block ID:** `block-css`
- **Type:** Core
- **Description:** Layout and visual style for the page.
- **Shared with:** fe, ui, ux, pd
- **Sub-blocks:**
  - `Selectors, cascade & box model` | **Sub-block ID:** `concept-box-model` | **Status:** Required | **Shared with:** 1 other branch
  - `Flexbox` | **Sub-block ID:** `concept-flexbox` | **Status:** Required | **Shared with:** 2 other branches
  - `CSS Grid` | **Sub-block ID:** `concept-css-grid` | **Status:** Required | **Shared with:** 1 other branch
  - `Responsive design & media queries` | **Sub-block ID:** `concept-responsive-design` | **Status:** Required | **Shared with:** 2 other branches
  - `Custom properties (CSS variables)` | **Sub-block ID:** `concept-css-custom-properties` | **Status:** Required | **Shared with:** 1 other branch
  - `Transitions & animations` | **Sub-block ID:** `concept-css-animations` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: JavaScript
- **Block ID:** `block-javascript`
- **Type:** Core
- **Description:** The language that makes pages interactive.
- **Shared with:** fe, erp, gis
- **Sub-blocks:**
  - `Syntax, types & functions` | **Sub-block ID:** `concept-js-syntax` | **Status:** Required | **Shared with:** 1 other branch
  - `DOM manipulation & events` | **Sub-block ID:** `concept-dom` | **Status:** Required | **Shared with:** 1 other branch
  - `Promises & async/await` | **Sub-block ID:** `concept-async-js` | **Status:** Required | **Shared with:** 1 other branch
  - `Fetch API & JSON` | **Sub-block ID:** `concept-fetch-api` | **Status:** Required | **Shared with:** 2 other branches
  - `ES modules` | **Sub-block ID:** `concept-es-modules` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-web-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a responsive, accessible multi-page site with HTML, CSS and vanilla JS, and publish it on GitHub Pages.
- **Shared with:** fe

---

## Stage 3: Modern Tooling

### Parent Block: Package Managers
- **Block ID:** `block-package-managers`
- **Type:** Core
- **Description:** Install and manage JavaScript libraries.
- **Shared with:** fe
- **Sub-blocks:**
  - `npm` | **Sub-block ID:** `tool-npm` | **Status:** Recommended | **Shared with:** 1 other branch
  - `pnpm` | **Sub-block ID:** `tool-pnpm` | **Status:** Alternative | **Shared with:** 1 other branch
  - `yarn` | **Sub-block ID:** `tool-yarn` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Bun` | **Sub-block ID:** `tool-bun` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: TypeScript
- **Block ID:** `block-typescript`
- **Type:** Core
- **Description:** Typed JavaScript, the default for modern projects.
- **Shared with:** fe, xmobile, desktop, sdet, aie
- **Sub-blocks:**
  - `Basic types & interfaces` | **Sub-block ID:** `concept-ts-basic-types` | **Status:** Required | **Shared with:** 1 other branch
  - `Unions & type narrowing` | **Sub-block ID:** `concept-ts-narrowing` | **Status:** Required | **Shared with:** 1 other branch
  - `Generics` | **Sub-block ID:** `concept-ts-generics` | **Status:** Required | **Shared with:** 1 other branch
  - `tsconfig & strict mode` | **Sub-block ID:** `tool-tsconfig` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Build Tools & Bundlers
- **Block ID:** `block-build-tools`
- **Type:** Core
- **Description:** How code is bundled, transformed and served while you develop.
- **Shared with:** fe
- **Sub-blocks:**
  - `What bundlers do` | **Sub-block ID:** `concept-what-bundlers-do` | **Status:** Required | **Shared with:** 1 other branch
  - `Vite` | **Sub-block ID:** `tool-vite` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Rspack` | **Sub-block ID:** `tool-rspack` | **Status:** Alternative | **Shared with:** 1 other branch
  - `esbuild` | **Sub-block ID:** `tool-esbuild` | **Status:** Optional | **Shared with:** 1 other branch
  - `Rolldown` | **Sub-block ID:** `tool-rolldown` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Linters & Formatters
- **Block ID:** `block-linters-formatters`
- **Type:** Core
- **Description:** Catch mistakes and keep style consistent automatically.
- **Shared with:** fe
- **Sub-blocks:**
  - `ESLint` | **Sub-block ID:** `tool-eslint` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Prettier` | **Sub-block ID:** `tool-prettier` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Biome` | **Sub-block ID:** `tool-biome` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Oxlint` | **Sub-block ID:** `tool-oxlint` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: CSS Frameworks
- **Block ID:** `block-css-frameworks`
- **Type:** Core
- **Description:** Faster, consistent styling once plain CSS is solid.
- **Shared with:** fe
- **Sub-blocks:**
  - `Tailwind CSS` | **Sub-block ID:** `tool-tailwind` | **Status:** Recommended | **Shared with:** 2 other branches
  - `CSS Modules` | **Sub-block ID:** `tool-css-modules` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Sass` | **Sub-block ID:** `tool-sass` | **Status:** Optional | **Shared with:** 1 other branch
  - `Component libraries (shadcn/ui)` | **Sub-block ID:** `tool-shadcn-ui` | **Status:** Optional | **Shared with:** 1 other branch

---

## Stage 4: Frontend Framework

### Parent Block: Learn a Framework
- **Block ID:** `block-frontend-framework`
- **Type:** Choice
- **Description:** Pick one component framework and go deep.
- **Shared with:** fe, blockchain
- **Sub-blocks:**
  - `Components, props & state` | **Sub-block ID:** `concept-components-props-state` | **Status:** Required | **Shared with:** 1 other branch
  - `React` | **Sub-block ID:** `tool-react` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Vue.js` | **Sub-block ID:** `tool-vue` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Angular` | **Sub-block ID:** `tool-angular` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Svelte` | **Sub-block ID:** `tool-svelte` | **Status:** Alternative | **Shared with:** 1 other branch
  - `SolidJS` | **Sub-block ID:** `tool-solid` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: State Management & Data Fetching
- **Block ID:** `block-state-data-fetching`
- **Type:** Core
- **Description:** Keep app state and server data predictable as the app grows.
- **Shared with:** fe
- **Sub-blocks:**
  - `Local vs global state` | **Sub-block ID:** `concept-local-vs-global-state` | **Status:** Required | **Shared with:** 3 other branches
  - `Zustand` | **Sub-block ID:** `tool-zustand` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Redux Toolkit` | **Sub-block ID:** `tool-redux-toolkit` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Pinia (Vue)` | **Sub-block ID:** `tool-pinia` | **Status:** Alternative | **Shared with:** 1 other branch
  - `TanStack Query` | **Sub-block ID:** `tool-tanstack-query` | **Status:** Recommended | **Shared with:** 2 other branches

### Parent Block: Meta-Frameworks & Rendering
- **Block ID:** `block-meta-frameworks`
- **Type:** Core
- **Description:** Routing, server rendering and full apps on top of your framework.
- **Shared with:** fe
- **Sub-blocks:**
  - `CSR vs SSR vs SSG` | **Sub-block ID:** `concept-csr-ssr-ssg` | **Status:** Required | **Shared with:** 1 other branch
  - `Next.js` | **Sub-block ID:** `tool-nextjs` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Nuxt` | **Sub-block ID:** `tool-nuxt` | **Status:** Alternative | **Shared with:** 1 other branch
  - `SvelteKit` | **Sub-block ID:** `tool-sveltekit` | **Status:** Alternative | **Shared with:** 1 other branch
  - `React Router (framework mode)` | **Sub-block ID:** `tool-react-router` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Astro` | **Sub-block ID:** `tool-astro` | **Status:** Optional | **Shared with:** 1 other branch

---

## Stage 5: Backend & Data

### Parent Block: Node.js & Server Runtimes
- **Block ID:** `block-server-runtime`
- **Type:** Core
- **Description:** Run JavaScript on the server.
- **Sub-blocks:**
  - `Node.js (JavaScript/TypeScript)` | **Sub-block ID:** `tool-nodejs` | **Status:** Recommended | **Shared with:** 1 other branch
  - `The event loop` | **Sub-block ID:** `concept-event-loop` | **Status:** Required | **Shared with:** 1 other branch
  - `Bun` | **Sub-block ID:** `tool-bun` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Deno` | **Sub-block ID:** `tool-deno` | **Status:** Alternative

### Parent Block: Server Framework
- **Block ID:** `block-fs-backend-framework`
- **Type:** Choice
- **Description:** Pick one way to write server routes in TypeScript.
- **Sub-blocks:**
  - `Next.js route handlers & server actions` | **Sub-block ID:** `tool-nextjs-server` | **Status:** Recommended
  - `Hono` | **Sub-block ID:** `tool-hono` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Express / Fastify` | **Sub-block ID:** `tool-express-fastify` | **Status:** Alternative | **Shared with:** 1 other branch
  - `NestJS` | **Sub-block ID:** `tool-nestjs` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: API Design
- **Block ID:** `block-fs-api-design`
- **Type:** Core
- **Description:** Connect the frontend and backend cleanly.
- **Sub-blocks:**
  - `REST` | **Sub-block ID:** `concept-rest` | **Status:** Required | **Shared with:** 7 other branches
  - `tRPC` | **Sub-block ID:** `tool-trpc` | **Status:** Optional
  - `GraphQL` | **Sub-block ID:** `concept-graphql` | **Status:** Optional | **Shared with:** 2 other branches
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Databases
- **Block ID:** `block-fs-relational-databases`
- **Type:** Core
- **Description:** Store app data in a real database.
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `PostgreSQL` | **Sub-block ID:** `tool-postgresql` | **Status:** Recommended | **Shared with:** 3 other branches
  - `SQLite` | **Sub-block ID:** `tool-sqlite` | **Status:** Optional | **Shared with:** 5 other branches
  - `Schema design & normalization` | **Sub-block ID:** `concept-schema-design` | **Status:** Required | **Shared with:** 4 other branches
  - `Indexes & query performance` | **Sub-block ID:** `concept-indexes` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: ORMs & Migrations
- **Block ID:** `block-fs-orms-migrations`
- **Type:** Core
- **Description:** Typed database access from TypeScript.
- **Sub-blocks:**
  - `Schema migrations` | **Sub-block ID:** `concept-migrations` | **Status:** Required | **Shared with:** 2 other branches
  - `The N+1 query problem` | **Sub-block ID:** `concept-n-plus-one` | **Status:** Required | **Shared with:** 1 other branch
  - `Prisma` | **Sub-block ID:** `tool-prisma` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Drizzle` | **Sub-block ID:** `tool-drizzle` | **Status:** Recommended | **Shared with:** 1 other branch

### Parent Block: Authentication
- **Block ID:** `block-authentication`
- **Type:** Core
- **Description:** Log users in safely and keep sessions secure.
- **Shared with:** fe, be, appsec
- **Sub-blocks:**
  - `Sessions & cookies` | **Sub-block ID:** `concept-sessions-cookies` | **Status:** Required | **Shared with:** 3 other branches
  - `JWT` | **Sub-block ID:** `concept-jwt` | **Status:** Required | **Shared with:** 3 other branches
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Auth providers (Auth.js, Clerk, Supabase Auth)` | **Sub-block ID:** `tool-auth-providers` | **Status:** Optional | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-fs-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a full-stack CRUD app with sign-in and a database, e.g. a habit tracker or a recipe sharing site.

---

## Stage 6: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, xmobile, desktop, sdet, ml, aie, devops, plat, cloud, devrel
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
- **Block ID:** `block-fs-building-ai-features`
- **Type:** Core
- **Description:** Add AI features end to end, from the API call to the streaming UI.
- **Sub-blocks:**
  - `Vercel AI SDK` | **Sub-block ID:** `tool-vercel-ai-sdk` | **Status:** Recommended | **Shared with:** 2 other branches
  - `OpenAI API` | **Sub-block ID:** `tool-openai-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Anthropic API` | **Sub-block ID:** `tool-anthropic-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Gemini API` | **Sub-block ID:** `tool-gemini-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Streaming responses in the UI` | **Sub-block ID:** `concept-streaming-ui` | **Status:** Required | **Shared with:** 2 other branches
  - `Structured outputs` | **Sub-block ID:** `concept-structured-outputs` | **Status:** Required | **Shared with:** 5 other branches
  - `Tool calling` | **Sub-block ID:** `concept-tool-calling` | **Status:** Required | **Shared with:** 3 other branches
  - `Embeddings` | **Sub-block ID:** `concept-embeddings` | **Status:** Required | **Shared with:** 8 other branches
  - `Retrieval-augmented generation (RAG)` | **Sub-block ID:** `concept-rag` | **Status:** Required | **Shared with:** 5 other branches

---

## Stage 7: Shipping to Production

### Parent Block: Testing
- **Block ID:** `block-fs-testing`
- **Type:** Core
- **Description:** Test the UI, the API and the flow between them.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Integration testing` | **Sub-block ID:** `concept-integration-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `End-to-end testing` | **Sub-block ID:** `concept-e2e-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `Vitest` | **Sub-block ID:** `tool-vitest` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Testing Library` | **Sub-block ID:** `tool-testing-library` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Playwright` | **Sub-block ID:** `tool-playwright` | **Status:** Recommended | **Shared with:** 4 other branches

### Parent Block: Web Security
- **Block ID:** `block-fs-web-security`
- **Type:** Core
- **Description:** Secure both the browser side and the server side.
- **Sub-blocks:**
  - `CORS` | **Sub-block ID:** `concept-cors` | **Status:** Required | **Shared with:** 3 other branches
  - `Content Security Policy` | **Sub-block ID:** `concept-csp` | **Status:** Required | **Shared with:** 2 other branches
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches
  - `Password hashing (bcrypt, Argon2)` | **Sub-block ID:** `concept-password-hashing` | **Status:** Required | **Shared with:** 3 other branches
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `Dependency & supply-chain safety` | **Sub-block ID:** `concept-dependency-security` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Web Performance
- **Block ID:** `block-web-performance`
- **Type:** Core
- **Description:** Make pages load and respond fast, which also helps search ranking.
- **Shared with:** fe, perf
- **Sub-blocks:**
  - `Core Web Vitals` | **Sub-block ID:** `concept-core-web-vitals` | **Status:** Required | **Shared with:** 1 other branch
  - `Lazy loading & code splitting` | **Sub-block ID:** `concept-code-splitting` | **Status:** Required | **Shared with:** 1 other branch
  - `Image & font optimization` | **Sub-block ID:** `concept-image-optimization` | **Status:** Required | **Shared with:** 1 other branch
  - `Lighthouse & browser DevTools` | **Sub-block ID:** `tool-lighthouse` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, arch, sdet, ds, de, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Deployment
- **Block ID:** `block-fs-deployment`
- **Type:** Core
- **Description:** Ship the frontend, the API and the database.
- **Sub-blocks:**
  - `Vercel` | **Sub-block ID:** `tool-vercel` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Cloudflare Pages` | **Sub-block ID:** `tool-cloudflare-pages` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Render / Fly.io / Railway` | **Sub-block ID:** `tool-render-fly` | **Status:** Alternative | **Shared with:** 1 other branch
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Monitoring
- **Block ID:** `block-fs-observability`
- **Type:** Optional
- **Description:** Spot errors in production before users report them.
- **Sub-blocks:**
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `Sentry (error tracking)` | **Sub-block ID:** `tool-sentry` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-fs-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship a small SaaS with auth, payments, an AI feature, tests and CI/CD.

---

## Stage 8: Going Further

### Parent Block: Real-Time Communication
- **Block ID:** `block-real-time`
- **Type:** Optional
- **Description:** Push live updates instead of waiting for the user to refresh.
- **Shared with:** fe, be
- **Sub-blocks:**
  - `WebSockets` | **Sub-block ID:** `concept-websockets` | **Status:** Required | **Shared with:** 3 other branches
  - `Server-Sent Events` | **Sub-block ID:** `concept-sse` | **Status:** Required | **Shared with:** 2 other branches
  - `WebRTC` | **Sub-block ID:** `concept-webrtc` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Payments
- **Block ID:** `block-payments`
- **Type:** Optional
- **Description:** Take money online safely.
- **Sub-blocks:**
  - `Stripe` | **Sub-block ID:** `tool-stripe` | **Status:** Required
  - `Webhooks` | **Sub-block ID:** `concept-webhooks` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: NoSQL & Caching
- **Block ID:** `block-fs-nosql`
- **Type:** Optional
- **Description:** Extra data stores for sessions, caching and flexible documents.
- **Sub-blocks:**
  - `Redis` | **Sub-block ID:** `tool-redis` | **Status:** Required | **Shared with:** 1 other branch
  - `MongoDB` | **Sub-block ID:** `tool-mongodb` | **Status:** Required | **Shared with:** 2 other branches

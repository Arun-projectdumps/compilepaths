# Frontend Development Roadmap

*Shelf 1: Software Development · branch `frontend-development` · prefix `fe`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Internet, terminal and Git come before HTML so the first project can be saved and published on day one.
- HTML, CSS and JavaScript are learned without any framework; frameworks only make sense once you know what they replace.
- Tooling (npm, TypeScript, Vite, linters) sits between vanilla JS and frameworks because every modern framework assumes it.
- AI-assisted coding comes after the first framework on purpose: you need to be able to judge AI output before you lean on it.
- Testing, security, performance and accessibility are grouped as "production-ready" skills that turn a demo into a real product.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** be, fs, android, ios, xmobile, desktop, csf, qa, devops, sre, cloud, sysadmin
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
- **Shared with:** be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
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
- **Shared with:** fs, ui, ux, pd
- **Sub-blocks:**
  - `Semantic HTML` | **Sub-block ID:** `concept-semantic-html` | **Status:** Required | **Shared with:** 1 other branch
  - `Forms & validation` | **Sub-block ID:** `concept-forms-validation` | **Status:** Required | **Shared with:** 1 other branch
  - `Accessibility basics` | **Sub-block ID:** `concept-a11y-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `SEO basics` | **Sub-block ID:** `concept-seo-basics` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: CSS
- **Block ID:** `block-css`
- **Type:** Core
- **Description:** Layout and visual style for the page.
- **Shared with:** fs, ui, ux, pd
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
- **Shared with:** fs, erp, gis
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
- **Shared with:** fs

---

## Stage 3: Modern Tooling

### Parent Block: Package Managers
- **Block ID:** `block-package-managers`
- **Type:** Core
- **Description:** Install and manage JavaScript libraries.
- **Shared with:** fs
- **Sub-blocks:**
  - `npm` | **Sub-block ID:** `tool-npm` | **Status:** Recommended | **Shared with:** 1 other branch
  - `pnpm` | **Sub-block ID:** `tool-pnpm` | **Status:** Alternative | **Shared with:** 1 other branch
  - `yarn` | **Sub-block ID:** `tool-yarn` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Bun` | **Sub-block ID:** `tool-bun` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: TypeScript
- **Block ID:** `block-typescript`
- **Type:** Core
- **Description:** Typed JavaScript, the default for modern projects.
- **Shared with:** fs, xmobile, desktop, sdet, aie
- **Sub-blocks:**
  - `Basic types & interfaces` | **Sub-block ID:** `concept-ts-basic-types` | **Status:** Required | **Shared with:** 1 other branch
  - `Unions & type narrowing` | **Sub-block ID:** `concept-ts-narrowing` | **Status:** Required | **Shared with:** 1 other branch
  - `Generics` | **Sub-block ID:** `concept-ts-generics` | **Status:** Required | **Shared with:** 1 other branch
  - `tsconfig & strict mode` | **Sub-block ID:** `tool-tsconfig` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Build Tools & Bundlers
- **Block ID:** `block-build-tools`
- **Type:** Core
- **Description:** How code is bundled, transformed and served while you develop.
- **Shared with:** fs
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
- **Shared with:** fs
- **Sub-blocks:**
  - `ESLint` | **Sub-block ID:** `tool-eslint` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Prettier` | **Sub-block ID:** `tool-prettier` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Biome` | **Sub-block ID:** `tool-biome` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Oxlint` | **Sub-block ID:** `tool-oxlint` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: CSS Frameworks
- **Block ID:** `block-css-frameworks`
- **Type:** Core
- **Description:** Faster, consistent styling once plain CSS is solid.
- **Shared with:** fs
- **Sub-blocks:**
  - `Tailwind CSS` | **Sub-block ID:** `tool-tailwind` | **Status:** Recommended | **Shared with:** 2 other branches
  - `CSS Modules` | **Sub-block ID:** `tool-css-modules` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Sass` | **Sub-block ID:** `tool-sass` | **Status:** Optional | **Shared with:** 1 other branch
  - `Component libraries (shadcn/ui)` | **Sub-block ID:** `tool-shadcn-ui` | **Status:** Optional | **Shared with:** 1 other branch

---

## Stage 4: Frameworks

### Parent Block: Learn a Framework
- **Block ID:** `block-frontend-framework`
- **Type:** Choice
- **Description:** Pick one component framework and go deep.
- **Shared with:** fs, blockchain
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
- **Shared with:** fs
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
- **Shared with:** fs
- **Sub-blocks:**
  - `CSR vs SSR vs SSG` | **Sub-block ID:** `concept-csr-ssr-ssg` | **Status:** Required | **Shared with:** 1 other branch
  - `Next.js` | **Sub-block ID:** `tool-nextjs` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Nuxt` | **Sub-block ID:** `tool-nuxt` | **Status:** Alternative | **Shared with:** 1 other branch
  - `SvelteKit` | **Sub-block ID:** `tool-sveltekit` | **Status:** Alternative | **Shared with:** 1 other branch
  - `React Router (framework mode)` | **Sub-block ID:** `tool-react-router` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Astro` | **Sub-block ID:** `tool-astro` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-fe-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a framework app with routing, global state and live API data, e.g. a movie browser or a kanban board.

---

## Stage 5: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** be, fs, xmobile, desktop, sdet, ml, aie, devops, plat, cloud, devrel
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
- **Block ID:** `block-fe-building-ai-features`
- **Type:** Optional
- **Description:** Add chat, generation and smart UI to a web app.
- **Sub-blocks:**
  - `Vercel AI SDK` | **Sub-block ID:** `tool-vercel-ai-sdk` | **Status:** Recommended | **Shared with:** 2 other branches
  - `OpenAI API` | **Sub-block ID:** `tool-openai-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Anthropic API` | **Sub-block ID:** `tool-anthropic-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Gemini API` | **Sub-block ID:** `tool-gemini-api` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Streaming responses in the UI` | **Sub-block ID:** `concept-streaming-ui` | **Status:** Required | **Shared with:** 2 other branches
  - `Structured outputs` | **Sub-block ID:** `concept-structured-outputs` | **Status:** Required | **Shared with:** 5 other branches

---

## Stage 6: Production-Ready Frontend

### Parent Block: Testing
- **Block ID:** `block-fe-testing`
- **Type:** Core
- **Description:** Prove the UI works and keep it working as it changes.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Component testing` | **Sub-block ID:** `concept-component-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `End-to-end testing` | **Sub-block ID:** `concept-e2e-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `Vitest` | **Sub-block ID:** `tool-vitest` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Testing Library` | **Sub-block ID:** `tool-testing-library` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Playwright` | **Sub-block ID:** `tool-playwright` | **Status:** Recommended | **Shared with:** 4 other branches
  - `Cypress` | **Sub-block ID:** `tool-cypress` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Jest` | **Sub-block ID:** `tool-jest` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Web Security
- **Block ID:** `block-fe-web-security`
- **Type:** Core
- **Description:** Stop the common attacks that target the browser.
- **Sub-blocks:**
  - `CORS` | **Sub-block ID:** `concept-cors` | **Status:** Required | **Shared with:** 3 other branches
  - `Content Security Policy` | **Sub-block ID:** `concept-csp` | **Status:** Required | **Shared with:** 2 other branches
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches
  - `Dependency & supply-chain safety` | **Sub-block ID:** `concept-dependency-security` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Authentication
- **Block ID:** `block-authentication`
- **Type:** Core
- **Description:** Log users in safely and keep sessions secure.
- **Shared with:** be, fs, appsec
- **Sub-blocks:**
  - `Sessions & cookies` | **Sub-block ID:** `concept-sessions-cookies` | **Status:** Required | **Shared with:** 3 other branches
  - `JWT` | **Sub-block ID:** `concept-jwt` | **Status:** Required | **Shared with:** 3 other branches
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Auth providers (Auth.js, Clerk, Supabase Auth)` | **Sub-block ID:** `tool-auth-providers` | **Status:** Optional | **Shared with:** 3 other branches

### Parent Block: Web Performance
- **Block ID:** `block-web-performance`
- **Type:** Core
- **Description:** Make pages load and respond fast, which also helps search ranking.
- **Shared with:** fs, perf
- **Sub-blocks:**
  - `Core Web Vitals` | **Sub-block ID:** `concept-core-web-vitals` | **Status:** Required | **Shared with:** 1 other branch
  - `Lazy loading & code splitting` | **Sub-block ID:** `concept-code-splitting` | **Status:** Required | **Shared with:** 1 other branch
  - `Image & font optimization` | **Sub-block ID:** `concept-image-optimization` | **Status:** Required | **Shared with:** 1 other branch
  - `Lighthouse & browser DevTools` | **Sub-block ID:** `tool-lighthouse` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Accessibility
- **Block ID:** `block-accessibility`
- **Type:** Core
- **Description:** Make the site usable by everyone, including keyboard and screen-reader users.
- **Sub-blocks:**
  - `WCAG guidelines` | **Sub-block ID:** `concept-wcag` | **Status:** Required | **Shared with:** 4 other branches
  - `ARIA roles & attributes` | **Sub-block ID:** `concept-aria` | **Status:** Required
  - `Keyboard navigation` | **Sub-block ID:** `concept-keyboard-navigation` | **Status:** Required | **Shared with:** 1 other branch
  - `Screen reader testing` | **Sub-block ID:** `concept-screen-reader-testing` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Deployment
- **Block ID:** `block-fe-deployment`
- **Type:** Core
- **Description:** Ship the site and redeploy automatically on every push.
- **Sub-blocks:**
  - `Vercel` | **Sub-block ID:** `tool-vercel` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Netlify` | **Sub-block ID:** `tool-netlify` | **Status:** Alternative
  - `Cloudflare Pages` | **Sub-block ID:** `tool-cloudflare-pages` | **Status:** Alternative | **Shared with:** 1 other branch
  - `GitHub Pages` | **Sub-block ID:** `tool-github-pages` | **Status:** Optional
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-fe-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship a tested, accessible, fast production app with auth, e.g. a personal finance dashboard.

---

## Stage 7: Going Further

### Parent Block: Progressive Web Apps
- **Block ID:** `block-pwa`
- **Type:** Optional
- **Description:** Installable, offline-capable web apps.
- **Sub-blocks:**
  - `Service workers` | **Sub-block ID:** `concept-service-workers` | **Status:** Required
  - `Web app manifest` | **Sub-block ID:** `concept-web-app-manifest` | **Status:** Required
  - `Offline caching strategies` | **Sub-block ID:** `concept-offline-caching` | **Status:** Required

### Parent Block: Real-Time Communication
- **Block ID:** `block-real-time`
- **Type:** Optional
- **Description:** Push live updates instead of waiting for the user to refresh.
- **Shared with:** be, fs
- **Sub-blocks:**
  - `WebSockets` | **Sub-block ID:** `concept-websockets` | **Status:** Required | **Shared with:** 3 other branches
  - `Server-Sent Events` | **Sub-block ID:** `concept-sse` | **Status:** Required | **Shared with:** 2 other branches
  - `WebRTC` | **Sub-block ID:** `concept-webrtc` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Animation & 3D on the Web
- **Block ID:** `block-animation-3d`
- **Type:** Optional
- **Description:** Motion and 3D for richer interfaces.
- **Sub-blocks:**
  - `Motion` | **Sub-block ID:** `tool-motion` | **Status:** Required
  - `GSAP` | **Sub-block ID:** `tool-gsap` | **Status:** Required
  - `Three.js` | **Sub-block ID:** `tool-threejs` | **Status:** Required

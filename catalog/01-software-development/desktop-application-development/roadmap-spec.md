# Desktop Application Development Roadmap

*Shelf 1: Software Development · branch `desktop-application-development` · prefix `desktop`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Desktop fundamentals (processes, the UI thread, OS differences) come before choosing a stack, because they decide which stack fits.
- Electron and Tauri are recommended since they reuse web skills; native and cross-platform native stacks are listed as alternatives.
- The web UI layer reuses the Frontend branch's React, Vite and Tailwind IDs, so web learners carry their progress over.
- Packaging, signing and auto-updates get their own stage: on desktop, distribution is the hardest part, not the UI.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, csf, qa, devops, sre, cloud, sysadmin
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
- **Shared with:** fe, be, fs, android, ios, xmobile, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Desktop Fundamentals

### Parent Block: How Desktop Apps Work
- **Block ID:** `block-desktop-fundamentals`
- **Type:** Core
- **Description:** What changes when your app runs on the user's own computer.
- **Sub-blocks:**
  - `Processes & threads` | **Sub-block ID:** `concept-processes-threads` | **Status:** Required | **Shared with:** 3 other branches
  - `Main/UI thread & responsiveness` | **Sub-block ID:** `concept-main-ui-thread` | **Status:** Required | **Shared with:** 2 other branches
  - `Windows vs macOS vs Linux` | **Sub-block ID:** `concept-os-differences` | **Status:** Required
  - `Native vs web-tech vs cross-platform apps` | **Sub-block ID:** `concept-native-vs-web-tech` | **Status:** Required

---

## Stage 3: Choose Your Stack

### Parent Block: Desktop Framework
- **Block ID:** `block-desktop-stack`
- **Type:** Choice
- **Description:** Pick the framework that sets the rest of the path.
- **Sub-blocks:**
  - `Electron` | **Sub-block ID:** `tool-electron` | **Status:** Recommended
  - `Tauri` | **Sub-block ID:** `tool-tauri` | **Status:** Recommended
  - `.NET (WinUI, WPF, Avalonia)` | **Sub-block ID:** `tool-dotnet-desktop` | **Status:** Alternative
  - `Qt` | **Sub-block ID:** `tool-qt` | **Status:** Alternative
  - `Flutter` | **Sub-block ID:** `tool-flutter` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Compose Multiplatform` | **Sub-block ID:** `tool-compose-multiplatform` | **Status:** Alternative
  - `SwiftUI for macOS` | **Sub-block ID:** `tool-swiftui-macos` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Language for Your Stack
- **Block ID:** `block-desktop-stack-language`
- **Type:** Choice
- **Description:** Learn the language your framework uses.
- **Sub-blocks:**
  - `TypeScript` | **Sub-block ID:** `block-typescript` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches
  - `Rust` | **Sub-block ID:** `tool-rust` | **Status:** Required | **Shared with:** 2 other branches
  - `C#` | **Sub-block ID:** `tool-csharp` | **Status:** Required | **Shared with:** 4 other branches
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `Dart` | **Sub-block ID:** `tool-dart` | **Status:** Required | **Shared with:** 1 other branch
  - `Kotlin` | **Sub-block ID:** `block-kotlin` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Swift` | **Sub-block ID:** `block-swift` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Web UI Layer
- **Block ID:** `block-web-ui-layer`
- **Type:** Optional
- **Description:** For Electron and Tauri: the interface is a web app.
- **Sub-blocks:**
  - `HTML, CSS & JavaScript` | **Sub-block ID:** `concept-html-css-js` | **Status:** Required
  - `React` | **Sub-block ID:** `tool-react` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Vite` | **Sub-block ID:** `tool-vite` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Tailwind CSS` | **Sub-block ID:** `tool-tailwind` | **Status:** Optional | **Shared with:** 2 other branches

---

## Stage 4: Building the App

### Parent Block: App Architecture
- **Block ID:** `block-desktop-architecture`
- **Type:** Core
- **Description:** Split work between processes and keep state in order.
- **Sub-blocks:**
  - `Main vs renderer processes & IPC` | **Sub-block ID:** `concept-main-renderer-ipc` | **Status:** Required
  - `MVVM` | **Sub-block ID:** `concept-mvvm` | **Status:** Required | **Shared with:** 2 other branches
  - `Local vs global state` | **Sub-block ID:** `concept-local-vs-global-state` | **Status:** Required | **Shared with:** 3 other branches
  - `Plugin & extension systems` | **Sub-block ID:** `concept-plugin-architecture` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: OS Integration
- **Block ID:** `block-os-integration`
- **Type:** Core
- **Description:** Behave like a real app on each operating system.
- **Sub-blocks:**
  - `File system & dialogs` | **Sub-block ID:** `concept-file-system-dialogs` | **Status:** Required
  - `Menus, tray & keyboard shortcuts` | **Sub-block ID:** `concept-menus-tray-shortcuts` | **Status:** Required
  - `System notifications` | **Sub-block ID:** `concept-system-notifications` | **Status:** Required
  - `Clipboard and drag & drop` | **Sub-block ID:** `concept-clipboard-drag-drop` | **Status:** Required
  - `Multiple windows` | **Sub-block ID:** `concept-multi-window` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-desktop-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a single-window app that opens and saves files, e.g. a markdown editor.

### Parent Block: Local Data
- **Block ID:** `block-local-data`
- **Type:** Core
- **Description:** Store settings and data on the user's machine.
- **Sub-blocks:**
  - `SQLite` | **Sub-block ID:** `tool-sqlite` | **Status:** Required | **Shared with:** 5 other branches
  - `App settings & config files` | **Sub-block ID:** `concept-settings-storage` | **Status:** Required
  - `Offline-first & caching` | **Sub-block ID:** `concept-offline-first` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Networking
- **Block ID:** `block-desktop-networking`
- **Type:** Core
- **Description:** Sync with online services.
- **Sub-blocks:**
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches
  - `WebSockets` | **Sub-block ID:** `concept-websockets` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-desktop-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a tray app with a local database and cloud sync, e.g. a clipboard manager or a time tracker.

---

## Stage 5: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, sdet, ml, aie, devops, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: AI Features on Desktop
- **Block ID:** `block-local-ai`
- **Type:** Optional
- **Description:** Run models locally or call cloud models safely.
- **Sub-blocks:**
  - `Ollama` | **Sub-block ID:** `tool-ollama` | **Status:** Required
  - `llama.cpp` | **Sub-block ID:** `tool-llama-cpp` | **Status:** Alternative
  - `Calling cloud LLMs through your backend` | **Sub-block ID:** `concept-llm-via-backend` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 6: Quality & Distribution

### Parent Block: Testing
- **Block ID:** `block-desktop-testing`
- **Type:** Core
- **Description:** Test on every operating system you ship to.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `End-to-end testing` | **Sub-block ID:** `concept-e2e-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `Playwright` | **Sub-block ID:** `tool-playwright` | **Status:** Required | **Shared with:** 4 other branches
  - `Testing on Windows, macOS & Linux` | **Sub-block ID:** `concept-cross-os-testing` | **Status:** Required

### Parent Block: Security
- **Block ID:** `block-desktop-security`
- **Type:** Core
- **Description:** Keep a powerful local app from becoming an attack path.
- **Sub-blocks:**
  - `Code signing & notarization` | **Sub-block ID:** `concept-code-signing` | **Status:** Required
  - `Sandboxing & permissions` | **Sub-block ID:** `concept-app-sandboxing` | **Status:** Required
  - `Electron security (context isolation)` | **Sub-block ID:** `concept-electron-security` | **Status:** Required
  - `Secure storage on device` | **Sub-block ID:** `concept-secure-storage` | **Status:** Required | **Shared with:** 1 other branch
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches

### Parent Block: Performance
- **Block ID:** `block-desktop-performance`
- **Type:** Core
- **Description:** Low memory use and fast start-up.
- **Sub-blocks:**
  - `Memory use & startup time` | **Sub-block ID:** `concept-memory-startup` | **Status:** Required
  - `Bundle & download size` | **Sub-block ID:** `concept-bundle-size` | **Status:** Required

### Parent Block: Packaging & Distribution
- **Block ID:** `block-packaging-distribution`
- **Type:** Core
- **Description:** Install, update and sell the app on every OS.
- **Sub-blocks:**
  - `Installers (MSIX, DMG, AppImage, Flatpak)` | **Sub-block ID:** `concept-installers` | **Status:** Required
  - `Electron Forge / electron-builder` | **Sub-block ID:** `tool-electron-forge` | **Status:** Required
  - `Tauri bundler` | **Sub-block ID:** `tool-tauri-bundler` | **Status:** Required
  - `Auto-updates` | **Sub-block ID:** `concept-auto-updates` | **Status:** Required
  - `Microsoft Store` | **Sub-block ID:** `tool-microsoft-store` | **Status:** Optional
  - `App Store Connect` | **Sub-block ID:** `tool-app-store-connect` | **Status:** Optional | **Shared with:** 2 other branches
  - `Flathub / Snap Store` | **Sub-block ID:** `tool-flathub-snap` | **Status:** Optional

### Parent Block: CI/CD
- **Block ID:** `block-desktop-ci-cd`
- **Type:** Core
- **Description:** Build and sign for three operating systems automatically.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches
  - `Build matrix for Windows, macOS & Linux` | **Sub-block ID:** `concept-build-matrix` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-desktop-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship a signed, auto-updating app for Windows, macOS and Linux from CI.

---

## Stage 7: Going Further

### Parent Block: Accessibility
- **Block ID:** `block-desktop-accessibility`
- **Type:** Optional
- **Description:** Desktop apps everyone can use.
- **Sub-blocks:**
  - `Keyboard navigation` | **Sub-block ID:** `concept-keyboard-navigation` | **Status:** Required | **Shared with:** 1 other branch
  - `Screen reader testing` | **Sub-block ID:** `concept-screen-reader-testing` | **Status:** Required | **Shared with:** 4 other branches

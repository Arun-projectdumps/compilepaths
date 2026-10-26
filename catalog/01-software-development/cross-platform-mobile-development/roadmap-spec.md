# Cross-Platform Mobile Development Roadmap

*Shelf 1: Software Development · branch `cross-platform-mobile-development` · prefix `xmobile`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The stack is chosen first (Flutter or React Native recommended), then its language, since everything after depends on that pick.
- Mobile UI/UX patterns from both Material and Apple's guidelines come early: one codebase still has to feel native on two platforms.
- Native integration is a core block, because every real cross-platform app eventually needs a camera, location or a native SDK.
- Publishing covers both stores plus over-the-air updates, which is the main release advantage of cross-platform stacks.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, desktop, csf, qa, devops, sre, cloud, sysadmin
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
- **Shared with:** fe, be, fs, android, ios, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Choose Your Stack

### Parent Block: Cross-Platform Framework
- **Block ID:** `block-choose-stack`
- **Type:** Choice
- **Description:** Pick the framework that sets the rest of the path.
- **Sub-blocks:**
  - `Flutter` | **Sub-block ID:** `tool-flutter` | **Status:** Recommended | **Shared with:** 1 other branch
  - `React Native` | **Sub-block ID:** `tool-react-native` | **Status:** Recommended
  - `Kotlin Multiplatform` | **Sub-block ID:** `tool-kmp` | **Status:** Alternative | **Shared with:** 1 other branch
  - `.NET MAUI` | **Sub-block ID:** `tool-dotnet-maui` | **Status:** Optional

### Parent Block: Language for Your Stack
- **Block ID:** `block-xmobile-stack-language`
- **Type:** Choice
- **Description:** Learn the language your framework uses.
- **Sub-blocks:**
  - `Dart` | **Sub-block ID:** `tool-dart` | **Status:** Required | **Shared with:** 1 other branch
  - `TypeScript` | **Sub-block ID:** `block-typescript` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches
  - `Kotlin` | **Sub-block ID:** `block-kotlin` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `C#` | **Sub-block ID:** `tool-csharp` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Tooling & Dev Environment
- **Block ID:** `block-cross-platform-tooling`
- **Type:** Core
- **Description:** Run, reload and debug on both platforms.
- **Sub-blocks:**
  - `Expo (React Native)` | **Sub-block ID:** `tool-expo` | **Status:** Recommended
  - `Flutter CLI & DevTools` | **Sub-block ID:** `tool-flutter-devtools` | **Status:** Recommended
  - `Hot reload` | **Sub-block ID:** `concept-hot-reload` | **Status:** Required
  - `Emulators, simulators & real devices` | **Sub-block ID:** `concept-emulators-devices` | **Status:** Required | **Shared with:** 3 other branches
  - `Debugging & logs` | **Sub-block ID:** `concept-debugging` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 3: Building UI

### Parent Block: Mobile UI/UX Patterns
- **Block ID:** `block-mobile-ui-patterns`
- **Type:** Core
- **Description:** Make one codebase feel right on both Android and iOS.
- **Sub-blocks:**
  - `Material Design 3` | **Sub-block ID:** `tool-material-design` | **Status:** Required | **Shared with:** 3 other branches
  - `Human Interface Guidelines` | **Sub-block ID:** `tool-human-interface-guidelines` | **Status:** Required | **Shared with:** 3 other branches
  - `Navigation patterns (tabs, stacks, drawers)` | **Sub-block ID:** `concept-navigation-patterns` | **Status:** Required | **Shared with:** 3 other branches
  - `Gestures & touch targets` | **Sub-block ID:** `concept-gestures-touch` | **Status:** Required
  - `Adapting to screen sizes` | **Sub-block ID:** `concept-screen-sizes` | **Status:** Required

### Parent Block: Building UI
- **Block ID:** `block-cross-platform-ui`
- **Type:** Core
- **Description:** Screens, layout and styling in your framework.
- **Sub-blocks:**
  - `Declarative UI` | **Sub-block ID:** `concept-declarative-ui` | **Status:** Required | **Shared with:** 2 other branches
  - `Flutter widgets & layout` | **Sub-block ID:** `concept-flutter-widgets` | **Status:** Required
  - `React Native core components` | **Sub-block ID:** `concept-rn-core-components` | **Status:** Required
  - `Flexbox` | **Sub-block ID:** `concept-flexbox` | **Status:** Required | **Shared with:** 2 other branches
  - `Styling & theming` | **Sub-block ID:** `concept-styling-theming` | **Status:** Required

### Parent Block: Navigation
- **Block ID:** `block-xmobile-navigation`
- **Type:** Core
- **Description:** Move between screens and open the app from links.
- **Sub-blocks:**
  - `go_router (Flutter)` | **Sub-block ID:** `tool-go-router` | **Status:** Required
  - `Expo Router / React Navigation` | **Sub-block ID:** `tool-expo-router` | **Status:** Required
  - `Deep links` | **Sub-block ID:** `concept-deep-links` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-xmobile-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a multi-screen offline app that runs on both an Android emulator and an iOS simulator, e.g. a to-do or expense app.

---

## Stage 4: State, Data & Native

### Parent Block: State Management
- **Block ID:** `block-state-management`
- **Type:** Core
- **Description:** Keep app state predictable across screens.
- **Sub-blocks:**
  - `Local vs global state` | **Sub-block ID:** `concept-local-vs-global-state` | **Status:** Required | **Shared with:** 3 other branches
  - `Riverpod (Flutter)` | **Sub-block ID:** `tool-riverpod` | **Status:** Recommended
  - `Bloc (Flutter)` | **Sub-block ID:** `tool-bloc` | **Status:** Alternative
  - `Zustand` | **Sub-block ID:** `tool-zustand` | **Status:** Recommended | **Shared with:** 2 other branches
  - `TanStack Query` | **Sub-block ID:** `tool-tanstack-query` | **Status:** Recommended | **Shared with:** 2 other branches

### Parent Block: Networking
- **Block ID:** `block-xmobile-networking`
- **Type:** Core
- **Description:** Talk to APIs and load remote data.
- **Sub-blocks:**
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches
  - `dio / http (Flutter)` | **Sub-block ID:** `tool-dio` | **Status:** Required
  - `Fetch API & JSON` | **Sub-block ID:** `concept-fetch-api` | **Status:** Required | **Shared with:** 2 other branches
  - `Ktor Client` | **Sub-block ID:** `tool-ktor-client` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Local Storage
- **Block ID:** `block-xmobile-local-storage`
- **Type:** Core
- **Description:** Keep data on the device and work offline.
- **Sub-blocks:**
  - `SQLite` | **Sub-block ID:** `tool-sqlite` | **Status:** Required | **Shared with:** 5 other branches
  - `shared_preferences / AsyncStorage` | **Sub-block ID:** `tool-key-value-storage` | **Status:** Required
  - `MMKV` | **Sub-block ID:** `tool-mmkv` | **Status:** Optional
  - `Offline-first & caching` | **Sub-block ID:** `concept-offline-first` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Native Integration
- **Block ID:** `block-native-integration`
- **Type:** Core
- **Description:** Reach device features and native SDKs from shared code.
- **Sub-blocks:**
  - `Platform channels (Flutter)` | **Sub-block ID:** `concept-platform-channels` | **Status:** Required
  - `Native modules (React Native)` | **Sub-block ID:** `concept-native-modules` | **Status:** Required
  - `Device APIs (camera, location, sensors)` | **Sub-block ID:** `concept-device-apis` | **Status:** Required
  - `Runtime permissions` | **Sub-block ID:** `concept-app-permissions` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Notifications
- **Block ID:** `block-xmobile-background-notifications`
- **Type:** Core
- **Description:** Bring users back with push notifications.
- **Sub-blocks:**
  - `Push notifications` | **Sub-block ID:** `concept-push-notifications` | **Status:** Required | **Shared with:** 2 other branches
  - `Firebase Cloud Messaging` | **Sub-block ID:** `tool-fcm` | **Status:** Required | **Shared with:** 1 other branch
  - `Expo Notifications` | **Sub-block ID:** `tool-expo-notifications` | **Status:** Alternative

### Parent Block: Authentication
- **Block ID:** `block-xmobile-mobile-auth`
- **Type:** Core
- **Description:** Sign users in on both platforms.
- **Sub-blocks:**
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Firebase Authentication` | **Sub-block ID:** `tool-firebase-auth` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-xmobile-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build an API-backed app with sign-in, offline storage, a native device feature and push notifications.

---

## Stage 5: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, desktop, sdet, ml, aie, devops, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: AI Features in Mobile Apps
- **Block ID:** `block-xmobile-on-device-ai`
- **Type:** Optional
- **Description:** Add AI features without shipping secret keys in the app.
- **Sub-blocks:**
  - `Firebase AI Logic` | **Sub-block ID:** `tool-firebase-ai-logic` | **Status:** Required | **Shared with:** 1 other branch
  - `Calling cloud LLMs through your backend` | **Sub-block ID:** `concept-llm-via-backend` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 6: Quality & Release

### Parent Block: Testing
- **Block ID:** `block-xmobile-testing`
- **Type:** Core
- **Description:** Test shared logic, components and full flows on both platforms.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Component testing` | **Sub-block ID:** `concept-component-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `End-to-end testing` | **Sub-block ID:** `concept-e2e-testing` | **Status:** Required | **Shared with:** 3 other branches
  - `flutter_test` | **Sub-block ID:** `tool-flutter-test` | **Status:** Required
  - `Jest` | **Sub-block ID:** `tool-jest` | **Status:** Required | **Shared with:** 1 other branch
  - `Maestro` | **Sub-block ID:** `tool-maestro` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Detox` | **Sub-block ID:** `tool-detox` | **Status:** Alternative

### Parent Block: Performance
- **Block ID:** `block-xmobile-performance`
- **Type:** Core
- **Description:** Smooth 60fps screens and a small app.
- **Sub-blocks:**
  - `Rendering performance & jank` | **Sub-block ID:** `concept-rendering-jank` | **Status:** Required
  - `App size & startup time` | **Sub-block ID:** `concept-app-size` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: App Security
- **Block ID:** `block-xmobile-app-security`
- **Type:** Core
- **Description:** Protect user data on a device you do not control.
- **Sub-blocks:**
  - `Secure storage on device` | **Sub-block ID:** `concept-secure-storage` | **Status:** Required | **Shared with:** 1 other branch
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `OWASP Mobile Top 10` | **Sub-block ID:** `concept-owasp-mobile-top-10` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: CI/CD
- **Block ID:** `block-xmobile-mobile-ci-cd`
- **Type:** Core
- **Description:** Build both platforms automatically.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `EAS Build (Expo)` | **Sub-block ID:** `tool-eas-build` | **Status:** Recommended
  - `Codemagic` | **Sub-block ID:** `tool-codemagic` | **Status:** Recommended
  - `Fastlane` | **Sub-block ID:** `tool-fastlane` | **Status:** Alternative | **Shared with:** 2 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Alternative | **Shared with:** 13 other branches

### Parent Block: Publishing
- **Block ID:** `block-xmobile-publishing`
- **Type:** Core
- **Description:** Release to both stores and update without a store review.
- **Sub-blocks:**
  - `Google Play Console` | **Sub-block ID:** `tool-play-console` | **Status:** Required | **Shared with:** 1 other branch
  - `App Store Connect` | **Sub-block ID:** `tool-app-store-connect` | **Status:** Required | **Shared with:** 2 other branches
  - `TestFlight` | **Sub-block ID:** `tool-testflight` | **Status:** Required | **Shared with:** 1 other branch
  - `Store listing & ASO` | **Sub-block ID:** `concept-aso` | **Status:** Required | **Shared with:** 2 other branches
  - `Beta testing & staged rollouts` | **Sub-block ID:** `concept-staged-rollouts` | **Status:** Required | **Shared with:** 2 other branches
  - `Over-the-air updates (EAS Update, Shorebird)` | **Sub-block ID:** `tool-ota-updates` | **Status:** Required
  - `Firebase Crashlytics` | **Sub-block ID:** `tool-crashlytics` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-xmobile-advanced-projects`
- **Type:** Checkpoint
- **Description:** Publish one app to both Google Play and the App Store, with CI/CD, crash reporting and OTA updates.

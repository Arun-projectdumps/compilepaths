# Android Development Roadmap

*Shelf 1: Software Development · branch `android-development` · prefix `android`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The same Internet, terminal and Git foundations as every other branch, so a learner switching from web keeps that progress.
- Kotlin comes before Android itself; coroutines are part of the language block because Compose and every Android API rely on them.
- Jetpack Compose is the main UI path; XML Views are optional and kept only for reading older code.
- Architecture (MVVM, DI) comes before networking and storage, so data code lands in the right layer from the start.
- Release work (signing, Play Console, staged rollouts) is a stage of its own, since shipping is where most first apps stall.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, ios, xmobile, desktop, csf, qa, devops, sre, cloud, sysadmin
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
- **Shared with:** fe, be, fs, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Language & Tools

### Parent Block: Kotlin
- **Block ID:** `block-kotlin`
- **Type:** Core
- **Description:** The language of modern Android.
- **Shared with:** xmobile, desktop
- **Sub-blocks:**
  - `Syntax, types & null safety` | **Sub-block ID:** `concept-kotlin-syntax` | **Status:** Required
  - `Classes, data classes & sealed classes` | **Sub-block ID:** `concept-kotlin-oop` | **Status:** Required
  - `Collections & lambdas` | **Sub-block ID:** `concept-collections-lambdas` | **Status:** Required
  - `Coroutines & Flow` | **Sub-block ID:** `tool-coroutines-flow` | **Status:** Required
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Optional | **Shared with:** 6 other branches

### Parent Block: Android Studio & Build Tools
- **Block ID:** `block-android-tooling`
- **Type:** Core
- **Description:** The IDE, the build system and running apps on devices.
- **Sub-blocks:**
  - `Android Studio` | **Sub-block ID:** `tool-android-studio` | **Status:** Required
  - `Gradle` | **Sub-block ID:** `tool-gradle` | **Status:** Required
  - `Emulators, simulators & real devices` | **Sub-block ID:** `concept-emulators-devices` | **Status:** Required | **Shared with:** 3 other branches
  - `Debugging & logs` | **Sub-block ID:** `concept-debugging` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 3: Building UI

### Parent Block: App Fundamentals
- **Block ID:** `block-android-app-fundamentals`
- **Type:** Core
- **Description:** How an Android app starts, lives and talks to the system.
- **Sub-blocks:**
  - `Activities & lifecycle` | **Sub-block ID:** `concept-activity-lifecycle` | **Status:** Required
  - `Intents` | **Sub-block ID:** `concept-intents` | **Status:** Required
  - `Runtime permissions` | **Sub-block ID:** `concept-app-permissions` | **Status:** Required | **Shared with:** 2 other branches
  - `App manifest` | **Sub-block ID:** `concept-manifest` | **Status:** Required
  - `Main/UI thread & responsiveness` | **Sub-block ID:** `concept-main-ui-thread` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Jetpack Compose
- **Block ID:** `block-jetpack-compose`
- **Type:** Core
- **Description:** Build screens declaratively.
- **Sub-blocks:**
  - `Declarative UI` | **Sub-block ID:** `concept-declarative-ui` | **Status:** Required | **Shared with:** 2 other branches
  - `Composables & state` | **Sub-block ID:** `concept-compose-state` | **Status:** Required
  - `Layouts & modifiers` | **Sub-block ID:** `concept-compose-layouts` | **Status:** Required
  - `Lists (LazyColumn)` | **Sub-block ID:** `concept-lazy-lists` | **Status:** Required
  - `Material Design 3` | **Sub-block ID:** `tool-material-design` | **Status:** Required | **Shared with:** 3 other branches
  - `XML Views (legacy)` | **Sub-block ID:** `tool-xml-views` | **Status:** Optional

### Parent Block: Navigation
- **Block ID:** `block-android-navigation`
- **Type:** Core
- **Description:** Move between screens and open the app from links.
- **Sub-blocks:**
  - `Navigation Compose` | **Sub-block ID:** `tool-navigation-compose` | **Status:** Required
  - `Navigation patterns (tabs, stacks, drawers)` | **Sub-block ID:** `concept-navigation-patterns` | **Status:** Required | **Shared with:** 3 other branches
  - `Deep links` | **Sub-block ID:** `concept-deep-links` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-android-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a multi-screen offline app in Compose, e.g. a tip calculator or a flashcards app.

---

## Stage 4: Architecture & Data

### Parent Block: App Architecture
- **Block ID:** `block-android-app-architecture`
- **Type:** Core
- **Description:** Structure the app so it stays testable as it grows.
- **Sub-blocks:**
  - `MVVM` | **Sub-block ID:** `concept-mvvm` | **Status:** Required | **Shared with:** 2 other branches
  - `ViewModel` | **Sub-block ID:** `tool-viewmodel` | **Status:** Required
  - `Unidirectional data flow` | **Sub-block ID:** `concept-unidirectional-data-flow` | **Status:** Required | **Shared with:** 1 other branch
  - `Dependency injection` | **Sub-block ID:** `concept-dependency-injection` | **Status:** Required | **Shared with:** 1 other branch
  - `Hilt` | **Sub-block ID:** `tool-hilt` | **Status:** Recommended
  - `Koin` | **Sub-block ID:** `tool-koin` | **Status:** Alternative

### Parent Block: Networking
- **Block ID:** `block-android-networking`
- **Type:** Core
- **Description:** Talk to APIs and load remote data.
- **Sub-blocks:**
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches
  - `Retrofit` | **Sub-block ID:** `tool-retrofit` | **Status:** Recommended
  - `Ktor Client` | **Sub-block ID:** `tool-ktor-client` | **Status:** Alternative | **Shared with:** 1 other branch
  - `kotlinx.serialization` | **Sub-block ID:** `tool-kotlinx-serialization` | **Status:** Required
  - `Coil (image loading)` | **Sub-block ID:** `tool-coil` | **Status:** Required

### Parent Block: Local Storage
- **Block ID:** `block-android-local-storage`
- **Type:** Core
- **Description:** Keep data on the device and work offline.
- **Sub-blocks:**
  - `Room` | **Sub-block ID:** `tool-room` | **Status:** Required
  - `DataStore` | **Sub-block ID:** `tool-datastore` | **Status:** Required
  - `SQLite` | **Sub-block ID:** `tool-sqlite` | **Status:** Optional | **Shared with:** 5 other branches
  - `Offline-first & caching` | **Sub-block ID:** `concept-offline-first` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Background Work & Notifications
- **Block ID:** `block-android-background-notifications`
- **Type:** Core
- **Description:** Do work when the app is closed and bring users back.
- **Sub-blocks:**
  - `WorkManager` | **Sub-block ID:** `tool-workmanager` | **Status:** Required
  - `Push notifications` | **Sub-block ID:** `concept-push-notifications` | **Status:** Required | **Shared with:** 2 other branches
  - `Firebase Cloud Messaging` | **Sub-block ID:** `tool-fcm` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Authentication
- **Block ID:** `block-android-mobile-auth`
- **Type:** Core
- **Description:** Sign users in on a phone.
- **Sub-blocks:**
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Credential Manager` | **Sub-block ID:** `tool-credential-manager` | **Status:** Required
  - `Firebase Authentication` | **Sub-block ID:** `tool-firebase-auth` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-android-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build an API-backed app with sign-in, offline caching and notifications, e.g. a news reader.

---

## Stage 5: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-android-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Gemini in Android Studio` | **Sub-block ID:** `tool-gemini-android-studio` | **Status:** Recommended
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: AI Features on Android
- **Block ID:** `block-android-on-device-ai`
- **Type:** Optional
- **Description:** Add AI on the device or through a cloud model.
- **Sub-blocks:**
  - `ML Kit` | **Sub-block ID:** `tool-ml-kit` | **Status:** Required
  - `Gemini Nano (on-device)` | **Sub-block ID:** `tool-gemini-nano` | **Status:** Required
  - `Firebase AI Logic` | **Sub-block ID:** `tool-firebase-ai-logic` | **Status:** Required | **Shared with:** 1 other branch
  - `Calling cloud LLMs through your backend` | **Sub-block ID:** `concept-llm-via-backend` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 6: Quality & Release

### Parent Block: Testing
- **Block ID:** `block-android-testing`
- **Type:** Core
- **Description:** Test logic and screens before every release.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `UI testing` | **Sub-block ID:** `concept-ui-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `JUnit` | **Sub-block ID:** `tool-junit` | **Status:** Required | **Shared with:** 1 other branch
  - `Compose UI testing` | **Sub-block ID:** `tool-compose-testing` | **Status:** Required
  - `Espresso` | **Sub-block ID:** `tool-espresso` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Maestro` | **Sub-block ID:** `tool-maestro` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Performance
- **Block ID:** `block-android-performance`
- **Type:** Core
- **Description:** Fast start-up, smooth scrolling and a small download.
- **Sub-blocks:**
  - `Android Studio Profiler` | **Sub-block ID:** `tool-android-profiler` | **Status:** Required
  - `Baseline Profiles` | **Sub-block ID:** `tool-baseline-profiles` | **Status:** Required
  - `App size & startup time` | **Sub-block ID:** `concept-app-size` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: App Security
- **Block ID:** `block-android-app-security`
- **Type:** Core
- **Description:** Protect user data on a device you do not control.
- **Sub-blocks:**
  - `Android Keystore` | **Sub-block ID:** `tool-android-keystore` | **Status:** Required
  - `Code shrinking & obfuscation (R8)` | **Sub-block ID:** `tool-r8` | **Status:** Required
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `OWASP Mobile Top 10` | **Sub-block ID:** `concept-owasp-mobile-top-10` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: CI/CD
- **Block ID:** `block-android-mobile-ci-cd`
- **Type:** Core
- **Description:** Build, test and distribute automatically.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Required | **Shared with:** 13 other branches
  - `Fastlane` | **Sub-block ID:** `tool-fastlane` | **Status:** Required | **Shared with:** 2 other branches
  - `Firebase App Distribution` | **Sub-block ID:** `tool-firebase-app-distribution` | **Status:** Optional

### Parent Block: Publishing
- **Block ID:** `block-android-publishing`
- **Type:** Core
- **Description:** Get the app on Google Play and keep it healthy.
- **Sub-blocks:**
  - `Google Play Console` | **Sub-block ID:** `tool-play-console` | **Status:** Required | **Shared with:** 1 other branch
  - `App signing` | **Sub-block ID:** `concept-app-signing` | **Status:** Required
  - `Android App Bundles` | **Sub-block ID:** `tool-aab` | **Status:** Required
  - `Store listing & ASO` | **Sub-block ID:** `concept-aso` | **Status:** Required | **Shared with:** 2 other branches
  - `Beta testing & staged rollouts` | **Sub-block ID:** `concept-staged-rollouts` | **Status:** Required | **Shared with:** 2 other branches
  - `Firebase Crashlytics` | **Sub-block ID:** `tool-crashlytics` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-android-advanced-projects`
- **Type:** Checkpoint
- **Description:** Publish a tested app on Google Play with CI/CD, crash reporting and a staged rollout.

---

## Stage 7: Going Further

### Parent Block: Accessibility
- **Block ID:** `block-android-mobile-accessibility`
- **Type:** Optional
- **Description:** Apps everyone can use.
- **Sub-blocks:**
  - `Screen reader testing` | **Sub-block ID:** `concept-screen-reader-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `TalkBack` | **Sub-block ID:** `tool-talkback` | **Status:** Required
  - `Scalable text & touch targets` | **Sub-block ID:** `concept-dynamic-text` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Kotlin Multiplatform
- **Block ID:** `block-kotlin-multiplatform`
- **Type:** Optional
- **Description:** Share Kotlin code with iOS and other platforms.
- **Sub-blocks:**
  - `Kotlin Multiplatform` | **Sub-block ID:** `tool-kmp` | **Status:** Required | **Shared with:** 1 other branch
  - `Sharing business logic across platforms` | **Sub-block ID:** `concept-shared-business-logic` | **Status:** Required

### Parent Block: Other Form Factors
- **Block ID:** `block-android-form-factors`
- **Type:** Optional
- **Description:** Android beyond the phone.
- **Sub-blocks:**
  - `Wear OS` | **Sub-block ID:** `tool-wear-os` | **Status:** Required
  - `Android TV` | **Sub-block ID:** `tool-android-tv` | **Status:** Required
  - `Android Auto` | **Sub-block ID:** `tool-android-auto` | **Status:** Required

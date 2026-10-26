# iOS Development Roadmap

*Shelf 1: Software Development · branch `ios-development` · prefix `ios`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Shared foundations first; then Swift as a language (including async/await and actors) before any UI framework.
- SwiftUI is the main UI path; UIKit is optional and kept for reading older code and for interop.
- Apple's Human Interface Guidelines sit next to SwiftUI because App Review checks them, not as a design extra.
- On-device AI (Core ML, Apple's Foundation Models framework) is optional; AI-assisted coding in Xcode is core.
- Code signing, TestFlight and App Review are their own release stage, since they block most first-time publishers.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, xmobile, desktop, csf, qa, devops, sre, cloud, sysadmin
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
- **Shared with:** fe, be, fs, android, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Language & Tools

### Parent Block: Swift
- **Block ID:** `block-swift`
- **Type:** Core
- **Description:** The language of Apple platforms.
- **Shared with:** desktop
- **Sub-blocks:**
  - `Syntax, types & optionals` | **Sub-block ID:** `concept-swift-syntax` | **Status:** Required
  - `Structs, classes & value types` | **Sub-block ID:** `concept-structs-classes` | **Status:** Required
  - `Protocols & generics` | **Sub-block ID:** `concept-protocols-generics` | **Status:** Required
  - `Closures & error handling` | **Sub-block ID:** `concept-closures-errors` | **Status:** Required
  - `Swift concurrency (async/await, actors)` | **Sub-block ID:** `tool-swift-concurrency` | **Status:** Required

### Parent Block: Xcode & Tooling
- **Block ID:** `block-xcode-tooling`
- **Type:** Core
- **Description:** The IDE, packages and running apps on devices.
- **Sub-blocks:**
  - `Xcode` | **Sub-block ID:** `tool-xcode` | **Status:** Required
  - `Swift Package Manager` | **Sub-block ID:** `tool-swift-package-manager` | **Status:** Required
  - `Emulators, simulators & real devices` | **Sub-block ID:** `concept-emulators-devices` | **Status:** Required | **Shared with:** 3 other branches
  - `Debugging & logs` | **Sub-block ID:** `concept-debugging` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 3: Building UI

### Parent Block: SwiftUI
- **Block ID:** `block-swiftui`
- **Type:** Core
- **Description:** Build screens declaratively.
- **Sub-blocks:**
  - `Declarative UI` | **Sub-block ID:** `concept-declarative-ui` | **Status:** Required | **Shared with:** 2 other branches
  - `State & data flow (@State, @Observable)` | **Sub-block ID:** `concept-swiftui-state` | **Status:** Required
  - `Layout & modifiers` | **Sub-block ID:** `concept-swiftui-layout` | **Status:** Required
  - `Lists & grids` | **Sub-block ID:** `concept-swiftui-lists` | **Status:** Required
  - `Main/UI thread & responsiveness` | **Sub-block ID:** `concept-main-ui-thread` | **Status:** Required | **Shared with:** 2 other branches
  - `Human Interface Guidelines` | **Sub-block ID:** `tool-human-interface-guidelines` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Navigation
- **Block ID:** `block-ios-navigation`
- **Type:** Core
- **Description:** Move between screens and open the app from links.
- **Sub-blocks:**
  - `NavigationStack` | **Sub-block ID:** `tool-navigationstack` | **Status:** Required
  - `Navigation patterns (tabs, stacks, drawers)` | **Sub-block ID:** `concept-navigation-patterns` | **Status:** Required | **Shared with:** 3 other branches
  - `Deep links` | **Sub-block ID:** `concept-deep-links` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: UIKit
- **Block ID:** `block-uikit`
- **Type:** Optional
- **Description:** The older UI framework, still common in existing apps.
- **Sub-blocks:**
  - `UIKit basics` | **Sub-block ID:** `tool-uikit-basics` | **Status:** Required
  - `Auto Layout` | **Sub-block ID:** `concept-auto-layout` | **Status:** Required
  - `SwiftUI and UIKit interop` | **Sub-block ID:** `concept-swiftui-uikit-interop` | **Status:** Required

### Parent Block: App Fundamentals
- **Block ID:** `block-ios-app-fundamentals`
- **Type:** Core
- **Description:** How an iOS app starts, lives and asks for access.
- **Sub-blocks:**
  - `App lifecycle & scenes` | **Sub-block ID:** `concept-app-lifecycle-scenes` | **Status:** Required
  - `Runtime permissions` | **Sub-block ID:** `concept-app-permissions` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ios-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a multi-screen offline SwiftUI app, e.g. a habit tracker or a unit converter.

---

## Stage 4: Architecture & Data

### Parent Block: App Architecture
- **Block ID:** `block-ios-app-architecture`
- **Type:** Core
- **Description:** Structure the app so it stays testable as it grows.
- **Sub-blocks:**
  - `MVVM` | **Sub-block ID:** `concept-mvvm` | **Status:** Required | **Shared with:** 2 other branches
  - `Unidirectional data flow` | **Sub-block ID:** `concept-unidirectional-data-flow` | **Status:** Required | **Shared with:** 1 other branch
  - `Dependency injection` | **Sub-block ID:** `concept-dependency-injection` | **Status:** Required | **Shared with:** 1 other branch
  - `Combine` | **Sub-block ID:** `tool-combine` | **Status:** Optional

### Parent Block: Networking
- **Block ID:** `block-ios-networking`
- **Type:** Core
- **Description:** Talk to APIs and load remote data.
- **Sub-blocks:**
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches
  - `URLSession` | **Sub-block ID:** `tool-urlsession` | **Status:** Required
  - `Codable` | **Sub-block ID:** `tool-codable` | **Status:** Required

### Parent Block: Local Storage
- **Block ID:** `block-ios-local-storage`
- **Type:** Core
- **Description:** Keep data on the device and work offline.
- **Sub-blocks:**
  - `SwiftData` | **Sub-block ID:** `tool-swiftdata` | **Status:** Recommended
  - `Core Data` | **Sub-block ID:** `tool-core-data` | **Status:** Alternative
  - `UserDefaults` | **Sub-block ID:** `tool-userdefaults` | **Status:** Required
  - `SQLite` | **Sub-block ID:** `tool-sqlite` | **Status:** Optional | **Shared with:** 5 other branches
  - `Offline-first & caching` | **Sub-block ID:** `concept-offline-first` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Background Work & Notifications
- **Block ID:** `block-ios-background-notifications`
- **Type:** Core
- **Description:** Do work in the background and bring users back.
- **Sub-blocks:**
  - `Background tasks` | **Sub-block ID:** `tool-background-tasks` | **Status:** Required
  - `Push notifications` | **Sub-block ID:** `concept-push-notifications` | **Status:** Required | **Shared with:** 2 other branches
  - `APNs` | **Sub-block ID:** `tool-apns` | **Status:** Required

### Parent Block: Authentication
- **Block ID:** `block-ios-mobile-auth`
- **Type:** Core
- **Description:** Sign users in on a phone.
- **Sub-blocks:**
  - `OAuth 2.0 & OpenID Connect` | **Sub-block ID:** `concept-oauth-oidc` | **Status:** Required | **Shared with:** 6 other branches
  - `Passkeys (WebAuthn)` | **Sub-block ID:** `concept-passkeys` | **Status:** Required | **Shared with:** 6 other branches
  - `Sign in with Apple` | **Sub-block ID:** `tool-sign-in-with-apple` | **Status:** Required
  - `Firebase Authentication` | **Sub-block ID:** `tool-firebase-auth` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-ios-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build an API-backed app with sign-in, offline storage and notifications, e.g. a weather or reading-list app.

---

## Stage 5: AI in Development

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ios-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Xcode coding intelligence` | **Sub-block ID:** `tool-xcode-intelligence` | **Status:** Recommended
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: AI Features on iOS
- **Block ID:** `block-ios-on-device-ai`
- **Type:** Optional
- **Description:** Add AI on the device or through a cloud model.
- **Sub-blocks:**
  - `Core ML` | **Sub-block ID:** `tool-core-ml` | **Status:** Required
  - `Foundation Models framework` | **Sub-block ID:** `tool-foundation-models` | **Status:** Required
  - `Vision framework` | **Sub-block ID:** `tool-vision-framework` | **Status:** Required
  - `Calling cloud LLMs through your backend` | **Sub-block ID:** `concept-llm-via-backend` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 6: Quality & Release

### Parent Block: Testing
- **Block ID:** `block-ios-testing`
- **Type:** Core
- **Description:** Test logic and screens before every release.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `UI testing` | **Sub-block ID:** `concept-ui-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Swift Testing` | **Sub-block ID:** `tool-swift-testing` | **Status:** Recommended
  - `XCTest` | **Sub-block ID:** `tool-xctest` | **Status:** Required
  - `XCUITest` | **Sub-block ID:** `tool-xcuitest` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Performance
- **Block ID:** `block-ios-performance`
- **Type:** Core
- **Description:** Fast launch, smooth scrolling and no leaks.
- **Sub-blocks:**
  - `Instruments` | **Sub-block ID:** `tool-instruments` | **Status:** Required
  - `Memory management & ARC` | **Sub-block ID:** `concept-memory-arc` | **Status:** Required
  - `App size & startup time` | **Sub-block ID:** `concept-app-size` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: App Security
- **Block ID:** `block-ios-app-security`
- **Type:** Core
- **Description:** Protect user data on a device you do not control.
- **Sub-blocks:**
  - `Keychain` | **Sub-block ID:** `tool-keychain` | **Status:** Required
  - `App Transport Security` | **Sub-block ID:** `tool-app-transport-security` | **Status:** Required
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `OWASP Mobile Top 10` | **Sub-block ID:** `concept-owasp-mobile-top-10` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: CI/CD
- **Block ID:** `block-ios-mobile-ci-cd`
- **Type:** Core
- **Description:** Build, test and distribute automatically.
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Xcode Cloud` | **Sub-block ID:** `tool-xcode-cloud` | **Status:** Recommended
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Alternative | **Shared with:** 13 other branches
  - `Fastlane` | **Sub-block ID:** `tool-fastlane` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Publishing
- **Block ID:** `block-ios-publishing`
- **Type:** Core
- **Description:** Get through App Review and onto the App Store.
- **Sub-blocks:**
  - `App Store Connect` | **Sub-block ID:** `tool-app-store-connect` | **Status:** Required | **Shared with:** 2 other branches
  - `Certificates & provisioning profiles` | **Sub-block ID:** `concept-code-signing-provisioning` | **Status:** Required
  - `TestFlight` | **Sub-block ID:** `tool-testflight` | **Status:** Required | **Shared with:** 1 other branch
  - `App Review guidelines` | **Sub-block ID:** `concept-app-review-guidelines` | **Status:** Required
  - `Store listing & ASO` | **Sub-block ID:** `concept-aso` | **Status:** Required | **Shared with:** 2 other branches
  - `Beta testing & staged rollouts` | **Sub-block ID:** `concept-staged-rollouts` | **Status:** Required | **Shared with:** 2 other branches
  - `Firebase Crashlytics` | **Sub-block ID:** `tool-crashlytics` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ios-advanced-projects`
- **Type:** Checkpoint
- **Description:** Publish a tested app on the App Store through TestFlight, with CI/CD and crash reporting.

---

## Stage 7: Going Further

### Parent Block: Accessibility
- **Block ID:** `block-ios-mobile-accessibility`
- **Type:** Optional
- **Description:** Apps everyone can use.
- **Sub-blocks:**
  - `Screen reader testing` | **Sub-block ID:** `concept-screen-reader-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `VoiceOver` | **Sub-block ID:** `tool-voiceover` | **Status:** Required
  - `Scalable text & touch targets` | **Sub-block ID:** `concept-dynamic-text` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Widgets & App Intents
- **Block ID:** `block-widgets-intents`
- **Type:** Optional
- **Description:** Show up outside the app: widgets, Siri and Shortcuts.
- **Sub-blocks:**
  - `WidgetKit` | **Sub-block ID:** `tool-widgetkit` | **Status:** Required
  - `App Intents` | **Sub-block ID:** `tool-app-intents` | **Status:** Required

### Parent Block: Other Apple Platforms
- **Block ID:** `block-apple-platforms`
- **Type:** Optional
- **Description:** Bring the app to watch, Mac and headset.
- **Sub-blocks:**
  - `watchOS` | **Sub-block ID:** `tool-watchos` | **Status:** Required
  - `SwiftUI for macOS` | **Sub-block ID:** `tool-swiftui-macos` | **Status:** Required | **Shared with:** 1 other branch
  - `visionOS` | **Sub-block ID:** `tool-visionos` | **Status:** Required | **Shared with:** 1 other branch

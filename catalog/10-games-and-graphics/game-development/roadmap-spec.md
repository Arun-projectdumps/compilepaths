# Game Development Roadmap

*Shelf 10: Games & Graphics · branch `game-development` · prefix `gamedev`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Game fundamentals (the game loop, math, input) come before an engine, so engine features make sense.
- One engine is chosen early and its language follows: C# for Unity, C++ or Blueprints for Unreal, GDScript for Godot.
- 2D comes before 3D, because the same ideas are much easier to debug in two dimensions.
- Game architecture and AI come after the first games are built, when there is code to organise.
- Shipping is a full stage: finishing and releasing a game is the skill studios hire for.

---

## Stage 1: Foundations

### Parent Block: How Games Work
- **Block ID:** `block-game-dev-basics`
- **Type:** Core
- **Description:** The core ideas every game is built on.
- **Sub-blocks:**
  - `The game loop` | **Sub-block ID:** `concept-game-loop` | **Status:** Required
  - `Input handling` | **Sub-block ID:** `concept-input-handling` | **Status:** Required
  - `Collisions & physics basics` | **Sub-block ID:** `concept-collisions-physics` | **Status:** Required
  - `Game states & scenes` | **Sub-block ID:** `concept-game-states` | **Status:** Required

### Parent Block: Math for Games & Graphics
- **Block ID:** `block-game-math`
- **Type:** Core
- **Description:** The maths that moves and draws everything on screen.
- **Shared with:** graphics, xr
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Vectors & trigonometry` | **Sub-block ID:** `concept-vectors-trigonometry` | **Status:** Required | **Shared with:** 2 other branches
  - `3D transformations & coordinate spaces` | **Sub-block ID:** `concept-transformations-3d` | **Status:** Required | **Shared with:** 4 other branches
  - `Quaternions & rotations` | **Sub-block ID:** `concept-quaternions` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: Engine & Language

### Parent Block: Game Engine
- **Block ID:** `block-game-engine`
- **Type:** Choice
- **Description:** One engine to build in; the concepts transfer between them.
- **Shared with:** gamedesign, techart
- **Sub-blocks:**
  - `Unity` | **Sub-block ID:** `tool-unity` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Unreal Engine` | **Sub-block ID:** `tool-unreal-engine` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Godot` | **Sub-block ID:** `tool-godot` | **Status:** Alternative | **Shared with:** 2 other branches

### Parent Block: Engine Language
- **Block ID:** `block-engine-language`
- **Type:** Choice
- **Description:** The language for the engine you chose.
- **Sub-blocks:**
  - `C#` | **Sub-block ID:** `tool-csharp` | **Status:** Required | **Shared with:** 4 other branches
  - `Modern C++` | **Sub-block ID:** `block-modern-cpp` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches
  - `Unreal Blueprints` | **Sub-block ID:** `tool-blueprints` | **Status:** Required
  - `GDScript` | **Sub-block ID:** `tool-gdscript` | **Status:** Required

### Parent Block: Version Control for Games
- **Block ID:** `block-version-control-games`
- **Type:** Core
- **Description:** Version code and large binary assets.
- **Sub-blocks:**
  - `Version Control` | **Sub-block ID:** `block-version-control` | **Status:** Required | **Linked block** | **Shared with:** 26 other branches
  - `Git LFS for large assets` | **Sub-block ID:** `concept-git-lfs` | **Status:** Required
  - `Perforce` | **Sub-block ID:** `tool-perforce` | **Status:** Optional

---

## Stage 3: Making Games

### Parent Block: 2D Games
- **Block ID:** `block-2d-games`
- **Type:** Core
- **Description:** Build complete 2D games.
- **Sub-blocks:**
  - `Sprites & animation` | **Sub-block ID:** `concept-sprites-animation` | **Status:** Required
  - `Tilemaps` | **Sub-block ID:** `concept-tilemaps` | **Status:** Required
  - `2D physics` | **Sub-block ID:** `concept-2d-physics` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-gamedev-beginner-projects`
- **Type:** Checkpoint
- **Description:** Finish three small 2D games (e.g. Pong, a platformer, a top-down shooter), each with a title screen and a game-over state.

---

## Stage 4: 3D & Systems

### Parent Block: 3D Games
- **Block ID:** `block-3d-games`
- **Type:** Core
- **Description:** Move into three dimensions.
- **Sub-blocks:**
  - `3D scenes, cameras & lighting` | **Sub-block ID:** `concept-3d-scenes-cameras` | **Status:** Required | **Shared with:** 1 other branch
  - `Importing 3D assets` | **Sub-block ID:** `concept-importing-3d-assets` | **Status:** Required | **Shared with:** 1 other branch
  - `Character controllers` | **Sub-block ID:** `concept-character-controllers` | **Status:** Required

### Parent Block: Game Architecture
- **Block ID:** `block-game-architecture`
- **Type:** Core
- **Description:** Keep a growing game's code manageable.
- **Sub-blocks:**
  - `Entity-component-system` | **Sub-block ID:** `concept-ecs` | **Status:** Required
  - `Game programming patterns` | **Sub-block ID:** `concept-game-patterns` | **Status:** Required
  - `State machines` | **Sub-block ID:** `concept-state-machines-games` | **Status:** Required
  - `Save systems` | **Sub-block ID:** `concept-save-systems` | **Status:** Required

### Parent Block: Game AI
- **Block ID:** `block-game-ai`
- **Type:** Core
- **Description:** Make enemies and characters behave believably.
- **Sub-blocks:**
  - `Pathfinding (A*)` | **Sub-block ID:** `concept-pathfinding-astar` | **Status:** Required
  - `Behaviour trees` | **Sub-block ID:** `concept-behavior-trees` | **Status:** Required
  - `Steering behaviours` | **Sub-block ID:** `concept-steering-behaviors` | **Status:** Required

### Parent Block: Audio & UI
- **Block ID:** `block-game-audio-ui`
- **Type:** Core
- **Description:** Sound and interface that make a game feel finished.
- **Sub-blocks:**
  - `Game audio` | **Sub-block ID:** `concept-game-audio` | **Status:** Required
  - `Game UI & HUD` | **Sub-block ID:** `concept-game-ui-hud` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-gamedev-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a 3D game with enemy AI, a save system and a menu, and enter it in a game jam.

---

## Stage 5: Multiplayer, Performance & Shipping

### Parent Block: Multiplayer
- **Block ID:** `block-multiplayer`
- **Type:** Optional
- **Description:** Games played together over a network.
- **Sub-blocks:**
  - `Netcode & state synchronisation` | **Sub-block ID:** `concept-netcode-sync` | **Status:** Required
  - `Client-server vs peer-to-peer` | **Sub-block ID:** `concept-client-server-p2p` | **Status:** Required
  - `Lag compensation & prediction` | **Sub-block ID:** `concept-lag-compensation` | **Status:** Required

### Parent Block: Game Performance
- **Block ID:** `block-game-performance`
- **Type:** Core
- **Description:** Hit a steady frame rate on your target hardware.
- **Shared with:** techart
- **Sub-blocks:**
  - `Profiling & the frame budget` | **Sub-block ID:** `concept-frame-budget-profiling` | **Status:** Required | **Shared with:** 1 other branch
  - `Draw calls & batching` | **Sub-block ID:** `concept-draw-calls-batching` | **Status:** Required | **Shared with:** 3 other branches
  - `Culling & level of detail` | **Sub-block ID:** `concept-culling-lod` | **Status:** Required | **Shared with:** 3 other branches
  - `Memory & object pooling` | **Sub-block ID:** `concept-memory-pooling` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Shipping Games
- **Block ID:** `block-shipping-games`
- **Type:** Core
- **Description:** Release, sell and support a game.
- **Sub-blocks:**
  - `Steam & Steamworks` | **Sub-block ID:** `tool-steamworks` | **Status:** Required
  - `itch.io` | **Sub-block ID:** `tool-itch-io` | **Status:** Required
  - `Console & mobile porting` | **Sub-block ID:** `concept-platform-porting` | **Status:** Required
  - `Monetisation models` | **Sub-block ID:** `concept-game-monetization` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: AI in Game Development
- **Block ID:** `block-ai-in-game-dev`
- **Type:** Optional
- **Description:** Use AI tools for code and assets responsibly.
- **Sub-blocks:**
  - `AI tools for code & prototyping` | **Sub-block ID:** `concept-ai-assisted-game-dev` | **Status:** Required
  - `AI-generated assets & their licensing` | **Sub-block ID:** `concept-ai-generated-assets` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-gamedev-advanced-projects`
- **Type:** Checkpoint
- **Description:** Release a polished game on itch.io or Steam, with a trailer, store page, bug fixes after launch and a post-mortem.

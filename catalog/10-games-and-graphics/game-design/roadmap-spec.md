# Game Design Roadmap

*Shelf 10: Games & Graphics · branch `game-design` · prefix `gamedesign`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Design theory (MDA, core loops, motivation) comes first, so designs are judged by the experience they create.
- Paper prototyping comes before the engine: ideas are cheaper to test on paper.
- Systems, level and narrative design each get a block, as they are separate specialisations in studios.
- Playtesting is core; a design is only as good as what players actually do with it.
- The engine block is shared with Game Development, so designers who prototype in an engine keep that progress.

---

## Stage 1: Design Foundations

### Parent Block: Game Design Foundations
- **Block ID:** `block-game-design-foundations`
- **Type:** Core
- **Description:** What makes play engaging.
- **Sub-blocks:**
  - `MDA framework` | **Sub-block ID:** `concept-mda-framework` | **Status:** Required
  - `Core loops` | **Sub-block ID:** `concept-core-loops` | **Status:** Required
  - `Player motivation & psychology` | **Sub-block ID:** `concept-player-motivation` | **Status:** Required
  - `Genres & conventions` | **Sub-block ID:** `concept-genres-conventions` | **Status:** Required

### Parent Block: Prototyping
- **Block ID:** `block-prototyping-design`
- **Type:** Core
- **Description:** Test ideas quickly and cheaply.
- **Sub-blocks:**
  - `Paper prototyping` | **Sub-block ID:** `concept-paper-prototyping` | **Status:** Required
  - `Digital prototyping` | **Sub-block ID:** `concept-digital-prototyping` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-gamedesign-beginner-projects`
- **Type:** Checkpoint
- **Description:** Design a board or card game, playtest it with five people and rewrite the rules twice based on what you see.

---

## Stage 2: Design Disciplines

### Parent Block: Systems & Economy Design
- **Block ID:** `block-systems-design`
- **Type:** Core
- **Description:** Design the rules and numbers behind the game.
- **Sub-blocks:**
  - `Game economy & balancing` | **Sub-block ID:** `concept-game-economy-balancing` | **Status:** Required
  - `Progression & rewards` | **Sub-block ID:** `concept-progression-rewards` | **Status:** Required
  - `Balancing with spreadsheets` | **Sub-block ID:** `concept-balancing-spreadsheets` | **Status:** Required

### Parent Block: Level Design
- **Block ID:** `block-level-design`
- **Type:** Core
- **Description:** Build spaces that guide and challenge players.
- **Sub-blocks:**
  - `Level design principles` | **Sub-block ID:** `concept-level-design-principles` | **Status:** Required
  - `Greyboxing & blockouts` | **Sub-block ID:** `concept-greyboxing` | **Status:** Required
  - `Pacing & flow` | **Sub-block ID:** `concept-pacing-flow` | **Status:** Required

### Parent Block: Narrative Design
- **Block ID:** `block-narrative-design`
- **Type:** Core
- **Description:** Tell stories through play.
- **Sub-blocks:**
  - `Game narrative & storytelling` | **Sub-block ID:** `concept-game-narrative` | **Status:** Required
  - `Twine / ink` | **Sub-block ID:** `tool-twine-ink` | **Status:** Required

---

## Stage 3: Building & Testing

### Parent Block: Game Engine
- **Block ID:** `block-game-engine`
- **Type:** Choice
- **Description:** One engine to build in; the concepts transfer between them.
- **Shared with:** gamedev, techart
- **Sub-blocks:**
  - `Unity` | **Sub-block ID:** `tool-unity` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Unreal Engine` | **Sub-block ID:** `tool-unreal-engine` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Godot` | **Sub-block ID:** `tool-godot` | **Status:** Alternative | **Shared with:** 2 other branches

### Parent Block: Playtesting & Analytics
- **Block ID:** `block-playtesting-analytics`
- **Type:** Core
- **Description:** Learn what players actually do.
- **Sub-blocks:**
  - `Running playtests` | **Sub-block ID:** `concept-playtesting` | **Status:** Required
  - `Usability testing` | **Sub-block ID:** `concept-usability-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Game analytics & telemetry` | **Sub-block ID:** `concept-game-analytics` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-gamedesign-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Prototype a level or system in an engine, run two rounds of playtests and document what changed and why.

---

## Stage 4: Professional Practice

### Parent Block: Communicating Designs
- **Block ID:** `block-design-documentation-games`
- **Type:** Core
- **Description:** Get a team to build what you designed.
- **Sub-blocks:**
  - `Game design documents` | **Sub-block ID:** `concept-game-design-documents` | **Status:** Required
  - `Pitching a game` | **Sub-block ID:** `concept-pitching-games` | **Status:** Required

### Parent Block: Monetisation & Ethics
- **Block ID:** `block-design-ethics-business`
- **Type:** Core
- **Description:** Design that respects players.
- **Sub-blocks:**
  - `Monetisation models` | **Sub-block ID:** `concept-game-monetization` | **Status:** Required | **Shared with:** 1 other branch
  - `Ethical design (dark patterns, loot boxes)` | **Sub-block ID:** `concept-ethical-game-design` | **Status:** Required
  - `Accessibility in games` | **Sub-block ID:** `concept-accessibility-games` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-gamedesign-advanced-projects`
- **Type:** Checkpoint
- **Description:** Lead the design of a game jam team: a one-page design, a playable build and a playtest report.

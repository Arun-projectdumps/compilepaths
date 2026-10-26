# Technical Art Roadmap

*Shelf 10: Games & Graphics · branch `technical-art` · prefix `techart`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Art fundamentals and 3D modelling come first; technical artists must speak the artists' language.
- Shaders are shared with Graphics Programming, approached through node graphs first and code second.
- Rigging, animation and VFX each get a block, since technical artists support all of them.
- Pipeline tools and scripting (Python) are core, because automating artists' work is a large part of the job.
- Performance budgets are shared with Game Development: art has to run at frame rate.

---

## Stage 1: Art & 3D Foundations

### Parent Block: Art Fundamentals
- **Block ID:** `block-art-fundamentals`
- **Type:** Core
- **Description:** The visual basics every artist uses.
- **Sub-blocks:**
  - `Color & composition` | **Sub-block ID:** `concept-color-composition` | **Status:** Required
  - `Form, light & shadow` | **Sub-block ID:** `concept-form-lighting-art` | **Status:** Required

### Parent Block: 3D Content Creation
- **Block ID:** `block-3d-content-creation`
- **Type:** Core
- **Description:** Make game-ready 3D assets.
- **Sub-blocks:**
  - `3D modelling basics` | **Sub-block ID:** `concept-3d-modeling-basics` | **Status:** Required
  - `UV unwrapping & texturing` | **Sub-block ID:** `concept-uv-texturing` | **Status:** Required
  - `PBR materials` | **Sub-block ID:** `concept-pbr-materials` | **Status:** Required

### Parent Block: Content Creation Tools
- **Block ID:** `block-dcc-tools`
- **Type:** Choice
- **Description:** The main tools for creating assets.
- **Sub-blocks:**
  - `Blender` | **Sub-block ID:** `tool-blender` | **Status:** Recommended
  - `Maya / 3ds Max` | **Sub-block ID:** `tool-maya-3dsmax` | **Status:** Alternative
  - `Substance 3D Painter & Designer` | **Sub-block ID:** `tool-substance-3d` | **Status:** Required
  - `Houdini` | **Sub-block ID:** `tool-houdini` | **Status:** Optional

---

## Stage 2: In the Engine

### Parent Block: Game Engine
- **Block ID:** `block-game-engine`
- **Type:** Choice
- **Description:** One engine to build in; the concepts transfer between them.
- **Shared with:** gamedev, gamedesign
- **Sub-blocks:**
  - `Unity` | **Sub-block ID:** `tool-unity` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Unreal Engine` | **Sub-block ID:** `tool-unreal-engine` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Godot` | **Sub-block ID:** `tool-godot` | **Status:** Alternative | **Shared with:** 2 other branches

### Parent Block: Shader Programming
- **Block ID:** `block-shader-programming`
- **Type:** Core
- **Description:** Programs that run on the GPU to draw every pixel.
- **Shared with:** graphics
- **Sub-blocks:**
  - `Vertex & fragment shaders` | **Sub-block ID:** `concept-shaders-intro` | **Status:** Required | **Shared with:** 1 other branch
  - `HLSL / GLSL` | **Sub-block ID:** `tool-hlsl-glsl` | **Status:** Required | **Shared with:** 1 other branch
  - `Shader graphs & node materials` | **Sub-block ID:** `concept-shader-graphs` | **Status:** Required | **Shared with:** 1 other branch
  - `Lighting models (Phong, PBR)` | **Sub-block ID:** `concept-lighting-models` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-techart-beginner-projects`
- **Type:** Checkpoint
- **Description:** Model, texture and import a prop into an engine, then write a shader for it (e.g. dissolve or wetness).

---

## Stage 3: Animation & Effects

### Parent Block: Rigging & Animation
- **Block ID:** `block-rigging-animation`
- **Type:** Core
- **Description:** Make characters move.
- **Sub-blocks:**
  - `Rigging & skinning` | **Sub-block ID:** `concept-rigging-skinning` | **Status:** Required
  - `Animation pipelines & retargeting` | **Sub-block ID:** `concept-animation-pipelines` | **Status:** Required

### Parent Block: Real-Time VFX
- **Block ID:** `block-vfx`
- **Type:** Core
- **Description:** Fire, magic, smoke and impacts.
- **Sub-blocks:**
  - `Particle systems & VFX` | **Sub-block ID:** `concept-particle-systems` | **Status:** Required
  - `Flipbooks & baked simulations` | **Sub-block ID:** `concept-flipbooks-simulations` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-techart-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a rigged, animated character with a set of real-time VFX, running at a stated frame rate in the engine.

---

## Stage 4: Pipelines & Performance

### Parent Block: Pipelines & Tools
- **Block ID:** `block-art-pipelines`
- **Type:** Core
- **Description:** Make artists faster with tools and automation.
- **Sub-blocks:**
  - `Asset pipelines & naming conventions` | **Sub-block ID:** `concept-asset-pipelines` | **Status:** Required
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Scripting content tools (Python in Blender or Maya)` | **Sub-block ID:** `concept-dcc-scripting` | **Status:** Required
  - `Procedural generation` | **Sub-block ID:** `concept-procedural-generation` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Game Performance
- **Block ID:** `block-game-performance`
- **Type:** Core
- **Description:** Hit a steady frame rate on your target hardware.
- **Shared with:** gamedev
- **Sub-blocks:**
  - `Profiling & the frame budget` | **Sub-block ID:** `concept-frame-budget-profiling` | **Status:** Required | **Shared with:** 1 other branch
  - `Draw calls & batching` | **Sub-block ID:** `concept-draw-calls-batching` | **Status:** Required | **Shared with:** 3 other branches
  - `Culling & level of detail` | **Sub-block ID:** `concept-culling-lod` | **Status:** Required | **Shared with:** 3 other branches
  - `Memory & object pooling` | **Sub-block ID:** `concept-memory-pooling` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Art Budgets
- **Block ID:** `block-art-budgets`
- **Type:** Core
- **Description:** Keep assets within technical limits.
- **Sub-blocks:**
  - `Texture & polygon budgets` | **Sub-block ID:** `concept-texture-poly-budgets` | **Status:** Required
  - `Shader complexity & overdraw` | **Sub-block ID:** `concept-shader-complexity` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-techart-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a Python tool that automates an artist task (e.g. export and validation) and document how much time it saves.

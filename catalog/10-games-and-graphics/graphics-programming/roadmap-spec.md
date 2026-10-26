# Graphics Programming Roadmap

*Shelf 10: Games & Graphics · branch `graphics-programming` · prefix `graphics`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- C++ and linear algebra come first; every graphics API is C or C++, and every image is matrix maths.
- The rendering pipeline is learned conceptually before an API, so API calls map onto stages you understand.
- OpenGL is recommended for learning; Vulkan, DirectX 12 and Metal are taught as the modern, explicit alternatives.
- Lighting and materials come before advanced rendering, because physically based shading is the base of modern renderers.
- GPU architecture is linked from the GPU Programming branch.

---

## Stage 1: Foundations

### Parent Block: Modern C++
- **Block ID:** `block-modern-cpp`
- **Type:** Core
- **Description:** C++ as it is written today: safe, fast and expressive.
- **Shared with:** sysprog, compiler, hpc, gpu, perf, gamedev, robotics, autonomous, quant, scicomp
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `RAII & smart pointers` | **Sub-block ID:** `concept-raii-smart-pointers` | **Status:** Required | **Shared with:** 5 other branches
  - `Move semantics` | **Sub-block ID:** `concept-move-semantics` | **Status:** Required | **Shared with:** 5 other branches
  - `Templates & concepts` | **Sub-block ID:** `concept-cpp-templates` | **Status:** Required | **Shared with:** 5 other branches
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Threads, atomics & futures` | **Sub-block ID:** `concept-cpp-concurrency` | **Status:** Required | **Shared with:** 5 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Math for Games & Graphics
- **Block ID:** `block-game-math`
- **Type:** Core
- **Description:** The maths that moves and draws everything on screen.
- **Shared with:** gamedev, xr
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Vectors & trigonometry` | **Sub-block ID:** `concept-vectors-trigonometry` | **Status:** Required | **Shared with:** 2 other branches
  - `3D transformations & coordinate spaces` | **Sub-block ID:** `concept-transformations-3d` | **Status:** Required | **Shared with:** 4 other branches
  - `Quaternions & rotations` | **Sub-block ID:** `concept-quaternions` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 2: The Pipeline

### Parent Block: The Rendering Pipeline
- **Block ID:** `block-rendering-pipeline`
- **Type:** Core
- **Description:** How triangles become pixels.
- **Shared with:** gpu
- **Sub-blocks:**
  - `Rasterization` | **Sub-block ID:** `concept-rasterization` | **Status:** Required
  - `The GPU graphics pipeline` | **Sub-block ID:** `concept-gpu-graphics-pipeline` | **Status:** Required
  - `Depth buffers & blending` | **Sub-block ID:** `concept-depth-blending` | **Status:** Required
  - `Textures & sampling` | **Sub-block ID:** `concept-textures-sampling` | **Status:** Required

### Parent Block: Graphics API
- **Block ID:** `block-graphics-api`
- **Type:** Choice
- **Description:** One API to program the GPU with.
- **Sub-blocks:**
  - `OpenGL` | **Sub-block ID:** `tool-opengl` | **Status:** Recommended
  - `Vulkan` | **Sub-block ID:** `tool-vulkan` | **Status:** Alternative
  - `DirectX 12` | **Sub-block ID:** `tool-directx12` | **Status:** Alternative
  - `Metal` | **Sub-block ID:** `tool-metal` | **Status:** Alternative
  - `WebGPU` | **Sub-block ID:** `tool-webgpu` | **Status:** Alternative

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-graphics-beginner-projects`
- **Type:** Checkpoint
- **Description:** Render a textured, lit 3D model with a moving camera from scratch in OpenGL or WebGPU.

---

## Stage 3: Shading & Rendering

### Parent Block: Shader Programming
- **Block ID:** `block-shader-programming`
- **Type:** Core
- **Description:** Programs that run on the GPU to draw every pixel.
- **Shared with:** techart
- **Sub-blocks:**
  - `Vertex & fragment shaders` | **Sub-block ID:** `concept-shaders-intro` | **Status:** Required | **Shared with:** 1 other branch
  - `HLSL / GLSL` | **Sub-block ID:** `tool-hlsl-glsl` | **Status:** Required | **Shared with:** 1 other branch
  - `Shader graphs & node materials` | **Sub-block ID:** `concept-shader-graphs` | **Status:** Required | **Shared with:** 1 other branch
  - `Lighting models (Phong, PBR)` | **Sub-block ID:** `concept-lighting-models` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Rendering
- **Block ID:** `block-advanced-rendering`
- **Type:** Core
- **Description:** Techniques used in modern engines.
- **Sub-blocks:**
  - `Shadow mapping` | **Sub-block ID:** `concept-shadow-mapping` | **Status:** Required
  - `Forward & deferred rendering` | **Sub-block ID:** `concept-deferred-rendering` | **Status:** Required
  - `Post-processing` | **Sub-block ID:** `concept-post-processing` | **Status:** Required
  - `Global illumination` | **Sub-block ID:** `concept-global-illumination` | **Status:** Required
  - `Ray tracing` | **Sub-block ID:** `concept-ray-tracing` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-graphics-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a small deferred renderer with shadows, PBR materials and post-processing, or a CPU path tracer.

---

## Stage 4: Performance & Tools

### Parent Block: GPU Architecture
- **Block ID:** `block-graphics-gpu-link`
- **Type:** Core
- **Description:** Taught in the GPU Programming branch.
- **Sub-blocks:**
  - `GPU Architecture` | **Sub-block ID:** `block-gpu-architecture` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Graphics Debugging & Profiling
- **Block ID:** `block-graphics-debugging`
- **Type:** Core
- **Description:** Find why a frame is wrong or slow.
- **Sub-blocks:**
  - `RenderDoc` | **Sub-block ID:** `tool-renderdoc` | **Status:** Required
  - `Nsight profilers` | **Sub-block ID:** `tool-nsight` | **Status:** Required | **Shared with:** 1 other branch
  - `Draw calls & batching` | **Sub-block ID:** `concept-draw-calls-batching` | **Status:** Required | **Shared with:** 3 other branches
  - `Culling & level of detail` | **Sub-block ID:** `concept-culling-lod` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 5: Going Further

### Parent Block: Frontiers in Rendering
- **Block ID:** `block-graphics-frontiers`
- **Type:** Optional
- **Description:** Active areas of graphics research.
- **Sub-blocks:**
  - `Path tracing` | **Sub-block ID:** `concept-path-tracing` | **Status:** Required
  - `Neural rendering (NeRF, Gaussian splatting)` | **Sub-block ID:** `concept-neural-rendering` | **Status:** Required
  - `Procedural generation` | **Sub-block ID:** `concept-procedural-generation` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-graphics-advanced-projects`
- **Type:** Checkpoint
- **Description:** Implement a recent rendering technique from a paper or talk in your renderer, and measure its cost.

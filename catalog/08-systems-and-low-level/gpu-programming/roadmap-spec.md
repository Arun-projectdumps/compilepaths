# GPU Programming Roadmap

*Shelf 8: Systems & Low-Level · branch `gpu-programming` · prefix `gpu`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- C++ and computer architecture come first; CUDA is C++ with a different machine underneath.
- GPU architecture comes before writing kernels, because fast GPU code follows directly from how warps and memory work.
- CUDA is the main path; ROCm, SYCL, Triton and Metal are alternatives taught as variations on it.
- Optimisation and profiling have their own stage, since a naive GPU kernel is often slower than the CPU.
- GPU programming for AI closes the path, as it is where most GPU programming jobs are today.

---

## Stage 1: Foundations

### Parent Block: How Computers Run Code
- **Block ID:** `block-systems-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Shared with:** sysprog, kernel, hpc, perf
- **Sub-blocks:**
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches
  - `Operating Systems` | **Sub-block ID:** `block-operating-systems` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches
  - `Concurrency` | **Sub-block ID:** `block-concurrency` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches

### Parent Block: Modern C++
- **Block ID:** `block-modern-cpp`
- **Type:** Core
- **Description:** C++ as it is written today: safe, fast and expressive.
- **Shared with:** sysprog, compiler, hpc, perf, gamedev, graphics, robotics, autonomous, quant, scicomp
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `RAII & smart pointers` | **Sub-block ID:** `concept-raii-smart-pointers` | **Status:** Required | **Shared with:** 5 other branches
  - `Move semantics` | **Sub-block ID:** `concept-move-semantics` | **Status:** Required | **Shared with:** 5 other branches
  - `Templates & concepts` | **Sub-block ID:** `concept-cpp-templates` | **Status:** Required | **Shared with:** 5 other branches
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Threads, atomics & futures` | **Sub-block ID:** `concept-cpp-concurrency` | **Status:** Required | **Shared with:** 5 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Parallel Computing Concepts
- **Block ID:** `block-parallel-computing-concepts`
- **Type:** Core
- **Description:** How work is split across cores and machines.
- **Shared with:** hpc
- **Sub-blocks:**
  - `Amdahl's & Gustafson's laws` | **Sub-block ID:** `concept-amdahl-gustafson` | **Status:** Required | **Shared with:** 1 other branch
  - `Shared vs distributed memory` | **Sub-block ID:** `concept-shared-vs-distributed-memory` | **Status:** Required | **Shared with:** 1 other branch
  - `Memory hierarchy & caches` | **Sub-block ID:** `concept-memory-hierarchy-caches` | **Status:** Required | **Shared with:** 3 other branches
  - `Vectorization & SIMD` | **Sub-block ID:** `concept-vectorization-simd` | **Status:** Required | **Shared with:** 2 other branches
  - `Load balancing & synchronization` | **Sub-block ID:** `concept-load-balancing-parallel` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: GPU Basics

### Parent Block: GPU Architecture
- **Block ID:** `block-gpu-architecture`
- **Type:** Core
- **Description:** How a GPU runs thousands of threads.
- **Shared with:** graphics
- **Sub-blocks:**
  - `SIMT, warps & threads` | **Sub-block ID:** `concept-simt-warps` | **Status:** Required
  - `GPU memory hierarchy` | **Sub-block ID:** `concept-gpu-memory-hierarchy` | **Status:** Required
  - `Occupancy & latency hiding` | **Sub-block ID:** `concept-occupancy` | **Status:** Required

### Parent Block: CUDA Programming
- **Block ID:** `block-cuda-programming`
- **Type:** Core
- **Description:** Write and launch your own GPU kernels.
- **Shared with:** hpc
- **Sub-blocks:**
  - `CUDA` | **Sub-block ID:** `tool-cuda` | **Status:** Required
  - `Kernels, grids & blocks` | **Sub-block ID:** `concept-kernels-grids-blocks` | **Status:** Required
  - `Shared memory & tiling` | **Sub-block ID:** `concept-shared-memory-tiling` | **Status:** Required
  - `Streams & asynchronous execution` | **Sub-block ID:** `concept-cuda-streams` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-gpu-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write CUDA kernels for vector add, matrix multiply and a reduction, and compare each with a CPU version.

---

## Stage 3: Optimisation

### Parent Block: GPU Optimisation
- **Block ID:** `block-gpu-optimization`
- **Type:** Core
- **Description:** Make kernels approach the hardware's limits.
- **Sub-blocks:**
  - `Memory coalescing` | **Sub-block ID:** `concept-memory-coalescing` | **Status:** Required
  - `Warp divergence` | **Sub-block ID:** `concept-warp-divergence` | **Status:** Required
  - `Roofline model` | **Sub-block ID:** `concept-roofline-model` | **Status:** Required | **Shared with:** 1 other branch
  - `Nsight profilers` | **Sub-block ID:** `tool-nsight` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: GPU Libraries
- **Block ID:** `block-gpu-libraries`
- **Type:** Core
- **Description:** Use the fast building blocks that already exist.
- **Sub-blocks:**
  - `cuBLAS & cuDNN` | **Sub-block ID:** `tool-cublas-cudnn` | **Status:** Required
  - `Thrust / CUB` | **Sub-block ID:** `tool-thrust-cub` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-gpu-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Optimise a tiled matrix multiply step by step to within a known fraction of cuBLAS, documenting each step with Nsight.

---

## Stage 4: Beyond CUDA & AI

### Parent Block: Other GPU Platforms
- **Block ID:** `block-gpu-alternatives`
- **Type:** Core
- **Description:** Write GPU code beyond NVIDIA's stack.
- **Sub-blocks:**
  - `ROCm / HIP` | **Sub-block ID:** `tool-rocm-hip` | **Status:** Alternative
  - `SYCL / OpenCL` | **Sub-block ID:** `tool-sycl-opencl` | **Status:** Alternative
  - `Triton` | **Sub-block ID:** `tool-triton` | **Status:** Recommended
  - `Metal compute` | **Sub-block ID:** `tool-metal-compute` | **Status:** Optional

### Parent Block: GPU Programming for AI
- **Block ID:** `block-gpu-for-ai`
- **Type:** Core
- **Description:** Write the kernels that run modern models.
- **Sub-blocks:**
  - `Writing ML kernels (matmul, attention)` | **Sub-block ID:** `concept-ml-kernels` | **Status:** Required
  - `Operator & kernel fusion` | **Sub-block ID:** `concept-kernel-fusion` | **Status:** Required | **Shared with:** 1 other branch
  - `Training on GPUs` | **Sub-block ID:** `concept-gpus-training` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: GPU Graphics
- **Block ID:** `block-gpu-graphics-link`
- **Type:** Optional
- **Description:** Taught in the Graphics Programming branch.
- **Sub-blocks:**
  - `The Rendering Pipeline` | **Sub-block ID:** `block-rendering-pipeline` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-gpu-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a fused attention kernel in CUDA or Triton and benchmark it against a library implementation.

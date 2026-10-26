# High-Performance Computing Roadmap

*Shelf 8: Systems & Low-Level · branch `high-performance-computing` · prefix `hpc`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Computer architecture and C/C++ come first: HPC performance comes from understanding the hardware.
- Parallel computing concepts come before tools, so you can predict whether parallelism will help.
- Shared-memory parallelism (OpenMP) comes before distributed memory (MPI), as it is simpler to reason about.
- Clusters and job schedulers are core, because real HPC runs on shared supercomputers.
- GPU programming is linked from its own branch.

---

## Stage 1: Foundations

### Parent Block: How Computers Run Code
- **Block ID:** `block-systems-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Shared with:** sysprog, kernel, gpu, perf
- **Sub-blocks:**
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches
  - `Operating Systems` | **Sub-block ID:** `block-operating-systems` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches
  - `Concurrency` | **Sub-block ID:** `block-concurrency` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, re, sysprog, kernel, perf, embedded, iot, auto
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Required | **Shared with:** 8 other branches
  - `Pointers & manual memory management` | **Sub-block ID:** `concept-pointers-memory` | **Status:** Required | **Shared with:** 7 other branches
  - `Structs & unions` | **Sub-block ID:** `concept-structs-unions` | **Status:** Required | **Shared with:** 7 other branches
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Undefined behaviour` | **Sub-block ID:** `concept-undefined-behavior` | **Status:** Required | **Shared with:** 7 other branches
  - `GCC / Clang` | **Sub-block ID:** `tool-gcc-clang` | **Status:** Required | **Shared with:** 7 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Modern C++
- **Block ID:** `block-modern-cpp`
- **Type:** Core
- **Description:** C++ as it is written today: safe, fast and expressive.
- **Shared with:** sysprog, compiler, gpu, perf, gamedev, graphics, robotics, autonomous, quant, scicomp
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `RAII & smart pointers` | **Sub-block ID:** `concept-raii-smart-pointers` | **Status:** Required | **Shared with:** 5 other branches
  - `Move semantics` | **Sub-block ID:** `concept-move-semantics` | **Status:** Required | **Shared with:** 5 other branches
  - `Templates & concepts` | **Sub-block ID:** `concept-cpp-templates` | **Status:** Required | **Shared with:** 5 other branches
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Threads, atomics & futures` | **Sub-block ID:** `concept-cpp-concurrency` | **Status:** Required | **Shared with:** 5 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Numerical Methods
- **Block ID:** `block-numerical-methods`
- **Type:** Core
- **Description:** Compute correct answers with finite-precision numbers.
- **Shared with:** scicomp
- **Sub-blocks:**
  - `Floating-point precision & stability` | **Sub-block ID:** `concept-floating-point-precision` | **Status:** Required | **Shared with:** 1 other branch
  - `Numerical linear algebra` | **Sub-block ID:** `concept-numerical-linear-algebra` | **Status:** Required | **Shared with:** 1 other branch
  - `BLAS & LAPACK` | **Sub-block ID:** `tool-blas-lapack` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Parallel Programming

### Parent Block: Parallel Computing Concepts
- **Block ID:** `block-parallel-computing-concepts`
- **Type:** Core
- **Description:** How work is split across cores and machines.
- **Shared with:** gpu
- **Sub-blocks:**
  - `Amdahl's & Gustafson's laws` | **Sub-block ID:** `concept-amdahl-gustafson` | **Status:** Required | **Shared with:** 1 other branch
  - `Shared vs distributed memory` | **Sub-block ID:** `concept-shared-vs-distributed-memory` | **Status:** Required | **Shared with:** 1 other branch
  - `Memory hierarchy & caches` | **Sub-block ID:** `concept-memory-hierarchy-caches` | **Status:** Required | **Shared with:** 3 other branches
  - `Vectorization & SIMD` | **Sub-block ID:** `concept-vectorization-simd` | **Status:** Required | **Shared with:** 2 other branches
  - `Load balancing & synchronization` | **Sub-block ID:** `concept-load-balancing-parallel` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Shared-Memory Parallelism
- **Block ID:** `block-openmp`
- **Type:** Core
- **Description:** Use every core on one machine.
- **Sub-blocks:**
  - `OpenMP` | **Sub-block ID:** `tool-openmp` | **Status:** Required
  - `Parallel loops & reductions` | **Sub-block ID:** `concept-parallel-loops-reductions` | **Status:** Required
  - `False sharing & NUMA` | **Sub-block ID:** `concept-false-sharing` | **Status:** Required

### Parent Block: Distributed-Memory Parallelism
- **Block ID:** `block-mpi`
- **Type:** Core
- **Description:** Use many machines together.
- **Shared with:** scicomp
- **Sub-blocks:**
  - `MPI` | **Sub-block ID:** `tool-mpi` | **Status:** Required
  - `Point-to-point communication` | **Sub-block ID:** `concept-point-to-point-mpi` | **Status:** Required
  - `Collective communication` | **Sub-block ID:** `concept-collective-communication` | **Status:** Required
  - `Domain decomposition` | **Sub-block ID:** `concept-domain-decomposition` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-hpc-beginner-projects`
- **Type:** Checkpoint
- **Description:** Parallelise a heat-diffusion or N-body simulation with OpenMP, then MPI, and plot the speed-up against Amdahl's law.

---

## Stage 3: Clusters & Performance

### Parent Block: HPC Clusters
- **Block ID:** `block-hpc-clusters`
- **Type:** Core
- **Description:** Run jobs on shared supercomputers.
- **Shared with:** bioinfo, scicomp
- **Sub-blocks:**
  - `Slurm` | **Sub-block ID:** `tool-slurm` | **Status:** Required
  - `Parallel file systems (Lustre)` | **Sub-block ID:** `concept-parallel-file-systems` | **Status:** Required
  - `HPC containers (Apptainer)` | **Sub-block ID:** `concept-hpc-containers` | **Status:** Required
  - `Software environments (modules, Spack)` | **Sub-block ID:** `concept-modules-spack` | **Status:** Required

### Parent Block: HPC Performance Analysis
- **Block ID:** `block-hpc-performance`
- **Type:** Core
- **Description:** Find what limits a parallel program.
- **Sub-blocks:**
  - `Roofline model` | **Sub-block ID:** `concept-roofline-model` | **Status:** Required | **Shared with:** 1 other branch
  - `Strong & weak scaling studies` | **Sub-block ID:** `concept-scaling-studies` | **Status:** Required
  - `Performance profiling` | **Sub-block ID:** `concept-performance-profiling` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: GPU Computing
- **Block ID:** `block-hpc-gpu-link`
- **Type:** Core
- **Description:** Taught in full in the GPU Programming branch.
- **Sub-blocks:**
  - `CUDA Programming` | **Sub-block ID:** `block-cuda-programming` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-hpc-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Run a scaling study of your MPI code on a real cluster (e.g. a university machine), with a performance report.

---

## Stage 4: Going Further

### Parent Block: Other HPC Languages
- **Block ID:** `block-hpc-languages`
- **Type:** Optional
- **Description:** Languages common in scientific HPC codes.
- **Sub-blocks:**
  - `Fortran` | **Sub-block ID:** `tool-fortran` | **Status:** Required | **Shared with:** 1 other branch
  - `Julia` | **Sub-block ID:** `tool-julia` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: HPC for AI
- **Block ID:** `block-hpc-ai`
- **Type:** Optional
- **Description:** Train large models on clusters.
- **Sub-blocks:**
  - `Distributed & multi-GPU training` | **Sub-block ID:** `concept-distributed-training` | **Status:** Required | **Shared with:** 2 other branches
  - `Interconnects (InfiniBand, NVLink)` | **Sub-block ID:** `concept-hpc-interconnects` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-hpc-advanced-projects`
- **Type:** Checkpoint
- **Description:** Optimise a real scientific code (or a benchmark like HPCG) on a cluster and document each speed-up with evidence.

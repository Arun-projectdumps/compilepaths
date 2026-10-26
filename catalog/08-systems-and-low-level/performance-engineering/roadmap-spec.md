# Performance Engineering Roadmap

*Shelf 8: Systems & Low-Level · branch `performance-engineering` · prefix `perf`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Methodology comes first: most performance work fails by measuring the wrong thing or guessing.
- Computer architecture and operating systems are linked from Shelf 2; performance is how those layers behave under load.
- Profiling tools come before optimisation techniques, so every change is driven by evidence.
- The path covers CPU, memory, I/O, network and application levels, because bottlenecks move as you fix them.
- Web performance and load testing are shared with Shelf 1 and SRE.

---

## Stage 1: Foundations

### Parent Block: How Computers Run Code
- **Block ID:** `block-systems-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Shared with:** sysprog, kernel, hpc, gpu
- **Sub-blocks:**
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches
  - `Operating Systems` | **Sub-block ID:** `block-operating-systems` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches
  - `Concurrency` | **Sub-block ID:** `block-concurrency` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Performance Language
- **Block ID:** `block-perf-language`
- **Type:** Choice
- **Description:** The language you will most often optimise.
- **Sub-blocks:**
  - `C Programming` | **Sub-block ID:** `block-c-programming` | **Status:** Alternative | **Linked block** | **Shared with:** 8 other branches
  - `Modern C++` | **Sub-block ID:** `block-modern-cpp` | **Status:** Alternative | **Linked block** | **Shared with:** 10 other branches
  - `Rust` | **Sub-block ID:** `block-rust-programming` | **Status:** Alternative | **Linked block** | **Shared with:** 4 other branches
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches

---

## Stage 2: Measuring

### Parent Block: Performance Methodology
- **Block ID:** `block-perf-methodology`
- **Type:** Core
- **Description:** Measure the right thing, the right way.
- **Sub-blocks:**
  - `Performance methods (USE, RED)` | **Sub-block ID:** `concept-perf-methods` | **Status:** Required
  - `Benchmarking correctly` | **Sub-block ID:** `concept-benchmarking` | **Status:** Required
  - `Latency, throughput & percentiles` | **Sub-block ID:** `concept-latency-throughput` | **Status:** Required

### Parent Block: Profiling Tools
- **Block ID:** `block-profiling-tools`
- **Type:** Core
- **Description:** Measure where time and memory go.
- **Shared with:** sysprog
- **Sub-blocks:**
  - `Linux perf` | **Sub-block ID:** `tool-linux-perf` | **Status:** Required | **Shared with:** 1 other branch
  - `Flame graphs` | **Sub-block ID:** `concept-flame-graphs` | **Status:** Required | **Shared with:** 1 other branch
  - `eBPF tools (bpftrace)` | **Sub-block ID:** `tool-ebpf` | **Status:** Required | **Shared with:** 2 other branches
  - `Performance profiling` | **Sub-block ID:** `concept-performance-profiling` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-perf-beginner-projects`
- **Type:** Checkpoint
- **Description:** Benchmark and profile a slow program, find the hotspot with a flame graph, fix it, and show before-and-after numbers.

---

## Stage 3: Optimising

### Parent Block: CPU & Memory Performance
- **Block ID:** `block-cpu-memory-performance`
- **Type:** Core
- **Description:** Make code fit the hardware.
- **Sub-blocks:**
  - `Memory hierarchy & caches` | **Sub-block ID:** `concept-memory-hierarchy-caches` | **Status:** Required | **Shared with:** 3 other branches
  - `Cache-friendly data layout` | **Sub-block ID:** `concept-cache-friendly-data` | **Status:** Required
  - `Branch prediction` | **Sub-block ID:** `concept-branch-prediction` | **Status:** Required
  - `Vectorization & SIMD` | **Sub-block ID:** `concept-vectorization-simd` | **Status:** Required | **Shared with:** 2 other branches
  - `Allocation & garbage collection tuning` | **Sub-block ID:** `concept-allocation-gc-tuning` | **Status:** Required

### Parent Block: System Performance
- **Block ID:** `block-system-performance`
- **Type:** Core
- **Description:** Tune I/O, networks and the kernel.
- **Sub-blocks:**
  - `Disks, storage & I/O` | **Sub-block ID:** `concept-storage-io` | **Status:** Required | **Shared with:** 1 other branch
  - `Network performance tuning` | **Sub-block ID:** `concept-network-performance` | **Status:** Required
  - `Kernel & OS tuning` | **Sub-block ID:** `concept-kernel-tuning` | **Status:** Required

### Parent Block: Application Performance
- **Block ID:** `block-application-performance`
- **Type:** Core
- **Description:** Speed up whole services and apps.
- **Sub-blocks:**
  - `Load testing` | **Sub-block ID:** `concept-load-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Query planner & execution plans` | **Sub-block ID:** `concept-query-planner` | **Status:** Required | **Shared with:** 1 other branch
  - `Web Performance` | **Sub-block ID:** `block-web-performance` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Caching strategies` | **Sub-block ID:** `concept-caching-strategies` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-perf-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Take a web service from load test to fix: find the bottleneck at each layer and raise its throughput measurably.

---

## Stage 4: Going Further

### Parent Block: Performance in Teams
- **Block ID:** `block-perf-culture`
- **Type:** Optional
- **Description:** Keep software fast after you leave.
- **Sub-blocks:**
  - `Performance budgets` | **Sub-block ID:** `concept-performance-budgets` | **Status:** Required
  - `Continuous benchmarking in CI` | **Sub-block ID:** `concept-continuous-benchmarking` | **Status:** Required
  - `Capacity planning` | **Sub-block ID:** `concept-capacity-planning` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-perf-advanced-projects`
- **Type:** Checkpoint
- **Description:** Contribute a measured performance improvement to an open-source project, with benchmarks reviewers can rerun.

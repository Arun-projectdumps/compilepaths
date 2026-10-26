# Systems Programming Roadmap

*Shelf 8: Systems & Low-Level · branch `systems-programming` · prefix `sysprog`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- C comes first because operating system interfaces are defined in C; Rust follows as the modern language for larger systems, with C++ linked as optional.
- How computers run code is linked from Computer Science Fundamentals instead of repeated.
- OS interfaces (syscalls, files, processes) come before concurrency and networking, which build on them.
- Debugging and tooling are core from the middle of the path, since native bugs are hard to find without them.
- C, C++ and Rust are shared blocks with the rest of the shelf and with Shelf 7.

---

## Stage 1: Foundations

### Parent Block: How Computers Run Code
- **Block ID:** `block-systems-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Shared with:** kernel, hpc, gpu, perf
- **Sub-blocks:**
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches
  - `Operating Systems` | **Sub-block ID:** `block-operating-systems` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches
  - `Concurrency` | **Sub-block ID:** `block-concurrency` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

---

## Stage 2: Systems Languages

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, re, kernel, hpc, perf, embedded, iot, auto
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Required | **Shared with:** 8 other branches
  - `Pointers & manual memory management` | **Sub-block ID:** `concept-pointers-memory` | **Status:** Required | **Shared with:** 7 other branches
  - `Structs & unions` | **Sub-block ID:** `concept-structs-unions` | **Status:** Required | **Shared with:** 7 other branches
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Undefined behaviour` | **Sub-block ID:** `concept-undefined-behavior` | **Status:** Required | **Shared with:** 7 other branches
  - `GCC / Clang` | **Sub-block ID:** `tool-gcc-clang` | **Status:** Required | **Shared with:** 7 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Rust
- **Block ID:** `block-rust-programming`
- **Type:** Core
- **Description:** Memory safety without a garbage collector.
- **Shared with:** kernel, compiler, perf, embedded
- **Sub-blocks:**
  - `Rust` | **Sub-block ID:** `tool-rust` | **Status:** Required | **Shared with:** 2 other branches
  - `Ownership & borrowing` | **Sub-block ID:** `concept-ownership-borrowing` | **Status:** Required
  - `Lifetimes` | **Sub-block ID:** `concept-lifetimes` | **Status:** Required
  - `Traits & generics` | **Sub-block ID:** `concept-traits-generics-rust` | **Status:** Required
  - `Error handling with Result` | **Sub-block ID:** `concept-rust-error-handling` | **Status:** Required
  - `Unsafe Rust & FFI` | **Sub-block ID:** `concept-unsafe-rust` | **Status:** Optional
  - `Cargo` | **Sub-block ID:** `tool-cargo` | **Status:** Required

### Parent Block: C++ for Systems
- **Block ID:** `block-sysprog-cpp-link`
- **Type:** Optional
- **Description:** Taught in full in the HPC and GPU branches; common in existing systems code.
- **Sub-blocks:**
  - `Modern C++` | **Sub-block ID:** `block-modern-cpp` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-sysprog-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write your own versions of small Unix tools (cat, wc, grep) in C, with proper error handling.

---

## Stage 3: Working with the OS

### Parent Block: OS Interfaces
- **Block ID:** `block-os-interfaces`
- **Type:** Core
- **Description:** Talk to the operating system directly.
- **Sub-blocks:**
  - `System calls` | **Sub-block ID:** `concept-system-calls` | **Status:** Required | **Shared with:** 1 other branch
  - `POSIX APIs (files, processes, signals)` | **Sub-block ID:** `concept-posix-apis` | **Status:** Required
  - `Inter-process communication` | **Sub-block ID:** `concept-ipc` | **Status:** Required | **Shared with:** 1 other branch
  - `Memory mapping (mmap)` | **Sub-block ID:** `concept-memory-mapping` | **Status:** Required

### Parent Block: Concurrency in Practice
- **Block ID:** `block-systems-concurrency`
- **Type:** Core
- **Description:** Write correct, fast multithreaded code.
- **Sub-blocks:**
  - `Atomics & memory ordering` | **Sub-block ID:** `concept-atomics-memory-ordering` | **Status:** Required
  - `Asynchronous I/O (epoll, io_uring)` | **Sub-block ID:** `concept-async-io` | **Status:** Required
  - `Lock-free data structures` | **Sub-block ID:** `concept-lock-free-structures` | **Status:** Optional

### Parent Block: Network Programming
- **Block ID:** `block-network-programming`
- **Type:** Core
- **Description:** Build servers and clients from sockets up.
- **Sub-blocks:**
  - `Ports, sockets & TCP/UDP` | **Sub-block ID:** `concept-ports-sockets` | **Status:** Required | **Shared with:** 2 other branches
  - `Socket programming` | **Sub-block ID:** `concept-socket-programming` | **Status:** Required
  - `The event loop` | **Sub-block ID:** `concept-event-loop` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Debugging & Tooling
- **Block ID:** `block-native-debugging`
- **Type:** Core
- **Description:** Find bugs in native code quickly.
- **Sub-blocks:**
  - `GDB / LLDB` | **Sub-block ID:** `tool-gdb-lldb` | **Status:** Required
  - `Sanitizers & Valgrind` | **Sub-block ID:** `tool-sanitizers-valgrind` | **Status:** Required
  - `Core dumps` | **Sub-block ID:** `concept-core-dumps` | **Status:** Required
  - `strace & ltrace` | **Sub-block ID:** `tool-strace-ltrace` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-sysprog-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a multithreaded HTTP server or a key-value store in C, Rust or C++, and test it under load.

---

## Stage 4: Building Real Systems

### Parent Block: Builds, Libraries & Linking
- **Block ID:** `block-build-and-libraries`
- **Type:** Core
- **Description:** Package native code for others to use.
- **Sub-blocks:**
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Static & dynamic libraries` | **Sub-block ID:** `concept-static-dynamic-libraries` | **Status:** Required
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Profiling Tools
- **Block ID:** `block-profiling-tools`
- **Type:** Core
- **Description:** Measure where time and memory go.
- **Shared with:** perf
- **Sub-blocks:**
  - `Linux perf` | **Sub-block ID:** `tool-linux-perf` | **Status:** Required | **Shared with:** 1 other branch
  - `Flame graphs` | **Sub-block ID:** `concept-flame-graphs` | **Status:** Required | **Shared with:** 1 other branch
  - `eBPF tools (bpftrace)` | **Sub-block ID:** `tool-ebpf` | **Status:** Required | **Shared with:** 2 other branches
  - `Performance profiling` | **Sub-block ID:** `concept-performance-profiling` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-sysprog-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a memory allocator or a small database storage engine, then profile and optimise it with perf and flame graphs.

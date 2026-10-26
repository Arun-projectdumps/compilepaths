# Operating System & Kernel Development Roadmap

*Shelf 8: Systems & Low-Level · branch `operating-system-and-kernel-development` · prefix `kernel`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- C, assembly and computer architecture come first; a kernel is C talking directly to hardware.
- Kernel modules come before subsystems, because they are the safe way to start running your own kernel code.
- Device drivers have their own stage, since most kernel jobs are driver work.
- Contributing upstream is a stage of its own: the kernel has its own workflow, review culture and coding style.
- Writing a hobby OS is optional but the best way to understand everything else on this path.

---

## Stage 1: Foundations

### Parent Block: How Computers Run Code
- **Block ID:** `block-systems-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Shared with:** sysprog, hpc, gpu, perf
- **Sub-blocks:**
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches
  - `Operating Systems` | **Sub-block ID:** `block-operating-systems` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches
  - `Concurrency` | **Sub-block ID:** `block-concurrency` | **Status:** Required | **Linked block** | **Shared with:** 5 other branches

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, re, sysprog, hpc, perf, embedded, iot, auto
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Required | **Shared with:** 8 other branches
  - `Pointers & manual memory management` | **Sub-block ID:** `concept-pointers-memory` | **Status:** Required | **Shared with:** 7 other branches
  - `Structs & unions` | **Sub-block ID:** `concept-structs-unions` | **Status:** Required | **Shared with:** 7 other branches
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Undefined behaviour` | **Sub-block ID:** `concept-undefined-behavior` | **Status:** Required | **Shared with:** 7 other branches
  - `GCC / Clang` | **Sub-block ID:** `tool-gcc-clang` | **Status:** Required | **Shared with:** 7 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Assembly Language
- **Block ID:** `block-assembly-language`
- **Type:** Core
- **Description:** Read what the CPU actually runs.
- **Shared with:** malware, re
- **Sub-blocks:**
  - `Assembly language` | **Sub-block ID:** `tool-assembly` | **Status:** Required | **Shared with:** 4 other branches
  - `Registers & calling conventions` | **Sub-block ID:** `concept-registers-calling-conventions` | **Status:** Required | **Shared with:** 2 other branches
  - `The stack & stack frames` | **Sub-block ID:** `concept-stack-frames` | **Status:** Required | **Shared with:** 2 other branches
  - `x86-64 vs ARM` | **Sub-block ID:** `concept-x86-arm-differences` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

---

## Stage 2: Into the Kernel

### Parent Block: Linux Kernel Basics
- **Block ID:** `block-linux-kernel-basics`
- **Type:** Core
- **Description:** Build, boot and extend the kernel.
- **Sub-blocks:**
  - `Kernel architecture (monolithic vs microkernel)` | **Sub-block ID:** `concept-kernel-architecture` | **Status:** Required
  - `Building & booting a kernel` | **Sub-block ID:** `concept-kernel-build-boot` | **Status:** Required
  - `Kernel modules` | **Sub-block ID:** `concept-kernel-modules` | **Status:** Required
  - `QEMU` | **Sub-block ID:** `tool-qemu` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-kernel-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build and boot your own kernel in QEMU, then write a module that exposes a file in /proc.

---

## Stage 3: Kernel Subsystems

### Parent Block: Kernel Subsystems
- **Block ID:** `block-kernel-subsystems`
- **Type:** Core
- **Description:** How the kernel manages CPUs, memory and files.
- **Sub-blocks:**
  - `Scheduler internals` | **Sub-block ID:** `concept-scheduler-internals` | **Status:** Required
  - `Memory management internals` | **Sub-block ID:** `concept-memory-management-internals` | **Status:** Required
  - `Virtual file system (VFS)` | **Sub-block ID:** `concept-vfs` | **Status:** Required
  - `Interrupts & exceptions` | **Sub-block ID:** `concept-interrupts` | **Status:** Required | **Shared with:** 3 other branches
  - `Spinlocks, RCU & kernel locking` | **Sub-block ID:** `concept-kernel-locking` | **Status:** Required

### Parent Block: Device Drivers
- **Block ID:** `block-device-drivers`
- **Type:** Core
- **Description:** Make hardware work with the operating system.
- **Sub-blocks:**
  - `Character & block drivers` | **Sub-block ID:** `concept-char-block-drivers` | **Status:** Required
  - `Device tree` | **Sub-block ID:** `concept-device-tree` | **Status:** Required | **Shared with:** 1 other branch
  - `DMA` | **Sub-block ID:** `concept-dma` | **Status:** Required
  - `The Linux driver model` | **Sub-block ID:** `concept-driver-model` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-kernel-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Write a character device driver for a virtual or simple real device, with proper locking and error handling.

---

## Stage 4: Working on the Kernel

### Parent Block: Kernel Debugging & Tracing
- **Block ID:** `block-kernel-debugging`
- **Type:** Core
- **Description:** Find bugs where normal debuggers cannot go.
- **Sub-blocks:**
  - `printk & ftrace` | **Sub-block ID:** `concept-printk-ftrace` | **Status:** Required
  - `eBPF tools (bpftrace)` | **Sub-block ID:** `tool-ebpf` | **Status:** Required | **Shared with:** 2 other branches
  - `Kernel debugging (kgdb, crash dumps)` | **Sub-block ID:** `concept-kernel-crash-debugging` | **Status:** Required

### Parent Block: Contributing Upstream
- **Block ID:** `block-upstream-contribution`
- **Type:** Core
- **Description:** Get your patches into the mainline kernel.
- **Sub-blocks:**
  - `Sending patches to mailing lists` | **Sub-block ID:** `concept-kernel-patch-workflow` | **Status:** Required
  - `Kernel coding style & review` | **Sub-block ID:** `concept-kernel-coding-style` | **Status:** Required
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches

### Parent Block: Rust in the Kernel
- **Block ID:** `block-rust-for-linux`
- **Type:** Optional
- **Description:** The kernel's second language.
- **Sub-blocks:**
  - `Rust` | **Sub-block ID:** `block-rust-programming` | **Status:** Required | **Linked block** | **Shared with:** 4 other branches
  - `Rust for Linux` | **Sub-block ID:** `concept-rust-for-linux-concepts` | **Status:** Required

---

## Stage 5: Going Further

### Parent Block: Writing a Hobby OS
- **Block ID:** `block-hobby-os`
- **Type:** Optional
- **Description:** Build an operating system from scratch.
- **Sub-blocks:**
  - `Bootloaders & boot process` | **Sub-block ID:** `concept-bootloaders` | **Status:** Required
  - `Paging & memory setup` | **Sub-block ID:** `concept-paging-setup` | **Status:** Required
  - `Interrupts & simple drivers from scratch` | **Sub-block ID:** `concept-osdev-interrupts-drivers` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-kernel-advanced-projects`
- **Type:** Checkpoint
- **Description:** Get a patch accepted into the Linux kernel, or write a hobby OS that boots, schedules processes and reads a file system.

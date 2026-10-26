# Reverse Engineering Roadmap

*Shelf 7: Cybersecurity · branch `reverse-engineering` · prefix `re`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Computer architecture and operating systems are linked from Computer Science Fundamentals; reverse engineering reads their output.
- C and assembly come before tools: a decompiler is only useful if you can check what it shows.
- File formats come with the tools, since every binary starts with its headers.
- Uses beyond malware (interoperability, firmware, protocols, CTFs) are covered, because reverse engineering is a general skill.

---

## Stage 1: Foundations

### Parent Block: How Computers Run Code
- **Block ID:** `block-re-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Sub-blocks:**
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches
  - `Operating Systems` | **Sub-block ID:** `block-operating-systems` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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

## Stage 2: Low-Level Programming

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, sysprog, kernel, hpc, perf, embedded, iot, auto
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
- **Shared with:** malware, kernel
- **Sub-blocks:**
  - `Assembly language` | **Sub-block ID:** `tool-assembly` | **Status:** Required | **Shared with:** 4 other branches
  - `Registers & calling conventions` | **Sub-block ID:** `concept-registers-calling-conventions` | **Status:** Required | **Shared with:** 2 other branches
  - `The stack & stack frames` | **Sub-block ID:** `concept-stack-frames` | **Status:** Required | **Shared with:** 2 other branches
  - `x86-64 vs ARM` | **Sub-block ID:** `concept-x86-arm-differences` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 3: Reversing

### Parent Block: Reverse Engineering Tools
- **Block ID:** `block-reverse-engineering-tools`
- **Type:** Core
- **Description:** Read and debug programs without source code.
- **Shared with:** malware
- **Sub-blocks:**
  - `Ghidra` | **Sub-block ID:** `tool-ghidra` | **Status:** Recommended | **Shared with:** 1 other branch
  - `IDA Pro` | **Sub-block ID:** `tool-ida-pro` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Debuggers (x64dbg, GDB)` | **Sub-block ID:** `tool-debuggers-re` | **Status:** Required | **Shared with:** 1 other branch
  - `PE & ELF file formats` | **Sub-block ID:** `concept-executable-formats` | **Status:** Required | **Shared with:** 1 other branch
  - `Disassembly & decompilation` | **Sub-block ID:** `concept-disassembly-decompilation` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-re-beginner-projects`
- **Type:** Checkpoint
- **Description:** Solve beginner reversing challenges (crackmes) and explain each program's logic from its disassembly.

---

## Stage 4: Applications

### Parent Block: Where Reverse Engineering Is Used
- **Block ID:** `block-re-applications`
- **Type:** Core
- **Description:** Real uses of reading software without source.
- **Sub-blocks:**
  - `Protocol reverse engineering` | **Sub-block ID:** `concept-protocol-reverse-engineering` | **Status:** Required
  - `Firmware analysis` | **Sub-block ID:** `concept-firmware-analysis` | **Status:** Required
  - `Mobile app reversing` | **Sub-block ID:** `concept-mobile-app-reversing` | **Status:** Required
  - `Interoperability & legacy software` | **Sub-block ID:** `concept-interoperability-re` | **Status:** Required

### Parent Block: Malware Analysis Fundamentals
- **Block ID:** `block-malware-fundamentals`
- **Type:** Core
- **Description:** Understand what a suspicious file does, safely, so it can be detected and removed.
- **Shared with:** dfir, malware
- **Sub-blocks:**
  - `Malware categories` | **Sub-block ID:** `concept-malware-types` | **Status:** Required | **Shared with:** 2 other branches
  - `Isolated analysis environments` | **Sub-block ID:** `concept-malware-lab-safety` | **Status:** Required | **Shared with:** 2 other branches
  - `Static analysis` | **Sub-block ID:** `concept-static-analysis-malware` | **Status:** Required | **Shared with:** 2 other branches
  - `Behavioural analysis in a sandbox` | **Sub-block ID:** `concept-behavioral-analysis-malware` | **Status:** Required | **Shared with:** 2 other branches
  - `YARA rules` | **Sub-block ID:** `tool-yara` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Capture the Flag
- **Block ID:** `block-ctf-practice`
- **Type:** Optional
- **Description:** Legal competitions that sharpen practical skills.
- **Shared with:** pentest, crypto
- **Sub-blocks:**
  - `CTF competitions` | **Sub-block ID:** `concept-ctf` | **Status:** Required | **Shared with:** 2 other branches
  - `picoCTF & CTFtime` | **Sub-block ID:** `tool-picoctf-ctftime` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-re-advanced-projects`
- **Type:** Checkpoint
- **Description:** Document an undocumented file format or network protocol well enough to write your own working parser for it.

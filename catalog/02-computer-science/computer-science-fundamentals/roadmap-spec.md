# Computer Science Fundamentals Roadmap

*Shelf 2: Computer Science · branch `computer-science-fundamentals` · prefix `csf`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- One programming language comes first (C recommended, because it shows memory and pointers directly); every later stage has you write small programs.
- Discrete maths comes before the systems stages, since logic, sets, counting and graphs are the language the rest of CS is written in.
- Data structures and algorithms are not repeated here: one block links to the DSA branch's blocks, so learning them in either place counts in both.
- The systems stages run bottom-up (logic gates, CPU, operating system, network, database), so each layer is built on the one before it.
- Theory of computation, compilers and distributed systems are optional; they deepen understanding but are not needed to work as an engineer.

---

## Stage 1: Getting Started

### Parent Block: A First Programming Language
- **Block ID:** `block-cs-language`
- **Type:** Choice
- **Description:** Enough programming to write the small programs used throughout this roadmap.
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Recommended | **Shared with:** 8 other branches
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Alternative | **Shared with:** 40 other branches
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Alternative | **Shared with:** 6 other branches
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Alternative | **Shared with:** 9 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

---

## Stage 2: Mathematics for CS

### Parent Block: Discrete Mathematics
- **Block ID:** `block-discrete-math`
- **Type:** Core
- **Description:** Logic, sets and counting: the maths underneath every CS topic.
- **Shared with:** crypto
- **Sub-blocks:**
  - `Propositional & predicate logic` | **Sub-block ID:** `concept-propositional-logic` | **Status:** Required
  - `Proof techniques (induction, contradiction)` | **Sub-block ID:** `concept-proof-techniques` | **Status:** Required
  - `Sets, relations & functions` | **Sub-block ID:** `concept-sets-relations-functions` | **Status:** Required
  - `Counting: permutations & combinations` | **Sub-block ID:** `concept-counting-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `Graph theory basics` | **Sub-block ID:** `concept-graph-theory-basics` | **Status:** Required
  - `Modular arithmetic` | **Sub-block ID:** `concept-modular-arithmetic` | **Status:** Required | **Shared with:** 2 other branches
  - `Discrete probability` | **Sub-block ID:** `concept-discrete-probability` | **Status:** Required

### Parent Block: Data Structures & Algorithms
- **Block ID:** `block-cs-dsa-link`
- **Type:** Core
- **Description:** Taught in full in the DSA branch; each item here is that branch's whole block.
- **Sub-blocks:**
  - `Complexity Analysis` | **Sub-block ID:** `block-complexity-analysis` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches
  - `Arrays & Strings` | **Sub-block ID:** `block-arrays-strings` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Linked Lists` | **Sub-block ID:** `block-linked-lists` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `Stacks & Queues` | **Sub-block ID:** `block-stacks-queues` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Hash Maps & Sets` | **Sub-block ID:** `block-hashing` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Trees` | **Sub-block ID:** `block-trees` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Graphs` | **Sub-block ID:** `block-graphs-basics` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Sorting & Searching` | **Sub-block ID:** `block-sorting-searching` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches

---

## Stage 3: How Computers Work

### Parent Block: Data Representation & Digital Logic
- **Block ID:** `block-digital-logic`
- **Type:** Core
- **Description:** How information becomes bits and bits become circuits.
- **Shared with:** embedded, fpga, vlsi
- **Sub-blocks:**
  - `Binary, hex & number systems` | **Sub-block ID:** `concept-number-systems` | **Status:** Required
  - `Two's complement & floating point` | **Sub-block ID:** `concept-integer-float-representation` | **Status:** Required
  - `Boolean algebra` | **Sub-block ID:** `concept-boolean-algebra` | **Status:** Required
  - `Logic gates & circuits` | **Sub-block ID:** `concept-logic-gates-circuits` | **Status:** Required

### Parent Block: Computer Architecture
- **Block ID:** `block-computer-architecture`
- **Type:** Core
- **Description:** What the CPU and memory actually do with your program.
- **Shared with:** re, sysprog, kernel, compiler, hpc, gpu, perf, embedded
- **Sub-blocks:**
  - `Memory & CPU basics` | **Sub-block ID:** `concept-memory-cpu` | **Status:** Required | **Shared with:** 2 other branches
  - `Instruction sets (x86, ARM, RISC-V)` | **Sub-block ID:** `concept-instruction-sets` | **Status:** Required
  - `Memory hierarchy & caches` | **Sub-block ID:** `concept-memory-hierarchy-caches` | **Status:** Required | **Shared with:** 3 other branches
  - `Pipelining & parallelism` | **Sub-block ID:** `concept-pipelining` | **Status:** Required
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Assembly language` | **Sub-block ID:** `tool-assembly` | **Status:** Optional | **Shared with:** 4 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-csf-hardware-projects`
- **Type:** Checkpoint
- **Description:** Build a simple computer from logic gates in a simulator (Nand2Tetris style), or write and debug a small assembly program.

---

## Stage 4: Operating Systems

### Parent Block: Operating Systems
- **Block ID:** `block-operating-systems`
- **Type:** Core
- **Description:** How the OS shares one machine between many programs.
- **Shared with:** re, sysprog, kernel, hpc, gpu, perf
- **Sub-blocks:**
  - `Processes & threads` | **Sub-block ID:** `concept-processes-threads` | **Status:** Required | **Shared with:** 3 other branches
  - `CPU scheduling` | **Sub-block ID:** `concept-cpu-scheduling` | **Status:** Required
  - `Memory management & virtual memory` | **Sub-block ID:** `concept-virtual-memory` | **Status:** Required
  - `File systems` | **Sub-block ID:** `concept-file-systems` | **Status:** Required
  - `System calls` | **Sub-block ID:** `concept-system-calls` | **Status:** Required | **Shared with:** 1 other branch
  - `Inter-process communication` | **Sub-block ID:** `concept-ipc` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Concurrency
- **Block ID:** `block-concurrency`
- **Type:** Core
- **Description:** Make many threads cooperate without corrupting data.
- **Shared with:** sysprog, kernel, hpc, gpu, perf
- **Sub-blocks:**
  - `Race conditions` | **Sub-block ID:** `concept-race-conditions` | **Status:** Required
  - `Locks & mutexes` | **Sub-block ID:** `concept-locks-mutexes` | **Status:** Required
  - `Semaphores & condition variables` | **Sub-block ID:** `concept-semaphores-monitors` | **Status:** Required
  - `Deadlocks` | **Sub-block ID:** `concept-deadlocks` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-csf-os-projects`
- **Type:** Checkpoint
- **Description:** Write a small Unix shell in C, or a multithreaded program that safely shares data between threads.

---

## Stage 5: Computer Networks

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, qa, devops, sre, cloud, sysadmin
- **Sub-blocks:**
  - `How does the internet work?` | **Sub-block ID:** `concept-how-internet-works` | **Status:** Required | **Shared with:** 12 other branches
  - `What is HTTP/HTTPS?` | **Sub-block ID:** `concept-http` | **Status:** Required | **Shared with:** 12 other branches
  - `DNS & domain names` | **Sub-block ID:** `concept-dns` | **Status:** Required | **Shared with:** 12 other branches
  - `What is hosting?` | **Sub-block ID:** `concept-hosting` | **Status:** Required | **Shared with:** 12 other branches
  - `Browsers & how they work` | **Sub-block ID:** `concept-browsers` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Computer Networks
- **Block ID:** `block-computer-networks`
- **Type:** Core
- **Description:** How data actually crosses the internet, layer by layer.
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Ports, sockets & TCP/UDP` | **Sub-block ID:** `concept-ports-sockets` | **Status:** Required | **Shared with:** 2 other branches
  - `TCP handshake, reliability & congestion control` | **Sub-block ID:** `concept-tcp-internals` | **Status:** Required
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches

---

## Stage 6: Databases

### Parent Block: Database Systems
- **Block ID:** `block-database-theory`
- **Type:** Core
- **Description:** How databases store, query and protect data.
- **Sub-blocks:**
  - `Relational model & relational algebra` | **Sub-block ID:** `concept-relational-model` | **Status:** Required
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Schema design & normalization` | **Sub-block ID:** `concept-schema-design` | **Status:** Required | **Shared with:** 4 other branches
  - `Transactions & ACID` | **Sub-block ID:** `concept-transactions-acid` | **Status:** Required | **Shared with:** 3 other branches
  - `Isolation levels & concurrency control` | **Sub-block ID:** `concept-isolation-levels` | **Status:** Required | **Shared with:** 1 other branch
  - `Indexes & query performance` | **Sub-block ID:** `concept-indexes` | **Status:** Required | **Shared with:** 4 other branches
  - `B-trees & storage engines` | **Sub-block ID:** `concept-storage-engines` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-csf-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a tiny key-value database with a write-ahead log, or a chat server and client over raw sockets.

---

## Stage 7: Going Further

### Parent Block: Theory of Computation
- **Block ID:** `block-theory-of-computation`
- **Type:** Optional
- **Description:** What computers can and cannot compute, and how hard problems are.
- **Shared with:** compiler
- **Sub-blocks:**
  - `Finite automata & regular languages` | **Sub-block ID:** `concept-finite-automata` | **Status:** Required
  - `Context-free grammars` | **Sub-block ID:** `concept-context-free-grammars` | **Status:** Required
  - `Turing machines & computability` | **Sub-block ID:** `concept-turing-machines` | **Status:** Required
  - `Complexity classes (P, NP, NP-complete)` | **Sub-block ID:** `concept-p-vs-np` | **Status:** Required

### Parent Block: How Compilers Work
- **Block ID:** `block-compilers-basics`
- **Type:** Optional
- **Description:** How source code turns into something a machine runs.
- **Shared with:** compiler
- **Sub-blocks:**
  - `Lexing & parsing` | **Sub-block ID:** `concept-lexing-parsing` | **Status:** Required
  - `Abstract syntax trees` | **Sub-block ID:** `concept-abstract-syntax-trees` | **Status:** Required | **Shared with:** 1 other branch
  - `Interpreters vs compilers` | **Sub-block ID:** `concept-interpreters-vs-compilers` | **Status:** Required | **Shared with:** 1 other branch
  - `Code generation & optimization` | **Sub-block ID:** `concept-code-generation` | **Status:** Required

### Parent Block: Distributed Systems Basics
- **Block ID:** `block-distributed-systems-basics`
- **Type:** Optional
- **Description:** What changes when one program runs on many machines.
- **Shared with:** sre
- **Sub-blocks:**
  - `CAP theorem & consistency` | **Sub-block ID:** `concept-cap-theorem` | **Status:** Required | **Shared with:** 2 other branches
  - `Replication & partitioning` | **Sub-block ID:** `concept-replication-partitioning` | **Status:** Required | **Shared with:** 2 other branches
  - `Consensus (Raft, Paxos)` | **Sub-block ID:** `concept-consensus` | **Status:** Required
  - `Clocks & event ordering` | **Sub-block ID:** `concept-clocks-ordering` | **Status:** Required

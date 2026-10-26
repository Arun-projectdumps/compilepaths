# Data Structures & Algorithms Roadmap

*Shelf 2: Computer Science · branch `data-structures-and-algorithms` · prefix `dsa`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- No internet, Git or terminal stage: DSA only needs one language and a place to run code, so the path starts there.
- Complexity analysis comes before any data structure, so every structure is learned together with its cost.
- Structures run from linear (arrays, lists, stacks, hash maps) to non-linear (trees, heaps, graphs), then algorithm families (greedy, DP).
- Dijkstra, Union-Find and tries are kept here rather than in Competitive Programming, because they are standard interview topics.
- Interview practice comes last: it is about explaining solutions under time pressure, which only works once the patterns are known.

---

## Stage 1: Getting Started

### Parent Block: Pick a Language
- **Block ID:** `block-dsa-language`
- **Type:** Choice
- **Description:** One language you know well, including its built-in collections.
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Recommended | **Shared with:** 9 other branches
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Your language's built-in collections` | **Sub-block ID:** `concept-standard-library-collections` | **Status:** Required

### Parent Block: Complexity Analysis
- **Block ID:** `block-complexity-analysis`
- **Type:** Core
- **Description:** Measure how fast and how memory-hungry a solution is before writing it.
- **Shared with:** csf, cp, quant
- **Sub-blocks:**
  - `Big-O notation` | **Sub-block ID:** `concept-big-o` | **Status:** Required | **Shared with:** 1 other branch
  - `Time vs space complexity` | **Sub-block ID:** `concept-time-space-complexity` | **Status:** Required | **Shared with:** 1 other branch
  - `Best, average & worst case` | **Sub-block ID:** `concept-best-average-worst-case` | **Status:** Required | **Shared with:** 1 other branch
  - `Amortized analysis` | **Sub-block ID:** `concept-amortized-analysis` | **Status:** Required | **Shared with:** 1 other branch
  - `Recurrence relations & the master theorem` | **Sub-block ID:** `concept-recurrence-relations` | **Status:** Optional | **Shared with:** 1 other branch

---

## Stage 2: Linear Data Structures

### Parent Block: Arrays & Strings
- **Block ID:** `block-arrays-strings`
- **Type:** Core
- **Description:** The structures behind most problems.
- **Shared with:** csf, cp
- **Sub-blocks:**
  - `Arrays & dynamic arrays` | **Sub-block ID:** `concept-arrays-dynamic-arrays` | **Status:** Required | **Shared with:** 1 other branch
  - `String manipulation` | **Sub-block ID:** `concept-strings` | **Status:** Required | **Shared with:** 1 other branch
  - `2D arrays & matrices` | **Sub-block ID:** `concept-matrices` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Linked Lists
- **Block ID:** `block-linked-lists`
- **Type:** Core
- **Description:** Pointer-based sequences and the classic problems built on them.
- **Shared with:** csf
- **Sub-blocks:**
  - `Singly linked lists` | **Sub-block ID:** `concept-singly-linked-lists` | **Status:** Required
  - `Doubly linked lists` | **Sub-block ID:** `concept-doubly-linked-lists` | **Status:** Required
  - `Reversing & merging lists` | **Sub-block ID:** `concept-list-reversal-merging` | **Status:** Required

### Parent Block: Stacks & Queues
- **Block ID:** `block-stacks-queues`
- **Type:** Core
- **Description:** Last-in-first-out and first-in-first-out structures.
- **Shared with:** csf, cp
- **Sub-blocks:**
  - `Stack` | **Sub-block ID:** `concept-stack` | **Status:** Required | **Shared with:** 1 other branch
  - `Queue` | **Sub-block ID:** `concept-queue` | **Status:** Required | **Shared with:** 1 other branch
  - `Deque` | **Sub-block ID:** `concept-deque` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Hash Maps & Sets
- **Block ID:** `block-hashing`
- **Type:** Core
- **Description:** Constant-time lookups, the most used tool in problem solving.
- **Shared with:** csf, cp
- **Sub-blocks:**
  - `Hash maps & hash sets` | **Sub-block ID:** `concept-hash-maps-sets` | **Status:** Required | **Shared with:** 1 other branch
  - `Hash functions & collisions` | **Sub-block ID:** `concept-hash-functions-collisions` | **Status:** Required | **Shared with:** 1 other branch
  - `Frequency counting` | **Sub-block ID:** `concept-frequency-counting` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Practice
- **Block ID:** `checkpoint-dsa-beginner-practice`
- **Type:** Checkpoint
- **Description:** Solve about 50 easy problems on arrays, strings, hash maps and stacks, and state the complexity of each solution.

---

## Stage 3: Core Algorithms

### Parent Block: Recursion & Backtracking
- **Block ID:** `block-recursion-backtracking`
- **Type:** Core
- **Description:** Solve problems by breaking them into smaller copies of themselves.
- **Shared with:** cp
- **Sub-blocks:**
  - `Recursion & the call stack` | **Sub-block ID:** `concept-recursion-call-stack` | **Status:** Required | **Shared with:** 1 other branch
  - `Backtracking` | **Sub-block ID:** `concept-backtracking` | **Status:** Required | **Shared with:** 1 other branch
  - `Divide & conquer` | **Sub-block ID:** `concept-divide-and-conquer` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Sorting & Searching
- **Block ID:** `block-sorting-searching`
- **Type:** Core
- **Description:** Order data and find things in it fast.
- **Shared with:** csf, cp
- **Sub-blocks:**
  - `Simple sorts (bubble, insertion, selection)` | **Sub-block ID:** `concept-simple-sorts` | **Status:** Required | **Shared with:** 1 other branch
  - `Merge sort & quick sort` | **Sub-block ID:** `concept-merge-quick-sort` | **Status:** Required | **Shared with:** 1 other branch
  - `Counting & radix sort` | **Sub-block ID:** `concept-counting-radix-sort` | **Status:** Optional | **Shared with:** 1 other branch
  - `Binary search` | **Sub-block ID:** `concept-binary-search` | **Status:** Required | **Shared with:** 1 other branch
  - `Binary search on the answer` | **Sub-block ID:** `concept-binary-search-on-answer` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Problem-Solving Patterns
- **Block ID:** `block-problem-patterns`
- **Type:** Core
- **Description:** Reusable techniques that crack whole families of problems.
- **Shared with:** cp
- **Sub-blocks:**
  - `Two pointers` | **Sub-block ID:** `concept-two-pointers` | **Status:** Required | **Shared with:** 1 other branch
  - `Sliding window` | **Sub-block ID:** `concept-sliding-window` | **Status:** Required | **Shared with:** 1 other branch
  - `Prefix sums` | **Sub-block ID:** `concept-prefix-sums` | **Status:** Required | **Shared with:** 1 other branch
  - `Fast & slow pointers` | **Sub-block ID:** `concept-fast-slow-pointers` | **Status:** Required | **Shared with:** 1 other branch
  - `Monotonic stack` | **Sub-block ID:** `concept-monotonic-stack` | **Status:** Required | **Shared with:** 1 other branch
  - `Merge intervals` | **Sub-block ID:** `concept-merge-intervals` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Bit Manipulation
- **Block ID:** `block-bit-manipulation`
- **Type:** Core
- **Description:** Work with numbers at the bit level.
- **Shared with:** cp
- **Sub-blocks:**
  - `Bitwise operators` | **Sub-block ID:** `concept-bitwise-operators` | **Status:** Required | **Shared with:** 1 other branch
  - `Common bit tricks` | **Sub-block ID:** `concept-bit-tricks` | **Status:** Required | **Shared with:** 1 other branch
  - `Bitmasks to represent subsets` | **Sub-block ID:** `concept-bitmask-subsets` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 4: Trees & Graphs

### Parent Block: Trees
- **Block ID:** `block-trees`
- **Type:** Core
- **Description:** Hierarchical data and the recursion patterns that walk it.
- **Shared with:** csf, cp
- **Sub-blocks:**
  - `Binary trees` | **Sub-block ID:** `concept-binary-trees` | **Status:** Required | **Shared with:** 1 other branch
  - `Traversals (pre, in, post, level order)` | **Sub-block ID:** `concept-tree-traversals` | **Status:** Required | **Shared with:** 1 other branch
  - `Binary search trees` | **Sub-block ID:** `concept-binary-search-trees` | **Status:** Required | **Shared with:** 1 other branch
  - `Balanced trees (AVL, red-black)` | **Sub-block ID:** `concept-balanced-trees` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Heaps & Priority Queues
- **Block ID:** `block-heaps`
- **Type:** Core
- **Description:** Always get the smallest or largest item fast.
- **Shared with:** cp
- **Sub-blocks:**
  - `Binary heap` | **Sub-block ID:** `concept-binary-heap` | **Status:** Required | **Shared with:** 1 other branch
  - `Priority queue` | **Sub-block ID:** `concept-priority-queue` | **Status:** Required | **Shared with:** 1 other branch
  - `Top-k & k-way merge problems` | **Sub-block ID:** `concept-top-k` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Tries
- **Block ID:** `block-tries`
- **Type:** Core
- **Description:** Prefix trees for word and prefix problems.
- **Shared with:** cp
- **Sub-blocks:**
  - `Trie (prefix tree)` | **Sub-block ID:** `concept-trie` | **Status:** Required | **Shared with:** 1 other branch
  - `Word search & autocomplete problems` | **Sub-block ID:** `concept-trie-word-search` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Graphs
- **Block ID:** `block-graphs-basics`
- **Type:** Core
- **Description:** Model networks, maps and dependencies.
- **Shared with:** csf, cp
- **Sub-blocks:**
  - `Adjacency list & matrix` | **Sub-block ID:** `concept-graph-representations` | **Status:** Required | **Shared with:** 1 other branch
  - `Breadth-first search (BFS)` | **Sub-block ID:** `concept-bfs` | **Status:** Required | **Shared with:** 1 other branch
  - `Depth-first search (DFS)` | **Sub-block ID:** `concept-dfs` | **Status:** Required | **Shared with:** 1 other branch
  - `Connected components & cycle detection` | **Sub-block ID:** `concept-connected-components` | **Status:** Required | **Shared with:** 1 other branch
  - `Topological sort` | **Sub-block ID:** `concept-topological-sort` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Shortest Paths & Spanning Trees
- **Block ID:** `block-shortest-paths-mst`
- **Type:** Core
- **Description:** Weighted graphs: cheapest routes and cheapest connections.
- **Shared with:** cp
- **Sub-blocks:**
  - `Dijkstra's algorithm` | **Sub-block ID:** `concept-dijkstra` | **Status:** Required | **Shared with:** 1 other branch
  - `Bellman-Ford` | **Sub-block ID:** `concept-bellman-ford` | **Status:** Required | **Shared with:** 1 other branch
  - `Union-Find (disjoint set union)` | **Sub-block ID:** `concept-union-find` | **Status:** Required | **Shared with:** 1 other branch
  - `Minimum spanning tree (Kruskal, Prim)` | **Sub-block ID:** `concept-minimum-spanning-tree` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 5: Algorithm Design

### Parent Block: Greedy Algorithms
- **Block ID:** `block-greedy`
- **Type:** Core
- **Description:** Make the best local choice, and prove when that works.
- **Shared with:** cp
- **Sub-blocks:**
  - `Greedy choice & exchange arguments` | **Sub-block ID:** `concept-greedy-choice` | **Status:** Required | **Shared with:** 1 other branch
  - `Interval scheduling` | **Sub-block ID:** `concept-interval-scheduling` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Dynamic Programming
- **Block ID:** `block-dp-basics`
- **Type:** Core
- **Description:** Reuse answers to overlapping subproblems.
- **Shared with:** cp
- **Sub-blocks:**
  - `Memoization vs tabulation` | **Sub-block ID:** `concept-memoization-tabulation` | **Status:** Required | **Shared with:** 1 other branch
  - `1D DP` | **Sub-block ID:** `concept-dp-1d` | **Status:** Required | **Shared with:** 1 other branch
  - `2D & grid DP` | **Sub-block ID:** `concept-dp-grid` | **Status:** Required | **Shared with:** 1 other branch
  - `Knapsack problems` | **Sub-block ID:** `concept-knapsack` | **Status:** Required | **Shared with:** 1 other branch
  - `LIS & LCS` | **Sub-block ID:** `concept-lis-lcs` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Practice
- **Block ID:** `checkpoint-dsa-intermediate-practice`
- **Type:** Checkpoint
- **Description:** Work through a curated list of about 150 mixed problems (such as NeetCode 150) and explain each approach out loud.

---

## Stage 6: Interview Readiness

### Parent Block: Practice Platforms
- **Block ID:** `block-practice-platforms`
- **Type:** Core
- **Description:** Where to practise, with problems sorted by topic and difficulty.
- **Sub-blocks:**
  - `LeetCode` | **Sub-block ID:** `tool-leetcode` | **Status:** Recommended | **Shared with:** 1 other branch
  - `NeetCode` | **Sub-block ID:** `tool-neetcode` | **Status:** Recommended
  - `GeeksforGeeks` | **Sub-block ID:** `tool-geeksforgeeks` | **Status:** Alternative
  - `HackerRank` | **Sub-block ID:** `tool-hackerrank` | **Status:** Alternative

### Parent Block: Coding Interviews
- **Block ID:** `block-coding-interviews`
- **Type:** Core
- **Description:** Turn problem-solving skill into interview performance.
- **Sub-blocks:**
  - `Explaining your approach out loud` | **Sub-block ID:** `concept-think-aloud` | **Status:** Required
  - `Finding edge cases & dry-running code` | **Sub-block ID:** `concept-edge-cases-testing` | **Status:** Required
  - `Mock interviews` | **Sub-block ID:** `concept-mock-interviews` | **Status:** Required
  - `Managing time in a 45-minute round` | **Sub-block ID:** `concept-interview-time-management` | **Status:** Required

### Parent Block: Advanced Practice
- **Block ID:** `checkpoint-dsa-advanced-practice`
- **Type:** Checkpoint
- **Description:** Pass timed mock interviews: two medium problems in 45 minutes, explained clearly, with working code.

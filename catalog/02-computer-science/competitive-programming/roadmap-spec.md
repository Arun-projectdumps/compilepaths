# Competitive Programming Roadmap

*Shelf 2: Computer Science · branch `competitive-programming` · prefix `cp`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- C++ is the recommended language because contest time limits favour it; Java works, Python (PyPy) is optional and often too slow for hard problems.
- Stages 2 and 3 are the DSA branch's blocks, unchanged, so anyone who finished DSA starts with them already ticked.
- Contest maths (number theory, combinatorics) comes before advanced structures, because many early contest problems are maths in disguise.
- Basic trees, graphs and DP stay shared with DSA; segment trees, Fenwick trees, flows and advanced DP get their own competitive-programming IDs.
- Contest strategy (problem types like constructive and interactive, upsolving, stress testing, virtual contests) is its own stage, since rating gains come as much from practice habits as from new topics.

---

## Stage 1: Getting Started

### Parent Block: Contest Language
- **Block ID:** `block-cp-language`
- **Type:** Choice
- **Description:** The language you will compete in.
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Recommended | **Shared with:** 9 other branches
  - `Java` | **Sub-block ID:** `tool-java` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Optional | **Shared with:** 40 other branches

### Parent Block: Contest Setup
- **Block ID:** `block-cp-setup`
- **Type:** Core
- **Description:** Write, run and submit code fast enough for contests.
- **Sub-blocks:**
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Fast input/output` | **Sub-block ID:** `concept-fast-io` | **Status:** Required
  - `Contest templates & macros` | **Sub-block ID:** `concept-contest-templates` | **Status:** Required
  - `How online judges work (verdicts & limits)` | **Sub-block ID:** `concept-online-judges` | **Status:** Required

### Parent Block: Contest Platforms
- **Block ID:** `block-contest-platforms`
- **Type:** Core
- **Description:** Where contests and practice problem sets live.
- **Sub-blocks:**
  - `Codeforces` | **Sub-block ID:** `tool-codeforces` | **Status:** Recommended
  - `CSES Problem Set` | **Sub-block ID:** `tool-cses` | **Status:** Recommended
  - `AtCoder` | **Sub-block ID:** `tool-atcoder` | **Status:** Alternative
  - `CodeChef` | **Sub-block ID:** `tool-codechef` | **Status:** Alternative
  - `LeetCode` | **Sub-block ID:** `tool-leetcode` | **Status:** Optional | **Shared with:** 1 other branch
  - `ICPC & olympiads (IOI)` | **Sub-block ID:** `concept-icpc-olympiads` | **Status:** Optional

---

## Stage 2: DSA Core: Foundations

### Parent Block: Complexity Analysis
- **Block ID:** `block-complexity-analysis`
- **Type:** Core
- **Description:** Measure how fast and how memory-hungry a solution is before writing it.
- **Shared with:** csf, dsa, quant
- **Sub-blocks:**
  - `Big-O notation` | **Sub-block ID:** `concept-big-o` | **Status:** Required | **Shared with:** 1 other branch
  - `Time vs space complexity` | **Sub-block ID:** `concept-time-space-complexity` | **Status:** Required | **Shared with:** 1 other branch
  - `Best, average & worst case` | **Sub-block ID:** `concept-best-average-worst-case` | **Status:** Required | **Shared with:** 1 other branch
  - `Amortized analysis` | **Sub-block ID:** `concept-amortized-analysis` | **Status:** Required | **Shared with:** 1 other branch
  - `Recurrence relations & the master theorem` | **Sub-block ID:** `concept-recurrence-relations` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Arrays & Strings
- **Block ID:** `block-arrays-strings`
- **Type:** Core
- **Description:** The structures behind most problems.
- **Shared with:** csf, dsa
- **Sub-blocks:**
  - `Arrays & dynamic arrays` | **Sub-block ID:** `concept-arrays-dynamic-arrays` | **Status:** Required | **Shared with:** 1 other branch
  - `String manipulation` | **Sub-block ID:** `concept-strings` | **Status:** Required | **Shared with:** 1 other branch
  - `2D arrays & matrices` | **Sub-block ID:** `concept-matrices` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Stacks & Queues
- **Block ID:** `block-stacks-queues`
- **Type:** Core
- **Description:** Last-in-first-out and first-in-first-out structures.
- **Shared with:** csf, dsa
- **Sub-blocks:**
  - `Stack` | **Sub-block ID:** `concept-stack` | **Status:** Required | **Shared with:** 1 other branch
  - `Queue` | **Sub-block ID:** `concept-queue` | **Status:** Required | **Shared with:** 1 other branch
  - `Deque` | **Sub-block ID:** `concept-deque` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Hash Maps & Sets
- **Block ID:** `block-hashing`
- **Type:** Core
- **Description:** Constant-time lookups, the most used tool in problem solving.
- **Shared with:** csf, dsa
- **Sub-blocks:**
  - `Hash maps & hash sets` | **Sub-block ID:** `concept-hash-maps-sets` | **Status:** Required | **Shared with:** 1 other branch
  - `Hash functions & collisions` | **Sub-block ID:** `concept-hash-functions-collisions` | **Status:** Required | **Shared with:** 1 other branch
  - `Frequency counting` | **Sub-block ID:** `concept-frequency-counting` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Recursion & Backtracking
- **Block ID:** `block-recursion-backtracking`
- **Type:** Core
- **Description:** Solve problems by breaking them into smaller copies of themselves.
- **Shared with:** dsa
- **Sub-blocks:**
  - `Recursion & the call stack` | **Sub-block ID:** `concept-recursion-call-stack` | **Status:** Required | **Shared with:** 1 other branch
  - `Backtracking` | **Sub-block ID:** `concept-backtracking` | **Status:** Required | **Shared with:** 1 other branch
  - `Divide & conquer` | **Sub-block ID:** `concept-divide-and-conquer` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Sorting & Searching
- **Block ID:** `block-sorting-searching`
- **Type:** Core
- **Description:** Order data and find things in it fast.
- **Shared with:** csf, dsa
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
- **Shared with:** dsa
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
- **Shared with:** dsa
- **Sub-blocks:**
  - `Bitwise operators` | **Sub-block ID:** `concept-bitwise-operators` | **Status:** Required | **Shared with:** 1 other branch
  - `Common bit tricks` | **Sub-block ID:** `concept-bit-tricks` | **Status:** Required | **Shared with:** 1 other branch
  - `Bitmasks to represent subsets` | **Sub-block ID:** `concept-bitmask-subsets` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 3: DSA Core: Trees, Graphs & DP

### Parent Block: Trees
- **Block ID:** `block-trees`
- **Type:** Core
- **Description:** Hierarchical data and the recursion patterns that walk it.
- **Shared with:** csf, dsa
- **Sub-blocks:**
  - `Binary trees` | **Sub-block ID:** `concept-binary-trees` | **Status:** Required | **Shared with:** 1 other branch
  - `Traversals (pre, in, post, level order)` | **Sub-block ID:** `concept-tree-traversals` | **Status:** Required | **Shared with:** 1 other branch
  - `Binary search trees` | **Sub-block ID:** `concept-binary-search-trees` | **Status:** Required | **Shared with:** 1 other branch
  - `Balanced trees (AVL, red-black)` | **Sub-block ID:** `concept-balanced-trees` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Heaps & Priority Queues
- **Block ID:** `block-heaps`
- **Type:** Core
- **Description:** Always get the smallest or largest item fast.
- **Shared with:** dsa
- **Sub-blocks:**
  - `Binary heap` | **Sub-block ID:** `concept-binary-heap` | **Status:** Required | **Shared with:** 1 other branch
  - `Priority queue` | **Sub-block ID:** `concept-priority-queue` | **Status:** Required | **Shared with:** 1 other branch
  - `Top-k & k-way merge problems` | **Sub-block ID:** `concept-top-k` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Tries
- **Block ID:** `block-tries`
- **Type:** Core
- **Description:** Prefix trees for word and prefix problems.
- **Shared with:** dsa
- **Sub-blocks:**
  - `Trie (prefix tree)` | **Sub-block ID:** `concept-trie` | **Status:** Required | **Shared with:** 1 other branch
  - `Word search & autocomplete problems` | **Sub-block ID:** `concept-trie-word-search` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Graphs
- **Block ID:** `block-graphs-basics`
- **Type:** Core
- **Description:** Model networks, maps and dependencies.
- **Shared with:** csf, dsa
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
- **Shared with:** dsa
- **Sub-blocks:**
  - `Dijkstra's algorithm` | **Sub-block ID:** `concept-dijkstra` | **Status:** Required | **Shared with:** 1 other branch
  - `Bellman-Ford` | **Sub-block ID:** `concept-bellman-ford` | **Status:** Required | **Shared with:** 1 other branch
  - `Union-Find (disjoint set union)` | **Sub-block ID:** `concept-union-find` | **Status:** Required | **Shared with:** 1 other branch
  - `Minimum spanning tree (Kruskal, Prim)` | **Sub-block ID:** `concept-minimum-spanning-tree` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Greedy Algorithms
- **Block ID:** `block-greedy`
- **Type:** Core
- **Description:** Make the best local choice, and prove when that works.
- **Shared with:** dsa
- **Sub-blocks:**
  - `Greedy choice & exchange arguments` | **Sub-block ID:** `concept-greedy-choice` | **Status:** Required | **Shared with:** 1 other branch
  - `Interval scheduling` | **Sub-block ID:** `concept-interval-scheduling` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Dynamic Programming
- **Block ID:** `block-dp-basics`
- **Type:** Core
- **Description:** Reuse answers to overlapping subproblems.
- **Shared with:** dsa
- **Sub-blocks:**
  - `Memoization vs tabulation` | **Sub-block ID:** `concept-memoization-tabulation` | **Status:** Required | **Shared with:** 1 other branch
  - `1D DP` | **Sub-block ID:** `concept-dp-1d` | **Status:** Required | **Shared with:** 1 other branch
  - `2D & grid DP` | **Sub-block ID:** `concept-dp-grid` | **Status:** Required | **Shared with:** 1 other branch
  - `Knapsack problems` | **Sub-block ID:** `concept-knapsack` | **Status:** Required | **Shared with:** 1 other branch
  - `LIS & LCS` | **Sub-block ID:** `concept-lis-lcs` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Checkpoint
- **Block ID:** `checkpoint-cp-beginner-contests`
- **Type:** Checkpoint
- **Description:** Solve Div. 2 A and B problems in live Codeforces rounds consistently and reach Pupil (1200+).

---

## Stage 4: Contest Math

### Parent Block: Number Theory
- **Block ID:** `block-number-theory`
- **Type:** Core
- **Description:** Primes, divisibility and arithmetic modulo a number.
- **Sub-blocks:**
  - `Modular arithmetic` | **Sub-block ID:** `concept-modular-arithmetic` | **Status:** Required | **Shared with:** 2 other branches
  - `Primes & the sieve of Eratosthenes` | **Sub-block ID:** `concept-primes-sieve` | **Status:** Required
  - `GCD, LCM & extended Euclid` | **Sub-block ID:** `concept-gcd-extended-euclid` | **Status:** Required | **Shared with:** 1 other branch
  - `Fast exponentiation & modular inverse` | **Sub-block ID:** `concept-fast-exponentiation` | **Status:** Required | **Shared with:** 1 other branch
  - `Matrix exponentiation` | **Sub-block ID:** `concept-matrix-exponentiation` | **Status:** Optional
  - `Euler's totient function` | **Sub-block ID:** `concept-euler-totient` | **Status:** Optional
  - `Chinese remainder theorem` | **Sub-block ID:** `concept-chinese-remainder` | **Status:** Optional

### Parent Block: Combinatorics & Probability
- **Block ID:** `block-combinatorics`
- **Type:** Core
- **Description:** Count arrangements and compute expected values exactly.
- **Sub-blocks:**
  - `Counting: permutations & combinations` | **Sub-block ID:** `concept-counting-basics` | **Status:** Required | **Shared with:** 1 other branch
  - `Binomial coefficients modulo a prime` | **Sub-block ID:** `concept-binomial-coefficients` | **Status:** Required
  - `Inclusion-exclusion` | **Sub-block ID:** `concept-inclusion-exclusion` | **Status:** Required
  - `Pigeonhole principle` | **Sub-block ID:** `concept-pigeonhole` | **Status:** Required
  - `Probability & expected value` | **Sub-block ID:** `concept-expected-value` | **Status:** Required
  - `Catalan numbers` | **Sub-block ID:** `concept-catalan-numbers` | **Status:** Optional

### Parent Block: Game Theory
- **Block ID:** `block-game-theory`
- **Type:** Core
- **Description:** Decide who wins a game when both players play perfectly.
- **Sub-blocks:**
  - `Winning & losing positions` | **Sub-block ID:** `concept-winning-losing-positions` | **Status:** Required
  - `Nim` | **Sub-block ID:** `concept-nim` | **Status:** Required
  - `Sprague-Grundy theorem` | **Sub-block ID:** `concept-sprague-grundy` | **Status:** Required

### Parent Block: Computational Geometry
- **Block ID:** `block-computational-geometry`
- **Type:** Optional
- **Description:** Points, lines and shapes with exact arithmetic.
- **Sub-blocks:**
  - `Vectors & cross product` | **Sub-block ID:** `concept-vectors-cross-product` | **Status:** Required
  - `Convex hull` | **Sub-block ID:** `concept-convex-hull` | **Status:** Required
  - `Line sweep` | **Sub-block ID:** `concept-line-sweep` | **Status:** Required

---

## Stage 5: Advanced Data Structures

### Parent Block: Range Queries
- **Block ID:** `block-range-queries`
- **Type:** Core
- **Description:** Answer and update questions about subarrays fast.
- **Sub-blocks:**
  - `Sparse table` | **Sub-block ID:** `concept-sparse-table` | **Status:** Required
  - `Fenwick tree (binary indexed tree)` | **Sub-block ID:** `concept-fenwick-tree` | **Status:** Required
  - `Segment tree` | **Sub-block ID:** `concept-segment-tree` | **Status:** Required
  - `Lazy propagation` | **Sub-block ID:** `concept-lazy-propagation` | **Status:** Required
  - `Square-root decomposition` | **Sub-block ID:** `concept-sqrt-decomposition` | **Status:** Optional

### Parent Block: Advanced Tree Techniques
- **Block ID:** `block-advanced-trees`
- **Type:** Core
- **Description:** Fast queries on trees and ordered sets.
- **Sub-blocks:**
  - `LCA & binary lifting` | **Sub-block ID:** `concept-lca-binary-lifting` | **Status:** Required
  - `Euler tour on trees` | **Sub-block ID:** `concept-euler-tour` | **Status:** Required
  - `Ordered sets & treaps` | **Sub-block ID:** `concept-ordered-set-treap` | **Status:** Required
  - `Heavy-light decomposition` | **Sub-block ID:** `concept-heavy-light-decomposition` | **Status:** Optional
  - `Centroid decomposition` | **Sub-block ID:** `concept-centroid-decomposition` | **Status:** Optional

### Parent Block: String Algorithms
- **Block ID:** `block-string-algorithms`
- **Type:** Core
- **Description:** Match and compare strings in linear time.
- **Sub-blocks:**
  - `String hashing` | **Sub-block ID:** `concept-string-hashing` | **Status:** Required
  - `KMP & prefix function` | **Sub-block ID:** `concept-kmp-prefix-function` | **Status:** Required
  - `Z-function` | **Sub-block ID:** `concept-z-function` | **Status:** Required
  - `Suffix array` | **Sub-block ID:** `concept-suffix-array` | **Status:** Optional
  - `Aho-Corasick` | **Sub-block ID:** `concept-aho-corasick` | **Status:** Optional

---

## Stage 6: Advanced Graphs & DP

### Parent Block: Advanced Graph Algorithms
- **Block ID:** `block-advanced-graphs`
- **Type:** Core
- **Description:** The graph techniques that separate mid-level from top contestants.
- **Sub-blocks:**
  - `Floyd-Warshall` | **Sub-block ID:** `concept-floyd-warshall` | **Status:** Required
  - `Strongly connected components (Tarjan, Kosaraju)` | **Sub-block ID:** `concept-strongly-connected-components` | **Status:** Required
  - `Bridges & articulation points` | **Sub-block ID:** `concept-bridges-articulation-points` | **Status:** Required
  - `Max flow & min cut` | **Sub-block ID:** `concept-max-flow-min-cut` | **Status:** Required
  - `Bipartite matching` | **Sub-block ID:** `concept-bipartite-matching` | **Status:** Required
  - `2-SAT` | **Sub-block ID:** `concept-two-sat` | **Status:** Optional

### Parent Block: Advanced Dynamic Programming
- **Block ID:** `block-advanced-dp`
- **Type:** Core
- **Description:** DP over bitmasks, digits, trees and intervals.
- **Sub-blocks:**
  - `Bitmask DP` | **Sub-block ID:** `concept-bitmask-dp` | **Status:** Required
  - `Digit DP` | **Sub-block ID:** `concept-digit-dp` | **Status:** Required
  - `DP on trees` | **Sub-block ID:** `concept-tree-dp` | **Status:** Required
  - `Interval DP` | **Sub-block ID:** `concept-interval-dp` | **Status:** Required
  - `DP optimizations (convex hull trick, divide & conquer)` | **Sub-block ID:** `concept-dp-optimizations` | **Status:** Optional

### Parent Block: Intermediate Checkpoint
- **Block ID:** `checkpoint-cp-intermediate-contests`
- **Type:** Checkpoint
- **Description:** Solve Div. 2 C and D problems regularly, finish most CSES sections and reach Specialist (1400+).

---

## Stage 7: Contest Strategy

### Parent Block: Contest Problem Types
- **Block ID:** `block-problem-types`
- **Type:** Core
- **Description:** The kinds of problems that need an idea rather than a known algorithm.
- **Sub-blocks:**
  - `Constructive algorithms` | **Sub-block ID:** `concept-constructive-algorithms` | **Status:** Required
  - `Ad-hoc & observation problems` | **Sub-block ID:** `concept-ad-hoc-observation` | **Status:** Required
  - `Interactive problems` | **Sub-block ID:** `concept-interactive-problems` | **Status:** Required
  - `Meet in the middle` | **Sub-block ID:** `concept-meet-in-the-middle` | **Status:** Optional

### Parent Block: Contest Strategy
- **Block ID:** `block-contest-strategy`
- **Type:** Core
- **Description:** The habits that turn knowledge into rating.
- **Sub-blocks:**
  - `Reading all problems & choosing an order` | **Sub-block ID:** `concept-problem-ordering` | **Status:** Required
  - `Upsolving after every contest` | **Sub-block ID:** `concept-upsolving` | **Status:** Required
  - `Stress testing with a brute-force checker` | **Sub-block ID:** `concept-stress-testing` | **Status:** Required
  - `Virtual contests` | **Sub-block ID:** `concept-virtual-contests` | **Status:** Required
  - `Time & penalty management` | **Sub-block ID:** `concept-contest-time-management` | **Status:** Required

### Parent Block: Advanced Checkpoint
- **Block ID:** `checkpoint-cp-advanced-contests`
- **Type:** Checkpoint
- **Description:** Reach Expert (1600+) on Codeforces, or compete in an ICPC regional with a team.

"""Shelf 2: Computer Science.

Boundaries:
- CS Fundamentals = how computers, operating systems, networks and databases work, plus the
  maths and theory under them. It does not re-teach DSA; it links to the DSA blocks instead.
- DSA = core data structures, algorithms and patterns, for problem solving and interviews.
- Competitive Programming = contest-level maths, data structures, graphs and DP. Its first
  stages reuse the DSA blocks exactly, so progress carries over in both directions.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import CLI, INTERNET

# ---------- DSA core, shared with Competitive Programming ----------
COMPLEXITY = B("complexity-analysis", "Complexity Analysis", "Core", "Measure how fast and how memory-hungry a solution is before writing it.",
    c("big-o", "Big-O notation"),
    c("time-space-complexity", "Time vs space complexity"),
    c("best-average-worst-case", "Best, average & worst case"),
    c("amortized-analysis", "Amortized analysis"),
    c("recurrence-relations", "Recurrence relations & the master theorem", "Optional"))
ARRAYS = B("arrays-strings", "Arrays & Strings", "Core", "The structures behind most problems.",
    c("arrays-dynamic-arrays", "Arrays & dynamic arrays"),
    c("strings", "String manipulation"),
    c("matrices", "2D arrays & matrices"))
LINKED_LISTS = B("linked-lists", "Linked Lists", "Core", "Pointer-based sequences and the classic problems built on them.",
    c("singly-linked-lists", "Singly linked lists"),
    c("doubly-linked-lists", "Doubly linked lists"),
    c("list-reversal-merging", "Reversing & merging lists"))
STACKS_QUEUES = B("stacks-queues", "Stacks & Queues", "Core", "Last-in-first-out and first-in-first-out structures.",
    c("stack", "Stack"),
    c("queue", "Queue"),
    c("deque", "Deque"))
HASHING = B("hashing", "Hash Maps & Sets", "Core", "Constant-time lookups, the most used tool in problem solving.",
    c("hash-maps-sets", "Hash maps & hash sets"),
    c("hash-functions-collisions", "Hash functions & collisions"),
    c("frequency-counting", "Frequency counting"))
RECURSION = B("recursion-backtracking", "Recursion & Backtracking", "Core", "Solve problems by breaking them into smaller copies of themselves.",
    c("recursion-call-stack", "Recursion & the call stack"),
    c("backtracking", "Backtracking"),
    c("divide-and-conquer", "Divide & conquer"))
SORT_SEARCH = B("sorting-searching", "Sorting & Searching", "Core", "Order data and find things in it fast.",
    c("simple-sorts", "Simple sorts (bubble, insertion, selection)"),
    c("merge-quick-sort", "Merge sort & quick sort"),
    c("counting-radix-sort", "Counting & radix sort", "Optional"),
    c("binary-search", "Binary search"),
    c("binary-search-on-answer", "Binary search on the answer"))
PATTERNS = B("problem-patterns", "Problem-Solving Patterns", "Core", "Reusable techniques that crack whole families of problems.",
    c("two-pointers", "Two pointers"),
    c("sliding-window", "Sliding window"),
    c("prefix-sums", "Prefix sums"),
    c("fast-slow-pointers", "Fast & slow pointers"),
    c("monotonic-stack", "Monotonic stack"),
    c("merge-intervals", "Merge intervals"))
BITS = B("bit-manipulation", "Bit Manipulation", "Core", "Work with numbers at the bit level.",
    c("bitwise-operators", "Bitwise operators"),
    c("bit-tricks", "Common bit tricks"),
    c("bitmask-subsets", "Bitmasks to represent subsets"))
TREES = B("trees", "Trees", "Core", "Hierarchical data and the recursion patterns that walk it.",
    c("binary-trees", "Binary trees"),
    c("tree-traversals", "Traversals (pre, in, post, level order)"),
    c("binary-search-trees", "Binary search trees"),
    c("balanced-trees", "Balanced trees (AVL, red-black)", "Optional"))
HEAPS = B("heaps", "Heaps & Priority Queues", "Core", "Always get the smallest or largest item fast.",
    c("binary-heap", "Binary heap"),
    c("priority-queue", "Priority queue"),
    c("top-k", "Top-k & k-way merge problems"))
TRIES = B("tries", "Tries", "Core", "Prefix trees for word and prefix problems.",
    c("trie", "Trie (prefix tree)"),
    c("trie-word-search", "Word search & autocomplete problems"))
GRAPHS = B("graphs-basics", "Graphs", "Core", "Model networks, maps and dependencies.",
    c("graph-representations", "Adjacency list & matrix"),
    c("bfs", "Breadth-first search (BFS)"),
    c("dfs", "Depth-first search (DFS)"),
    c("connected-components", "Connected components & cycle detection"),
    c("topological-sort", "Topological sort"))
SHORTEST_PATHS = B("shortest-paths-mst", "Shortest Paths & Spanning Trees", "Core", "Weighted graphs: cheapest routes and cheapest connections.",
    c("dijkstra", "Dijkstra's algorithm"),
    c("bellman-ford", "Bellman-Ford"),
    c("union-find", "Union-Find (disjoint set union)"),
    c("minimum-spanning-tree", "Minimum spanning tree (Kruskal, Prim)"))
GREEDY = B("greedy", "Greedy Algorithms", "Core", "Make the best local choice, and prove when that works.",
    c("greedy-choice", "Greedy choice & exchange arguments"),
    c("interval-scheduling", "Interval scheduling"))
DP_BASICS = B("dp-basics", "Dynamic Programming", "Core", "Reuse answers to overlapping subproblems.",
    c("memoization-tabulation", "Memoization vs tabulation"),
    c("dp-1d", "1D DP"),
    c("dp-grid", "2D & grid DP"),
    c("knapsack", "Knapsack problems"),
    c("lis-lcs", "LIS & LCS"))

BRANCHES = []

# ---------- 1. Computer Science Fundamentals ----------
BRANCHES.append(dict(slug="computer-science-fundamentals", name="Computer Science Fundamentals", prefix="csf",
  notes=[
    "One programming language comes first (C recommended, because it shows memory and pointers directly); every later stage has you write small programs.",
    "Discrete maths comes before the systems stages, since logic, sets, counting and graphs are the language the rest of CS is written in.",
    "Data structures and algorithms are not repeated here: one block links to the DSA branch's blocks, so learning them in either place counts in both.",
    "The systems stages run bottom-up (logic gates, CPU, operating system, network, database), so each layer is built on the one before it.",
    "Theory of computation, compilers and distributed systems are optional; they deepen understanding but are not needed to work as an engineer."],
  stages=[
    ("Getting Started", [
        B("cs-language", "A First Programming Language", "Choice", "Enough programming to write the small programs used throughout this roadmap.",
          t("c", "C", "Recommended"),
          t("python", "Python", "Alternative"),
          t("java", "Java", "Alternative"),
          t("cpp", "C++", "Alternative")),
        CLI]),
    ("Mathematics for CS", [
        B("discrete-math", "Discrete Mathematics", "Core", "Logic, sets and counting: the maths underneath every CS topic.",
          c("propositional-logic", "Propositional & predicate logic"),
          c("proof-techniques", "Proof techniques (induction, contradiction)"),
          c("sets-relations-functions", "Sets, relations & functions"),
          c("counting-basics", "Counting: permutations & combinations"),
          c("graph-theory-basics", "Graph theory basics"),
          c("modular-arithmetic", "Modular arithmetic"),
          c("discrete-probability", "Discrete probability")),
        B("cs-dsa-link", "Data Structures & Algorithms", "Core", "Taught in full in the DSA branch; each item here is that branch's whole block.",
          L("complexity-analysis", "Complexity Analysis"),
          L("arrays-strings", "Arrays & Strings"),
          L("linked-lists", "Linked Lists"),
          L("stacks-queues", "Stacks & Queues"),
          L("hashing", "Hash Maps & Sets"),
          L("trees", "Trees"),
          L("graphs-basics", "Graphs"),
          L("sorting-searching", "Sorting & Searching"))]),
    ("How Computers Work", [
        B("digital-logic", "Data Representation & Digital Logic", "Core", "How information becomes bits and bits become circuits.",
          c("number-systems", "Binary, hex & number systems"),
          c("integer-float-representation", "Two's complement & floating point"),
          c("boolean-algebra", "Boolean algebra"),
          c("logic-gates-circuits", "Logic gates & circuits")),
        B("computer-architecture", "Computer Architecture", "Core", "What the CPU and memory actually do with your program.",
          c("memory-cpu", "Memory & CPU basics"),
          c("instruction-sets", "Instruction sets (x86, ARM, RISC-V)"),
          c("memory-hierarchy-caches", "Memory hierarchy & caches"),
          c("pipelining", "Pipelining & parallelism"),
          c("compilation-linking", "Compiling, linking & loading"),
          t("assembly", "Assembly language", "Optional")),
        CP("csf-hardware-projects", "Beginner Project Ideas",
           "Build a simple computer from logic gates in a simulator (Nand2Tetris style), or write and debug a small assembly program.")]),
    ("Operating Systems", [
        B("operating-systems", "Operating Systems", "Core", "How the OS shares one machine between many programs.",
          c("processes-threads", "Processes & threads"),
          c("cpu-scheduling", "CPU scheduling"),
          c("virtual-memory", "Memory management & virtual memory"),
          c("file-systems", "File systems"),
          c("system-calls", "System calls"),
          c("ipc", "Inter-process communication")),
        B("concurrency", "Concurrency", "Core", "Make many threads cooperate without corrupting data.",
          c("race-conditions", "Race conditions"),
          c("locks-mutexes", "Locks & mutexes"),
          c("semaphores-monitors", "Semaphores & condition variables"),
          c("deadlocks", "Deadlocks")),
        CP("csf-os-projects", "Intermediate Project Ideas",
           "Write a small Unix shell in C, or a multithreaded program that safely shares data between threads.")]),
    ("Computer Networks", [
        INTERNET,
        B("computer-networks", "Computer Networks", "Core", "How data actually crosses the internet, layer by layer.",
          c("osi-tcpip-models", "OSI & TCP/IP models"),
          c("ip-addressing-routing", "IP addressing, subnets & routing"),
          c("ports-sockets", "Ports, sockets & TCP/UDP"),
          c("tcp-internals", "TCP handshake, reliability & congestion control"),
          c("tls", "TLS & encryption in transit"))]),
    ("Databases", [
        B("database-theory", "Database Systems", "Core", "How databases store, query and protect data.",
          c("relational-model", "Relational model & relational algebra"),
          c("sql", "SQL"),
          c("schema-design", "Schema design & normalization"),
          c("transactions-acid", "Transactions & ACID"),
          c("isolation-levels", "Isolation levels & concurrency control"),
          c("indexes", "Indexes & query performance"),
          c("storage-engines", "B-trees & storage engines", "Optional")),
        CP("csf-advanced-projects", "Advanced Project Ideas",
           "Build a tiny key-value database with a write-ahead log, or a chat server and client over raw sockets.")]),
    ("Going Further", [
        B("theory-of-computation", "Theory of Computation", "Optional", "What computers can and cannot compute, and how hard problems are.",
          c("finite-automata", "Finite automata & regular languages"),
          c("context-free-grammars", "Context-free grammars"),
          c("turing-machines", "Turing machines & computability"),
          c("p-vs-np", "Complexity classes (P, NP, NP-complete)")),
        B("compilers-basics", "How Compilers Work", "Optional", "How source code turns into something a machine runs.",
          c("lexing-parsing", "Lexing & parsing"),
          c("abstract-syntax-trees", "Abstract syntax trees"),
          c("interpreters-vs-compilers", "Interpreters vs compilers"),
          c("code-generation", "Code generation & optimization")),
        B("distributed-systems-basics", "Distributed Systems Basics", "Optional", "What changes when one program runs on many machines.",
          c("cap-theorem", "CAP theorem & consistency"),
          c("replication-partitioning", "Replication & partitioning"),
          c("consensus", "Consensus (Raft, Paxos)"),
          c("clocks-ordering", "Clocks & event ordering"))]),
  ]))

# ---------- 2. Data Structures & Algorithms ----------
BRANCHES.append(dict(slug="data-structures-and-algorithms", name="Data Structures & Algorithms", prefix="dsa",
  notes=[
    "No internet, Git or terminal stage: DSA only needs one language and a place to run code, so the path starts there.",
    "Complexity analysis comes before any data structure, so every structure is learned together with its cost.",
    "Structures run from linear (arrays, lists, stacks, hash maps) to non-linear (trees, heaps, graphs), then algorithm families (greedy, DP).",
    "Dijkstra, Union-Find and tries are kept here rather than in Competitive Programming, because they are standard interview topics.",
    "Interview practice comes last: it is about explaining solutions under time pressure, which only works once the patterns are known."],
  stages=[
    ("Getting Started", [
        B("dsa-language", "Pick a Language", "Choice", "One language you know well, including its built-in collections.",
          t("python", "Python", "Recommended"),
          t("cpp", "C++", "Recommended"),
          t("java", "Java", "Alternative"),
          c("standard-library-collections", "Your language's built-in collections")),
        COMPLEXITY]),
    ("Linear Data Structures", [
        ARRAYS, LINKED_LISTS, STACKS_QUEUES, HASHING,
        CP("dsa-beginner-practice", "Beginner Practice",
           "Solve about 50 easy problems on arrays, strings, hash maps and stacks, and state the complexity of each solution.")]),
    ("Core Algorithms", [
        RECURSION, SORT_SEARCH, PATTERNS, BITS]),
    ("Trees & Graphs", [
        TREES, HEAPS, TRIES, GRAPHS, SHORTEST_PATHS]),
    ("Algorithm Design", [
        GREEDY, DP_BASICS,
        CP("dsa-intermediate-practice", "Intermediate Practice",
           "Work through a curated list of about 150 mixed problems (such as NeetCode 150) and explain each approach out loud.")]),
    ("Interview Readiness", [
        B("practice-platforms", "Practice Platforms", "Core", "Where to practise, with problems sorted by topic and difficulty.",
          t("leetcode", "LeetCode", "Recommended"),
          t("neetcode", "NeetCode", "Recommended"),
          t("geeksforgeeks", "GeeksforGeeks", "Alternative"),
          t("hackerrank", "HackerRank", "Alternative")),
        B("coding-interviews", "Coding Interviews", "Core", "Turn problem-solving skill into interview performance.",
          c("think-aloud", "Explaining your approach out loud"),
          c("edge-cases-testing", "Finding edge cases & dry-running code"),
          c("mock-interviews", "Mock interviews"),
          c("interview-time-management", "Managing time in a 45-minute round")),
        CP("dsa-advanced-practice", "Advanced Practice",
           "Pass timed mock interviews: two medium problems in 45 minutes, explained clearly, with working code.")]),
  ]))

# ---------- 3. Competitive Programming ----------
BRANCHES.append(dict(slug="competitive-programming", name="Competitive Programming", prefix="cp",
  notes=[
    "C++ is the recommended language because contest time limits favour it; Java works, Python (PyPy) is optional and often too slow for hard problems.",
    "Stages 2 and 3 are the DSA branch's blocks, unchanged, so anyone who finished DSA starts with them already ticked.",
    "Contest maths (number theory, combinatorics) comes before advanced structures, because many early contest problems are maths in disguise.",
    "Basic trees, graphs and DP stay shared with DSA; segment trees, Fenwick trees, flows and advanced DP get their own competitive-programming IDs.",
    "Contest strategy (problem types like constructive and interactive, upsolving, stress testing, virtual contests) is its own stage, since rating gains come as much from practice habits as from new topics."],
  stages=[
    ("Getting Started", [
        B("cp-language", "Contest Language", "Choice", "The language you will compete in.",
          t("cpp", "C++", "Recommended"),
          t("java", "Java", "Alternative"),
          t("python", "Python", "Optional")),
        B("cp-setup", "Contest Setup", "Core", "Write, run and submit code fast enough for contests.",
          c("cpp-stl", "C++ STL (vector, set, map, priority_queue)"),
          c("fast-io", "Fast input/output"),
          c("contest-templates", "Contest templates & macros"),
          c("online-judges", "How online judges work (verdicts & limits)")),
        B("contest-platforms", "Contest Platforms", "Core", "Where contests and practice problem sets live.",
          t("codeforces", "Codeforces", "Recommended"),
          t("cses", "CSES Problem Set", "Recommended"),
          t("atcoder", "AtCoder", "Alternative"),
          t("codechef", "CodeChef", "Alternative"),
          t("leetcode", "LeetCode", "Optional"),
          c("icpc-olympiads", "ICPC & olympiads (IOI)", "Optional"))]),
    ("DSA Core: Foundations", [
        COMPLEXITY, ARRAYS, STACKS_QUEUES, HASHING, RECURSION, SORT_SEARCH, PATTERNS, BITS]),
    ("DSA Core: Trees, Graphs & DP", [
        TREES, HEAPS, TRIES, GRAPHS, SHORTEST_PATHS, GREEDY, DP_BASICS,
        CP("cp-beginner-contests", "Beginner Checkpoint",
           "Solve Div. 2 A and B problems in live Codeforces rounds consistently and reach Pupil (1200+).")]),
    ("Contest Math", [
        B("number-theory", "Number Theory", "Core", "Primes, divisibility and arithmetic modulo a number.",
          c("modular-arithmetic", "Modular arithmetic"),
          c("primes-sieve", "Primes & the sieve of Eratosthenes"),
          c("gcd-extended-euclid", "GCD, LCM & extended Euclid"),
          c("fast-exponentiation", "Fast exponentiation & modular inverse"),
          c("matrix-exponentiation", "Matrix exponentiation", "Optional"),
          c("euler-totient", "Euler's totient function", "Optional"),
          c("chinese-remainder", "Chinese remainder theorem", "Optional")),
        B("combinatorics", "Combinatorics & Probability", "Core", "Count arrangements and compute expected values exactly.",
          c("counting-basics", "Counting: permutations & combinations"),
          c("binomial-coefficients", "Binomial coefficients modulo a prime"),
          c("inclusion-exclusion", "Inclusion-exclusion"),
          c("pigeonhole", "Pigeonhole principle"),
          c("expected-value", "Probability & expected value"),
          c("catalan-numbers", "Catalan numbers", "Optional")),
        B("game-theory", "Game Theory", "Core", "Decide who wins a game when both players play perfectly.",
          c("winning-losing-positions", "Winning & losing positions"),
          c("nim", "Nim"),
          c("sprague-grundy", "Sprague-Grundy theorem")),
        B("computational-geometry", "Computational Geometry", "Optional", "Points, lines and shapes with exact arithmetic.",
          c("vectors-cross-product", "Vectors & cross product"),
          c("convex-hull", "Convex hull"),
          c("line-sweep", "Line sweep"))]),
    ("Advanced Data Structures", [
        B("range-queries", "Range Queries", "Core", "Answer and update questions about subarrays fast.",
          c("sparse-table", "Sparse table"),
          c("fenwick-tree", "Fenwick tree (binary indexed tree)"),
          c("segment-tree", "Segment tree"),
          c("lazy-propagation", "Lazy propagation"),
          c("sqrt-decomposition", "Square-root decomposition", "Optional")),
        B("advanced-trees", "Advanced Tree Techniques", "Core", "Fast queries on trees and ordered sets.",
          c("lca-binary-lifting", "LCA & binary lifting"),
          c("euler-tour", "Euler tour on trees"),
          c("ordered-set-treap", "Ordered sets & treaps"),
          c("heavy-light-decomposition", "Heavy-light decomposition", "Optional"),
          c("centroid-decomposition", "Centroid decomposition", "Optional")),
        B("string-algorithms", "String Algorithms", "Core", "Match and compare strings in linear time.",
          c("string-hashing", "String hashing"),
          c("kmp-prefix-function", "KMP & prefix function"),
          c("z-function", "Z-function"),
          c("suffix-array", "Suffix array", "Optional"),
          c("aho-corasick", "Aho-Corasick", "Optional"))]),
    ("Advanced Graphs & DP", [
        B("advanced-graphs", "Advanced Graph Algorithms", "Core", "The graph techniques that separate mid-level from top contestants.",
          c("floyd-warshall", "Floyd-Warshall"),
          c("strongly-connected-components", "Strongly connected components (Tarjan, Kosaraju)"),
          c("bridges-articulation-points", "Bridges & articulation points"),
          c("max-flow-min-cut", "Max flow & min cut"),
          c("bipartite-matching", "Bipartite matching"),
          c("two-sat", "2-SAT", "Optional")),
        B("advanced-dp", "Advanced Dynamic Programming", "Core", "DP over bitmasks, digits, trees and intervals.",
          c("bitmask-dp", "Bitmask DP"),
          c("digit-dp", "Digit DP"),
          c("tree-dp", "DP on trees"),
          c("interval-dp", "Interval DP"),
          c("dp-optimizations", "DP optimizations (convex hull trick, divide & conquer)", "Optional")),
        CP("cp-intermediate-contests", "Intermediate Checkpoint",
           "Solve Div. 2 C and D problems regularly, finish most CSES sections and reach Specialist (1400+).")]),
    ("Contest Strategy", [
        B("problem-types", "Contest Problem Types", "Core", "The kinds of problems that need an idea rather than a known algorithm.",
          c("constructive-algorithms", "Constructive algorithms"),
          c("ad-hoc-observation", "Ad-hoc & observation problems"),
          c("interactive-problems", "Interactive problems"),
          c("meet-in-the-middle", "Meet in the middle", "Optional")),
        B("contest-strategy", "Contest Strategy", "Core", "The habits that turn knowledge into rating.",
          c("problem-ordering", "Reading all problems & choosing an order"),
          c("upsolving", "Upsolving after every contest"),
          c("stress-testing", "Stress testing with a brute-force checker"),
          c("virtual-contests", "Virtual contests"),
          c("contest-time-management", "Time & penalty management")),
        CP("cp-advanced-contests", "Advanced Checkpoint",
           "Reach Expert (1600+) on Codeforces, or compete in an ICPC regional with a team.")]),
  ]))

SHELF = dict(number=2, dir="02-computer-science", name="Computer Science", branches=BRANCHES)

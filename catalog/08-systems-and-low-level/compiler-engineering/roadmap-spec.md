# Compiler Engineering Roadmap

*Shelf 8: Systems & Low-Level · branch `compiler-engineering` · prefix `compiler`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Theory of computation and compiler basics are linked from Shelf 2, so the path starts from what you already know.
- A front end (lexer, parser, type checker) comes first; you need an AST before anything else.
- Building a tree-walking interpreter early gives quick results and teaches semantics before code generation.
- IR and optimisation come before code generation, because modern compilers do most of their work there.
- LLVM gets its own block since most production compiler jobs work on or with it.

---

## Stage 1: Foundations

### Parent Block: Compiler Theory
- **Block ID:** `block-compiler-cs-link`
- **Type:** Core
- **Description:** Taught in Computer Science Fundamentals.
- **Sub-blocks:**
  - `Theory of Computation` | **Sub-block ID:** `block-theory-of-computation` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `How Compilers Work` | **Sub-block ID:** `block-compilers-basics` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches

### Parent Block: Implementation Language
- **Block ID:** `block-compiler-language`
- **Type:** Choice
- **Description:** The language you will write compilers in.
- **Sub-blocks:**
  - `Rust` | **Sub-block ID:** `block-rust-programming` | **Status:** Recommended | **Linked block** | **Shared with:** 4 other branches
  - `Modern C++` | **Sub-block ID:** `block-modern-cpp` | **Status:** Recommended | **Linked block** | **Shared with:** 10 other branches
  - `OCaml` | **Sub-block ID:** `tool-ocaml` | **Status:** Alternative
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Optional | **Shared with:** 40 other branches

---

## Stage 2: Front End

### Parent Block: Lexing & Parsing
- **Block ID:** `block-compiler-frontend`
- **Type:** Core
- **Description:** Turn source text into a syntax tree.
- **Sub-blocks:**
  - `Writing a lexer` | **Sub-block ID:** `concept-lexer-implementation` | **Status:** Required
  - `Recursive descent & Pratt parsing` | **Sub-block ID:** `concept-recursive-descent-pratt` | **Status:** Required
  - `Parser generators (ANTLR, tree-sitter)` | **Sub-block ID:** `concept-parser-generators` | **Status:** Required
  - `Abstract syntax trees` | **Sub-block ID:** `concept-abstract-syntax-trees` | **Status:** Required | **Shared with:** 1 other branch
  - `Good error messages` | **Sub-block ID:** `concept-error-reporting` | **Status:** Required

### Parent Block: Semantic Analysis
- **Block ID:** `block-semantic-analysis`
- **Type:** Core
- **Description:** Check that a program makes sense.
- **Sub-blocks:**
  - `Symbol tables & scopes` | **Sub-block ID:** `concept-symbol-tables-scopes` | **Status:** Required
  - `Type checking & inference` | **Sub-block ID:** `concept-type-checking-inference` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-compiler-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a tree-walking interpreter for a small language (in the style of Crafting Interpreters), with good error messages.

---

## Stage 3: Middle & Back End

### Parent Block: IR & Optimisation
- **Block ID:** `block-ir-optimization`
- **Type:** Core
- **Description:** Represent programs so they can be improved.
- **Sub-blocks:**
  - `IR & SSA form` | **Sub-block ID:** `concept-intermediate-representations` | **Status:** Required
  - `Data-flow analysis` | **Sub-block ID:** `concept-dataflow-analysis` | **Status:** Required
  - `Classic optimisations (inlining, DCE, constant folding)` | **Sub-block ID:** `concept-classic-optimizations` | **Status:** Required

### Parent Block: Code Generation
- **Block ID:** `block-code-generation`
- **Type:** Core
- **Description:** Produce machine code from IR.
- **Sub-blocks:**
  - `Instruction selection` | **Sub-block ID:** `concept-instruction-selection` | **Status:** Required
  - `Register allocation` | **Sub-block ID:** `concept-register-allocation` | **Status:** Required
  - `Assembly language` | **Sub-block ID:** `tool-assembly` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: LLVM & MLIR
- **Block ID:** `block-llvm`
- **Type:** Core
- **Description:** The infrastructure most modern compilers build on.
- **Sub-blocks:**
  - `LLVM` | **Sub-block ID:** `tool-llvm` | **Status:** Required
  - `LLVM IR` | **Sub-block ID:** `concept-llvm-ir` | **Status:** Required
  - `Writing LLVM passes` | **Sub-block ID:** `concept-llvm-passes` | **Status:** Required
  - `MLIR` | **Sub-block ID:** `tool-mlir` | **Status:** Optional

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-compiler-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Compile your language to LLVM IR and produce native executables, with at least two of your own optimisation passes.

---

## Stage 4: Runtimes

### Parent Block: Runtimes & Virtual Machines
- **Block ID:** `block-language-runtimes`
- **Type:** Core
- **Description:** What runs alongside compiled code.
- **Sub-blocks:**
  - `Bytecode virtual machines` | **Sub-block ID:** `concept-bytecode-vms` | **Status:** Required
  - `Garbage collection` | **Sub-block ID:** `concept-garbage-collection` | **Status:** Required
  - `JIT compilation` | **Sub-block ID:** `concept-jit-compilation` | **Status:** Required
  - `Interpreters vs compilers` | **Sub-block ID:** `concept-interpreters-vs-compilers` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Compilers for AI
- **Block ID:** `block-ml-compilers`
- **Type:** Optional
- **Description:** Compilers that make models run fast.
- **Sub-blocks:**
  - `ML compilers (XLA, TVM, Triton)` | **Sub-block ID:** `concept-ml-compiler-concepts` | **Status:** Required
  - `Operator & kernel fusion` | **Sub-block ID:** `concept-kernel-fusion` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-compiler-advanced-projects`
- **Type:** Checkpoint
- **Description:** Add a bytecode VM with a garbage collector to your language, or contribute a fix to LLVM, GCC or a language compiler.

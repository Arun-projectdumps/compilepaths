"""Shelf 8: Systems & Low-Level.

Boundaries:
- Systems Programming = user-space software close to the OS (C, C++ or Rust, syscalls, concurrency, tooling).
- OS & Kernel Development = the Linux kernel, drivers and hobby operating systems.
- Compiler Engineering = lexers, parsers, IRs, optimisation, code generation and runtimes.
- High-Performance Computing = parallel programs on clusters (OpenMP, MPI, Slurm).
- GPU Programming = CUDA and its alternatives, for graphics-free compute and AI.
- Performance Engineering = measuring and improving speed across the stack.

Computer architecture, operating systems and concurrency are linked from Shelf 2 rather than repeated.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import CLI, VCS
from shelves.s04_data import PYTHON
from shelves.s07_cybersecurity import C_PROG, ASSEMBLY
from shelves.s06_devops_cloud_and_infrastructure import LINUX

# ---------- shared systems blocks ----------
CPP = B("modern-cpp", "Modern C++", "Core", "C++ as it is written today: safe, fast and expressive.",
    t("cpp", "C++"),
    c("raii-smart-pointers", "RAII & smart pointers"),
    c("move-semantics", "Move semantics"),
    c("cpp-templates", "Templates & concepts"),
    c("cpp-stl", "C++ STL (vector, set, map, priority_queue)"),
    c("cpp-concurrency", "Threads, atomics & futures"),
    t("make-cmake", "Make & CMake"))
RUST = B("rust-programming", "Rust", "Core", "Memory safety without a garbage collector.",
    t("rust", "Rust"),
    c("ownership-borrowing", "Ownership & borrowing"),
    c("lifetimes", "Lifetimes"),
    c("traits-generics-rust", "Traits & generics"),
    c("rust-error-handling", "Error handling with Result"),
    c("unsafe-rust", "Unsafe Rust & FFI", "Optional"),
    t("cargo", "Cargo"))
CS_SYSTEMS_LINK = B("systems-cs-link", "How Computers Run Code", "Core", "Taught in full in Computer Science Fundamentals.",
    L("computer-architecture", "Computer Architecture"),
    L("operating-systems", "Operating Systems"),
    L("concurrency", "Concurrency"))
NATIVE_DEBUGGING = B("native-debugging", "Debugging & Tooling", "Core", "Find bugs in native code quickly.",
    t("gdb-lldb", "GDB / LLDB"),
    t("sanitizers-valgrind", "Sanitizers & Valgrind"),
    c("core-dumps", "Core dumps"),
    t("strace-ltrace", "strace & ltrace"))
PERF_TOOLS = B("profiling-tools", "Profiling Tools", "Core", "Measure where time and memory go.",
    t("linux-perf", "Linux perf"),
    c("flame-graphs", "Flame graphs"),
    t("ebpf", "eBPF tools (bpftrace)"),
    c("performance-profiling", "Performance profiling"))
PARALLEL_CONCEPTS = B("parallel-computing-concepts", "Parallel Computing Concepts", "Core", "How work is split across cores and machines.",
    c("amdahl-gustafson", "Amdahl's & Gustafson's laws"),
    c("shared-vs-distributed-memory", "Shared vs distributed memory"),
    c("memory-hierarchy-caches", "Memory hierarchy & caches"),
    c("vectorization-simd", "Vectorization & SIMD"),
    c("load-balancing-parallel", "Load balancing & synchronization"))
GPU_ARCH = B("gpu-architecture", "GPU Architecture", "Core", "How a GPU runs thousands of threads.",
    c("simt-warps", "SIMT, warps & threads"),
    c("gpu-memory-hierarchy", "GPU memory hierarchy"),
    c("occupancy", "Occupancy & latency hiding"))
CUDA = B("cuda-programming", "CUDA Programming", "Core", "Write and launch your own GPU kernels.",
    t("cuda", "CUDA"),
    c("kernels-grids-blocks", "Kernels, grids & blocks"),
    c("shared-memory-tiling", "Shared memory & tiling"),
    c("cuda-streams", "Streams & asynchronous execution"))
NUMERICAL = B("numerical-methods", "Numerical Methods", "Core", "Compute correct answers with finite-precision numbers.",
    c("floating-point-precision", "Floating-point precision & stability"),
    c("numerical-linear-algebra", "Numerical linear algebra"),
    t("blas-lapack", "BLAS & LAPACK"))
ROOFLINE = c("roofline-model", "Roofline model")

BRANCHES = []

# ---------- 1. Systems Programming ----------
BRANCHES.append(dict(slug="systems-programming", name="Systems Programming", prefix="sysprog",
  notes=[
    "C comes first because operating system interfaces are defined in C; Rust follows as the modern language for larger systems, with C++ linked as optional.",
    "How computers run code is linked from Computer Science Fundamentals instead of repeated.",
    "OS interfaces (syscalls, files, processes) come before concurrency and networking, which build on them.",
    "Debugging and tooling are core from the middle of the path, since native bugs are hard to find without them.",
    "C, C++ and Rust are shared blocks with the rest of the shelf and with Shelf 7."],
  stages=[
    ("Foundations", [CS_SYSTEMS_LINK, LINUX, CLI, VCS]),
    ("Systems Languages", [
        C_PROG, RUST,
        B("sysprog-cpp-link", "C++ for Systems", "Optional", "Taught in full in the HPC and GPU branches; common in existing systems code.",
          L("modern-cpp", "Modern C++")),
        CP("sysprog-beginner-projects", "Beginner Project Ideas",
           "Write your own versions of small Unix tools (cat, wc, grep) in C, with proper error handling.")]),
    ("Working with the OS", [
        B("os-interfaces", "OS Interfaces", "Core", "Talk to the operating system directly.",
          c("system-calls", "System calls"),
          c("posix-apis", "POSIX APIs (files, processes, signals)"),
          c("ipc", "Inter-process communication"),
          c("memory-mapping", "Memory mapping (mmap)")),
        B("systems-concurrency", "Concurrency in Practice", "Core", "Write correct, fast multithreaded code.",
          c("atomics-memory-ordering", "Atomics & memory ordering"),
          c("async-io", "Asynchronous I/O (epoll, io_uring)"),
          c("lock-free-structures", "Lock-free data structures", "Optional")),
        B("network-programming", "Network Programming", "Core", "Build servers and clients from sockets up.",
          c("ports-sockets", "Ports, sockets & TCP/UDP"),
          c("socket-programming", "Socket programming"),
          c("event-loop", "The event loop")),
        NATIVE_DEBUGGING,
        CP("sysprog-intermediate-projects", "Intermediate Project Ideas",
           "Build a multithreaded HTTP server or a key-value store in C, Rust or C++, and test it under load.")]),
    ("Building Real Systems", [
        B("build-and-libraries", "Builds, Libraries & Linking", "Core", "Package native code for others to use.",
          c("compilation-linking", "Compiling, linking & loading"),
          c("static-dynamic-libraries", "Static & dynamic libraries"),
          t("make-cmake", "Make & CMake")),
        PERF_TOOLS,
        CP("sysprog-advanced-projects", "Advanced Project Ideas",
           "Write a memory allocator or a small database storage engine, then profile and optimise it with perf and flame graphs.")]),
  ]))

# ---------- 2. OS & Kernel Development ----------
BRANCHES.append(dict(slug="operating-system-and-kernel-development", name="Operating System & Kernel Development", prefix="kernel",
  notes=[
    "C, assembly and computer architecture come first; a kernel is C talking directly to hardware.",
    "Kernel modules come before subsystems, because they are the safe way to start running your own kernel code.",
    "Device drivers have their own stage, since most kernel jobs are driver work.",
    "Contributing upstream is a stage of its own: the kernel has its own workflow, review culture and coding style.",
    "Writing a hobby OS is optional but the best way to understand everything else on this path."],
  stages=[
    ("Foundations", [CS_SYSTEMS_LINK, C_PROG, ASSEMBLY, LINUX]),
    ("Into the Kernel", [
        B("linux-kernel-basics", "Linux Kernel Basics", "Core", "Build, boot and extend the kernel.",
          c("kernel-architecture", "Kernel architecture (monolithic vs microkernel)"),
          c("kernel-build-boot", "Building & booting a kernel"),
          c("kernel-modules", "Kernel modules"),
          t("qemu", "QEMU")),
        CP("kernel-beginner-projects", "Beginner Project Ideas",
           "Build and boot your own kernel in QEMU, then write a module that exposes a file in /proc.")]),
    ("Kernel Subsystems", [
        B("kernel-subsystems", "Kernel Subsystems", "Core", "How the kernel manages CPUs, memory and files.",
          c("scheduler-internals", "Scheduler internals"),
          c("memory-management-internals", "Memory management internals"),
          c("vfs", "Virtual file system (VFS)"),
          c("interrupts", "Interrupts & exceptions"),
          c("kernel-locking", "Spinlocks, RCU & kernel locking")),
        B("device-drivers", "Device Drivers", "Core", "Make hardware work with the operating system.",
          c("char-block-drivers", "Character & block drivers"),
          c("device-tree", "Device tree"),
          c("dma", "DMA"),
          c("driver-model", "The Linux driver model")),
        CP("kernel-intermediate-projects", "Intermediate Project Ideas",
           "Write a character device driver for a virtual or simple real device, with proper locking and error handling.")]),
    ("Working on the Kernel", [
        B("kernel-debugging", "Kernel Debugging & Tracing", "Core", "Find bugs where normal debuggers cannot go.",
          c("printk-ftrace", "printk & ftrace"),
          t("ebpf", "eBPF tools (bpftrace)"),
          c("kernel-crash-debugging", "Kernel debugging (kgdb, crash dumps)")),
        B("upstream-contribution", "Contributing Upstream", "Core", "Get your patches into the mainline kernel.",
          c("kernel-patch-workflow", "Sending patches to mailing lists"),
          c("kernel-coding-style", "Kernel coding style & review"),
          t("git", "Git")),
        B("rust-for-linux", "Rust in the Kernel", "Optional", "The kernel's second language.",
          L("rust-programming", "Rust"),
          c("rust-for-linux-concepts", "Rust for Linux"))]),
    ("Going Further", [
        B("hobby-os", "Writing a Hobby OS", "Optional", "Build an operating system from scratch.",
          c("bootloaders", "Bootloaders & boot process"),
          c("paging-setup", "Paging & memory setup"),
          c("osdev-interrupts-drivers", "Interrupts & simple drivers from scratch")),
        CP("kernel-advanced-projects", "Advanced Project Ideas",
           "Get a patch accepted into the Linux kernel, or write a hobby OS that boots, schedules processes and reads a file system.")]),
  ]))

# ---------- 3. Compiler Engineering ----------
BRANCHES.append(dict(slug="compiler-engineering", name="Compiler Engineering", prefix="compiler",
  notes=[
    "Theory of computation and compiler basics are linked from Shelf 2, so the path starts from what you already know.",
    "A front end (lexer, parser, type checker) comes first; you need an AST before anything else.",
    "Building a tree-walking interpreter early gives quick results and teaches semantics before code generation.",
    "IR and optimisation come before code generation, because modern compilers do most of their work there.",
    "LLVM gets its own block since most production compiler jobs work on or with it."],
  stages=[
    ("Foundations", [
        B("compiler-cs-link", "Compiler Theory", "Core", "Taught in Computer Science Fundamentals.",
          L("theory-of-computation", "Theory of Computation"),
          L("compilers-basics", "How Compilers Work"),
          L("computer-architecture", "Computer Architecture")),
        B("compiler-language", "Implementation Language", "Choice", "The language you will write compilers in.",
          L("rust-programming", "Rust", "Recommended"),
          L("modern-cpp", "Modern C++", "Recommended"),
          t("ocaml", "OCaml", "Alternative"),
          t("python", "Python", "Optional"))]),
    ("Front End", [
        B("compiler-frontend", "Lexing & Parsing", "Core", "Turn source text into a syntax tree.",
          c("lexer-implementation", "Writing a lexer"),
          c("recursive-descent-pratt", "Recursive descent & Pratt parsing"),
          c("parser-generators", "Parser generators (ANTLR, tree-sitter)"),
          c("abstract-syntax-trees", "Abstract syntax trees"),
          c("error-reporting", "Good error messages")),
        B("semantic-analysis", "Semantic Analysis", "Core", "Check that a program makes sense.",
          c("symbol-tables-scopes", "Symbol tables & scopes"),
          c("type-checking-inference", "Type checking & inference")),
        CP("compiler-beginner-projects", "Beginner Project Ideas",
           "Build a tree-walking interpreter for a small language (in the style of Crafting Interpreters), with good error messages.")]),
    ("Middle & Back End", [
        B("ir-optimization", "IR & Optimisation", "Core", "Represent programs so they can be improved.",
          c("intermediate-representations", "IR & SSA form"),
          c("dataflow-analysis", "Data-flow analysis"),
          c("classic-optimizations", "Classic optimisations (inlining, DCE, constant folding)")),
        B("code-generation", "Code Generation", "Core", "Produce machine code from IR.",
          c("instruction-selection", "Instruction selection"),
          c("register-allocation", "Register allocation"),
          t("assembly", "Assembly language")),
        B("llvm", "LLVM & MLIR", "Core", "The infrastructure most modern compilers build on.",
          t("llvm", "LLVM"),
          c("llvm-ir", "LLVM IR"),
          c("llvm-passes", "Writing LLVM passes"),
          t("mlir", "MLIR", "Optional")),
        CP("compiler-intermediate-projects", "Intermediate Project Ideas",
           "Compile your language to LLVM IR and produce native executables, with at least two of your own optimisation passes.")]),
    ("Runtimes", [
        B("language-runtimes", "Runtimes & Virtual Machines", "Core", "What runs alongside compiled code.",
          c("bytecode-vms", "Bytecode virtual machines"),
          c("garbage-collection", "Garbage collection"),
          c("jit-compilation", "JIT compilation"),
          c("interpreters-vs-compilers", "Interpreters vs compilers")),
        B("ml-compilers", "Compilers for AI", "Optional", "Compilers that make models run fast.",
          c("ml-compiler-concepts", "ML compilers (XLA, TVM, Triton)"),
          c("kernel-fusion", "Operator & kernel fusion")),
        CP("compiler-advanced-projects", "Advanced Project Ideas",
           "Add a bytecode VM with a garbage collector to your language, or contribute a fix to LLVM, GCC or a language compiler.")]),
  ]))

# ---------- 4. High-Performance Computing ----------
BRANCHES.append(dict(slug="high-performance-computing", name="High-Performance Computing", prefix="hpc",
  notes=[
    "Computer architecture and C/C++ come first: HPC performance comes from understanding the hardware.",
    "Parallel computing concepts come before tools, so you can predict whether parallelism will help.",
    "Shared-memory parallelism (OpenMP) comes before distributed memory (MPI), as it is simpler to reason about.",
    "Clusters and job schedulers are core, because real HPC runs on shared supercomputers.",
    "GPU programming is linked from its own branch."],
  stages=[
    ("Foundations", [CS_SYSTEMS_LINK, LINUX, C_PROG, CPP, NUMERICAL]),
    ("Parallel Programming", [
        PARALLEL_CONCEPTS,
        B("openmp", "Shared-Memory Parallelism", "Core", "Use every core on one machine.",
          t("openmp", "OpenMP"),
          c("parallel-loops-reductions", "Parallel loops & reductions"),
          c("false-sharing", "False sharing & NUMA")),
        B("mpi", "Distributed-Memory Parallelism", "Core", "Use many machines together.",
          t("mpi", "MPI"),
          c("point-to-point-mpi", "Point-to-point communication"),
          c("collective-communication", "Collective communication"),
          c("domain-decomposition", "Domain decomposition")),
        CP("hpc-beginner-projects", "Beginner Project Ideas",
           "Parallelise a heat-diffusion or N-body simulation with OpenMP, then MPI, and plot the speed-up against Amdahl's law.")]),
    ("Clusters & Performance", [
        B("hpc-clusters", "HPC Clusters", "Core", "Run jobs on shared supercomputers.",
          t("slurm", "Slurm"),
          c("parallel-file-systems", "Parallel file systems (Lustre)"),
          c("hpc-containers", "HPC containers (Apptainer)"),
          c("modules-spack", "Software environments (modules, Spack)")),
        B("hpc-performance", "HPC Performance Analysis", "Core", "Find what limits a parallel program.",
          ROOFLINE,
          c("scaling-studies", "Strong & weak scaling studies"),
          c("performance-profiling", "Performance profiling")),
        B("hpc-gpu-link", "GPU Computing", "Core", "Taught in full in the GPU Programming branch.",
          L("cuda-programming", "CUDA Programming")),
        CP("hpc-intermediate-projects", "Intermediate Project Ideas",
           "Run a scaling study of your MPI code on a real cluster (e.g. a university machine), with a performance report.")]),
    ("Going Further", [
        B("hpc-languages", "Other HPC Languages", "Optional", "Languages common in scientific HPC codes.",
          t("fortran", "Fortran"),
          t("julia", "Julia")),
        B("hpc-ai", "HPC for AI", "Optional", "Train large models on clusters.",
          c("distributed-training", "Distributed & multi-GPU training"),
          c("hpc-interconnects", "Interconnects (InfiniBand, NVLink)")),
        CP("hpc-advanced-projects", "Advanced Project Ideas",
           "Optimise a real scientific code (or a benchmark like HPCG) on a cluster and document each speed-up with evidence.")]),
  ]))

# ---------- 5. GPU Programming ----------
BRANCHES.append(dict(slug="gpu-programming", name="GPU Programming", prefix="gpu",
  notes=[
    "C++ and computer architecture come first; CUDA is C++ with a different machine underneath.",
    "GPU architecture comes before writing kernels, because fast GPU code follows directly from how warps and memory work.",
    "CUDA is the main path; ROCm, SYCL, Triton and Metal are alternatives taught as variations on it.",
    "Optimisation and profiling have their own stage, since a naive GPU kernel is often slower than the CPU.",
    "GPU programming for AI closes the path, as it is where most GPU programming jobs are today."],
  stages=[
    ("Foundations", [CS_SYSTEMS_LINK, CPP, PARALLEL_CONCEPTS]),
    ("GPU Basics", [
        GPU_ARCH, CUDA,
        CP("gpu-beginner-projects", "Beginner Project Ideas",
           "Write CUDA kernels for vector add, matrix multiply and a reduction, and compare each with a CPU version.")]),
    ("Optimisation", [
        B("gpu-optimization", "GPU Optimisation", "Core", "Make kernels approach the hardware's limits.",
          c("memory-coalescing", "Memory coalescing"),
          c("warp-divergence", "Warp divergence"),
          ROOFLINE,
          t("nsight", "Nsight profilers")),
        B("gpu-libraries", "GPU Libraries", "Core", "Use the fast building blocks that already exist.",
          t("cublas-cudnn", "cuBLAS & cuDNN"),
          t("thrust-cub", "Thrust / CUB")),
        CP("gpu-intermediate-projects", "Intermediate Project Ideas",
           "Optimise a tiled matrix multiply step by step to within a known fraction of cuBLAS, documenting each step with Nsight.")]),
    ("Beyond CUDA & AI", [
        B("gpu-alternatives", "Other GPU Platforms", "Core", "Write GPU code beyond NVIDIA's stack.",
          t("rocm-hip", "ROCm / HIP", "Alternative"),
          t("sycl-opencl", "SYCL / OpenCL", "Alternative"),
          t("triton", "Triton", "Recommended"),
          t("metal-compute", "Metal compute", "Optional")),
        B("gpu-for-ai", "GPU Programming for AI", "Core", "Write the kernels that run modern models.",
          c("ml-kernels", "Writing ML kernels (matmul, attention)"),
          c("kernel-fusion", "Operator & kernel fusion"),
          c("gpus-training", "Training on GPUs")),
        B("gpu-graphics-link", "GPU Graphics", "Optional", "Taught in the Graphics Programming branch.",
          L("rendering-pipeline", "The Rendering Pipeline")),
        CP("gpu-advanced-projects", "Advanced Project Ideas",
           "Write a fused attention kernel in CUDA or Triton and benchmark it against a library implementation.")]),
  ]))

# ---------- 6. Performance Engineering ----------
BRANCHES.append(dict(slug="performance-engineering", name="Performance Engineering", prefix="perf",
  notes=[
    "Methodology comes first: most performance work fails by measuring the wrong thing or guessing.",
    "Computer architecture and operating systems are linked from Shelf 2; performance is how those layers behave under load.",
    "Profiling tools come before optimisation techniques, so every change is driven by evidence.",
    "The path covers CPU, memory, I/O, network and application levels, because bottlenecks move as you fix them.",
    "Web performance and load testing are shared with Shelf 1 and SRE."],
  stages=[
    ("Foundations", [CS_SYSTEMS_LINK, LINUX,
        B("perf-language", "Performance Language", "Choice", "The language you will most often optimise.",
          L("c-programming", "C Programming", "Alternative"),
          L("modern-cpp", "Modern C++", "Alternative"),
          L("rust-programming", "Rust", "Alternative"),
          t("java", "Java", "Alternative"),
          t("go", "Go", "Alternative"))]),
    ("Measuring", [
        B("perf-methodology", "Performance Methodology", "Core", "Measure the right thing, the right way.",
          c("perf-methods", "Performance methods (USE, RED)"),
          c("benchmarking", "Benchmarking correctly"),
          c("latency-throughput", "Latency, throughput & percentiles")),
        PERF_TOOLS,
        CP("perf-beginner-projects", "Beginner Project Ideas",
           "Benchmark and profile a slow program, find the hotspot with a flame graph, fix it, and show before-and-after numbers.")]),
    ("Optimising", [
        B("cpu-memory-performance", "CPU & Memory Performance", "Core", "Make code fit the hardware.",
          c("memory-hierarchy-caches", "Memory hierarchy & caches"),
          c("cache-friendly-data", "Cache-friendly data layout"),
          c("branch-prediction", "Branch prediction"),
          c("vectorization-simd", "Vectorization & SIMD"),
          c("allocation-gc-tuning", "Allocation & garbage collection tuning")),
        B("system-performance", "System Performance", "Core", "Tune I/O, networks and the kernel.",
          c("storage-io", "Disks, storage & I/O"),
          c("network-performance", "Network performance tuning"),
          c("kernel-tuning", "Kernel & OS tuning")),
        B("application-performance", "Application Performance", "Core", "Speed up whole services and apps.",
          c("load-testing", "Load testing"),
          c("query-planner", "Query planner & execution plans"),
          L("web-performance", "Web Performance"),
          c("caching-strategies", "Caching strategies")),
        CP("perf-intermediate-projects", "Intermediate Project Ideas",
           "Take a web service from load test to fix: find the bottleneck at each layer and raise its throughput measurably.")]),
    ("Going Further", [
        B("perf-culture", "Performance in Teams", "Optional", "Keep software fast after you leave.",
          c("performance-budgets", "Performance budgets"),
          c("continuous-benchmarking", "Continuous benchmarking in CI"),
          c("capacity-planning", "Capacity planning")),
        CP("perf-advanced-projects", "Advanced Project Ideas",
           "Contribute a measured performance improvement to an open-source project, with benchmarks reviewers can rerun.")]),
  ]))

SHELF = dict(number=8, dir="08-systems-and-low-level", name="Systems & Low-Level", branches=BRANCHES)

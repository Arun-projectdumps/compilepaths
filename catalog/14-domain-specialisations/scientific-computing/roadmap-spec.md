# Scientific Computing Roadmap

*Shelf 14: Domain Specialisations · branch `scientific-computing` · prefix `scicomp`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Python and the scientific Python stack come first; they are the default tools across most sciences.
- Numerical methods are shared with HPC: accuracy and stability matter before speed.
- Simulation methods (ODEs, PDEs, Monte Carlo) are the core of the branch.
- Reproducibility is a full block, because results that cannot be rerun are not science.
- HPC and faster languages (C++, Julia, Fortran) come last, once a code is correct and needs to scale.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Mathematics for ML
- **Block ID:** `block-math-for-ml`
- **Type:** Core
- **Description:** The maths that machine learning is built on.
- **Shared with:** ds, ml, dl, cv, rl, air, quant
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

---

## Stage 2: Scientific Python

### Parent Block: Scientific Python Stack
- **Block ID:** `block-scientific-python`
- **Type:** Core
- **Description:** The libraries most scientific code is built on.
- **Sub-blocks:**
  - `NumPy` | **Sub-block ID:** `tool-numpy` | **Status:** Required | **Shared with:** 4 other branches
  - `SciPy` | **Sub-block ID:** `tool-scipy` | **Status:** Required
  - `Matplotlib & seaborn` | **Sub-block ID:** `tool-matplotlib-seaborn` | **Status:** Required | **Shared with:** 3 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Numerical Methods
- **Block ID:** `block-numerical-methods`
- **Type:** Core
- **Description:** Compute correct answers with finite-precision numbers.
- **Shared with:** hpc
- **Sub-blocks:**
  - `Floating-point precision & stability` | **Sub-block ID:** `concept-floating-point-precision` | **Status:** Required | **Shared with:** 1 other branch
  - `Numerical linear algebra` | **Sub-block ID:** `concept-numerical-linear-algebra` | **Status:** Required | **Shared with:** 1 other branch
  - `BLAS & LAPACK` | **Sub-block ID:** `tool-blas-lapack` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-scicomp-beginner-projects`
- **Type:** Checkpoint
- **Description:** Simulate a pendulum or orbit with an ODE solver, check energy conservation and plot the error against step size.

---

## Stage 3: Simulation & Modelling

### Parent Block: Simulation Methods
- **Block ID:** `block-simulation-methods`
- **Type:** Core
- **Description:** Model physical systems on a computer.
- **Sub-blocks:**
  - `ODEs & PDEs` | **Sub-block ID:** `concept-odes-pdes` | **Status:** Required
  - `Finite difference & finite element methods` | **Sub-block ID:** `concept-finite-difference-element` | **Status:** Required
  - `Monte Carlo methods` | **Sub-block ID:** `concept-monte-carlo` | **Status:** Required
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Scientific Data
- **Block ID:** `block-scientific-data`
- **Type:** Core
- **Description:** Store and visualise large scientific datasets.
- **Sub-blocks:**
  - `HDF5 & NetCDF` | **Sub-block ID:** `concept-hdf5-netcdf` | **Status:** Required
  - `ParaView` | **Sub-block ID:** `tool-paraview` | **Status:** Optional

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-scicomp-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Solve the heat or wave equation with finite differences, validate against an analytic solution and visualise it.

---

## Stage 4: Reproducibility & Scale

### Parent Block: Reproducible Research
- **Block ID:** `block-reproducible-research`
- **Type:** Core
- **Description:** Make results others can rerun.
- **Sub-blocks:**
  - `Reproducible workflows & environments` | **Sub-block ID:** `concept-reproducible-workflows` | **Status:** Required
  - `Conda` | **Sub-block ID:** `tool-conda` | **Status:** Required
  - `Testing research software` | **Sub-block ID:** `concept-research-software-testing` | **Status:** Required

### Parent Block: Faster Scientific Code
- **Block ID:** `block-faster-scientific-code`
- **Type:** Choice
- **Description:** A compiled language for performance-critical parts.
- **Sub-blocks:**
  - `Modern C++` | **Sub-block ID:** `block-modern-cpp` | **Status:** Alternative | **Linked block** | **Shared with:** 10 other branches
  - `Julia` | **Sub-block ID:** `tool-julia` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Fortran` | **Sub-block ID:** `tool-fortran` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Numba` | **Sub-block ID:** `tool-numba` | **Status:** Alternative

### Parent Block: Running at Scale
- **Block ID:** `block-scicomp-hpc-link`
- **Type:** Optional
- **Description:** Taught in full in the High-Performance Computing branch.
- **Sub-blocks:**
  - `HPC Clusters` | **Sub-block ID:** `block-hpc-clusters` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Distributed-Memory Parallelism` | **Sub-block ID:** `block-mpi` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Scientific Machine Learning
- **Block ID:** `block-scientific-ml`
- **Type:** Optional
- **Description:** ML combined with physical models.
- **Sub-blocks:**
  - `Physics-informed neural networks` | **Sub-block ID:** `concept-physics-informed-ml` | **Status:** Required
  - `Surrogate models` | **Sub-block ID:** `concept-surrogate-models` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-scicomp-advanced-projects`
- **Type:** Checkpoint
- **Description:** Package a simulation as a tested, documented, reproducible project and scale one run up on a cluster.

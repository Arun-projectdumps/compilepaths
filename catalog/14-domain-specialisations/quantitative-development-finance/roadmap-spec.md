# Quantitative Development (Finance) Roadmap

*Shelf 14: Domain Specialisations · branch `quantitative-development-finance` · prefix `quant`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Maths, probability and statistics come first; quantitative finance is applied probability.
- Finance basics come before strategies, so you know what instruments and risks you are modelling.
- Backtesting has its own stage, because most strategies that look good fail from look-ahead bias or overfitting.
- C++ and low-latency systems are core for quant developers, who build the trading systems, not only the models.
- This is a career roadmap, not investment advice.

---

## Stage 1: Foundations

### Parent Block: Mathematics for ML
- **Block ID:** `block-math-for-ml`
- **Type:** Core
- **Description:** The maths that machine learning is built on.
- **Shared with:** ds, ml, dl, cv, rl, air, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** da, ds, ml, nlp, uxr, bioinfo
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Data Wrangling in Python
- **Block ID:** `block-data-wrangling-python`
- **Type:** Core
- **Description:** Load, clean and reshape data in code.
- **Shared with:** da, ds, ml
- **Sub-blocks:**
  - `NumPy` | **Sub-block ID:** `tool-numpy` | **Status:** Required | **Shared with:** 4 other branches
  - `pandas` | **Sub-block ID:** `tool-pandas` | **Status:** Recommended | **Shared with:** 3 other branches
  - `Polars` | **Sub-block ID:** `tool-polars` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Data cleaning (missing values, duplicates, types)` | **Sub-block ID:** `concept-data-cleaning` | **Status:** Required | **Shared with:** 3 other branches
  - `Reshaping & merging data` | **Sub-block ID:** `concept-reshaping-merging` | **Status:** Required | **Shared with:** 3 other branches
  - `File formats (CSV, JSON, Parquet)` | **Sub-block ID:** `concept-data-file-formats` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Finance

### Parent Block: Markets & Instruments
- **Block ID:** `block-finance-basics`
- **Type:** Core
- **Description:** What is traded and how prices behave.
- **Sub-blocks:**
  - `Markets & instruments (equities, bonds, derivatives)` | **Sub-block ID:** `concept-markets-instruments` | **Status:** Required
  - `Options & pricing (Black-Scholes)` | **Sub-block ID:** `concept-options-pricing` | **Status:** Required
  - `Risk & return` | **Sub-block ID:** `concept-risk-return` | **Status:** Required
  - `Stochastic calculus` | **Sub-block ID:** `concept-stochastic-calculus` | **Status:** Optional

### Parent Block: Market Data
- **Block ID:** `block-market-data`
- **Type:** Core
- **Description:** The data that strategies and risk models run on.
- **Sub-blocks:**
  - `Market & tick data` | **Sub-block ID:** `concept-market-data-types` | **Status:** Required
  - `Time series analysis` | **Sub-block ID:** `concept-time-series-analysis` | **Status:** Required | **Shared with:** 1 other branch
  - `Data cleaning (missing values, duplicates, types)` | **Sub-block ID:** `concept-data-cleaning` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-quant-beginner-projects`
- **Type:** Checkpoint
- **Description:** Price options with Black-Scholes and Monte Carlo in Python, and compare the results with market prices.

---

## Stage 3: Research & Backtesting

### Parent Block: Backtesting
- **Block ID:** `block-backtesting`
- **Type:** Core
- **Description:** Test ideas on history without fooling yourself.
- **Sub-blocks:**
  - `Backtesting` | **Sub-block ID:** `concept-backtesting-concepts` | **Status:** Required
  - `Overfitting & look-ahead bias` | **Sub-block ID:** `concept-backtest-pitfalls` | **Status:** Required
  - `Backtesting libraries (vectorbt, Backtrader)` | **Sub-block ID:** `tool-backtesting-libraries` | **Status:** Required

### Parent Block: Strategies & Portfolios
- **Block ID:** `block-strategies-portfolios`
- **Type:** Core
- **Description:** Common approaches and how they are combined.
- **Sub-blocks:**
  - `Strategy types (momentum, mean reversion, statistical arbitrage)` | **Sub-block ID:** `concept-strategy-types` | **Status:** Required
  - `Portfolio optimisation` | **Sub-block ID:** `concept-portfolio-optimization` | **Status:** Required
  - `Risk management (VaR, drawdowns)` | **Sub-block ID:** `concept-risk-management-quant` | **Status:** Required

### Parent Block: Machine Learning in Finance
- **Block ID:** `block-quant-ml-link`
- **Type:** Optional
- **Description:** Taught in full in the Machine Learning branch.
- **Sub-blocks:**
  - `Machine Learning Fundamentals` | **Sub-block ID:** `block-ml-fundamentals` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-quant-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Backtest a simple strategy correctly (out-of-sample, costs included) and write up why it would or would not work.

---

## Stage 4: Trading Systems

### Parent Block: Modern C++
- **Block ID:** `block-modern-cpp`
- **Type:** Core
- **Description:** C++ as it is written today: safe, fast and expressive.
- **Shared with:** sysprog, compiler, hpc, gpu, perf, gamedev, graphics, robotics, autonomous, scicomp
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `RAII & smart pointers` | **Sub-block ID:** `concept-raii-smart-pointers` | **Status:** Required | **Shared with:** 5 other branches
  - `Move semantics` | **Sub-block ID:** `concept-move-semantics` | **Status:** Required | **Shared with:** 5 other branches
  - `Templates & concepts` | **Sub-block ID:** `concept-cpp-templates` | **Status:** Required | **Shared with:** 5 other branches
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Threads, atomics & futures` | **Sub-block ID:** `concept-cpp-concurrency` | **Status:** Required | **Shared with:** 5 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Trading Systems
- **Block ID:** `block-trading-systems`
- **Type:** Core
- **Description:** Build fast, reliable systems that trade.
- **Sub-blocks:**
  - `Market microstructure & order books` | **Sub-block ID:** `concept-market-microstructure` | **Status:** Required
  - `Low-latency systems` | **Sub-block ID:** `concept-low-latency-systems` | **Status:** Required
  - `Regulation & compliance basics` | **Sub-block ID:** `concept-trading-regulation` | **Status:** Required

### Parent Block: Quant Interviews
- **Block ID:** `block-quant-careers`
- **Type:** Optional
- **Description:** What quant firms test for.
- **Sub-blocks:**
  - `Probability puzzles & brainteasers` | **Sub-block ID:** `concept-quant-interview-prep` | **Status:** Required
  - `Complexity Analysis` | **Sub-block ID:** `block-complexity-analysis` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-quant-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a C++ order book and matching engine, measure its latency, and connect a simple strategy to it in simulation.

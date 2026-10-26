# Quantum Computing Roadmap

*Shelf 12: Emerging Tech · branch `quantum-computing` · prefix `quantum`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Linear algebra and complex numbers come first: quantum states are vectors and gates are matrices.
- Qubits, gates and circuits come before algorithms, so algorithms read as circuits you can run.
- A quantum SDK is used from the start; simulators and free cloud hardware make it hands-on.
- Hardware, noise and error correction are a full stage, because today's machines are noisy and that shapes what is possible.
- Post-quantum cryptography is linked from the Cryptography branch as the main security impact.

---

## Stage 1: Mathematical Foundations

### Parent Block: Mathematics for Quantum Computing
- **Block ID:** `block-quantum-math`
- **Type:** Core
- **Description:** The maths quantum mechanics is written in.
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Complex numbers` | **Sub-block ID:** `concept-complex-numbers` | **Status:** Required
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Tensor products` | **Sub-block ID:** `concept-tensor-products` | **Status:** Required

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

---

## Stage 2: Quantum Basics

### Parent Block: Qubits & Circuits
- **Block ID:** `block-quantum-basics`
- **Type:** Core
- **Description:** The building blocks of quantum computation.
- **Sub-blocks:**
  - `Qubits & superposition` | **Sub-block ID:** `concept-qubits-superposition` | **Status:** Required
  - `Entanglement` | **Sub-block ID:** `concept-entanglement` | **Status:** Required
  - `Measurement` | **Sub-block ID:** `concept-quantum-measurement` | **Status:** Required
  - `Quantum gates & circuits` | **Sub-block ID:** `concept-quantum-gates-circuits` | **Status:** Required

### Parent Block: Quantum SDKs
- **Block ID:** `block-quantum-sdks`
- **Type:** Choice
- **Description:** Write and run quantum programs.
- **Sub-blocks:**
  - `Qiskit` | **Sub-block ID:** `tool-qiskit` | **Status:** Recommended
  - `Cirq` | **Sub-block ID:** `tool-cirq` | **Status:** Alternative
  - `PennyLane` | **Sub-block ID:** `tool-pennylane` | **Status:** Alternative

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-quantum-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build and run Bell-state, teleportation and Deutsch-Jozsa circuits on a simulator and on free cloud hardware.

---

## Stage 3: Algorithms

### Parent Block: Quantum Algorithms
- **Block ID:** `block-quantum-algorithms`
- **Type:** Core
- **Description:** Where quantum computers can beat classical ones.
- **Sub-blocks:**
  - `Grover's search` | **Sub-block ID:** `concept-grover` | **Status:** Required
  - `Quantum Fourier transform` | **Sub-block ID:** `concept-quantum-fourier-transform` | **Status:** Required
  - `Shor's algorithm` | **Sub-block ID:** `concept-shor` | **Status:** Required
  - `Variational algorithms (VQE, QAOA)` | **Sub-block ID:** `concept-variational-algorithms` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-quantum-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Implement Grover's algorithm and a small VQE, and compare simulator results with real-hardware runs.

---

## Stage 4: Hardware & Applications

### Parent Block: Quantum Hardware & Noise
- **Block ID:** `block-quantum-hardware`
- **Type:** Core
- **Description:** What today's machines can really do.
- **Sub-blocks:**
  - `Qubit technologies (superconducting, trapped ion, photonic)` | **Sub-block ID:** `concept-qubit-technologies` | **Status:** Required
  - `Noise & decoherence` | **Sub-block ID:** `concept-noise-decoherence` | **Status:** Required
  - `Quantum error correction` | **Sub-block ID:** `concept-quantum-error-correction` | **Status:** Required

### Parent Block: Applications
- **Block ID:** `block-quantum-applications`
- **Type:** Optional
- **Description:** Where quantum computing is expected to matter.
- **Sub-blocks:**
  - `Quantum machine learning` | **Sub-block ID:** `concept-quantum-ml` | **Status:** Required
  - `Quantum chemistry & simulation` | **Sub-block ID:** `concept-quantum-chemistry` | **Status:** Required
  - `Post-quantum cryptography` | **Sub-block ID:** `concept-post-quantum-crypto` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-quantum-advanced-projects`
- **Type:** Checkpoint
- **Description:** Reproduce a small result from a quantum computing paper, including an analysis of how noise affects it.

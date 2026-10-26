# FPGA & Digital Design Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `fpga-and-digital-design` · prefix `fpga`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Digital logic from Computer Science Fundamentals is linked first; an FPGA is configurable logic gates.
- An HDL is learned as hardware, not software: you are describing circuits that all run at once.
- Simulation comes before running on a board, because hardware bugs are much easier to find in a testbench.
- Timing closure has its own block, since it is where most real FPGA designs get stuck.
- Digital design, HDLs and simulation are shared with the VLSI branch.

---

## Stage 1: Foundations

### Parent Block: Digital Design
- **Block ID:** `block-digital-design`
- **Type:** Core
- **Description:** Design logic that works at the clock speed you need.
- **Shared with:** vlsi
- **Sub-blocks:**
  - `Data Representation & Digital Logic` | **Sub-block ID:** `block-digital-logic` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches
  - `Combinational & sequential logic` | **Sub-block ID:** `concept-combinational-sequential` | **Status:** Required | **Shared with:** 1 other branch
  - `Finite state machines` | **Sub-block ID:** `concept-fsm-design` | **Status:** Required | **Shared with:** 1 other branch
  - `Clocks, timing & metastability` | **Sub-block ID:** `concept-clocks-timing` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Hardware Description Languages
- **Block ID:** `block-hdl`
- **Type:** Choice
- **Description:** Describe hardware in code.
- **Shared with:** vlsi
- **Sub-blocks:**
  - `Verilog / SystemVerilog` | **Sub-block ID:** `tool-verilog-systemverilog` | **Status:** Recommended | **Shared with:** 1 other branch
  - `VHDL` | **Sub-block ID:** `tool-vhdl` | **Status:** Alternative | **Shared with:** 1 other branch
  - `RTL design` | **Sub-block ID:** `concept-rtl-design` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Design & Verify

### Parent Block: Simulation & Testbenches
- **Block ID:** `block-simulation-verification`
- **Type:** Core
- **Description:** Prove a design works before building it.
- **Shared with:** vlsi
- **Sub-blocks:**
  - `Testbenches` | **Sub-block ID:** `concept-testbenches` | **Status:** Required | **Shared with:** 1 other branch
  - `Simulators (Verilator, ModelSim, Icarus)` | **Sub-block ID:** `tool-hdl-simulators` | **Status:** Required | **Shared with:** 1 other branch
  - `cocotb` | **Sub-block ID:** `tool-cocotb` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: FPGA Tool Flow
- **Block ID:** `block-fpga-tools-flow`
- **Type:** Core
- **Description:** Turn HDL into a working bitstream.
- **Sub-blocks:**
  - `AMD Vivado` | **Sub-block ID:** `tool-vivado` | **Status:** Recommended
  - `Intel Quartus` | **Sub-block ID:** `tool-quartus` | **Status:** Alternative
  - `Synthesis, place & route` | **Sub-block ID:** `concept-synthesis-place-route` | **Status:** Required
  - `Static timing analysis` | **Sub-block ID:** `concept-static-timing-analysis` | **Status:** Required | **Shared with:** 1 other branch
  - `Dev boards (Basys 3, DE10-Nano, Tang Nano)` | **Sub-block ID:** `tool-fpga-boards` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-fpga-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a UART transmitter and receiver on an FPGA board, verified first in a testbench.

---

## Stage 3: FPGA Architecture & Systems

### Parent Block: FPGA Architecture
- **Block ID:** `block-fpga-architecture`
- **Type:** Core
- **Description:** Use the chip's resources well.
- **Sub-blocks:**
  - `LUTs, flip-flops, BRAM & DSP slices` | **Sub-block ID:** `concept-luts-ffs-bram-dsp` | **Status:** Required
  - `IP cores & AXI interfaces` | **Sub-block ID:** `concept-ip-cores-axi` | **Status:** Required
  - `SoC FPGAs (Zynq)` | **Sub-block ID:** `concept-soc-fpga` | **Status:** Required

### Parent Block: FPGA Applications
- **Block ID:** `block-fpga-applications`
- **Type:** Core
- **Description:** What FPGAs are used for.
- **Sub-blocks:**
  - `Signal processing on FPGAs` | **Sub-block ID:** `concept-fpga-dsp` | **Status:** Required
  - `High-level synthesis (HLS)` | **Sub-block ID:** `concept-high-level-synthesis` | **Status:** Optional
  - `AI acceleration on FPGAs` | **Sub-block ID:** `concept-fpga-ai-acceleration` | **Status:** Optional

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-fpga-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a small RISC-V CPU or a video pipeline on an FPGA that meets timing at a stated clock speed.

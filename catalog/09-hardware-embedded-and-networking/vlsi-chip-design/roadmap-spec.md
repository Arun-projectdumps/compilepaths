# VLSI / Chip Design Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `vlsi-chip-design` · prefix `vlsi`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Digital design and HDLs are the same blocks as the FPGA branch; many chip designers start on FPGAs.
- Semiconductor basics come early, so area, power and timing trade-offs make sense.
- The path follows the ASIC flow (RTL, synthesis, physical design, signoff), which is how chip teams are organised.
- Verification gets its own stage: it is the largest job category in chip design.
- Open-source tools (Yosys, OpenROAD) let learners run the full flow for free.

---

## Stage 1: Foundations

### Parent Block: Digital Design
- **Block ID:** `block-digital-design`
- **Type:** Core
- **Description:** Design logic that works at the clock speed you need.
- **Shared with:** fpga
- **Sub-blocks:**
  - `Data Representation & Digital Logic` | **Sub-block ID:** `block-digital-logic` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches
  - `Combinational & sequential logic` | **Sub-block ID:** `concept-combinational-sequential` | **Status:** Required | **Shared with:** 1 other branch
  - `Finite state machines` | **Sub-block ID:** `concept-fsm-design` | **Status:** Required | **Shared with:** 1 other branch
  - `Clocks, timing & metastability` | **Sub-block ID:** `concept-clocks-timing` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Hardware Description Languages
- **Block ID:** `block-hdl`
- **Type:** Choice
- **Description:** Describe hardware in code.
- **Shared with:** fpga
- **Sub-blocks:**
  - `Verilog / SystemVerilog` | **Sub-block ID:** `tool-verilog-systemverilog` | **Status:** Recommended | **Shared with:** 1 other branch
  - `VHDL` | **Sub-block ID:** `tool-vhdl` | **Status:** Alternative | **Shared with:** 1 other branch
  - `RTL design` | **Sub-block ID:** `concept-rtl-design` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Semiconductor Basics
- **Block ID:** `block-semiconductor-basics`
- **Type:** Core
- **Description:** What chips are physically made of.
- **Sub-blocks:**
  - `MOSFETs & CMOS logic` | **Sub-block ID:** `concept-mosfets-cmos` | **Status:** Required
  - `Fabrication process basics` | **Sub-block ID:** `concept-fabrication-basics` | **Status:** Required
  - `Process nodes & PDKs` | **Sub-block ID:** `concept-process-nodes-pdks` | **Status:** Required

---

## Stage 2: Design Flow

### Parent Block: ASIC Design Flow
- **Block ID:** `block-asic-flow`
- **Type:** Core
- **Description:** From specification to a manufacturable layout.
- **Sub-blocks:**
  - `ASIC design flow (spec to GDSII)` | **Sub-block ID:** `concept-asic-flow-overview` | **Status:** Required
  - `Logic synthesis` | **Sub-block ID:** `concept-logic-synthesis` | **Status:** Required
  - `Static timing analysis` | **Sub-block ID:** `concept-static-timing-analysis` | **Status:** Required | **Shared with:** 1 other branch
  - `Physical design (floorplan, placement, clock tree, routing)` | **Sub-block ID:** `concept-physical-design` | **Status:** Required
  - `Design for testability (DFT)` | **Sub-block ID:** `concept-dft` | **Status:** Required
  - `Low-power design (clock gating, power domains)` | **Sub-block ID:** `concept-low-power-vlsi` | **Status:** Required

### Parent Block: EDA Tools
- **Block ID:** `block-eda-tools`
- **Type:** Choice
- **Description:** The tools the flow runs on.
- **Sub-blocks:**
  - `Cadence / Synopsys tools` | **Sub-block ID:** `tool-commercial-eda` | **Status:** Recommended
  - `OpenROAD, Yosys & Magic` | **Sub-block ID:** `tool-open-source-eda` | **Status:** Alternative

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-vlsi-beginner-projects`
- **Type:** Checkpoint
- **Description:** Take a small design (e.g. a counter or ALU) through synthesis and place-and-route with open-source tools, and read the timing report.

---

## Stage 3: Verification

### Parent Block: Simulation & Testbenches
- **Block ID:** `block-simulation-verification`
- **Type:** Core
- **Description:** Prove a design works before building it.
- **Shared with:** fpga
- **Sub-blocks:**
  - `Testbenches` | **Sub-block ID:** `concept-testbenches` | **Status:** Required | **Shared with:** 1 other branch
  - `Simulators (Verilator, ModelSim, Icarus)` | **Sub-block ID:** `tool-hdl-simulators` | **Status:** Required | **Shared with:** 1 other branch
  - `cocotb` | **Sub-block ID:** `tool-cocotb` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Design Verification
- **Block ID:** `block-design-verification`
- **Type:** Core
- **Description:** Prove a chip works before spending millions on it.
- **Sub-blocks:**
  - `SystemVerilog & UVM` | **Sub-block ID:** `concept-uvm` | **Status:** Required
  - `Constrained-random verification` | **Sub-block ID:** `concept-constrained-random` | **Status:** Required
  - `Coverage-driven verification` | **Sub-block ID:** `concept-coverage-driven` | **Status:** Required
  - `Formal verification` | **Sub-block ID:** `concept-formal-verification` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-vlsi-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a UVM testbench for a FIFO or bus interface with constrained-random tests and full functional coverage.

---

## Stage 4: Going Further

### Parent Block: Analog & Mixed-Signal
- **Block ID:** `block-analog-mixed-signal`
- **Type:** Optional
- **Description:** The analog side of chips.
- **Sub-blocks:**
  - `Analog design basics` | **Sub-block ID:** `concept-analog-design-basics` | **Status:** Required
  - `SPICE` | **Sub-block ID:** `tool-spice` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-vlsi-advanced-projects`
- **Type:** Checkpoint
- **Description:** Tape out a small design through an open shuttle programme (e.g. Tiny Tapeout), or complete a full RTL-to-GDSII flow.

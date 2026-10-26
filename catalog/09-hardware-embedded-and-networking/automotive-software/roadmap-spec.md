# Automotive Software Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `automotive-software` · prefix `auto`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Embedded foundations (C, microcontrollers, CAN, RTOS) are shared with the Embedded Systems branch.
- Vehicle architecture and networks come before AUTOSAR, so the standard is learned as a solution to a real problem.
- Functional safety (ISO 26262) and cybersecurity (ISO/SAE 21434) are core: you cannot ship car software without them.
- Model-based design with MATLAB/Simulink is included because much automotive control code is generated from models.
- Software-defined vehicles and ADAS are where the industry is heading.

---

## Stage 1: Embedded Foundations

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, re, sysprog, kernel, hpc, perf, embedded, iot
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Required | **Shared with:** 8 other branches
  - `Pointers & manual memory management` | **Sub-block ID:** `concept-pointers-memory` | **Status:** Required | **Shared with:** 7 other branches
  - `Structs & unions` | **Sub-block ID:** `concept-structs-unions` | **Status:** Required | **Shared with:** 7 other branches
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Undefined behaviour` | **Sub-block ID:** `concept-undefined-behavior` | **Status:** Required | **Shared with:** 7 other branches
  - `GCC / Clang` | **Sub-block ID:** `tool-gcc-clang` | **Status:** Required | **Shared with:** 7 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Electronics Basics
- **Block ID:** `block-electronics-basics`
- **Type:** Core
- **Description:** Enough electronics to wire up and debug hardware safely.
- **Shared with:** embedded, iot
- **Sub-blocks:**
  - `Voltage, current & Ohm's law` | **Sub-block ID:** `concept-ohms-law-circuits` | **Status:** Required | **Shared with:** 2 other branches
  - `Digital & analog signals` | **Sub-block ID:** `concept-digital-analog-signals` | **Status:** Required | **Shared with:** 2 other branches
  - `Reading datasheets & schematics` | **Sub-block ID:** `concept-reading-datasheets` | **Status:** Required | **Shared with:** 2 other branches
  - `Multimeter, oscilloscope & logic analyser` | **Sub-block ID:** `tool-multimeter-oscilloscope` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Microcontrollers
- **Block ID:** `block-microcontrollers`
- **Type:** Core
- **Description:** Program small computers that control hardware directly.
- **Shared with:** embedded, iot, robotics
- **Sub-blocks:**
  - `Microcontroller architecture (ARM Cortex-M)` | **Sub-block ID:** `concept-mcu-architecture` | **Status:** Required | **Shared with:** 2 other branches
  - `GPIO` | **Sub-block ID:** `concept-gpio` | **Status:** Required | **Shared with:** 2 other branches
  - `Interrupts & exceptions` | **Sub-block ID:** `concept-interrupts` | **Status:** Required | **Shared with:** 3 other branches
  - `Timers & PWM` | **Sub-block ID:** `concept-timers-pwm` | **Status:** Required | **Shared with:** 2 other branches
  - `ADC & DAC` | **Sub-block ID:** `concept-adc-dac` | **Status:** Required | **Shared with:** 2 other branches
  - `Memory-mapped registers` | **Sub-block ID:** `concept-memory-mapped-registers` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Communication Protocols
- **Block ID:** `block-embedded-protocols`
- **Type:** Core
- **Description:** How chips, sensors and boards talk to each other.
- **Shared with:** embedded, iot
- **Sub-blocks:**
  - `UART` | **Sub-block ID:** `concept-uart` | **Status:** Required | **Shared with:** 2 other branches
  - `I²C` | **Sub-block ID:** `concept-i2c` | **Status:** Required | **Shared with:** 2 other branches
  - `SPI` | **Sub-block ID:** `concept-spi` | **Status:** Required | **Shared with:** 2 other branches
  - `CAN bus` | **Sub-block ID:** `concept-can-bus` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Real-Time Operating Systems
- **Block ID:** `block-rtos`
- **Type:** Core
- **Description:** Run several tasks with guaranteed timing.
- **Shared with:** embedded
- **Sub-blocks:**
  - `Tasks, priorities & scheduling` | **Sub-block ID:** `concept-rtos-scheduling` | **Status:** Required | **Shared with:** 1 other branch
  - `Queues, semaphores & mutexes` | **Sub-block ID:** `concept-rtos-synchronization` | **Status:** Required | **Shared with:** 1 other branch
  - `FreeRTOS` | **Sub-block ID:** `tool-freertos` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Zephyr` | **Sub-block ID:** `tool-zephyr` | **Status:** Alternative | **Shared with:** 1 other branch

---

## Stage 2: Vehicle Architecture

### Parent Block: Vehicle E/E Architecture
- **Block ID:** `block-vehicle-architecture`
- **Type:** Core
- **Description:** How a modern car's electronics are organised.
- **Sub-blocks:**
  - `ECUs & E/E architecture` | **Sub-block ID:** `concept-ecus-ee-architecture` | **Status:** Required
  - `Software-defined vehicles` | **Sub-block ID:** `concept-software-defined-vehicle` | **Status:** Required

### Parent Block: In-Vehicle Networks
- **Block ID:** `block-vehicle-networks`
- **Type:** Core
- **Description:** How ECUs talk to each other.
- **Sub-blocks:**
  - `CAN bus` | **Sub-block ID:** `concept-can-bus` | **Status:** Required | **Shared with:** 2 other branches
  - `LIN & FlexRay` | **Sub-block ID:** `concept-lin-flexray` | **Status:** Required
  - `Automotive Ethernet & SOME/IP` | **Sub-block ID:** `concept-automotive-ethernet` | **Status:** Required
  - `Vector CANoe / CANalyzer` | **Sub-block ID:** `tool-vector-canoe` | **Status:** Required

### Parent Block: AUTOSAR
- **Block ID:** `block-autosar`
- **Type:** Core
- **Description:** The standard software architecture for ECUs.
- **Sub-blocks:**
  - `AUTOSAR Classic` | **Sub-block ID:** `tool-autosar-classic` | **Status:** Required
  - `AUTOSAR Adaptive` | **Sub-block ID:** `tool-autosar-adaptive` | **Status:** Optional

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-auto-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a two-node CAN network with microcontrollers that exchange messages, and decode the traffic with a CAN tool.

---

## Stage 3: Safety & Security

### Parent Block: Functional Safety
- **Block ID:** `block-functional-safety`
- **Type:** Core
- **Description:** Make sure software faults cannot hurt people.
- **Sub-blocks:**
  - `ISO 26262 functional safety` | **Sub-block ID:** `concept-iso-26262` | **Status:** Required | **Shared with:** 1 other branch
  - `ASIL levels` | **Sub-block ID:** `concept-asil` | **Status:** Required
  - `MISRA C` | **Sub-block ID:** `concept-misra-c` | **Status:** Required | **Shared with:** 1 other branch
  - `Automotive SPICE` | **Sub-block ID:** `concept-automotive-spice` | **Status:** Required

### Parent Block: Vehicle Cybersecurity
- **Block ID:** `block-vehicle-cybersecurity`
- **Type:** Core
- **Description:** Protect connected vehicles.
- **Sub-blocks:**
  - `ISO/SAE 21434 cybersecurity` | **Sub-block ID:** `concept-iso-21434` | **Status:** Required
  - `Over-the-air firmware updates` | **Sub-block ID:** `concept-ota-firmware` | **Status:** Required | **Shared with:** 2 other branches
  - `Secure on-board communication` | **Sub-block ID:** `concept-secure-onboard-communication` | **Status:** Required

### Parent Block: Model-Based Design
- **Block ID:** `block-model-based-design`
- **Type:** Core
- **Description:** Design control software as models and generate code.
- **Sub-blocks:**
  - `MATLAB & Simulink` | **Sub-block ID:** `tool-matlab-simulink` | **Status:** Required
  - `Model-based development & code generation` | **Sub-block ID:** `concept-model-based-development` | **Status:** Required
  - `Hardware-in-the-loop testing` | **Sub-block ID:** `concept-hardware-in-the-loop` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-auto-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Model a simple controller (e.g. cruise control) in Simulink, generate code, run it on a board and test it in the loop.

---

## Stage 4: Going Further

### Parent Block: Infotainment & ADAS
- **Block ID:** `block-auto-applications`
- **Type:** Optional
- **Description:** The fastest-growing parts of car software.
- **Sub-blocks:**
  - `Android Automotive` | **Sub-block ID:** `tool-android-automotive` | **Status:** Required
  - `ADAS basics` | **Sub-block ID:** `concept-adas-basics` | **Status:** Required
  - `Autonomous Vehicle Stack` | **Sub-block ID:** `block-av-stack` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-auto-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a safety concept for a small vehicle feature: hazard analysis, ASIL rating, safety requirements and a test plan.

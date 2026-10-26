# Embedded Systems Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `embedded-systems` · prefix `embedded`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Electronics basics come first; firmware bugs and hardware faults look the same until you can measure signals.
- C is the core language, shared with Shelves 7 and 8; Rust is offered as an optional modern alternative.
- Bare-metal microcontroller work comes before an RTOS, so you know what the RTOS is doing for you.
- Embedded Linux comes after RTOS: it is a different world, for bigger chips.
- Testing, low power and updates are core, because shipped devices cannot easily be fixed by hand.

---

## Stage 1: Foundations

### Parent Block: Electronics Basics
- **Block ID:** `block-electronics-basics`
- **Type:** Core
- **Description:** Enough electronics to wire up and debug hardware safely.
- **Shared with:** iot, auto
- **Sub-blocks:**
  - `Voltage, current & Ohm's law` | **Sub-block ID:** `concept-ohms-law-circuits` | **Status:** Required | **Shared with:** 2 other branches
  - `Digital & analog signals` | **Sub-block ID:** `concept-digital-analog-signals` | **Status:** Required | **Shared with:** 2 other branches
  - `Reading datasheets & schematics` | **Sub-block ID:** `concept-reading-datasheets` | **Status:** Required | **Shared with:** 2 other branches
  - `Multimeter, oscilloscope & logic analyser` | **Sub-block ID:** `tool-multimeter-oscilloscope` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, re, sysprog, kernel, hpc, perf, iot, auto
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Required | **Shared with:** 8 other branches
  - `Pointers & manual memory management` | **Sub-block ID:** `concept-pointers-memory` | **Status:** Required | **Shared with:** 7 other branches
  - `Structs & unions` | **Sub-block ID:** `concept-structs-unions` | **Status:** Required | **Shared with:** 7 other branches
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Undefined behaviour` | **Sub-block ID:** `concept-undefined-behavior` | **Status:** Required | **Shared with:** 7 other branches
  - `GCC / Clang` | **Sub-block ID:** `tool-gcc-clang` | **Status:** Required | **Shared with:** 7 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: How Computers Work
- **Block ID:** `block-embedded-cs-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Sub-blocks:**
  - `Data Representation & Digital Logic` | **Sub-block ID:** `block-digital-logic` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches
  - `Computer Architecture` | **Sub-block ID:** `block-computer-architecture` | **Status:** Required | **Linked block** | **Shared with:** 8 other branches

---

## Stage 2: Bare-Metal Programming

### Parent Block: Microcontrollers
- **Block ID:** `block-microcontrollers`
- **Type:** Core
- **Description:** Program small computers that control hardware directly.
- **Shared with:** iot, auto, robotics
- **Sub-blocks:**
  - `Microcontroller architecture (ARM Cortex-M)` | **Sub-block ID:** `concept-mcu-architecture` | **Status:** Required | **Shared with:** 2 other branches
  - `GPIO` | **Sub-block ID:** `concept-gpio` | **Status:** Required | **Shared with:** 2 other branches
  - `Interrupts & exceptions` | **Sub-block ID:** `concept-interrupts` | **Status:** Required | **Shared with:** 3 other branches
  - `Timers & PWM` | **Sub-block ID:** `concept-timers-pwm` | **Status:** Required | **Shared with:** 2 other branches
  - `ADC & DAC` | **Sub-block ID:** `concept-adc-dac` | **Status:** Required | **Shared with:** 2 other branches
  - `Memory-mapped registers` | **Sub-block ID:** `concept-memory-mapped-registers` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Development Boards
- **Block ID:** `block-dev-boards`
- **Type:** Choice
- **Description:** One board family to learn on.
- **Shared with:** iot
- **Sub-blocks:**
  - `Arduino` | **Sub-block ID:** `tool-arduino` | **Status:** Recommended | **Shared with:** 1 other branch
  - `ESP32` | **Sub-block ID:** `tool-esp32` | **Status:** Recommended | **Shared with:** 1 other branch
  - `STM32` | **Sub-block ID:** `tool-stm32` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Raspberry Pi Pico` | **Sub-block ID:** `tool-raspberry-pi-pico` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Communication Protocols
- **Block ID:** `block-embedded-protocols`
- **Type:** Core
- **Description:** How chips, sensors and boards talk to each other.
- **Shared with:** iot, auto
- **Sub-blocks:**
  - `UART` | **Sub-block ID:** `concept-uart` | **Status:** Required | **Shared with:** 2 other branches
  - `I²C` | **Sub-block ID:** `concept-i2c` | **Status:** Required | **Shared with:** 2 other branches
  - `SPI` | **Sub-block ID:** `concept-spi` | **Status:** Required | **Shared with:** 2 other branches
  - `CAN bus` | **Sub-block ID:** `concept-can-bus` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Embedded Tooling & Debugging
- **Block ID:** `block-embedded-tooling`
- **Type:** Core
- **Description:** Build, flash and debug firmware.
- **Sub-blocks:**
  - `PlatformIO & vendor IDEs` | **Sub-block ID:** `tool-platformio-vendor-ides` | **Status:** Required
  - `JTAG/SWD debugging` | **Sub-block ID:** `concept-jtag-swd` | **Status:** Required
  - `Cross-compilation & toolchains` | **Sub-block ID:** `concept-cross-compilation` | **Status:** Required
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-embedded-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a sensor logger: read a temperature sensor over I²C, show it on a small display and log it over UART.

---

## Stage 3: Real-Time & Embedded Linux

### Parent Block: Real-Time Operating Systems
- **Block ID:** `block-rtos`
- **Type:** Core
- **Description:** Run several tasks with guaranteed timing.
- **Shared with:** auto
- **Sub-blocks:**
  - `Tasks, priorities & scheduling` | **Sub-block ID:** `concept-rtos-scheduling` | **Status:** Required | **Shared with:** 1 other branch
  - `Queues, semaphores & mutexes` | **Sub-block ID:** `concept-rtos-synchronization` | **Status:** Required | **Shared with:** 1 other branch
  - `FreeRTOS` | **Sub-block ID:** `tool-freertos` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Zephyr` | **Sub-block ID:** `tool-zephyr` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Embedded Linux
- **Block ID:** `block-embedded-linux`
- **Type:** Core
- **Description:** Linux on boards with more memory and a full CPU.
- **Sub-blocks:**
  - `Raspberry Pi` | **Sub-block ID:** `tool-raspberry-pi` | **Status:** Required
  - `Yocto / Buildroot` | **Sub-block ID:** `tool-yocto-buildroot` | **Status:** Required
  - `Device tree` | **Sub-block ID:** `concept-device-tree` | **Status:** Required | **Shared with:** 1 other branch
  - `Cross-compilation & toolchains` | **Sub-block ID:** `concept-cross-compilation` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-embedded-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a multi-task FreeRTOS device that reads sensors, drives a motor and responds to commands without missing deadlines.

---

## Stage 4: Production Firmware

### Parent Block: Shipping Firmware
- **Block ID:** `block-production-firmware`
- **Type:** Core
- **Description:** Make firmware reliable for devices in the field.
- **Sub-blocks:**
  - `Low-power design & sleep modes` | **Sub-block ID:** `concept-low-power-design` | **Status:** Required
  - `Over-the-air firmware updates` | **Sub-block ID:** `concept-ota-firmware` | **Status:** Required | **Shared with:** 2 other branches
  - `Bootloaders` | **Sub-block ID:** `concept-bootloaders-embedded` | **Status:** Required
  - `Watchdogs & fault handling` | **Sub-block ID:** `concept-watchdogs-fault-handling` | **Status:** Required

### Parent Block: Testing & Safety
- **Block ID:** `block-embedded-testing-safety`
- **Type:** Core
- **Description:** Test firmware and meet safety rules.
- **Sub-blocks:**
  - `Unit testing` | **Sub-block ID:** `concept-unit-testing` | **Status:** Required | **Shared with:** 9 other branches
  - `Hardware-in-the-loop testing` | **Sub-block ID:** `concept-hardware-in-the-loop` | **Status:** Required | **Shared with:** 1 other branch
  - `MISRA C` | **Sub-block ID:** `concept-misra-c` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Embedded Rust
- **Block ID:** `block-embedded-rust`
- **Type:** Optional
- **Description:** A memory-safe alternative to C on microcontrollers.
- **Sub-blocks:**
  - `Rust` | **Sub-block ID:** `block-rust-programming` | **Status:** Required | **Linked block** | **Shared with:** 4 other branches
  - `Embassy` | **Sub-block ID:** `tool-embassy` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-embedded-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship a battery-powered device with a bootloader, OTA updates, a watchdog, and measured battery life.

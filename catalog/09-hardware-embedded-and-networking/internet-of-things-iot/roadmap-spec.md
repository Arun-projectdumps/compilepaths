# Internet of Things (IoT) Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `internet-of-things-iot` · prefix `iot`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- IoT starts with embedded basics; the electronics, microcontroller and board blocks are shared with Embedded Systems.
- Connectivity comes before cloud, because the radio you choose decides battery life, range and cost.
- MQTT is the core protocol, as most IoT platforms are built on it.
- Security is a full block: insecure devices are the most common IoT failure.
- Industrial IoT is included for factory and utility work, sharing items with OT security.

---

## Stage 1: Device Foundations

### Parent Block: Electronics Basics
- **Block ID:** `block-electronics-basics`
- **Type:** Core
- **Description:** Enough electronics to wire up and debug hardware safely.
- **Shared with:** embedded, auto
- **Sub-blocks:**
  - `Voltage, current & Ohm's law` | **Sub-block ID:** `concept-ohms-law-circuits` | **Status:** Required | **Shared with:** 2 other branches
  - `Digital & analog signals` | **Sub-block ID:** `concept-digital-analog-signals` | **Status:** Required | **Shared with:** 2 other branches
  - `Reading datasheets & schematics` | **Sub-block ID:** `concept-reading-datasheets` | **Status:** Required | **Shared with:** 2 other branches
  - `Multimeter, oscilloscope & logic analyser` | **Sub-block ID:** `tool-multimeter-oscilloscope` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Microcontrollers
- **Block ID:** `block-microcontrollers`
- **Type:** Core
- **Description:** Program small computers that control hardware directly.
- **Shared with:** embedded, auto, robotics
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
- **Shared with:** embedded
- **Sub-blocks:**
  - `Arduino` | **Sub-block ID:** `tool-arduino` | **Status:** Recommended | **Shared with:** 1 other branch
  - `ESP32` | **Sub-block ID:** `tool-esp32` | **Status:** Recommended | **Shared with:** 1 other branch
  - `STM32` | **Sub-block ID:** `tool-stm32` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Raspberry Pi Pico` | **Sub-block ID:** `tool-raspberry-pi-pico` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: Communication Protocols
- **Block ID:** `block-embedded-protocols`
- **Type:** Core
- **Description:** How chips, sensors and boards talk to each other.
- **Shared with:** embedded, auto
- **Sub-blocks:**
  - `UART` | **Sub-block ID:** `concept-uart` | **Status:** Required | **Shared with:** 2 other branches
  - `I²C` | **Sub-block ID:** `concept-i2c` | **Status:** Required | **Shared with:** 2 other branches
  - `SPI` | **Sub-block ID:** `concept-spi` | **Status:** Required | **Shared with:** 2 other branches
  - `CAN bus` | **Sub-block ID:** `concept-can-bus` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: C Programming
- **Block ID:** `block-c-programming`
- **Type:** Core
- **Description:** The language closest to the machine.
- **Shared with:** malware, re, sysprog, kernel, hpc, perf, embedded, auto
- **Sub-blocks:**
  - `C` | **Sub-block ID:** `tool-c` | **Status:** Required | **Shared with:** 8 other branches
  - `Pointers & manual memory management` | **Sub-block ID:** `concept-pointers-memory` | **Status:** Required | **Shared with:** 7 other branches
  - `Structs & unions` | **Sub-block ID:** `concept-structs-unions` | **Status:** Required | **Shared with:** 7 other branches
  - `Compiling, linking & loading` | **Sub-block ID:** `concept-compilation-linking` | **Status:** Required | **Shared with:** 8 other branches
  - `Undefined behaviour` | **Sub-block ID:** `concept-undefined-behavior` | **Status:** Required | **Shared with:** 7 other branches
  - `GCC / Clang` | **Sub-block ID:** `tool-gcc-clang` | **Status:** Required | **Shared with:** 7 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

---

## Stage 2: Connectivity

### Parent Block: Wireless Connectivity
- **Block ID:** `block-iot-connectivity`
- **Type:** Core
- **Description:** Get devices online with the right radio.
- **Sub-blocks:**
  - `Wi-Fi & Bluetooth Low Energy` | **Sub-block ID:** `concept-wifi-ble` | **Status:** Required
  - `LoRaWAN, NB-IoT & cellular IoT` | **Sub-block ID:** `concept-lpwan` | **Status:** Required
  - `Zigbee, Thread & Matter` | **Sub-block ID:** `concept-zigbee-thread-matter` | **Status:** Required

### Parent Block: IoT Protocols
- **Block ID:** `block-iot-protocols`
- **Type:** Core
- **Description:** How devices send data and receive commands.
- **Sub-blocks:**
  - `MQTT` | **Sub-block ID:** `tool-mqtt` | **Status:** Required
  - `CoAP` | **Sub-block ID:** `concept-coap` | **Status:** Required
  - `Consuming REST APIs & JSON` | **Sub-block ID:** `concept-rest-apis-json` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-iot-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build an ESP32 sensor that publishes readings over MQTT to a broker, and a small dashboard that shows them live.

---

## Stage 3: Cloud & Data

### Parent Block: IoT Cloud Platforms
- **Block ID:** `block-iot-cloud`
- **Type:** Core
- **Description:** Manage fleets of devices and their data.
- **Sub-blocks:**
  - `IoT Core / IoT Hub` | **Sub-block ID:** `tool-iot-cloud-platforms` | **Status:** Required
  - `Device provisioning & fleet management` | **Sub-block ID:** `concept-device-provisioning` | **Status:** Required
  - `Over-the-air firmware updates` | **Sub-block ID:** `concept-ota-firmware` | **Status:** Required | **Shared with:** 2 other branches
  - `Digital twins` | **Sub-block ID:** `concept-digital-twins` | **Status:** Optional

### Parent Block: IoT Data
- **Block ID:** `block-iot-data`
- **Type:** Core
- **Description:** Store and use time-series data from devices.
- **Sub-blocks:**
  - `Time-series data` | **Sub-block ID:** `concept-time-series-data` | **Status:** Required
  - `InfluxDB / TimescaleDB` | **Sub-block ID:** `tool-influxdb-timescale` | **Status:** Required
  - `Node-RED` | **Sub-block ID:** `tool-node-red` | **Status:** Required
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Edge Computing
- **Block ID:** `block-edge-computing`
- **Type:** Core
- **Description:** Process data on or near the device.
- **Sub-blocks:**
  - `Edge processing & gateways` | **Sub-block ID:** `concept-edge-gateways` | **Status:** Required
  - `TinyML` | **Sub-block ID:** `concept-tinyml` | **Status:** Required
  - `Edge deployment (ONNX, TensorRT, mobile)` | **Sub-block ID:** `concept-edge-deployment` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 4: Security & Industry

### Parent Block: IoT Security
- **Block ID:** `block-iot-security`
- **Type:** Core
- **Description:** Keep devices and their data safe.
- **Sub-blocks:**
  - `Device identity & secure boot` | **Sub-block ID:** `concept-device-identity-secure-boot` | **Status:** Required
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `IoT security standards (ETSI EN 303 645)` | **Sub-block ID:** `concept-iot-security-standards` | **Status:** Required

### Parent Block: Industrial IoT
- **Block ID:** `block-industrial-iot`
- **Type:** Optional
- **Description:** Connect factories and utilities.
- **Sub-blocks:**
  - `PLCs, SCADA & HMIs` | **Sub-block ID:** `concept-ics-components` | **Status:** Required | **Shared with:** 1 other branch
  - `PLC programming (ladder logic, IEC 61131-3)` | **Sub-block ID:** `concept-plc-programming` | **Status:** Required
  - `Industrial protocols (Modbus, DNP3, OPC UA)` | **Sub-block ID:** `concept-industrial-protocols` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-iot-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a small fleet (three or more devices) with secure provisioning, OTA updates, a cloud dashboard and alerts.

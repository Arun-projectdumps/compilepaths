"""Shelf 9: Hardware, Embedded & Networking.

Boundaries:
- Embedded Systems = firmware for microcontrollers and embedded Linux.
- IoT = connected devices end to end: device, connectivity, cloud and data.
- FPGA & Digital Design = designing digital hardware in HDLs and running it on FPGAs.
- VLSI / Chip Design = designing and verifying chips (ASICs) from RTL to layout.
- Automotive Software = embedded software for vehicles, with safety and security standards.
- Network Engineering = designing and running enterprise and data-centre networks.
- Telecommunications = mobile and carrier networks, from radio to the 5G core.

Embedded, IoT and automotive share the electronics, microcontroller and protocol blocks;
FPGA and VLSI share digital design and HDLs; network engineering and telecom share the
network fundamentals.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s04_data import PYTHON
from shelves.s06_devops_cloud_and_infrastructure import LINUX
from shelves.s07_cybersecurity import C_PROG, PACKET_ANALYSIS

# ---------- embedded blocks ----------
ELECTRONICS = B("electronics-basics", "Electronics Basics", "Core", "Enough electronics to wire up and debug hardware safely.",
    c("ohms-law-circuits", "Voltage, current & Ohm's law"),
    c("digital-analog-signals", "Digital & analog signals"),
    c("reading-datasheets", "Reading datasheets & schematics"),
    t("multimeter-oscilloscope", "Multimeter, oscilloscope & logic analyser"))
MCU = B("microcontrollers", "Microcontrollers", "Core", "Program small computers that control hardware directly.",
    c("mcu-architecture", "Microcontroller architecture (ARM Cortex-M)"),
    c("gpio", "GPIO"),
    c("interrupts", "Interrupts & exceptions"),
    c("timers-pwm", "Timers & PWM"),
    c("adc-dac", "ADC & DAC"),
    c("memory-mapped-registers", "Memory-mapped registers"))
DEV_BOARDS = B("dev-boards", "Development Boards", "Choice", "One board family to learn on.",
    t("arduino", "Arduino", "Recommended"),
    t("esp32", "ESP32", "Recommended"),
    t("stm32", "STM32", "Alternative"),
    t("raspberry-pi-pico", "Raspberry Pi Pico", "Alternative"))
COMM_PROTOCOLS = B("embedded-protocols", "Communication Protocols", "Core", "How chips, sensors and boards talk to each other.",
    c("uart", "UART"),
    c("i2c", "I²C"),
    c("spi", "SPI"),
    c("can-bus", "CAN bus"))
RTOS = B("rtos", "Real-Time Operating Systems", "Core", "Run several tasks with guaranteed timing.",
    c("rtos-scheduling", "Tasks, priorities & scheduling"),
    c("rtos-synchronization", "Queues, semaphores & mutexes"),
    t("freertos", "FreeRTOS", "Recommended"),
    t("zephyr", "Zephyr", "Alternative"))
EMBEDDED_TOOLING = B("embedded-tooling", "Embedded Tooling & Debugging", "Core", "Build, flash and debug firmware.",
    t("platformio-vendor-ides", "PlatformIO & vendor IDEs"),
    c("jtag-swd", "JTAG/SWD debugging"),
    c("cross-compilation", "Cross-compilation & toolchains"),
    t("make-cmake", "Make & CMake"))
OTA = c("ota-firmware", "Over-the-air firmware updates")
HIL = c("hardware-in-the-loop", "Hardware-in-the-loop testing")

# ---------- digital design blocks ----------
DIGITAL_DESIGN = B("digital-design", "Digital Design", "Core", "Design logic that works at the clock speed you need.",
    L("digital-logic", "Data Representation & Digital Logic"),
    c("combinational-sequential", "Combinational & sequential logic"),
    c("fsm-design", "Finite state machines"),
    c("clocks-timing", "Clocks, timing & metastability"))
HDL = B("hdl", "Hardware Description Languages", "Choice", "Describe hardware in code.",
    t("verilog-systemverilog", "Verilog / SystemVerilog", "Recommended"),
    t("vhdl", "VHDL", "Alternative"),
    c("rtl-design", "RTL design"))
SIM_VERIFICATION = B("simulation-verification", "Simulation & Testbenches", "Core", "Prove a design works before building it.",
    c("testbenches", "Testbenches"),
    t("hdl-simulators", "Simulators (Verilator, ModelSim, Icarus)"),
    t("cocotb", "cocotb", "Optional"))
STA = c("static-timing-analysis", "Static timing analysis")

# ---------- network blocks ----------
NETENG_FUNDAMENTALS = B("network-fundamentals", "Network Fundamentals", "Core", "The layers and addressing every network is built on.",
    c("osi-tcpip-models", "OSI & TCP/IP models"),
    c("ip-addressing-routing", "IP addressing, subnets & routing"),
    c("subnetting-ipv6", "Subnetting & IPv6"),
    c("ethernet-switching", "Ethernet & switching basics"))

BRANCHES = []

# ---------- 1. Embedded Systems ----------
BRANCHES.append(dict(slug="embedded-systems", name="Embedded Systems", prefix="embedded",
  notes=[
    "Electronics basics come first; firmware bugs and hardware faults look the same until you can measure signals.",
    "C is the core language, shared with Shelves 7 and 8; Rust is offered as an optional modern alternative.",
    "Bare-metal microcontroller work comes before an RTOS, so you know what the RTOS is doing for you.",
    "Embedded Linux comes after RTOS: it is a different world, for bigger chips.",
    "Testing, low power and updates are core, because shipped devices cannot easily be fixed by hand."],
  stages=[
    ("Foundations", [
        ELECTRONICS, C_PROG,
        B("embedded-cs-link", "How Computers Work", "Core", "Taught in full in Computer Science Fundamentals.",
          L("digital-logic", "Data Representation & Digital Logic"),
          L("computer-architecture", "Computer Architecture"))]),
    ("Bare-Metal Programming", [
        MCU, DEV_BOARDS, COMM_PROTOCOLS, EMBEDDED_TOOLING,
        CP("embedded-beginner-projects", "Beginner Project Ideas",
           "Build a sensor logger: read a temperature sensor over I²C, show it on a small display and log it over UART.")]),
    ("Real-Time & Embedded Linux", [
        RTOS,
        B("embedded-linux", "Embedded Linux", "Core", "Linux on boards with more memory and a full CPU.",
          t("raspberry-pi", "Raspberry Pi"),
          t("yocto-buildroot", "Yocto / Buildroot"),
          c("device-tree", "Device tree"),
          c("cross-compilation", "Cross-compilation & toolchains")),
        CP("embedded-intermediate-projects", "Intermediate Project Ideas",
           "Build a multi-task FreeRTOS device that reads sensors, drives a motor and responds to commands without missing deadlines.")]),
    ("Production Firmware", [
        B("production-firmware", "Shipping Firmware", "Core", "Make firmware reliable for devices in the field.",
          c("low-power-design", "Low-power design & sleep modes"),
          OTA,
          c("bootloaders-embedded", "Bootloaders"),
          c("watchdogs-fault-handling", "Watchdogs & fault handling")),
        B("embedded-testing-safety", "Testing & Safety", "Core", "Test firmware and meet safety rules.",
          c("unit-testing", "Unit testing"),
          HIL,
          c("misra-c", "MISRA C", "Optional")),
        B("embedded-rust", "Embedded Rust", "Optional", "A memory-safe alternative to C on microcontrollers.",
          L("rust-programming", "Rust"),
          t("embassy", "Embassy")),
        CP("embedded-advanced-projects", "Advanced Project Ideas",
           "Ship a battery-powered device with a bootloader, OTA updates, a watchdog, and measured battery life.")]),
  ]))

# ---------- 2. IoT ----------
BRANCHES.append(dict(slug="internet-of-things-iot", name="Internet of Things (IoT)", prefix="iot",
  notes=[
    "IoT starts with embedded basics; the electronics, microcontroller and board blocks are shared with Embedded Systems.",
    "Connectivity comes before cloud, because the radio you choose decides battery life, range and cost.",
    "MQTT is the core protocol, as most IoT platforms are built on it.",
    "Security is a full block: insecure devices are the most common IoT failure.",
    "Industrial IoT is included for factory and utility work, sharing items with OT security."],
  stages=[
    ("Device Foundations", [ELECTRONICS, MCU, DEV_BOARDS, COMM_PROTOCOLS, C_PROG, PYTHON]),
    ("Connectivity", [
        B("iot-connectivity", "Wireless Connectivity", "Core", "Get devices online with the right radio.",
          c("wifi-ble", "Wi-Fi & Bluetooth Low Energy"),
          c("lpwan", "LoRaWAN, NB-IoT & cellular IoT"),
          c("zigbee-thread-matter", "Zigbee, Thread & Matter")),
        B("iot-protocols", "IoT Protocols", "Core", "How devices send data and receive commands.",
          t("mqtt", "MQTT"),
          c("coap", "CoAP"),
          c("rest-apis-json", "Consuming REST APIs & JSON")),
        CP("iot-beginner-projects", "Beginner Project Ideas",
           "Build an ESP32 sensor that publishes readings over MQTT to a broker, and a small dashboard that shows them live.")]),
    ("Cloud & Data", [
        B("iot-cloud", "IoT Cloud Platforms", "Core", "Manage fleets of devices and their data.",
          t("iot-cloud-platforms", "IoT Core / IoT Hub"),
          c("device-provisioning", "Device provisioning & fleet management"),
          OTA,
          c("digital-twins", "Digital twins", "Optional")),
        B("iot-data", "IoT Data", "Core", "Store and use time-series data from devices.",
          c("time-series-data", "Time-series data"),
          t("influxdb-timescale", "InfluxDB / TimescaleDB"),
          t("node-red", "Node-RED"),
          t("prometheus-grafana", "Prometheus & Grafana")),
        B("edge-computing", "Edge Computing", "Core", "Process data on or near the device.",
          c("edge-gateways", "Edge processing & gateways"),
          c("tinyml", "TinyML"),
          c("edge-deployment", "Edge deployment (ONNX, TensorRT, mobile)"))]),
    ("Security & Industry", [
        B("iot-security", "IoT Security", "Core", "Keep devices and their data safe.",
          c("device-identity-secure-boot", "Device identity & secure boot"),
          c("tls", "TLS & encryption in transit"),
          c("iot-security-standards", "IoT security standards (ETSI EN 303 645)")),
        B("industrial-iot", "Industrial IoT", "Optional", "Connect factories and utilities.",
          c("ics-components", "PLCs, SCADA & HMIs"),
          c("plc-programming", "PLC programming (ladder logic, IEC 61131-3)"),
          c("industrial-protocols", "Industrial protocols (Modbus, DNP3, OPC UA)")),
        CP("iot-advanced-projects", "Advanced Project Ideas",
           "Build a small fleet (three or more devices) with secure provisioning, OTA updates, a cloud dashboard and alerts.")]),
  ]))

# ---------- 3. FPGA & Digital Design ----------
BRANCHES.append(dict(slug="fpga-and-digital-design", name="FPGA & Digital Design", prefix="fpga",
  notes=[
    "Digital logic from Computer Science Fundamentals is linked first; an FPGA is configurable logic gates.",
    "An HDL is learned as hardware, not software: you are describing circuits that all run at once.",
    "Simulation comes before running on a board, because hardware bugs are much easier to find in a testbench.",
    "Timing closure has its own block, since it is where most real FPGA designs get stuck.",
    "Digital design, HDLs and simulation are shared with the VLSI branch."],
  stages=[
    ("Foundations", [DIGITAL_DESIGN, HDL]),
    ("Design & Verify", [
        SIM_VERIFICATION,
        B("fpga-tools-flow", "FPGA Tool Flow", "Core", "Turn HDL into a working bitstream.",
          t("vivado", "AMD Vivado", "Recommended"),
          t("quartus", "Intel Quartus", "Alternative"),
          c("synthesis-place-route", "Synthesis, place & route"),
          STA,
          t("fpga-boards", "Dev boards (Basys 3, DE10-Nano, Tang Nano)")),
        CP("fpga-beginner-projects", "Beginner Project Ideas",
           "Build a UART transmitter and receiver on an FPGA board, verified first in a testbench.")]),
    ("FPGA Architecture & Systems", [
        B("fpga-architecture", "FPGA Architecture", "Core", "Use the chip's resources well.",
          c("luts-ffs-bram-dsp", "LUTs, flip-flops, BRAM & DSP slices"),
          c("ip-cores-axi", "IP cores & AXI interfaces"),
          c("soc-fpga", "SoC FPGAs (Zynq)")),
        B("fpga-applications", "FPGA Applications", "Core", "What FPGAs are used for.",
          c("fpga-dsp", "Signal processing on FPGAs"),
          c("high-level-synthesis", "High-level synthesis (HLS)", "Optional"),
          c("fpga-ai-acceleration", "AI acceleration on FPGAs", "Optional")),
        CP("fpga-advanced-projects", "Advanced Project Ideas",
           "Build a small RISC-V CPU or a video pipeline on an FPGA that meets timing at a stated clock speed.")]),
  ]))

# ---------- 4. VLSI / Chip Design ----------
BRANCHES.append(dict(slug="vlsi-chip-design", name="VLSI / Chip Design", prefix="vlsi",
  notes=[
    "Digital design and HDLs are the same blocks as the FPGA branch; many chip designers start on FPGAs.",
    "Semiconductor basics come early, so area, power and timing trade-offs make sense.",
    "The path follows the ASIC flow (RTL, synthesis, physical design, signoff), which is how chip teams are organised.",
    "Verification gets its own stage: it is the largest job category in chip design.",
    "Open-source tools (Yosys, OpenROAD) let learners run the full flow for free."],
  stages=[
    ("Foundations", [
        DIGITAL_DESIGN, HDL,
        B("semiconductor-basics", "Semiconductor Basics", "Core", "What chips are physically made of.",
          c("mosfets-cmos", "MOSFETs & CMOS logic"),
          c("fabrication-basics", "Fabrication process basics"),
          c("process-nodes-pdks", "Process nodes & PDKs"))]),
    ("Design Flow", [
        B("asic-flow", "ASIC Design Flow", "Core", "From specification to a manufacturable layout.",
          c("asic-flow-overview", "ASIC design flow (spec to GDSII)"),
          c("logic-synthesis", "Logic synthesis"),
          STA,
          c("physical-design", "Physical design (floorplan, placement, clock tree, routing)"),
          c("dft", "Design for testability (DFT)"),
          c("low-power-vlsi", "Low-power design (clock gating, power domains)")),
        B("eda-tools", "EDA Tools", "Choice", "The tools the flow runs on.",
          t("commercial-eda", "Cadence / Synopsys tools", "Recommended"),
          t("open-source-eda", "OpenROAD, Yosys & Magic", "Alternative")),
        CP("vlsi-beginner-projects", "Beginner Project Ideas",
           "Take a small design (e.g. a counter or ALU) through synthesis and place-and-route with open-source tools, and read the timing report.")]),
    ("Verification", [
        SIM_VERIFICATION,
        B("design-verification", "Design Verification", "Core", "Prove a chip works before spending millions on it.",
          c("uvm", "SystemVerilog & UVM"),
          c("constrained-random", "Constrained-random verification"),
          c("coverage-driven", "Coverage-driven verification"),
          c("formal-verification", "Formal verification", "Optional")),
        CP("vlsi-intermediate-projects", "Intermediate Project Ideas",
           "Build a UVM testbench for a FIFO or bus interface with constrained-random tests and full functional coverage.")]),
    ("Going Further", [
        B("analog-mixed-signal", "Analog & Mixed-Signal", "Optional", "The analog side of chips.",
          c("analog-design-basics", "Analog design basics"),
          t("spice", "SPICE")),
        CP("vlsi-advanced-projects", "Advanced Project Ideas",
           "Tape out a small design through an open shuttle programme (e.g. Tiny Tapeout), or complete a full RTL-to-GDSII flow.")]),
  ]))

# ---------- 5. Automotive Software ----------
BRANCHES.append(dict(slug="automotive-software", name="Automotive Software", prefix="auto",
  notes=[
    "Embedded foundations (C, microcontrollers, CAN, RTOS) are shared with the Embedded Systems branch.",
    "Vehicle architecture and networks come before AUTOSAR, so the standard is learned as a solution to a real problem.",
    "Functional safety (ISO 26262) and cybersecurity (ISO/SAE 21434) are core: you cannot ship car software without them.",
    "Model-based design with MATLAB/Simulink is included because much automotive control code is generated from models.",
    "Software-defined vehicles and ADAS are where the industry is heading."],
  stages=[
    ("Embedded Foundations", [C_PROG, ELECTRONICS, MCU, COMM_PROTOCOLS, RTOS]),
    ("Vehicle Architecture", [
        B("vehicle-architecture", "Vehicle E/E Architecture", "Core", "How a modern car's electronics are organised.",
          c("ecus-ee-architecture", "ECUs & E/E architecture"),
          c("software-defined-vehicle", "Software-defined vehicles")),
        B("vehicle-networks", "In-Vehicle Networks", "Core", "How ECUs talk to each other.",
          c("can-bus", "CAN bus"),
          c("lin-flexray", "LIN & FlexRay"),
          c("automotive-ethernet", "Automotive Ethernet & SOME/IP"),
          t("vector-canoe", "Vector CANoe / CANalyzer")),
        B("autosar", "AUTOSAR", "Core", "The standard software architecture for ECUs.",
          t("autosar-classic", "AUTOSAR Classic"),
          t("autosar-adaptive", "AUTOSAR Adaptive", "Optional")),
        CP("auto-beginner-projects", "Beginner Project Ideas",
           "Build a two-node CAN network with microcontrollers that exchange messages, and decode the traffic with a CAN tool.")]),
    ("Safety & Security", [
        B("functional-safety", "Functional Safety", "Core", "Make sure software faults cannot hurt people.",
          c("iso-26262", "ISO 26262 functional safety"),
          c("asil", "ASIL levels"),
          c("misra-c", "MISRA C"),
          c("automotive-spice", "Automotive SPICE")),
        B("vehicle-cybersecurity", "Vehicle Cybersecurity", "Core", "Protect connected vehicles.",
          c("iso-21434", "ISO/SAE 21434 cybersecurity"),
          OTA,
          c("secure-onboard-communication", "Secure on-board communication")),
        B("model-based-design", "Model-Based Design", "Core", "Design control software as models and generate code.",
          t("matlab-simulink", "MATLAB & Simulink"),
          c("model-based-development", "Model-based development & code generation"),
          HIL),
        CP("auto-intermediate-projects", "Intermediate Project Ideas",
           "Model a simple controller (e.g. cruise control) in Simulink, generate code, run it on a board and test it in the loop.")]),
    ("Going Further", [
        B("auto-applications", "Infotainment & ADAS", "Optional", "The fastest-growing parts of car software.",
          t("android-automotive", "Android Automotive"),
          c("adas-basics", "ADAS basics"),
          L("av-stack", "Autonomous Vehicle Stack")),
        CP("auto-advanced-projects", "Advanced Project Ideas",
           "Write a safety concept for a small vehicle feature: hazard analysis, ASIL rating, safety requirements and a test plan.")]),
  ]))

# ---------- 6. Network Engineering ----------
BRANCHES.append(dict(slug="network-engineering", name="Network Engineering", prefix="neteng",
  notes=[
    "Network fundamentals come first and are shared with Telecommunications.",
    "Switching comes before routing, as packets cross the local network before they cross networks.",
    "Labs with Packet Tracer or GNS3 appear early, because networking is learned by building networks.",
    "Network automation is core, not optional: modern network teams manage devices with code.",
    "Data centre and cloud networking close the path, since that is where much networking work now happens."],
  stages=[
    ("Foundations", [
        NETENG_FUNDAMENTALS, PACKET_ANALYSIS,
        B("network-labs", "Network Labs & Devices", "Core", "Practise on real and simulated network gear.",
          t("packet-tracer-gns3", "Packet Tracer / GNS3", "Recommended"),
          t("cisco-ios", "Cisco IOS"),
          t("juniper-arista", "Juniper / Arista", "Optional"))]),
    ("Switching & Routing", [
        B("switching", "Switching", "Core", "Connect devices inside a network.",
          c("vlans-trunking", "VLANs & trunking"),
          c("spanning-tree", "Spanning Tree Protocol"),
          c("link-aggregation", "Link aggregation")),
        B("routing", "Routing", "Core", "Connect networks to each other.",
          c("static-routing", "Static routing"),
          c("ospf", "OSPF"),
          c("bgp", "BGP"),
          c("first-hop-redundancy", "First-hop redundancy (HSRP, VRRP)")),
        B("network-services", "Network Services", "Core", "The services that make networks usable.",
          c("dhcp-dns-servers", "DHCP & DNS servers"),
          c("nat", "NAT"),
          c("qos", "QoS")),
        CP("neteng-beginner-projects", "Beginner Project Ideas",
           "Design and build a small office network in Packet Tracer: VLANs, inter-VLAN routing, DHCP and NAT to the internet.")]),
    ("Security, Wireless & Monitoring", [
        B("network-security-neteng", "Securing the Network", "Core", "Control and protect traffic.",
          c("acls", "Access control lists"),
          c("firewalls-security-groups", "Firewalls & security groups"),
          c("vpn-vpc", "VPNs & virtual private clouds"),
          c("network-segmentation", "Network segmentation")),
        B("wireless-networking", "Wireless Networking", "Core", "Design reliable Wi-Fi.",
          c("wifi-standards-design", "Wi-Fi standards & design"),
          c("wireless-controllers", "Wireless controllers & roaming")),
        B("network-monitoring", "Network Monitoring", "Core", "Know the network's health at all times.",
          c("snmp", "SNMP"),
          c("netflow-monitoring", "NetFlow & network monitoring"),
          c("network-troubleshooting", "Network troubleshooting (ping, dig, curl, traceroute)"))]),
    ("Automation & Modern Networks", [
        B("network-automation", "Network Automation", "Core", "Manage networks with code.",
          t("python", "Python"),
          t("netmiko-napalm", "Netmiko / NAPALM"),
          t("ansible", "Ansible"),
          c("netconf-restconf-yang", "NETCONF, RESTCONF & YANG")),
        B("modern-networking", "SDN, Data Centre & Cloud Networking", "Core", "How large networks are built today.",
          c("sdn", "Software-defined networking (SDN)"),
          c("sd-wan", "SD-WAN"),
          c("spine-leaf", "Spine-leaf data centre design"),
          c("vxlan-evpn", "VXLAN & EVPN"),
          c("cloud-networking", "Cloud networking (VPC, subnets, gateways)")),
        CP("neteng-advanced-projects", "Advanced Project Ideas",
           "Build a multi-site lab with OSPF and BGP, then manage all its device configurations from Git with Ansible.")]),
  ]))

# ---------- 7. Telecommunications ----------
BRANCHES.append(dict(slug="telecommunications-4g-5g", name="Telecommunications (4G/5G)", prefix="telecom",
  notes=[
    "Network fundamentals are shared with Network Engineering; telecom adds radio and carrier-scale networks on top.",
    "Signals and radio come before mobile networks, so the RAN makes physical sense.",
    "The 4G architecture is learned before 5G, because 5G is easiest to understand as what changed.",
    "Virtualisation and cloud-native network functions are core: 5G cores run on Kubernetes.",
    "Open-source stacks (Open5GS, srsRAN) let learners build a real private network in a lab."],
  stages=[
    ("Foundations", [
        NETENG_FUNDAMENTALS,
        B("radio-fundamentals", "Signals & Radio", "Core", "How information travels over the air.",
          c("signals-modulation", "Signals & modulation"),
          c("spectrum-propagation", "Spectrum & radio propagation"),
          c("multiplexing-ofdma", "Multiplexing (TDMA, OFDMA)"),
          c("dsp-basics", "Digital signal processing basics"))]),
    ("Mobile Networks", [
        B("mobile-network-architecture", "Mobile Network Architecture", "Core", "How a mobile network is put together.",
          c("cellular-generations", "2G to 5G evolution"),
          c("ran", "Radio access network (RAN)"),
          c("core-network", "Mobile core network (EPC, 5G Core)"),
          c("mobility-handover", "Mobility & handover")),
        B("5g", "5G in Depth", "Core", "What is new in 5G and why it matters.",
          c("5g-nr", "5G New Radio (NR)"),
          c("5g-sa-nsa", "5G SA vs NSA"),
          c("network-slicing", "Network slicing"),
          c("mec", "Multi-access edge computing")),
        CP("telecom-beginner-projects", "Beginner Project Ideas",
           "Trace a phone attach and data session through the 4G and 5G core using public call-flow captures, and explain each step.")]),
    ("Protocols & Transport", [
        B("telecom-protocols", "Telecom Protocols", "Core", "The signalling that runs voice and data services.",
          c("sip-voip", "SIP & VoIP"),
          c("ims", "IMS"),
          c("diameter-gtp", "Diameter & GTP")),
        B("transport-networks", "Transport Networks", "Core", "Carry traffic between sites at scale.",
          c("mpls", "MPLS"),
          c("optical-transport", "Optical transport (DWDM)"),
          c("bgp", "BGP"))]),
    ("Cloud-Native Telecom", [
        B("network-virtualization", "Network Virtualisation", "Core", "Run network functions as software.",
          c("nfv", "Network functions virtualisation (NFV)"),
          c("sdn", "Software-defined networking (SDN)"),
          c("cloud-native-network-functions", "Cloud-native network functions"),
          t("kubernetes", "Kubernetes")),
        B("open-ran-labs", "Open RAN & Lab Networks", "Core", "Build and test networks with open software.",
          c("open-ran", "Open RAN"),
          t("open5gs-srsran", "Open5GS / srsRAN")),
        CP("telecom-intermediate-projects", "Intermediate Project Ideas",
           "Run a private 4G or 5G network in a lab with Open5GS and srsRAN, and capture and explain its signalling.")]),
    ("Going Further", [
        B("telecom-frontiers", "Satellite & 6G", "Optional", "Where telecom is heading.",
          c("satellite-communications", "Satellite communications (non-terrestrial networks)"),
          c("6g-research", "6G research directions")),
        CP("telecom-advanced-projects", "Advanced Project Ideas",
           "Design a private 5G network for a factory or campus: spectrum, RAN layout, core deployment, slicing and security.")]),
  ]))

SHELF = dict(number=9, dir="09-hardware-embedded-and-networking", name="Hardware, Embedded & Networking", branches=BRANCHES)

# Telecommunications (4G/5G) Roadmap

*Shelf 9: Hardware, Embedded & Networking · branch `telecommunications-4g-5g` · prefix `telecom`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Network fundamentals are shared with Network Engineering; telecom adds radio and carrier-scale networks on top.
- Signals and radio come before mobile networks, so the RAN makes physical sense.
- The 4G architecture is learned before 5G, because 5G is easiest to understand as what changed.
- Virtualisation and cloud-native network functions are core: 5G cores run on Kubernetes.
- Open-source stacks (Open5GS, srsRAN) let learners build a real private network in a lab.

---

## Stage 1: Foundations

### Parent Block: Network Fundamentals
- **Block ID:** `block-network-fundamentals`
- **Type:** Core
- **Description:** The layers and addressing every network is built on.
- **Shared with:** neteng
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Subnetting & IPv6` | **Sub-block ID:** `concept-subnetting-ipv6` | **Status:** Required | **Shared with:** 1 other branch
  - `Ethernet & switching basics` | **Sub-block ID:** `concept-ethernet-switching` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Signals & Radio
- **Block ID:** `block-radio-fundamentals`
- **Type:** Core
- **Description:** How information travels over the air.
- **Sub-blocks:**
  - `Signals & modulation` | **Sub-block ID:** `concept-signals-modulation` | **Status:** Required
  - `Spectrum & radio propagation` | **Sub-block ID:** `concept-spectrum-propagation` | **Status:** Required
  - `Multiplexing (TDMA, OFDMA)` | **Sub-block ID:** `concept-multiplexing-ofdma` | **Status:** Required
  - `Digital signal processing basics` | **Sub-block ID:** `concept-dsp-basics` | **Status:** Required

---

## Stage 2: Mobile Networks

### Parent Block: Mobile Network Architecture
- **Block ID:** `block-mobile-network-architecture`
- **Type:** Core
- **Description:** How a mobile network is put together.
- **Sub-blocks:**
  - `2G to 5G evolution` | **Sub-block ID:** `concept-cellular-generations` | **Status:** Required
  - `Radio access network (RAN)` | **Sub-block ID:** `concept-ran` | **Status:** Required
  - `Mobile core network (EPC, 5G Core)` | **Sub-block ID:** `concept-core-network` | **Status:** Required
  - `Mobility & handover` | **Sub-block ID:** `concept-mobility-handover` | **Status:** Required

### Parent Block: 5G in Depth
- **Block ID:** `block-5g`
- **Type:** Core
- **Description:** What is new in 5G and why it matters.
- **Sub-blocks:**
  - `5G New Radio (NR)` | **Sub-block ID:** `concept-5g-nr` | **Status:** Required
  - `5G SA vs NSA` | **Sub-block ID:** `concept-5g-sa-nsa` | **Status:** Required
  - `Network slicing` | **Sub-block ID:** `concept-network-slicing` | **Status:** Required
  - `Multi-access edge computing` | **Sub-block ID:** `concept-mec` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-telecom-beginner-projects`
- **Type:** Checkpoint
- **Description:** Trace a phone attach and data session through the 4G and 5G core using public call-flow captures, and explain each step.

---

## Stage 3: Protocols & Transport

### Parent Block: Telecom Protocols
- **Block ID:** `block-telecom-protocols`
- **Type:** Core
- **Description:** The signalling that runs voice and data services.
- **Sub-blocks:**
  - `SIP & VoIP` | **Sub-block ID:** `concept-sip-voip` | **Status:** Required
  - `IMS` | **Sub-block ID:** `concept-ims` | **Status:** Required
  - `Diameter & GTP` | **Sub-block ID:** `concept-diameter-gtp` | **Status:** Required

### Parent Block: Transport Networks
- **Block ID:** `block-transport-networks`
- **Type:** Core
- **Description:** Carry traffic between sites at scale.
- **Sub-blocks:**
  - `MPLS` | **Sub-block ID:** `concept-mpls` | **Status:** Required
  - `Optical transport (DWDM)` | **Sub-block ID:** `concept-optical-transport` | **Status:** Required
  - `BGP` | **Sub-block ID:** `concept-bgp` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 4: Cloud-Native Telecom

### Parent Block: Network Virtualisation
- **Block ID:** `block-network-virtualization`
- **Type:** Core
- **Description:** Run network functions as software.
- **Sub-blocks:**
  - `Network functions virtualisation (NFV)` | **Sub-block ID:** `concept-nfv` | **Status:** Required
  - `Software-defined networking (SDN)` | **Sub-block ID:** `concept-sdn` | **Status:** Required | **Shared with:** 1 other branch
  - `Cloud-native network functions` | **Sub-block ID:** `concept-cloud-native-network-functions` | **Status:** Required
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Open RAN & Lab Networks
- **Block ID:** `block-open-ran-labs`
- **Type:** Core
- **Description:** Build and test networks with open software.
- **Sub-blocks:**
  - `Open RAN` | **Sub-block ID:** `concept-open-ran` | **Status:** Required
  - `Open5GS / srsRAN` | **Sub-block ID:** `tool-open5gs-srsran` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-telecom-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Run a private 4G or 5G network in a lab with Open5GS and srsRAN, and capture and explain its signalling.

---

## Stage 5: Going Further

### Parent Block: Satellite & 6G
- **Block ID:** `block-telecom-frontiers`
- **Type:** Optional
- **Description:** Where telecom is heading.
- **Sub-blocks:**
  - `Satellite communications (non-terrestrial networks)` | **Sub-block ID:** `concept-satellite-communications` | **Status:** Required
  - `6G research directions` | **Sub-block ID:** `concept-6g-research` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-telecom-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design a private 5G network for a factory or campus: spectrum, RAN layout, core deployment, slicing and security.

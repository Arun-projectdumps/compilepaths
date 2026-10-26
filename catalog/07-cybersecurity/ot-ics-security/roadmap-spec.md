# OT / ICS Security Roadmap

*Shelf 7: Cybersecurity · branch `ot-ics-security` · prefix `ot`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- IT security and networking foundations come first; they are shared with the rest of the shelf.
- How industrial systems work comes before securing them, because safety and uptime come first in OT.
- The Purdue model and segmentation are core: most OT defence is about keeping IT problems away from control systems.
- IEC 62443 gets its own block as the main OT security standard.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, dfir, malware, appsec, cloudsec, netsec, cti, grc
- **Sub-blocks:**
  - `CIA triad` | **Sub-block ID:** `concept-cia-triad` | **Status:** Required | **Shared with:** 9 other branches
  - `Threats, vulnerabilities & risk` | **Sub-block ID:** `concept-threats-vulnerabilities-risk` | **Status:** Required | **Shared with:** 9 other branches
  - `Authentication vs authorization` | **Sub-block ID:** `concept-authn-authz` | **Status:** Required | **Shared with:** 9 other branches
  - `Defense in depth` | **Sub-block ID:** `concept-defense-in-depth` | **Status:** Required | **Shared with:** 9 other branches
  - `Cryptography basics (hashing, symmetric, asymmetric)` | **Sub-block ID:** `concept-cryptography-basics` | **Status:** Required | **Shared with:** 11 other branches
  - `Security frameworks (NIST CSF, CIS Controls)` | **Sub-block ID:** `concept-security-frameworks` | **Status:** Required | **Shared with:** 10 other branches

### Parent Block: Networking for Operations
- **Block ID:** `block-networking-for-ops`
- **Type:** Core
- **Description:** The networking you need to run and debug services.
- **Shared with:** devops, sre, cloud, carch, sysadmin, pentest, soc, dfir, malware, cloudsec, netsec, cti
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Running DNS (records, TTLs, resolution)` | **Sub-block ID:** `concept-dns-operations` | **Status:** Required | **Shared with:** 12 other branches
  - `Load balancers & reverse proxies` | **Sub-block ID:** `concept-load-balancers` | **Status:** Required | **Shared with:** 12 other branches
  - `Firewalls & security groups` | **Sub-block ID:** `concept-firewalls-security-groups` | **Status:** Required | **Shared with:** 13 other branches
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `VPNs & virtual private clouds` | **Sub-block ID:** `concept-vpn-vpc` | **Status:** Required | **Shared with:** 13 other branches
  - `Network troubleshooting (ping, dig, curl, traceroute)` | **Sub-block ID:** `concept-network-troubleshooting` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Packet Analysis
- **Block ID:** `block-packet-analysis`
- **Type:** Core
- **Description:** See exactly what is crossing the network.
- **Shared with:** pentest, soc, netsec, neteng
- **Sub-blocks:**
  - `Wireshark` | **Sub-block ID:** `tool-wireshark` | **Status:** Required | **Shared with:** 5 other branches
  - `tcpdump` | **Sub-block ID:** `tool-tcpdump` | **Status:** Required | **Shared with:** 4 other branches
  - `Common protocols on the wire (HTTP, DNS, SMTP, SSH)` | **Sub-block ID:** `concept-common-protocols` | **Status:** Required | **Shared with:** 4 other branches
  - `Reading packet captures` | **Sub-block ID:** `concept-reading-pcaps` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Industrial Systems

### Parent Block: How Industrial Control Systems Work
- **Block ID:** `block-ics-fundamentals`
- **Type:** Core
- **Description:** The machines and networks that run plants and utilities.
- **Sub-blocks:**
  - `PLCs, SCADA & HMIs` | **Sub-block ID:** `concept-ics-components` | **Status:** Required | **Shared with:** 1 other branch
  - `Industrial protocols (Modbus, DNP3, OPC UA)` | **Sub-block ID:** `concept-industrial-protocols` | **Status:** Required | **Shared with:** 1 other branch
  - `Purdue model` | **Sub-block ID:** `concept-purdue-model` | **Status:** Required
  - `IT vs OT priorities (safety, uptime)` | **Sub-block ID:** `concept-it-vs-ot` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-ot-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a small simulated ICS lab with a soft PLC and HMI, and capture and explain its industrial protocol traffic.

---

## Stage 3: Securing OT

### Parent Block: OT Security Controls
- **Block ID:** `block-ot-security`
- **Type:** Core
- **Description:** Protect control systems without breaking them.
- **Sub-blocks:**
  - `Network segmentation` | **Sub-block ID:** `concept-network-segmentation` | **Status:** Required | **Shared with:** 2 other branches
  - `OT network monitoring` | **Sub-block ID:** `concept-ot-monitoring` | **Status:** Required
  - `OT asset inventory` | **Sub-block ID:** `concept-ot-asset-inventory` | **Status:** Required
  - `Safety instrumented systems` | **Sub-block ID:** `concept-safety-systems` | **Status:** Required

### Parent Block: OT Standards
- **Block ID:** `block-iec-62443-block`
- **Type:** Core
- **Description:** The standards OT security programmes follow.
- **Sub-blocks:**
  - `IEC 62443` | **Sub-block ID:** `concept-iec-62443` | **Status:** Required
  - `Lessons from major ICS incidents` | **Sub-block ID:** `concept-ics-incident-history` | **Status:** Required

### Parent Block: Incident Response
- **Block ID:** `block-incident-response`
- **Type:** Core
- **Description:** Contain an attack and get the business back to normal.
- **Shared with:** soc, dfir
- **Sub-blocks:**
  - `Incident response lifecycle (NIST)` | **Sub-block ID:** `concept-ir-lifecycle` | **Status:** Required | **Shared with:** 2 other branches
  - `Containment, eradication & recovery` | **Sub-block ID:** `concept-containment-eradication` | **Status:** Required | **Shared with:** 2 other branches
  - `Incident response playbooks` | **Sub-block ID:** `concept-ir-playbooks` | **Status:** Required | **Shared with:** 2 other branches
  - `Communicating during an incident` | **Sub-block ID:** `concept-ir-communication` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-ot-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write an OT security assessment for a simulated plant: asset inventory, zones and conduits, risks and a monitoring plan.

# Threat Intelligence Roadmap

*Shelf 7: Cybersecurity · branch `threat-intelligence` · prefix `cti`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Security foundations and MITRE ATT&CK come first; intelligence describes adversaries in those terms.
- The intelligence lifecycle comes before tools, because intelligence starts with a question someone needs answered.
- OSINT is a core collection skill and is shared with penetration testing.
- Analytic rigour and writing are core: intelligence is only useful if decision-makers trust and read it.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, dfir, malware, appsec, cloudsec, netsec, grc, ot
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
- **Shared with:** devops, sre, cloud, carch, sysadmin, pentest, soc, dfir, malware, cloudsec, netsec, ot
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
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

---

## Stage 2: Intelligence Fundamentals

### Parent Block: Threat Intelligence Fundamentals
- **Block ID:** `block-threat-intel-fundamentals`
- **Type:** Core
- **Description:** What threat intelligence is and how it is produced.
- **Sub-blocks:**
  - `Intelligence lifecycle` | **Sub-block ID:** `concept-intel-lifecycle` | **Status:** Required
  - `Strategic, operational & tactical intelligence` | **Sub-block ID:** `concept-intel-levels` | **Status:** Required
  - `Threat actors & campaigns` | **Sub-block ID:** `concept-threat-actors` | **Status:** Required
  - `MITRE ATT&CK` | **Sub-block ID:** `concept-mitre-attack` | **Status:** Required | **Shared with:** 2 other branches
  - `Kill chain & diamond model` | **Sub-block ID:** `concept-kill-chain-diamond` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-cti-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write a profile of a well-documented threat group from public reports, mapped to MITRE ATT&CK.

---

## Stage 3: Collection & Analysis

### Parent Block: Collection
- **Block ID:** `block-intel-collection`
- **Type:** Core
- **Description:** Gather information from many sources.
- **Sub-blocks:**
  - `Open-source intelligence (OSINT)` | **Sub-block ID:** `concept-osint` | **Status:** Required | **Shared with:** 1 other branch
  - `Indicators of compromise (IOCs)` | **Sub-block ID:** `concept-iocs` | **Status:** Required | **Shared with:** 2 other branches
  - `Threat feeds & sharing communities` | **Sub-block ID:** `concept-intel-feeds` | **Status:** Required

### Parent Block: Intelligence Platforms
- **Block ID:** `block-intel-platforms`
- **Type:** Core
- **Description:** Store, share and use intelligence.
- **Sub-blocks:**
  - `MISP / OpenCTI` | **Sub-block ID:** `tool-misp-opencti` | **Status:** Required
  - `STIX & TAXII` | **Sub-block ID:** `concept-stix-taxii` | **Status:** Required

### Parent Block: Analysis & Writing
- **Block ID:** `block-intel-analysis`
- **Type:** Core
- **Description:** Turn information into judgements people can act on.
- **Sub-blocks:**
  - `Structured analytic techniques` | **Sub-block ID:** `concept-structured-analytic-techniques` | **Status:** Required
  - `Cognitive bias in analysis` | **Sub-block ID:** `concept-cognitive-bias` | **Status:** Required
  - `Writing intelligence reports` | **Sub-block ID:** `concept-intel-reports` | **Status:** Required

---

## Stage 4: Using Intelligence

### Parent Block: From Intelligence to Defence
- **Block ID:** `block-intel-to-defense`
- **Type:** Core
- **Description:** Make intelligence change what defenders do.
- **Sub-blocks:**
  - `Writing detection rules (Sigma, KQL, SPL)` | **Sub-block ID:** `concept-detection-rules` | **Status:** Required | **Shared with:** 2 other branches
  - `Hypothesis-driven hunting` | **Sub-block ID:** `concept-hypothesis-hunting` | **Status:** Required | **Shared with:** 1 other branch
  - `Intelligence requirements from stakeholders` | **Sub-block ID:** `concept-intel-requirements` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-cti-advanced-projects`
- **Type:** Checkpoint
- **Description:** Produce a monthly threat report for a fictional company in your sector, with detections and recommendations.

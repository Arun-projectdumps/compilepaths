# Incident Response & Digital Forensics Roadmap

*Shelf 7: Cybersecurity · branch `incident-response-and-digital-forensics` · prefix `dfir`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Operating system internals (Windows and Linux) come first; evidence lives in their logs, memory and file systems.
- Incident response comes before deep forensics, since containing an attack is more urgent than explaining it.
- Evidence handling is the first forensics item: mishandled evidence cannot be used.
- Malware fundamentals are shared with the Malware Analysis branch.
- Reporting is core, because forensic findings often end up in front of management, regulators or courts.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, malware, appsec, cloudsec, netsec, cti, grc, ot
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
- **Shared with:** devops, sre, cloud, carch, sysadmin, pentest, soc, malware, cloudsec, netsec, cti, ot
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
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Windows for Security
- **Block ID:** `block-windows-for-security`
- **Type:** Core
- **Description:** How Windows works, from a security point of view.
- **Shared with:** pentest, soc, malware
- **Sub-blocks:**
  - `Processes, services & the registry` | **Sub-block ID:** `concept-windows-internals-basics` | **Status:** Required | **Shared with:** 3 other branches
  - `Active Directory` | **Sub-block ID:** `tool-active-directory` | **Status:** Required | **Shared with:** 4 other branches
  - `PowerShell` | **Sub-block ID:** `tool-powershell` | **Status:** Required | **Shared with:** 5 other branches
  - `Windows event logs` | **Sub-block ID:** `concept-windows-event-logs` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 2: Incident Response

### Parent Block: Incident Response
- **Block ID:** `block-incident-response`
- **Type:** Core
- **Description:** Contain an attack and get the business back to normal.
- **Shared with:** soc, ot
- **Sub-blocks:**
  - `Incident response lifecycle (NIST)` | **Sub-block ID:** `concept-ir-lifecycle` | **Status:** Required | **Shared with:** 2 other branches
  - `Containment, eradication & recovery` | **Sub-block ID:** `concept-containment-eradication` | **Status:** Required | **Shared with:** 2 other branches
  - `Incident response playbooks` | **Sub-block ID:** `concept-ir-playbooks` | **Status:** Required | **Shared with:** 2 other branches
  - `Communicating during an incident` | **Sub-block ID:** `concept-ir-communication` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: SIEM & Log Analysis
- **Block ID:** `block-siem-log-analysis`
- **Type:** Core
- **Description:** Collect logs and turn them into detections.
- **Shared with:** soc
- **Sub-blocks:**
  - `Log sources (endpoint, network, cloud)` | **Sub-block ID:** `concept-log-sources` | **Status:** Required | **Shared with:** 1 other branch
  - `Windows event logs` | **Sub-block ID:** `concept-windows-event-logs` | **Status:** Required | **Shared with:** 3 other branches
  - `Splunk` | **Sub-block ID:** `tool-splunk` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Elastic Security` | **Sub-block ID:** `tool-elastic-security` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Microsoft Sentinel` | **Sub-block ID:** `tool-microsoft-sentinel` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Writing detection rules (Sigma, KQL, SPL)` | **Sub-block ID:** `concept-detection-rules` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-dfir-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write an incident response playbook for ransomware and run it as a tabletop exercise with friends or classmates.

---

## Stage 3: Forensics

### Parent Block: Digital Forensics
- **Block ID:** `block-digital-forensics`
- **Type:** Core
- **Description:** Collect and examine evidence without spoiling it.
- **Sub-blocks:**
  - `Evidence handling & chain of custody` | **Sub-block ID:** `concept-evidence-handling` | **Status:** Required
  - `Disk & file-system forensics` | **Sub-block ID:** `concept-disk-forensics` | **Status:** Required
  - `Memory forensics` | **Sub-block ID:** `concept-memory-forensics` | **Status:** Required
  - `Volatility` | **Sub-block ID:** `tool-volatility` | **Status:** Required
  - `Autopsy` | **Sub-block ID:** `tool-autopsy` | **Status:** Required
  - `Timeline analysis` | **Sub-block ID:** `concept-timeline-analysis` | **Status:** Required

### Parent Block: Network & Cloud Forensics
- **Block ID:** `block-network-cloud-forensics`
- **Type:** Core
- **Description:** Evidence beyond a single disk.
- **Sub-blocks:**
  - `Network forensics` | **Sub-block ID:** `concept-network-forensics` | **Status:** Required | **Shared with:** 1 other branch
  - `Wireshark` | **Sub-block ID:** `tool-wireshark` | **Status:** Required | **Shared with:** 5 other branches
  - `Cloud forensics & logs` | **Sub-block ID:** `concept-cloud-forensics` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Malware Analysis Fundamentals
- **Block ID:** `block-malware-fundamentals`
- **Type:** Core
- **Description:** Understand what a suspicious file does, safely, so it can be detected and removed.
- **Shared with:** malware, re
- **Sub-blocks:**
  - `Malware categories` | **Sub-block ID:** `concept-malware-types` | **Status:** Required | **Shared with:** 2 other branches
  - `Isolated analysis environments` | **Sub-block ID:** `concept-malware-lab-safety` | **Status:** Required | **Shared with:** 2 other branches
  - `Static analysis` | **Sub-block ID:** `concept-static-analysis-malware` | **Status:** Required | **Shared with:** 2 other branches
  - `Behavioural analysis in a sandbox` | **Sub-block ID:** `concept-behavioral-analysis-malware` | **Status:** Required | **Shared with:** 2 other branches
  - `YARA rules` | **Sub-block ID:** `tool-yara` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-dfir-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Analyse a public forensic image and memory capture, build a timeline of the incident and identify the root cause.

---

## Stage 4: Reporting

### Parent Block: Forensic Reporting
- **Block ID:** `block-forensic-reporting`
- **Type:** Core
- **Description:** Present findings that stand up to scrutiny.
- **Sub-blocks:**
  - `Forensic reports` | **Sub-block ID:** `concept-forensic-reports` | **Status:** Required
  - `Legal & regulatory considerations` | **Sub-block ID:** `concept-legal-considerations` | **Status:** Required
  - `Lessons-learned reviews` | **Sub-block ID:** `concept-lessons-learned` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-dfir-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a full simulated incident in your lab: detection, containment, forensic analysis and a final report for management.

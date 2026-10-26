# SOC Analysis (Blue Team) Roadmap

*Shelf 7: Cybersecurity · branch `soc-analysis-blue-team` · prefix `soc`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Networking, Linux and Windows logs come first, because alerts are only meaningful if you know what normal looks like.
- SIEM and log analysis come before triage: an analyst lives in the SIEM.
- MITRE ATT&CK is used to label and reason about alerts, so it sits in the triage block.
- Incident response is shared with the DFIR branch, so moving from SOC to IR keeps progress.
- Automation closes the path; it is how SOC teams handle growing alert volume.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, dfir, malware, appsec, cloudsec, netsec, cti, grc, ot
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
- **Shared with:** devops, sre, cloud, carch, sysadmin, pentest, dfir, malware, cloudsec, netsec, cti, ot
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
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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
- **Shared with:** pentest, dfir, malware
- **Sub-blocks:**
  - `Processes, services & the registry` | **Sub-block ID:** `concept-windows-internals-basics` | **Status:** Required | **Shared with:** 3 other branches
  - `Active Directory` | **Sub-block ID:** `tool-active-directory` | **Status:** Required | **Shared with:** 4 other branches
  - `PowerShell` | **Sub-block ID:** `tool-powershell` | **Status:** Required | **Shared with:** 5 other branches
  - `Windows event logs` | **Sub-block ID:** `concept-windows-event-logs` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Packet Analysis
- **Block ID:** `block-packet-analysis`
- **Type:** Core
- **Description:** See exactly what is crossing the network.
- **Shared with:** pentest, netsec, ot, neteng
- **Sub-blocks:**
  - `Wireshark` | **Sub-block ID:** `tool-wireshark` | **Status:** Required | **Shared with:** 5 other branches
  - `tcpdump` | **Sub-block ID:** `tool-tcpdump` | **Status:** Required | **Shared with:** 4 other branches
  - `Common protocols on the wire (HTTP, DNS, SMTP, SSH)` | **Sub-block ID:** `concept-common-protocols` | **Status:** Required | **Shared with:** 4 other branches
  - `Reading packet captures` | **Sub-block ID:** `concept-reading-pcaps` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Monitoring

### Parent Block: SIEM & Log Analysis
- **Block ID:** `block-siem-log-analysis`
- **Type:** Core
- **Description:** Collect logs and turn them into detections.
- **Shared with:** dfir
- **Sub-blocks:**
  - `Log sources (endpoint, network, cloud)` | **Sub-block ID:** `concept-log-sources` | **Status:** Required | **Shared with:** 1 other branch
  - `Windows event logs` | **Sub-block ID:** `concept-windows-event-logs` | **Status:** Required | **Shared with:** 3 other branches
  - `Splunk` | **Sub-block ID:** `tool-splunk` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Elastic Security` | **Sub-block ID:** `tool-elastic-security` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Microsoft Sentinel` | **Sub-block ID:** `tool-microsoft-sentinel` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Writing detection rules (Sigma, KQL, SPL)` | **Sub-block ID:** `concept-detection-rules` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Endpoint Security
- **Block ID:** `block-endpoint-security`
- **Type:** Core
- **Description:** Protect and watch laptops and servers.
- **Sub-blocks:**
  - `Endpoint detection & response (EDR)` | **Sub-block ID:** `concept-edr` | **Status:** Required
  - `Endpoint hardening` | **Sub-block ID:** `concept-endpoint-hardening` | **Status:** Required
  - `Email security` | **Sub-block ID:** `concept-email-security` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-soc-beginner-projects`
- **Type:** Checkpoint
- **Description:** Set up a free SIEM in a home lab, send it logs from a Windows and a Linux machine, and build three detections.

---

## Stage 3: Triage & Response

### Parent Block: Alert Triage
- **Block ID:** `block-alert-triage`
- **Type:** Core
- **Description:** Decide quickly which alerts are real.
- **Sub-blocks:**
  - `Alert triage process` | **Sub-block ID:** `concept-alert-triage-process` | **Status:** Required
  - `Phishing analysis` | **Sub-block ID:** `concept-phishing-analysis` | **Status:** Required
  - `Indicators of compromise (IOCs)` | **Sub-block ID:** `concept-iocs` | **Status:** Required | **Shared with:** 2 other branches
  - `MITRE ATT&CK` | **Sub-block ID:** `concept-mitre-attack` | **Status:** Required | **Shared with:** 2 other branches
  - `Tuning false positives` | **Sub-block ID:** `concept-false-positive-tuning` | **Status:** Required

### Parent Block: Incident Response
- **Block ID:** `block-incident-response`
- **Type:** Core
- **Description:** Contain an attack and get the business back to normal.
- **Shared with:** dfir, ot
- **Sub-blocks:**
  - `Incident response lifecycle (NIST)` | **Sub-block ID:** `concept-ir-lifecycle` | **Status:** Required | **Shared with:** 2 other branches
  - `Containment, eradication & recovery` | **Sub-block ID:** `concept-containment-eradication` | **Status:** Required | **Shared with:** 2 other branches
  - `Incident response playbooks` | **Sub-block ID:** `concept-ir-playbooks` | **Status:** Required | **Shared with:** 2 other branches
  - `Communicating during an incident` | **Sub-block ID:** `concept-ir-communication` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Threat Hunting
- **Block ID:** `block-threat-hunting`
- **Type:** Optional
- **Description:** Look for threats that no alert caught.
- **Sub-blocks:**
  - `Hypothesis-driven hunting` | **Sub-block ID:** `concept-hypothesis-hunting` | **Status:** Required | **Shared with:** 1 other branch
  - `Hunting queries` | **Sub-block ID:** `concept-hunting-queries` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-soc-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Investigate the alerts in a public SOC training dataset (e.g. Boss of the SOC) and write up each case.

---

## Stage 4: Scaling the SOC

### Parent Block: Security Automation
- **Block ID:** `block-security-automation`
- **Type:** Core
- **Description:** Automate repetitive security work.
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `SOAR & playbook automation` | **Sub-block ID:** `concept-soar` | **Status:** Required
  - `Working with security tool APIs` | **Sub-block ID:** `concept-security-apis` | **Status:** Required

### Parent Block: Vulnerability Management
- **Block ID:** `block-vulnerability-management`
- **Type:** Core
- **Description:** Find, prioritise and fix weaknesses across an organisation.
- **Sub-blocks:**
  - `Vulnerability scanning` | **Sub-block ID:** `concept-vulnerability-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Nessus / OpenVAS` | **Sub-block ID:** `tool-nessus-openvas` | **Status:** Required | **Shared with:** 1 other branch
  - `Severity scoring (CVSS)` | **Sub-block ID:** `concept-cvss` | **Status:** Required | **Shared with:** 1 other branch
  - `Patch management` | **Sub-block ID:** `concept-patch-management` | **Status:** Required | **Shared with:** 1 other branch
  - `Risk-based prioritisation` | **Sub-block ID:** `concept-risk-based-prioritization` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: AI in the SOC
- **Block ID:** `block-ai-in-soc`
- **Type:** Optional
- **Description:** Use AI assistants for triage, carefully.
- **Sub-blocks:**
  - `AI copilots for triage & investigation` | **Sub-block ID:** `concept-ai-soc-copilots` | **Status:** Required
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-soc-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build an automated triage playbook that enriches, scores and routes alerts, and measure the time it saves.

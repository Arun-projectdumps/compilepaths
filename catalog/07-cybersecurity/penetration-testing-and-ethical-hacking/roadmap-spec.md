# Penetration Testing & Ethical Hacking Roadmap

*Shelf 7: Cybersecurity · branch `penetration-testing-and-ethical-hacking` · prefix `pentest`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Networking, Linux and Windows come first: you cannot test systems you do not understand.
- Authorisation, ethics and a legal home lab come before any testing; testing without permission is a crime.
- Testing follows the professional order: scope, discovery, assessment, then reporting.
- Reporting is a full block, because the report and its fixes are what a client pays for.
- Certifications are resources inside blocks, not branches; the roadmap stays focused on skills.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** soc, dfir, malware, appsec, cloudsec, netsec, cti, grc, ot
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
- **Shared with:** devops, sre, cloud, carch, sysadmin, soc, dfir, malware, cloudsec, netsec, cti, ot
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
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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
- **Shared with:** soc, dfir, malware
- **Sub-blocks:**
  - `Processes, services & the registry` | **Sub-block ID:** `concept-windows-internals-basics` | **Status:** Required | **Shared with:** 3 other branches
  - `Active Directory` | **Sub-block ID:** `tool-active-directory` | **Status:** Required | **Shared with:** 4 other branches
  - `PowerShell` | **Sub-block ID:** `tool-powershell` | **Status:** Required | **Shared with:** 5 other branches
  - `Windows event logs` | **Sub-block ID:** `concept-windows-event-logs` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Packet Analysis
- **Block ID:** `block-packet-analysis`
- **Type:** Core
- **Description:** See exactly what is crossing the network.
- **Shared with:** soc, netsec, ot, neteng
- **Sub-blocks:**
  - `Wireshark` | **Sub-block ID:** `tool-wireshark` | **Status:** Required | **Shared with:** 5 other branches
  - `tcpdump` | **Sub-block ID:** `tool-tcpdump` | **Status:** Required | **Shared with:** 4 other branches
  - `Common protocols on the wire (HTTP, DNS, SMTP, SSH)` | **Sub-block ID:** `concept-common-protocols` | **Status:** Required | **Shared with:** 4 other branches
  - `Reading packet captures` | **Sub-block ID:** `concept-reading-pcaps` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Lab & Scripting

### Parent Block: Your Security Lab
- **Block ID:** `block-security-lab`
- **Type:** Core
- **Description:** A safe, legal place to practise.
- **Sub-blocks:**
  - `Building a home lab with virtual machines` | **Sub-block ID:** `concept-home-lab` | **Status:** Required
  - `Virtual machines & hypervisors` | **Sub-block ID:** `concept-virtualization-concepts` | **Status:** Required | **Shared with:** 1 other branch
  - `Laws, authorisation & ethics` | **Sub-block ID:** `concept-legal-ethics-security` | **Status:** Required
  - `Practice platforms (TryHackMe, Hack The Box)` | **Sub-block ID:** `tool-practice-platforms-sec` | **Status:** Required

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-pentest-beginner-projects`
- **Type:** Checkpoint
- **Description:** Complete 20 beginner rooms on a legal practice platform and write a short walkthrough of each in your own words.

---

## Stage 3: Assessment

### Parent Block: Discovery & Assessment
- **Block ID:** `block-security-assessment`
- **Type:** Core
- **Description:** Map an authorised target and find its weaknesses.
- **Sub-blocks:**
  - `Open-source intelligence (OSINT)` | **Sub-block ID:** `concept-osint` | **Status:** Required | **Shared with:** 1 other branch
  - `Nmap` | **Sub-block ID:** `tool-nmap` | **Status:** Required
  - `Vulnerability scanning` | **Sub-block ID:** `concept-vulnerability-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Nessus / OpenVAS` | **Sub-block ID:** `tool-nessus-openvas` | **Status:** Required | **Shared with:** 1 other branch
  - `Testing methodologies (PTES, OWASP)` | **Sub-block ID:** `concept-pentest-methodology` | **Status:** Required

### Parent Block: Web Application Security Testing
- **Block ID:** `block-web-security-testing`
- **Type:** Core
- **Description:** Find the common web weaknesses so they can be fixed.
- **Shared with:** appsec
- **Sub-blocks:**
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches
  - `Burp Suite` | **Sub-block ID:** `tool-burp-suite` | **Status:** Required | **Shared with:** 1 other branch
  - `API security testing` | **Sub-block ID:** `concept-api-security-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `OWASP Web Security Testing Guide` | **Sub-block ID:** `concept-owasp-testing-guide` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-pentest-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Assess a deliberately vulnerable lab app (e.g. OWASP Juice Shop) and write a professional report with fixes.

---

## Stage 4: Professional Practice

### Parent Block: Scoping & Reporting
- **Block ID:** `block-security-reporting`
- **Type:** Core
- **Description:** Agree what is in scope, and explain findings so they get fixed.
- **Sub-blocks:**
  - `Scope, authorisation & rules of engagement` | **Sub-block ID:** `concept-rules-of-engagement` | **Status:** Required
  - `Severity scoring (CVSS)` | **Sub-block ID:** `concept-cvss` | **Status:** Required | **Shared with:** 1 other branch
  - `Writing findings & remediation advice` | **Sub-block ID:** `concept-security-findings-reports` | **Status:** Required

### Parent Block: AI & LLM Security
- **Block ID:** `block-ai-security`
- **Type:** Core
- **Description:** Defend the new risks that AI systems bring.
- **Shared with:** appsec, cloudsec
- **Sub-blocks:**
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches
  - `OWASP Top 10 for LLM applications` | **Sub-block ID:** `concept-owasp-llm-top-10` | **Status:** Required | **Shared with:** 2 other branches
  - `Guardrails & monitoring for AI systems` | **Sub-block ID:** `concept-ai-guardrails-security` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Capture the Flag
- **Block ID:** `block-ctf-practice`
- **Type:** Optional
- **Description:** Legal competitions that sharpen practical skills.
- **Shared with:** re, crypto
- **Sub-blocks:**
  - `CTF competitions` | **Sub-block ID:** `concept-ctf` | **Status:** Required | **Shared with:** 2 other branches
  - `picoCTF & CTFtime` | **Sub-block ID:** `tool-picoctf-ctftime` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-pentest-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a mock engagement in your own lab: written scope, testing, an executive summary and technical findings with remediation.

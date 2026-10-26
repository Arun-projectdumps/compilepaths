# Network Security Roadmap

*Shelf 7: Cybersecurity · branch `network-security` · prefix `netsec`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Networking and packet analysis come first: network security is networking with an adversary in mind.
- Defences (firewalls, segmentation, IDS) come before monitoring, so you know what the monitoring protects.
- Secure protocols and applied cryptography are shared with the Cryptography branch.
- Zero trust closes the path, since it is replacing the traditional network perimeter.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, dfir, malware, appsec, cloudsec, cti, grc, ot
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
- **Shared with:** devops, sre, cloud, carch, sysadmin, pentest, soc, dfir, malware, cloudsec, cti, ot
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
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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
- **Shared with:** pentest, soc, ot, neteng
- **Sub-blocks:**
  - `Wireshark` | **Sub-block ID:** `tool-wireshark` | **Status:** Required | **Shared with:** 5 other branches
  - `tcpdump` | **Sub-block ID:** `tool-tcpdump` | **Status:** Required | **Shared with:** 4 other branches
  - `Common protocols on the wire (HTTP, DNS, SMTP, SSH)` | **Sub-block ID:** `concept-common-protocols` | **Status:** Required | **Shared with:** 4 other branches
  - `Reading packet captures` | **Sub-block ID:** `concept-reading-pcaps` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Network Defences

### Parent Block: Network Defences
- **Block ID:** `block-network-defenses`
- **Type:** Core
- **Description:** Control what can talk to what.
- **Sub-blocks:**
  - `Firewalls & security groups` | **Sub-block ID:** `concept-firewalls-security-groups` | **Status:** Required | **Shared with:** 13 other branches
  - `Network segmentation` | **Sub-block ID:** `concept-network-segmentation` | **Status:** Required | **Shared with:** 2 other branches
  - `IDS/IPS (Snort, Suricata)` | **Sub-block ID:** `concept-ids-ips` | **Status:** Required
  - `Network access control` | **Sub-block ID:** `concept-network-access-control` | **Status:** Required
  - `VPNs & virtual private clouds` | **Sub-block ID:** `concept-vpn-vpc` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-netsec-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a segmented home-lab network with a firewall and an IDS, and show which traffic each segment allows.

---

## Stage 3: Protocols & Threats

### Parent Block: Applied Cryptography
- **Block ID:** `block-applied-cryptography`
- **Type:** Core
- **Description:** Use cryptography correctly in real systems.
- **Shared with:** crypto
- **Sub-blocks:**
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `PKI & certificates` | **Sub-block ID:** `concept-pki-certificates` | **Status:** Required | **Shared with:** 1 other branch
  - `Key management` | **Sub-block ID:** `concept-key-management` | **Status:** Required | **Shared with:** 2 other branches
  - `Using crypto libraries safely` | **Sub-block ID:** `concept-crypto-libraries` | **Status:** Required | **Shared with:** 1 other branch
  - `Common crypto implementation mistakes` | **Sub-block ID:** `concept-crypto-mistakes` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Network Threats & Mitigation
- **Block ID:** `block-network-threats`
- **Type:** Core
- **Description:** Recognise common network attacks and stop them.
- **Sub-blocks:**
  - `Common network attack types` | **Sub-block ID:** `concept-network-attack-types` | **Status:** Required
  - `DDoS & mitigation` | **Sub-block ID:** `concept-ddos-mitigation` | **Status:** Required
  - `Wireless security` | **Sub-block ID:** `concept-wireless-security` | **Status:** Required
  - `DNS security` | **Sub-block ID:** `concept-dns-security` | **Status:** Required

---

## Stage 4: Monitoring & Architecture

### Parent Block: Network Security Monitoring
- **Block ID:** `block-network-monitoring-sec`
- **Type:** Core
- **Description:** Spot attacks in network traffic.
- **Sub-blocks:**
  - `NetFlow & network monitoring` | **Sub-block ID:** `concept-netflow-monitoring` | **Status:** Required | **Shared with:** 1 other branch
  - `Network forensics` | **Sub-block ID:** `concept-network-forensics` | **Status:** Required | **Shared with:** 1 other branch
  - `Zeek` | **Sub-block ID:** `tool-zeek` | **Status:** Required

### Parent Block: Zero Trust Networking
- **Block ID:** `block-zero-trust-networking`
- **Type:** Core
- **Description:** Trust no network location by default.
- **Sub-blocks:**
  - `Zero trust architecture` | **Sub-block ID:** `concept-zero-trust` | **Status:** Required | **Shared with:** 2 other branches
  - `Identity-aware proxies & ZTNA` | **Sub-block ID:** `concept-identity-aware-proxies` | **Status:** Required
  - `Microsegmentation` | **Sub-block ID:** `concept-microsegmentation` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-netsec-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design a zero-trust network for a small company, with monitoring that catches a simulated attack in your lab.

# System Administration Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `system-administration` · prefix `sysadmin`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Linux and Windows are both covered: most organisations run both, and sysadmins are expected to handle each.
- Networking and core IT services (DNS, DHCP, directory) come before automation, so you know what you are automating.
- Backups and security basics are core, because a sysadmin's first duty is not losing data or access.
- Automation (Ansible, PowerShell, scripting) replaces repetitive manual work and leads naturally into DevOps.
- Cloud is linked at the end as the next step, not a requirement.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, qa, devops, sre, cloud
- **Sub-blocks:**
  - `How does the internet work?` | **Sub-block ID:** `concept-how-internet-works` | **Status:** Required | **Shared with:** 12 other branches
  - `What is HTTP/HTTPS?` | **Sub-block ID:** `concept-http` | **Status:** Required | **Shared with:** 12 other branches
  - `DNS & domain names` | **Sub-block ID:** `concept-dns` | **Status:** Required | **Shared with:** 12 other branches
  - `What is hosting?` | **Sub-block ID:** `concept-hosting` | **Status:** Required | **Shared with:** 12 other branches
  - `Browsers & how they work` | **Sub-block ID:** `concept-browsers` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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

## Stage 2: Windows & Directory Services

### Parent Block: Windows Server Administration
- **Block ID:** `block-windows-server`
- **Type:** Core
- **Description:** Run Windows servers and the directory most companies depend on.
- **Sub-blocks:**
  - `Windows Server` | **Sub-block ID:** `tool-windows-server` | **Status:** Required
  - `Active Directory` | **Sub-block ID:** `tool-active-directory` | **Status:** Required | **Shared with:** 4 other branches
  - `Group Policy` | **Sub-block ID:** `concept-group-policy` | **Status:** Required
  - `PowerShell` | **Sub-block ID:** `tool-powershell` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-sysadmin-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a home lab with a Linux server and a Windows domain controller, join a client to the domain and share files between them.

---

## Stage 3: Networks & Services

### Parent Block: Networking for Operations
- **Block ID:** `block-networking-for-ops`
- **Type:** Core
- **Description:** The networking you need to run and debug services.
- **Shared with:** devops, sre, cloud, carch, pentest, soc, dfir, malware, cloudsec, netsec, cti, ot
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Running DNS (records, TTLs, resolution)` | **Sub-block ID:** `concept-dns-operations` | **Status:** Required | **Shared with:** 12 other branches
  - `Load balancers & reverse proxies` | **Sub-block ID:** `concept-load-balancers` | **Status:** Required | **Shared with:** 12 other branches
  - `Firewalls & security groups` | **Sub-block ID:** `concept-firewalls-security-groups` | **Status:** Required | **Shared with:** 13 other branches
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `VPNs & virtual private clouds` | **Sub-block ID:** `concept-vpn-vpc` | **Status:** Required | **Shared with:** 13 other branches
  - `Network troubleshooting (ping, dig, curl, traceroute)` | **Sub-block ID:** `concept-network-troubleshooting` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Core IT Services
- **Block ID:** `block-core-it-services`
- **Type:** Core
- **Description:** The services every office and server room needs.
- **Sub-blocks:**
  - `DHCP & DNS servers` | **Sub-block ID:** `concept-dhcp-dns-servers` | **Status:** Required | **Shared with:** 1 other branch
  - `File & print services` | **Sub-block ID:** `concept-file-print-services` | **Status:** Required
  - `Email & collaboration suites (Microsoft 365, Google Workspace)` | **Sub-block ID:** `concept-email-collaboration` | **Status:** Required
  - `Web servers (Nginx, Apache, IIS)` | **Sub-block ID:** `concept-web-servers` | **Status:** Required

### Parent Block: Virtualization
- **Block ID:** `block-virtualization`
- **Type:** Core
- **Description:** Run many servers on shared hardware.
- **Sub-blocks:**
  - `Virtual machines & hypervisors` | **Sub-block ID:** `concept-virtualization-concepts` | **Status:** Required | **Shared with:** 1 other branch
  - `VMware / Proxmox` | **Sub-block ID:** `tool-vmware-proxmox` | **Status:** Recommended
  - `Hyper-V` | **Sub-block ID:** `tool-hyper-v` | **Status:** Alternative

---

## Stage 4: Protect & Monitor

### Parent Block: Backups & Disaster Recovery
- **Block ID:** `block-backup-dr-sysadmin`
- **Type:** Core
- **Description:** Make sure systems and data can always be restored.
- **Sub-blocks:**
  - `Backup strategies (full, incremental, logical)` | **Sub-block ID:** `concept-backup-strategies` | **Status:** Required | **Shared with:** 1 other branch
  - `Testing restores regularly` | **Sub-block ID:** `concept-restore-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Disaster recovery planning` | **Sub-block ID:** `concept-disaster-recovery` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Security Basics for Admins
- **Block ID:** `block-sysadmin-security`
- **Type:** Core
- **Description:** Keep systems patched, locked down and audited.
- **Sub-blocks:**
  - `Patch management` | **Sub-block ID:** `concept-patch-management` | **Status:** Required | **Shared with:** 1 other branch
  - `System hardening` | **Sub-block ID:** `concept-system-hardening` | **Status:** Required
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches
  - `MFA & account security` | **Sub-block ID:** `concept-mfa-account-security` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Monitoring
- **Block ID:** `block-sysadmin-monitoring`
- **Type:** Core
- **Description:** Know about problems before users call.
- **Sub-blocks:**
  - `Zabbix / Nagios` | **Sub-block ID:** `tool-zabbix-nagios` | **Status:** Alternative
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Alternative | **Shared with:** 7 other branches
  - `Alerting` | **Sub-block ID:** `concept-alerting` | **Status:** Required | **Shared with:** 4 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches

---

## Stage 5: Automation & Service Management

### Parent Block: Configuration Management
- **Block ID:** `block-configuration-management`
- **Type:** Core
- **Description:** Keep many servers configured the same way.
- **Shared with:** devops
- **Sub-blocks:**
  - `Ansible` | **Sub-block ID:** `tool-ansible` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Chef / Puppet` | **Sub-block ID:** `tool-chef-puppet` | **Status:** Optional | **Shared with:** 1 other branch
  - `Idempotent configuration` | **Sub-block ID:** `concept-idempotent-configuration` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Programming for Automation
- **Block ID:** `block-ops-programming`
- **Type:** Choice
- **Description:** One language for automation scripts and tools.
- **Shared with:** devops, sre, plat, cloud
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches
  - `YAML & JSON` | **Sub-block ID:** `concept-yaml-json` | **Status:** Required | **Shared with:** 4 other branches
  - `Writing automation scripts & CLIs` | **Sub-block ID:** `concept-automation-scripts` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: IT Service Management
- **Block ID:** `block-it-service-management`
- **Type:** Core
- **Description:** Run IT as a reliable service.
- **Sub-blocks:**
  - `IT service management (ITIL)` | **Sub-block ID:** `concept-itil` | **Status:** Required
  - `Ticketing & help desk` | **Sub-block ID:** `concept-ticketing-helpdesk` | **Status:** Required
  - `Change management` | **Sub-block ID:** `concept-change-management` | **Status:** Required | **Shared with:** 2 other branches
  - `Asset & inventory management` | **Sub-block ID:** `concept-asset-inventory` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-sysadmin-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Automate the setup of five servers with Ansible and PowerShell, with monitoring, patching and tested backups.

---

## Stage 6: Going Further

### Parent Block: Next Steps: Cloud & DevOps
- **Block ID:** `block-sysadmin-next-steps`
- **Type:** Optional
- **Description:** Where many sysadmins go next.
- **Sub-blocks:**
  - `Cloud Fundamentals` | **Sub-block ID:** `block-cloud-fundamentals` | **Status:** Required | **Linked block** | **Shared with:** 6 other branches
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches
  - `Version Control` | **Sub-block ID:** `block-version-control` | **Status:** Required | **Linked block** | **Shared with:** 26 other branches

### Parent Block: AI for Operations
- **Block ID:** `block-ai-for-operations`
- **Type:** Optional
- **Description:** Use AI to cut noise and speed up incident work.
- **Shared with:** devops, sre
- **Sub-blocks:**
  - `AIOps & alert noise reduction` | **Sub-block ID:** `concept-aiops` | **Status:** Required | **Shared with:** 2 other branches
  - `AI-assisted incident analysis` | **Sub-block ID:** `concept-ai-incident-analysis` | **Status:** Required | **Shared with:** 2 other branches
  - `AI agents for runbook automation` | **Sub-block ID:** `concept-ai-runbook-automation` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-sysadmin-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run the IT for a small (real or simulated) office: directory, email, backups, monitoring, patching and a documented DR test.

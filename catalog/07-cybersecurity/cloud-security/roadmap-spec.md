# Cloud Security Roadmap

*Shelf 7: Cybersecurity · branch `cloud-security` · prefix `cloudsec`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Cloud fundamentals and one provider come first; they are shared with Cloud Engineering.
- Identity is the first security block, because in the cloud identity is the main perimeter.
- Detection and posture management come before Kubernetes and IaC security, which secure more specialised layers.
- Zero trust and compliance close the path, as they shape the whole cloud estate.

---

## Stage 1: Foundations

### Parent Block: Security Fundamentals
- **Block ID:** `block-security-fundamentals`
- **Type:** Core
- **Description:** The core ideas every security role is built on.
- **Shared with:** pentest, soc, dfir, malware, appsec, netsec, cti, grc, ot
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
- **Shared with:** devops, sre, cloud, carch, sysadmin, pentest, soc, dfir, malware, netsec, cti, ot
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
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Cloud Fundamentals
- **Block ID:** `block-cloud-fundamentals`
- **Type:** Core
- **Description:** How cloud providers work and what they give you.
- **Shared with:** devops, sre, cloud, carch, sysadmin, finops
- **Sub-blocks:**
  - `IaaS, PaaS & SaaS` | **Sub-block ID:** `concept-cloud-service-models` | **Status:** Required | **Shared with:** 6 other branches
  - `Regions & availability zones` | **Sub-block ID:** `concept-regions-availability-zones` | **Status:** Required | **Shared with:** 5 other branches
  - `Shared responsibility model` | **Sub-block ID:** `concept-shared-responsibility` | **Status:** Required | **Shared with:** 5 other branches
  - `Cloud identity & access management (IAM)` | **Sub-block ID:** `concept-cloud-iam` | **Status:** Required | **Shared with:** 6 other branches
  - `Compute (VMs, containers, functions)` | **Sub-block ID:** `concept-cloud-compute` | **Status:** Required | **Shared with:** 5 other branches
  - `Storage (object, block, file)` | **Sub-block ID:** `concept-cloud-storage-services` | **Status:** Required | **Shared with:** 5 other branches
  - `Cloud networking (VPC, subnets, gateways)` | **Sub-block ID:** `concept-cloud-networking` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Cloud Provider
- **Block ID:** `block-cloud-provider`
- **Type:** Choice
- **Description:** Go deep on one provider; the ideas transfer to the others.
- **Shared with:** devops, sre, cloud, carch
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches

---

## Stage 2: Identity & Data

### Parent Block: Cloud Identity Security
- **Block ID:** `block-cloud-identity-security`
- **Type:** Core
- **Description:** Control who can do what in the cloud.
- **Sub-blocks:**
  - `Cloud identity & access management (IAM)` | **Sub-block ID:** `concept-cloud-iam` | **Status:** Required | **Shared with:** 6 other branches
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches
  - `Identity federation & SSO` | **Sub-block ID:** `concept-identity-federation` | **Status:** Required | **Shared with:** 1 other branch
  - `MFA & account security` | **Sub-block ID:** `concept-mfa-account-security` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Data Protection
- **Block ID:** `block-cloud-data-protection`
- **Type:** Core
- **Description:** Keep data encrypted and under control.
- **Sub-blocks:**
  - `Encryption at rest & in transit` | **Sub-block ID:** `concept-encryption-at-rest` | **Status:** Required | **Shared with:** 3 other branches
  - `Key management` | **Sub-block ID:** `concept-key-management` | **Status:** Required | **Shared with:** 2 other branches
  - `Access control & PII handling` | **Sub-block ID:** `concept-access-control-pii` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-cloudsec-beginner-projects`
- **Type:** Checkpoint
- **Description:** Lock down a new cloud account: MFA, least-privilege roles, encrypted storage and an audit trail, documented step by step.

---

## Stage 3: Detection & Posture

### Parent Block: Cloud Detection & Posture
- **Block ID:** `block-cloud-detection-posture`
- **Type:** Core
- **Description:** Find misconfigurations and suspicious activity.
- **Sub-blocks:**
  - `Security posture & misconfiguration checks` | **Sub-block ID:** `concept-cloud-security-posture` | **Status:** Required | **Shared with:** 2 other branches
  - `Cloud audit logs & threat detection` | **Sub-block ID:** `concept-cloud-audit-logs` | **Status:** Required
  - `Cloud forensics & logs` | **Sub-block ID:** `concept-cloud-forensics` | **Status:** Required | **Shared with:** 1 other branch
  - `Common cloud misconfigurations` | **Sub-block ID:** `concept-common-cloud-misconfigurations` | **Status:** Required

---

## Stage 4: Platform Security

### Parent Block: Kubernetes
- **Block ID:** `block-kubernetes-fundamentals`
- **Type:** Core
- **Description:** Run containers at scale across many machines.
- **Shared with:** devops, sre, plat, cloud, devsecops
- **Sub-blocks:**
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Required | **Shared with:** 8 other branches
  - `Pods, deployments & services` | **Sub-block ID:** `concept-pods-deployments-services` | **Status:** Required | **Shared with:** 5 other branches
  - `ConfigMaps & secrets` | **Sub-block ID:** `concept-k8s-config-secrets` | **Status:** Required | **Shared with:** 5 other branches
  - `Networking & ingress` | **Sub-block ID:** `concept-k8s-networking-ingress` | **Status:** Required | **Shared with:** 5 other branches
  - `Persistent volumes & storage` | **Sub-block ID:** `concept-k8s-storage` | **Status:** Required | **Shared with:** 5 other branches
  - `Autoscaling` | **Sub-block ID:** `concept-autoscaling` | **Status:** Required | **Shared with:** 5 other branches
  - `Helm` | **Sub-block ID:** `tool-helm` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Infrastructure as Code
- **Block ID:** `block-infrastructure-as-code`
- **Type:** Core
- **Description:** Create and change infrastructure through reviewed code.
- **Shared with:** devops, sre, plat, cloud, devsecops
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Recommended | **Shared with:** 8 other branches
  - `OpenTofu` | **Sub-block ID:** `tool-opentofu` | **Status:** Alternative | **Shared with:** 5 other branches
  - `Pulumi` | **Sub-block ID:** `tool-pulumi` | **Status:** Alternative | **Shared with:** 5 other branches
  - `CloudFormation / Bicep` | **Sub-block ID:** `tool-cloudformation-bicep` | **Status:** Optional | **Shared with:** 5 other branches
  - `State, modules & environments` | **Sub-block ID:** `concept-iac-state-modules` | **Status:** Required | **Shared with:** 5 other branches
  - `Drift detection` | **Sub-block ID:** `concept-drift-detection` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Securing Containers & Code
- **Block ID:** `block-cloudsec-platform`
- **Type:** Core
- **Description:** Secure workloads and the code that creates them.
- **Sub-blocks:**
  - `Pod security & admission control` | **Sub-block ID:** `concept-pod-security` | **Status:** Required | **Shared with:** 1 other branch
  - `Policy as code (OPA, Kyverno)` | **Sub-block ID:** `concept-policy-as-code` | **Status:** Required | **Shared with:** 2 other branches
  - `IaC scanning (Checkov, tfsec)` | **Sub-block ID:** `concept-iac-scanning` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-cloudsec-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a cloud environment with automated posture checks, alerts on risky activity and policy-as-code guardrails.

---

## Stage 5: Architecture & Compliance

### Parent Block: Secure Cloud Architecture
- **Block ID:** `block-cloudsec-architecture`
- **Type:** Core
- **Description:** Design the whole estate to be secure by default.
- **Sub-blocks:**
  - `Zero trust architecture` | **Sub-block ID:** `concept-zero-trust` | **Status:** Required | **Shared with:** 2 other branches
  - `Landing zones & account structure` | **Sub-block ID:** `concept-landing-zones` | **Status:** Required | **Shared with:** 1 other branch
  - `Cloud compliance (CIS benchmarks, SOC 2, ISO 27001)` | **Sub-block ID:** `concept-cloud-compliance` | **Status:** Required

### Parent Block: AI & LLM Security
- **Block ID:** `block-ai-security`
- **Type:** Core
- **Description:** Defend the new risks that AI systems bring.
- **Shared with:** pentest, appsec
- **Sub-blocks:**
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches
  - `OWASP Top 10 for LLM applications` | **Sub-block ID:** `concept-owasp-llm-top-10` | **Status:** Required | **Shared with:** 2 other branches
  - `Guardrails & monitoring for AI systems` | **Sub-block ID:** `concept-ai-guardrails-security` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-cloudsec-advanced-projects`
- **Type:** Checkpoint
- **Description:** Design and build a secure multi-account landing zone with central logging, detections and compliance reporting.

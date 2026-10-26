# Site Reliability Engineering (SRE) Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `site-reliability-engineering-sre` · prefix `sre`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- SRE builds on the DevOps foundations (Linux, networking, scripting); those blocks are shared, so DevOps progress counts here.
- SRE principles (SLOs, error budgets, toil) come early, because they decide what is worth making more reliable.
- Observability comes before incident management: you cannot respond well to what you cannot see.
- Distributed systems theory is linked from Computer Science Fundamentals, since most outages are distributed-systems failures.
- Resilience and capacity work come last; they need data from monitoring and lessons from incidents.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, qa, devops, cloud, sysadmin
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
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Networking for Operations
- **Block ID:** `block-networking-for-ops`
- **Type:** Core
- **Description:** The networking you need to run and debug services.
- **Shared with:** devops, cloud, carch, sysadmin, pentest, soc, dfir, malware, cloudsec, netsec, cti, ot
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Running DNS (records, TTLs, resolution)` | **Sub-block ID:** `concept-dns-operations` | **Status:** Required | **Shared with:** 12 other branches
  - `Load balancers & reverse proxies` | **Sub-block ID:** `concept-load-balancers` | **Status:** Required | **Shared with:** 12 other branches
  - `Firewalls & security groups` | **Sub-block ID:** `concept-firewalls-security-groups` | **Status:** Required | **Shared with:** 13 other branches
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `VPNs & virtual private clouds` | **Sub-block ID:** `concept-vpn-vpc` | **Status:** Required | **Shared with:** 13 other branches
  - `Network troubleshooting (ping, dig, curl, traceroute)` | **Sub-block ID:** `concept-network-troubleshooting` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Programming for Automation
- **Block ID:** `block-ops-programming`
- **Type:** Choice
- **Description:** One language for automation scripts and tools.
- **Shared with:** devops, plat, cloud, sysadmin
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches
  - `YAML & JSON` | **Sub-block ID:** `concept-yaml-json` | **Status:** Required | **Shared with:** 4 other branches
  - `Writing automation scripts & CLIs` | **Sub-block ID:** `concept-automation-scripts` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Reliability Principles

### Parent Block: SRE Principles
- **Block ID:** `block-sre-principles`
- **Type:** Core
- **Description:** Decide how reliable is reliable enough.
- **Sub-blocks:**
  - `SLIs, SLOs & error budgets` | **Sub-block ID:** `concept-slos-slis` | **Status:** Required | **Shared with:** 1 other branch
  - `Toil reduction` | **Sub-block ID:** `concept-toil-reduction` | **Status:** Required
  - `Balancing reliability and release speed` | **Sub-block ID:** `concept-reliability-vs-velocity` | **Status:** Required
  - `SRE team models` | **Sub-block ID:** `concept-sre-team-models` | **Status:** Required

### Parent Block: Distributed Systems
- **Block ID:** `block-sre-distributed-link`
- **Type:** Core
- **Description:** Taught in full in Computer Science Fundamentals.
- **Sub-blocks:**
  - `Distributed Systems Basics` | **Sub-block ID:** `block-distributed-systems-basics` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `Idempotency & retries` | **Sub-block ID:** `concept-idempotency-retries` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 3: Observe & Respond

### Parent Block: Observability
- **Block ID:** `block-observability-stack`
- **Type:** Core
- **Description:** See what production is doing and get told when it breaks.
- **Shared with:** devops, plat, cloud
- **Sub-blocks:**
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `Distributed tracing` | **Sub-block ID:** `concept-tracing` | **Status:** Required | **Shared with:** 5 other branches
  - `OpenTelemetry` | **Sub-block ID:** `tool-opentelemetry` | **Status:** Required | **Shared with:** 4 other branches
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Recommended | **Shared with:** 7 other branches
  - `ELK / Loki` | **Sub-block ID:** `tool-elk-loki` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Datadog / New Relic` | **Sub-block ID:** `tool-datadog-newrelic` | **Status:** Optional | **Shared with:** 3 other branches
  - `Alerting` | **Sub-block ID:** `concept-alerting` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Incident Management
- **Block ID:** `block-incident-management`
- **Type:** Core
- **Description:** Respond to outages calmly and learn from them.
- **Shared with:** devops, devsecops
- **Sub-blocks:**
  - `On-call practices` | **Sub-block ID:** `concept-on-call` | **Status:** Required | **Shared with:** 2 other branches
  - `Incident command & communication` | **Sub-block ID:** `concept-incident-command` | **Status:** Required | **Shared with:** 2 other branches
  - `Runbooks & playbooks` | **Sub-block ID:** `concept-runbooks` | **Status:** Required | **Shared with:** 2 other branches
  - `Blameless postmortems` | **Sub-block ID:** `concept-blameless-postmortems` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-sre-beginner-projects`
- **Type:** Checkpoint
- **Description:** Define SLOs for a small service, build dashboards and burn-rate alerts for them, and write a runbook for each alert.

---

## Stage 4: Platforms SREs Run

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, de, dba, ml, aie, mlops, devops, plat, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Kubernetes
- **Block ID:** `block-kubernetes-fundamentals`
- **Type:** Core
- **Description:** Run containers at scale across many machines.
- **Shared with:** devops, plat, cloud, devsecops, cloudsec
- **Sub-blocks:**
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Required | **Shared with:** 8 other branches
  - `Pods, deployments & services` | **Sub-block ID:** `concept-pods-deployments-services` | **Status:** Required | **Shared with:** 5 other branches
  - `ConfigMaps & secrets` | **Sub-block ID:** `concept-k8s-config-secrets` | **Status:** Required | **Shared with:** 5 other branches
  - `Networking & ingress` | **Sub-block ID:** `concept-k8s-networking-ingress` | **Status:** Required | **Shared with:** 5 other branches
  - `Persistent volumes & storage` | **Sub-block ID:** `concept-k8s-storage` | **Status:** Required | **Shared with:** 5 other branches
  - `Autoscaling` | **Sub-block ID:** `concept-autoscaling` | **Status:** Required | **Shared with:** 5 other branches
  - `Helm` | **Sub-block ID:** `tool-helm` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Cloud Fundamentals
- **Block ID:** `block-cloud-fundamentals`
- **Type:** Core
- **Description:** How cloud providers work and what they give you.
- **Shared with:** devops, cloud, carch, sysadmin, finops, cloudsec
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
- **Shared with:** devops, cloud, carch, cloudsec
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches

### Parent Block: Infrastructure as Code
- **Block ID:** `block-infrastructure-as-code`
- **Type:** Core
- **Description:** Create and change infrastructure through reviewed code.
- **Shared with:** devops, plat, cloud, devsecops, cloudsec
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Recommended | **Shared with:** 8 other branches
  - `OpenTofu` | **Sub-block ID:** `tool-opentofu` | **Status:** Alternative | **Shared with:** 5 other branches
  - `Pulumi` | **Sub-block ID:** `tool-pulumi` | **Status:** Alternative | **Shared with:** 5 other branches
  - `CloudFormation / Bicep` | **Sub-block ID:** `tool-cloudformation-bicep` | **Status:** Optional | **Shared with:** 5 other branches
  - `State, modules & environments` | **Sub-block ID:** `concept-iac-state-modules` | **Status:** Required | **Shared with:** 5 other branches
  - `Drift detection` | **Sub-block ID:** `concept-drift-detection` | **Status:** Required | **Shared with:** 5 other branches

---

## Stage 5: Resilience & Capacity

### Parent Block: Resilience Engineering
- **Block ID:** `block-resilience-engineering`
- **Type:** Core
- **Description:** Make failures small, rare and survivable.
- **Sub-blocks:**
  - `Chaos engineering` | **Sub-block ID:** `concept-chaos-engineering` | **Status:** Required | **Shared with:** 1 other branch
  - `Graceful degradation, timeouts & circuit breakers` | **Sub-block ID:** `concept-graceful-degradation` | **Status:** Required
  - `Disaster recovery planning` | **Sub-block ID:** `concept-disaster-recovery` | **Status:** Required | **Shared with:** 2 other branches
  - `Multi-region & disaster recovery` | **Sub-block ID:** `concept-multi-region` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Capacity & Performance
- **Block ID:** `block-capacity-performance`
- **Type:** Core
- **Description:** Have enough capacity before you need it.
- **Sub-blocks:**
  - `Capacity planning` | **Sub-block ID:** `concept-capacity-planning` | **Status:** Required | **Shared with:** 1 other branch
  - `Load testing` | **Sub-block ID:** `concept-load-testing` | **Status:** Required | **Shared with:** 4 other branches
  - `Performance profiling` | **Sub-block ID:** `concept-performance-profiling` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-sre-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Run a game day: inject failures into a test system, measure SLO impact, and fix the weaknesses you find.

---

## Stage 6: Culture & AI

### Parent Block: DevOps Culture & Practices
- **Block ID:** `block-devops-culture`
- **Type:** Core
- **Description:** The way of working that tooling supports.
- **Shared with:** devops
- **Sub-blocks:**
  - `DevOps principles (CALMS)` | **Sub-block ID:** `concept-devops-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `DORA metrics` | **Sub-block ID:** `concept-dora-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Blameless postmortems` | **Sub-block ID:** `concept-blameless-postmortems` | **Status:** Required | **Shared with:** 3 other branches
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: AI for Operations
- **Block ID:** `block-ai-for-operations`
- **Type:** Optional
- **Description:** Use AI to cut noise and speed up incident work.
- **Shared with:** devops, sysadmin
- **Sub-blocks:**
  - `AIOps & alert noise reduction` | **Sub-block ID:** `concept-aiops` | **Status:** Required | **Shared with:** 2 other branches
  - `AI-assisted incident analysis` | **Sub-block ID:** `concept-ai-incident-analysis` | **Status:** Required | **Shared with:** 2 other branches
  - `AI agents for runbook automation` | **Sub-block ID:** `concept-ai-runbook-automation` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-sre-advanced-projects`
- **Type:** Checkpoint
- **Description:** Own reliability for a real service for a month: SLOs, on-call, incident reviews, and a measurable reduction in toil.

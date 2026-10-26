# Cloud Engineering Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `cloud-engineering` · prefix `cloud`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Linux and networking come before the cloud, because a cloud is other people's Linux machines and networks.
- Cloud fundamentals come before one provider in depth, so the concepts transfer if you switch providers.
- Managed services come before Kubernetes; most cloud workloads should use them first.
- Infrastructure as code is core: clicking in the console does not scale and cannot be reviewed.
- Security and cost are part of the job from the start, not something another team does later.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, qa, devops, sre, sysadmin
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
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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
- **Shared with:** devops, sre, carch, sysadmin, pentest, soc, dfir, malware, cloudsec, netsec, cti, ot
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
- **Shared with:** devops, sre, plat, sysadmin
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches
  - `YAML & JSON` | **Sub-block ID:** `concept-yaml-json` | **Status:** Required | **Shared with:** 4 other branches
  - `Writing automation scripts & CLIs` | **Sub-block ID:** `concept-automation-scripts` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Cloud Core

### Parent Block: Cloud Fundamentals
- **Block ID:** `block-cloud-fundamentals`
- **Type:** Core
- **Description:** How cloud providers work and what they give you.
- **Shared with:** devops, sre, carch, sysadmin, finops, cloudsec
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
- **Shared with:** devops, sre, carch, cloudsec
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches

### Parent Block: Managed Cloud Services
- **Block ID:** `block-cloud-managed-services`
- **Type:** Core
- **Description:** The services most workloads are built from.
- **Sub-blocks:**
  - `Managed databases` | **Sub-block ID:** `concept-managed-databases-cloud` | **Status:** Required
  - `Serverless functions` | **Sub-block ID:** `concept-serverless` | **Status:** Required | **Shared with:** 3 other branches
  - `Managed queues & events` | **Sub-block ID:** `concept-managed-queues-events` | **Status:** Required
  - `CDN` | **Sub-block ID:** `tool-cdn` | **Status:** Required | **Shared with:** 2 other branches
  - `Managed DNS` | **Sub-block ID:** `concept-managed-dns` | **Status:** Required
  - `Managed Kubernetes (EKS, AKS, GKE)` | **Sub-block ID:** `concept-managed-kubernetes` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-cloud-beginner-projects`
- **Type:** Checkpoint
- **Description:** Host a web app on one provider using a managed database, object storage, a CDN and a custom domain with HTTPS.

---

## Stage 3: Automation

### Parent Block: Infrastructure as Code
- **Block ID:** `block-infrastructure-as-code`
- **Type:** Core
- **Description:** Create and change infrastructure through reviewed code.
- **Shared with:** devops, sre, plat, devsecops, cloudsec
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Recommended | **Shared with:** 8 other branches
  - `OpenTofu` | **Sub-block ID:** `tool-opentofu` | **Status:** Alternative | **Shared with:** 5 other branches
  - `Pulumi` | **Sub-block ID:** `tool-pulumi` | **Status:** Alternative | **Shared with:** 5 other branches
  - `CloudFormation / Bicep` | **Sub-block ID:** `tool-cloudformation-bicep` | **Status:** Optional | **Shared with:** 5 other branches
  - `State, modules & environments` | **Sub-block ID:** `concept-iac-state-modules` | **Status:** Required | **Shared with:** 5 other branches
  - `Drift detection` | **Sub-block ID:** `concept-drift-detection` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, de, dba, ml, aie, mlops, devops, sre, plat, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Kubernetes
- **Block ID:** `block-kubernetes-fundamentals`
- **Type:** Core
- **Description:** Run containers at scale across many machines.
- **Shared with:** devops, sre, plat, devsecops, cloudsec
- **Sub-blocks:**
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Required | **Shared with:** 8 other branches
  - `Pods, deployments & services` | **Sub-block ID:** `concept-pods-deployments-services` | **Status:** Required | **Shared with:** 5 other branches
  - `ConfigMaps & secrets` | **Sub-block ID:** `concept-k8s-config-secrets` | **Status:** Required | **Shared with:** 5 other branches
  - `Networking & ingress` | **Sub-block ID:** `concept-k8s-networking-ingress` | **Status:** Required | **Shared with:** 5 other branches
  - `Persistent volumes & storage` | **Sub-block ID:** `concept-k8s-storage` | **Status:** Required | **Shared with:** 5 other branches
  - `Autoscaling` | **Sub-block ID:** `concept-autoscaling` | **Status:** Required | **Shared with:** 5 other branches
  - `Helm` | **Sub-block ID:** `tool-helm` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: CI/CD Pipelines
- **Block ID:** `block-ci-cd-pipelines`
- **Type:** Core
- **Description:** Build, test and release software automatically and safely.
- **Shared with:** devops, plat, devsecops
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Pipeline design (build, test, deploy stages)` | **Sub-block ID:** `concept-pipeline-design` | **Status:** Required | **Shared with:** 3 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Recommended | **Shared with:** 13 other branches
  - `GitLab CI` | **Sub-block ID:** `tool-gitlab-ci` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Jenkins` | **Sub-block ID:** `tool-jenkins` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches
  - `Deployment strategies (blue-green, canary, rolling)` | **Sub-block ID:** `concept-deployment-strategies` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 4: Secure, Observe & Optimise

### Parent Block: Cloud Security Basics
- **Block ID:** `block-cloud-security-basics`
- **Type:** Core
- **Description:** Secure accounts, identities and data in the cloud.
- **Sub-blocks:**
  - `Cloud identity & access management (IAM)` | **Sub-block ID:** `concept-cloud-iam` | **Status:** Required | **Shared with:** 6 other branches
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches
  - `Encryption at rest & in transit` | **Sub-block ID:** `concept-encryption-at-rest` | **Status:** Required | **Shared with:** 3 other branches
  - `Security posture & misconfiguration checks` | **Sub-block ID:** `concept-cloud-security-posture` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Observability
- **Block ID:** `block-observability-stack`
- **Type:** Core
- **Description:** See what production is doing and get told when it breaks.
- **Shared with:** devops, sre, plat
- **Sub-blocks:**
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `Distributed tracing` | **Sub-block ID:** `concept-tracing` | **Status:** Required | **Shared with:** 5 other branches
  - `OpenTelemetry` | **Sub-block ID:** `tool-opentelemetry` | **Status:** Required | **Shared with:** 4 other branches
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Recommended | **Shared with:** 7 other branches
  - `ELK / Loki` | **Sub-block ID:** `tool-elk-loki` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Datadog / New Relic` | **Sub-block ID:** `tool-datadog-newrelic` | **Status:** Optional | **Shared with:** 3 other branches
  - `Alerting` | **Sub-block ID:** `concept-alerting` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Cloud Cost Basics
- **Block ID:** `block-cloud-cost-basics`
- **Type:** Core
- **Description:** Know what your infrastructure costs and why.
- **Sub-blocks:**
  - `Pricing models (on-demand, reserved, spot)` | **Sub-block ID:** `concept-cloud-pricing-models` | **Status:** Required | **Shared with:** 2 other branches
  - `Tagging & cost allocation` | **Sub-block ID:** `concept-tagging-allocation` | **Status:** Required | **Shared with:** 2 other branches
  - `Rightsizing` | **Sub-block ID:** `concept-rightsizing` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-cloud-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a three-tier app entirely in Terraform across two availability zones, with monitoring, least-privilege IAM and a cost report.

---

## Stage 5: Going Further

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, desktop, sdet, ml, aie, devops, plat, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-cloud-advanced-projects`
- **Type:** Checkpoint
- **Description:** Migrate a self-hosted app to the cloud with IaC, zero downtime, autoscaling, backups and a documented cost estimate.

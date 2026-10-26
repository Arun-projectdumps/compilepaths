# DevOps Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `devops` · prefix `devops`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- The same Internet, terminal and Git foundations as Shelf 1, then Linux and networking: everything DevOps automates runs on them.
- One scripting language comes before tools, because every pipeline and platform eventually needs custom glue.
- Containers come before CI/CD and Kubernetes, since modern pipelines build images and modern platforms run them.
- Infrastructure as code comes after the cloud basics, so you know what you are describing in code.
- Observability and culture close the path: DevOps is measured by how reliably and often you ship, not by tools.

---

## Stage 1: Foundations

### Parent Block: Internet
- **Block ID:** `block-internet`
- **Type:** Core
- **Description:** How the web and networks work underneath every app, learned before any code.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, qa, sre, cloud, sysadmin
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
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, sre, plat, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, plat, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

---

## Stage 2: Systems & Scripting

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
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
- **Shared with:** sre, cloud, carch, sysadmin, pentest, soc, dfir, malware, cloudsec, netsec, cti, ot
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
- **Shared with:** sre, plat, cloud, sysadmin
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches
  - `YAML & JSON` | **Sub-block ID:** `concept-yaml-json` | **Status:** Required | **Shared with:** 4 other branches
  - `Writing automation scripts & CLIs` | **Sub-block ID:** `concept-automation-scripts` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-devops-beginner-projects`
- **Type:** Checkpoint
- **Description:** Set up a Linux VM by hand: users, SSH keys, firewall, Nginx serving a site over HTTPS, and a backup script on a schedule.

---

## Stage 3: Containers & Delivery

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, de, dba, ml, aie, mlops, sre, plat, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: CI/CD Pipelines
- **Block ID:** `block-ci-cd-pipelines`
- **Type:** Core
- **Description:** Build, test and release software automatically and safely.
- **Shared with:** plat, cloud, devsecops
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Pipeline design (build, test, deploy stages)` | **Sub-block ID:** `concept-pipeline-design` | **Status:** Required | **Shared with:** 3 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Recommended | **Shared with:** 13 other branches
  - `GitLab CI` | **Sub-block ID:** `tool-gitlab-ci` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Jenkins` | **Sub-block ID:** `tool-jenkins` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches
  - `Deployment strategies (blue-green, canary, rolling)` | **Sub-block ID:** `concept-deployment-strategies` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Kubernetes
- **Block ID:** `block-kubernetes-fundamentals`
- **Type:** Core
- **Description:** Run containers at scale across many machines.
- **Shared with:** sre, plat, cloud, devsecops, cloudsec
- **Sub-blocks:**
  - `Kubernetes` | **Sub-block ID:** `tool-kubernetes` | **Status:** Required | **Shared with:** 8 other branches
  - `Pods, deployments & services` | **Sub-block ID:** `concept-pods-deployments-services` | **Status:** Required | **Shared with:** 5 other branches
  - `ConfigMaps & secrets` | **Sub-block ID:** `concept-k8s-config-secrets` | **Status:** Required | **Shared with:** 5 other branches
  - `Networking & ingress` | **Sub-block ID:** `concept-k8s-networking-ingress` | **Status:** Required | **Shared with:** 5 other branches
  - `Persistent volumes & storage` | **Sub-block ID:** `concept-k8s-storage` | **Status:** Required | **Shared with:** 5 other branches
  - `Autoscaling` | **Sub-block ID:** `concept-autoscaling` | **Status:** Required | **Shared with:** 5 other branches
  - `Helm` | **Sub-block ID:** `tool-helm` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: GitOps
- **Block ID:** `block-gitops`
- **Type:** Core
- **Description:** Use Git as the single source of truth for what runs.
- **Shared with:** plat
- **Sub-blocks:**
  - `GitOps principles` | **Sub-block ID:** `concept-gitops-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `Argo CD` | **Sub-block ID:** `tool-argo-cd` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Flux` | **Sub-block ID:** `tool-flux` | **Status:** Alternative | **Shared with:** 1 other branch

---

## Stage 4: Cloud & Infrastructure as Code

### Parent Block: Cloud Fundamentals
- **Block ID:** `block-cloud-fundamentals`
- **Type:** Core
- **Description:** How cloud providers work and what they give you.
- **Shared with:** sre, cloud, carch, sysadmin, finops, cloudsec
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
- **Shared with:** sre, cloud, carch, cloudsec
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches

### Parent Block: Infrastructure as Code
- **Block ID:** `block-infrastructure-as-code`
- **Type:** Core
- **Description:** Create and change infrastructure through reviewed code.
- **Shared with:** sre, plat, cloud, devsecops, cloudsec
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Recommended | **Shared with:** 8 other branches
  - `OpenTofu` | **Sub-block ID:** `tool-opentofu` | **Status:** Alternative | **Shared with:** 5 other branches
  - `Pulumi` | **Sub-block ID:** `tool-pulumi` | **Status:** Alternative | **Shared with:** 5 other branches
  - `CloudFormation / Bicep` | **Sub-block ID:** `tool-cloudformation-bicep` | **Status:** Optional | **Shared with:** 5 other branches
  - `State, modules & environments` | **Sub-block ID:** `concept-iac-state-modules` | **Status:** Required | **Shared with:** 5 other branches
  - `Drift detection` | **Sub-block ID:** `concept-drift-detection` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Configuration Management
- **Block ID:** `block-configuration-management`
- **Type:** Core
- **Description:** Keep many servers configured the same way.
- **Shared with:** sysadmin
- **Sub-blocks:**
  - `Ansible` | **Sub-block ID:** `tool-ansible` | **Status:** Recommended | **Shared with:** 2 other branches
  - `Chef / Puppet` | **Sub-block ID:** `tool-chef-puppet` | **Status:** Optional | **Shared with:** 1 other branch
  - `Idempotent configuration` | **Sub-block ID:** `concept-idempotent-configuration` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-devops-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Deploy a containerised app to a cloud Kubernetes cluster built with Terraform, with a CI/CD pipeline and GitOps deploys.

---

## Stage 5: Operate & Secure

### Parent Block: Observability
- **Block ID:** `block-observability-stack`
- **Type:** Core
- **Description:** See what production is doing and get told when it breaks.
- **Shared with:** sre, plat, cloud
- **Sub-blocks:**
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `Distributed tracing` | **Sub-block ID:** `concept-tracing` | **Status:** Required | **Shared with:** 5 other branches
  - `OpenTelemetry` | **Sub-block ID:** `tool-opentelemetry` | **Status:** Required | **Shared with:** 4 other branches
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Recommended | **Shared with:** 7 other branches
  - `ELK / Loki` | **Sub-block ID:** `tool-elk-loki` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Datadog / New Relic` | **Sub-block ID:** `tool-datadog-newrelic` | **Status:** Optional | **Shared with:** 3 other branches
  - `Alerting` | **Sub-block ID:** `concept-alerting` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Secrets & Access
- **Block ID:** `block-secrets-and-access`
- **Type:** Core
- **Description:** Keep credentials out of code and access to a minimum.
- **Shared with:** devsecops
- **Sub-blocks:**
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `HashiCorp Vault` | **Sub-block ID:** `tool-vault` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Cloud secret managers` | **Sub-block ID:** `tool-cloud-secret-managers` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Incident Management
- **Block ID:** `block-incident-management`
- **Type:** Core
- **Description:** Respond to outages calmly and learn from them.
- **Shared with:** sre, devsecops
- **Sub-blocks:**
  - `On-call practices` | **Sub-block ID:** `concept-on-call` | **Status:** Required | **Shared with:** 2 other branches
  - `Incident command & communication` | **Sub-block ID:** `concept-incident-command` | **Status:** Required | **Shared with:** 2 other branches
  - `Runbooks & playbooks` | **Sub-block ID:** `concept-runbooks` | **Status:** Required | **Shared with:** 2 other branches
  - `Blameless postmortems` | **Sub-block ID:** `concept-blameless-postmortems` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 6: Culture & AI

### Parent Block: DevOps Culture & Practices
- **Block ID:** `block-devops-culture`
- **Type:** Core
- **Description:** The way of working that tooling supports.
- **Shared with:** sre
- **Sub-blocks:**
  - `DevOps principles (CALMS)` | **Sub-block ID:** `concept-devops-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `DORA metrics` | **Sub-block ID:** `concept-dora-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Blameless postmortems` | **Sub-block ID:** `concept-blameless-postmortems` | **Status:** Required | **Shared with:** 3 other branches
  - `Agile & Scrum` | **Sub-block ID:** `concept-agile-scrum` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, desktop, sdet, ml, aie, plat, cloud, devrel
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `Prompting techniques for code` | **Sub-block ID:** `concept-prompting-for-code` | **Status:** Required | **Shared with:** 12 other branches
  - `Claude Code` | **Sub-block ID:** `tool-claude-code` | **Status:** Recommended | **Shared with:** 12 other branches
  - `Cursor` | **Sub-block ID:** `tool-cursor` | **Status:** Alternative | **Shared with:** 12 other branches
  - `GitHub Copilot` | **Sub-block ID:** `tool-github-copilot` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Antigravity` | **Sub-block ID:** `tool-antigravity` | **Status:** Alternative | **Shared with:** 12 other branches
  - `Agents, MCP & skills` | **Sub-block ID:** `concept-agents-mcp` | **Status:** Required | **Shared with:** 14 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: AI for Operations
- **Block ID:** `block-ai-for-operations`
- **Type:** Optional
- **Description:** Use AI to cut noise and speed up incident work.
- **Shared with:** sre, sysadmin
- **Sub-blocks:**
  - `AIOps & alert noise reduction` | **Sub-block ID:** `concept-aiops` | **Status:** Required | **Shared with:** 2 other branches
  - `AI-assisted incident analysis` | **Sub-block ID:** `concept-ai-incident-analysis` | **Status:** Required | **Shared with:** 2 other branches
  - `AI agents for runbook automation` | **Sub-block ID:** `concept-ai-runbook-automation` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-devops-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run a multi-environment platform: IaC, GitOps, canary releases, dashboards and alerts, secrets in Vault and DORA metrics tracked.

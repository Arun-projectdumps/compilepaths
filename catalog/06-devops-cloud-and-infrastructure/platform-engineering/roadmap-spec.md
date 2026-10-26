# Platform Engineering Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `platform-engineering` · prefix `plat`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Platform engineering builds on DevOps: Linux, containers, Kubernetes, IaC and GitOps are the same shared blocks.
- The platform-as-a-product mindset comes before tools; a platform nobody wants to use has failed.
- Kubernetes extensions (operators, Crossplane) come after the basics because platforms are built by extending Kubernetes.
- Developer experience metrics close the loop, so the platform team can prove it is making delivery faster.

---

## Stage 1: Foundations

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, cloud, sysadmin, devsecops, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, devsecops, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Programming for Automation
- **Block ID:** `block-ops-programming`
- **Type:** Choice
- **Description:** One language for automation scripts and tools.
- **Shared with:** devops, sre, cloud, sysadmin
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Recommended | **Shared with:** 40 other branches
  - `Go` | **Sub-block ID:** `tool-go` | **Status:** Alternative | **Shared with:** 6 other branches
  - `YAML & JSON` | **Sub-block ID:** `concept-yaml-json` | **Status:** Required | **Shared with:** 4 other branches
  - `Writing automation scripts & CLIs` | **Sub-block ID:** `concept-automation-scripts` | **Status:** Required | **Shared with:** 4 other branches

---

## Stage 2: Core Infrastructure

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, de, dba, ml, aie, mlops, devops, sre, cloud, sysadmin, devsecops, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Kubernetes
- **Block ID:** `block-kubernetes-fundamentals`
- **Type:** Core
- **Description:** Run containers at scale across many machines.
- **Shared with:** devops, sre, cloud, devsecops, cloudsec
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
- **Shared with:** devops, sre, cloud, devsecops, cloudsec
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Recommended | **Shared with:** 8 other branches
  - `OpenTofu` | **Sub-block ID:** `tool-opentofu` | **Status:** Alternative | **Shared with:** 5 other branches
  - `Pulumi` | **Sub-block ID:** `tool-pulumi` | **Status:** Alternative | **Shared with:** 5 other branches
  - `CloudFormation / Bicep` | **Sub-block ID:** `tool-cloudformation-bicep` | **Status:** Optional | **Shared with:** 5 other branches
  - `State, modules & environments` | **Sub-block ID:** `concept-iac-state-modules` | **Status:** Required | **Shared with:** 5 other branches
  - `Drift detection` | **Sub-block ID:** `concept-drift-detection` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: GitOps
- **Block ID:** `block-gitops`
- **Type:** Core
- **Description:** Use Git as the single source of truth for what runs.
- **Shared with:** devops
- **Sub-blocks:**
  - `GitOps principles` | **Sub-block ID:** `concept-gitops-principles` | **Status:** Required | **Shared with:** 1 other branch
  - `Argo CD` | **Sub-block ID:** `tool-argo-cd` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Flux` | **Sub-block ID:** `tool-flux` | **Status:** Alternative | **Shared with:** 1 other branch

### Parent Block: CI/CD Pipelines
- **Block ID:** `block-ci-cd-pipelines`
- **Type:** Core
- **Description:** Build, test and release software automatically and safely.
- **Shared with:** devops, cloud, devsecops
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Pipeline design (build, test, deploy stages)` | **Sub-block ID:** `concept-pipeline-design` | **Status:** Required | **Shared with:** 3 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Recommended | **Shared with:** 13 other branches
  - `GitLab CI` | **Sub-block ID:** `tool-gitlab-ci` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Jenkins` | **Sub-block ID:** `tool-jenkins` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches
  - `Deployment strategies (blue-green, canary, rolling)` | **Sub-block ID:** `concept-deployment-strategies` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 3: Building the Platform

### Parent Block: Internal Developer Platforms
- **Block ID:** `block-internal-developer-platforms`
- **Type:** Core
- **Description:** Give developers self-service paths to production.
- **Sub-blocks:**
  - `Platform as a product` | **Sub-block ID:** `concept-platform-as-product` | **Status:** Required
  - `Golden paths & templates` | **Sub-block ID:** `concept-golden-paths` | **Status:** Required
  - `Self-service infrastructure` | **Sub-block ID:** `concept-self-service-infra` | **Status:** Required
  - `Backstage` | **Sub-block ID:** `tool-backstage` | **Status:** Required
  - `Developer portals & service catalogs` | **Sub-block ID:** `concept-developer-portals` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-plat-beginner-projects`
- **Type:** Checkpoint
- **Description:** Build a Backstage template that creates a new service with repo, CI pipeline and Kubernetes deployment in one click.

---

## Stage 4: Extending Kubernetes

### Parent Block: Kubernetes for Platform Builders
- **Block ID:** `block-platform-kubernetes`
- **Type:** Core
- **Description:** Extend Kubernetes into a platform.
- **Sub-blocks:**
  - `Operators & custom resources` | **Sub-block ID:** `concept-operators-crds` | **Status:** Required
  - `Crossplane` | **Sub-block ID:** `tool-crossplane` | **Status:** Required
  - `Multi-tenancy` | **Sub-block ID:** `concept-multi-tenancy` | **Status:** Required
  - `Service mesh (Istio, Linkerd)` | **Sub-block ID:** `tool-service-mesh` | **Status:** Optional

### Parent Block: Guardrails & Security
- **Block ID:** `block-platform-guardrails`
- **Type:** Core
- **Description:** Make the safe way the easy way.
- **Sub-blocks:**
  - `Policy as code (OPA, Kyverno)` | **Sub-block ID:** `concept-policy-as-code` | **Status:** Required | **Shared with:** 2 other branches
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-plat-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Let developers request a database through a custom resource that Crossplane provisions, with policies enforced on every request.

---

## Stage 5: Operating the Platform

### Parent Block: Observability
- **Block ID:** `block-observability-stack`
- **Type:** Core
- **Description:** See what production is doing and get told when it breaks.
- **Shared with:** devops, sre, cloud
- **Sub-blocks:**
  - `Metrics` | **Sub-block ID:** `concept-metrics` | **Status:** Required | **Shared with:** 6 other branches
  - `Structured logging` | **Sub-block ID:** `concept-structured-logging` | **Status:** Required | **Shared with:** 6 other branches
  - `Distributed tracing` | **Sub-block ID:** `concept-tracing` | **Status:** Required | **Shared with:** 5 other branches
  - `OpenTelemetry` | **Sub-block ID:** `tool-opentelemetry` | **Status:** Required | **Shared with:** 4 other branches
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Recommended | **Shared with:** 7 other branches
  - `ELK / Loki` | **Sub-block ID:** `tool-elk-loki` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Datadog / New Relic` | **Sub-block ID:** `tool-datadog-newrelic` | **Status:** Optional | **Shared with:** 3 other branches
  - `Alerting` | **Sub-block ID:** `concept-alerting` | **Status:** Required | **Shared with:** 4 other branches

### Parent Block: Developer Experience
- **Block ID:** `block-developer-experience`
- **Type:** Core
- **Description:** Measure and improve how fast developers can ship.
- **Sub-blocks:**
  - `DORA metrics` | **Sub-block ID:** `concept-dora-metrics` | **Status:** Required | **Shared with:** 3 other branches
  - `Developer experience surveys & SPACE` | **Sub-block ID:** `concept-devex-metrics` | **Status:** Required
  - `Platform adoption & internal marketing` | **Sub-block ID:** `concept-platform-adoption` | **Status:** Required
  - `Platform documentation` | **Sub-block ID:** `concept-platform-docs` | **Status:** Required

### Parent Block: Platforms for AI Workloads
- **Block ID:** `block-ai-platforms`
- **Type:** Optional
- **Description:** Run GPUs and models on the platform.
- **Sub-blocks:**
  - `GPU scheduling & cost` | **Sub-block ID:** `concept-gpu-scheduling` | **Status:** Required | **Shared with:** 2 other branches
  - `Serving open LLMs (vLLM, TGI)` | **Sub-block ID:** `concept-serving-llms` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: AI-Assisted Coding
- **Block ID:** `block-ai-assisted-coding`
- **Type:** Core
- **Description:** Work with AI coding tools once you can read and judge code without them.
- **Shared with:** fe, be, fs, xmobile, desktop, sdet, ml, aie, devops, cloud, devrel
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
- **Block ID:** `checkpoint-plat-advanced-projects`
- **Type:** Checkpoint
- **Description:** Run an internal platform for a few teams: golden paths, self-service infra, guardrails and a DORA dashboard showing improvement.

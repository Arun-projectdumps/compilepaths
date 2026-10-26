# DevSecOps Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `devsecops` · prefix `devsecops`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- DevSecOps needs DevOps first: Linux, CI/CD, containers, Kubernetes and IaC are the shared blocks it secures.
- Security fundamentals and threat modeling come before tools, so scans are chosen for real risks rather than by habit.
- Securing the pipeline comes before securing runtime, because most vulnerabilities can be stopped before deployment.
- Supply-chain security (SBOMs, signing) has its own block; it is now one of the biggest attack paths.
- AI security is included because pipelines increasingly ship LLM features and AI-generated code.

---

## Stage 1: Foundations

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Version Control
- **Block ID:** `block-version-control`
- **Type:** Core
- **Description:** Track and undo changes from your very first project.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, da, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, sysprog, gamedev, lowcode, scicomp, devrel, tw
- **Sub-blocks:**
  - `Git` | **Sub-block ID:** `tool-git` | **Status:** Required | **Shared with:** 23 other branches
  - `Branching & merging` | **Sub-block ID:** `concept-branching-merging` | **Status:** Required | **Shared with:** 22 other branches
  - `Resolving merge conflicts` | **Sub-block ID:** `concept-merge-conflicts` | **Status:** Required | **Shared with:** 22 other branches

### Parent Block: VCS Hosting
- **Block ID:** `block-vcs-hosting`
- **Type:** Core
- **Description:** Store code online, collaborate and show your work.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, sdet, de, ae, aie, mlops, devops, plat, devrel, tw
- **Sub-blocks:**
  - `GitHub` | **Sub-block ID:** `tool-github` | **Status:** Recommended | **Shared with:** 16 other branches
  - `GitLab` | **Sub-block ID:** `tool-gitlab` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Bitbucket` | **Sub-block ID:** `tool-bitbucket` | **Status:** Alternative | **Shared with:** 16 other branches
  - `Pull requests & code review` | **Sub-block ID:** `concept-pull-requests` | **Status:** Required | **Shared with:** 17 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Containers
- **Block ID:** `block-containers`
- **Type:** Core
- **Description:** Package an app with everything it needs to run the same everywhere.
- **Shared with:** be, fs, arch, sdet, ds, de, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, bioinfo
- **Sub-blocks:**
  - `Docker` | **Sub-block ID:** `tool-docker` | **Status:** Required | **Shared with:** 8 other branches
  - `Docker Compose` | **Sub-block ID:** `tool-docker-compose` | **Status:** Required | **Shared with:** 8 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: CI/CD Pipelines
- **Block ID:** `block-ci-cd-pipelines`
- **Type:** Core
- **Description:** Build, test and release software automatically and safely.
- **Shared with:** devops, plat, cloud
- **Sub-blocks:**
  - `CI/CD basics` | **Sub-block ID:** `concept-ci-cd-basics` | **Status:** Required | **Shared with:** 15 other branches
  - `Pipeline design (build, test, deploy stages)` | **Sub-block ID:** `concept-pipeline-design` | **Status:** Required | **Shared with:** 3 other branches
  - `GitHub Actions` | **Sub-block ID:** `tool-github-actions` | **Status:** Recommended | **Shared with:** 13 other branches
  - `GitLab CI` | **Sub-block ID:** `tool-gitlab-ci` | **Status:** Alternative | **Shared with:** 3 other branches
  - `Jenkins` | **Sub-block ID:** `tool-jenkins` | **Status:** Alternative | **Shared with:** 4 other branches
  - `Container registries` | **Sub-block ID:** `concept-container-registries` | **Status:** Required | **Shared with:** 8 other branches
  - `Deployment strategies (blue-green, canary, rolling)` | **Sub-block ID:** `concept-deployment-strategies` | **Status:** Required | **Shared with:** 3 other branches

---

## Stage 2: Security Fundamentals

### Parent Block: Security Fundamentals for DevOps
- **Block ID:** `block-devsecops-security-basics`
- **Type:** Core
- **Description:** What you are defending, and from whom.
- **Sub-blocks:**
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches
  - `Threat modeling` | **Sub-block ID:** `concept-threat-modeling` | **Status:** Required | **Shared with:** 1 other branch
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches
  - `Secure software development lifecycle` | **Sub-block ID:** `concept-secure-sdlc` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Secrets & Access
- **Block ID:** `block-secrets-and-access`
- **Type:** Core
- **Description:** Keep credentials out of code and access to a minimum.
- **Shared with:** devops
- **Sub-blocks:**
  - `Secrets management` | **Sub-block ID:** `concept-secrets-management` | **Status:** Required | **Shared with:** 11 other branches
  - `HashiCorp Vault` | **Sub-block ID:** `tool-vault` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Cloud secret managers` | **Sub-block ID:** `tool-cloud-secret-managers` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Least privilege` | **Sub-block ID:** `concept-least-privilege` | **Status:** Required | **Shared with:** 5 other branches

---

## Stage 3: Securing the Pipeline

### Parent Block: Security Testing in CI/CD
- **Block ID:** `block-secure-pipeline`
- **Type:** Core
- **Description:** Catch vulnerabilities on every commit.
- **Sub-blocks:**
  - `Static analysis (SAST)` | **Sub-block ID:** `concept-sast` | **Status:** Required | **Shared with:** 1 other branch
  - `Dependency scanning (SCA)` | **Sub-block ID:** `concept-sca-dependency-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Secret scanning` | **Sub-block ID:** `concept-secret-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Automated security scans (DAST)` | **Sub-block ID:** `concept-dast-basics` | **Status:** Required | **Shared with:** 2 other branches
  - `Semgrep` | **Sub-block ID:** `tool-semgrep` | **Status:** Required | **Shared with:** 1 other branch
  - `Trivy` | **Sub-block ID:** `tool-trivy` | **Status:** Required
  - `OWASP ZAP` | **Sub-block ID:** `tool-owasp-zap` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Software Supply-Chain Security
- **Block ID:** `block-supply-chain-security`
- **Type:** Core
- **Description:** Trust what you build and what you depend on.
- **Sub-blocks:**
  - `Dependency & supply-chain safety` | **Sub-block ID:** `concept-dependency-security` | **Status:** Required | **Shared with:** 4 other branches
  - `SBOMs` | **Sub-block ID:** `concept-sbom` | **Status:** Required
  - `Artifact signing (Sigstore, cosign)` | **Sub-block ID:** `concept-artifact-signing` | **Status:** Required
  - `SLSA levels` | **Sub-block ID:** `concept-slsa` | **Status:** Optional

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-devsecops-beginner-projects`
- **Type:** Checkpoint
- **Description:** Add SAST, dependency, secret and image scanning to a CI pipeline, with a policy that blocks critical findings.

---

## Stage 4: Securing Infrastructure & Runtime

### Parent Block: Kubernetes
- **Block ID:** `block-kubernetes-fundamentals`
- **Type:** Core
- **Description:** Run containers at scale across many machines.
- **Shared with:** devops, sre, plat, cloud, cloudsec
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
- **Shared with:** devops, sre, plat, cloud, cloudsec
- **Sub-blocks:**
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Recommended | **Shared with:** 8 other branches
  - `OpenTofu` | **Sub-block ID:** `tool-opentofu` | **Status:** Alternative | **Shared with:** 5 other branches
  - `Pulumi` | **Sub-block ID:** `tool-pulumi` | **Status:** Alternative | **Shared with:** 5 other branches
  - `CloudFormation / Bicep` | **Sub-block ID:** `tool-cloudformation-bicep` | **Status:** Optional | **Shared with:** 5 other branches
  - `State, modules & environments` | **Sub-block ID:** `concept-iac-state-modules` | **Status:** Required | **Shared with:** 5 other branches
  - `Drift detection` | **Sub-block ID:** `concept-drift-detection` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Container & Kubernetes Security
- **Block ID:** `block-container-k8s-security`
- **Type:** Core
- **Description:** Lock down images, clusters and workloads.
- **Sub-blocks:**
  - `Image scanning & minimal images` | **Sub-block ID:** `concept-image-scanning-hardening` | **Status:** Required
  - `Pod security & admission control` | **Sub-block ID:** `concept-pod-security` | **Status:** Required | **Shared with:** 1 other branch
  - `Policy as code (OPA, Kyverno)` | **Sub-block ID:** `concept-policy-as-code` | **Status:** Required | **Shared with:** 2 other branches
  - `Runtime security (Falco)` | **Sub-block ID:** `concept-runtime-security` | **Status:** Required
  - `Network policies` | **Sub-block ID:** `concept-network-policies` | **Status:** Required

### Parent Block: IaC & Cloud Security
- **Block ID:** `block-iac-cloud-security`
- **Type:** Core
- **Description:** Find misconfigurations before they are deployed.
- **Sub-blocks:**
  - `IaC scanning (Checkov, tfsec)` | **Sub-block ID:** `concept-iac-scanning` | **Status:** Required | **Shared with:** 1 other branch
  - `Security posture & misconfiguration checks` | **Sub-block ID:** `concept-cloud-security-posture` | **Status:** Required | **Shared with:** 2 other branches
  - `Cloud identity & access management (IAM)` | **Sub-block ID:** `concept-cloud-iam` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-devsecops-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Secure a Kubernetes deployment end to end: signed images, admission policies, network policies, runtime alerts and scanned Terraform.

---

## Stage 5: Compliance & Response

### Parent Block: Compliance as Code
- **Block ID:** `block-compliance-as-code`
- **Type:** Core
- **Description:** Prove you meet requirements automatically.
- **Sub-blocks:**
  - `Automated compliance checks` | **Sub-block ID:** `concept-compliance-automation` | **Status:** Required
  - `Audit logging` | **Sub-block ID:** `concept-audit-logging` | **Status:** Required
  - `Security frameworks (NIST CSF, CIS Controls)` | **Sub-block ID:** `concept-security-frameworks` | **Status:** Required | **Shared with:** 10 other branches

### Parent Block: Incident Management
- **Block ID:** `block-incident-management`
- **Type:** Core
- **Description:** Respond to outages calmly and learn from them.
- **Shared with:** devops, sre
- **Sub-blocks:**
  - `On-call practices` | **Sub-block ID:** `concept-on-call` | **Status:** Required | **Shared with:** 2 other branches
  - `Incident command & communication` | **Sub-block ID:** `concept-incident-command` | **Status:** Required | **Shared with:** 2 other branches
  - `Runbooks & playbooks` | **Sub-block ID:** `concept-runbooks` | **Status:** Required | **Shared with:** 2 other branches
  - `Blameless postmortems` | **Sub-block ID:** `concept-blameless-postmortems` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Securing AI in the Pipeline
- **Block ID:** `block-ai-security-devsecops`
- **Type:** Core
- **Description:** New risks from LLM features and AI-written code.
- **Sub-blocks:**
  - `Prompt injection risks` | **Sub-block ID:** `concept-prompt-injection` | **Status:** Required | **Shared with:** 6 other branches
  - `Security review of AI-generated code` | **Sub-block ID:** `concept-ai-code-review-security` | **Status:** Required
  - `Model & dataset supply-chain risks` | **Sub-block ID:** `concept-model-supply-chain` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-devsecops-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a reference secure pipeline for a team: threat model, all scanners, signed releases, policy gates, compliance evidence and an incident runbook.

"""Shelf 6: DevOps, Cloud & Infrastructure.

Boundaries:
- DevOps = automate building, shipping and running software (CI/CD, containers, IaC, observability).
- SRE = keep production reliable with SLOs, incident response and capacity planning.
- Platform Engineering = build the internal platform other developers ship on.
- Cloud Engineering = build and run workloads on a cloud provider.
- Cloud Architecture = design cloud systems and organisations at scale (builds on Shelf 3 architecture).
- System Administration = run servers, users, networks and services for an organisation (Linux and Windows).
- DevSecOps = build security into pipelines, containers and infrastructure.
- FinOps = understand, allocate and optimise cloud spend.

Linux, networking, containers, Kubernetes, CI/CD, IaC and cloud fundamentals are defined once here
and reused across the shelf and by later shelves.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import INTERNET, CLI, VCS, VCS_HOST, CONTAINERS, ai_assist
from shelves.s04_data import SPREADSHEETS, SQL_ANALYSIS, BI

# ---------- shared infrastructure blocks ----------
LINUX = B("linux-administration", "Linux Administration", "Core", "Run and troubleshoot Linux servers with confidence.",
    t("linux-server", "Linux for servers"),
    c("linux-filesystem", "Linux file system hierarchy"),
    c("users-groups-permissions", "Users, groups & permissions"),
    c("processes-services-systemd", "Processes & services (systemd)"),
    c("package-management-linux", "Package management (apt, dnf)"),
    c("shell-scripting", "Shell scripting (Bash)"),
    c("linux-logs", "Logs & journald"),
    c("ssh", "SSH & remote access"))
NETWORK_OPS = B("networking-for-ops", "Networking for Operations", "Core", "The networking you need to run and debug services.",
    c("osi-tcpip-models", "OSI & TCP/IP models"),
    c("ip-addressing-routing", "IP addressing, subnets & routing"),
    c("dns-operations", "Running DNS (records, TTLs, resolution)"),
    c("load-balancers", "Load balancers & reverse proxies"),
    c("firewalls-security-groups", "Firewalls & security groups"),
    c("tls", "TLS & encryption in transit"),
    c("vpn-vpc", "VPNs & virtual private clouds"),
    c("network-troubleshooting", "Network troubleshooting (ping, dig, curl, traceroute)"))
OPS_PROGRAMMING = B("ops-programming", "Programming for Automation", "Choice", "One language for automation scripts and tools.",
    t("python", "Python", "Recommended"),
    t("go", "Go", "Alternative"),
    c("yaml-json", "YAML & JSON"),
    c("automation-scripts", "Writing automation scripts & CLIs"))
KUBERNETES = B("kubernetes-fundamentals", "Kubernetes", "Core", "Run containers at scale across many machines.",
    t("kubernetes", "Kubernetes"),
    c("pods-deployments-services", "Pods, deployments & services"),
    c("k8s-config-secrets", "ConfigMaps & secrets"),
    c("k8s-networking-ingress", "Networking & ingress"),
    c("k8s-storage", "Persistent volumes & storage"),
    c("autoscaling", "Autoscaling"),
    t("helm", "Helm"))
CICD_OPS = B("ci-cd-pipelines", "CI/CD Pipelines", "Core", "Build, test and release software automatically and safely.",
    c("ci-cd-basics", "CI/CD basics"),
    c("pipeline-design", "Pipeline design (build, test, deploy stages)"),
    t("github-actions", "GitHub Actions", "Recommended"),
    t("gitlab-ci", "GitLab CI", "Alternative"),
    t("jenkins", "Jenkins", "Alternative"),
    c("container-registries", "Container registries"),
    c("deployment-strategies", "Deployment strategies (blue-green, canary, rolling)"))
IAC = B("infrastructure-as-code", "Infrastructure as Code", "Core", "Create and change infrastructure through reviewed code.",
    t("terraform", "Terraform", "Recommended"),
    t("opentofu", "OpenTofu", "Alternative"),
    t("pulumi", "Pulumi", "Alternative"),
    t("cloudformation-bicep", "CloudFormation / Bicep", "Optional"),
    c("iac-state-modules", "State, modules & environments"),
    c("drift-detection", "Drift detection"))
CONFIG_MGMT = B("configuration-management", "Configuration Management", "Core", "Keep many servers configured the same way.",
    t("ansible", "Ansible", "Recommended"),
    t("chef-puppet", "Chef / Puppet", "Optional"),
    c("idempotent-configuration", "Idempotent configuration"))
GITOPS = B("gitops", "GitOps", "Core", "Use Git as the single source of truth for what runs.",
    c("gitops-principles", "GitOps principles"),
    t("argo-cd", "Argo CD", "Recommended"),
    t("flux", "Flux", "Alternative"))
CLOUD_CORE = B("cloud-fundamentals", "Cloud Fundamentals", "Core", "How cloud providers work and what they give you.",
    c("cloud-service-models", "IaaS, PaaS & SaaS"),
    c("regions-availability-zones", "Regions & availability zones"),
    c("shared-responsibility", "Shared responsibility model"),
    c("cloud-iam", "Cloud identity & access management (IAM)"),
    c("cloud-compute", "Compute (VMs, containers, functions)"),
    c("cloud-storage-services", "Storage (object, block, file)"),
    c("cloud-networking", "Cloud networking (VPC, subnets, gateways)"))
CLOUD_PROVIDER = B("cloud-provider", "Cloud Provider", "Choice", "Go deep on one provider; the ideas transfer to the others.",
    t("aws", "AWS", "Recommended"),
    t("azure", "Azure", "Alternative"),
    t("gcp", "Google Cloud", "Alternative"))
OBSERVABILITY = B("observability-stack", "Observability", "Core", "See what production is doing and get told when it breaks.",
    c("metrics", "Metrics"),
    c("structured-logging", "Structured logging"),
    c("tracing", "Distributed tracing"),
    t("opentelemetry", "OpenTelemetry"),
    t("prometheus-grafana", "Prometheus & Grafana", "Recommended"),
    t("elk-loki", "ELK / Loki", "Alternative"),
    t("datadog-newrelic", "Datadog / New Relic", "Optional"),
    c("alerting", "Alerting"))
SECRETS_OPS = B("secrets-and-access", "Secrets & Access", "Core", "Keep credentials out of code and access to a minimum.",
    c("secrets-management", "Secrets management"),
    t("vault", "HashiCorp Vault", "Recommended"),
    t("cloud-secret-managers", "Cloud secret managers", "Alternative"),
    c("least-privilege", "Least privilege"))
DEVOPS_CULTURE = B("devops-culture", "DevOps Culture & Practices", "Core", "The way of working that tooling supports.",
    c("devops-principles", "DevOps principles (CALMS)"),
    c("dora-metrics", "DORA metrics"),
    c("blameless-postmortems", "Blameless postmortems"),
    c("agile-scrum", "Agile & Scrum"))
AIOPS = B("ai-for-operations", "AI for Operations", "Optional", "Use AI to cut noise and speed up incident work.",
    c("aiops", "AIOps & alert noise reduction"),
    c("ai-incident-analysis", "AI-assisted incident analysis"),
    c("ai-runbook-automation", "AI agents for runbook automation"))
INCIDENT_MGMT = B("incident-management", "Incident Management", "Core", "Respond to outages calmly and learn from them.",
    c("on-call", "On-call practices"),
    c("incident-command", "Incident command & communication"),
    c("runbooks", "Runbooks & playbooks"),
    c("blameless-postmortems", "Blameless postmortems"))
POLICY_AS_CODE = c("policy-as-code", "Policy as code (OPA, Kyverno)")

BRANCHES = []

# ---------- 1. DevOps ----------
BRANCHES.append(dict(slug="devops", name="DevOps", prefix="devops",
  notes=[
    "The same Internet, terminal and Git foundations as Shelf 1, then Linux and networking: everything DevOps automates runs on them.",
    "One scripting language comes before tools, because every pipeline and platform eventually needs custom glue.",
    "Containers come before CI/CD and Kubernetes, since modern pipelines build images and modern platforms run them.",
    "Infrastructure as code comes after the cloud basics, so you know what you are describing in code.",
    "Observability and culture close the path: DevOps is measured by how reliably and often you ship, not by tools."],
  stages=[
    ("Foundations", [INTERNET, CLI, VCS, VCS_HOST]),
    ("Systems & Scripting", [
        LINUX, NETWORK_OPS, OPS_PROGRAMMING,
        CP("devops-beginner-projects", "Beginner Project Ideas",
           "Set up a Linux VM by hand: users, SSH keys, firewall, Nginx serving a site over HTTPS, and a backup script on a schedule.")]),
    ("Containers & Delivery", [CONTAINERS, CICD_OPS, KUBERNETES, GITOPS]),
    ("Cloud & Infrastructure as Code", [
        CLOUD_CORE, CLOUD_PROVIDER, IAC, CONFIG_MGMT,
        CP("devops-intermediate-projects", "Intermediate Project Ideas",
           "Deploy a containerised app to a cloud Kubernetes cluster built with Terraform, with a CI/CD pipeline and GitOps deploys.")]),
    ("Operate & Secure", [OBSERVABILITY, SECRETS_OPS, INCIDENT_MGMT]),
    ("Culture & AI", [
        DEVOPS_CULTURE, ai_assist(), AIOPS,
        CP("devops-advanced-projects", "Advanced Project Ideas",
           "Run a multi-environment platform: IaC, GitOps, canary releases, dashboards and alerts, secrets in Vault and DORA metrics tracked.")]),
  ]))

# ---------- 2. SRE ----------
BRANCHES.append(dict(slug="site-reliability-engineering-sre", name="Site Reliability Engineering (SRE)", prefix="sre",
  notes=[
    "SRE builds on the DevOps foundations (Linux, networking, scripting); those blocks are shared, so DevOps progress counts here.",
    "SRE principles (SLOs, error budgets, toil) come early, because they decide what is worth making more reliable.",
    "Observability comes before incident management: you cannot respond well to what you cannot see.",
    "Distributed systems theory is linked from Computer Science Fundamentals, since most outages are distributed-systems failures.",
    "Resilience and capacity work come last; they need data from monitoring and lessons from incidents."],
  stages=[
    ("Foundations", [INTERNET, CLI, VCS, LINUX, NETWORK_OPS, OPS_PROGRAMMING]),
    ("Reliability Principles", [
        B("sre-principles", "SRE Principles", "Core", "Decide how reliable is reliable enough.",
          c("slos-slis", "SLIs, SLOs & error budgets"),
          c("toil-reduction", "Toil reduction"),
          c("reliability-vs-velocity", "Balancing reliability and release speed"),
          c("sre-team-models", "SRE team models")),
        B("sre-distributed-link", "Distributed Systems", "Core", "Taught in full in Computer Science Fundamentals.",
          L("distributed-systems-basics", "Distributed Systems Basics"),
          c("idempotency-retries", "Idempotency & retries"))]),
    ("Observe & Respond", [
        OBSERVABILITY, INCIDENT_MGMT,
        CP("sre-beginner-projects", "Beginner Project Ideas",
           "Define SLOs for a small service, build dashboards and burn-rate alerts for them, and write a runbook for each alert.")]),
    ("Platforms SREs Run", [CONTAINERS, KUBERNETES, CLOUD_CORE, CLOUD_PROVIDER, IAC]),
    ("Resilience & Capacity", [
        B("resilience-engineering", "Resilience Engineering", "Core", "Make failures small, rare and survivable.",
          c("chaos-engineering", "Chaos engineering"),
          c("graceful-degradation", "Graceful degradation, timeouts & circuit breakers"),
          c("disaster-recovery", "Disaster recovery planning"),
          c("multi-region", "Multi-region & disaster recovery")),
        B("capacity-performance", "Capacity & Performance", "Core", "Have enough capacity before you need it.",
          c("capacity-planning", "Capacity planning"),
          c("load-testing", "Load testing"),
          c("performance-profiling", "Performance profiling")),
        CP("sre-intermediate-projects", "Intermediate Project Ideas",
           "Run a game day: inject failures into a test system, measure SLO impact, and fix the weaknesses you find.")]),
    ("Culture & AI", [
        DEVOPS_CULTURE, AIOPS,
        CP("sre-advanced-projects", "Advanced Project Ideas",
           "Own reliability for a real service for a month: SLOs, on-call, incident reviews, and a measurable reduction in toil.")]),
  ]))

# ---------- 3. Platform Engineering ----------
BRANCHES.append(dict(slug="platform-engineering", name="Platform Engineering", prefix="plat",
  notes=[
    "Platform engineering builds on DevOps: Linux, containers, Kubernetes, IaC and GitOps are the same shared blocks.",
    "The platform-as-a-product mindset comes before tools; a platform nobody wants to use has failed.",
    "Kubernetes extensions (operators, Crossplane) come after the basics because platforms are built by extending Kubernetes.",
    "Developer experience metrics close the loop, so the platform team can prove it is making delivery faster."],
  stages=[
    ("Foundations", [CLI, VCS, VCS_HOST, LINUX, OPS_PROGRAMMING]),
    ("Core Infrastructure", [CONTAINERS, KUBERNETES, IAC, GITOPS, CICD_OPS]),
    ("Building the Platform", [
        B("internal-developer-platforms", "Internal Developer Platforms", "Core", "Give developers self-service paths to production.",
          c("platform-as-product", "Platform as a product"),
          c("golden-paths", "Golden paths & templates"),
          c("self-service-infra", "Self-service infrastructure"),
          t("backstage", "Backstage"),
          c("developer-portals", "Developer portals & service catalogs")),
        CP("plat-beginner-projects", "Beginner Project Ideas",
           "Build a Backstage template that creates a new service with repo, CI pipeline and Kubernetes deployment in one click.")]),
    ("Extending Kubernetes", [
        B("platform-kubernetes", "Kubernetes for Platform Builders", "Core", "Extend Kubernetes into a platform.",
          c("operators-crds", "Operators & custom resources"),
          t("crossplane", "Crossplane"),
          c("multi-tenancy", "Multi-tenancy"),
          t("service-mesh", "Service mesh (Istio, Linkerd)", "Optional")),
        B("platform-guardrails", "Guardrails & Security", "Core", "Make the safe way the easy way.",
          POLICY_AS_CODE,
          c("secrets-management", "Secrets management"),
          c("least-privilege", "Least privilege")),
        CP("plat-intermediate-projects", "Intermediate Project Ideas",
           "Let developers request a database through a custom resource that Crossplane provisions, with policies enforced on every request.")]),
    ("Operating the Platform", [
        OBSERVABILITY,
        B("developer-experience", "Developer Experience", "Core", "Measure and improve how fast developers can ship.",
          c("dora-metrics", "DORA metrics"),
          c("devex-metrics", "Developer experience surveys & SPACE"),
          c("platform-adoption", "Platform adoption & internal marketing"),
          c("platform-docs", "Platform documentation")),
        B("ai-platforms", "Platforms for AI Workloads", "Optional", "Run GPUs and models on the platform.",
          c("gpu-scheduling", "GPU scheduling & cost"),
          c("serving-llms", "Serving open LLMs (vLLM, TGI)")),
        ai_assist(),
        CP("plat-advanced-projects", "Advanced Project Ideas",
           "Run an internal platform for a few teams: golden paths, self-service infra, guardrails and a DORA dashboard showing improvement.")]),
  ]))

# ---------- 4. Cloud Engineering ----------
BRANCHES.append(dict(slug="cloud-engineering", name="Cloud Engineering", prefix="cloud",
  notes=[
    "Linux and networking come before the cloud, because a cloud is other people's Linux machines and networks.",
    "Cloud fundamentals come before one provider in depth, so the concepts transfer if you switch providers.",
    "Managed services come before Kubernetes; most cloud workloads should use them first.",
    "Infrastructure as code is core: clicking in the console does not scale and cannot be reviewed.",
    "Security and cost are part of the job from the start, not something another team does later."],
  stages=[
    ("Foundations", [INTERNET, CLI, VCS, LINUX, NETWORK_OPS, OPS_PROGRAMMING]),
    ("Cloud Core", [
        CLOUD_CORE, CLOUD_PROVIDER,
        B("cloud-managed-services", "Managed Cloud Services", "Core", "The services most workloads are built from.",
          c("managed-databases-cloud", "Managed databases"),
          c("serverless", "Serverless functions"),
          c("managed-queues-events", "Managed queues & events"),
          t("cdn", "CDN"),
          c("managed-dns", "Managed DNS"),
          c("managed-kubernetes", "Managed Kubernetes (EKS, AKS, GKE)")),
        CP("cloud-beginner-projects", "Beginner Project Ideas",
           "Host a web app on one provider using a managed database, object storage, a CDN and a custom domain with HTTPS.")]),
    ("Automation", [IAC, CONTAINERS, KUBERNETES, CICD_OPS]),
    ("Secure, Observe & Optimise", [
        B("cloud-security-basics", "Cloud Security Basics", "Core", "Secure accounts, identities and data in the cloud.",
          c("cloud-iam", "Cloud identity & access management (IAM)"),
          c("least-privilege", "Least privilege"),
          c("encryption-at-rest", "Encryption at rest & in transit"),
          c("cloud-security-posture", "Security posture & misconfiguration checks")),
        OBSERVABILITY,
        B("cloud-cost-basics", "Cloud Cost Basics", "Core", "Know what your infrastructure costs and why.",
          c("cloud-pricing-models", "Pricing models (on-demand, reserved, spot)"),
          c("tagging-allocation", "Tagging & cost allocation"),
          c("rightsizing", "Rightsizing")),
        CP("cloud-intermediate-projects", "Intermediate Project Ideas",
           "Build a three-tier app entirely in Terraform across two availability zones, with monitoring, least-privilege IAM and a cost report.")]),
    ("Going Further", [
        ai_assist(),
        CP("cloud-advanced-projects", "Advanced Project Ideas",
           "Migrate a self-hosted app to the cloud with IaC, zero downtime, autoscaling, backups and a documented cost estimate.")]),
  ]))

# ---------- 5. Cloud Architecture ----------
BRANCHES.append(dict(slug="cloud-architecture", name="Cloud Architecture", prefix="carch",
  notes=[
    "Cloud architecture builds on cloud engineering and on software architecture; both are reused as shared or linked blocks.",
    "Well-Architected thinking comes first, because every cloud design is a trade-off between its pillars.",
    "Organisation-level design (landing zones, accounts, networking hubs) has its own stage: it is what separates architects from engineers.",
    "Migration and multi-cloud come after the core patterns, since they apply those patterns under constraints.",
    "Communicating designs reuses Shelf 3's documentation block (C4, ADRs, design docs)."],
  stages=[
    ("Foundations", [
        CLOUD_CORE, CLOUD_PROVIDER, NETWORK_OPS,
        B("carch-architecture-link", "Software Architecture", "Core", "Taught in full in the Software Architecture branch.",
          L("architecture-styles", "Architecture Styles"),
          L("distributed-architecture", "Distributed Architecture"),
          L("system-design", "System Design"))]),
    ("Designing Cloud Systems", [
        B("well-architected", "Well-Architected Design", "Core", "Judge designs against the pillars every provider uses.",
          c("well-architected-framework", "Well-Architected frameworks"),
          c("high-availability-design", "High availability design"),
          c("multi-region", "Multi-region & disaster recovery"),
          c("performance-efficiency", "Performance efficiency"),
          c("sustainability-cloud", "Sustainability", "Optional")),
        B("cloud-design-patterns", "Cloud Design Patterns", "Core", "Reusable answers to common cloud problems.",
          c("serverless", "Serverless functions"),
          c("event-driven", "Event-driven design"),
          c("cqrs-event-sourcing", "CQRS & event sourcing"),
          c("caching-patterns-cloud", "Caching patterns at the edge and in the data tier")),
        CP("carch-beginner-projects", "Beginner Project Ideas",
           "Design a highly available web platform on paper, scored against each Well-Architected pillar, with costs estimated.")]),
    ("Enterprise Cloud", [
        B("cloud-foundations-org", "Landing Zones & Organisation Design", "Core", "Set up a cloud estate that many teams can share safely.",
          c("landing-zones", "Landing zones & account structure"),
          c("hub-spoke-networking", "Hub-and-spoke networking"),
          c("identity-federation", "Identity federation & SSO"),
          c("guardrails-governance", "Guardrails & governance")),
        B("security-architecture-cloud", "Security Architecture", "Core", "Design security in, from identity to data.",
          c("zero-trust", "Zero trust architecture"),
          c("encryption-at-rest", "Encryption at rest & in transit"),
          c("security-by-design", "Security by design")),
        B("cost-architecture", "Designing for Cost", "Core", "Make cost a design input, not a surprise.",
          c("cloud-pricing-models", "Pricing models (on-demand, reserved, spot)"),
          c("unit-economics", "Unit economics"),
          c("tagging-allocation", "Tagging & cost allocation"))]),
    ("Migration & Hybrid", [
        B("cloud-migration", "Migration & Multi-Cloud", "Core", "Move existing systems and work across providers.",
          c("migration-strategies", "Migration strategies (the 6 Rs)"),
          c("hybrid-multi-cloud", "Hybrid & multi-cloud"),
          c("data-migration-cloud", "Data migration at scale"),
          c("legacy-modernization", "Legacy modernization")),
        CP("carch-intermediate-projects", "Intermediate Project Ideas",
           "Write a migration plan for a real on-premises system: target architecture, landing zone, migration waves, risks and cost.")]),
    ("Leading Designs", [
        B("carch-documentation-link", "Documenting & Leading", "Core", "Taught in full in the Software Architecture branch.",
          L("architecture-documentation", "Documenting Architecture"),
          L("architect-leadership", "Architectural Leadership")),
        CP("carch-advanced-projects", "Advanced Project Ideas",
           "Produce a reference architecture for a multi-team platform with C4 diagrams, ADRs, landing zone design and a cost model, and defend it in review.")]),
  ]))

# ---------- 6. System Administration ----------
BRANCHES.append(dict(slug="system-administration", name="System Administration", prefix="sysadmin",
  notes=[
    "Linux and Windows are both covered: most organisations run both, and sysadmins are expected to handle each.",
    "Networking and core IT services (DNS, DHCP, directory) come before automation, so you know what you are automating.",
    "Backups and security basics are core, because a sysadmin's first duty is not losing data or access.",
    "Automation (Ansible, PowerShell, scripting) replaces repetitive manual work and leads naturally into DevOps.",
    "Cloud is linked at the end as the next step, not a requirement."],
  stages=[
    ("Foundations", [INTERNET, CLI, LINUX]),
    ("Windows & Directory Services", [
        B("windows-server", "Windows Server Administration", "Core", "Run Windows servers and the directory most companies depend on.",
          t("windows-server", "Windows Server"),
          t("active-directory", "Active Directory"),
          c("group-policy", "Group Policy"),
          t("powershell", "PowerShell")),
        CP("sysadmin-beginner-projects", "Beginner Project Ideas",
           "Build a home lab with a Linux server and a Windows domain controller, join a client to the domain and share files between them.")]),
    ("Networks & Services", [
        NETWORK_OPS,
        B("core-it-services", "Core IT Services", "Core", "The services every office and server room needs.",
          c("dhcp-dns-servers", "DHCP & DNS servers"),
          c("file-print-services", "File & print services"),
          c("email-collaboration", "Email & collaboration suites (Microsoft 365, Google Workspace)"),
          c("web-servers", "Web servers (Nginx, Apache, IIS)")),
        B("virtualization", "Virtualization", "Core", "Run many servers on shared hardware.",
          c("virtualization-concepts", "Virtual machines & hypervisors"),
          t("vmware-proxmox", "VMware / Proxmox", "Recommended"),
          t("hyper-v", "Hyper-V", "Alternative"))]),
    ("Protect & Monitor", [
        B("backup-dr-sysadmin", "Backups & Disaster Recovery", "Core", "Make sure systems and data can always be restored.",
          c("backup-strategies", "Backup strategies (full, incremental, logical)"),
          c("restore-testing", "Testing restores regularly"),
          c("disaster-recovery", "Disaster recovery planning")),
        B("sysadmin-security", "Security Basics for Admins", "Core", "Keep systems patched, locked down and audited.",
          c("patch-management", "Patch management"),
          c("system-hardening", "System hardening"),
          c("least-privilege", "Least privilege"),
          c("mfa-account-security", "MFA & account security")),
        B("sysadmin-monitoring", "Monitoring", "Core", "Know about problems before users call.",
          t("zabbix-nagios", "Zabbix / Nagios", "Alternative"),
          t("prometheus-grafana", "Prometheus & Grafana", "Alternative"),
          c("alerting", "Alerting"),
          c("linux-logs", "Logs & journald"))]),
    ("Automation & Service Management", [
        CONFIG_MGMT, OPS_PROGRAMMING,
        B("it-service-management", "IT Service Management", "Core", "Run IT as a reliable service.",
          c("itil", "IT service management (ITIL)"),
          c("ticketing-helpdesk", "Ticketing & help desk"),
          c("change-management", "Change management"),
          c("asset-inventory", "Asset & inventory management")),
        CP("sysadmin-intermediate-projects", "Intermediate Project Ideas",
           "Automate the setup of five servers with Ansible and PowerShell, with monitoring, patching and tested backups.")]),
    ("Going Further", [
        B("sysadmin-next-steps", "Next Steps: Cloud & DevOps", "Optional", "Where many sysadmins go next.",
          L("cloud-fundamentals", "Cloud Fundamentals"),
          L("containers", "Containers"),
          L("version-control", "Version Control")),
        AIOPS,
        CP("sysadmin-advanced-projects", "Advanced Project Ideas",
           "Run the IT for a small (real or simulated) office: directory, email, backups, monitoring, patching and a documented DR test.")]),
  ]))

# ---------- 7. DevSecOps ----------
BRANCHES.append(dict(slug="devsecops", name="DevSecOps", prefix="devsecops",
  notes=[
    "DevSecOps needs DevOps first: Linux, CI/CD, containers, Kubernetes and IaC are the shared blocks it secures.",
    "Security fundamentals and threat modeling come before tools, so scans are chosen for real risks rather than by habit.",
    "Securing the pipeline comes before securing runtime, because most vulnerabilities can be stopped before deployment.",
    "Supply-chain security (SBOMs, signing) has its own block; it is now one of the biggest attack paths.",
    "AI security is included because pipelines increasingly ship LLM features and AI-generated code."],
  stages=[
    ("Foundations", [CLI, VCS, VCS_HOST, LINUX, CONTAINERS, CICD_OPS]),
    ("Security Fundamentals", [
        B("devsecops-security-basics", "Security Fundamentals for DevOps", "Core", "What you are defending, and from whom.",
          c("owasp-top-10", "OWASP Top 10 (XSS, CSRF, injection)"),
          c("threat-modeling", "Threat modeling"),
          c("least-privilege", "Least privilege"),
          c("secure-sdlc", "Secure software development lifecycle")),
        SECRETS_OPS]),
    ("Securing the Pipeline", [
        B("secure-pipeline", "Security Testing in CI/CD", "Core", "Catch vulnerabilities on every commit.",
          c("sast", "Static analysis (SAST)"),
          c("sca-dependency-scanning", "Dependency scanning (SCA)"),
          c("secret-scanning", "Secret scanning"),
          c("dast-basics", "Automated security scans (DAST)"),
          t("semgrep", "Semgrep"),
          t("trivy", "Trivy"),
          t("owasp-zap", "OWASP ZAP", "Optional")),
        B("supply-chain-security", "Software Supply-Chain Security", "Core", "Trust what you build and what you depend on.",
          c("dependency-security", "Dependency & supply-chain safety"),
          c("sbom", "SBOMs"),
          c("artifact-signing", "Artifact signing (Sigstore, cosign)"),
          c("slsa", "SLSA levels", "Optional")),
        CP("devsecops-beginner-projects", "Beginner Project Ideas",
           "Add SAST, dependency, secret and image scanning to a CI pipeline, with a policy that blocks critical findings.")]),
    ("Securing Infrastructure & Runtime", [
        KUBERNETES, IAC,
        B("container-k8s-security", "Container & Kubernetes Security", "Core", "Lock down images, clusters and workloads.",
          c("image-scanning-hardening", "Image scanning & minimal images"),
          c("pod-security", "Pod security & admission control"),
          POLICY_AS_CODE,
          c("runtime-security", "Runtime security (Falco)"),
          c("network-policies", "Network policies")),
        B("iac-cloud-security", "IaC & Cloud Security", "Core", "Find misconfigurations before they are deployed.",
          c("iac-scanning", "IaC scanning (Checkov, tfsec)"),
          c("cloud-security-posture", "Security posture & misconfiguration checks"),
          c("cloud-iam", "Cloud identity & access management (IAM)")),
        CP("devsecops-intermediate-projects", "Intermediate Project Ideas",
           "Secure a Kubernetes deployment end to end: signed images, admission policies, network policies, runtime alerts and scanned Terraform.")]),
    ("Compliance & Response", [
        B("compliance-as-code", "Compliance as Code", "Core", "Prove you meet requirements automatically.",
          c("compliance-automation", "Automated compliance checks"),
          c("audit-logging", "Audit logging"),
          c("security-frameworks", "Security frameworks (NIST CSF, CIS Controls)")),
        INCIDENT_MGMT,
        B("ai-security-devsecops", "Securing AI in the Pipeline", "Core", "New risks from LLM features and AI-written code.",
          c("prompt-injection", "Prompt injection risks"),
          c("ai-code-review-security", "Security review of AI-generated code"),
          c("model-supply-chain", "Model & dataset supply-chain risks")),
        CP("devsecops-advanced-projects", "Advanced Project Ideas",
           "Build a reference secure pipeline for a team: threat model, all scanners, signed releases, policy gates, compliance evidence and an incident runbook.")]),
  ]))

# ---------- 8. FinOps ----------
BRANCHES.append(dict(slug="finops", name="FinOps", prefix="finops",
  notes=[
    "FinOps starts with how the cloud works and how it is priced; you cannot optimise a bill you cannot read.",
    "Visibility (tagging, allocation, showback) comes before optimisation, because savings need owners.",
    "Data skills (spreadsheets, SQL, dashboards) are shared blocks with the Data shelf: FinOps is analysis of billing data.",
    "Optimisation is followed by forecasting and unit economics, which turn cost control into business planning.",
    "AI and GPU spend has its own block; it is now one of the fastest-growing cloud costs."],
  stages=[
    ("Foundations", [
        CLOUD_CORE,
        B("finops-foundations", "FinOps Foundations", "Core", "The practice and who does what.",
          c("finops-principles", "FinOps principles & lifecycle (inform, optimise, operate)"),
          c("cloud-pricing-models", "Pricing models (on-demand, reserved, spot)"),
          c("cloud-billing-data", "Reading cloud bills & cost data"),
          c("focus-spec", "FOCUS billing data standard", "Optional"))]),
    ("Data Skills", [SPREADSHEETS, SQL_ANALYSIS, BI]),
    ("Inform: Visibility", [
        B("cost-visibility", "Cost Visibility & Allocation", "Core", "Show every team what it spends.",
          c("tagging-allocation", "Tagging & cost allocation"),
          c("showback-chargeback", "Showback & chargeback"),
          t("cloud-cost-tools", "Cloud cost tools (AWS Cost Explorer, Azure Cost Management)"),
          t("finops-platforms", "FinOps platforms (Kubecost, Vantage, CloudZero)", "Optional")),
        CP("finops-beginner-projects", "Beginner Project Ideas",
           "Build a cost dashboard from a cloud billing export, broken down by team and service, with untagged spend highlighted.")]),
    ("Optimise", [
        B("cost-optimization", "Cost Optimisation", "Core", "Cut waste without hurting reliability.",
          c("rightsizing", "Rightsizing"),
          c("commitment-discounts", "Savings plans & reserved instances"),
          c("spot-usage", "Spot & preemptible capacity"),
          c("storage-lifecycle", "Storage tiering & lifecycle"),
          c("k8s-cost", "Kubernetes cost management")),
        B("ai-cost-management", "AI & GPU Costs", "Core", "Control the cost of models, GPUs and LLM APIs.",
          c("gpu-scheduling", "GPU scheduling & cost"),
          c("llm-token-costs", "LLM token & API costs"),
          c("cost-latency-optimization", "Cost & latency optimization"))]),
    ("Operate: Planning & Culture", [
        B("forecasting-budgeting", "Forecasting & Budgeting", "Core", "Predict spend and tie it to business value.",
          c("forecasting-basics", "Forecasting basics"),
          c("budgets-anomaly-alerts", "Budgets & anomaly alerts"),
          c("unit-economics", "Unit economics")),
        B("finops-culture", "FinOps Culture", "Core", "Make cost everyone's shared responsibility.",
          c("kpis-metrics", "KPIs & business metrics"),
          c("stakeholder-requirements", "Gathering requirements from stakeholders"),
          c("engineering-finance-collaboration", "Working between engineering and finance")),
        CP("finops-intermediate-projects", "Intermediate Project Ideas",
           "Find and deliver savings on a real or sample account: rightsizing, commitments and storage lifecycle, with a before-and-after report.")]),
    ("Going Further", [
        B("finops-automation", "Automating FinOps", "Optional", "Turn recurring cost work into code.",
          t("terraform", "Terraform"),
          c("cost-policy-automation", "Automated cost policies & cleanup"),
          t("python", "Python")),
        CP("finops-advanced-projects", "Advanced Project Ideas",
           "Set up a FinOps practice for a company: allocation, forecasts, unit economics, commitment strategy and a monthly review process.")]),
  ]))

SHELF = dict(number=6, dir="06-devops-cloud-and-infrastructure", name="DevOps, Cloud & Infrastructure", branches=BRANCHES)

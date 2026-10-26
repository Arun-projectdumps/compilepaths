"""Shelf 7: Cybersecurity.

Boundaries:
- Penetration Testing = authorised, scoped security testing of networks and web apps, with reports.
- SOC Analysis = monitor, triage and escalate alerts (blue team).
- Incident Response & Digital Forensics = contain incidents and investigate evidence.
- Malware Analysis / Reverse Engineering = understand software without source code, for defence.
- Application / Cloud / Network Security = defend one layer in depth.
- Threat Intelligence = understand adversaries and turn that into defensive decisions.
- Cryptography = the maths and correct use of crypto.
- GRC = risk, policy, compliance and audit.
- OT/ICS Security = protect industrial control systems.

The Red Teaming branch has no roadmap spec yet.

Every branch starts from the same security, networking and Linux foundations, so a learner moving
between security roles keeps progress.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import AUTH_WEB
from shelves.s04_data import PYTHON
from shelves.s06_devops_cloud_and_infrastructure import (LINUX, NETWORK_OPS, CLOUD_CORE, CLOUD_PROVIDER,
                                                         KUBERNETES, IAC)

# ---------- shared security blocks ----------
SEC_FOUNDATIONS = B("security-fundamentals", "Security Fundamentals", "Core", "The core ideas every security role is built on.",
    c("cia-triad", "CIA triad"),
    c("threats-vulnerabilities-risk", "Threats, vulnerabilities & risk"),
    c("authn-authz", "Authentication vs authorization"),
    c("defense-in-depth", "Defense in depth"),
    c("cryptography-basics", "Cryptography basics (hashing, symmetric, asymmetric)"),
    c("security-frameworks", "Security frameworks (NIST CSF, CIS Controls)"))
PACKET_ANALYSIS = B("packet-analysis", "Packet Analysis", "Core", "See exactly what is crossing the network.",
    t("wireshark", "Wireshark"),
    t("tcpdump", "tcpdump"),
    c("common-protocols", "Common protocols on the wire (HTTP, DNS, SMTP, SSH)"),
    c("reading-pcaps", "Reading packet captures"))
WINDOWS_SEC = B("windows-for-security", "Windows for Security", "Core", "How Windows works, from a security point of view.",
    c("windows-internals-basics", "Processes, services & the registry"),
    t("active-directory", "Active Directory"),
    t("powershell", "PowerShell"),
    c("windows-event-logs", "Windows event logs"))
SEC_LAB = B("security-lab", "Your Security Lab", "Core", "A safe, legal place to practise.",
    c("home-lab", "Building a home lab with virtual machines"),
    c("virtualization-concepts", "Virtual machines & hypervisors"),
    c("legal-ethics-security", "Laws, authorisation & ethics"),
    t("practice-platforms-sec", "Practice platforms (TryHackMe, Hack The Box)"))
CTF = B("ctf-practice", "Capture the Flag", "Optional", "Legal competitions that sharpen practical skills.",
    c("ctf", "CTF competitions"),
    t("picoctf-ctftime", "picoCTF & CTFtime"))
MITRE = c("mitre-attack", "MITRE ATT&CK")
SEC_REPORTING = B("security-reporting", "Scoping & Reporting", "Core", "Agree what is in scope, and explain findings so they get fixed.",
    c("rules-of-engagement", "Scope, authorisation & rules of engagement"),
    c("cvss", "Severity scoring (CVSS)"),
    c("security-findings-reports", "Writing findings & remediation advice"))
WEB_SECURITY_TESTING = B("web-security-testing", "Web Application Security Testing", "Core", "Find the common web weaknesses so they can be fixed.",
    c("owasp-top-10", "OWASP Top 10 (XSS, CSRF, injection)"),
    t("burp-suite", "Burp Suite"),
    c("api-security-testing", "API security testing"),
    c("owasp-testing-guide", "OWASP Web Security Testing Guide"))
SIEM = B("siem-log-analysis", "SIEM & Log Analysis", "Core", "Collect logs and turn them into detections.",
    c("log-sources", "Log sources (endpoint, network, cloud)"),
    c("windows-event-logs", "Windows event logs"),
    t("splunk", "Splunk", "Recommended"),
    t("elastic-security", "Elastic Security", "Alternative"),
    t("microsoft-sentinel", "Microsoft Sentinel", "Alternative"),
    c("detection-rules", "Writing detection rules (Sigma, KQL, SPL)"))
INCIDENT_RESPONSE = B("incident-response", "Incident Response", "Core", "Contain an attack and get the business back to normal.",
    c("ir-lifecycle", "Incident response lifecycle (NIST)"),
    c("containment-eradication", "Containment, eradication & recovery"),
    c("ir-playbooks", "Incident response playbooks"),
    c("ir-communication", "Communicating during an incident"))
FORENSICS = B("digital-forensics", "Digital Forensics", "Core", "Collect and examine evidence without spoiling it.",
    c("evidence-handling", "Evidence handling & chain of custody"),
    c("disk-forensics", "Disk & file-system forensics"),
    c("memory-forensics", "Memory forensics"),
    t("volatility", "Volatility"),
    t("autopsy", "Autopsy"),
    c("timeline-analysis", "Timeline analysis"))
MALWARE_BASICS = B("malware-fundamentals", "Malware Analysis Fundamentals", "Core", "Understand what a suspicious file does, safely, so it can be detected and removed.",
    c("malware-types", "Malware categories"),
    c("malware-lab-safety", "Isolated analysis environments"),
    c("static-analysis-malware", "Static analysis"),
    c("behavioral-analysis-malware", "Behavioural analysis in a sandbox"),
    t("yara", "YARA rules"))
C_PROG = B("c-programming", "C Programming", "Core", "The language closest to the machine.",
    t("c", "C"),
    c("pointers-memory", "Pointers & manual memory management"),
    c("structs-unions", "Structs & unions"),
    c("compilation-linking", "Compiling, linking & loading"),
    c("undefined-behavior", "Undefined behaviour"),
    t("gcc-clang", "GCC / Clang"),
    t("make-cmake", "Make & CMake"))
ASSEMBLY = B("assembly-language", "Assembly Language", "Core", "Read what the CPU actually runs.",
    t("assembly", "Assembly language"),
    c("registers-calling-conventions", "Registers & calling conventions"),
    c("stack-frames", "The stack & stack frames"),
    c("x86-arm-differences", "x86-64 vs ARM"))
RE_TOOLS = B("reverse-engineering-tools", "Reverse Engineering Tools", "Core", "Read and debug programs without source code.",
    t("ghidra", "Ghidra", "Recommended"),
    t("ida-pro", "IDA Pro", "Alternative"),
    t("debuggers-re", "Debuggers (x64dbg, GDB)"),
    c("executable-formats", "PE & ELF file formats"),
    c("disassembly-decompilation", "Disassembly & decompilation"))
THREAT_MODELING = B("threat-modeling-block", "Threat Modeling", "Core", "Find design weaknesses before they are built.",
    c("threat-modeling", "Threat modeling"),
    c("stride", "STRIDE"),
    c("attack-trees", "Attack trees & data-flow diagrams"))
AI_SECURITY = B("ai-security", "AI & LLM Security", "Core", "Defend the new risks that AI systems bring.",
    c("prompt-injection", "Prompt injection risks"),
    c("owasp-llm-top-10", "OWASP Top 10 for LLM applications"),
    c("ai-guardrails-security", "Guardrails & monitoring for AI systems"))
SECURITY_AUTOMATION = B("security-automation", "Security Automation", "Core", "Automate repetitive security work.",
    t("python", "Python"),
    c("soar", "SOAR & playbook automation"),
    c("security-apis", "Working with security tool APIs"))
CRYPTO_APPLIED = B("applied-cryptography", "Applied Cryptography", "Core", "Use cryptography correctly in real systems.",
    c("tls", "TLS & encryption in transit"),
    c("pki-certificates", "PKI & certificates"),
    c("key-management", "Key management"),
    c("crypto-libraries", "Using crypto libraries safely"),
    c("crypto-mistakes", "Common crypto implementation mistakes"))
VULN_MGMT = B("vulnerability-management", "Vulnerability Management", "Core", "Find, prioritise and fix weaknesses across an organisation.",
    c("vulnerability-scanning", "Vulnerability scanning"),
    t("nessus-openvas", "Nessus / OpenVAS"),
    c("cvss", "Severity scoring (CVSS)"),
    c("patch-management", "Patch management"),
    c("risk-based-prioritization", "Risk-based prioritisation"))

BRANCHES = []


def foundations(*extra):
    """The shared start of every security branch."""
    return ("Foundations", [SEC_FOUNDATIONS, NETWORK_OPS, LINUX, *extra])


# ---------- 1. Penetration Testing ----------
BRANCHES.append(dict(slug="penetration-testing-and-ethical-hacking", name="Penetration Testing & Ethical Hacking", prefix="pentest",
  notes=[
    "Networking, Linux and Windows come first: you cannot test systems you do not understand.",
    "Authorisation, ethics and a legal home lab come before any testing; testing without permission is a crime.",
    "Testing follows the professional order: scope, discovery, assessment, then reporting.",
    "Reporting is a full block, because the report and its fixes are what a client pays for.",
    "Certifications are resources inside blocks, not branches; the roadmap stays focused on skills."],
  stages=[
    foundations(WINDOWS_SEC, PACKET_ANALYSIS),
    ("Lab & Scripting", [
        SEC_LAB, PYTHON,
        CP("pentest-beginner-projects", "Beginner Project Ideas",
           "Complete 20 beginner rooms on a legal practice platform and write a short walkthrough of each in your own words.")]),
    ("Assessment", [
        B("security-assessment", "Discovery & Assessment", "Core", "Map an authorised target and find its weaknesses.",
          c("osint", "Open-source intelligence (OSINT)"),
          t("nmap", "Nmap"),
          c("vulnerability-scanning", "Vulnerability scanning"),
          t("nessus-openvas", "Nessus / OpenVAS"),
          c("pentest-methodology", "Testing methodologies (PTES, OWASP)")),
        WEB_SECURITY_TESTING,
        CP("pentest-intermediate-projects", "Intermediate Project Ideas",
           "Assess a deliberately vulnerable lab app (e.g. OWASP Juice Shop) and write a professional report with fixes.")]),
    ("Professional Practice", [
        SEC_REPORTING, AI_SECURITY, CTF,
        CP("pentest-advanced-projects", "Advanced Project Ideas",
           "Run a mock engagement in your own lab: written scope, testing, an executive summary and technical findings with remediation.")]),
  ]))

# ---------- 2. SOC Analysis ----------
BRANCHES.append(dict(slug="soc-analysis-blue-team", name="SOC Analysis (Blue Team)", prefix="soc",
  notes=[
    "Networking, Linux and Windows logs come first, because alerts are only meaningful if you know what normal looks like.",
    "SIEM and log analysis come before triage: an analyst lives in the SIEM.",
    "MITRE ATT&CK is used to label and reason about alerts, so it sits in the triage block.",
    "Incident response is shared with the DFIR branch, so moving from SOC to IR keeps progress.",
    "Automation closes the path; it is how SOC teams handle growing alert volume."],
  stages=[
    foundations(WINDOWS_SEC, PACKET_ANALYSIS),
    ("Monitoring", [
        SIEM,
        B("endpoint-security", "Endpoint Security", "Core", "Protect and watch laptops and servers.",
          c("edr", "Endpoint detection & response (EDR)"),
          c("endpoint-hardening", "Endpoint hardening"),
          c("email-security", "Email security")),
        CP("soc-beginner-projects", "Beginner Project Ideas",
           "Set up a free SIEM in a home lab, send it logs from a Windows and a Linux machine, and build three detections.")]),
    ("Triage & Response", [
        B("alert-triage", "Alert Triage", "Core", "Decide quickly which alerts are real.",
          c("alert-triage-process", "Alert triage process"),
          c("phishing-analysis", "Phishing analysis"),
          c("iocs", "Indicators of compromise (IOCs)"),
          MITRE,
          c("false-positive-tuning", "Tuning false positives")),
        INCIDENT_RESPONSE,
        B("threat-hunting", "Threat Hunting", "Optional", "Look for threats that no alert caught.",
          c("hypothesis-hunting", "Hypothesis-driven hunting"),
          c("hunting-queries", "Hunting queries")),
        CP("soc-intermediate-projects", "Intermediate Project Ideas",
           "Investigate the alerts in a public SOC training dataset (e.g. Boss of the SOC) and write up each case.")]),
    ("Scaling the SOC", [
        SECURITY_AUTOMATION, VULN_MGMT,
        B("ai-in-soc", "AI in the SOC", "Optional", "Use AI assistants for triage, carefully.",
          c("ai-soc-copilots", "AI copilots for triage & investigation"),
          c("verifying-ai-output", "Verifying AI-generated queries & numbers")),
        CP("soc-advanced-projects", "Advanced Project Ideas",
           "Build an automated triage playbook that enriches, scores and routes alerts, and measure the time it saves.")]),
  ]))

# ---------- 3. Incident Response & Digital Forensics ----------
BRANCHES.append(dict(slug="incident-response-and-digital-forensics", name="Incident Response & Digital Forensics", prefix="dfir",
  notes=[
    "Operating system internals (Windows and Linux) come first; evidence lives in their logs, memory and file systems.",
    "Incident response comes before deep forensics, since containing an attack is more urgent than explaining it.",
    "Evidence handling is the first forensics item: mishandled evidence cannot be used.",
    "Malware fundamentals are shared with the Malware Analysis branch.",
    "Reporting is core, because forensic findings often end up in front of management, regulators or courts."],
  stages=[
    foundations(WINDOWS_SEC),
    ("Incident Response", [
        INCIDENT_RESPONSE, SIEM,
        CP("dfir-beginner-projects", "Beginner Project Ideas",
           "Write an incident response playbook for ransomware and run it as a tabletop exercise with friends or classmates.")]),
    ("Forensics", [
        FORENSICS,
        B("network-cloud-forensics", "Network & Cloud Forensics", "Core", "Evidence beyond a single disk.",
          c("network-forensics", "Network forensics"),
          t("wireshark", "Wireshark"),
          c("cloud-forensics", "Cloud forensics & logs")),
        MALWARE_BASICS,
        CP("dfir-intermediate-projects", "Intermediate Project Ideas",
           "Analyse a public forensic image and memory capture, build a timeline of the incident and identify the root cause.")]),
    ("Reporting", [
        B("forensic-reporting", "Forensic Reporting", "Core", "Present findings that stand up to scrutiny.",
          c("forensic-reports", "Forensic reports"),
          c("legal-considerations", "Legal & regulatory considerations"),
          c("lessons-learned", "Lessons-learned reviews")),
        CP("dfir-advanced-projects", "Advanced Project Ideas",
           "Run a full simulated incident in your lab: detection, containment, forensic analysis and a final report for management.")]),
  ]))

# ---------- 4. Malware Analysis ----------
BRANCHES.append(dict(slug="malware-analysis", name="Malware Analysis", prefix="malware",
  notes=[
    "Operating system internals, C and assembly come first; malware is just a program, read at a low level.",
    "A safe, isolated lab comes before any sample is opened.",
    "Static and behavioural analysis come before deeper reverse engineering, which is shared with the Reverse Engineering branch.",
    "The goal is defence: every analysis ends with detections (YARA, IOCs) and a report others can act on."],
  stages=[
    foundations(WINDOWS_SEC),
    ("Low-Level Foundations", [C_PROG, ASSEMBLY, PYTHON]),
    ("Analysis", [
        MALWARE_BASICS, RE_TOOLS,
        CP("malware-beginner-projects", "Beginner Project Ideas",
           "In an isolated lab, analyse a known sample from a public training set and document its behaviour and indicators.")]),
    ("Detection & Reporting", [
        B("malware-detection-reporting", "Detections & Reports", "Core", "Turn analysis into protection for others.",
          c("iocs", "Indicators of compromise (IOCs)"),
          c("yara-rule-writing", "Writing YARA rules"),
          MITRE,
          c("malware-reports", "Malware analysis reports")),
        CP("malware-intermediate-projects", "Intermediate Project Ideas",
           "Write a full report on a training sample with IOCs, ATT&CK mapping and YARA rules that detect it.")]),
  ]))

# ---------- 5. Reverse Engineering ----------
BRANCHES.append(dict(slug="reverse-engineering", name="Reverse Engineering", prefix="re",
  notes=[
    "Computer architecture and operating systems are linked from Computer Science Fundamentals; reverse engineering reads their output.",
    "C and assembly come before tools: a decompiler is only useful if you can check what it shows.",
    "File formats come with the tools, since every binary starts with its headers.",
    "Uses beyond malware (interoperability, firmware, protocols, CTFs) are covered, because reverse engineering is a general skill."],
  stages=[
    ("Foundations", [
        B("re-cs-link", "How Computers Run Code", "Core", "Taught in full in Computer Science Fundamentals.",
          L("computer-architecture", "Computer Architecture"),
          L("operating-systems", "Operating Systems")),
        LINUX]),
    ("Low-Level Programming", [C_PROG, ASSEMBLY]),
    ("Reversing", [
        RE_TOOLS,
        CP("re-beginner-projects", "Beginner Project Ideas",
           "Solve beginner reversing challenges (crackmes) and explain each program's logic from its disassembly.")]),
    ("Applications", [
        B("re-applications", "Where Reverse Engineering Is Used", "Core", "Real uses of reading software without source.",
          c("protocol-reverse-engineering", "Protocol reverse engineering"),
          c("firmware-analysis", "Firmware analysis"),
          c("mobile-app-reversing", "Mobile app reversing"),
          c("interoperability-re", "Interoperability & legacy software")),
        MALWARE_BASICS, CTF,
        CP("re-advanced-projects", "Advanced Project Ideas",
           "Document an undocumented file format or network protocol well enough to write your own working parser for it.")]),
  ]))

# ---------- 6. Application Security ----------
BRANCHES.append(dict(slug="application-security", name="Application Security", prefix="appsec",
  notes=[
    "AppSec assumes you can build software; the path starts with how web apps and authentication work.",
    "Threat modeling comes before testing, so effort goes to the riskiest parts of a design.",
    "Secure coding comes before security testing, since prevention is cheaper than detection.",
    "Testing tools are shared with DevSecOps (SAST, SCA, DAST), so both branches carry progress.",
    "Running an AppSec programme (champions, vulnerability management) is the senior end of the role."],
  stages=[
    ("Foundations", [
        SEC_FOUNDATIONS, AUTH_WEB,
        B("appsec-web-basics", "How Web Apps Work", "Core", "Taught in full in the Backend branch.",
          L("be-api-design", "API Design"),
          c("cors", "CORS"),
          c("csp", "Content Security Policy"))]),
    ("Design & Code", [
        THREAT_MODELING,
        B("secure-coding", "Secure Coding", "Core", "Write code that resists common attacks.",
          c("input-validation", "Input validation & output encoding"),
          c("password-hashing", "Password hashing (bcrypt, Argon2)"),
          c("secrets-management", "Secrets management"),
          c("dependency-security", "Dependency & supply-chain safety"),
          c("secure-code-review", "Secure code review")),
        CP("appsec-beginner-projects", "Beginner Project Ideas",
           "Threat-model a small web app you built, fix the top risks you find, and document each fix.")]),
    ("Testing", [
        WEB_SECURITY_TESTING,
        B("appsec-testing", "Security Testing Tools", "Core", "Automate finding vulnerabilities in code and running apps.",
          c("sast", "Static analysis (SAST)"),
          c("sca-dependency-scanning", "Dependency scanning (SCA)"),
          c("secret-scanning", "Secret scanning"),
          c("dast-basics", "Automated security scans (DAST)"),
          t("semgrep", "Semgrep"),
          t("owasp-zap", "OWASP ZAP")),
        CP("appsec-intermediate-projects", "Intermediate Project Ideas",
           "Add SAST, SCA and DAST to a project's CI, triage the results and fix or document every high finding.")]),
    ("Programme & AI", [
        B("appsec-program", "Running an AppSec Programme", "Core", "Scale security across many teams.",
          c("secure-sdlc", "Secure software development lifecycle"),
          c("security-champions", "Security champions"),
          c("risk-based-prioritization", "Risk-based prioritisation"),
          c("bug-bounty-programs", "Bug bounty & disclosure programmes")),
        AI_SECURITY,
        CP("appsec-advanced-projects", "Advanced Project Ideas",
           "Design an AppSec programme for a 50-developer company: threat modeling process, tooling, champions and metrics.")]),
  ]))

# ---------- 7. Cloud Security ----------
BRANCHES.append(dict(slug="cloud-security", name="Cloud Security", prefix="cloudsec",
  notes=[
    "Cloud fundamentals and one provider come first; they are shared with Cloud Engineering.",
    "Identity is the first security block, because in the cloud identity is the main perimeter.",
    "Detection and posture management come before Kubernetes and IaC security, which secure more specialised layers.",
    "Zero trust and compliance close the path, as they shape the whole cloud estate."],
  stages=[
    ("Foundations", [SEC_FOUNDATIONS, NETWORK_OPS, LINUX, CLOUD_CORE, CLOUD_PROVIDER]),
    ("Identity & Data", [
        B("cloud-identity-security", "Cloud Identity Security", "Core", "Control who can do what in the cloud.",
          c("cloud-iam", "Cloud identity & access management (IAM)"),
          c("least-privilege", "Least privilege"),
          c("identity-federation", "Identity federation & SSO"),
          c("mfa-account-security", "MFA & account security")),
        B("cloud-data-protection", "Data Protection", "Core", "Keep data encrypted and under control.",
          c("encryption-at-rest", "Encryption at rest & in transit"),
          c("key-management", "Key management"),
          c("access-control-pii", "Access control & PII handling")),
        CP("cloudsec-beginner-projects", "Beginner Project Ideas",
           "Lock down a new cloud account: MFA, least-privilege roles, encrypted storage and an audit trail, documented step by step.")]),
    ("Detection & Posture", [
        B("cloud-detection-posture", "Cloud Detection & Posture", "Core", "Find misconfigurations and suspicious activity.",
          c("cloud-security-posture", "Security posture & misconfiguration checks"),
          c("cloud-audit-logs", "Cloud audit logs & threat detection"),
          c("cloud-forensics", "Cloud forensics & logs"),
          c("common-cloud-misconfigurations", "Common cloud misconfigurations"))]),
    ("Platform Security", [
        KUBERNETES, IAC,
        B("cloudsec-platform", "Securing Containers & Code", "Core", "Secure workloads and the code that creates them.",
          c("pod-security", "Pod security & admission control"),
          c("policy-as-code", "Policy as code (OPA, Kyverno)"),
          c("iac-scanning", "IaC scanning (Checkov, tfsec)")),
        CP("cloudsec-intermediate-projects", "Intermediate Project Ideas",
           "Build a cloud environment with automated posture checks, alerts on risky activity and policy-as-code guardrails.")]),
    ("Architecture & Compliance", [
        B("cloudsec-architecture", "Secure Cloud Architecture", "Core", "Design the whole estate to be secure by default.",
          c("zero-trust", "Zero trust architecture"),
          c("landing-zones", "Landing zones & account structure"),
          c("cloud-compliance", "Cloud compliance (CIS benchmarks, SOC 2, ISO 27001)")),
        AI_SECURITY,
        CP("cloudsec-advanced-projects", "Advanced Project Ideas",
           "Design and build a secure multi-account landing zone with central logging, detections and compliance reporting.")]),
  ]))

# ---------- 8. Network Security ----------
BRANCHES.append(dict(slug="network-security", name="Network Security", prefix="netsec",
  notes=[
    "Networking and packet analysis come first: network security is networking with an adversary in mind.",
    "Defences (firewalls, segmentation, IDS) come before monitoring, so you know what the monitoring protects.",
    "Secure protocols and applied cryptography are shared with the Cryptography branch.",
    "Zero trust closes the path, since it is replacing the traditional network perimeter."],
  stages=[
    foundations(PACKET_ANALYSIS),
    ("Network Defences", [
        B("network-defenses", "Network Defences", "Core", "Control what can talk to what.",
          c("firewalls-security-groups", "Firewalls & security groups"),
          c("network-segmentation", "Network segmentation"),
          c("ids-ips", "IDS/IPS (Snort, Suricata)"),
          c("network-access-control", "Network access control"),
          c("vpn-vpc", "VPNs & virtual private clouds")),
        CP("netsec-beginner-projects", "Beginner Project Ideas",
           "Build a segmented home-lab network with a firewall and an IDS, and show which traffic each segment allows.")]),
    ("Protocols & Threats", [
        CRYPTO_APPLIED,
        B("network-threats", "Network Threats & Mitigation", "Core", "Recognise common network attacks and stop them.",
          c("network-attack-types", "Common network attack types"),
          c("ddos-mitigation", "DDoS & mitigation"),
          c("wireless-security", "Wireless security"),
          c("dns-security", "DNS security"))]),
    ("Monitoring & Architecture", [
        B("network-monitoring-sec", "Network Security Monitoring", "Core", "Spot attacks in network traffic.",
          c("netflow-monitoring", "NetFlow & network monitoring"),
          c("network-forensics", "Network forensics"),
          t("zeek", "Zeek")),
        B("zero-trust-networking", "Zero Trust Networking", "Core", "Trust no network location by default.",
          c("zero-trust", "Zero trust architecture"),
          c("identity-aware-proxies", "Identity-aware proxies & ZTNA"),
          c("microsegmentation", "Microsegmentation")),
        CP("netsec-advanced-projects", "Advanced Project Ideas",
           "Design a zero-trust network for a small company, with monitoring that catches a simulated attack in your lab.")]),
  ]))

# ---------- 9. Threat Intelligence ----------
BRANCHES.append(dict(slug="threat-intelligence", name="Threat Intelligence", prefix="cti",
  notes=[
    "Security foundations and MITRE ATT&CK come first; intelligence describes adversaries in those terms.",
    "The intelligence lifecycle comes before tools, because intelligence starts with a question someone needs answered.",
    "OSINT is a core collection skill and is shared with penetration testing.",
    "Analytic rigour and writing are core: intelligence is only useful if decision-makers trust and read it."],
  stages=[
    foundations(),
    ("Intelligence Fundamentals", [
        B("threat-intel-fundamentals", "Threat Intelligence Fundamentals", "Core", "What threat intelligence is and how it is produced.",
          c("intel-lifecycle", "Intelligence lifecycle"),
          c("intel-levels", "Strategic, operational & tactical intelligence"),
          c("threat-actors", "Threat actors & campaigns"),
          MITRE,
          c("kill-chain-diamond", "Kill chain & diamond model")),
        CP("cti-beginner-projects", "Beginner Project Ideas",
           "Write a profile of a well-documented threat group from public reports, mapped to MITRE ATT&CK.")]),
    ("Collection & Analysis", [
        B("intel-collection", "Collection", "Core", "Gather information from many sources.",
          c("osint", "Open-source intelligence (OSINT)"),
          c("iocs", "Indicators of compromise (IOCs)"),
          c("intel-feeds", "Threat feeds & sharing communities")),
        B("intel-platforms", "Intelligence Platforms", "Core", "Store, share and use intelligence.",
          t("misp-opencti", "MISP / OpenCTI"),
          c("stix-taxii", "STIX & TAXII")),
        B("intel-analysis", "Analysis & Writing", "Core", "Turn information into judgements people can act on.",
          c("structured-analytic-techniques", "Structured analytic techniques"),
          c("cognitive-bias", "Cognitive bias in analysis"),
          c("intel-reports", "Writing intelligence reports"))]),
    ("Using Intelligence", [
        B("intel-to-defense", "From Intelligence to Defence", "Core", "Make intelligence change what defenders do.",
          c("detection-rules", "Writing detection rules (Sigma, KQL, SPL)"),
          c("hypothesis-hunting", "Hypothesis-driven hunting"),
          c("intel-requirements", "Intelligence requirements from stakeholders")),
        CP("cti-advanced-projects", "Advanced Project Ideas",
           "Produce a monthly threat report for a fictional company in your sector, with detections and recommendations.")]),
  ]))

# ---------- 10. Cryptography ----------
BRANCHES.append(dict(slug="cryptography", name="Cryptography", prefix="crypto",
  notes=[
    "Discrete maths and number theory come first; they are linked from Shelf 2, so that progress carries over.",
    "Symmetric cryptography comes before public-key cryptography, as it is simpler and used for most data.",
    "Applied cryptography is shared with Network Security: most crypto failures are in how it is used, not in the maths.",
    "Post-quantum cryptography and zero-knowledge proofs are included as the active frontiers."],
  stages=[
    ("Mathematical Foundations", [
        B("crypto-math", "Mathematics for Cryptography", "Core", "The number theory that cryptography relies on.",
          L("discrete-math", "Discrete Mathematics"),
          c("modular-arithmetic", "Modular arithmetic"),
          c("gcd-extended-euclid", "GCD, LCM & extended Euclid"),
          c("fast-exponentiation", "Fast exponentiation & modular inverse"),
          c("finite-fields", "Groups & finite fields")),
        PYTHON]),
    ("Core Cryptography", [
        B("symmetric-crypto", "Symmetric Cryptography", "Core", "Encrypt and authenticate with a shared key.",
          c("block-ciphers-modes", "Block ciphers (AES) & modes of operation"),
          c("stream-ciphers", "Stream ciphers"),
          c("hash-functions-macs", "Cryptographic hash functions & MACs"),
          c("authenticated-encryption", "Authenticated encryption (AES-GCM, ChaCha20-Poly1305)")),
        B("public-key-crypto", "Public-Key Cryptography", "Core", "Exchange keys and sign without a shared secret.",
          c("rsa", "RSA"),
          c("diffie-hellman", "Diffie-Hellman key exchange"),
          c("elliptic-curves", "Elliptic-curve cryptography"),
          c("digital-signatures", "Digital signatures")),
        CP("crypto-beginner-projects", "Beginner Project Ideas",
           "Implement textbook RSA and AES-CTR for learning, then explain why you should never use your own versions in production.")]),
    ("Applied Cryptography", [
        CRYPTO_APPLIED,
        B("crypto-protocols", "Protocols", "Core", "How primitives combine into secure protocols.",
          c("tls-handshake", "The TLS 1.3 handshake"),
          c("secure-messaging", "Secure messaging protocols (Signal)"),
          c("password-hashing", "Password hashing (bcrypt, Argon2)")),
        CTF]),
    ("Frontiers", [
        B("crypto-frontiers", "Frontier Cryptography", "Optional", "Where the field is moving.",
          c("post-quantum-crypto", "Post-quantum cryptography"),
          c("zero-knowledge-proofs", "Zero-knowledge proofs"),
          c("homomorphic-encryption", "Homomorphic encryption")),
        CP("crypto-advanced-projects", "Advanced Project Ideas",
           "Migrate a small app's TLS or signing to a post-quantum hybrid scheme and document the trade-offs.")]),
  ]))

# ---------- 11. GRC ----------
BRANCHES.append(dict(slug="governance-risk-and-compliance-grc", name="Governance, Risk & Compliance (GRC)", prefix="grc",
  notes=[
    "Security fundamentals come first; GRC people must understand the controls they assess.",
    "Risk management comes before frameworks, because frameworks are ways of managing risk.",
    "Major frameworks and laws (ISO 27001, SOC 2, GDPR, India's DPDP Act) each get named items, since jobs ask for them by name.",
    "AI governance is included because AI regulation now affects most organisations."],
  stages=[
    ("Foundations", [SEC_FOUNDATIONS]),
    ("Governance & Risk", [
        B("grc-governance", "Security Governance", "Core", "Decide how security is run and who is accountable.",
          c("security-policies", "Security policies & standards"),
          c("security-roles", "Security roles & responsibilities"),
          c("security-awareness", "Security awareness training")),
        B("risk-management", "Risk Management", "Core", "Identify, measure and treat risk.",
          c("risk-assessment", "Risk assessment & treatment"),
          c("risk-registers", "Risk registers"),
          c("third-party-risk", "Third-party & vendor risk"),
          c("business-continuity", "Business continuity planning")),
        CP("grc-beginner-projects", "Beginner Project Ideas",
           "Run a risk assessment for a small (real or fictional) business and write its first three security policies.")]),
    ("Compliance", [
        B("compliance-frameworks", "Frameworks & Standards", "Core", "The frameworks organisations are certified against.",
          c("iso-27001", "ISO 27001"),
          c("soc-2", "SOC 2"),
          c("security-frameworks", "Security frameworks (NIST CSF, CIS Controls)"),
          c("pci-dss", "PCI DSS", "Optional")),
        B("privacy-laws", "Privacy & Data Protection Law", "Core", "Rules for handling personal data.",
          c("data-protection-laws", "Data protection laws (GDPR, India's DPDP Act)"),
          c("privacy-by-design", "Privacy by design"),
          c("data-ethics-privacy", "Data ethics & privacy")),
        B("audits", "Audits & Evidence", "Core", "Prove that controls work.",
          c("internal-audits", "Internal audits"),
          c("control-testing", "Control testing & evidence collection"),
          t("grc-platforms", "GRC platforms (Vanta, Drata, ServiceNow GRC)"))]),
    ("AI Governance", [
        B("ai-governance", "AI Governance", "Core", "Govern how an organisation builds and uses AI.",
          c("ai-regulation", "AI regulation (EU AI Act, India's AI guidelines)"),
          c("iso-42001", "ISO/IEC 42001 AI management systems"),
          c("model-cards", "Model cards & documentation")),
        CP("grc-advanced-projects", "Advanced Project Ideas",
           "Prepare a mock ISO 27001 or SOC 2 readiness assessment: scope, risk assessment, control mapping, gaps and an evidence plan.")]),
  ]))

# ---------- 12. OT / ICS Security ----------
BRANCHES.append(dict(slug="ot-ics-security", name="OT / ICS Security", prefix="ot",
  notes=[
    "IT security and networking foundations come first; they are shared with the rest of the shelf.",
    "How industrial systems work comes before securing them, because safety and uptime come first in OT.",
    "The Purdue model and segmentation are core: most OT defence is about keeping IT problems away from control systems.",
    "IEC 62443 gets its own block as the main OT security standard."],
  stages=[
    foundations(PACKET_ANALYSIS),
    ("Industrial Systems", [
        B("ics-fundamentals", "How Industrial Control Systems Work", "Core", "The machines and networks that run plants and utilities.",
          c("ics-components", "PLCs, SCADA & HMIs"),
          c("industrial-protocols", "Industrial protocols (Modbus, DNP3, OPC UA)"),
          c("purdue-model", "Purdue model"),
          c("it-vs-ot", "IT vs OT priorities (safety, uptime)")),
        CP("ot-beginner-projects", "Beginner Project Ideas",
           "Build a small simulated ICS lab with a soft PLC and HMI, and capture and explain its industrial protocol traffic.")]),
    ("Securing OT", [
        B("ot-security", "OT Security Controls", "Core", "Protect control systems without breaking them.",
          c("network-segmentation", "Network segmentation"),
          c("ot-monitoring", "OT network monitoring"),
          c("ot-asset-inventory", "OT asset inventory"),
          c("safety-systems", "Safety instrumented systems")),
        B("iec-62443-block", "OT Standards", "Core", "The standards OT security programmes follow.",
          c("iec-62443", "IEC 62443"),
          c("ics-incident-history", "Lessons from major ICS incidents")),
        INCIDENT_RESPONSE,
        CP("ot-advanced-projects", "Advanced Project Ideas",
           "Write an OT security assessment for a simulated plant: asset inventory, zones and conduits, risks and a monitoring plan.")]),
  ]))

SHELF = dict(number=7, dir="07-cybersecurity", name="Cybersecurity", branches=BRANCHES)

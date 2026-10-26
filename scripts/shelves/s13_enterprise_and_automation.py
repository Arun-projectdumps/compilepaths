"""Shelf 13: Enterprise & Automation.

Boundaries:
- Enterprise Applications (ERP/CRM) = configuring and extending platforms like Salesforce and SAP.
- RPA = automating rule-based work on existing applications with software bots.
- Low-Code / No-Code = building apps and workflows with visual platforms.

Process analysis and workflow automation are shared, since all three automate business processes.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s04_data import SPREADSHEETS, SQL_ANALYSIS

# ---------- shared blocks ----------
PROCESS_ANALYSIS = B("process-analysis", "Business Process Analysis", "Core", "Understand a process before automating or rebuilding it.",
    c("process-mapping", "Process mapping (BPMN)"),
    c("automation-candidates", "Choosing what to automate"),
    c("stakeholder-requirements", "Gathering requirements from stakeholders"),
    c("process-mining", "Process mining", "Optional"))
WORKFLOW_AUTOMATION = B("workflow-automation", "Workflow Automation", "Core", "Connect apps so work flows between them automatically.",
    t("workflow-tools", "n8n / Zapier / Make"),
    c("triggers-actions", "Triggers, actions & schedules"),
    c("webhooks", "Webhooks"),
    c("rest-apis-json", "Consuming REST APIs & JSON"))
AI_AUTOMATION = B("ai-in-automation", "AI in Automation", "Core", "Add AI steps to business processes, with human checks.",
    c("ai-workflow-steps", "Adding AI steps to workflows"),
    c("document-understanding", "Document understanding & OCR"),
    c("agentic-automation", "Agentic automation with LLMs"),
    c("human-in-the-loop", "Guardrails & human-in-the-loop"))
AUTOMATION_GOVERNANCE = B("automation-governance", "Governance", "Core", "Keep automations secure, owned and maintainable.",
    c("automation-coe", "Centre of excellence & ownership"),
    c("secrets-management", "Secrets management"),
    c("change-management", "Change management"))

BRANCHES = []

# ---------- 1. Enterprise Applications (ERP/CRM) ----------
BRANCHES.append(dict(slug="enterprise-applications-erp-crm", name="Enterprise Applications (ERP/CRM)", prefix="erp",
  notes=[
    "Business processes come before any platform; ERP and CRM systems are models of how a company works.",
    "One platform is chosen early, with Salesforce and SAP recommended as the largest job markets.",
    "Configuration comes before code: most requirements should be met without custom development.",
    "Integration and data migration are full blocks, because enterprise projects succeed or fail on them.",
    "AI agents inside these platforms are included, as every major vendor now ships them."],
  stages=[
    ("Business Foundations", [
        B("enterprise-app-basics", "How Enterprise Systems Work", "Core", "What ERP and CRM systems do for a business.",
          c("erp-crm-concepts", "What ERP & CRM systems do"),
          c("core-business-processes", "Core processes (order-to-cash, procure-to-pay, lead-to-cash)"),
          c("master-data", "Master data")),
        PROCESS_ANALYSIS]),
    ("Platform", [
        B("enterprise-platform", "Platform", "Choice", "Specialise in one platform.",
          t("salesforce", "Salesforce", "Recommended"),
          t("sap-s4hana", "SAP S/4HANA", "Recommended"),
          t("dynamics-365", "Microsoft Dynamics 365", "Alternative"),
          t("servicenow", "ServiceNow", "Alternative"),
          t("oracle-netsuite", "Oracle Fusion / NetSuite", "Alternative"),
          t("odoo", "Odoo", "Optional")),
        B("platform-configuration", "Configuration & Administration", "Core", "Meet requirements without code first.",
          c("configuration-vs-customization", "Configuration vs customisation"),
          c("objects-fields-relationships", "Objects, fields & relationships"),
          c("workflows-approvals", "Workflows & approvals"),
          c("roles-profiles-sharing", "Roles, profiles & sharing"),
          c("enterprise-reports-dashboards", "Reports & dashboards")),
        CP("erp-beginner-projects", "Beginner Project Ideas",
           "In a free developer org or trial, configure a simple sales process: objects, a workflow, an approval and a dashboard.")]),
    ("Development & Integration", [
        B("platform-development", "Platform Development", "Core", "Extend the platform with code when configuration is not enough.",
          t("apex-lwc", "Apex & Lightning Web Components (Salesforce)", "Alternative"),
          t("abap", "ABAP (SAP)", "Alternative"),
          L("javascript", "JavaScript", "Optional")),
        B("enterprise-integration", "Integration", "Core", "Connect the platform to everything else.",
          c("rest", "REST"),
          c("webhooks", "Webhooks"),
          c("middleware-ipaas", "Middleware & iPaaS (MuleSoft, SAP Integration Suite)")),
        B("data-migration-enterprise", "Data Migration", "Core", "Move data in without breaking anything.",
          c("data-migration-cleansing", "Data migration & cleansing"),
          c("sql", "SQL")),
        CP("erp-intermediate-projects", "Intermediate Project Ideas",
           "Build a custom app on your platform with code, an integration to an external API and a data import with validation.")]),
    ("Delivery & AI", [
        B("enterprise-delivery", "Release & Delivery", "Core", "Ship changes safely on a shared platform.",
          c("sandboxes-release-management", "Sandboxes & release management"),
          c("environments", "Staging & production environments"),
          c("user-training-adoption", "User training & adoption")),
        B("enterprise-ai", "AI in Enterprise Apps", "Core", "Use the AI built into enterprise platforms.",
          c("enterprise-ai-agents", "AI agents in enterprise apps (Agentforce, Joule, Copilot)"),
          c("human-in-the-loop", "Guardrails & human-in-the-loop")),
        CP("erp-advanced-projects", "Advanced Project Ideas",
           "Run a mini implementation: requirements, configuration, one integration, data migration, testing and user training.")]),
  ]))

# ---------- 2. RPA ----------
BRANCHES.append(dict(slug="robotic-process-automation-rpa", name="Robotic Process Automation (RPA)", prefix="rpa",
  notes=[
    "Process analysis comes first: automating a bad process just makes mistakes faster.",
    "One RPA platform is chosen early, with UiPath recommended for its free community edition and job market.",
    "Exception handling and orchestration are core, because bots fail when the applications they drive change.",
    "AI (document understanding, agents) is now part of most automation work, so it is core, not optional.",
    "Process analysis, workflow automation and governance are shared with Low-Code."],
  stages=[
    ("Foundations", [PROCESS_ANALYSIS, SPREADSHEETS]),
    ("Building Bots", [
        B("rpa-platform", "RPA Platform", "Choice", "One platform to build bots in.",
          t("uipath", "UiPath", "Recommended"),
          t("power-automate", "Power Automate", "Alternative"),
          t("automation-anywhere", "Automation Anywhere", "Alternative")),
        B("bot-development", "Bot Development", "Core", "Automate work in desktop and web apps.",
          c("ui-automation-selectors", "UI automation & selectors"),
          c("excel-email-pdf-automation", "Excel, email & PDF automation"),
          c("rpa-variables-logic", "Variables, logic & data tables"),
          c("rpa-exception-handling", "Exception handling & retries")),
        CP("rpa-beginner-projects", "Beginner Project Ideas",
           "Build a bot that reads invoices from email, extracts totals into Excel and sends a daily summary.")]),
    ("Scaling Automation", [
        B("rpa-orchestration", "Orchestration", "Core", "Run many bots reliably.",
          c("attended-unattended", "Attended vs unattended bots"),
          c("orchestrators-queues", "Orchestrators & work queues"),
          c("bot-monitoring", "Monitoring & logging")),
        WORKFLOW_AUTOMATION, AI_AUTOMATION,
        CP("rpa-intermediate-projects", "Intermediate Project Ideas",
           "Build an unattended bot with a work queue, retries and alerting, plus an AI step that reads scanned documents.")]),
    ("Running an Automation Programme", [
        AUTOMATION_GOVERNANCE,
        B("rpa-scripting", "Scripting for Automation", "Optional", "Code for the cases visual tools cannot handle.",
          t("python", "Python"),
          t("powershell", "PowerShell")),
        CP("rpa-advanced-projects", "Advanced Project Ideas",
           "Run an automation project for a real team: process analysis, business case, bot, handover and measured hours saved.")]),
  ]))

# ---------- 3. Low-Code / No-Code ----------
BRANCHES.append(dict(slug="low-code-no-code-development", name="Low-Code / No-Code Development", prefix="lowcode",
  notes=[
    "Understanding what low-code is good and bad at comes first, so the right tool is picked for each problem.",
    "Data modelling comes before building screens: every app is a front end on data.",
    "Spreadsheets and SQL are shared with the Data shelf, since most low-code apps start from a spreadsheet.",
    "AI app builders are included because they are changing what 'no-code' means.",
    "Governance and knowing when to move to code close the path."],
  stages=[
    ("Foundations", [
        B("lowcode-basics", "Low-Code Fundamentals", "Core", "What visual development platforms are.",
          c("lowcode-vs-code", "Low-code vs no-code vs code"),
          c("app-data-modeling", "Data modelling for apps")),
        SPREADSHEETS, PROCESS_ANALYSIS]),
    ("Building Apps", [
        B("lowcode-platform", "Platform", "Choice", "One platform to build with.",
          t("power-apps", "Power Apps", "Recommended"),
          t("bubble", "Bubble", "Alternative"),
          t("retool", "Retool", "Alternative"),
          t("appsheet", "AppSheet", "Alternative"),
          t("flutterflow", "FlutterFlow", "Optional"),
          t("webflow", "Webflow", "Alternative")),
        B("lowcode-app-building", "Building Apps", "Core", "Screens, logic and data.",
          c("ui-builders", "Drag-and-drop UI builders"),
          c("formulas-app-logic", "Formulas & app logic"),
          c("lowcode-data-sources", "Connecting data sources (sheets, databases, APIs)"),
          c("lowcode-auth-roles", "App users, roles & access")),
        CP("lowcode-beginner-projects", "Beginner Project Ideas",
           "Turn a team spreadsheet (e.g. leave requests or inventory) into an app with forms, roles and an approval step.")]),
    ("Automate & Extend", [
        WORKFLOW_AUTOMATION, SQL_ANALYSIS,
        B("ai-app-builders", "AI App Builders", "Core", "Build software by describing it.",
          c("ai-app-builder-tools", "AI app builders (Lovable, Bolt, v0)"),
          c("ai-workflow-steps", "Adding AI steps to workflows"),
          c("reviewing-ai-code", "Reviewing & testing AI-written code")),
        CP("lowcode-intermediate-projects", "Intermediate Project Ideas",
           "Build a customer-facing app with a database, user accounts and an automated workflow that sends notifications.")]),
    ("Going to Production", [
        AUTOMATION_GOVERNANCE,
        B("lowcode-limits", "Limits & Next Steps", "Core", "Know when an app has outgrown its platform.",
          c("lowcode-scaling-limits", "Performance, cost & lock-in limits"),
          c("when-to-move-to-code", "When to move to code"),
          L("version-control", "Version Control", "Optional")),
        CP("lowcode-advanced-projects", "Advanced Project Ideas",
           "Deliver an internal tool used by a real team, with documentation, access control and an owner after you.")]),
  ]))

SHELF = dict(number=13, dir="13-enterprise-and-automation", name="Enterprise & Automation", branches=BRANCHES)

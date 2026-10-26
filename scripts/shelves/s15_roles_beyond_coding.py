"""Shelf 15: Roles Beyond Coding.

Boundaries:
- Engineering Management = leading engineering teams: people, delivery and technical direction.
- Technical Product Management = deciding what to build and why, for technical products.
- Developer Relations = helping developers succeed with a product, through content and community.
- Technical Writing = documentation that developers and users can rely on.

Communication, agile delivery and AI-adoption items are shared, so people moving between these
roles (or from engineering into them) keep their progress.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import CLI, VCS, VCS_HOST
from shelves.s04_data import SQL_ANALYSIS

# ---------- shared blocks ----------
COMMUNICATION = B("professional-communication", "Communication", "Core", "Explain clearly to people with different backgrounds.",
    c("writing-clearly", "Writing clearly & concisely"),
    c("stakeholder-communication", "Stakeholder communication"),
    c("presenting-results", "Presenting results to non-technical audiences"),
    c("meeting-facilitation", "Facilitating meetings"))
AGILE_DELIVERY = B("agile-delivery", "Agile Delivery", "Core", "How software teams plan and ship work.",
    c("agile-scrum", "Agile & Scrum"),
    c("planning-estimation", "Planning & estimation"),
    t("jira", "Jira", "Recommended"),
    t("linear-asana", "Linear / Asana", "Alternative"))
GOALS_METRICS = B("goals-metrics", "Goals & Metrics", "Core", "Set direction and know whether you got there.",
    c("okrs", "OKRs & goal setting"),
    c("kpis-metrics", "KPIs & business metrics"))
AI_ADOPTION = B("ai-in-teams", "AI in Teams", "Core", "Help a team adopt AI tools well.",
    c("how-llms-work", "How LLMs work"),
    c("ai-adoption-teams", "Adopting AI tools in a team"),
    c("ai-policy-guidelines", "AI usage policies & guidelines"))

BRANCHES = []

# ---------- 1. Engineering Management ----------
BRANCHES.append(dict(slug="engineering-management", name="Engineering Management", prefix="em",
  notes=[
    "The path starts with the move from individual contributor to manager, since it is a change of job, not a promotion.",
    "One-on-ones and feedback come first: they are the manager's most frequent and most important tools.",
    "People management comes before delivery, because teams deliver through people.",
    "Technical leadership is linked from Software Architecture; managers still need to judge technical decisions.",
    "AI adoption is core now, as managers decide how their teams use AI tools."],
  stages=[
    ("Becoming a Manager", [
        B("em-foundations", "Becoming a Manager", "Core", "What changes when you start managing people.",
          c("ic-to-manager", "From individual contributor to manager"),
          c("one-on-ones", "One-on-ones"),
          c("giving-feedback", "Giving & receiving feedback"),
          c("delegation", "Delegation")),
        COMMUNICATION]),
    ("Managing People", [
        B("people-management", "People Management", "Core", "Hire, grow and support engineers.",
          c("hiring-interviewing", "Hiring & interviewing"),
          c("onboarding", "Onboarding"),
          c("performance-reviews", "Performance reviews & growth plans"),
          c("career-ladders", "Career ladders"),
          c("difficult-conversations", "Difficult conversations")),
        B("team-health", "Team Health", "Core", "Build a team people want to stay in.",
          c("psychological-safety", "Psychological safety"),
          c("burnout-wellbeing", "Burnout & wellbeing"),
          c("inclusive-teams", "Inclusive teams")),
        CP("em-beginner-projects", "Beginner Project Ideas",
           "Write your one-on-one template, a 30-60-90 day onboarding plan and a feedback example using a clear model (e.g. SBI).")]),
    ("Delivery & Technical Leadership", [
        AGILE_DELIVERY,
        B("engineering-delivery", "Engineering Delivery", "Core", "Help the team ship reliably.",
          c("dora-metrics", "DORA metrics"),
          c("technical-debt", "Managing technical debt"),
          c("blameless-postmortems", "Blameless postmortems"),
          c("cross-team-dependencies", "Cross-team dependencies")),
        B("em-technical-link", "Technical Leadership", "Core", "Taught in full in the Software Architecture branch.",
          L("architecture-documentation", "Documenting Architecture"),
          c("architecture-reviews", "Running architecture reviews")),
        CP("em-intermediate-projects", "Intermediate Project Ideas",
           "Run a quarter's planning for a (real or simulated) team: goals, estimates, risks and a delivery report afterwards.")]),
    ("Organisation & Strategy", [
        GOALS_METRICS,
        B("org-strategy", "Organisation & Budget", "Core", "Manage at the organisation level.",
          c("headcount-budget", "Headcount & budgets"),
          c("team-topologies", "Team structures (Team Topologies)"),
          c("managing-managers", "Managing managers", "Optional")),
        AI_ADOPTION,
        CP("em-advanced-projects", "Advanced Project Ideas",
           "Write an engineering strategy for a team of 10-20: structure, hiring plan, technical priorities and success metrics.")]),
  ]))

# ---------- 2. Technical Product Management ----------
BRANCHES.append(dict(slug="technical-product-management", name="Technical Product Management", prefix="pm",
  notes=[
    "The path starts with what a PM is responsible for, since the role is easy to confuse with project management.",
    "Discovery comes before delivery: building the right thing matters more than building it fast.",
    "Technical depth (APIs, system design, SQL) is a full stage, because technical PMs are trusted only if they understand trade-offs.",
    "Analytics is shared with the Data shelf so PMs can answer their own questions.",
    "AI products get their own block, as evaluation and failure modes change how products are specified."],
  stages=[
    ("Foundations", [
        B("pm-foundations", "What Product Managers Do", "Core", "The product manager's role and responsibilities.",
          c("pm-role", "The product manager role"),
          c("product-lifecycle", "Product lifecycle")),
        COMMUNICATION]),
    ("Discovery", [
        B("product-discovery", "Product Discovery", "Core", "Find problems worth solving.",
          c("user-interviews", "User interviews"),
          c("jobs-to-be-done", "Jobs to be done"),
          c("problem-framing", "Problem framing"),
          c("market-competitor-research", "Market & competitor research")),
        B("product-strategy", "Product Strategy", "Core", "Decide where the product is going.",
          c("product-strategy-basics", "Product strategy basics"),
          c("vision-roadmaps", "Vision & roadmaps"),
          c("prioritization-frameworks", "Prioritisation frameworks (RICE, MoSCoW)")),
        CP("pm-beginner-projects", "Beginner Project Ideas",
           "Pick a product you use, interview five users and write a product brief with a prioritised list of opportunities.")]),
    ("Delivery", [
        B("product-specs", "Specs & Requirements", "Core", "Describe what to build clearly enough to build it.",
          c("prds-user-stories", "PRDs & user stories"),
          c("acceptance-criteria", "Acceptance criteria")),
        AGILE_DELIVERY,
        B("launches", "Launches & Go-to-Market", "Core", "Get what you built into users' hands.",
          c("go-to-market", "Go-to-market & launches"),
          c("pricing", "Pricing & packaging", "Optional"))]),
    ("Technical Depth", [
        B("pm-technical-depth", "Technical Depth for PMs", "Core", "Understand how the product is built.",
          c("rest", "REST"),
          c("system-design-basics", "System design basics"),
          c("technical-debt", "Managing technical debt")),
        SQL_ANALYSIS,
        B("product-analytics", "Product Analytics", "Core", "Measure what users do and what changed.",
          c("ab-testing", "A/B testing"),
          c("cohort-funnel-analysis", "Cohort & funnel analysis"),
          t("product-analytics-tools", "Analytics tools (Mixpanel, Amplitude, PostHog)")),
        GOALS_METRICS,
        CP("pm-intermediate-projects", "Intermediate Project Ideas",
           "Write a PRD for a technical feature (e.g. a public API), with success metrics you can query yourself in SQL.")]),
    ("AI Products", [
        B("ai-product-management", "Managing AI Products", "Core", "Specify, evaluate and ship products built on AI.",
          c("how-llms-work", "How LLMs work"),
          c("eval-datasets", "Eval datasets & benchmarks"),
          c("designing-ai-experiences", "Designing AI experiences (uncertainty, feedback, undo)"),
          c("ai-product-risks", "AI product risks & failure modes")),
        CP("pm-advanced-projects", "Advanced Project Ideas",
           "Take an AI feature from idea to launch plan: discovery, PRD with an evaluation set, success metrics and a rollout plan.")]),
  ]))

# ---------- 3. Developer Relations ----------
BRANCHES.append(dict(slug="developer-relations", name="Developer Relations", prefix="devrel",
  notes=[
    "Technical credibility comes first: developer advocates must build with the product they talk about.",
    "Content and speaking come next, as they are the most visible parts of the job.",
    "Community is a full stage, since lasting adoption comes from developers helping each other.",
    "Product feedback and metrics close the path, because DevRel has to show its value to the company.",
    "Docs-as-code is shared with Technical Writing; many DevRel teams own documentation."],
  stages=[
    ("Technical Credibility", [
        B("devrel-foundations", "What DevRel Is", "Core", "The goals and pillars of developer relations.",
          c("devrel-pillars", "DevRel pillars (community, content, product)"),
          c("developer-journey", "Developer journey & personas")),
        CLI, VCS, VCS_HOST,
        B("demo-building", "Building Demos & Samples", "Core", "Show the product working in real code.",
          c("demo-apps", "Building demo apps & sample code"),
          L("ai-assisted-coding", "AI-Assisted Coding"))]),
    ("Content & Speaking", [
        B("developer-content", "Developer Content", "Core", "Teach developers through writing and video.",
          c("technical-blogging", "Technical blogging"),
          c("video-livestreams", "Video & livestreams"),
          c("tutorials-howtos", "Tutorials & how-to guides")),
        B("public-speaking", "Public Speaking", "Core", "Give talks and workshops developers remember.",
          c("conference-talks", "Conference talks"),
          c("workshops", "Running workshops"),
          c("live-coding", "Live coding")),
        CP("devrel-beginner-projects", "Beginner Project Ideas",
           "Build a demo app with an open-source tool, write a tutorial about it and give a short talk at a local meetup.")]),
    ("Community", [
        B("community-building", "Community Building", "Core", "Grow a community developers want to be part of.",
          c("community-platforms", "Community platforms (Discord, forums, GitHub)"),
          c("events-meetups", "Events & meetups"),
          c("open-source-community", "Open-source community management"),
          c("code-of-conduct", "Codes of conduct & moderation")),
        B("docs-as-code-link", "Documentation", "Core", "Taught in full in the Technical Writing branch.",
          L("docs-as-code", "Docs as Code"))]),
    ("Impact", [
        B("devrel-impact", "Feedback & Metrics", "Core", "Show DevRel's value and improve the product.",
          c("product-feedback-loops", "Product feedback loops"),
          c("devrel-metrics", "Measuring DevRel")),
        CP("devrel-advanced-projects", "Advanced Project Ideas",
           "Run a developer programme for a quarter (real or open source): content plan, events, community growth and a metrics report.")]),
  ]))

# ---------- 4. Technical Writing ----------
BRANCHES.append(dict(slug="technical-writing", name="Technical Writing", prefix="tw",
  notes=[
    "Clear writing and audience analysis come first; every other technical writing skill depends on them.",
    "Documentation types (tutorials, how-tos, reference, explanation) come before tools, so content fits what readers need.",
    "Docs-as-code is core, because most software documentation now lives in Git next to the code.",
    "API documentation gets its own block, as it is the most in-demand technical writing skill.",
    "Writing for AI agents is included, since docs are now read by LLMs as well as people."],
  stages=[
    ("Writing Foundations", [
        B("tw-foundations", "Technical Writing Foundations", "Core", "Write so readers can act on it.",
          c("writing-clearly", "Writing clearly & concisely"),
          c("audience-analysis", "Audience analysis"),
          c("style-guides", "Style guides (Google, Microsoft)")),
        B("documentation-types", "Types of Documentation", "Core", "Match the document to the reader's need.",
          c("diataxis", "Diátaxis framework"),
          c("tutorials-howtos", "Tutorials & how-to guides"),
          c("reference-docs", "Reference documentation"),
          c("conceptual-docs", "Conceptual documentation"),
          c("release-notes", "Release notes & changelogs")),
        CP("tw-beginner-projects", "Beginner Project Ideas",
           "Rewrite the README and getting-started guide of a small open-source project and get your changes merged.")]),
    ("Docs as Code", [
        CLI, VCS, VCS_HOST,
        B("docs-as-code", "Docs as Code", "Core", "Write, review and publish docs like software.",
          t("markdown", "Markdown"),
          c("docs-site-generators", "Docs site generators (Docusaurus, MkDocs)"),
          c("docs-ci", "Docs CI (linting, link checks)"),
          t("vale", "Vale"),
          c("pull-requests", "Pull requests & code review"))]),
    ("Developer Documentation", [
        B("api-documentation", "API Documentation", "Core", "Document APIs developers can use without help.",
          c("rest", "REST"),
          c("openapi", "OpenAPI documentation"),
          c("api-reference-writing", "Writing API references"),
          c("code-samples", "Code samples that work")),
        B("docs-information-design", "Structure & Visuals", "Core", "Make docs easy to navigate and understand.",
          c("ia-principles", "Information architecture"),
          c("diagrams-screenshots", "Diagrams & screenshots"),
          t("diagrams-as-code", "Diagrams as code (Mermaid, PlantUML, Structurizr)")),
        CP("tw-intermediate-projects", "Intermediate Project Ideas",
           "Write a complete docs site for a public API: quickstart, tutorials, OpenAPI reference and working code samples.")]),
    ("Working in Teams", [
        B("tw-collaboration", "Working with Engineers", "Core", "Get accurate information and keep docs current.",
          c("sme-interviews", "Interviewing subject-matter experts"),
          c("docs-maintenance", "Keeping docs up to date"),
          c("docs-metrics", "Docs metrics & reader feedback")),
        B("ai-and-docs", "AI and Documentation", "Core", "Write with AI, and write for AI.",
          c("ai-drafting-docs", "Using AI to draft & maintain docs"),
          c("docs-for-llms", "Writing docs for AI agents (llms.txt)"),
          c("verifying-ai-output", "Verifying AI-generated queries & numbers")),
        CP("tw-advanced-projects", "Advanced Project Ideas",
           "Own the documentation of an open-source project for three months: docs plan, contributions, CI checks and reader feedback.")]),
  ]))

SHELF = dict(number=15, dir="15-roles-beyond-coding", name="Roles Beyond Coding", branches=BRANCHES)

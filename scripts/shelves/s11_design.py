"""Shelf 11: Design.

Boundaries:
- UI Design = the visual interface: layout, type, colour, components and design systems.
- UX Design = the experience: research basics, information architecture, flows and interaction.
- UX Research = finding out what users need and do, with qualitative and quantitative methods.
- Product Design = end-to-end design of a product, combining UI and UX with product thinking.

UX foundations, visual foundations, Figma, accessibility and research basics are shared, so a
designer moving between these roles keeps progress.
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s04_data import STATS

# ---------- shared design blocks ----------
VISUAL_FOUNDATIONS = B("visual-design-foundations", "Visual Design Foundations", "Core", "The visual rules behind every good interface.",
    c("visual-hierarchy", "Visual hierarchy"),
    c("typography", "Typography"),
    c("color-theory", "Color theory"),
    c("layout-grids-spacing", "Layout, grids & spacing"),
    c("gestalt-principles", "Gestalt principles"))
UX_FOUNDATIONS = B("ux-foundations", "UX Foundations", "Core", "How people use products, and how design helps them.",
    c("ux-heuristics", "UX principles & Nielsen's heuristics"),
    c("design-thinking", "Design thinking"),
    c("user-centered-design", "User-centred design"),
    c("cognitive-psychology-ux", "Cognitive psychology for design"))
FIGMA = B("figma", "Figma", "Core", "The main tool for interface design and prototyping.",
    t("figma", "Figma"),
    c("figma-components-auto-layout", "Components, variants & auto layout"),
    c("figma-prototyping", "Prototyping in Figma"),
    c("figma-collaboration", "Collaboration & dev mode"))
ACCESSIBLE_DESIGN = B("accessible-design", "Accessible Design", "Core", "Design that works for everyone, including disabled users.",
    c("wcag", "WCAG guidelines"),
    c("color-contrast", "Color contrast"),
    c("dynamic-text", "Scalable text & touch targets"),
    c("inclusive-design", "Inclusive design"))
RESEARCH_BASICS = B("research-basics", "Research Basics for Designers", "Core", "Talk to users and test designs with them.",
    c("user-interviews", "User interviews"),
    c("usability-testing", "Usability testing"),
    c("personas-journeys", "Personas & journey maps"))
DESIGN_SYSTEMS = B("design-systems", "Design Systems", "Core", "Reusable components and rules that keep products consistent.",
    c("design-tokens", "Design tokens"),
    c("component-libraries-design", "Component libraries"),
    c("design-system-docs", "Documenting a design system"),
    t("material-design", "Material Design 3"),
    t("human-interface-guidelines", "Human Interface Guidelines"))
HANDOFF = B("design-handoff", "Working with Engineers", "Core", "Get designs built as intended.",
    c("dev-handoff", "Developer handoff & specs"),
    c("design-qa", "Design QA"),
    L("html", "HTML", "Optional"),
    L("css", "CSS", "Optional"))
MEASURING_UX = B("measuring-ux", "Measuring UX", "Core", "Show whether a design actually works.",
    c("ux-metrics", "UX metrics (task success, SUS)"),
    c("ab-testing", "A/B testing"),
    c("cohort-funnel-analysis", "Cohort & funnel analysis"))
AI_DESIGN = B("ai-and-design", "AI and Design", "Optional", "Design with AI tools, and design AI products.",
    c("ai-design-tools", "AI design tools"),
    c("designing-ai-experiences", "Designing AI experiences (uncertainty, feedback, undo)"),
    c("conversational-design", "Conversational & voice UI design"))

BRANCHES = []

# ---------- 1. UI Design ----------
BRANCHES.append(dict(slug="ui-design", name="UI Design", prefix="ui",
  notes=[
    "Visual foundations (hierarchy, type, colour, grids) come before any tool, because Figma only executes decisions.",
    "UI patterns and platform guidelines come next, so designs feel familiar on the web, Android and iOS.",
    "Accessibility is core and early: contrast and text size are visual decisions.",
    "Design systems follow component work, as they are the same components made consistent at scale.",
    "Handoff closes the path, because a UI is only finished once it is built."],
  stages=[
    ("Foundations", [VISUAL_FOUNDATIONS, UX_FOUNDATIONS, FIGMA]),
    ("Interface Design", [
        B("ui-patterns", "UI Patterns & Components", "Core", "The building blocks of interfaces and their states.",
          c("ui-components-states", "Common UI components & states"),
          c("forms-design", "Form design"),
          c("navigation-patterns", "Navigation patterns (tabs, stacks, drawers)"),
          c("responsive-design", "Responsive design & media queries"),
          c("iconography-imagery", "Iconography & imagery")),
        ACCESSIBLE_DESIGN,
        CP("ui-beginner-projects", "Beginner Project Ideas",
           "Redesign three screens of an app you use, with a clear visual hierarchy, and explain each decision.")]),
    ("Systems & Motion", [
        DESIGN_SYSTEMS,
        B("motion-design", "Motion Design", "Core", "Use movement to explain and delight.",
          c("motion-principles", "Motion principles"),
          c("micro-interactions", "Micro-interactions")),
        CP("ui-intermediate-projects", "Intermediate Project Ideas",
           "Build a small design system in Figma (tokens, 15 components with states) and design an app with it.")]),
    ("Delivery", [
        HANDOFF, AI_DESIGN,
        CP("ui-advanced-projects", "Advanced Project Ideas",
           "Design and hand off a complete feature with a developer, then run design QA on the built version.")]),
  ]))

# ---------- 2. UX Design ----------
BRANCHES.append(dict(slug="ux-design", name="UX Design", prefix="ux",
  notes=[
    "UX foundations and research basics come first: UX starts from understanding users, not from screens.",
    "Information architecture and user flows come before wireframes, because structure decides layout.",
    "Prototyping and testing go together, so every design is checked with real people.",
    "Measuring UX is core, since product teams expect design decisions backed by evidence.",
    "Visual design is shared with UI Design but lighter here; UX designers need to be competent, not specialists."],
  stages=[
    ("Foundations", [UX_FOUNDATIONS, RESEARCH_BASICS]),
    ("Structure & Interaction", [
        B("information-architecture", "Information Architecture", "Core", "Organise content so people can find it.",
          c("ia-principles", "Information architecture"),
          c("card-sorting-tree-testing", "Card sorting & tree testing"),
          c("user-flows", "User flows")),
        B("interaction-design", "Interaction Design", "Core", "Design how people and products behave together.",
          c("wireframing", "Wireframing"),
          c("interaction-patterns", "Interaction patterns"),
          c("micro-interactions", "Micro-interactions"),
          c("ux-writing", "UX writing & microcopy")),
        CP("ux-beginner-projects", "Beginner Project Ideas",
           "Run five user interviews about a real problem, then map the journey and sketch three possible solutions.")]),
    ("Prototype & Test", [
        FIGMA, VISUAL_FOUNDATIONS, ACCESSIBLE_DESIGN,
        CP("ux-intermediate-projects", "Intermediate Project Ideas",
           "Prototype one of your solutions in Figma, usability-test it with five people and iterate twice.")]),
    ("Working in Product Teams", [
        MEASURING_UX, HANDOFF,
        B("ux-collaboration", "Collaboration", "Core", "Design as part of a cross-functional team.",
          c("agile-scrum", "Agile & Scrum"),
          c("stakeholder-communication", "Stakeholder communication"),
          c("design-critique", "Design critique")),
        AI_DESIGN,
        CP("ux-advanced-projects", "Advanced Project Ideas",
           "Write a full case study: research, problem framing, flows, prototype, testing rounds and measured results.")]),
  ]))

# ---------- 3. UX Research ----------
BRANCHES.append(dict(slug="ux-research", name="UX Research", prefix="uxr",
  notes=[
    "Research foundations (planning, ethics, choosing methods) come before any method, so studies answer the right question.",
    "Qualitative methods come before quantitative ones; most product questions start with understanding why.",
    "Statistics is shared with the Data shelf, so survey and experiment results can be trusted.",
    "Synthesis and communication are full blocks, because research that does not change decisions has failed.",
    "Research operations close the path, for researchers supporting many teams."],
  stages=[
    ("Foundations", [
        UX_FOUNDATIONS,
        B("research-foundations", "Research Foundations", "Core", "Plan studies that answer real questions.",
          c("research-methods-overview", "Choosing research methods (qualitative vs quantitative)"),
          c("research-planning", "Research planning & questions"),
          c("research-ethics", "Research ethics & consent"))]),
    ("Qualitative Research", [
        B("qualitative-methods", "Qualitative Methods", "Core", "Understand behaviour and motivation in depth.",
          c("user-interviews", "User interviews"),
          c("usability-testing", "Usability testing"),
          c("contextual-inquiry", "Contextual inquiry & field studies"),
          c("diary-studies", "Diary studies")),
        B("synthesis", "Synthesis", "Core", "Turn raw notes into insights.",
          c("affinity-mapping", "Affinity mapping & thematic analysis"),
          c("personas-journeys", "Personas & journey maps"),
          c("insights-recommendations", "From insights to recommendations")),
        CP("uxr-beginner-projects", "Beginner Project Ideas",
           "Plan and run an interview study with six participants, synthesise the findings and present three insights.")]),
    ("Quantitative Research", [
        STATS,
        B("quantitative-methods", "Quantitative Methods", "Core", "Measure behaviour and attitudes at scale.",
          c("survey-design", "Survey design"),
          c("ux-metrics", "UX metrics (task success, SUS)"),
          c("ab-testing", "A/B testing"),
          c("product-analytics-research", "Using product analytics in research")),
        CP("uxr-intermediate-projects", "Intermediate Project Ideas",
           "Run a mixed-methods study: a survey to size a problem and interviews to explain it, in one combined report.")]),
    ("Impact & Operations", [
        B("communicating-research", "Communicating Research", "Core", "Make findings change decisions.",
          c("research-reports", "Research reports & presentations"),
          c("stakeholder-communication", "Stakeholder communication")),
        B("research-ops", "Research Operations", "Core", "Make research efficient across a company.",
          c("participant-recruitment", "Participant recruitment"),
          c("research-repositories", "Research repositories"),
          t("research-tools", "Research tools (Dovetail, Maze, UserTesting)")),
        B("ai-in-research", "AI in Research", "Optional", "Use AI to speed up research, without losing rigour.",
          c("ai-research-synthesis", "AI-assisted synthesis & its limits"),
          c("verifying-ai-output", "Verifying AI-generated queries & numbers")),
        CP("uxr-advanced-projects", "Advanced Project Ideas",
           "Lead a research programme for a product area over a quarter: plan, studies, repository and decisions it changed.")]),
  ]))

# ---------- 4. Product Design ----------
BRANCHES.append(dict(slug="product-design", name="Product Design", prefix="pd",
  notes=[
    "Product design combines UI and UX; their foundation blocks are shared, so either branch carries over.",
    "Product thinking comes early, because product designers are expected to shape what gets built, not just how it looks.",
    "Research basics, design systems and measurement are shared blocks with the other design branches.",
    "The path ends with leading design work across a team, which is where product design careers go."],
  stages=[
    ("Foundations", [UX_FOUNDATIONS, VISUAL_FOUNDATIONS, FIGMA]),
    ("Product Thinking", [
        B("product-thinking", "Product Thinking", "Core", "Decide which problems are worth solving.",
          c("problem-framing", "Problem framing"),
          c("product-strategy-basics", "Product strategy basics"),
          c("prioritization-frameworks", "Prioritisation frameworks (RICE, MoSCoW)"),
          c("kpis-metrics", "KPIs & business metrics")),
        RESEARCH_BASICS,
        CP("pd-beginner-projects", "Beginner Project Ideas",
           "Pick a real product problem, research it with users and write a one-page problem brief with success metrics.")]),
    ("Designing the Product", [
        B("end-to-end-design", "End-to-End Design", "Core", "Take a feature from idea to a tested design.",
          c("user-flows", "User flows"),
          c("wireframing", "Wireframing"),
          c("ui-components-states", "Common UI components & states"),
          c("ux-writing", "UX writing & microcopy")),
        DESIGN_SYSTEMS, ACCESSIBLE_DESIGN,
        CP("pd-intermediate-projects", "Intermediate Project Ideas",
           "Design a complete feature end to end, from research to a tested high-fidelity prototype built on a design system.")]),
    ("Shipping & Leading", [
        HANDOFF, MEASURING_UX,
        B("design-leadership", "Leading Design Work", "Core", "Lead design across a product team.",
          c("design-critique", "Design critique"),
          c("stakeholder-communication", "Stakeholder communication"),
          c("design-portfolio", "Portfolio & case studies")),
        AI_DESIGN,
        CP("pd-advanced-projects", "Advanced Project Ideas",
           "Write a portfolio case study of a shipped feature, showing the problem, decisions, trade-offs and measured outcome.")]),
  ]))

SHELF = dict(number=11, dir="11-design", name="Design", branches=BRANCHES)

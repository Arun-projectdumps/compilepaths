# Cloud Architecture Roadmap

*Shelf 6: DevOps, Cloud & Infrastructure · branch `cloud-architecture` · prefix `carch`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Cloud architecture builds on cloud engineering and on software architecture; both are reused as shared or linked blocks.
- Well-Architected thinking comes first, because every cloud design is a trade-off between its pillars.
- Organisation-level design (landing zones, accounts, networking hubs) has its own stage: it is what separates architects from engineers.
- Migration and multi-cloud come after the core patterns, since they apply those patterns under constraints.
- Communicating designs reuses Shelf 3's documentation block (C4, ADRs, design docs).

---

## Stage 1: Foundations

### Parent Block: Cloud Fundamentals
- **Block ID:** `block-cloud-fundamentals`
- **Type:** Core
- **Description:** How cloud providers work and what they give you.
- **Shared with:** devops, sre, cloud, sysadmin, finops, cloudsec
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
- **Shared with:** devops, sre, cloud, cloudsec
- **Sub-blocks:**
  - `AWS` | **Sub-block ID:** `tool-aws` | **Status:** Recommended | **Shared with:** 6 other branches
  - `Azure` | **Sub-block ID:** `tool-azure` | **Status:** Alternative | **Shared with:** 6 other branches
  - `Google Cloud` | **Sub-block ID:** `tool-gcp` | **Status:** Alternative | **Shared with:** 6 other branches

### Parent Block: Networking for Operations
- **Block ID:** `block-networking-for-ops`
- **Type:** Core
- **Description:** The networking you need to run and debug services.
- **Shared with:** devops, sre, cloud, sysadmin, pentest, soc, dfir, malware, cloudsec, netsec, cti, ot
- **Sub-blocks:**
  - `OSI & TCP/IP models` | **Sub-block ID:** `concept-osi-tcpip-models` | **Status:** Required | **Shared with:** 15 other branches
  - `IP addressing, subnets & routing` | **Sub-block ID:** `concept-ip-addressing-routing` | **Status:** Required | **Shared with:** 15 other branches
  - `Running DNS (records, TTLs, resolution)` | **Sub-block ID:** `concept-dns-operations` | **Status:** Required | **Shared with:** 12 other branches
  - `Load balancers & reverse proxies` | **Sub-block ID:** `concept-load-balancers` | **Status:** Required | **Shared with:** 12 other branches
  - `Firewalls & security groups` | **Sub-block ID:** `concept-firewalls-security-groups` | **Status:** Required | **Shared with:** 13 other branches
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `VPNs & virtual private clouds` | **Sub-block ID:** `concept-vpn-vpc` | **Status:** Required | **Shared with:** 13 other branches
  - `Network troubleshooting (ping, dig, curl, traceroute)` | **Sub-block ID:** `concept-network-troubleshooting` | **Status:** Required | **Shared with:** 13 other branches

### Parent Block: Software Architecture
- **Block ID:** `block-carch-architecture-link`
- **Type:** Core
- **Description:** Taught in full in the Software Architecture branch.
- **Sub-blocks:**
  - `Architecture Styles` | **Sub-block ID:** `block-architecture-styles` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `Distributed Architecture` | **Sub-block ID:** `block-distributed-architecture` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `System Design` | **Sub-block ID:** `block-system-design` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

---

## Stage 2: Designing Cloud Systems

### Parent Block: Well-Architected Design
- **Block ID:** `block-well-architected`
- **Type:** Core
- **Description:** Judge designs against the pillars every provider uses.
- **Sub-blocks:**
  - `Well-Architected frameworks` | **Sub-block ID:** `concept-well-architected-framework` | **Status:** Required | **Shared with:** 1 other branch
  - `High availability design` | **Sub-block ID:** `concept-high-availability-design` | **Status:** Required
  - `Multi-region & disaster recovery` | **Sub-block ID:** `concept-multi-region` | **Status:** Required | **Shared with:** 2 other branches
  - `Performance efficiency` | **Sub-block ID:** `concept-performance-efficiency` | **Status:** Required
  - `Sustainability` | **Sub-block ID:** `concept-sustainability-cloud` | **Status:** Optional

### Parent Block: Cloud Design Patterns
- **Block ID:** `block-cloud-design-patterns`
- **Type:** Core
- **Description:** Reusable answers to common cloud problems.
- **Sub-blocks:**
  - `Serverless functions` | **Sub-block ID:** `concept-serverless` | **Status:** Required | **Shared with:** 3 other branches
  - `Event-driven design` | **Sub-block ID:** `concept-event-driven` | **Status:** Required | **Shared with:** 3 other branches
  - `CQRS & event sourcing` | **Sub-block ID:** `concept-cqrs-event-sourcing` | **Status:** Required | **Shared with:** 1 other branch
  - `Caching patterns at the edge and in the data tier` | **Sub-block ID:** `concept-caching-patterns-cloud` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-carch-beginner-projects`
- **Type:** Checkpoint
- **Description:** Design a highly available web platform on paper, scored against each Well-Architected pillar, with costs estimated.

---

## Stage 3: Enterprise Cloud

### Parent Block: Landing Zones & Organisation Design
- **Block ID:** `block-cloud-foundations-org`
- **Type:** Core
- **Description:** Set up a cloud estate that many teams can share safely.
- **Sub-blocks:**
  - `Landing zones & account structure` | **Sub-block ID:** `concept-landing-zones` | **Status:** Required | **Shared with:** 1 other branch
  - `Hub-and-spoke networking` | **Sub-block ID:** `concept-hub-spoke-networking` | **Status:** Required
  - `Identity federation & SSO` | **Sub-block ID:** `concept-identity-federation` | **Status:** Required | **Shared with:** 1 other branch
  - `Guardrails & governance` | **Sub-block ID:** `concept-guardrails-governance` | **Status:** Required

### Parent Block: Security Architecture
- **Block ID:** `block-security-architecture-cloud`
- **Type:** Core
- **Description:** Design security in, from identity to data.
- **Sub-blocks:**
  - `Zero trust architecture` | **Sub-block ID:** `concept-zero-trust` | **Status:** Required | **Shared with:** 2 other branches
  - `Encryption at rest & in transit` | **Sub-block ID:** `concept-encryption-at-rest` | **Status:** Required | **Shared with:** 3 other branches
  - `Security by design` | **Sub-block ID:** `concept-security-by-design` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Designing for Cost
- **Block ID:** `block-cost-architecture`
- **Type:** Core
- **Description:** Make cost a design input, not a surprise.
- **Sub-blocks:**
  - `Pricing models (on-demand, reserved, spot)` | **Sub-block ID:** `concept-cloud-pricing-models` | **Status:** Required | **Shared with:** 2 other branches
  - `Unit economics` | **Sub-block ID:** `concept-unit-economics` | **Status:** Required | **Shared with:** 1 other branch
  - `Tagging & cost allocation` | **Sub-block ID:** `concept-tagging-allocation` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 4: Migration & Hybrid

### Parent Block: Migration & Multi-Cloud
- **Block ID:** `block-cloud-migration`
- **Type:** Core
- **Description:** Move existing systems and work across providers.
- **Sub-blocks:**
  - `Migration strategies (the 6 Rs)` | **Sub-block ID:** `concept-migration-strategies` | **Status:** Required
  - `Hybrid & multi-cloud` | **Sub-block ID:** `concept-hybrid-multi-cloud` | **Status:** Required
  - `Data migration at scale` | **Sub-block ID:** `concept-data-migration-cloud` | **Status:** Required
  - `Legacy modernization` | **Sub-block ID:** `concept-legacy-modernization` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-carch-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Write a migration plan for a real on-premises system: target architecture, landing zone, migration waves, risks and cost.

---

## Stage 5: Leading Designs

### Parent Block: Documenting & Leading
- **Block ID:** `block-carch-documentation-link`
- **Type:** Core
- **Description:** Taught in full in the Software Architecture branch.
- **Sub-blocks:**
  - `Documenting Architecture` | **Sub-block ID:** `block-architecture-documentation` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `Architectural Leadership` | **Sub-block ID:** `block-architect-leadership` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-carch-advanced-projects`
- **Type:** Checkpoint
- **Description:** Produce a reference architecture for a multi-team platform with C4 diagrams, ADRs, landing zone design and a cost model, and defend it in review.

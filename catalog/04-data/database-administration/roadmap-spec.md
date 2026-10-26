# Database Administration Roadmap

*Shelf 4: Data · branch `database-administration` · prefix `dba`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Operating system and server basics come first, because a database is a server process that lives on disks, memory and the network.
- SQL and database internals come before administration: you cannot tune or recover what you do not understand.
- Pick one engine and learn it deeply; PostgreSQL is recommended as free, popular and close to the SQL standard.
- Backup and recovery come before performance tuning, since losing data is worse than being slow.
- Cloud-managed databases and automation are core now; much DBA work is on RDS, Cloud SQL or Azure SQL, managed with code.

---

## Stage 1: Foundations

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, bioinfo, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Servers & Operating Systems
- **Block ID:** `block-dba-os-basics`
- **Type:** Core
- **Description:** The machine a database runs on.
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Processes & threads` | **Sub-block ID:** `concept-processes-threads` | **Status:** Required | **Shared with:** 3 other branches
  - `Memory & CPU basics` | **Sub-block ID:** `concept-memory-cpu` | **Status:** Required | **Shared with:** 2 other branches
  - `Disks, storage & I/O` | **Sub-block ID:** `concept-storage-io` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: SQL & Internals

### Parent Block: SQL for Data
- **Block ID:** `block-sql-for-analysis`
- **Type:** Core
- **Description:** Query, join and summarise data where it lives.
- **Shared with:** da, ds, de, ae, finops, lowcode, health, pm
- **Sub-blocks:**
  - `SQL` | **Sub-block ID:** `concept-sql` | **Status:** Required | **Shared with:** 14 other branches
  - `Filtering & sorting` | **Sub-block ID:** `concept-filtering-sorting` | **Status:** Required | **Shared with:** 8 other branches
  - `Joins` | **Sub-block ID:** `concept-joins` | **Status:** Required | **Shared with:** 8 other branches
  - `Aggregations & GROUP BY` | **Sub-block ID:** `concept-aggregations-group-by` | **Status:** Required | **Shared with:** 8 other branches
  - `Subqueries & CTEs` | **Sub-block ID:** `concept-subqueries-ctes` | **Status:** Required | **Shared with:** 8 other branches
  - `Window functions` | **Sub-block ID:** `concept-window-functions` | **Status:** Required | **Shared with:** 8 other branches
  - `Writing readable, reusable queries` | **Sub-block ID:** `concept-query-readability` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Database Internals
- **Block ID:** `block-database-internals`
- **Type:** Core
- **Description:** How a database stores, finds and protects data.
- **Sub-blocks:**
  - `B-trees & storage engines` | **Sub-block ID:** `concept-storage-engines` | **Status:** Required | **Shared with:** 1 other branch
  - `Indexes & query performance` | **Sub-block ID:** `concept-indexes` | **Status:** Required | **Shared with:** 4 other branches
  - `Transactions & ACID` | **Sub-block ID:** `concept-transactions-acid` | **Status:** Required | **Shared with:** 3 other branches
  - `Isolation levels & concurrency control` | **Sub-block ID:** `concept-isolation-levels` | **Status:** Required | **Shared with:** 1 other branch
  - `MVCC & locking` | **Sub-block ID:** `concept-mvcc-locking` | **Status:** Required
  - `Query planner & execution plans` | **Sub-block ID:** `concept-query-planner` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Database Engine
- **Block ID:** `block-dba-engine`
- **Type:** Choice
- **Description:** Specialise in one engine.
- **Sub-blocks:**
  - `PostgreSQL` | **Sub-block ID:** `tool-postgresql` | **Status:** Recommended | **Shared with:** 3 other branches
  - `MySQL` | **Sub-block ID:** `tool-mysql` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Microsoft SQL Server` | **Sub-block ID:** `tool-sql-server` | **Status:** Alternative
  - `Oracle Database` | **Sub-block ID:** `tool-oracle-database` | **Status:** Alternative
  - `MongoDB` | **Sub-block ID:** `tool-mongodb` | **Status:** Optional | **Shared with:** 2 other branches

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-dba-beginner-projects`
- **Type:** Checkpoint
- **Description:** Install your chosen database on a Linux VM, load a sample dataset, create users and roles, and explain three query plans.

---

## Stage 3: Core Administration

### Parent Block: Installation, Configuration & Access
- **Block ID:** `block-db-setup-access`
- **Type:** Core
- **Description:** Run a database safely for many users and apps.
- **Sub-blocks:**
  - `Installation & configuration` | **Sub-block ID:** `concept-db-installation-config` | **Status:** Required
  - `Users, roles & permissions` | **Sub-block ID:** `concept-users-roles-permissions` | **Status:** Required
  - `Connection pooling` | **Sub-block ID:** `concept-connection-pooling` | **Status:** Required
  - `Schema migrations` | **Sub-block ID:** `concept-migrations` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Backup & Recovery
- **Block ID:** `block-backup-recovery`
- **Type:** Core
- **Description:** Make sure no data is ever lost for good.
- **Sub-blocks:**
  - `Backup strategies (full, incremental, logical)` | **Sub-block ID:** `concept-backup-strategies` | **Status:** Required | **Shared with:** 1 other branch
  - `Point-in-time recovery` | **Sub-block ID:** `concept-point-in-time-recovery` | **Status:** Required
  - `Testing restores regularly` | **Sub-block ID:** `concept-restore-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Disaster recovery planning` | **Sub-block ID:** `concept-disaster-recovery` | **Status:** Required | **Shared with:** 2 other branches

### Parent Block: Replication & High Availability
- **Block ID:** `block-replication-ha`
- **Type:** Core
- **Description:** Keep the database up when a server fails.
- **Sub-blocks:**
  - `Replication & partitioning` | **Sub-block ID:** `concept-replication-partitioning` | **Status:** Required | **Shared with:** 2 other branches
  - `Read replicas` | **Sub-block ID:** `concept-read-replicas` | **Status:** Required
  - `Failover & high availability` | **Sub-block ID:** `concept-failover-ha` | **Status:** Required
  - `Sharding` | **Sub-block ID:** `concept-sharding` | **Status:** Required

---

## Stage 4: Performance & Security

### Parent Block: Performance Tuning
- **Block ID:** `block-db-performance-tuning`
- **Type:** Core
- **Description:** Find and fix what makes the database slow.
- **Sub-blocks:**
  - `Slow query analysis` | **Sub-block ID:** `concept-slow-query-analysis` | **Status:** Required
  - `Query planner & execution plans` | **Sub-block ID:** `concept-query-planner` | **Status:** Required | **Shared with:** 1 other branch
  - `Memory & configuration tuning` | **Sub-block ID:** `concept-db-configuration-tuning` | **Status:** Required
  - `Database monitoring & metrics` | **Sub-block ID:** `concept-db-monitoring` | **Status:** Required
  - `Prometheus & Grafana` | **Sub-block ID:** `tool-prometheus-grafana` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Database Security
- **Block ID:** `block-db-security`
- **Type:** Core
- **Description:** Protect data from leaks, attacks and mistakes.
- **Sub-blocks:**
  - `Users, roles & permissions` | **Sub-block ID:** `concept-users-roles-permissions` | **Status:** Required
  - `Encryption at rest & in transit` | **Sub-block ID:** `concept-encryption-at-rest` | **Status:** Required | **Shared with:** 3 other branches
  - `Auditing & compliance` | **Sub-block ID:** `concept-auditing-compliance` | **Status:** Required
  - `OWASP Top 10 (XSS, CSRF, injection)` | **Sub-block ID:** `concept-owasp-top-10` | **Status:** Required | **Shared with:** 7 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-dba-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Set up primary-replica replication with automated backups, then simulate a failure and recover to a point in time.

---

## Stage 5: Cloud & Automation

### Parent Block: Cloud & Managed Databases
- **Block ID:** `block-managed-databases`
- **Type:** Core
- **Description:** Run databases as a managed service, and automate the rest.
- **Sub-blocks:**
  - `Amazon RDS / Aurora` | **Sub-block ID:** `tool-aws-rds` | **Status:** Recommended
  - `Cloud SQL / Azure SQL` | **Sub-block ID:** `tool-cloud-sql-azure-sql` | **Status:** Alternative
  - `Zero-downtime migrations & upgrades` | **Sub-block ID:** `concept-zero-downtime-migrations` | **Status:** Required
  - `Terraform` | **Sub-block ID:** `tool-terraform` | **Status:** Required | **Shared with:** 8 other branches
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Optional | **Linked block** | **Shared with:** 16 other branches

### Parent Block: AI for Data Work
- **Block ID:** `block-ai-for-data-work`
- **Type:** Core
- **Description:** Use AI assistants for data tasks, and check what they produce.
- **Shared with:** da, ds, de, ae
- **Sub-blocks:**
  - `How LLMs work` | **Sub-block ID:** `concept-how-llms-work` | **Status:** Required | **Shared with:** 22 other branches
  - `AI assistants for SQL, code & analysis` | **Sub-block ID:** `concept-ai-assisted-analysis` | **Status:** Required | **Shared with:** 4 other branches
  - `Verifying AI-generated queries & numbers` | **Sub-block ID:** `concept-verifying-ai-output` | **Status:** Required | **Shared with:** 7 other branches
  - `Reviewing & testing AI-written code` | **Sub-block ID:** `concept-reviewing-ai-code` | **Status:** Required | **Shared with:** 18 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-dba-advanced-projects`
- **Type:** Checkpoint
- **Description:** Migrate a database to a managed cloud service with zero downtime, infrastructure as code, monitoring and a tested DR runbook.

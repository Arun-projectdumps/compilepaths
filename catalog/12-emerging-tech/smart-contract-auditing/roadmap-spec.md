# Smart Contract Auditing Roadmap

*Shelf 12: Emerging Tech · branch `smart-contract-auditing` · prefix `sca`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Auditing builds on blockchain development; the fundamentals, Solidity, tooling and DeFi blocks are shared.
- Vulnerability classes come before tools, so tools are used to confirm reasoning, not replace it.
- Invariant and fuzz testing are core, since they find the bugs manual review misses.
- Studying past incidents is a full block: most new bugs are variations of old ones.
- Public audit contests are the main way into the field, so they close the path.

---

## Stage 1: Foundations

### Parent Block: Blockchain Fundamentals
- **Block ID:** `block-blockchain-fundamentals`
- **Type:** Core
- **Description:** How blockchains reach agreement without a central party.
- **Shared with:** blockchain
- **Sub-blocks:**
  - `Distributed ledgers` | **Sub-block ID:** `concept-distributed-ledgers` | **Status:** Required | **Shared with:** 1 other branch
  - `Consensus (proof of work, proof of stake)` | **Sub-block ID:** `concept-consensus-mechanisms` | **Status:** Required | **Shared with:** 1 other branch
  - `Cryptography basics (hashing, symmetric, asymmetric)` | **Sub-block ID:** `concept-cryptography-basics` | **Status:** Required | **Shared with:** 11 other branches
  - `Wallets & keys` | **Sub-block ID:** `concept-wallets-keys` | **Status:** Required | **Shared with:** 1 other branch
  - `Transactions, blocks & gas` | **Sub-block ID:** `concept-transactions-gas` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Ethereum & the EVM
- **Block ID:** `block-ethereum-evm`
- **Type:** Core
- **Description:** The most widely used smart contract platform.
- **Shared with:** blockchain
- **Sub-blocks:**
  - `The Ethereum Virtual Machine` | **Sub-block ID:** `concept-evm` | **Status:** Required | **Shared with:** 1 other branch
  - `Accounts & state` | **Sub-block ID:** `concept-accounts-state` | **Status:** Required | **Shared with:** 1 other branch
  - `Layer 2 rollups` | **Sub-block ID:** `concept-l2-rollups` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Solidity
- **Block ID:** `block-solidity`
- **Type:** Core
- **Description:** The main language for EVM smart contracts.
- **Shared with:** blockchain
- **Sub-blocks:**
  - `Solidity` | **Sub-block ID:** `tool-solidity` | **Status:** Required | **Shared with:** 1 other branch
  - `Smart contract patterns` | **Sub-block ID:** `concept-contract-patterns` | **Status:** Required | **Shared with:** 1 other branch
  - `Token standards (ERC-20, ERC-721, ERC-1155)` | **Sub-block ID:** `concept-token-standards` | **Status:** Required | **Shared with:** 1 other branch
  - `Upgradeable contracts & proxies` | **Sub-block ID:** `concept-upgradeable-contracts` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Contract Development Tools
- **Block ID:** `block-contract-tooling`
- **Type:** Core
- **Description:** Write, test and deploy contracts.
- **Shared with:** blockchain
- **Sub-blocks:**
  - `Foundry` | **Sub-block ID:** `tool-foundry` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Hardhat` | **Sub-block ID:** `tool-hardhat` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Unit & fuzz testing contracts` | **Sub-block ID:** `concept-smart-contract-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Testnets & deployment` | **Sub-block ID:** `concept-testnets-deployment` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: DeFi
- **Block ID:** `block-defi`
- **Type:** Core
- **Description:** The financial building blocks built on smart contracts.
- **Shared with:** blockchain
- **Sub-blocks:**
  - `DeFi primitives (AMMs, lending)` | **Sub-block ID:** `concept-defi-primitives` | **Status:** Required | **Shared with:** 1 other branch
  - `Oracles` | **Sub-block ID:** `concept-oracles` | **Status:** Required | **Shared with:** 1 other branch
  - `Stablecoins` | **Sub-block ID:** `concept-stablecoins` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Finding Vulnerabilities

### Parent Block: Smart Contract Vulnerability Classes
- **Block ID:** `block-contract-vulnerabilities`
- **Type:** Core
- **Description:** The kinds of bugs auditors look for.
- **Sub-blocks:**
  - `Reentrancy` | **Sub-block ID:** `concept-reentrancy` | **Status:** Required | **Shared with:** 1 other branch
  - `Access control bugs` | **Sub-block ID:** `concept-access-control-bugs` | **Status:** Required | **Shared with:** 1 other branch
  - `Oracle & price manipulation risks` | **Sub-block ID:** `concept-oracle-price-manipulation` | **Status:** Required
  - `Integer & precision bugs` | **Sub-block ID:** `concept-integer-precision-bugs` | **Status:** Required
  - `Upgradeable contracts & proxies` | **Sub-block ID:** `concept-upgradeable-contracts` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Audit Tooling
- **Block ID:** `block-audit-tooling`
- **Type:** Core
- **Description:** Tools that support manual review.
- **Sub-blocks:**
  - `Slither` | **Sub-block ID:** `tool-slither` | **Status:** Required
  - `Fuzzing & invariant testing` | **Sub-block ID:** `concept-fuzzing-invariants` | **Status:** Required
  - `Formal verification` | **Sub-block ID:** `concept-formal-verification` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-sca-beginner-projects`
- **Type:** Checkpoint
- **Description:** Review deliberately vulnerable practice contracts (e.g. Damn Vulnerable DeFi) and write a finding for each issue.

---

## Stage 3: Professional Auditing

### Parent Block: The Audit Process
- **Block ID:** `block-audit-process`
- **Type:** Core
- **Description:** Run an audit from scoping to final report.
- **Sub-blocks:**
  - `Audit methodology` | **Sub-block ID:** `concept-audit-methodology` | **Status:** Required
  - `Audit reports & severity` | **Sub-block ID:** `concept-audit-reports` | **Status:** Required
  - `Studying past incidents` | **Sub-block ID:** `concept-incident-postmortems-web3` | **Status:** Required

### Parent Block: Audit Contests & Bounties
- **Block ID:** `block-audit-contests`
- **Type:** Core
- **Description:** Where auditors practise and get hired.
- **Sub-blocks:**
  - `Audit contest platforms (Code4rena, Sherlock, Cantina)` | **Sub-block ID:** `tool-audit-contest-platforms` | **Status:** Required
  - `Immunefi bug bounties` | **Sub-block ID:** `tool-immunefi` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-sca-advanced-projects`
- **Type:** Checkpoint
- **Description:** Take part in public audit contests and publish your accepted findings as a portfolio.

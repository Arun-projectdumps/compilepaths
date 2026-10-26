# Blockchain Development Roadmap

*Shelf 12: Emerging Tech · branch `blockchain-development` · prefix `blockchain`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Blockchain fundamentals and cryptography come first, so you understand what a smart contract can and cannot guarantee.
- Ethereum and Solidity are the main path, as the EVM has the most tools, jobs and learning material.
- Testing comes with the first contracts: deployed contracts are hard to change and bugs cost real money.
- The dApp front end links to Shelf 1's framework block, so web developers keep their progress.
- Security basics are core; the Smart Contract Auditing branch goes much deeper.

---

## Stage 1: Foundations

### Parent Block: Blockchain Fundamentals
- **Block ID:** `block-blockchain-fundamentals`
- **Type:** Core
- **Description:** How blockchains reach agreement without a central party.
- **Shared with:** sca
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
- **Shared with:** sca
- **Sub-blocks:**
  - `The Ethereum Virtual Machine` | **Sub-block ID:** `concept-evm` | **Status:** Required | **Shared with:** 1 other branch
  - `Accounts & state` | **Sub-block ID:** `concept-accounts-state` | **Status:** Required | **Shared with:** 1 other branch
  - `Layer 2 rollups` | **Sub-block ID:** `concept-l2-rollups` | **Status:** Required | **Shared with:** 1 other branch

---

## Stage 2: Smart Contracts

### Parent Block: Solidity
- **Block ID:** `block-solidity`
- **Type:** Core
- **Description:** The main language for EVM smart contracts.
- **Shared with:** sca
- **Sub-blocks:**
  - `Solidity` | **Sub-block ID:** `tool-solidity` | **Status:** Required | **Shared with:** 1 other branch
  - `Smart contract patterns` | **Sub-block ID:** `concept-contract-patterns` | **Status:** Required | **Shared with:** 1 other branch
  - `Token standards (ERC-20, ERC-721, ERC-1155)` | **Sub-block ID:** `concept-token-standards` | **Status:** Required | **Shared with:** 1 other branch
  - `Upgradeable contracts & proxies` | **Sub-block ID:** `concept-upgradeable-contracts` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Contract Development Tools
- **Block ID:** `block-contract-tooling`
- **Type:** Core
- **Description:** Write, test and deploy contracts.
- **Shared with:** sca
- **Sub-blocks:**
  - `Foundry` | **Sub-block ID:** `tool-foundry` | **Status:** Recommended | **Shared with:** 1 other branch
  - `Hardhat` | **Sub-block ID:** `tool-hardhat` | **Status:** Alternative | **Shared with:** 1 other branch
  - `Unit & fuzz testing contracts` | **Sub-block ID:** `concept-smart-contract-testing` | **Status:** Required | **Shared with:** 1 other branch
  - `Testnets & deployment` | **Sub-block ID:** `concept-testnets-deployment` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-blockchain-beginner-projects`
- **Type:** Checkpoint
- **Description:** Write, test and deploy an ERC-20 token and a simple voting contract to a testnet with Foundry.

---

## Stage 3: Decentralised Apps

### Parent Block: dApp Front Ends
- **Block ID:** `block-dapp-frontend`
- **Type:** Core
- **Description:** Connect a web app to contracts and wallets.
- **Sub-blocks:**
  - `Learn a Framework` | **Sub-block ID:** `block-frontend-framework` | **Status:** Required | **Linked block** | **Shared with:** 2 other branches
  - `viem / ethers.js` | **Sub-block ID:** `tool-viem-ethers` | **Status:** Required
  - `wagmi` | **Sub-block ID:** `tool-wagmi` | **Status:** Required
  - `Wallet connection & signing` | **Sub-block ID:** `concept-wallet-connection` | **Status:** Required

### Parent Block: DeFi
- **Block ID:** `block-defi`
- **Type:** Core
- **Description:** The financial building blocks built on smart contracts.
- **Shared with:** sca
- **Sub-blocks:**
  - `DeFi primitives (AMMs, lending)` | **Sub-block ID:** `concept-defi-primitives` | **Status:** Required | **Shared with:** 1 other branch
  - `Oracles` | **Sub-block ID:** `concept-oracles` | **Status:** Required | **Shared with:** 1 other branch
  - `Stablecoins` | **Sub-block ID:** `concept-stablecoins` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Contract Security Basics
- **Block ID:** `block-contract-security-basics`
- **Type:** Core
- **Description:** Avoid the mistakes that drain contracts.
- **Sub-blocks:**
  - `Reentrancy` | **Sub-block ID:** `concept-reentrancy` | **Status:** Required | **Shared with:** 1 other branch
  - `Access control bugs` | **Sub-block ID:** `concept-access-control-bugs` | **Status:** Required | **Shared with:** 1 other branch
  - `Security checklists & audits` | **Sub-block ID:** `concept-security-checklists-contracts` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-blockchain-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a full dApp (e.g. an NFT marketplace or a simple lending pool) with a tested contract and a web front end.

---

## Stage 4: Going Further

### Parent Block: Other Chains & Scaling
- **Block ID:** `block-other-chains`
- **Type:** Optional
- **Description:** Beyond Ethereum's main chain.
- **Sub-blocks:**
  - `Solana (Rust)` | **Sub-block ID:** `tool-solana` | **Status:** Required
  - `Move chains (Sui, Aptos)` | **Sub-block ID:** `tool-move-chains` | **Status:** Required
  - `Zero-knowledge proofs` | **Sub-block ID:** `concept-zero-knowledge-proofs` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-blockchain-advanced-projects`
- **Type:** Checkpoint
- **Description:** Ship a dApp on a Layer 2 with upgradeable contracts, an independent review of its code and a documented threat model.

# Cryptography Roadmap

*Shelf 7: Cybersecurity · branch `cryptography` · prefix `crypto`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Discrete maths and number theory come first; they are linked from Shelf 2, so that progress carries over.
- Symmetric cryptography comes before public-key cryptography, as it is simpler and used for most data.
- Applied cryptography is shared with Network Security: most crypto failures are in how it is used, not in the maths.
- Post-quantum cryptography and zero-knowledge proofs are included as the active frontiers.

---

## Stage 1: Mathematical Foundations

### Parent Block: Mathematics for Cryptography
- **Block ID:** `block-crypto-math`
- **Type:** Core
- **Description:** The number theory that cryptography relies on.
- **Sub-blocks:**
  - `Discrete Mathematics` | **Sub-block ID:** `block-discrete-math` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `Modular arithmetic` | **Sub-block ID:** `concept-modular-arithmetic` | **Status:** Required | **Shared with:** 2 other branches
  - `GCD, LCM & extended Euclid` | **Sub-block ID:** `concept-gcd-extended-euclid` | **Status:** Required | **Shared with:** 1 other branch
  - `Fast exponentiation & modular inverse` | **Sub-block ID:** `concept-fast-exponentiation` | **Status:** Required | **Shared with:** 1 other branch
  - `Groups & finite fields` | **Sub-block ID:** `concept-finite-fields` | **Status:** Required

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

---

## Stage 2: Core Cryptography

### Parent Block: Symmetric Cryptography
- **Block ID:** `block-symmetric-crypto`
- **Type:** Core
- **Description:** Encrypt and authenticate with a shared key.
- **Sub-blocks:**
  - `Block ciphers (AES) & modes of operation` | **Sub-block ID:** `concept-block-ciphers-modes` | **Status:** Required
  - `Stream ciphers` | **Sub-block ID:** `concept-stream-ciphers` | **Status:** Required
  - `Cryptographic hash functions & MACs` | **Sub-block ID:** `concept-hash-functions-macs` | **Status:** Required
  - `Authenticated encryption (AES-GCM, ChaCha20-Poly1305)` | **Sub-block ID:** `concept-authenticated-encryption` | **Status:** Required

### Parent Block: Public-Key Cryptography
- **Block ID:** `block-public-key-crypto`
- **Type:** Core
- **Description:** Exchange keys and sign without a shared secret.
- **Sub-blocks:**
  - `RSA` | **Sub-block ID:** `concept-rsa` | **Status:** Required
  - `Diffie-Hellman key exchange` | **Sub-block ID:** `concept-diffie-hellman` | **Status:** Required
  - `Elliptic-curve cryptography` | **Sub-block ID:** `concept-elliptic-curves` | **Status:** Required
  - `Digital signatures` | **Sub-block ID:** `concept-digital-signatures` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-crypto-beginner-projects`
- **Type:** Checkpoint
- **Description:** Implement textbook RSA and AES-CTR for learning, then explain why you should never use your own versions in production.

---

## Stage 3: Applied Cryptography

### Parent Block: Applied Cryptography
- **Block ID:** `block-applied-cryptography`
- **Type:** Core
- **Description:** Use cryptography correctly in real systems.
- **Shared with:** netsec
- **Sub-blocks:**
  - `TLS & encryption in transit` | **Sub-block ID:** `concept-tls` | **Status:** Required | **Shared with:** 15 other branches
  - `PKI & certificates` | **Sub-block ID:** `concept-pki-certificates` | **Status:** Required | **Shared with:** 1 other branch
  - `Key management` | **Sub-block ID:** `concept-key-management` | **Status:** Required | **Shared with:** 2 other branches
  - `Using crypto libraries safely` | **Sub-block ID:** `concept-crypto-libraries` | **Status:** Required | **Shared with:** 1 other branch
  - `Common crypto implementation mistakes` | **Sub-block ID:** `concept-crypto-mistakes` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Protocols
- **Block ID:** `block-crypto-protocols`
- **Type:** Core
- **Description:** How primitives combine into secure protocols.
- **Sub-blocks:**
  - `The TLS 1.3 handshake` | **Sub-block ID:** `concept-tls-handshake` | **Status:** Required
  - `Secure messaging protocols (Signal)` | **Sub-block ID:** `concept-secure-messaging` | **Status:** Required
  - `Password hashing (bcrypt, Argon2)` | **Sub-block ID:** `concept-password-hashing` | **Status:** Required | **Shared with:** 3 other branches

### Parent Block: Capture the Flag
- **Block ID:** `block-ctf-practice`
- **Type:** Optional
- **Description:** Legal competitions that sharpen practical skills.
- **Shared with:** pentest, re
- **Sub-blocks:**
  - `CTF competitions` | **Sub-block ID:** `concept-ctf` | **Status:** Required | **Shared with:** 2 other branches
  - `picoCTF & CTFtime` | **Sub-block ID:** `tool-picoctf-ctftime` | **Status:** Required | **Shared with:** 2 other branches

---

## Stage 4: Frontiers

### Parent Block: Frontier Cryptography
- **Block ID:** `block-crypto-frontiers`
- **Type:** Optional
- **Description:** Where the field is moving.
- **Sub-blocks:**
  - `Post-quantum cryptography` | **Sub-block ID:** `concept-post-quantum-crypto` | **Status:** Required | **Shared with:** 1 other branch
  - `Zero-knowledge proofs` | **Sub-block ID:** `concept-zero-knowledge-proofs` | **Status:** Required | **Shared with:** 1 other branch
  - `Homomorphic encryption` | **Sub-block ID:** `concept-homomorphic-encryption` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-crypto-advanced-projects`
- **Type:** Checkpoint
- **Description:** Migrate a small app's TLS or signing to a post-quantum hybrid scheme and document the trade-offs.

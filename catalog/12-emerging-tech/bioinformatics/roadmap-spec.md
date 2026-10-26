# Bioinformatics Roadmap

*Shelf 12: Emerging Tech · branch `bioinformatics` · prefix `bioinfo`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Biology basics come first for programmers, and programming basics for biologists; the path assumes neither.
- The command line and Linux are core, because most bioinformatics tools are command-line programs.
- Sequence data and alignment come before omics analyses, which are built on them.
- Workflow managers and containers are core, since results must be reproducible.
- Statistics and ML are shared with the Data and AI shelves.

---

## Stage 1: Foundations

### Parent Block: Biology for Bioinformatics
- **Block ID:** `block-biology-basics`
- **Type:** Core
- **Description:** The biology behind the data.
- **Sub-blocks:**
  - `DNA, RNA & proteins` | **Sub-block ID:** `concept-molecular-biology` | **Status:** Required
  - `Genetics & genomics` | **Sub-block ID:** `concept-genetics-genomics` | **Status:** Required
  - `Sequencing technologies` | **Sub-block ID:** `concept-sequencing-technologies` | **Status:** Required

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Command Line & OS Basics
- **Block ID:** `block-command-line`
- **Type:** Core
- **Description:** Comfort with the terminal and file system, which every tool after this assumes.
- **Shared with:** fe, be, fs, android, ios, xmobile, desktop, csf, sdet, ds, de, ae, dba, ml, aie, mlops, devops, sre, plat, cloud, sysadmin, devsecops, sysprog, devrel, tw
- **Sub-blocks:**
  - `Terminal navigation & shell basics` | **Sub-block ID:** `concept-terminal-navigation` | **Status:** Required | **Shared with:** 25 other branches
  - `Files, paths & permissions` | **Sub-block ID:** `concept-files-permissions` | **Status:** Required | **Shared with:** 25 other branches
  - `Environment variables & PATH` | **Sub-block ID:** `concept-env-vars-path` | **Status:** Required | **Shared with:** 25 other branches
  - `System package managers (Homebrew, apt, winget)` | **Sub-block ID:** `tool-system-package-managers` | **Status:** Required | **Shared with:** 25 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, robotics
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

### Parent Block: Statistics Fundamentals
- **Block ID:** `block-statistics-fundamentals`
- **Type:** Core
- **Description:** Describe data and draw conclusions you can defend.
- **Shared with:** da, ds, ml, nlp, uxr, quant
- **Sub-blocks:**
  - `Descriptive statistics` | **Sub-block ID:** `concept-descriptive-statistics` | **Status:** Required | **Shared with:** 6 other branches
  - `Probability & distributions` | **Sub-block ID:** `concept-probability-distributions` | **Status:** Required | **Shared with:** 6 other branches
  - `Sampling & the central limit theorem` | **Sub-block ID:** `concept-sampling-clt` | **Status:** Required | **Shared with:** 6 other branches
  - `Hypothesis testing & p-values` | **Sub-block ID:** `concept-hypothesis-testing` | **Status:** Required | **Shared with:** 6 other branches
  - `Confidence intervals` | **Sub-block ID:** `concept-confidence-intervals` | **Status:** Required | **Shared with:** 6 other branches
  - `Correlation & simple regression` | **Sub-block ID:** `concept-correlation-regression` | **Status:** Required | **Shared with:** 6 other branches

---

## Stage 2: Sequence Analysis

### Parent Block: Biological Data
- **Block ID:** `block-biological-data`
- **Type:** Core
- **Description:** The formats and databases you will work with.
- **Sub-blocks:**
  - `Sequence formats (FASTA, FASTQ, BAM, VCF)` | **Sub-block ID:** `concept-sequence-formats` | **Status:** Required
  - `Databases (NCBI, Ensembl, UniProt)` | **Sub-block ID:** `tool-biological-databases` | **Status:** Required

### Parent Block: Sequence Analysis
- **Block ID:** `block-sequence-analysis`
- **Type:** Core
- **Description:** Compare sequences and find variants.
- **Sub-blocks:**
  - `Sequence alignment (BLAST)` | **Sub-block ID:** `concept-sequence-alignment` | **Status:** Required
  - `Read mapping & variant calling` | **Sub-block ID:** `concept-read-mapping-variant-calling` | **Status:** Required
  - `BWA, SAMtools & GATK` | **Sub-block ID:** `tool-bwa-samtools-gatk` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-bioinfo-beginner-projects`
- **Type:** Checkpoint
- **Description:** Download public sequencing reads, check their quality, map them to a reference and call variants.

---

## Stage 3: Omics & Reproducibility

### Parent Block: Omics Analysis
- **Block ID:** `block-omics`
- **Type:** Core
- **Description:** Analyse gene expression and more.
- **Sub-blocks:**
  - `RNA-seq & differential expression` | **Sub-block ID:** `concept-rna-seq` | **Status:** Required
  - `Single-cell analysis` | **Sub-block ID:** `concept-single-cell` | **Status:** Optional
  - `R` | **Sub-block ID:** `tool-r-language` | **Status:** Required | **Shared with:** 1 other branch
  - `Bioconductor` | **Sub-block ID:** `tool-bioconductor` | **Status:** Required

### Parent Block: Reproducible Workflows
- **Block ID:** `block-bio-workflows`
- **Type:** Core
- **Description:** Run analyses that others can repeat.
- **Sub-blocks:**
  - `Nextflow / Snakemake` | **Sub-block ID:** `tool-nextflow-snakemake` | **Status:** Required
  - `Containers` | **Sub-block ID:** `block-containers` | **Status:** Required | **Linked block** | **Shared with:** 16 other branches
  - `HPC Clusters` | **Sub-block ID:** `block-hpc-clusters` | **Status:** Optional | **Linked block** | **Shared with:** 2 other branches

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-bioinfo-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a Nextflow or Snakemake RNA-seq pipeline on public data that produces a differential expression report.

---

## Stage 4: Structures & ML

### Parent Block: Structural Bioinformatics
- **Block ID:** `block-structural-bioinformatics`
- **Type:** Core
- **Description:** Work with 3D protein structures.
- **Sub-blocks:**
  - `Protein structure` | **Sub-block ID:** `concept-protein-structure` | **Status:** Required
  - `AlphaFold & structure prediction` | **Sub-block ID:** `tool-alphafold` | **Status:** Required

### Parent Block: Machine Learning for Biology
- **Block ID:** `block-ml-for-biology`
- **Type:** Optional
- **Description:** Apply ML to biological data.
- **Sub-blocks:**
  - `Machine Learning Fundamentals` | **Sub-block ID:** `block-ml-fundamentals` | **Status:** Required | **Linked block** | **Shared with:** 10 other branches
  - `Biological foundation models` | **Sub-block ID:** `concept-biological-foundation-models` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-bioinfo-advanced-projects`
- **Type:** Checkpoint
- **Description:** Reproduce the main analysis of a published genomics paper from its public data with a reproducible pipeline.

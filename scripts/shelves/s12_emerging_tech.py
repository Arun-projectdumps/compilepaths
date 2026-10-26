"""Shelf 12: Emerging Tech.

Boundaries:
- Blockchain Development = smart contracts and decentralised apps.
- Smart Contract Auditing = reviewing contracts for vulnerabilities; builds on blockchain development.
- AR/VR/XR Development = immersive apps in engines and on the web.
- Robotics = robots that sense, plan and act (ROS 2, control, perception).
- Autonomous Systems = self-driving vehicles and drones; shares robotics maths, ROS and perception.
- Quantum Computing = qubits, quantum algorithms and today's quantum hardware.
- Bioinformatics = computing on biological data (genomics, proteins).
"""
from roadmap_dsl import c, t, L, B, CP
from shelves.s01_software_development import CLI, CONTAINERS
from shelves.s04_data import PYTHON, STATS, ML_FUNDAMENTALS, MATH_ML
from shelves.s06_devops_cloud_and_infrastructure import LINUX
from shelves.s08_systems_and_low_level import CPP
from shelves.s10_games_and_graphics import GAME_MATH

# ---------- blockchain blocks ----------
BLOCKCHAIN_FUNDAMENTALS = B("blockchain-fundamentals", "Blockchain Fundamentals", "Core", "How blockchains reach agreement without a central party.",
    c("distributed-ledgers", "Distributed ledgers"),
    c("consensus-mechanisms", "Consensus (proof of work, proof of stake)"),
    c("cryptography-basics", "Cryptography basics (hashing, symmetric, asymmetric)"),
    c("wallets-keys", "Wallets & keys"),
    c("transactions-gas", "Transactions, blocks & gas"))
ETHEREUM = B("ethereum-evm", "Ethereum & the EVM", "Core", "The most widely used smart contract platform.",
    c("evm", "The Ethereum Virtual Machine"),
    c("accounts-state", "Accounts & state"),
    c("l2-rollups", "Layer 2 rollups"))
SOLIDITY = B("solidity", "Solidity", "Core", "The main language for EVM smart contracts.",
    t("solidity", "Solidity"),
    c("contract-patterns", "Smart contract patterns"),
    c("token-standards", "Token standards (ERC-20, ERC-721, ERC-1155)"),
    c("upgradeable-contracts", "Upgradeable contracts & proxies"))
CONTRACT_TOOLING = B("contract-tooling", "Contract Development Tools", "Core", "Write, test and deploy contracts.",
    t("foundry", "Foundry", "Recommended"),
    t("hardhat", "Hardhat", "Alternative"),
    c("smart-contract-testing", "Unit & fuzz testing contracts"),
    c("testnets-deployment", "Testnets & deployment"))
DEFI = B("defi", "DeFi", "Core", "The financial building blocks built on smart contracts.",
    c("defi-primitives", "DeFi primitives (AMMs, lending)"),
    c("oracles", "Oracles"),
    c("stablecoins", "Stablecoins"))

# ---------- robotics / autonomy blocks ----------
ROBOTICS_MATH = B("robotics-math", "Robotics Mathematics", "Core", "The maths of position, motion and uncertainty.",
    c("linear-algebra", "Linear algebra"),
    c("transformations-3d", "3D transformations & coordinate spaces"),
    c("probability-theory", "Probability theory"),
    c("kinematics", "Forward & inverse kinematics"))
ROS2 = B("ros2", "ROS 2", "Core", "The standard software framework for robots.",
    t("ros2", "ROS 2"),
    c("nodes-topics-services", "Nodes, topics, services & actions"),
    c("tf-urdf", "TF frames & URDF"),
    t("gazebo", "Gazebo"))
CONTROL = B("control-systems", "Control Systems", "Core", "Make a robot do what you command, smoothly.",
    c("pid-control", "PID control"),
    c("state-estimation", "State estimation (Kalman filters)"),
    c("model-predictive-control", "Model predictive control", "Optional"))
LOCALIZATION = B("localization-mapping", "Localisation & Mapping", "Core", "Know where the robot is and what is around it.",
    c("slam", "SLAM"),
    c("point-clouds", "Point clouds"),
    c("sensor-fusion", "Sensor fusion"))
PLANNING = B("motion-planning", "Motion Planning", "Core", "Find a safe path and follow it.",
    c("path-planning", "Path planning (A*, RRT)"),
    c("trajectory-optimization", "Trajectory generation & optimisation"),
    c("collision-avoidance", "Collision avoidance"))

BRANCHES = []

# ---------- 1. Blockchain Development ----------
BRANCHES.append(dict(slug="blockchain-development", name="Blockchain Development", prefix="blockchain",
  notes=[
    "Blockchain fundamentals and cryptography come first, so you understand what a smart contract can and cannot guarantee.",
    "Ethereum and Solidity are the main path, as the EVM has the most tools, jobs and learning material.",
    "Testing comes with the first contracts: deployed contracts are hard to change and bugs cost real money.",
    "The dApp front end links to Shelf 1's framework block, so web developers keep their progress.",
    "Security basics are core; the Smart Contract Auditing branch goes much deeper."],
  stages=[
    ("Foundations", [BLOCKCHAIN_FUNDAMENTALS, ETHEREUM]),
    ("Smart Contracts", [
        SOLIDITY, CONTRACT_TOOLING,
        CP("blockchain-beginner-projects", "Beginner Project Ideas",
           "Write, test and deploy an ERC-20 token and a simple voting contract to a testnet with Foundry.")]),
    ("Decentralised Apps", [
        B("dapp-frontend", "dApp Front Ends", "Core", "Connect a web app to contracts and wallets.",
          L("frontend-framework", "Learn a Framework"),
          t("viem-ethers", "viem / ethers.js"),
          t("wagmi", "wagmi"),
          c("wallet-connection", "Wallet connection & signing")),
        DEFI,
        B("contract-security-basics", "Contract Security Basics", "Core", "Avoid the mistakes that drain contracts.",
          c("reentrancy", "Reentrancy"),
          c("access-control-bugs", "Access control bugs"),
          c("security-checklists-contracts", "Security checklists & audits")),
        CP("blockchain-intermediate-projects", "Intermediate Project Ideas",
           "Build a full dApp (e.g. an NFT marketplace or a simple lending pool) with a tested contract and a web front end.")]),
    ("Going Further", [
        B("other-chains", "Other Chains & Scaling", "Optional", "Beyond Ethereum's main chain.",
          t("solana", "Solana (Rust)"),
          t("move-chains", "Move chains (Sui, Aptos)"),
          c("zero-knowledge-proofs", "Zero-knowledge proofs")),
        CP("blockchain-advanced-projects", "Advanced Project Ideas",
           "Ship a dApp on a Layer 2 with upgradeable contracts, an independent review of its code and a documented threat model.")]),
  ]))

# ---------- 2. Smart Contract Auditing ----------
BRANCHES.append(dict(slug="smart-contract-auditing", name="Smart Contract Auditing", prefix="sca",
  notes=[
    "Auditing builds on blockchain development; the fundamentals, Solidity, tooling and DeFi blocks are shared.",
    "Vulnerability classes come before tools, so tools are used to confirm reasoning, not replace it.",
    "Invariant and fuzz testing are core, since they find the bugs manual review misses.",
    "Studying past incidents is a full block: most new bugs are variations of old ones.",
    "Public audit contests are the main way into the field, so they close the path."],
  stages=[
    ("Foundations", [BLOCKCHAIN_FUNDAMENTALS, ETHEREUM, SOLIDITY, CONTRACT_TOOLING, DEFI]),
    ("Finding Vulnerabilities", [
        B("contract-vulnerabilities", "Smart Contract Vulnerability Classes", "Core", "The kinds of bugs auditors look for.",
          c("reentrancy", "Reentrancy"),
          c("access-control-bugs", "Access control bugs"),
          c("oracle-price-manipulation", "Oracle & price manipulation risks"),
          c("integer-precision-bugs", "Integer & precision bugs"),
          c("upgradeable-contracts", "Upgradeable contracts & proxies")),
        B("audit-tooling", "Audit Tooling", "Core", "Tools that support manual review.",
          t("slither", "Slither"),
          c("fuzzing-invariants", "Fuzzing & invariant testing"),
          c("formal-verification", "Formal verification", "Optional")),
        CP("sca-beginner-projects", "Beginner Project Ideas",
           "Review deliberately vulnerable practice contracts (e.g. Damn Vulnerable DeFi) and write a finding for each issue.")]),
    ("Professional Auditing", [
        B("audit-process", "The Audit Process", "Core", "Run an audit from scoping to final report.",
          c("audit-methodology", "Audit methodology"),
          c("audit-reports", "Audit reports & severity"),
          c("incident-postmortems-web3", "Studying past incidents")),
        B("audit-contests", "Audit Contests & Bounties", "Core", "Where auditors practise and get hired.",
          t("audit-contest-platforms", "Audit contest platforms (Code4rena, Sherlock, Cantina)"),
          t("immunefi", "Immunefi bug bounties")),
        CP("sca-advanced-projects", "Advanced Project Ideas",
           "Take part in public audit contests and publish your accepted findings as a portfolio.")]),
  ]))

# ---------- 3. AR/VR/XR Development ----------
BRANCHES.append(dict(slug="ar-vr-xr-development", name="AR / VR / XR Development", prefix="xr",
  notes=[
    "XR fundamentals (presence, comfort, hardware) come first, because comfort problems make users quit within minutes.",
    "3D maths and engine skills are shared with the Games shelf.",
    "Interaction design is a full block; XR input (hands, controllers, gaze) has few established patterns yet.",
    "OpenXR is core so apps are not locked to one headset.",
    "Performance closes the path: XR needs a high, steady frame rate to avoid motion sickness."],
  stages=[
    ("Foundations", [
        B("xr-fundamentals", "XR Fundamentals", "Core", "What AR, VR and mixed reality are and how they feel.",
          c("ar-vr-mr", "AR vs VR vs mixed reality"),
          c("xr-hardware-tracking", "Headsets & tracking"),
          c("presence-comfort", "Presence & motion comfort")),
        GAME_MATH]),
    ("Building XR Apps", [
        B("xr-engine", "XR Platform", "Choice", "Where you build XR experiences.",
          t("unity", "Unity", "Recommended"),
          t("unreal-engine", "Unreal Engine", "Alternative"),
          t("webxr", "WebXR", "Alternative")),
        B("xr-sdks", "XR SDKs", "Core", "The device and platform SDKs.",
          t("openxr", "OpenXR"),
          t("meta-xr-sdk", "Meta XR SDK"),
          t("arkit-arcore", "ARKit / ARCore"),
          t("visionos", "visionOS", "Optional")),
        B("3d-for-xr", "3D Content for XR", "Core", "Scenes and assets that hold up in a headset.",
          c("3d-scenes-cameras", "3D scenes, cameras & lighting"),
          c("importing-3d-assets", "Importing 3D assets")),
        CP("xr-beginner-projects", "Beginner Project Ideas",
           "Build a VR room you can walk around and grab objects in, or an AR app that places a 3D model on a table.")]),
    ("Interaction & Spatial Computing", [
        B("xr-interaction", "XR Interaction Design", "Core", "Let people interact naturally in 3D.",
          c("hand-controller-input", "Hand & controller interaction"),
          c("spatial-ui", "Spatial UI design"),
          c("locomotion", "Locomotion")),
        B("spatial-computing", "Spatial Computing", "Core", "Blend digital content with the real world.",
          c("scene-understanding", "Scene understanding & anchors"),
          c("passthrough-mr", "Passthrough & mixed reality")),
        CP("xr-intermediate-projects", "Intermediate Project Ideas",
           "Build a mixed-reality app that understands the room and lets users place and resize content with their hands.")]),
    ("Shipping XR", [
        B("xr-performance", "XR Performance", "Core", "Hit the frame rate XR demands.",
          c("xr-frame-rate", "Frame rate & latency for XR"),
          c("culling-lod", "Culling & level of detail"),
          c("draw-calls-batching", "Draw calls & batching")),
        CP("xr-advanced-projects", "Advanced Project Ideas",
           "Publish an XR app to a headset store or as a WebXR site, with comfort settings and a stable frame rate.")]),
  ]))

# ---------- 4. Robotics ----------
BRANCHES.append(dict(slug="robotics", name="Robotics", prefix="robotics",
  notes=[
    "Maths and programming (Python and C++) come first; robots are geometry, probability and real-time code.",
    "ROS 2 and simulation come before hardware, so mistakes break virtual robots, not real ones.",
    "Sensing, control, localisation and planning follow the sense-plan-act loop every robot runs.",
    "Embedded hardware is linked from Shelf 9 for robots you build yourself.",
    "Robot learning is included because learned policies are now a major part of robotics."],
  stages=[
    ("Foundations", [ROBOTICS_MATH, PYTHON, CPP, LINUX]),
    ("Robot Software", [
        ROS2,
        B("sensors-actuators", "Sensors & Actuators", "Core", "How robots perceive and move.",
          c("robot-sensors", "Sensors (IMU, lidar, cameras, encoders)"),
          c("motors-actuators", "Motors & actuators")),
        CP("robotics-beginner-projects", "Beginner Project Ideas",
           "Simulate a differential-drive robot in Gazebo with ROS 2 and drive it with keyboard and simple obstacle avoidance.")]),
    ("Sense, Plan, Act", [
        CONTROL, LOCALIZATION, PLANNING,
        B("robot-perception", "Robot Perception", "Core", "Understand the world from sensor data.",
          L("image-processing", "Image Processing"),
          c("object-detection", "Object detection (YOLO family, DETR)"),
          c("depth-3d-perception", "Depth & 3D perception")),
        B("manipulation", "Manipulation", "Optional", "Arms that grasp and move objects.",
          c("grasping", "Grasping"),
          t("moveit", "MoveIt")),
        CP("robotics-intermediate-projects", "Intermediate Project Ideas",
           "Make a simulated robot map a room with SLAM, then navigate autonomously to goals you click on the map.")]),
    ("Hardware & Learning", [
        B("robot-hardware", "Building Real Robots", "Core", "Move from simulation to hardware.",
          L("microcontrollers", "Microcontrollers"),
          c("real-time-control", "Real-time control loops"),
          c("robot-safety", "Robot safety")),
        B("robot-learning", "Robot Learning", "Optional", "Robots that learn skills from data.",
          c("imitation-learning", "Imitation learning"),
          c("sim-to-real", "Robotics & sim-to-real"),
          c("vla-models", "Vision-language-action models")),
        CP("robotics-advanced-projects", "Advanced Project Ideas",
           "Build a small real robot that localises, plans and avoids obstacles, with the same code tested first in simulation.")]),
  ]))

# ---------- 5. Autonomous Systems ----------
BRANCHES.append(dict(slug="autonomous-systems", name="Autonomous Systems", prefix="autonomous",
  notes=[
    "Robotics maths, ROS 2, control, localisation and planning are shared with the Robotics branch.",
    "The autonomy stack is learned as a whole first, so each module is understood in context.",
    "Perception and prediction come before planning, because a car can only plan around what it sees and expects.",
    "Safety standards (ISO 26262, SOTIF) and scenario-based validation are core; autonomy is safety-critical.",
    "Simulators (CARLA) and open stacks (Autoware) let learners work on a full stack without a vehicle."],
  stages=[
    ("Foundations", [ROBOTICS_MATH, PYTHON, CPP, ML_FUNDAMENTALS]),
    ("The Autonomy Stack", [
        B("av-stack", "Autonomous Vehicle Stack", "Core", "How a self-driving system is organised.",
          c("av-stack-overview", "The stack (perception, prediction, planning, control)"),
          c("sensor-fusion", "Sensor fusion"),
          c("av-sensors", "Cameras, radar & lidar")),
        ROS2,
        B("av-simulation", "Simulation & Open Stacks", "Core", "Develop and test without a vehicle.",
          t("carla", "CARLA"),
          t("autoware", "Autoware")),
        CP("autonomous-beginner-projects", "Beginner Project Ideas",
           "Drive a car around a CARLA town with a simple lane-following controller and log what it sees.")]),
    ("Perception to Control", [
        B("av-perception", "Perception & Prediction", "Core", "See the road and predict what others will do.",
          c("object-detection", "Object detection (YOLO family, DETR)"),
          c("point-clouds", "Point clouds"),
          c("bev-perception", "Bird's-eye-view perception", "Optional"),
          c("motion-prediction", "Motion prediction")),
        LOCALIZATION, PLANNING,
        B("behavior-planning-block", "Behaviour Planning", "Core", "Decide what to do in traffic.",
          c("behavior-planning", "Behaviour planning"),
          c("hd-maps", "HD maps")),
        CONTROL,
        CP("autonomous-intermediate-projects", "Intermediate Project Ideas",
           "Build a modular stack in CARLA that detects vehicles, plans lane changes and follows the planned path.")]),
    ("Safety & Validation", [
        B("av-safety", "Safety & Validation", "Core", "Show the system is safe enough to deploy.",
          c("iso-26262", "ISO 26262 functional safety"),
          c("sotif", "SOTIF (ISO 21448)"),
          c("scenario-based-testing", "Scenario-based testing & validation")),
        B("autonomy-frontiers", "Drones & End-to-End Driving", "Optional", "Other autonomous platforms and newer approaches.",
          c("drones-autopilots", "Drones & UAV autopilots (PX4, ArduPilot)"),
          c("end-to-end-driving", "End-to-end learned driving")),
        CP("autonomous-advanced-projects", "Advanced Project Ideas",
           "Write a validation plan for one driving feature, with scenarios, metrics and simulation results that support a safety case.")]),
  ]))

# ---------- 6. Quantum Computing ----------
BRANCHES.append(dict(slug="quantum-computing", name="Quantum Computing", prefix="quantum",
  notes=[
    "Linear algebra and complex numbers come first: quantum states are vectors and gates are matrices.",
    "Qubits, gates and circuits come before algorithms, so algorithms read as circuits you can run.",
    "A quantum SDK is used from the start; simulators and free cloud hardware make it hands-on.",
    "Hardware, noise and error correction are a full stage, because today's machines are noisy and that shapes what is possible.",
    "Post-quantum cryptography is linked from the Cryptography branch as the main security impact."],
  stages=[
    ("Mathematical Foundations", [
        B("quantum-math", "Mathematics for Quantum Computing", "Core", "The maths quantum mechanics is written in.",
          c("linear-algebra", "Linear algebra"),
          c("complex-numbers", "Complex numbers"),
          c("probability-theory", "Probability theory"),
          c("tensor-products", "Tensor products")),
        PYTHON]),
    ("Quantum Basics", [
        B("quantum-basics", "Qubits & Circuits", "Core", "The building blocks of quantum computation.",
          c("qubits-superposition", "Qubits & superposition"),
          c("entanglement", "Entanglement"),
          c("quantum-measurement", "Measurement"),
          c("quantum-gates-circuits", "Quantum gates & circuits")),
        B("quantum-sdks", "Quantum SDKs", "Choice", "Write and run quantum programs.",
          t("qiskit", "Qiskit", "Recommended"),
          t("cirq", "Cirq", "Alternative"),
          t("pennylane", "PennyLane", "Alternative")),
        CP("quantum-beginner-projects", "Beginner Project Ideas",
           "Build and run Bell-state, teleportation and Deutsch-Jozsa circuits on a simulator and on free cloud hardware.")]),
    ("Algorithms", [
        B("quantum-algorithms", "Quantum Algorithms", "Core", "Where quantum computers can beat classical ones.",
          c("grover", "Grover's search"),
          c("quantum-fourier-transform", "Quantum Fourier transform"),
          c("shor", "Shor's algorithm"),
          c("variational-algorithms", "Variational algorithms (VQE, QAOA)")),
        CP("quantum-intermediate-projects", "Intermediate Project Ideas",
           "Implement Grover's algorithm and a small VQE, and compare simulator results with real-hardware runs.")]),
    ("Hardware & Applications", [
        B("quantum-hardware", "Quantum Hardware & Noise", "Core", "What today's machines can really do.",
          c("qubit-technologies", "Qubit technologies (superconducting, trapped ion, photonic)"),
          c("noise-decoherence", "Noise & decoherence"),
          c("quantum-error-correction", "Quantum error correction")),
        B("quantum-applications", "Applications", "Optional", "Where quantum computing is expected to matter.",
          c("quantum-ml", "Quantum machine learning"),
          c("quantum-chemistry", "Quantum chemistry & simulation"),
          c("post-quantum-crypto", "Post-quantum cryptography")),
        CP("quantum-advanced-projects", "Advanced Project Ideas",
           "Reproduce a small result from a quantum computing paper, including an analysis of how noise affects it.")]),
  ]))

# ---------- 7. Bioinformatics ----------
BRANCHES.append(dict(slug="bioinformatics", name="Bioinformatics", prefix="bioinfo",
  notes=[
    "Biology basics come first for programmers, and programming basics for biologists; the path assumes neither.",
    "The command line and Linux are core, because most bioinformatics tools are command-line programs.",
    "Sequence data and alignment come before omics analyses, which are built on them.",
    "Workflow managers and containers are core, since results must be reproducible.",
    "Statistics and ML are shared with the Data and AI shelves."],
  stages=[
    ("Foundations", [
        B("biology-basics", "Biology for Bioinformatics", "Core", "The biology behind the data.",
          c("molecular-biology", "DNA, RNA & proteins"),
          c("genetics-genomics", "Genetics & genomics"),
          c("sequencing-technologies", "Sequencing technologies")),
        PYTHON, CLI, LINUX, STATS]),
    ("Sequence Analysis", [
        B("biological-data", "Biological Data", "Core", "The formats and databases you will work with.",
          c("sequence-formats", "Sequence formats (FASTA, FASTQ, BAM, VCF)"),
          t("biological-databases", "Databases (NCBI, Ensembl, UniProt)")),
        B("sequence-analysis", "Sequence Analysis", "Core", "Compare sequences and find variants.",
          c("sequence-alignment", "Sequence alignment (BLAST)"),
          c("read-mapping-variant-calling", "Read mapping & variant calling"),
          t("bwa-samtools-gatk", "BWA, SAMtools & GATK")),
        CP("bioinfo-beginner-projects", "Beginner Project Ideas",
           "Download public sequencing reads, check their quality, map them to a reference and call variants.")]),
    ("Omics & Reproducibility", [
        B("omics", "Omics Analysis", "Core", "Analyse gene expression and more.",
          c("rna-seq", "RNA-seq & differential expression"),
          c("single-cell", "Single-cell analysis", "Optional"),
          t("r-language", "R"),
          t("bioconductor", "Bioconductor")),
        B("bio-workflows", "Reproducible Workflows", "Core", "Run analyses that others can repeat.",
          t("nextflow-snakemake", "Nextflow / Snakemake"),
          L("containers", "Containers"),
          L("hpc-clusters", "HPC Clusters", "Optional")),
        CP("bioinfo-intermediate-projects", "Intermediate Project Ideas",
           "Build a Nextflow or Snakemake RNA-seq pipeline on public data that produces a differential expression report.")]),
    ("Structures & ML", [
        B("structural-bioinformatics", "Structural Bioinformatics", "Core", "Work with 3D protein structures.",
          c("protein-structure", "Protein structure"),
          t("alphafold", "AlphaFold & structure prediction")),
        B("ml-for-biology", "Machine Learning for Biology", "Optional", "Apply ML to biological data.",
          L("ml-fundamentals", "Machine Learning Fundamentals"),
          c("biological-foundation-models", "Biological foundation models")),
        CP("bioinfo-advanced-projects", "Advanced Project Ideas",
           "Reproduce the main analysis of a published genomics paper from its public data with a reproducible pipeline.")]),
  ]))

SHELF = dict(number=12, dir="12-emerging-tech", name="Emerging Tech", branches=BRANCHES)

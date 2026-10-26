# Autonomous Systems Roadmap

*Shelf 12: Emerging Tech · branch `autonomous-systems` · prefix `autonomous`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Robotics maths, ROS 2, control, localisation and planning are shared with the Robotics branch.
- The autonomy stack is learned as a whole first, so each module is understood in context.
- Perception and prediction come before planning, because a car can only plan around what it sees and expects.
- Safety standards (ISO 26262, SOTIF) and scenario-based validation are core; autonomy is safety-critical.
- Simulators (CARLA) and open stacks (Autoware) let learners work on a full stack without a vehicle.

---

## Stage 1: Foundations

### Parent Block: Robotics Mathematics
- **Block ID:** `block-robotics-math`
- **Type:** Core
- **Description:** The maths of position, motion and uncertainty.
- **Shared with:** robotics
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `3D transformations & coordinate spaces` | **Sub-block ID:** `concept-transformations-3d` | **Status:** Required | **Shared with:** 4 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Forward & inverse kinematics` | **Sub-block ID:** `concept-kinematics` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, robotics, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Modern C++
- **Block ID:** `block-modern-cpp`
- **Type:** Core
- **Description:** C++ as it is written today: safe, fast and expressive.
- **Shared with:** sysprog, compiler, hpc, gpu, perf, gamedev, graphics, robotics, quant, scicomp
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `RAII & smart pointers` | **Sub-block ID:** `concept-raii-smart-pointers` | **Status:** Required | **Shared with:** 5 other branches
  - `Move semantics` | **Sub-block ID:** `concept-move-semantics` | **Status:** Required | **Shared with:** 5 other branches
  - `Templates & concepts` | **Sub-block ID:** `concept-cpp-templates` | **Status:** Required | **Shared with:** 5 other branches
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Threads, atomics & futures` | **Sub-block ID:** `concept-cpp-concurrency` | **Status:** Required | **Shared with:** 5 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Machine Learning Fundamentals
- **Block ID:** `block-ml-fundamentals`
- **Type:** Core
- **Description:** What learning from data means and how it goes wrong.
- **Shared with:** ds, ml, dl, nlp, cv, mlops, bioinfo, quant, health, gis
- **Sub-blocks:**
  - `What machine learning is (and isn't)` | **Sub-block ID:** `concept-what-is-ml` | **Status:** Required | **Shared with:** 5 other branches
  - `Supervised vs unsupervised learning` | **Sub-block ID:** `concept-supervised-vs-unsupervised` | **Status:** Required | **Shared with:** 5 other branches
  - `Train, validation & test splits` | **Sub-block ID:** `concept-train-test-split` | **Status:** Required | **Shared with:** 5 other branches
  - `Overfitting & underfitting` | **Sub-block ID:** `concept-overfitting` | **Status:** Required | **Shared with:** 5 other branches
  - `Bias-variance trade-off` | **Sub-block ID:** `concept-bias-variance` | **Status:** Required | **Shared with:** 5 other branches
  - `scikit-learn` | **Sub-block ID:** `tool-scikit-learn` | **Status:** Required | **Shared with:** 5 other branches

---

## Stage 2: The Autonomy Stack

### Parent Block: Autonomous Vehicle Stack
- **Block ID:** `block-av-stack`
- **Type:** Core
- **Description:** How a self-driving system is organised.
- **Shared with:** auto
- **Sub-blocks:**
  - `The stack (perception, prediction, planning, control)` | **Sub-block ID:** `concept-av-stack-overview` | **Status:** Required
  - `Sensor fusion` | **Sub-block ID:** `concept-sensor-fusion` | **Status:** Required | **Shared with:** 1 other branch
  - `Cameras, radar & lidar` | **Sub-block ID:** `concept-av-sensors` | **Status:** Required

### Parent Block: ROS 2
- **Block ID:** `block-ros2`
- **Type:** Core
- **Description:** The standard software framework for robots.
- **Shared with:** robotics
- **Sub-blocks:**
  - `ROS 2` | **Sub-block ID:** `tool-ros2` | **Status:** Required | **Shared with:** 1 other branch
  - `Nodes, topics, services & actions` | **Sub-block ID:** `concept-nodes-topics-services` | **Status:** Required | **Shared with:** 1 other branch
  - `TF frames & URDF` | **Sub-block ID:** `concept-tf-urdf` | **Status:** Required | **Shared with:** 1 other branch
  - `Gazebo` | **Sub-block ID:** `tool-gazebo` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Simulation & Open Stacks
- **Block ID:** `block-av-simulation`
- **Type:** Core
- **Description:** Develop and test without a vehicle.
- **Sub-blocks:**
  - `CARLA` | **Sub-block ID:** `tool-carla` | **Status:** Required
  - `Autoware` | **Sub-block ID:** `tool-autoware` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-autonomous-beginner-projects`
- **Type:** Checkpoint
- **Description:** Drive a car around a CARLA town with a simple lane-following controller and log what it sees.

---

## Stage 3: Perception to Control

### Parent Block: Perception & Prediction
- **Block ID:** `block-av-perception`
- **Type:** Core
- **Description:** See the road and predict what others will do.
- **Sub-blocks:**
  - `Object detection (YOLO family, DETR)` | **Sub-block ID:** `concept-object-detection` | **Status:** Required | **Shared with:** 2 other branches
  - `Point clouds` | **Sub-block ID:** `concept-point-clouds` | **Status:** Required | **Shared with:** 2 other branches
  - `Bird's-eye-view perception` | **Sub-block ID:** `concept-bev-perception` | **Status:** Optional
  - `Motion prediction` | **Sub-block ID:** `concept-motion-prediction` | **Status:** Required

### Parent Block: Localisation & Mapping
- **Block ID:** `block-localization-mapping`
- **Type:** Core
- **Description:** Know where the robot is and what is around it.
- **Shared with:** robotics
- **Sub-blocks:**
  - `SLAM` | **Sub-block ID:** `concept-slam` | **Status:** Required | **Shared with:** 1 other branch
  - `Point clouds` | **Sub-block ID:** `concept-point-clouds` | **Status:** Required | **Shared with:** 2 other branches
  - `Sensor fusion` | **Sub-block ID:** `concept-sensor-fusion` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Motion Planning
- **Block ID:** `block-motion-planning`
- **Type:** Core
- **Description:** Find a safe path and follow it.
- **Shared with:** robotics
- **Sub-blocks:**
  - `Path planning (A*, RRT)` | **Sub-block ID:** `concept-path-planning` | **Status:** Required | **Shared with:** 1 other branch
  - `Trajectory generation & optimisation` | **Sub-block ID:** `concept-trajectory-optimization` | **Status:** Required | **Shared with:** 1 other branch
  - `Collision avoidance` | **Sub-block ID:** `concept-collision-avoidance` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Behaviour Planning
- **Block ID:** `block-behavior-planning-block`
- **Type:** Core
- **Description:** Decide what to do in traffic.
- **Sub-blocks:**
  - `Behaviour planning` | **Sub-block ID:** `concept-behavior-planning` | **Status:** Required
  - `HD maps` | **Sub-block ID:** `concept-hd-maps` | **Status:** Required

### Parent Block: Control Systems
- **Block ID:** `block-control-systems`
- **Type:** Core
- **Description:** Make a robot do what you command, smoothly.
- **Shared with:** robotics
- **Sub-blocks:**
  - `PID control` | **Sub-block ID:** `concept-pid-control` | **Status:** Required | **Shared with:** 1 other branch
  - `State estimation (Kalman filters)` | **Sub-block ID:** `concept-state-estimation` | **Status:** Required | **Shared with:** 1 other branch
  - `Model predictive control` | **Sub-block ID:** `concept-model-predictive-control` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-autonomous-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Build a modular stack in CARLA that detects vehicles, plans lane changes and follows the planned path.

---

## Stage 4: Safety & Validation

### Parent Block: Safety & Validation
- **Block ID:** `block-av-safety`
- **Type:** Core
- **Description:** Show the system is safe enough to deploy.
- **Sub-blocks:**
  - `ISO 26262 functional safety` | **Sub-block ID:** `concept-iso-26262` | **Status:** Required | **Shared with:** 1 other branch
  - `SOTIF (ISO 21448)` | **Sub-block ID:** `concept-sotif` | **Status:** Required
  - `Scenario-based testing & validation` | **Sub-block ID:** `concept-scenario-based-testing` | **Status:** Required

### Parent Block: Drones & End-to-End Driving
- **Block ID:** `block-autonomy-frontiers`
- **Type:** Optional
- **Description:** Other autonomous platforms and newer approaches.
- **Sub-blocks:**
  - `Drones & UAV autopilots (PX4, ArduPilot)` | **Sub-block ID:** `concept-drones-autopilots` | **Status:** Required
  - `End-to-end learned driving` | **Sub-block ID:** `concept-end-to-end-driving` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-autonomous-advanced-projects`
- **Type:** Checkpoint
- **Description:** Write a validation plan for one driving feature, with scenarios, metrics and simulation results that support a safety case.

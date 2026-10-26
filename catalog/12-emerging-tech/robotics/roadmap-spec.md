# Robotics Roadmap

*Shelf 12: Emerging Tech · branch `robotics` · prefix `robotics`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Maths and programming (Python and C++) come first; robots are geometry, probability and real-time code.
- ROS 2 and simulation come before hardware, so mistakes break virtual robots, not real ones.
- Sensing, control, localisation and planning follow the sense-plan-act loop every robot runs.
- Embedded hardware is linked from Shelf 9 for robots you build yourself.
- Robot learning is included because learned policies are now a major part of robotics.

---

## Stage 1: Foundations

### Parent Block: Robotics Mathematics
- **Block ID:** `block-robotics-math`
- **Type:** Core
- **Description:** The maths of position, motion and uncertainty.
- **Shared with:** autonomous
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `3D transformations & coordinate spaces` | **Sub-block ID:** `concept-transformations-3d` | **Status:** Required | **Shared with:** 4 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Forward & inverse kinematics` | **Sub-block ID:** `concept-kinematics` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, rl, mlops, air, pentest, malware, crypto, iot, autonomous, quantum, bioinfo, quant, health, gis, scicomp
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
- **Shared with:** sysprog, compiler, hpc, gpu, perf, gamedev, graphics, autonomous, quant, scicomp
- **Sub-blocks:**
  - `C++` | **Sub-block ID:** `tool-cpp` | **Status:** Required | **Shared with:** 9 other branches
  - `RAII & smart pointers` | **Sub-block ID:** `concept-raii-smart-pointers` | **Status:** Required | **Shared with:** 5 other branches
  - `Move semantics` | **Sub-block ID:** `concept-move-semantics` | **Status:** Required | **Shared with:** 5 other branches
  - `Templates & concepts` | **Sub-block ID:** `concept-cpp-templates` | **Status:** Required | **Shared with:** 5 other branches
  - `C++ STL (vector, set, map, priority_queue)` | **Sub-block ID:** `concept-cpp-stl` | **Status:** Required | **Shared with:** 6 other branches
  - `Threads, atomics & futures` | **Sub-block ID:** `concept-cpp-concurrency` | **Status:** Required | **Shared with:** 5 other branches
  - `Make & CMake` | **Sub-block ID:** `tool-make-cmake` | **Status:** Required | **Shared with:** 12 other branches

### Parent Block: Linux Administration
- **Block ID:** `block-linux-administration`
- **Type:** Core
- **Description:** Run and troubleshoot Linux servers with confidence.
- **Shared with:** devops, sre, plat, cloud, sysadmin, devsecops, pentest, soc, dfir, malware, re, cloudsec, netsec, cti, ot, sysprog, kernel, hpc, perf, bioinfo
- **Sub-blocks:**
  - `Linux for servers` | **Sub-block ID:** `tool-linux-server` | **Status:** Required | **Shared with:** 22 other branches
  - `Linux file system hierarchy` | **Sub-block ID:** `concept-linux-filesystem` | **Status:** Required | **Shared with:** 20 other branches
  - `Users, groups & permissions` | **Sub-block ID:** `concept-users-groups-permissions` | **Status:** Required | **Shared with:** 20 other branches
  - `Processes & services (systemd)` | **Sub-block ID:** `concept-processes-services-systemd` | **Status:** Required | **Shared with:** 20 other branches
  - `Package management (apt, dnf)` | **Sub-block ID:** `concept-package-management-linux` | **Status:** Required | **Shared with:** 20 other branches
  - `Shell scripting (Bash)` | **Sub-block ID:** `concept-shell-scripting` | **Status:** Required | **Shared with:** 20 other branches
  - `Logs & journald` | **Sub-block ID:** `concept-linux-logs` | **Status:** Required | **Shared with:** 20 other branches
  - `SSH & remote access` | **Sub-block ID:** `concept-ssh` | **Status:** Required | **Shared with:** 20 other branches

---

## Stage 2: Robot Software

### Parent Block: ROS 2
- **Block ID:** `block-ros2`
- **Type:** Core
- **Description:** The standard software framework for robots.
- **Shared with:** autonomous
- **Sub-blocks:**
  - `ROS 2` | **Sub-block ID:** `tool-ros2` | **Status:** Required | **Shared with:** 1 other branch
  - `Nodes, topics, services & actions` | **Sub-block ID:** `concept-nodes-topics-services` | **Status:** Required | **Shared with:** 1 other branch
  - `TF frames & URDF` | **Sub-block ID:** `concept-tf-urdf` | **Status:** Required | **Shared with:** 1 other branch
  - `Gazebo` | **Sub-block ID:** `tool-gazebo` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Sensors & Actuators
- **Block ID:** `block-sensors-actuators`
- **Type:** Core
- **Description:** How robots perceive and move.
- **Sub-blocks:**
  - `Sensors (IMU, lidar, cameras, encoders)` | **Sub-block ID:** `concept-robot-sensors` | **Status:** Required
  - `Motors & actuators` | **Sub-block ID:** `concept-motors-actuators` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-robotics-beginner-projects`
- **Type:** Checkpoint
- **Description:** Simulate a differential-drive robot in Gazebo with ROS 2 and drive it with keyboard and simple obstacle avoidance.

---

## Stage 3: Sense, Plan, Act

### Parent Block: Control Systems
- **Block ID:** `block-control-systems`
- **Type:** Core
- **Description:** Make a robot do what you command, smoothly.
- **Shared with:** autonomous
- **Sub-blocks:**
  - `PID control` | **Sub-block ID:** `concept-pid-control` | **Status:** Required | **Shared with:** 1 other branch
  - `State estimation (Kalman filters)` | **Sub-block ID:** `concept-state-estimation` | **Status:** Required | **Shared with:** 1 other branch
  - `Model predictive control` | **Sub-block ID:** `concept-model-predictive-control` | **Status:** Optional | **Shared with:** 1 other branch

### Parent Block: Localisation & Mapping
- **Block ID:** `block-localization-mapping`
- **Type:** Core
- **Description:** Know where the robot is and what is around it.
- **Shared with:** autonomous
- **Sub-blocks:**
  - `SLAM` | **Sub-block ID:** `concept-slam` | **Status:** Required | **Shared with:** 1 other branch
  - `Point clouds` | **Sub-block ID:** `concept-point-clouds` | **Status:** Required | **Shared with:** 2 other branches
  - `Sensor fusion` | **Sub-block ID:** `concept-sensor-fusion` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Motion Planning
- **Block ID:** `block-motion-planning`
- **Type:** Core
- **Description:** Find a safe path and follow it.
- **Shared with:** autonomous
- **Sub-blocks:**
  - `Path planning (A*, RRT)` | **Sub-block ID:** `concept-path-planning` | **Status:** Required | **Shared with:** 1 other branch
  - `Trajectory generation & optimisation` | **Sub-block ID:** `concept-trajectory-optimization` | **Status:** Required | **Shared with:** 1 other branch
  - `Collision avoidance` | **Sub-block ID:** `concept-collision-avoidance` | **Status:** Required | **Shared with:** 1 other branch

### Parent Block: Robot Perception
- **Block ID:** `block-robot-perception`
- **Type:** Core
- **Description:** Understand the world from sensor data.
- **Sub-blocks:**
  - `Image Processing` | **Sub-block ID:** `block-image-processing` | **Status:** Required | **Linked block** | **Shared with:** 1 other branch
  - `Object detection (YOLO family, DETR)` | **Sub-block ID:** `concept-object-detection` | **Status:** Required | **Shared with:** 2 other branches
  - `Depth & 3D perception` | **Sub-block ID:** `concept-depth-3d-perception` | **Status:** Required

### Parent Block: Manipulation
- **Block ID:** `block-manipulation`
- **Type:** Optional
- **Description:** Arms that grasp and move objects.
- **Sub-blocks:**
  - `Grasping` | **Sub-block ID:** `concept-grasping` | **Status:** Required
  - `MoveIt` | **Sub-block ID:** `tool-moveit` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-robotics-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Make a simulated robot map a room with SLAM, then navigate autonomously to goals you click on the map.

---

## Stage 4: Hardware & Learning

### Parent Block: Building Real Robots
- **Block ID:** `block-robot-hardware`
- **Type:** Core
- **Description:** Move from simulation to hardware.
- **Sub-blocks:**
  - `Microcontrollers` | **Sub-block ID:** `block-microcontrollers` | **Status:** Required | **Linked block** | **Shared with:** 3 other branches
  - `Real-time control loops` | **Sub-block ID:** `concept-real-time-control` | **Status:** Required
  - `Robot safety` | **Sub-block ID:** `concept-robot-safety` | **Status:** Required

### Parent Block: Robot Learning
- **Block ID:** `block-robot-learning`
- **Type:** Optional
- **Description:** Robots that learn skills from data.
- **Sub-blocks:**
  - `Imitation learning` | **Sub-block ID:** `concept-imitation-learning` | **Status:** Required
  - `Robotics & sim-to-real` | **Sub-block ID:** `concept-sim-to-real` | **Status:** Required | **Shared with:** 1 other branch
  - `Vision-language-action models` | **Sub-block ID:** `concept-vla-models` | **Status:** Required

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-robotics-advanced-projects`
- **Type:** Checkpoint
- **Description:** Build a small real robot that localises, plans and avoids obstacles, with the same code tested first in simulation.

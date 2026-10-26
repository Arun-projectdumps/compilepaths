# Reinforcement Learning Roadmap

*Shelf 5: Artificial Intelligence · branch `reinforcement-learning` · prefix `rl`*

Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. **Shared with** lists the other branches (on any shelf) that use the same ID. A sub-block marked **Linked block** reuses the ID of a whole parent block.

**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · Alternative = a valid other pick · Optional = extra, not counted toward progress.

## Why this order

- Probability and linear algebra come first; RL is built on expectations and Markov processes.
- Bandits and tabular methods come before deep RL, so value functions and policies are clear before neural networks hide them.
- Neural network basics are the shared block with Deep Learning.
- Tools and custom environments are core: most RL difficulty is in the environment and the reward, not the algorithm.
- RLHF is included because it is how today's language models are aligned.

---

## Stage 1: Foundations

### Parent Block: Python Programming
- **Block ID:** `block-python-programming`
- **Type:** Core
- **Description:** The main language of data and AI work.
- **Shared with:** da, ds, de, ae, ml, dl, nlp, cv, genai, aie, mlops, air, pentest, malware, crypto, iot, robotics, autonomous, quantum, bioinfo, quant, health, gis, scicomp
- **Sub-blocks:**
  - `Python` | **Sub-block ID:** `tool-python` | **Status:** Required | **Shared with:** 40 other branches
  - `Data types, control flow & functions` | **Sub-block ID:** `concept-python-basics` | **Status:** Required | **Shared with:** 24 other branches
  - `Lists, dicts, sets & tuples` | **Sub-block ID:** `concept-python-data-structures` | **Status:** Required | **Shared with:** 24 other branches
  - `Modules, packages & virtual environments (pip, uv)` | **Sub-block ID:** `concept-python-modules-packages` | **Status:** Required | **Shared with:** 24 other branches
  - `Files & error handling` | **Sub-block ID:** `concept-python-files-errors` | **Status:** Required | **Shared with:** 24 other branches
  - `Classes & OOP in Python` | **Sub-block ID:** `concept-python-oop` | **Status:** Required | **Shared with:** 24 other branches
  - `Jupyter notebooks` | **Sub-block ID:** `tool-jupyter` | **Status:** Required | **Shared with:** 24 other branches

### Parent Block: Mathematics for ML
- **Block ID:** `block-math-for-ml`
- **Type:** Core
- **Description:** The maths that machine learning is built on.
- **Shared with:** ds, ml, dl, cv, air, quant, scicomp
- **Sub-blocks:**
  - `Linear algebra` | **Sub-block ID:** `concept-linear-algebra` | **Status:** Required | **Shared with:** 13 other branches
  - `Calculus (derivatives & gradients)` | **Sub-block ID:** `concept-calculus-basics` | **Status:** Required | **Shared with:** 7 other branches
  - `Probability theory` | **Sub-block ID:** `concept-probability-theory` | **Status:** Required | **Shared with:** 10 other branches
  - `Optimization & gradient descent` | **Sub-block ID:** `concept-optimization-gradient-descent` | **Status:** Required | **Shared with:** 7 other branches

---

## Stage 2: RL Fundamentals

### Parent Block: RL Foundations
- **Block ID:** `block-rl-foundations`
- **Type:** Core
- **Description:** The framework: agents, environments and rewards.
- **Sub-blocks:**
  - `Markov decision processes` | **Sub-block ID:** `concept-mdps` | **Status:** Required
  - `Rewards, returns & discounting` | **Sub-block ID:** `concept-rewards-returns` | **Status:** Required
  - `Bellman equations` | **Sub-block ID:** `concept-bellman-equations` | **Status:** Required
  - `Exploration vs exploitation (bandits)` | **Sub-block ID:** `concept-exploration-exploitation` | **Status:** Required

### Parent Block: Tabular Methods
- **Block ID:** `block-tabular-rl`
- **Type:** Core
- **Description:** Exact solutions for small problems.
- **Sub-blocks:**
  - `Policy & value iteration` | **Sub-block ID:** `concept-policy-value-iteration` | **Status:** Required
  - `Monte Carlo & temporal-difference learning` | **Sub-block ID:** `concept-monte-carlo-td` | **Status:** Required
  - `Q-learning & SARSA` | **Sub-block ID:** `concept-q-learning-sarsa` | **Status:** Required

### Parent Block: Beginner Project Ideas
- **Block ID:** `checkpoint-rl-beginner-projects`
- **Type:** Checkpoint
- **Description:** Implement Q-learning from scratch for a grid world or FrozenLake, and plot how learning changes with exploration rate.

---

## Stage 3: Deep Reinforcement Learning

### Parent Block: Neural Networks
- **Block ID:** `block-neural-network-basics`
- **Type:** Core
- **Description:** How neural networks learn, from a single neuron to a deep network.
- **Shared with:** ds, ml, dl, nlp, cv, air
- **Sub-blocks:**
  - `Neurons, layers & activations` | **Sub-block ID:** `concept-neurons-layers-activations` | **Status:** Required | **Shared with:** 5 other branches
  - `Backpropagation` | **Sub-block ID:** `concept-backpropagation` | **Status:** Required | **Shared with:** 5 other branches
  - `Loss functions` | **Sub-block ID:** `concept-loss-functions` | **Status:** Required | **Shared with:** 5 other branches
  - `Optimizers (SGD, Adam)` | **Sub-block ID:** `concept-optimizers` | **Status:** Required | **Shared with:** 5 other branches
  - `Regularization (dropout, weight decay)` | **Sub-block ID:** `concept-regularization-dl` | **Status:** Required | **Shared with:** 5 other branches
  - `Batch & layer normalization` | **Sub-block ID:** `concept-batch-layer-norm` | **Status:** Required | **Shared with:** 5 other branches

### Parent Block: Deep Learning Framework
- **Block ID:** `block-dl-framework`
- **Type:** Choice
- **Description:** One framework to build and train models in.
- **Shared with:** ml, dl, nlp, cv, air
- **Sub-blocks:**
  - `PyTorch` | **Sub-block ID:** `tool-pytorch` | **Status:** Recommended | **Shared with:** 5 other branches
  - `TensorFlow / Keras` | **Sub-block ID:** `tool-tensorflow-keras` | **Status:** Alternative | **Shared with:** 5 other branches
  - `JAX` | **Sub-block ID:** `tool-jax` | **Status:** Optional | **Shared with:** 5 other branches
  - `Training loops & data loaders` | **Sub-block ID:** `concept-training-loops` | **Status:** Required | **Shared with:** 5 other branches
  - `Training on GPUs` | **Sub-block ID:** `concept-gpus-training` | **Status:** Required | **Shared with:** 6 other branches

### Parent Block: Deep RL Algorithms
- **Block ID:** `block-deep-rl`
- **Type:** Core
- **Description:** Combine RL with neural networks for large problems.
- **Sub-blocks:**
  - `Deep Q-networks (DQN)` | **Sub-block ID:** `concept-dqn` | **Status:** Required
  - `Policy gradients & REINFORCE` | **Sub-block ID:** `concept-policy-gradients` | **Status:** Required
  - `Actor-critic methods & PPO` | **Sub-block ID:** `concept-actor-critic-ppo` | **Status:** Required
  - `SAC & TD3` | **Sub-block ID:** `concept-sac-td3` | **Status:** Optional

### Parent Block: RL Tools & Environments
- **Block ID:** `block-rl-tools`
- **Type:** Core
- **Description:** Where agents are trained and tested.
- **Sub-blocks:**
  - `Gymnasium` | **Sub-block ID:** `tool-gymnasium` | **Status:** Required
  - `Stable-Baselines3` | **Sub-block ID:** `tool-stable-baselines3` | **Status:** Required
  - `Building custom environments` | **Sub-block ID:** `concept-custom-environments` | **Status:** Required
  - `Reward design & reward hacking` | **Sub-block ID:** `concept-reward-design` | **Status:** Required

### Parent Block: Intermediate Project Ideas
- **Block ID:** `checkpoint-rl-intermediate-projects`
- **Type:** Checkpoint
- **Description:** Train a PPO agent on a continuous-control task, then build your own environment and get an agent to solve it.

---

## Stage 4: Applications

### Parent Block: RL in the Real World
- **Block ID:** `block-rl-applications`
- **Type:** Core
- **Description:** Where RL is used today.
- **Sub-blocks:**
  - `RLHF & DPO` | **Sub-block ID:** `concept-rlhf-dpo` | **Status:** Required | **Shared with:** 3 other branches
  - `Game-playing agents` | **Sub-block ID:** `concept-game-playing-agents` | **Status:** Required
  - `Robotics & sim-to-real` | **Sub-block ID:** `concept-sim-to-real` | **Status:** Required | **Shared with:** 1 other branch
  - `Multi-agent RL` | **Sub-block ID:** `concept-multi-agent-rl` | **Status:** Optional
  - `Offline RL` | **Sub-block ID:** `concept-offline-rl` | **Status:** Optional

### Parent Block: Responsible AI
- **Block ID:** `block-responsible-ai`
- **Type:** Core
- **Description:** Build AI that is fair, explainable, private and safe.
- **Shared with:** ml, dl, nlp, cv, genai, aie, mlops, air
- **Sub-blocks:**
  - `Bias & fairness` | **Sub-block ID:** `concept-bias-fairness` | **Status:** Required | **Shared with:** 8 other branches
  - `Explainability (SHAP, LIME)` | **Sub-block ID:** `concept-explainability` | **Status:** Required | **Shared with:** 8 other branches
  - `Privacy & data protection in AI` | **Sub-block ID:** `concept-ai-privacy` | **Status:** Required | **Shared with:** 8 other branches
  - `AI regulation (EU AI Act, India's AI guidelines)` | **Sub-block ID:** `concept-ai-regulation` | **Status:** Required | **Shared with:** 9 other branches
  - `AI safety & alignment basics` | **Sub-block ID:** `concept-ai-safety-basics` | **Status:** Required | **Shared with:** 8 other branches

### Parent Block: Advanced Project Ideas
- **Block ID:** `checkpoint-rl-advanced-projects`
- **Type:** Checkpoint
- **Description:** Reproduce a published RL result, or train an agent in a simulator and test how well it transfers to a changed environment.

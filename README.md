# RL-CartPole-Project

## Project overview
This project explores Reinforcement Learning (RL) using the CartPole balancing tasks. The main goal is to understand RL concepts and train an agent using PPO (Proximal Policy Optimization) algorithm.

## Project Objectives
•Learn the fundamentals of Reinforcement Learning.
•Study and compare common RL algorithms.
•Understand PPO and policy networks.
•Create a custom CartPole environment using PyBullet.
•Implement observation, action, reward and termination logic.
•Visualize the environment using PyGame.
•Train a PPO agent using Stable-Baselines3.
•Document the development process and results.

### RL Loop
Reinforcement Learning (RL) is a type of machine learning where an agent learns by interacting with an environment. The agent observes the current situation, chooses an action, and receives a reward based on that action. The reward helps the agent understand whether its decision was good or bad. By repeating this process many times, the agent gradually learns how to achieve the best outcome.

The RL loop consists of four main components: the agent, environment, action, and reward. First, the agent observes the current state of the environment. Based on this information, it selects an action. The environment responds to the action and returns a reward along with a new state. This cycle continues until the task is completed or the episode ends.

A simple example is the CartPole balancing task. In this task, the agent controls a cart that can move left or right. The goal is to keep a pole balanced on top of the cart. If the pole remains upright, the agent receives a positive reward. If the pole falls, the episode ends. Through trial and error, the agent learns which actions help keep the pole balanced for the longest time
...

### RL Algorithm
Several reinforcement learning algorithms can be used to train an agent to make decisions. One of the simplest methods is Q-Learning, which stores expected rewards in a Q-table. The agent chooses actions based on these values and gradually learns the best action for each state. While Q-Learning works well for small problems, it becomes difficult to use when the number of possible states grows large.

Deep Q-Networks (DQN) improve upon Q-Learning by replacing the Q-table with a neural network. Instead of storing every state-action value directly, the network estimates them. This allows DQN to handle more complex environments with larger state spaces.

Proximal Policy Optimization (PPO) is a policy-based reinforcement learning algorithm and is widely used in robotics and control tasks. Unlike Q-Learning and DQN, PPO learns a policy directly rather than estimating action values. A policy network takes observations from the environment as input and determines which action should be taken. During training, the policy is updated using rewards received from the environment. PPO performs these updates gradually, which helps maintain stable learning and prevents large changes that could reduce performance.

PPO is commonly used for tasks such as robot control and balancing problems because of its stability and reliability. For the CartPole project, PPO is an appropriate choice because it can effectively learn how to keep the pole balanced through repeated interactions with the environment.
...

### Technologies Used

•Python 3.12

•Gymnasium

•Stable-Baselines3

•PyBullet

•PyGame

•NumPy

•Matplotlib

## Structure

RL_CartPole_Project/

│

├── simulation/

│  ├── load_cartpole.py

│  ├── cartpole_step.py

│ └──
  
custom_cartpole_env.py

│

├── training/

│  ├── train_ppo.py

│  └── test_ppo.py

│

├── visualization/

│   └── cartpole_visual.py
   
│

├── docs/

│  ├── daily_log.md

│  └── report.pdf

│

├── screenshots/

│

└── README.md

## Custom CartPole Environment
It includes a custom cartpole implementation using PyBullet.

## Observation Space
The environment returns:

•Cart position

•Cart velocity

•Pole angle

•Pole angular velocity

## Action Space
• Action 0 → Move Left

• Action 1 → Move Right

## Reward Function
+1 reward for each successful simulation step

## Episode Termination

The episode ends when:

•Cart position exceeds ±2.4

•Pole angle exceeds ±0.21 radians

•Maximum episode length reaches 500 steps

## PPO agent successfully trained


<img width="777" height="701" alt="image" src="https://github.com/user-attachments/assets/a5f90331-453d-49ca-aed1-286e7a5ac9ba" />


<img width="808" height="458" alt="image" src="https://github.com/user-attachments/assets/1e1e3fae-58ab-4de4-90ed-4bad0824430f" />

A PPO agent was successfully trained using Stable-Baselines3 in the CartPole environment. Training statistics such as policy loss, value loss and timestep progress were generated. Model serialization requires further investigation, but the reinforcement learning workflow and training process have been verified successfully.

<img width="790" height="625" alt="image" src="https://github.com/user-attachments/assets/18a70f5a-8072-4227-a331-1c40094796e8" />

## PyGame complete 2D
<img width="1152" height="851" alt="image" src="https://github.com/user-attachments/assets/73e8b104-a072-413e-ac30-60b19c102614" />


## PyBullet Implementation
Implemented features:

•Loading cartpole.urdf

•Reading joint information using getJointState()

•Advancing physics using stepSimulation()

•Applying left and right movement control

•Random-action demonstrations

•Environment testing

## PyGame Visualization

The CartPole simulation was visualized using PyGame.

Features:

•Real-time cart and pole rendering

•Keyboard control

Left Arrow = Move Left
Right Arrow = Move Right

•Reset functionality

## PPO Training

A PPO agent was trained using Stable-Baselines3.

Training configuration:

•Environment: CartPole-v1

•Policy: MlpPolicy

•Algorithm: PPO

•Training Steps: 10,000

Training completed successfully and produced learning statistics throughout the training process.

## Results
Completed Functionality

✅ CartPole environment setup

✅ PyBullet simulation

✅ Joint-state access using getJointState()

✅ Physics simulation using stepSimulation()

✅ Random-action controller

✅ Custom CartPole environment

✅ PyGame visualization

✅ PPO training using Stable-Baselines3

✅ Project documentation


## Conclusion

This project provided practical experience with Reinforcement Learning, PPO, PyBullet, and Gymnasium. A complete CartPole environment was developed, tested, visualized, and used for PPO training. The project demonstrates the full workflow from theoretical study and environment creation to simulation and reinforcement learning experimentation.

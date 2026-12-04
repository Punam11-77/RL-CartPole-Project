import pybullet as p
import pybullet_data
import numpy as np
import random


class CustomCartPole:

    def __init__(self):

        p.connect(p.DIRECT)

        p.setAdditionalSearchPath(
            pybullet_data.getDataPath()
        )

        self.cartpole = None
        self.max_steps = 500
        self.step_count = 0

        self.reset()

    def reset(self):

        if self.cartpole is not None:
            p.removeBody(self.cartpole)

        self.cartpole = p.loadURDF("cartpole.urdf")

        self.step_count = 0

        return self.get_observation()

    def get_observation(self):

        cart_state = p.getJointState(
            self.cartpole,
            0
        )

        pole_state = p.getJointState(
            self.cartpole,
            1
        )

        observation = np.array([
            cart_state[0],  # Cart Position
            cart_state[1],  # Cart Velocity
            pole_state[0],  # Pole Angle
            pole_state[1]   # Pole Angular Velocity
        ])

        return observation

    def step(self, action):

        velocity = -5

        if action == 1:
            velocity = 5

        p.setJointMotorControl2(
            bodyUniqueId=self.cartpole,
            jointIndex=0,
            controlMode=p.VELOCITY_CONTROL,
            targetVelocity=velocity,
            force=50
        )

        p.stepSimulation()

        self.step_count += 1

        observation = self.get_observation()

        reward = 1

        done = False

        cart_position = observation[0]
        pole_angle = observation[2]

        if abs(cart_position) > 2.4:
            done = True

        if abs(pole_angle) > 0.21:
            done = True

        if self.step_count >= self.max_steps:
            done = True

        return observation, reward, done


# -----------------------
# Testing
# -----------------------

env = CustomCartPole()

obs = env.reset()

print("Initial Observation:")
print(obs)

print("\nRunning Random Actions...\n")

for step in range(50):

    action = random.choice([0, 1])

    observation, reward, done = env.step(action)

    print(
        f"Step {step} | "
        f"Action={action} | "
        f"Observation={observation} | "
        f"Reward={reward} | "
        f"Done={done}"
    )

    if done:
        print("\nEpisode Finished")
        break

p.disconnect()

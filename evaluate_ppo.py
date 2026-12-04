import gymnasium as gym
from stable_baselines3 import PPO
import numpy as np

env = gym.make("CartPole-v1")

model = PPO.load("ppo_cartpole_model")

episode_rewards = []

for episode in range(20):

    obs, _ = env.reset()

    done = False
    total_reward = 0

    while not done:

        action, _ = model.predict(obs)

        obs, reward, terminated, truncated, _ = env.step(action)

        done = terminated or truncated

        total_reward += reward

    episode_rewards.append(total_reward)

    print(f"Episode {episode+1}: {total_reward}")

mean_reward = np.mean(episode_rewards)

print("\nMean Reward:", mean_reward)
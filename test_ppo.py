from stable_baselines3 import PPO

print("Loading model...")

model = PPO.load("ppo_cartpole_model")

print("Model loaded successfully!")
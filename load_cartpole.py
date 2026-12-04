import pybullet as p
import pybullet_data

p.connect(p.DIRECT)

p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

cartpole = p.loadURDF("cartpole.urdf")

print("CartPole loaded!")
print("CartPole ID:", cartpole)

p.disconnect()
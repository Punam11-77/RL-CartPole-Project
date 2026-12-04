import pybullet as p

client = p.connect(p.DIRECT)

print("PyBullet Connected!")

p.disconnect()
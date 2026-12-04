import pybullet as p
import pybullet_data
import random

p.connect(p.DIRECT)

p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

cartpole = p.loadURDF("cartpole.urdf")

for step in range(500):

    velocity = random.choice([-5, 5])

    p.setJointMotorControl2(
        cartpole,
        0,
        p.VELOCITY_CONTROL,
        targetVelocity=velocity,
        force=50
    )

    p.stepSimulation()

    cart_pos = p.getJointState(
        cartpole, 0
    )[0]

    pole_angle = p.getJointState(
        cartpole, 1
    )[0]

    print(
        f"{step}: Cart={cart_pos:.3f} Pole={pole_angle:.3f}"
    )

p.disconnect()
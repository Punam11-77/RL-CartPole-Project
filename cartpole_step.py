import pybullet as p
import pybullet_data

p.connect(p.DIRECT)

p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

cartpole = p.loadURDF("cartpole.urdf")

for i in range(200):

    p.setJointMotorControl2(
        bodyUniqueId=cartpole,
        jointIndex=0,
        controlMode=p.VELOCITY_CONTROL,
        targetVelocity=2,
        force=50
    )

    p.stepSimulation()

    cart_pos = p.getJointState(cartpole, 0)[0]
    pole_angle = p.getJointState(cartpole, 1)[0]

    print(
        f"Step {i} | Cart={cart_pos:.3f} | Pole={pole_angle:.3f}"
    )

p.disconnect()
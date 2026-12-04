import pygame
import pybullet as p
import pybullet_data
import math

# Pygame setup
pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("CartPole")

# PyBullet setup
p.connect(p.DIRECT)

p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

cartpole = p.loadURDF("cartpole.urdf")

clock = pygame.time.Clock()

running = True

while running:

    # Close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard control
    keys = pygame.key.get_pressed()

    if keys[pygame.K_r]:

     p.resetJointState(
        cartpole,
        0,
        targetValue=0
    )

    p.resetJointState(
        cartpole,
        1,
        targetValue=0
    )

    velocity = 0

    if keys[pygame.K_LEFT]:
        velocity = -5

    if keys[pygame.K_RIGHT]:
        velocity = 5

    p.setJointMotorControl2(
        bodyUniqueId=cartpole,
        jointIndex=0,
        controlMode=p.VELOCITY_CONTROL,
        targetVelocity=velocity,
        force=50
    )

    # Physics step
    p.stepSimulation()

    cart_pos = p.getJointState(cartpole, 0)[0]
    pole_angle = p.getJointState(cartpole, 1)[0]

    # Draw
    screen.fill((0, 0, 0))

    cart_x = int(WIDTH / 2 + cart_pos * 100)
    cart_y = 350

    # Cart
    pygame.draw.rect(
        screen,
        (255, 255, 255),
        (cart_x - 40, cart_y, 80, 40)
    )

    # Pole
    pole_length = 120

    pole_x = cart_x + pole_length * math.sin(pole_angle)
    pole_y = cart_y - pole_length * math.cos(pole_angle)

    pygame.draw.line(
        screen,
        (255, 0, 0),
        (cart_x, cart_y),
        (pole_x, pole_y),
        5
    )

    font = pygame.font.Font(None, 30)

    text = font.render(
        "LEFT/RIGHT = Move    R = Reset",
        True,
        (255, 255, 255)
    )

    screen.blit(text, (20, 20))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
p.disconnect()

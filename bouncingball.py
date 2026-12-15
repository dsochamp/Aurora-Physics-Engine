import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))


WHITE = (255, 255, 255)
BLUE = (50, 150, 255)


# Physics Constants

g = 500 # The Gravitational Force Constant
e = 0.8 # Ratio of the speed of the ball before and after a collision
friction = 0.9
dt = 0.05 # Time intervals to calculate at

x = WIDTH // 3
y = HEIGHT // 2
circle_radius = 10

clock = pygame.time.Clock()
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    vx = 10
    vy = 0.1

    vy += g * dt

    x += vx * dt

    y += vy * dt

    if (y + circle_radius) >= HEIGHT:
        y = HEIGHT - circle_radius
        vy = -vy * e # Gives the ball a littel nudge upwards once it hits the floor
        vx *= friction

        if abs(vy) < 0.15:
            vy = 0.0

        if vy == 0.0 and abs(vx) < 0.05:
            vx = 0.0 # To stop infinte bouncing

    circle_pos = (x, y)
        
    pygame.draw.circle(screen, BLUE, circle_pos, circle_radius)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()

sys.exit()
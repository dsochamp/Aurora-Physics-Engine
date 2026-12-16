import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))


WHITE = (255, 255, 255)
BLUE = (50, 150, 255)


# Physics Constants

g = 100 # The Gravitational Force Constant
e = 0.8 # Ratio of the speed of the ball before and after a collision
friction = 0.9
dt = 0.05 # Time intervals to calculate at
circle_radius = 10


clock = pygame.time.Clock()
running = True

class Ball:
    def __init__(self, x, y, vx, vy):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
    
    def apply_gravity(self):
        self.vy += g * dt  
        self.x += self.vx * dt   
        self.y += self.vy * dt

        if (self.y + circle_radius) >= HEIGHT:
            self.y = HEIGHT - circle_radius
            self.vy = -self.vy * e # Gives the ball a littel nudge upwards once it hits the floor
        
            if abs(self.vy) < 0.01:
                self.vy = 0.0
                self.vx *= friction
        
        
            if self.vy == 0.0 and abs(self.vx) < 0.05:
                self.vx = 0.0 # To stop infinte bouncing

    def move_ball(self):
        circle_pos = (self.x, self.y)    
        pygame.draw.circle(screen, BLUE, circle_pos, circle_radius)

balls = [
    Ball(400, 300, 10, 1)
]

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    balls[0].apply_gravity()
    balls[0].move_ball()

    pygame.display.flip()

    clock.tick(60)

pygame.quit()

sys.exit()
import pygame
import sys
import math

pygame.init()

WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))

BLACK = (0, 0, 0)
YELLOW = (255, 210, 50)
BLUE = (80, 170, 255)
GRAY = (60, 60, 80)
RED = (255, 0, 0)

G = 10000
dt = 0.05

class Planet:
    def __init__(self, x, y, vx, vy, mass, radius, color):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.mass = mass
        self.radius = radius
        self.color = color
        self.trail = []

    def apply_gravity(self, target):
        dx = target.x - self.x
        dy = target.y - self.y
        dist_sq = dx * dx + dy * dy
        dist = math.sqrt(dist_sq) # This is a formula for finding the distance between two points using Pythagoras Theorem

        if dist == 0:
            return False
        
        if dist < ((self.radius + target.radius) / 2):
            return False
        
        softening = 100 # This is a buffer so we don't divide by 0 because gravitational force is infinite when distance is 0
        force = (G * self.mass * target.mass) / (dist_sq + softening) # Gravitational force formula is G * (m1 * m2) / distance square
        
        fx = force * (dx / dist)
        fy = force * (dy / dist) # Maths stuff to convert the force vector into x and y directions
        
        self.vx += (fx / self.mass) * dt
        self.vy += (fy / self.mass) * dt
        return False

    def update(self):
        self.x += self.vx * dt
        self.y += self.vy * dt

        self.trail.append((int(self.x),(int(self.y))))
        if len(self.trail) > 300:
            self.trail.pop(0)

    def draw(self, surface):
        if len(self.trail) > 1:
            pygame.draw.lines(surface, GRAY, False, self.trail, 1) #More tails!

        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)

planets = [
    Planet(500, 400, 0, 0, 10, 50, BLUE),
    Planet(100, 200, 1, 10, 10, 50, YELLOW),
    Planet(600, 100, 0, 0, 50, 10, RED)
]

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for planet in planets:
        for other_planet in planets:
            if planet != other_planet:
                collided = planet.apply_gravity(other_planet)
                if collided:
                    running = False

    for planet in planets:
        planet.update()

    screen.fill(BLACK)
    for planet in planets:
        planet.draw(screen)


    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
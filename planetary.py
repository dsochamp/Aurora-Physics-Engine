import pygame
import sys
import math
import random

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

canvasHEIGHT = 4000
canvasWIDTH = 3200

canvas = pygame.Surface((canvasHEIGHT, canvasWIDTH)) 

font = pygame.font.SysFont(None, 48)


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
        dist_sq = (dx * dx) + (dy * dy)
        dist = math.sqrt(dist_sq) # This is a formula for finding the distance between two points using Pythagoras Theorem

        if dist == 0:
            return False
        
        if dist <= (self.radius + target.radius) or self.x == target.x and self.y == target.y:
            return "Merge"
        
        softening = 10 # This is a buffer so we don't divide by 0 because gravitational force is infinite when distance is 0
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

planets = []

totalplanets = int(input("How many planets would you like to simulate? "))

for i in range(totalplanets):
    mass = random.randint(1, 20)
    radius = int(mass / 1.2)
    planets.append(Planet(random.randint(1, canvasWIDTH), random.randint(1, canvasHEIGHT), int(random.randint(0, 10)), int(random.randint(0, 10)), mass, radius, (random.randint(20, 255), random.randint(20, 255), random.randint(20, 255))))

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
                if collided == "Merge":
                    planets.remove(other_planet)
                    planet.radius += other_planet.radius
                    planet.mass += other_planet.mass
                    planet.vx = ((planet.vx * planet.mass) + (other_planet.vx * other_planet.mass))/ (planet.mass + other_planet.mass)
                    planet.vy = ((planet.vy * planet.mass) + (other_planet.vy * other_planet.mass)) / (planet.mass + other_planet.mass)

    for planet in planets:
        planet.update()

    canvas.fill((0, 0, 0))

    screen.fill(BLACK)
    for planet in planets:
        planet.draw(canvas)

    pygame.transform.scale(canvas, (1000, 800), screen)
    
    clock.tick(60)
    text_surface = font.render(f"{round(clock.get_fps(), 0)} fps", True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(900, 700))
    screen.blit(text_surface, text_rect)

    pygame.display.flip()

pygame.quit()
sys.exit()
import pygame, sys, math, random, questionary, csv

WIDTH, HEIGHT = 1000, 800

BLACK = (0, 0, 0)
YELLOW = (255, 210, 50)
BLUE = (80, 170, 255)
GRAY = (60, 60, 80)
RED = (255, 0, 0)

G = 10000
dt = 0.05

canvasHEIGHT = 800
canvasWIDTH = 1000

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

        if self.x > WIDTH:
            self.x = 0
            self.trail = []
        elif self.x < 0:
            self.x = WIDTH
            self.trail = []
        elif self.y > HEIGHT:
            self.y = 0
            self.trail = []
        elif self.y < 0:
            self.y = HEIGHT
            self.trail = []
        else:
            self.trail.append((int(self.x),(int(self.y))))
            if len(self.trail) > 300:
                self.trail.pop(0)

    def draw(self, surface):
        if len(self.trail) > 1:
            pygame.draw.lines(surface, GRAY, False, self.trail, 1) #More tails!

        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.radius)


planets = []

orbitalselection = questionary.rawselect(
    "Which orbital simulation would you like to see?",
    choices=["Slingshot", "Center of Mass", "Figure Eight", "Double Binary", "Rogue Star", "Random", "Import"],
).ask()

if orbitalselection == "Random":
    totalplanets = int(input("How many planets would you like to simulate? "))

    for i in range(totalplanets):
        mass = random.randint(1, 20)
        radius = int(mass / 1.2)
        planets.append(Planet(random.randint(1, canvasWIDTH), random.randint(1, canvasHEIGHT), int(random.randint(0, 10)), int(random.randint(0, 10)), mass, radius, (random.randint(20, 255), random.randint(20, 255), random.randint(20, 255))))

elif orbitalselection == "Slingshot":
    planets = [
        # The slingshot giant
        Planet(150, 400, 25, 0, 60, 18, YELLOW),

        # Probes
        Planet(850, 220, -35, 0, 0.01, 4, BLUE),
        Planet(850, 260, -35, 0, 0.01, 4, (120, 220, 120)),
        Planet(850, 300, -35, 0, 0.01, 4, (200, 130, 255)),
    ]
elif orbitalselection == "Double Binary":
    planets = [
        Planet(280, 400, 0, -72.2, 20, 8, YELLOW),
        Planet(320, 400, 0, 27.48, 20, 8, RED),
        Planet(680, 400, 0, -27.48, 20, 8, BLUE),
        Planet(720, 400, 0, 72.2, 20, 8, (200, 130, 255)),
    ]
elif orbitalselection == "Rogue Star":
    planets = [
        # Home system
        Planet(500, 400, 0, 0, 40, 16, YELLOW),
        Planet(590, 400, 0, 66.63, 0.01, 5, BLUE),
        Planet(350, 400, 0, -51.63, 0.01, 6, (120, 220, 120)),
        Planet(500, 180, 42.64, 0, 0.01, 7, (200, 130, 255)),

        # Rogue star
        Planet(0, 80, 45, 0, 25, 14, RED),
    ]
elif orbitalselection == "Figure Eight":
    planets = [
        Planet(306, 448.62, 14.74, 13.67, 20, 10, YELLOW),
        Planet(694, 351.38, 14.74, 13.67, 20, 10, BLUE),
        Planet(500, 400, -29.49, -27.35, 20, 10, RED)
    ]
elif orbitalselection == "Center of Mass":
    planets = [
        # Stars
        Planet(473.33, 400, 0, -28.85, 40, 16, YELLOW),
        Planet(553.33, 400, 0, 57.69, 20, 12, RED),

        # Planets
        Planet(500, 620, -52.79, 0, 0.01, 5, BLUE),
        Planet(248.85, 255, 22.89, -39.64, 0.01, 6, (120, 220, 120)),
        Planet(820.43, 215, 20.21, 35.01, 0.01, 7, (200, 130, 255)),
    ]
elif orbitalselection == "Import":
    with open("data.csv", mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            planets.append(Planet(float(row[0]), float(row[1]), float(row[2]), float(row[3]), float(row[4]), float(row[5]), (float(row[6]), float(row[7]), float(row[8]))))

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))


canvas = pygame.Surface((canvasWIDTH, canvasHEIGHT)) 

font = pygame.font.SysFont(None, 48)


clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    new_planets = []

    to_remove = set()

    for planet in planets:
        if planet in to_remove:
            continue
        for other_planet in planets:
            if planet != other_planet and other_planet not in to_remove:
                collided = planet.apply_gravity(other_planet)
                if collided == "Merge":

                    dx = other_planet.x - planet.x
                    dy = other_planet.y - planet.y
                    dist = math.hypot(dx, dy)

                    if dist == 0:
                        nx, ny = 1.0, 0.0
                    else: 
                        nx, ny = dx / dist, dy / dist

                    perp_dirs = [(-ny, -nx), (ny, -nx)]

                    # Conversation of mass
                    total_mass = planet.mass + other_planet.mass

                    planet.vx = ((planet.vx * planet.mass) + (other_planet.vx * other_planet.mass)) / total_mass
                    planet.vy = ((planet.vy * planet.mass) + (other_planet.vy * other_planet.mass)) / total_mass

                    # Resulting planet takes 80% of the sum of the original two radii and 90% of the original two masses
                    planet.radius += (other_planet.radius * 0.8)
                    planet.mass += (other_planet.mass * 0.9)

                    speed = math.hypot(other_planet.vx - planet.vx, other_planet.vy - planet.vy)

                    # The momentum of the planet colliding into the current planet
                    relative = int((other_planet.mass * speed) / 100)

                    for i in range(relative):

                        px, py = perp_dirs[i % 2]

                        spawn_dist = planet.radius + random.randint(5, 15)

                        debris_x = other_planet.x + (px * spawn_dist)
                        debris_y = other_planet.y + (py * spawn_dist)

                        eject_speed = speed * random.uniform(0.3, 0.8)
                        debris_vx = planet.vx + (px * eject_speed)
                        debris_vy = planet.vy + (py * eject_speed)

                        frag_mass = max(0.1, (other_planet.mass * 0.1) / relative)
                        frag_radius = max(1, int((other_planet.radius * 0.2) / relative))
                        color = (random.randint(20, 255), random.randint(20, 255), random.randint(20, 255))

                        new_planets.append(Planet(debris_x, debris_y, debris_vx, debris_vy, frag_mass, frag_radius, color))

                    to_remove.add(other_planet)

    planets = [p for p in planets if p not in to_remove] + new_planets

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
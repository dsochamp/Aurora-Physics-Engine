import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))


WHITE = (255, 255, 255)
BLUE = (50, 150, 255)

circle_pos = (WIDTH // 2, HEIGHT // 2)
circle_radius = 50

clock = pygame.time.Clock()

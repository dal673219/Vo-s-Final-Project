import pygame
import random
import math
import sys

#Colors
sky_blue = (135, 206, 234)
gray = (130, 130, 130)
black = (20, 20, 20)
orange = (230, 110, 25)
dark_orange = (180, 65, 10)

#Physics inputs
power = 50
angle = 45
gravity = 9.81
scale = 4

#Simulation Speed
sim_speed = 1

def main():
    pygame.init()

    width = 800
    height = 600
    pygame.display.set_caption("BasketBall Game")
    screen = pygame.display.set_mode((width, height))

    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 28)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill('Green')
        pygame.display.flip()
    pygame.quit()

if __name__ == "__main__":
    main()
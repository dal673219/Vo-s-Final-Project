import pygame
import random
import math
import sys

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
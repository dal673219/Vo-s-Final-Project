import pygame
import random
import math

def main():
    pygame.init()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running == False
    pygame.quit()

if __name__ == "__main__":
    main()
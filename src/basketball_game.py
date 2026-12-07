import pygame
import random
import math
import sys

pygame.init()

#Screen Settings
width = 800
height = 600
pygame.display.set_caption("BasketBall Game")
screen = pygame.display.set_mode((width, height))

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 28)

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

class Basketball:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius

    def draw(self, surface):
        x = int(self.x)
        y = int(self.y)
        r = self.radius

        pygame.draw.circle(surface, orange, (x,y), r)
        pygame.draw.circle(surface, black, (x,y), r, 2)
        pygame.draw.line(surface, black,(x, y - r), (x, y + r), 2)
        pygame.draw.line(surface, black,(x - r, y), (x + r, y), 2)
        
        left_points = []
        for i in range(41):
            t = i / 40
            px = x - r * 0.87 + r * 0.55 * math.sin(math.pi * t)
            py = y - r * 0.5 + r * t
            left_points.append((int(px), int(py)))
        pygame.draw.lines(surface, black, False, left_points, 2)

        right_points = []
        for i in range(41):
            t = i / 40
            px = x + r * 0.87 - r * 0.55 * math.sin(math.pi * t)
            py = y - r * 0.5 + r * t
            right_points.append((int(px), int(py)))
        pygame.draw.lines(surface, black, False, right_points, 2)
        pygame.draw.circle(surface, (255, 175, 80), (x - 5, y - 6),4)

    def update_position(self, x, y):
        self.x = x
        self.y = y

def draw_text(text, x, y, color=black):

    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def main():
    global ball_x, ball_y, running_simulation, power, angle, time

    basketball = Basketball(50, 485, 15)
    ball_x = 50
    ball_y = 485
    time = 0
    running = True
    running_simulation = False

    def reset_simulation():
        global time, ball_x, ball_y, running_simulation
        time = 0
        ball_x = 50
        ball_y = 485
        basketball.update_position(ball_x, ball_y)
        running_simulation = False
    
    while running:
        dt = clock.tick(60) / 1000
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:

                # Increase power
                if event.key == pygame.K_UP:
                    power += 5
                    reset_simulation()

                # Decrease power
                if event.key == pygame.K_DOWN:
                    power = max(5, power - 5)
                    reset_simulation()

                # Increase angle
                if event.key == pygame.K_RIGHT:
                    angle = min(90, angle + 5)
                    reset_simulation()

                # Decrease angle
                if event.key == pygame.K_LEFT:
                    angle = max(0, angle - 5)
                    reset_simulation()

                # Throw basketball
                if event.key == pygame.K_SPACE:
                    reset_simulation()
                    running_simulation = True

                # Reset
                if event.key == pygame.K_r:
                    reset_simulation()
        if running_simulation:

            time += dt * sim_speed

            radians = math.radians(angle)

            velocity_x = power * math.cos(radians)
            velocity_y = power * math.sin(radians)

            distance_x = velocity_x * time

            distance_y = (velocity_y * time - 0.5 * gravity * time**2)

            ball_x = 50 + distance_x * scale
            ball_y = 485 - distance_y * scale

            # Ground collision
            if ball_y >= 485:
                reset_simulation()

            # Screen boundaries
            elif ball_x > width or ball_y < 0:
                reset_simulation()

            basketball.update_position(ball_x, ball_y)

        #Screen Draw
        screen.fill(sky_blue)
        pygame.draw.rect(screen, gray,(0, 502, width, height - 502))
        pygame.draw.line(screen, black, (0, 500), (width, 500), 4)
        basketball.draw(screen)
        pygame.display.flip()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
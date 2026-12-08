import pygame
import random
import math
import sys

pygame.init()

# Screen Settings
width = 800
height = 600
pygame.display.set_caption("Randomizer BasketBall Game")
screen = pygame.display.set_mode((width, height))

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 28)

# Colors
sky_blue = (135, 206, 234)
gray = (130, 130, 130)
dark_gray=(80, 80, 80)
black = (20, 20, 20)
orange = (230, 110, 25)
dark_orange = (180, 65, 10)
white = (255, 255, 255)
confetti_colors = [
    (255, 50, 50),     # Red
    (50, 255, 50),     # Green
    (50, 100, 255),    # Blue
    (255, 230, 50),    # Yellow
    (180, 50, 255),    # Purple
    (255, 100, 200)    # Pink
]

# Physics inputs
power = 50
angle = 45
gravity = 9.81
scale = 4

# Simulation Speed
sim_speed = 2.5

class Basketball:
    def __init__(self, x, y, radius=20):
        self.x = x
        self.y = y
        self.radius = radius
        self.name = "Basketball"
        self.power_multiplier = 1.0
        self.bounce = 0.65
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

class TennisBall:
    def __init__(self, x, y, radius=10):
        self.x = x
        self.y = y
        self.radius = radius
        self.name = "Tennis Ball"
        self.power_multiplier = 1.5
        self.bounce = 0.85
    def draw(self, surface):
        x = int(self.x)
        y = int(self.y)
        r = self.radius
        pygame.draw.circle(surface, (195, 220, 55), (x, y), r)
        pygame.draw.circle(surface, (100, 120, 30), (x, y), r, 1)
        left_points = []
        right_points = []
        for i in range(41):
            t = i / 40
            py = y - r * 0.8 + r * 1.6 * t
            left_x = x - r * 0.6 + r * 0.4 * math.sin(math.pi * t)
            right_x = x + r * 0.6 - r * 0.4 * math.sin(math.pi * t)
            left_points.append((int(left_x), int(py)))
            right_points.append((int(right_x), int(py)))
        pygame.draw.lines(surface, (255, 255, 255),
                          False, left_points, 2)
        pygame.draw.lines(surface, (255, 255, 255),
                          False, right_points, 2)
        
    def update_position(self, x, y):
        self.x = x
        self.y = y

class BowlingBall:
    def __init__(self, x, y, radius=18):
        self.x = x
        self.y = y
        self.radius = radius
        self.name = "Bowling Ball"
        self.power_multiplier = 0.6
        self.bounce = 0.25
    def draw(self, surface):
        x = int(self.x)
        y = int(self.y)
        r = self.radius
        pygame.draw.circle(surface, (45, 45, 65), (x, y), r)
        pygame.draw.circle(surface, (15, 15, 20), (x, y), r, 2)
        pygame.draw.ellipse(surface, (95, 95, 115),
            (x - r * 0.65, y - r * 0.7, r * 0.7, r * 0.3))
        hole_radius = max(2, int(r * 0.13))
        pygame.draw.circle(surface, (10, 10, 15),
            (int(x - r * 0.2), int(y - r * 0.4)), hole_radius)
        pygame.draw.circle(surface, (10, 10, 15),
            (int(x + r * 0.2), int(y - r * 0.4)),hole_radius)
        pygame.draw.circle(surface, (10, 10, 15),
            (x, int(y + r * 0.1)), hole_radius + 1)
    def update_position(self, x, y):
        self.x = x
        self.y = y

class Confetti:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        # Random movement
        self.velocity_x = random.uniform(-180, 180)
        self.velocity_y = random.uniform(-300, -80)
        # Random appearance
        self.color = random.choice(confetti_colors)
        self.size = random.randint(3, 7)
        # Duration in seconds
        self.lifetime = random.uniform(1.5, 2.5)
    def update(self, dt):
        # Gravity
        self.velocity_y += 200 * dt
        # Update position
        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt
        # Decrease remaining lifetime
        self.lifetime -= dt
    def draw(self, surface):
        pygame.draw.rect(surface,self.color,
            (int(self.x), int(self.y),
             self.size, self.size))
        
def draw_text(text, x, y, color=black):
    image = font.render(text, True, color)
    screen.blit(image, (x, y))

def draw_arrow(surface, color, start, end, width=3):
    pygame.draw.line(surface, color, start, end, width)
    arrow_angle = math.atan2(end[1] - start[1], end[0] - start[0])
    arrow_length = 12
    arrow_angle_size = math.pi / 6
    left = (end[0] - arrow_length * math.cos(arrow_angle - arrow_angle_size),
        end[1] - arrow_length * math.sin(arrow_angle - arrow_angle_size))
    right = (end[0] - arrow_length * math.cos(arrow_angle + arrow_angle_size),
        end[1] - arrow_length * math.sin(arrow_angle + arrow_angle_size))

    pygame.draw.polygon(surface, color, [end, left, right])

def draw_hoop(surface):
    # Vertical support pole
    pygame.draw.rect(surface, dark_gray, (720, 320, 15, 180))
    # Horizontal support connecting pole to backboard
    pygame.draw.rect(surface, dark_gray, (685, 330, 50, 12))
    # Backboard
    pygame.draw.rect(surface, white, (680, 300, 12, 100))
    pygame.draw.rect(surface, black,(680, 300, 12, 100),3)
    # Rim
    pygame.draw.line( surface, orange, (620, 365), (680, 365),5)
    # Net
    pygame.draw.line(surface, white, (625, 370), (635, 415),2)
    pygame.draw.line(surface, white, (675, 370),(665, 415), 2)
    pygame.draw.line(surface, white, (635, 415), (665, 415),2)
    pygame.draw.line(surface, white, (635, 370), (665, 370),2)
    pygame.draw.line(surface, white, (635, 370), (650, 415), 2)
    pygame.draw.line(surface, white, (665, 370), (650, 415), 2)

def main():
    global ball_x, ball_y, running_simulation, power, angle, time

    score = 0
    shots = 0
    shot_scored = False
    time_limit = 60
    time_remaining = time_limit
    game_over = False
    confetti_particles = []
    backboard = pygame.Rect(680, 300, 12, 100)
    left_rim = (620, 365)
    right_rim = (680, 365)
    rim_radius = 4
    bounce = 0.65
    velocity_x = 0
    velocity_y = 0
    ball_x = 50
    ball_y = 500
    ball = random.choice([Basketball, TennisBall, BowlingBall])(ball_x, ball_y)
    ball_y = 500 - ball.radius
    ball.update_position(ball_x, ball_y)
    time = 0
    running = True
    running_simulation = False
    def reset_simulation():
        global time, ball_x, ball_y, running_simulation
        nonlocal ball, velocity_x, velocity_y, shot_scored
        time = 0
        ball_x = 50
        # Randomly select a new ball
        ball = random.choice([Basketball, TennisBall, BowlingBall])(ball_x, 500)
        # Position the ball on the ground
        ball_y = 500 - ball.radius
        ball.update_position(ball_x, ball_y)
        # Reset physics
        velocity_x = 0
        velocity_y = 0
        shot_scored = False
        running_simulation = False

    def restart_game():
        nonlocal score, shots, time_remaining, game_over
        score = 0
        shots = 0
        time_remaining = time_limit
        game_over = False
        confetti_particles.clear()
        reset_simulation()
    while running:
        dt = clock.tick(60) / 1000
        if not game_over:
            time_remaining = max(0, time_remaining - dt)
            if time_remaining <= 0:
                game_over = True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and not running_simulation:
                # Increase power
                if event.key == pygame.K_RIGHT and not running_simulation:
                    power += 5
                # Decrease power
                if event.key == pygame.K_LEFT and not running_simulation:
                    power = max(5, power - 5)
                # Increase angle
                if event.key == pygame.K_UP and not running_simulation:
                    angle = min(90, angle + 5)
                # Decrease angle
                if event.key == pygame.K_DOWN and not running_simulation:
                    angle = max(0, angle - 5)
                # Throw basketball
                if event.key == pygame.K_SPACE and not running_simulation and not game_over:
                    radians = math.radians(angle)
                    effective_power = power * ball.power_multiplier
                    velocity_x = effective_power * math.cos(radians) * scale
                    velocity_y = -effective_power * math.sin(radians) * scale
                    shot_scored = False
                    shots += 1
                    running_simulation = True
                if event.key == pygame.K_r:
                    if game_over:
                        restart_game()
        if running_simulation and not game_over:
            step = dt * sim_speed
            prev_ball_x = ball_x
            prev_ball_y = ball_y
            r = ball.radius
            bounce = ball.bounce
            velocity_y += gravity * scale * step
            ball_x += velocity_x * step
            ball_y += velocity_y * step
            ball.update_position(ball_x, ball_y)
            # Detect successful shots
            if not shot_scored and velocity_y > 0:
                if prev_ball_y < 365 <= ball_y:
                    fraction = (365 - prev_ball_y) / (ball_y - prev_ball_y)
                    crossing_x = prev_ball_x + fraction * (ball_x - prev_ball_x)
                    if 620 + r + rim_radius < crossing_x < 680 - r - rim_radius:
                        score += 2
                        shot_scored = True
                        for i in range(100):
                            confetti_particles.append(Confetti(650, 365))
                        reset_simulation()
                        continue
            # Backboard Collision
            # Collision boundaries accounting for ball radius
            left = backboard.left - r
            right = backboard.right + r
            top = backboard.top - r
            bottom = backboard.bottom + r
            # Collision with the front of the backboard
            if velocity_x > 0 and prev_ball_x <= left <= ball_x:
                fraction = (left - prev_ball_x) / (ball_x - prev_ball_x)
                collision_y = prev_ball_y + fraction * (ball_y - prev_ball_y)
                if top <= collision_y <= bottom:
                    ball_x = left
                    ball_y = collision_y
                    velocity_x = -abs(velocity_x) * bounce
            # Collision with the back of the backboard
            elif velocity_x < 0 and prev_ball_x >= right >= ball_x:
                fraction = (right - prev_ball_x) / (ball_x - prev_ball_x)
                collision_y = prev_ball_y + fraction * (ball_y - prev_ball_y)
                if top <= collision_y <= bottom:
                    ball_x = right
                    ball_y = collision_y
                    velocity_x = abs(velocity_x) * bounce
            # Collision with the top of the backboard
            if velocity_y > 0 and prev_ball_y <= top <= ball_y:
                fraction = (top - prev_ball_y) / (ball_y - prev_ball_y)
                collision_x = prev_ball_x + fraction * (ball_x - prev_ball_x)
                if left <= collision_x <= right:
                    ball_x = collision_x
                    ball_y = top
                    velocity_y = -abs(velocity_y) * bounce
            # Collision with the bottom of the backboard
            elif velocity_y < 0 and prev_ball_y >= bottom >= ball_y:
                fraction = (bottom - prev_ball_y) / (ball_y - prev_ball_y)
                collision_x = prev_ball_x + fraction * (ball_x - prev_ball_x)
                if left <= collision_x <= right:
                    ball_x = collision_x
                    ball_y = bottom
                    velocity_y = abs(velocity_y) * bounce
            # Rim Collision
            for rim_x, rim_y in [left_rim, right_rim]:
                dx = ball_x - rim_x
                dy = ball_y - rim_y
                distance = math.hypot(dx, dy)
                minimum_distance = r + rim_radius
                if 0 < distance < minimum_distance:
                    nx = dx / distance
                    ny = dy / distance
                    ball_x = rim_x + nx * minimum_distance
                    ball_y = rim_y + ny * minimum_distance
                    dot = velocity_x * nx + velocity_y * ny
                    if dot < 0:
                        velocity_x -= (1 + bounce) * dot * nx
                        velocity_y -= (1 + bounce) * dot * ny
            # Ground collision
            if ball_y >= 500 - ball.radius and velocity_y > 0:
                reset_simulation()
            # Screen boundaries
            elif ball_x > width or ball_y < 0:
                reset_simulation()
            ball.update_position(ball_x, ball_y)
        # Update confetti particles
        for particle in confetti_particles:
            particle.update(dt)
        # Remove expired particles
        confetti_particles = [particle for particle in confetti_particles
            if particle.lifetime > 0]
        # Screen Draw
        screen.fill(sky_blue)
        pygame.draw.rect(screen, gray,(0, 502, width, height - 502))
        pygame.draw.line(screen, black, (0, 500), (width, 500), 4)
        draw_hoop(screen)
        ball.draw(screen)
        for particle in confetti_particles:
            particle.draw(screen)
        if not running_simulation:
            radians = math.radians(angle)
            # Arrow length changes with power
            arrow_length = power * ball.power_multiplier * 1.2
            # Calculate arrow endpoint
            arrow_end = (int(ball_x + arrow_length * math.cos(radians)),
                int(ball_y - arrow_length * math.sin(radians)))
            # Draw directional arrow
            draw_arrow(screen, black, (int(ball_x), int(ball_y)), arrow_end,3)
        # Power & Angle Display
        draw_text("Ramdomizer Basketball Game", 280, 25)
        draw_text(f"Power: {power} m/s", 30, 80)
        draw_text(f"Angle: {angle} degrees", 30, 115)
        # Scoreboard
        draw_text(f"Score: {score}", 650, 30)
        draw_text(f"Shots: {shots}", 650, 65)
        draw_text(f"Time: {math.ceil(time_remaining)}s", 650, 100)
        if game_over:
            draw_text("GAME OVER!", 300, 250)
            draw_text(f"Final Score: {score}", 300, 285)
            draw_text("Press R to Play Again", 300, 355)
        # Manual Guide
        draw_text("UP/DOWN = Change Angle", 30, 160)
        draw_text("LEFT/RIGHT = Change Power", 30, 190)
        draw_text("SPACE = Throw Basketball", 30, 220)
        pygame.display.flip()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
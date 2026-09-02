import pygame
import random
import sys
import math

# =========================
# INITIALIZATION
# =========================
pygame.init()

WIDTH, HEIGHT = 1000, 700
CELL = 25
FPS = 12

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("EXTREME SNAKE - Ultimate Edition")

clock = pygame.time.Clock()

# Fonts
FONT_BIG = pygame.font.Font(None, 70)
FONT_MEDIUM = pygame.font.Font(None, 42)
FONT_SMALL = pygame.font.Font(None, 28)

# =========================
# COLORS
# =========================
BLACK = (10, 10, 18)
WHITE = (245, 245, 245)
GREEN = (50, 220, 100)
DARK_GREEN = (20, 120, 60)
RED = (240, 60, 70)
YELLOW = (255, 220, 50)
BLUE = (60, 160, 255)
PURPLE = (180, 80, 255)
ORANGE = (255, 140, 40)
GRAY = (80, 80, 95)

# =========================
# GAME VARIABLES
# =========================
snake = []
direction = (1, 0)
next_direction = (1, 0)

food = None
gold_food = None
powerup = None
obstacles = []

score = 0
level = 1
high_score = 0

game_over = False
paused = False

power_type = None
power_timer = 0

particles = []

# =========================
# FUNCTIONS
# =========================

def grid_position():
    x = random.randrange(1, WIDTH // CELL - 1) * CELL
    y = random.randrange(3, HEIGHT // CELL - 1) * CELL
    return x, y


def reset_game():
    global snake, direction, next_direction
    global food, gold_food, powerup
    global score, level, game_over, paused
    global power_type, power_timer, obstacles

    snake = [
        (500, 350),
        (475, 350),
        (450, 350),
        (425, 350)
    ]

    direction = (1, 0)
    next_direction = (1, 0)

    score = 0
    level = 1

    game_over = False
    paused = False

    power_type = None
    power_timer = 0

    obstacles = create_obstacles(1)

    food = create_food()
    gold_food = None
    powerup = None


def create_food():
    while True:
        position = grid_position()

        if position not in snake and position not in obstacles:
            return position


def create_obstacles(current_level):
    result = []

    count = 5 + current_level * 3

    for _ in range(count):
        position = grid_position()

        if position not in snake:
            result.append(position)

    return result


def create_powerup():
    types = ["shield", "speed", "double", "slow"]
    return random.choice(types)


def draw_text(text, font, color, x, y, center=False):
    surface = font.render(text, True, color)

    if center:
        rect = surface.get_rect(center=(x, y))
        screen.blit(surface, rect)
    else:
        screen.blit(surface, (x, y))


def draw_background():
    screen.fill(BLACK)

    # Grid
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, (20, 20, 30), (x, 60), (x, HEIGHT))

    for y in range(60, HEIGHT, CELL):
        pygame.draw.line(screen, (20, 20, 30), (0, y), (WIDTH, y))


def draw_header():
    pygame.draw.rect(screen, (15, 15, 25), (0, 0, WIDTH, 60))

    draw_text(
        f"SCORE: {score}",
        FONT_SMALL,
        WHITE,
        20,
        18
    )

    draw_text(
        f"LEVEL: {level}",
        FONT_SMALL,
        YELLOW,
        220,
        18
    )

    draw_text(
        f"HIGH SCORE: {high_score}",
        FONT_SMALL,
        BLUE,
        400,
        18
    )

    if power_type:
        draw_text(
            f"POWER: {power_type.upper()}",
            FONT_SMALL,
            PURPLE,
            720,
            18
        )


def draw_snake():
    for i, segment in enumerate(snake):

        if i == 0:
            color = GREEN
        else:
            color = DARK_GREEN

        rect = pygame.Rect(
            segment[0] + 2,
            segment[1] + 2,
            CELL - 4,
            CELL - 4
        )

        pygame.draw.rect(screen, color, rect, border_radius=7)

        # Eyes
        if i == 0:
            x, y = segment

            pygame.draw.circle(
                screen,
                WHITE,
                (x + 8, y + 8),
                4
            )

            pygame.draw.circle(
                screen,
                WHITE,
                (x + 17, y + 8),
                4
            )

            pygame.draw.circle(
                screen,
                BLACK,
                (x + 8, y + 8),
                2
            )

            pygame.draw.circle(
                screen,
                BLACK,
                (x + 17, y + 8),
                2
            )


def draw_food():
    if food:
        x, y = food

        pygame.draw.circle(
            screen,
            RED,
            (x + CELL // 2, y + CELL // 2),
            CELL // 2 - 2
        )

        pygame.draw.circle(
            screen,
            YELLOW,
            (x + 8, y + 7),
            3
        )


def draw_gold_food():
    if gold_food:
        x, y = gold_food

        pygame.draw.circle(
            screen,
            YELLOW,
            (x + CELL // 2, y + CELL // 2),
            CELL // 2
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (x + 9, y + 8),
            4
        )


def draw_powerup():
    if powerup:
        x, y = powerup

        pygame.draw.circle(
            screen,
            PURPLE,
            (x + CELL // 2, y + CELL // 2),
            CELL // 2
        )

        draw_text(
            "P",
            FONT_SMALL,
            WHITE,
            x + 8,
            y + 2
        )


def draw_obstacles():
    for x, y in obstacles:

        rect = pygame.Rect(
            x + 2,
            y + 2,
            CELL - 4,
            CELL - 4
        )

        pygame.draw.rect(
            screen,
            GRAY,
            rect,
            border_radius=4
        )


def add_particles(position):
    x, y = position

    for _ in range(10):

        particles.append({
            "x": x + CELL // 2,
            "y": y + CELL // 2,
            "dx": random.uniform(-3, 3),
            "dy": random.uniform(-3, 3),
            "life": 20
        })


def update_particles():

    for particle in particles[:]:

        particle["x"] += particle["dx"]
        particle["y"] += particle["dy"]
        particle["life"] -= 1

        if particle["life"] <= 0:
            particles.remove(particle)


def draw_particles():

    for particle in particles:

        pygame.draw.circle(
            screen,
            YELLOW,
            (
                int(particle["x"]),
                int(particle["y"])
            ),
            3
        )


def increase_level():

    global level, obstacles

    new_level = score // 100 + 1

    if new_level > level:

        level = new_level

        obstacles = create_obstacles(level)


def move_snake():

    global snake, food, gold_food, powerup
    global score, game_over, power_type
    global power_timer, high_score

    head_x, head_y = snake[0]

    dx, dy = next_direction

    new_head = (
        head_x + dx * CELL,
        head_y + dy * CELL
    )

    # Wall collision
    if (
        new_head[0] < 0
        or new_head[0] >= WIDTH
        or new_head[1] < 60
        or new_head[1] >= HEIGHT
    ):

        if power_type != "shield":
            game_over = True
            return

    # Obstacle collision
    if new_head in obstacles:

        if power_type != "shield":
            game_over = True
            return

    # Self collision
    if new_head in snake[:-1]:

        if power_type != "shield":
            game_over = True
            return

    snake.insert(0, new_head)

    ate_food = new_head == food

    ate_gold = gold_food and new_head == gold_food

    ate_power = powerup and new_head == powerup

    if ate_food:

        score += 10
        add_particles(food)

        food = create_food()

        if random.random() < 0.15:
            gold_food = create_food()

        if random.random() < 0.20:
            powerup = create_food()

    elif ate_gold:

        score += 50
        add_particles(gold_food)

        gold_food = None

    elif ate_power:

        power_type = create_powerup()
        power_timer = 100

        powerup = None

    else:

        snake.pop()

    if power_timer > 0:

        power_timer -= 1

        if power_timer <= 0:
            power_type = None

    increase_level()

    if score > high_score:
        high_score = score


def handle_power_effects():

    global FPS

    FPS = 12 + level

    if power_type == "speed":
        FPS += 6

    elif power_type == "slow":
        FPS = max(6, FPS - 5)


def game_over_screen():

    draw_background()

    draw_text(
        "GAME OVER",
        FONT_BIG,
        RED,
        WIDTH // 2,
        230,
        center=True
    )

    draw_text(
        f"Score: {score}",
        FONT_MEDIUM,
        WHITE,
        WIDTH // 2,
        320,
        center=True
    )

    draw_text(
        f"Level: {level}",
        FONT_MEDIUM,
        YELLOW,
        WIDTH // 2,
        365,
        center=True
    )

    draw_text(
        "Press ENTER to Restart",
        FONT_SMALL,
        WHITE,
        WIDTH // 2,
        450,
        center=True
    )

    draw_text(
        "Press ESC to Exit",
        FONT_SMALL,
        GRAY,
        WIDTH // 2,
        490,
        center=True
    )


def pause_screen():

    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(170)
    overlay.fill(BLACK)

    screen.blit(overlay, (0, 0))

    draw_text(
        "PAUSED",
        FONT_BIG,
        YELLOW,
        WIDTH // 2,
        300,
        center=True
    )

    draw_text(
        "Press P to Continue",
        FONT_SMALL,
        WHITE,
        WIDTH // 2,
        380,
        center=True
    )


# =========================
# MAIN LOOP
# =========================

reset_game()

running = True

while running:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Exit
            if event.key == pygame.K_ESCAPE:
                running = False

            # Pause
            if event.key == pygame.K_p and not game_over:
                paused = not paused

            # Restart
            if event.key == pygame.K_RETURN and game_over:
                reset_game()

            # Movement
            if not paused and not game_over:

                if event.key in (pygame.K_UP, pygame.K_w):

                    if direction != (0, 1):
                        next_direction = (0, -1)

                elif event.key in (pygame.K_DOWN, pygame.K_s):

                    if direction != (0, -1):
                        next_direction = (0, 1)

                elif event.key in (pygame.K_LEFT, pygame.K_a):

                    if direction != (1, 0):
                        next_direction = (-1, 0)

                elif event.key in (pygame.K_RIGHT, pygame.K_d):

                    if direction != (-1, 0):
                        next_direction = (1, 0)

    if not paused and not game_over:

        direction = next_direction

        handle_power_effects()

        move_snake()

        update_particles()

    # Draw
    draw_background()
    draw_header()
    draw_obstacles()
    draw_food()
    draw_gold_food()
    draw_powerup()
    draw_snake()
    draw_particles()

    if paused:
        pause_screen()

    if game_over:
        game_over_screen()

    pygame.display.flip()


pygame.quit()
sys.exit()
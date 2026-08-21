import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (220, 0, 0)
WHITE = (255, 255, 255)

# Font
font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 50)

# Clock
clock = pygame.time.Clock()

# Snake and food
def create_food(snake):
    while True:
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)

        if [x, y] not in snake:
            return [x, y]


def reset_game():
    snake = [
        [300, 200],
        [280, 200],
        [260, 200]
    ]

    direction = "RIGHT"
    food = create_food(snake)
    score = 0

    return snake, direction, food, score


# Start game
snake, direction, food, score = reset_game()

running = True
game_over = False

while running:

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Keyboard controls
        if event.type == pygame.KEYDOWN:

            if not game_over:

                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"

                elif event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"

                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"

            else:
                # Press R to restart
                if event.key == pygame.K_r:
                    snake, direction, food, score = reset_game()
                    game_over = False

                # Press Q to quit
                elif event.key == pygame.K_q:
                    running = False

    if not game_over:

        # Move snake
        head = snake[0].copy()

        if direction == "UP":
            head[1] -= CELL_SIZE

        elif direction == "DOWN":
            head[1] += CELL_SIZE

        elif direction == "LEFT":
            head[0] -= CELL_SIZE

        elif direction == "RIGHT":
            head[0] += CELL_SIZE

        # Add new head
        snake.insert(0, head)

        # Check food
        if head == food:
            score += 1
            food = create_food(snake)
        else:
            snake.pop()

        # Check wall collision
        if (
            head[0] < 0
            or head[0] >= WIDTH
            or head[1] < 0
            or head[1] >= HEIGHT
        ):
            game_over = True

        # Check snake collision
        if head in snake[1:]:
            game_over = True

    # Draw background
    screen.fill(BLACK)

    # Draw snake
    for i, part in enumerate(snake):

        if i == 0:
            pygame.draw.rect(
                screen,
                DARK_GREEN,
                (part[0], part[1], CELL_SIZE, CELL_SIZE)
            )
        else:
            pygame.draw.rect(
                screen,
                GREEN,
                (part[0], part[1], CELL_SIZE, CELL_SIZE)
            )

    # Draw food
    pygame.draw.rect(
        screen,
        RED,
        (food[0], food[1], CELL_SIZE, CELL_SIZE)
    )

    # Draw score
    score_text = font.render(
        "Score: " + str(score),
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))

    # Game Over screen
    if game_over:

        game_over_text = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        restart_text = font.render(
            "Press R to Restart or Q to Quit",
            True,
            WHITE
        )

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - 60
            )
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2
            )
        )

    # Update screen
    pygame.display.update()

    # Game speed
    clock.tick(10)


# Quit pygame
pygame.quit()
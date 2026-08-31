import random
import sys

import pygame


WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 197, 94)
DARK_GREEN = (22, 163, 74)
RED = (239, 68, 68)
BLUE = (59, 130, 246)
YELLOW = (250, 204, 21)


def draw_grid(screen):
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))


def make_food(snake):
    free_cells = [(x, y) for x in range(GRID_WIDTH) for y in range(GRID_HEIGHT) if (x, y) not in snake]
    if not free_cells:
        return None
    return random.choice(free_cells)


def draw_snake(screen, snake):
    for index, segment in enumerate(snake):
        x, y = segment
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        color = GREEN if index == 0 else DARK_GREEN
        pygame.draw.rect(screen, color, rect, border_radius=4)
        pygame.draw.rect(screen, BLACK, rect, 1)


def draw_food(screen, food):
    if food is None:
        return
    x, y = food
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.ellipse(screen, RED, rect)


def draw_hud(screen, score, level, next_goal):
    font = pygame.font.SysFont(None, 30)
    score_text = font.render(f"Score: {score}", True, WHITE)
    level_text = font.render(f"Level: {level}", True, WHITE)
    goal_text = font.render(f"Next Level: {next_goal}", True, YELLOW)

    screen.blit(score_text, (15, 10))
    screen.blit(level_text, (190, 10))
    screen.blit(goal_text, (360, 10))


def game_over(screen, score):
    font_big = pygame.font.SysFont(None, 72)
    font_small = pygame.font.SysFont(None, 36)

    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 160))
    screen.blit(overlay, (0, 0))

    text = font_big.render("Game Over", True, WHITE)
    sub = font_small.render(f"Final Score: {score}", True, WHITE)
    restart = font_small.render("Press R to restart or Q to quit", True, WHITE)

    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - 80))
    screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, HEIGHT // 2 + 10))
    screen.blit(restart, (WIDTH // 2 - restart.get_width() // 2, HEIGHT // 2 + 70))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()


def run_game():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake: Level Up")
    clock = pygame.time.Clock()

    while True:
        snake = [(10, 15), (9, 15), (8, 15)]
        direction = (1, 0)
        next_direction = (1, 0)
        score = 0
        level = 1
        food = make_food(snake)
        speed = 8

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                        next_direction = (0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                        next_direction = (0, 1)
                    elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                        next_direction = (-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                        next_direction = (1, 0)

            direction = next_direction
            head_x, head_y = snake[0]
            move_x, move_y = direction
            new_head = (head_x + move_x, head_y + move_y)

            snake.insert(0, new_head)

            if food is not None and new_head == food:
                score += 10
                food = make_food(snake)
            else:
                snake.pop()

            if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
                running = False
            if new_head in snake[1:]:
                running = False

            while score >= level * 50:
                level += 1
                speed = int(8 * (1.15 ** (level - 1)))
                desired_length = max(3, int(3 * (1.8 ** (level - 1))))
                while len(snake) < desired_length:
                    snake.append(snake[-1])

            screen.fill(BLACK)
            draw_grid(screen)
            draw_food(screen, food)
            draw_snake(screen, snake)
            next_goal = max(0, level * 50 - score)
            draw_hud(screen, score, level, next_goal)
            pygame.display.flip()
            clock.tick(speed)

            if not running:
                if game_over(screen, score):
                    break
                else:
                    pygame.quit()
                    sys.exit()


if __name__ == "__main__":
    run_game()

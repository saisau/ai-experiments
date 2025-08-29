import pygame
import random
import sys

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
BLOCK_SIZE = 20
SPEED = 10


def draw_block(screen, color, position):
    rect = pygame.Rect(position[0], position[1], BLOCK_SIZE, BLOCK_SIZE)
    pygame.draw.rect(screen, color, rect)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake Game")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)

    snake = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
    direction = (BLOCK_SIZE, 0)
    food = (
        random.randrange(0, SCREEN_WIDTH, BLOCK_SIZE),
        random.randrange(0, SCREEN_HEIGHT, BLOCK_SIZE),
    )
    score = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, BLOCK_SIZE):
                    direction = (0, -BLOCK_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -BLOCK_SIZE):
                    direction = (0, BLOCK_SIZE)
                elif event.key == pygame.K_LEFT and direction != (BLOCK_SIZE, 0):
                    direction = (-BLOCK_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-BLOCK_SIZE, 0):
                    direction = (BLOCK_SIZE, 0)

        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        if (
            new_head[0] < 0
            or new_head[0] >= SCREEN_WIDTH
            or new_head[1] < 0
            or new_head[1] >= SCREEN_HEIGHT
            or new_head in snake
        ):
            running = False
            continue

        snake.insert(0, new_head)
        if new_head == food:
            score += 1
            food = (
                random.randrange(0, SCREEN_WIDTH, BLOCK_SIZE),
                random.randrange(0, SCREEN_HEIGHT, BLOCK_SIZE),
            )
        else:
            snake.pop()

        screen.fill((0, 0, 0))
        draw_block(screen, (255, 0, 0), food)
        for block in snake:
            draw_block(screen, (0, 255, 0), block)

        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (5, 5))

        pygame.display.flip()
        clock.tick(SPEED)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()

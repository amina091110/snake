import pygame
import random

pygame.init()

WIDTH = 400
HEIGHT = 400
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Змейка пузон')

clock = pygame.time.Clock()

snake = [(200, 200)]

direction = (CELL, 0)

food_x = random.randrange(0, WIDTH, CELL)
food_y = random.randrange(0, HEIGHT, CELL)
food = (food_x, food_y)

score = 0

running = True

while running:

    clock.tick(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, CELL):
                direction = (0, -CELL)

            if event.key == pygame.K_DOWN and direction != (0, CELL):
                direction = (0, CELL)

            if event.key == pygame.K_LEFT and direction != (CELL, 0):
                direction = (-CELL , 0)

            if event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                direction = (CELL, 0)

    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])

    if new_head in snake:
        running = False

    if new_head[0] < 0 or new_head[0] >= WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
        running = False

    snake.insert(0, new_head)

    if new_head == food:
        score += 1

        food = (
            random.randrange(0, WIDTH, CELL),
            random.randrange(0, WIDTH, CELL)
        )
    else:
        snake.pop()

    screen.fill((0,0,0))

    for part in snake:
        pygame.draw.rect(
            screen,
            (0, 255, 0),
            (part[0], part[1], CELL, CELL)
        )

    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (food[0], food[1], CELL, CELL)
    )

    pygame.display.update()
pygame.quit()
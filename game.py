import pygame
import random

pygame.init()

width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Simple Snake Game")

clock = pygame.time.Clock()

snake = [[100, 50], [90, 50], [80, 50]]
direction = "RIGHT"

food = [random.randrange(0, width, 10), random.randrange(0, height, 10)]

bg_color = (30, 30, 30)
snake_color = (0, 255, 0)
food_color = (255, 0, 0)

score = 0
font = pygame.font.SysFont(None, 30)

def show_score():
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

running = True
while running:
    screen.fill(bg_color)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"
            if event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"
            if event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            if event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    head = snake[0].copy()

    if direction == "UP":
        head[1] -= 10
    if direction == "DOWN":
        head[1] += 10
    if direction == "LEFT":
        head[0] -= 10
    if direction == "RIGHT":
        head[0] += 10

    snake.insert(0, head)

    if head == food:
        score += 1
        food = [random.randrange(0, width, 10), random.randrange(0, height, 10)]
    else:
        snake.pop()

    if head[0] < 0 or head[0] >= width or head[1] < 0 or head[1] >= height:
        running = False

    if head in snake[1:]:
        running = False

    for part in snake:
        pygame.draw.rect(screen, snake_color, (*part, 10, 10))

    pygame.draw.rect(screen, food_color, (*food, 10, 10))

    show_score()
    pygame.display.update()
    clock.tick(15)

pygame.quit()

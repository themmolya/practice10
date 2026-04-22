import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()

block = 20

# Snake
snake = [(100, 100)]
dx, dy = block, 0

# Food
def spawn_food():
    while True:
        x = random.randrange(0, WIDTH, block)
        y = random.randrange(0, HEIGHT, block)
        if (x, y) not in snake:
            return x, y

food = spawn_food()

score = 0
level = 1
speed = 10

font = pygame.font.SysFont(None, 30)

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                dx, dy = -block, 0
            if event.key == pygame.K_RIGHT:
                dx, dy = block, 0
            if event.key == pygame.K_UP:
                dx, dy = 0, -block
            if event.key == pygame.K_DOWN:
                dx, dy = 0, block

    # Move snake
    head = (snake[0][0] + dx, snake[0][1] + dy)

    # Border collision
    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        running = False

    # Self collision
    if head in snake:
        running = False

    snake.insert(0, head)

    # Eat food
    if head == food:
        score += 1
        food = spawn_food()

        # Level system
        if score % 4 == 0:
            level += 1
            speed += 2
    else:
        snake.pop()

    # Draw snake
    for part in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*part, block, block))

    # Draw food
    pygame.draw.rect(screen, (255, 0, 0), (*food, block, block))

    # UI
    text = font.render(f"Score: {score}  Level: {level}", True, (255,255,255))
    screen.blit(text, (10, 10))

    pygame.display.update()
    clock.tick(speed)

pygame.quit()
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer PRO")

clock = pygame.time.Clock()

WHITE = (255,255,255)
GRAY = (40,40,40)
YELLOW = (255,255,0)

car = pygame.Rect(180, 500, 40, 80)
speed = 5

coin = pygame.Rect(random.randint(0,360), -50, 30, 30)

score = 0
font = pygame.font.SysFont("Arial", 24)

road_lines = [i for i in range(0, HEIGHT, 40)]

running = True
while running:
    screen.fill(GRAY)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: car.x -= speed
    if keys[pygame.K_RIGHT]: car.x += speed

    car.x = max(0, min(WIDTH-40, car.x))

    # Road animation
    for i in range(len(road_lines)):
        road_lines[i] += speed
        if road_lines[i] > HEIGHT:
            road_lines[i] = 0
        pygame.draw.rect(screen, WHITE, (195, road_lines[i], 10, 20))

    # Coin
    coin.y += speed
    if coin.y > HEIGHT:
        coin.y = -50
        coin.x = random.randint(0, 360)

    if car.colliderect(coin):
        score += 1
        speed += 0.3
        coin.y = -50
        coin.x = random.randint(0, 360)

    # Draw
    pygame.draw.rect(screen, (0,150,255), car)
    pygame.draw.circle(screen, YELLOW, coin.center, 15)

    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10,10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
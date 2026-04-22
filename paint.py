import pygame

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint PRO+")

WHITE = (255,255,255)
BLACK = (0,0,0)
GRAY = (200,200,200)

screen.fill(WHITE)

# Tools
tool = "brush"
color = BLACK
brush_size = 5

drawing = False

# Colors palette
colors = [
    (0,0,0), (255,0,0), (0,255,0), (0,0,255),
    (255,255,0), (255,165,0), (255,192,203),
    (128,0,128), (0,255,255)
]

font = pygame.font.SysFont("Arial", 18)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Keyboard controls
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_b:
                tool = "brush"
            if event.key == pygame.K_e:
                tool = "eraser"
            if event.key == pygame.K_c:
                screen.fill(WHITE)

            # Brush size control
            if event.key == pygame.K_LEFTBRACKET:
                brush_size = max(1, brush_size - 1)
            if event.key == pygame.K_RIGHTBRACKET:
                brush_size += 1

        # Mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            x, y = event.pos

            # Check color palette click
            for i, col in enumerate(colors):
                if x in range(i*50, i*50+50) and y < 50:
                    color = col

        if event.type == pygame.MOUSEBUTTONUP:
            drawing = False

    if drawing:
        x, y = pygame.mouse.get_pos()

        if y > 50:  # avoid drawing over UI
            if tool == "brush":
                pygame.draw.circle(screen, color, (x, y), brush_size)

            if tool == "eraser":
                pygame.draw.circle(screen, WHITE, (x, y), brush_size+5)

    # UI panel
    pygame.draw.rect(screen, GRAY, (0, 0, WIDTH, 50))

    # Draw colors
    for i, col in enumerate(colors):
        pygame.draw.rect(screen, col, (i*50, 0, 50, 50))

    # UI text
    info = f"Tool: {tool} | Size: {brush_size} | B-Brush E-Eraser C-Clear [ ] size"
    text = font.render(info, True, BLACK)
    screen.blit(text, (10, 55))

    pygame.display.update()

pygame.quit()

import pygame
import math

pygame.init()

WIDTH, HEIGHT = 800, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Robot Pet")

BLACK = (15, 23, 42)
CYAN = (103, 232, 249)

clock = pygame.time.Clock()
emotion = "happy"
running = True

while running:

    # 1. Process input events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                emotion = "happy"
            elif event.key == pygame.K_2:
                emotion = "neutral"
            elif event.key == pygame.K_3:
                emotion = "sleepy"
            elif event.key == pygame.K_4:
                emotion = "surprised"
            elif event.key == pygame.K_ESCAPE:
                running = False

    # 2. Clear the screen
    screen.fill(BLACK)

    # 3. Draw the expression
    if emotion == "happy":
        for x in [180, 480]:
            pygame.draw.arc(
                screen, CYAN,
                (x, 130, 140, 120),
                0, math.pi, 12
            )

        pygame.draw.arc(
            screen, CYAN,
            (340, 260, 120, 80),
            math.pi, 2 * math.pi, 10
        )

    elif emotion == "neutral":
        for x in [180, 480]:
            pygame.draw.rect(
                screen, CYAN,
                (x, 120, 140, 160),
                border_radius=45
            )

        pygame.draw.line(
            screen, CYAN,
            (365, 320), (435, 320), 10
        )

    elif emotion == "sleepy":
        for x in [180, 480]:
            pygame.draw.line(
                screen, CYAN,
                (x, 210), (x + 140, 210), 12
            )

        pygame.draw.ellipse(
            screen, CYAN,
            (380, 300, 40, 25)
        )

    elif emotion == "surprised":
        for x in [250, 550]:
            pygame.draw.circle(
                screen, CYAN, (x, 200), 70
            )

        pygame.draw.circle(
            screen, CYAN, (400, 330), 40, 10
        )

    # 4. Refresh display
    pygame.display.flip()

    # 5. Limit to 60 frames per second
    clock.tick(60)

pygame.quit()

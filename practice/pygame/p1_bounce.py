"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame

pygame.init()

# Window
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball")

# Ball
x, y = 400, 300
dx, dy = 5, 4
radius = 30
color = (255, 0, 0)  # Red

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move ball
    x += dx
    y += dy

    # Bounce off walls
    if x - radius <= 0 or x + radius >= WIDTH:
        dx = -dx
    if y - radius <= 0 or y + radius >= HEIGHT:
        dy = -dy

    # Draw
    screen.fill((0, 0, 0))  # Black background
    pygame.draw.circle(screen, color, (x, y), radius)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

# Type the rest of the code from the guide here.

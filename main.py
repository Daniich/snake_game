import pygame
import numpy as np

pygame.init()

# screen settings
screen = pygame.display.set_mode((1024, 768))
pygame.display.set_caption("Змейка")

# colors
WHITE = (255, 255, 255)
DARK_RED = (200, 0, 0)

# points
points_counter = 0

# texts and fonts
font_title = pygame.font.Font(size=70)
title_text = font_title.render("Змейка", True, WHITE)

font_press = pygame.font.Font(size=36)
press_text = font_press.render("Нажмите любую клавишу", True, WHITE)

font_points = pygame.font.Font(size=10)
points_text = font_points.render(f"Очки: {points_counter}", True, WHITE)

# snake game constants
width, height = screen.get_width(), screen.get_height()
seg_size = np.array((20, 20))
screen_center = np.array((width // 2, height // 2))
cell_amount = np.array((width, height)) // seg_size
randoms = np.random.randint(0, cell_amount, size=2)

# game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    x_title = (screen.get_width() - title_text.get_width()) // 2
    y_title = (screen.get_height() - title_text.get_height()) // 2
    screen.blit(title_text, (x_title, y_title))

    x_press = (screen.get_width() - press_text.get_width()) // 2
    y_press = (screen.get_height() + press_text.get_width()) // 2
    screen.blit(press_text, (x_press, y_press))

    # snake art

    pygame.display.flip()

pygame.quit()
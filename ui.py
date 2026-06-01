import pygame
import sys
from settings import BG_COLOR, TEXT_COLOR, SCREEN_WIDTH, SCREEN_HEIGHT, FPS


def draw_text(surface, text, size, x, y, color=TEXT_COLOR, align="left"):
    """Zeichnet Text auf die Surface."""
    font  = pygame.font.SysFont("segoeui", size, bold=True)
    label = font.render(text, True, color)
    rect  = label.get_rect()
    if align == "center":
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(label, rect)


def show_screen(surface, clock, lines):
    """Zeigt einen Text-Screen und wartet auf Tastendruck."""
    surface.fill(BG_COLOR)
    for i, (text, size, color) in enumerate(lines):
        draw_text(surface, text, size,
                  SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + i * (size + 16),
                  color, align="center")
    pygame.display.flip()
    while True:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                return

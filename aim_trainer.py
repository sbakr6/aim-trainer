# ============================================================
#  2D AIM TRAINER  -  Hauptdatei
#  Starten: python aim_trainer.py
# ============================================================

import pygame
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, TEXT_COLOR
from ui import show_screen
from game import game


def main():
    pygame.init()
    pygame.display.set_caption("Aim Trainer")
    surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock   = pygame.time.Clock()

    while True:
        show_screen(surface, clock, [
            ("Aim Trainer",                 38, (255, 220, 50)),
            ("",                            10, TEXT_COLOR),
            ("Beliebige Taste zum Starten", 22, (150, 150, 150)),
        ])

        hits, misses, acc = game(surface, clock)

        show_screen(surface, clock, [
            ("ERGEBNIS",                      38, (255, 220, 50)),
            (f"Genauigkeit: {acc}%",           26, TEXT_COLOR),
            ("",                               10, TEXT_COLOR),
            ("Beliebige Taste - nochmal",      18, (150, 150, 150)),
        ])


main()

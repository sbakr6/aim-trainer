import pygame
import sys
import time
from settings import BG_COLOR, TEXT_COLOR, FPS, GAME_DURATION, TARGET_COUNT, SCREEN_HEIGHT
from target import Target
from ui import draw_text


def game(surface, clock):
    """Hauptspiel-Schleife. Gibt (hits, misses, acc) zurück."""
    targets = [Target() for _ in range(TARGET_COUNT)]
    hits    = 0
    misses  = 0
    acc     = 0.0
    start   = time.time()

    running = True
    while running:
        clock.tick(FPS)
        elapsed   = time.time() - start
        remaining = max(0, GAME_DURATION - elapsed)

        # ── Events ───────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if event.key == pygame.K_r:
                    return hits, misses, acc  # sofort neu starten

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                clicked_something = False
                for t in targets:
                    if t.is_clicked(event.pos):
                        hits += 1
                        clicked_something = True
                        targets = [Target() for _ in range(TARGET_COUNT)]
                        break
                if not clicked_something:
                    misses += 1

        # ── Zeichnen ─────────────────────────────────────────
        surface.fill(BG_COLOR)

        mouse_pos = pygame.mouse.get_pos()
        for t in targets:
            t.draw(surface, mouse_pos)

        # ── HUD ──────────────────────────────────────────────
        acc = round(hits / (hits + misses) * 100, 1) if (hits + misses) > 0 else 0.0
        draw_text(surface, f"Zeit: {int(remaining)}s",   36, 10, 10,  color=(255, 220, 50))
        draw_text(surface, f"Genauigkeit: {acc}%",        22, 10, 56)
        draw_text(surface, "R = Neustart",                16, 10, SCREEN_HEIGHT - 30, color=(120, 120, 120))

        pygame.display.flip()

        if remaining <= 0:
            running = False

    return hits, misses, acc

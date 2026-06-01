import pygame
import random
from settings import MIN_RADIUS, MAX_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT, TARGET_COLOR, TARGET_HOVER


class Target:
    """Ein anklickbarer Kreis an einer zufälligen Position."""

    def __init__(self):
        self.radius = random.randint(MIN_RADIUS, MAX_RADIUS)
        self.x = random.randint(self.radius, SCREEN_WIDTH  - self.radius)
        self.y = random.randint(self.radius + 80, SCREEN_HEIGHT - self.radius)

    def draw(self, surface, mouse_pos):
        """Zeichnet den Kreis."""
        pygame.draw.circle(surface, TARGET_COLOR, (self.x, self.y), self.radius)

    def is_clicked(self, mouse_pos):
        """Gibt True zurück wenn der Klick innerhalb des Kreises war."""
        mx, my = mouse_pos
        dist = ((mx - self.x)**2 + (my - self.y)**2) ** 0.5
        return dist <= self.radius

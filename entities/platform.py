"""
entities/platform.py
A wooden platform tile, optionally moving horizontally.
"""

import random
import pygame
from core.constants import SCREEN_W, C_WOOD_L, C_GRASS


class Platform:
    HEIGHT = 18

    def __init__(self, x: int, y: int, width: int,
                 moving: bool = False, speed: float = 0.0):
        self.rect      = pygame.Rect(x, y, width, self.HEIGHT)
        self.moving    = moving
        self.speed     = speed
        self.direction = random.choice([-1, 1])

    def update(self):
        if self.moving:
            self.rect.x += int(self.speed * self.direction)
            if self.rect.x <= 10 or self.rect.x >= SCREEN_W - self.rect.width - 10:
                self.direction *= -1

    def draw(self, surface, camera_y: float):
        ry = self.rect.y - camera_y
        if not (-50 < ry < surface.get_height() + 50):
            return
        rx, w, h = self.rect.x, self.rect.width, self.rect.height

        # base platform body
        pygame.draw.rect(surface, (135, 85, 40), (rx, ry, w, h), border_radius=6)
        pygame.draw.rect(surface, C_WOOD_L, (rx + 1, ry + 1, w - 2, h - 2), border_radius=5)

        # top grass/landing edge
        pygame.draw.rect(surface, C_GRASS, (rx + 1, ry + 1, w - 2, 6), border_top_left_radius=5, border_top_right_radius=5)
        pygame.draw.rect(surface, (70, 140, 55), (rx + 2, ry + 2, w - 4, 3), border_radius=2)

        # wood grain and texture lines
        for gx in range(rx + 8, rx + w - 4, 16):
            pygame.draw.line(surface, (110, 65, 25), (gx, ry + 6), (gx + 5, ry + 12))
            pygame.draw.line(surface, (95, 52, 20), (gx + 2, ry + 8), (gx + 8, ry + 14))

        # clean outline
        pygame.draw.rect(surface, (25, 15, 5), (rx, ry, w, h), width=2, border_radius=6)

        # moving platform indicator
        if self.moving:
            pygame.draw.rect(surface, (210, 160, 40), (rx + 4, ry + h - 5, w - 8, 3), border_radius=2)

"""
entities/coin.py
A collectible coin that bobs vertically.
"""

import math
import random
import pygame


class Coin:
    def __init__(self, x: int, y: int):
        self.rect      = pygame.Rect(x - 12, y - 12, 24, 24)
        self._base_y   = float(y)
        self.collected = False
        self._phase    = random.uniform(0, math.pi * 2)

    def update(self, tick: int):
        self.rect.y = int(self._base_y + math.sin(tick * 0.08 + self._phase) * 6)

    def draw(self, surface, factory, camera_y: float):
        if self.collected:
            return
        ry = self.rect.y - camera_y
        if -50 < ry < surface.get_height() + 50:
            surface.blit(factory.get("coin"), (self.rect.x, ry))

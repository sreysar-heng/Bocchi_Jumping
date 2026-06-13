"""
entities/ghost.py
Flying enemy that patrols horizontally.
"""

import random
import pygame
from core.constants import SCREEN_W


class Ghost:
    W, H = 34, 34

    def __init__(self, y: int):
        self.rect      = pygame.Rect(random.randint(20, SCREEN_W - 60), y, self.W, self.H)
        self._start_x  = self.rect.x
        self.direction = random.choice([-1, 1])
        self.speed     = random.uniform(1.2, 2.8)
        self._range    = random.randint(50, 110)
        self._bob      = random.uniform(0, 6.28)

    def update(self, tick: int):
        self.rect.x += int(self.speed * self.direction)
        if abs(self.rect.x - self._start_x) >= self._range:
            self.direction *= -1
        # slight vertical bob
        import math
        self.rect.y += int(math.sin(tick * 0.06 + self._bob) * 0.4)

    def draw(self, surface, factory, camera_y: float):
        ry = self.rect.y - camera_y
        if -50 < ry < surface.get_height() + 50:
            spr = factory.get("ghost")
            if self.direction < 0:
                spr = pygame.transform.flip(spr, True, False)
            surface.blit(spr, (self.rect.x, ry))

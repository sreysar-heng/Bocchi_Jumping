"""
entities/level.py
Builds and owns all entities for one gameplay session.
"""

import random
import pygame
from core.constants import SCREEN_W, SCREEN_H
from entities.player   import Player
from entities.platform import Platform
from entities.coin     import Coin
from entities.ghost    import Ghost


class Level:
    def __init__(self, number: int):
        self.number   = number
        self.player   = Player(200, 620)
        self.platforms: list[Platform] = []
        self.coins:    list[Coin]      = []
        self.enemies:  list[Ghost]     = []
        self.trophy_rect = pygame.Rect(0, 0, 40, 45)
        self._build(number)

    def _build(self, n: int):
        # ground floor
        self.platforms.append(Platform(0, 710, SCREEN_W, moving=False))

        min_w  = max(60, 115 - n * 5)
        max_w  = max(80, 140 - n * 5)
        v_step = 75 + min(15, n * 2)
        count  = 22

        for i in range(count):
            pw  = random.randint(min_w, max_w)
            px  = random.randint(20, SCREEN_W - pw - 20)
            py  = 580 - i * v_step
            mov = (i > 2 and random.random() < 0.40)
            spd = random.uniform(1.5, 3.0) if mov else 0.0
            self.platforms.append(Platform(px, py, pw, moving=mov, speed=spd))

            if random.random() > 0.3 and i < count - 1:
                self.coins.append(Coin(px + pw // 2, py - 26))

            if n >= 2 and i > 4 and random.random() < 0.14 + n * 0.03:
                self.enemies.append(Ghost(py - 45))

        top = self.platforms[-1]
        self.trophy_rect.x = top.rect.centerx - 20
        self.trophy_rect.y = top.rect.top - 45

    def update(self, tick: int):
        for p in self.platforms:
            p.update()
        for c in self.coins:
            if not c.collected:
                c.update(tick)
        for e in self.enemies:
            e.update(tick)

    def draw(self, surface, factory, camera_y: float):
        for p in self.platforms:
            p.draw(surface, camera_y)
        for c in self.coins:
            c.draw(surface, factory, camera_y)
        for e in self.enemies:
            e.draw(surface, factory, camera_y)
        # trophy
        ty = self.trophy_rect.y - camera_y
        if -50 < ty < SCREEN_H + 50:
            surface.blit(factory.get("trophy"), (self.trophy_rect.x, ty))

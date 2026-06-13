"""
ui/particle_system.py
Manages a pool of Particle objects for jump dust and win celebrations.
"""

import math
import random
import pygame
from core.constants import SCREEN_W, C_GOLD, C_WHITE


class Particle:
    def __init__(self, x, y, vx, vy, radius, color, life, gravity=0.0):
        self.x, self.y   = float(x), float(y)
        self.vx, self.vy = float(vx), float(vy)
        self.radius      = radius
        self.color       = color
        self.life        = life
        self.max_life    = life
        self.gravity     = gravity

    def update(self) -> bool:
        self.x  += self.vx
        self.y  += self.vy
        self.vy += self.gravity
        self.life -= 1
        return self.life > 0

    def draw(self, surface):
        alpha = int(255 * (self.life / self.max_life))
        s = pygame.Surface((self.radius * 2, self.radius * 2), pygame.SRCALPHA)
        pygame.draw.circle(s, (*self.color[:3], alpha),
                           (self.radius, self.radius), self.radius)
        surface.blit(s, (int(self.x) - self.radius, int(self.y) - self.radius))


class ParticleSystem:
    def __init__(self):
        self._pool: list[Particle] = []

    def clear(self):
        self._pool.clear()

    def emit_jump(self, x: float, y: float):
        for _ in range(7):
            self._pool.append(Particle(
                x, y,
                random.uniform(-2.5, 2.5),
                random.uniform(-0.5, -3.0),
                random.randint(3, 6),
                (220, 220, 255),
                random.randint(14, 28)
            ))

    def emit_coin(self, x: float, y: float):
        for _ in range(5):
            ang = random.uniform(0, math.pi * 2)
            sp  = random.uniform(1.5, 3.5)
            self._pool.append(Particle(
                x, y,
                math.cos(ang) * sp,
                math.sin(ang) * sp - 1,
                random.randint(2, 4),
                C_GOLD,
                random.randint(12, 22)
            ))

    def emit_win_burst(self):
        colors = [C_GOLD, C_WHITE, (120, 230, 100), (255, 180, 50)]
        for _ in range(60):
            self._pool.append(Particle(
                SCREEN_W // 2, 240,
                random.uniform(-6.0, 6.0),
                random.uniform(-7.0, 1.5),
                random.randint(3, 8),
                random.choice(colors),
                random.randint(35, 75),
                gravity=0.18
            ))

    def emit_hit(self, x: float, y: float):
        for _ in range(10):
            ang = random.uniform(0, math.pi * 2)
            sp  = random.uniform(2.0, 5.0)
            self._pool.append(Particle(
                x, y,
                math.cos(ang) * sp,
                math.sin(ang) * sp,
                random.randint(3, 6),
                (230, 80, 80),
                random.randint(12, 25)
            ))

    def update_and_draw(self, surface):
        self._pool = [p for p in self._pool if p.update()]
        for p in self._pool:
            p.draw(surface)

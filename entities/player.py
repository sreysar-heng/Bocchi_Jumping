"""
entities/player.py
Player character with physics, squash/stretch animation, and screen-wrap.
"""

import pygame
from core.constants import SCREEN_W, GRAVITY, JUMP_FORCE, PLAYER_SPEED


class Player:
    W, H = 36, 52

    def __init__(self, x: int, y: int):
        self.rect         = pygame.Rect(x, y, self.W, self.H)
        self.vx: float    = 0.0
        self.vy: float    = 0.0
        self.facing_right = True

    def reset(self, x: int, y: int):
        self.rect.topleft = (x, y)
        self.vx = self.vy = 0.0

    def update(self, keys):
        self.vy += GRAVITY
        self.rect.y += int(self.vy)

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -PLAYER_SPEED
            self.facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = PLAYER_SPEED
            self.facing_right = True
        else:
            self.vx = 0.0

        self.rect.x += int(self.vx)

        if self.rect.right < 0:
            self.rect.x = SCREEN_W
        elif self.rect.left > SCREEN_W:
            self.rect.x = -self.W

    def draw(self, surface, factory, camera_y: float):
        key  = "player_right" if self.facing_right else "player_left"
        orig = factory.get(key)

        if self.vy < 0:
            rw, rh = int(self.W * 0.88), int(self.H * 1.14)
        elif self.vy > 3:
            rw, rh = int(self.W * 1.12), int(self.H * 0.88)
        else:
            rw, rh = self.W, self.H

        scaled = pygame.transform.scale(orig, (rw, rh))
        ax = self.rect.x - (rw - self.W) // 2
        ay = (self.rect.y - camera_y) - (rh - self.H)
        surface.blit(scaled, (ax, ay))

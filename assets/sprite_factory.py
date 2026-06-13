"""
assets/sprite_factory.py
Draws every game sprite as a pygame.Surface using vector shapes.
No image files needed — but will load PNG overrides from assets/sprites/
if they exist (e.g. assets/sprites/player.png).

Usage:
    factory = SpriteFactory()
    surf = factory.get("player_right")
    surf = factory.get("coin")
"""

import os
import pygame


_SPRITE_DIR = os.path.join(os.path.dirname(__file__), "sprites")


def _load_or(filename: str, fallback: pygame.Surface,
             size: tuple | None = None) -> pygame.Surface:
    """Return external PNG if it exists, otherwise the vector fallback."""
    path = os.path.join(_SPRITE_DIR, filename)
    if os.path.exists(path):
        try:
            surf = pygame.image.load(path).convert_alpha()
            if size:
                surf = pygame.transform.scale(surf, size)
            return surf
        except Exception:
            pass
    return fallback


class SpriteFactory:
    """Builds and caches every sprite surface."""

    def __init__(self):
        self._cache: dict[str, pygame.Surface] = {}
        self._build()

    def get(self, name: str) -> pygame.Surface:
        return self._cache[name]

    # ── private builders ────────────────────────────────────────────────────
    def _build(self):
        self._cache["player_right"] = _load_or("player.png",  self._player(), (36, 52))
        self._cache["player_left"]  = pygame.transform.flip(self._cache["player_right"], True, False)
        self._cache["coin"]         = _load_or("coin.png",    self._coin(),   (24, 24))
        self._cache["ghost"]        = _load_or("ghost.png",   self._ghost(),  (34, 34))
        self._cache["trophy"]       = _load_or("trophy.png",  self._trophy(), (40, 45))
        self._cache["heart"]        = self._heart()
        self._cache["star_on"]      = self._star_surf(True)
        self._cache["star_off"]     = self._star_surf(False)
        # platform tile (used as texture)
        self._cache["platform"]     = self._platform_tile()

    # ── vector drawings ─────────────────────────────────────────────────────
    @staticmethod
    def _player() -> pygame.Surface:
        s = pygame.Surface((36, 52), pygame.SRCALPHA)
        # skin
        pygame.draw.rect(s, (255, 219, 172), (6,  14, 24, 20), border_radius=5)
        # left arm
        pygame.draw.rect(s, (45,  25,  10),  (2,  16, 5,  12), border_radius=3)
        # right arm
        pygame.draw.rect(s, (45,  25,  10),  (29, 16, 5,  12), border_radius=3)
        # hair / hat brim
        pygame.draw.rect(s, (50,  30,  10),  (4,  10, 28, 5))
        # hat top
        pygame.draw.rect(s, (90,  50,  20),  (6,   2, 24, 10),
                         border_top_left_radius=8, border_top_right_radius=8)
        # hat highlight
        pygame.draw.rect(s, (120, 75,  35),  (8,   3, 8,   4), border_radius=2)
        # eye
        pygame.draw.circle(s, (30, 30, 30), (23, 22), 3)
        pygame.draw.circle(s, (255, 255, 255), (24, 21), 1)
        # blush
        pygame.draw.circle(s, (255, 170, 160), (26, 27), 3)
        # shirt
        pygame.draw.rect(s, (220, 60, 50), (4, 34, 28, 14),
                         border_top_left_radius=4, border_top_right_radius=4)
        # shirt stripe
        pygame.draw.rect(s, (240, 100, 80), (4, 38, 28, 3))
        # shoes
        pygame.draw.rect(s, (30, 30, 30), (4,  48, 12, 5), border_radius=2)
        pygame.draw.rect(s, (30, 30, 30), (20, 48, 12, 5), border_radius=2)
        return s

    @staticmethod
    def _coin() -> pygame.Surface:
        s = pygame.Surface((24, 24), pygame.SRCALPHA)
        pygame.draw.circle(s, (160, 120, 10), (12, 12), 11)   # shadow ring
        pygame.draw.circle(s, (230, 170, 20), (12, 12), 10)
        pygame.draw.circle(s, (245, 200, 40), (12, 12),  8)
        pygame.draw.circle(s, (255, 255, 255), ( 8,  7),  2)  # glint
        # "$" shape
        pygame.draw.rect(s, (200, 140, 10), (10, 5, 4, 14), border_radius=2)
        return s

    @staticmethod
    def _ghost() -> pygame.Surface:
        s = pygame.Surface((34, 34), pygame.SRCALPHA)
        body_color = (230, 235, 255, 215)
        # body
        pygame.draw.circle(s, body_color, (17, 14), 14)
        pygame.draw.rect(s,   body_color, (3, 14, 28, 14))
        # wavy bottom
        for i in range(4):
            cx = 5 + i * 8
            pygame.draw.circle(s, body_color, (cx, 28), 4)
        # eyes
        pygame.draw.ellipse(s, (20, 20, 50), (10, 10, 6, 7))
        pygame.draw.ellipse(s, (20, 20, 50), (18, 10, 6, 7))
        pygame.draw.circle(s, (255, 255, 255), (12, 12), 1)
        pygame.draw.circle(s, (255, 255, 255), (20, 12), 1)
        return s

    @staticmethod
    def _trophy() -> pygame.Surface:
        s = pygame.Surface((40, 45), pygame.SRCALPHA)
        gold = (230, 170, 25)
        dark = (160, 110, 15)
        pygame.draw.rect(s, gold, (8,  5, 24, 22),
                         border_bottom_left_radius=12, border_bottom_right_radius=12)
        pygame.draw.rect(s, dark, (10, 7, 20, 18),
                         border_bottom_left_radius=10, border_bottom_right_radius=10)
        pygame.draw.rect(s, gold, (14, 7, 12, 14))   # inner shine strip
        # handles
        pygame.draw.arc(s, gold, (0,  8, 12, 14), 1.6, 4.7, 3)
        pygame.draw.arc(s, gold, (28, 8, 12, 14), 4.7, 7.8, 3)
        # stem & base
        pygame.draw.rect(s, gold, (17, 27, 6, 10))
        pygame.draw.rect(s, (120, 70, 15), (5, 37, 30, 7), border_radius=3)
        pygame.draw.rect(s, gold, (5, 37, 30, 3), border_radius=2)
        return s

    @staticmethod
    def _heart() -> pygame.Surface:
        s = pygame.Surface((22, 22), pygame.SRCALPHA)
        red = (220, 50, 50)
        pygame.draw.circle(s, red, (7,  8), 6)
        pygame.draw.circle(s, red, (15, 8), 6)
        pygame.draw.polygon(s, red, [(1, 11), (21, 11), (11, 21)])
        pygame.draw.circle(s, (255, 120, 120), (8, 7), 2)  # highlight
        return s

    @staticmethod
    def _star_surf(on: bool) -> pygame.Surface:
        s  = pygame.Surface((20, 20), pygame.SRCALPHA)
        cx, cy = 10, 10
        col = (235, 175, 25) if on else (55, 60, 70)
        outline = (150, 100, 10) if on else (30, 35, 45)
        size = 9
        import math
        pts = []
        for k in range(10):
            angle = math.pi / 2 - k * math.pi / 5
            r = size if k % 2 == 0 else size * 0.42
            pts.append((cx + r * math.cos(angle), cy - r * math.sin(angle)))
        pygame.draw.polygon(s, col, pts)
        pygame.draw.polygon(s, outline, pts, width=1)
        return s

    @staticmethod
    def _platform_tile() -> pygame.Surface:
        """Small repeating tile texture baked into a Surface."""
        s = pygame.Surface((16, 18), pygame.SRCALPHA)
        pygame.draw.rect(s, (133, 79, 33), (0, 0, 16, 18), border_radius=3)
        # wood grain lines
        pygame.draw.line(s, (110, 60, 20), (2, 4), (14, 4))
        pygame.draw.line(s, (110, 60, 20), (2, 10), (14, 10))
        return s

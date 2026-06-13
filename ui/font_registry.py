"""
ui/font_registry.py
Single place to load and cache all fonts.
"""

import pygame


class FontRegistry:
    def __init__(self):
        self.sm    = pygame.font.SysFont("Segoe UI", 16, bold=True)
        self.md    = pygame.font.SysFont("Segoe UI", 22, bold=True)
        self.lg    = pygame.font.SysFont("Segoe UI", 36, bold=True)
        self.xl    = pygame.font.SysFont("Segoe UI", 48, bold=True)
        self.num   = pygame.font.SysFont("Segoe UI", 28, bold=True)
        self.small = pygame.font.SysFont("Segoe UI", 13, bold=True)

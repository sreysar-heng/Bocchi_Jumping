"""
ui/ui_renderer.py
Stateless drawing helpers shared by every game state.
All methods draw directly onto self.surf (the main screen).
"""

import math
import random
import pygame
from core.constants import (
    SCREEN_W, SCREEN_H,
    C_SKY, C_DEEP, C_WOOD_D, C_WOOD_L, C_GOLD, C_WHITE, C_BLACK,
    C_GRASS, C_BTN_BLUE, C_HUD_BG
)


class UIRenderer:
    def __init__(self, surface: pygame.Surface, fonts):
        self.surf  = surface
        self.fonts = fonts

    # ── BACKGROUND ───────────────────────────────────────────────────────────
    def draw_background(self, clouds: list, stars: list, tick: int, level_number: int = 1):
        level = max(1, int(level_number))

        if level == 1:
            sky_top = C_SKY
            sky_bottom = C_DEEP
            cloud_color = (255, 255, 255)
            star_base = (220, 220, 255)
        elif level == 2:
            sky_top = (120, 78, 150)
            sky_bottom = (36, 24, 58)
            cloud_color = (247, 206, 166)
            star_base = (255, 215, 170)
        else:
            sky_top = (20, 24, 48)
            sky_bottom = (4, 8, 16)
            cloud_color = (214, 222, 255)
            star_base = (180, 200, 255)

        # gradient sky
        for y in range(SCREEN_H):
            ratio = y / SCREEN_H
            r = int(sky_top[0] * (1 - ratio) + sky_bottom[0] * ratio)
            g = int(sky_top[1] * (1 - ratio) + sky_bottom[1] * ratio)
            b = int(sky_top[2] * (1 - ratio) + sky_bottom[2] * ratio)
            pygame.draw.line(self.surf, (r, g, b), (0, y), (SCREEN_W, y))

        # twinkling stars
        for st in stars:
            alpha = 100 + int(80 * math.sin(tick * 0.04 + st.get("phase", 0)))
            col = (
                min(255, int(star_base[0] + alpha // 5)),
                min(255, int(star_base[1] + alpha // 5)),
                min(255, int(star_base[2] + alpha // 5)),
            )
            pygame.draw.circle(self.surf, col, (st["x"], st["y"]), st["size"])

        # scrolling clouds
        for cloud in clouds:
            cloud["x"] += cloud["speed"]
            if cloud["x"] > SCREEN_W + 20:
                cloud["x"] = -cloud["w"] - 20
                cloud["y"] = random.randint(40, 560)
            cx, cy, cw = int(cloud["x"]), int(cloud["y"]), cloud["w"]
            pygame.draw.ellipse(self.surf, cloud_color, (cx,      cy,      cw,     int(cw * 0.4)))
            pygame.draw.ellipse(self.surf, cloud_color, (cx + 10, cy - 12, cw//2,  int(cw * 0.3)))
            pygame.draw.ellipse(self.surf, cloud_color, (cx + 30, cy - 8,  cw//3,  int(cw * 0.25)))

    # ── PANELS ───────────────────────────────────────────────────────────────
    def panel(self, title: str, cx: int, cy: int, w: int, h: int,
              hdr_color=C_WOOD_D) -> pygame.Rect:
        r = pygame.Rect(cx - w // 2, cy - h // 2, w, h)
        # drop shadow
        shadow = r.move(4, 6)
        s = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(s, (0, 0, 0, 80), (0, 0, w, h), border_radius=24)
        self.surf.blit(s, shadow.topleft)
        # main panel
        pygame.draw.rect(self.surf, hdr_color, r, border_radius=24)
        pygame.draw.rect(self.surf, C_WOOD_L, r.inflate(-12, -12), border_radius=18)
        pygame.draw.rect(self.surf, C_BLACK,  r, width=3, border_radius=24)
        # title banner
        if title:
            tb = pygame.Rect(cx - 145, r.y - 22, 290, 48)
            pygame.draw.rect(self.surf, hdr_color, tb, border_radius=12)
            pygame.draw.rect(self.surf, C_GOLD, tb, width=3, border_radius=12)
            ts = self.fonts.md.render(title, True, C_WHITE)
            self.surf.blit(ts, ts.get_rect(center=tb.center))
        return r

    def small_panel(self, cx: int, cy: int, w: int, h: int,
                    color=(24, 30, 45)) -> pygame.Rect:
        r = pygame.Rect(cx - w // 2, cy - h // 2, w, h)
        pygame.draw.rect(self.surf, color, r, border_radius=10)
        pygame.draw.rect(self.surf, C_BLACK, r, width=1, border_radius=10)
        return r

    # ── BUTTONS ──────────────────────────────────────────────────────────────
    def button(self, text: str, cx: int, cy: int, w: int, h: int,
               color) -> pygame.Rect:
        r = pygame.Rect(cx - w // 2, cy - h // 2, w, h)
        # shadow
        pygame.draw.rect(self.surf, (10, 15, 25), (r.x, r.y + 5, w, h), border_radius=14)
        # body
        # top-highlight gradient via two rects
        pygame.draw.rect(self.surf, color, r, border_radius=14)
        hi = (min(color[0]+40,255), min(color[1]+40,255), min(color[2]+40,255))
        pygame.draw.rect(self.surf, hi, (r.x, r.y, w, h // 2), border_radius=14)
        pygame.draw.rect(self.surf, color, (r.x, r.y + h // 2, w, h // 2),
                         border_bottom_left_radius=14, border_bottom_right_radius=14)
        pygame.draw.rect(self.surf, C_BLACK, r, width=2, border_radius=14)
        # label shadow
        ts2 = self.fonts.md.render(text, True, (0, 0, 0))
        self.surf.blit(ts2, ts2.get_rect(center=(r.centerx + 1, r.centery + 2)))
        ts  = self.fonts.md.render(text, True, C_WHITE)
        self.surf.blit(ts, ts.get_rect(center=r.center))
        return r

    def icon_button(self, icon: str, cx: int, cy: int, size: int,
                    color) -> pygame.Rect:
        r = pygame.Rect(cx - size // 2, cy - size // 2, size, size)
        pygame.draw.rect(self.surf, (10, 15, 25), (r.x, r.y + 4, size, size), border_radius=10)
        pygame.draw.rect(self.surf, color, r, border_radius=10)
        pygame.draw.rect(self.surf, C_BLACK, r, width=2, border_radius=10)
        ts = self.fonts.sm.render(icon, True, C_WHITE)
        self.surf.blit(ts, ts.get_rect(center=r.center))
        return r

    # ── TEXT ─────────────────────────────────────────────────────────────────
    def text(self, msg: str, cx: int, cy: int, font=None, color=C_WHITE,
             shadow: bool = False):
        f = font or self.fonts.md
        if shadow:
            ts = f.render(msg, True, (0, 0, 0))
            self.surf.blit(ts, ts.get_rect(center=(cx + 2, cy + 2)))
        ts = f.render(msg, True, color)
        self.surf.blit(ts, ts.get_rect(center=(cx, cy)))

    def text_left(self, msg: str, x: int, y: int, font=None, color=C_WHITE):
        f = font or self.fonts.sm
        self.surf.blit(f.render(msg, True, color), (x, y))

    # ── STAR ─────────────────────────────────────────────────────────────────
    def star(self, cx: int, cy: int, size: int, color, outline=(140, 90, 8)):
        pts = []
        for k in range(10):
            angle = math.pi / 2 - k * math.pi / 5
            r = size if k % 2 == 0 else size * 0.42
            pts.append((cx + r * math.cos(angle), cy - r * math.sin(angle)))
        pygame.draw.polygon(self.surf, color, pts)
        pygame.draw.polygon(self.surf, outline, pts, width=2)

    # ── HUD ──────────────────────────────────────────────────────────────────
    def hud(self, score: int, level: int, lives: int, wallet: int,
            factory, pause_rect: pygame.Rect):
        pygame.draw.rect(self.surf, C_HUD_BG, (0, 0, SCREEN_W, 70))
        pygame.draw.line(self.surf, C_GOLD, (0, 70), (SCREEN_W, 70), 2)

        self.text_left(f"SCORE  {score:,}", 15, 10, color=C_WHITE)
        self.text_left(f"LEVEL  {level}",   15, 38, color=C_GRASS)

        # wallet and hearts
        panel_w = 180
        panel_x = SCREEN_W // 2 - panel_w // 2
        pygame.draw.rect(self.surf, (18, 28, 42), (panel_x, 12, panel_w, 32), border_radius=16)
        pygame.draw.rect(self.surf, (36, 48, 72), (panel_x + 2, 14, panel_w - 4, 28), border_radius=14)
        self.surf.blit(factory.get("coin"), (panel_x + 16, 16))
        self.text_left(str(wallet), panel_x + 46, 18, color=(255, 210, 80))

        for i in range(3):
            if i < lives:
                self.surf.blit(factory.get("heart"), (panel_x + 96 + i * 20, 16))

        # pause button
        shadow = pause_rect.move(2, 3)
        pygame.draw.rect(self.surf, (8, 14, 24), shadow, border_radius=8)
        pygame.draw.rect(self.surf, (45, 70, 120), (pause_rect.x, pause_rect.y, pause_rect.w, pause_rect.h), border_radius=8)
        pygame.draw.rect(self.surf, (70, 110, 180), (pause_rect.x + 2, pause_rect.y + 2, pause_rect.w - 4, pause_rect.h - 4), border_radius=7)
        pygame.draw.rect(self.surf, (255, 255, 255), (pause_rect.x + 10, pause_rect.y + 8, 5, 18))
        pygame.draw.rect(self.surf, (255, 255, 255), (pause_rect.x + 20, pause_rect.y + 8, 5, 18))

    # ── PROGRESS BAR ─────────────────────────────────────────────────────────
    def progress_bar(self, cx: int, cy: int, w: int, h: int,
                     pct: float, fg_color, bg_color=(40, 40, 40)):
        bg = pygame.Rect(cx - w // 2, cy - h // 2, w, h)
        fg = pygame.Rect(cx - w // 2, cy - h // 2, int(pct * w), h)
        pygame.draw.rect(self.surf, bg_color, bg, border_radius=h // 2)
        if fg.width > 0:
            pygame.draw.rect(self.surf, fg_color, fg, border_radius=h // 2)
        pygame.draw.rect(self.surf, C_BLACK, bg, width=1, border_radius=h // 2)

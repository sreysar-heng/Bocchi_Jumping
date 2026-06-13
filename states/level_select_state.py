"""states/level_select_state.py"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, SCREEN_H, C_WHITE, C_GOLD, C_BTN_LTBLUE, C_BTN_RED


class LevelSelectState(BaseState):
    def draw(self):
        g, ui = self.game, self.game.ui

        glow = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
        pygame.draw.circle(glow, (100, 140, 255, 24), (90, 180), 140)
        pygame.draw.circle(glow, (255, 190, 80, 20), (340, 160), 120)
        g.screen.blit(glow, (0, 0))

        ui.panel("SELECT LEVEL", SCREEN_W // 2, 360, 400, 370, hdr_color=(58, 80, 130))

        ui.text("Choose a stage", SCREEN_W // 2, 246, g.fonts.sm, (220, 230, 245), shadow=True)
        ui.text("Collect stars and unlock your path", SCREEN_W // 2, 270, g.fonts.small, (180, 200, 220), shadow=True)

        card_w, card_h, gap = 58, 58, 14
        sx = SCREEN_W // 2 - ((5 * card_w) + (4 * gap)) // 2
        sy = 300
        grid: list[tuple[int, pygame.Rect]] = []

        for idx in range(10):
            row = idx // 5
            col = idx % 5
            lvl = idx + 1
            br = pygame.Rect(sx + col * (card_w + gap), sy + row * (card_h + gap + 8), card_w, card_h)
            grid.append((lvl, br))

            shadow = br.move(3, 5)
            pygame.draw.rect(g.screen, (10, 16, 28), shadow, border_radius=16)
            pygame.draw.rect(g.screen, (70, 100, 145), br, border_radius=16)
            pygame.draw.rect(g.screen, (255, 220, 120), br, width=2, border_radius=16)
            pygame.draw.rect(g.screen, (110, 140, 190), br.inflate(-6, -6), width=1, border_radius=12)

            ns = g.fonts.num.render(str(lvl), True, C_WHITE)
            g.screen.blit(ns, ns.get_rect(center=(br.centerx, br.centery - 8)))

            earned = g.save_data["level_stars"].get(str(lvl), 0)
            star_y = br.bottom - 9
            for i, ox in enumerate([-14, 0, 14]):
                c = C_GOLD if earned >= i + 1 else (70, 82, 95)
                sz = 5 if ox == 0 else 4
                ui.star(br.centerx + ox, star_y, sz, c)

            if earned > 0:
                pygame.draw.circle(g.screen, (40, 180, 90), (br.right - 8, br.top + 8), 6)

        b_back = ui.button("← MENU", SCREEN_W // 2, 590, 160, 44, C_BTN_RED)
        if g.mouse_clicked:
            if b_back.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("main_menu")
            for lvl, br in grid:
                if br.collidepoint(g.mouse_pos):
                    g.sound.play("select"); g.start_level(lvl)

"""states/win_state.py"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, C_WHITE, C_GOLD, C_BTN_GREEN, C_BTN_BLUE, C_BTN_RED


class WinState(BaseState):
    def draw(self):
        g, ui = self.game, self.game.ui
        ui.panel("LEVEL CLEAR!", SCREEN_W // 2, 380, 360, 310, hdr_color=C_BTN_GREEN)

        # stars
        earned = g.save_data["level_stars"].get(str(g.selected_level), 0)
        for i, (ox, oy, sz) in enumerate([(-58, 196, 20), (0, 180, 28), (58, 196, 20)]):
            c = C_GOLD if earned >= i + 1 else (60, 68, 78)
            ui.star(SCREEN_W // 2 + ox, oy, sz, c)

        # stat boxes
        for ox, label, value, col in [
            (-75, "SCORE",       f"{int(g.current_score):,}", C_WHITE),
            ( 75, "COIN BONUS",  f"+{g.session_coins * 10}",  C_GOLD),
        ]:
            r = ui.small_panel(SCREEN_W // 2 + ox, 350, 130, 58, color=(22, 32, 50))
            ls = g.fonts.small.render(label, True, (190, 200, 220))
            vs = g.fonts.num.render(value, True, col)
            g.screen.blit(ls, ls.get_rect(center=(r.centerx, r.top + 14)))
            g.screen.blit(vs, vs.get_rect(center=(r.centerx, r.bottom - 16)))

        g.particles.update_and_draw(g.screen)

        next_label = "NEXT LEVEL " if g.selected_level < 10 else "ALL CLEAR!"
        b_next = ui.button(next_label,  SCREEN_W // 2, 532, 230, 50, C_BTN_GREEN)
        b_home = ui.button("LEVELS",  SCREEN_W // 2, 598, 200, 44, C_BTN_BLUE)

        if g.mouse_clicked:
            if b_next.collidepoint(g.mouse_pos):
                g.sound.play("click")
                if g.selected_level < 10:
                    g.start_level(g.selected_level + 1)
                else:
                    g.change_state("level_select")
            elif b_home.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("level_select")

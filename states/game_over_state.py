"""states/game_over_state.py"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, C_WHITE, C_GOLD, C_BTN_GREEN, C_BTN_BLUE, C_BTN_RED


class GameOverState(BaseState):
    def draw(self):
        g, ui = self.game, self.game.ui
        ui.panel("GAME OVER", SCREEN_W // 2, 340, 330, 280, hdr_color=C_BTN_RED)

        ui.text("Final Score", SCREEN_W // 2, 268, g.fonts.sm, (220, 230, 245))
        ui.text(f"{int(g.current_score):,}", SCREEN_W // 2, 305, g.fonts.lg, C_GOLD, shadow=True)

        ui.text(f"Coins collected:  {g.session_coins}", SCREEN_W // 2, 348, g.fonts.sm, C_WHITE)

        panel = ui.small_panel(SCREEN_W // 2, 380, 220, 34, color=(20, 35, 60))
        ui.text("Keep going — you can do it!", SCREEN_W // 2, 380, g.fonts.sm, (255, 220, 120))

        b_retry = ui.button("TRY AGAIN",  SCREEN_W // 2, 450, 200, 48, C_BTN_GREEN)
        b_home  = ui.button("LEVELS",     SCREEN_W // 2, 512, 200, 48, C_BTN_BLUE)
        b_menu  = ui.button("MAIN MENU",  SCREEN_W // 2, 574, 200, 48, C_BTN_RED)

        if g.mouse_clicked:
            if b_retry.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.start_level(g.selected_level)
            elif b_home.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("level_select")
            elif b_menu.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("main_menu")

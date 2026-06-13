"""states/pause_state.py"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, C_BTN_GREEN, C_BTN_BLUE, C_BTN_RED


class PauseState(BaseState):
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.change_state("gameplay")

    def draw(self):
        g, ui = self.game, self.game.ui
        overlay = pygame.Surface((SCREEN_W, 768), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 140))
        g.screen.blit(overlay, (0, 0))

        ui.panel("PAUSED", SCREEN_W // 2, 360, 300, 240, hdr_color=(70, 95, 150))
        ui.text("Take a breath and continue when ready", SCREEN_W // 2, 270, g.fonts.small, (215, 225, 240), shadow=True)

        b_res  = ui.button("RESUME",      SCREEN_W // 2, 320, 220, 48, C_BTN_GREEN)
        b_lvls = ui.button("LEVELS",     SCREEN_W // 2, 380, 220, 48, C_BTN_BLUE)
        b_menu = ui.button("MAIN MENU",  SCREEN_W // 2, 440, 220, 48, C_BTN_RED)

        if g.mouse_clicked:
            if b_res.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("gameplay")
            elif b_lvls.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("level_select")
            elif b_menu.collidepoint(g.mouse_pos):
                g.sound.play("click"); g.change_state("main_menu")

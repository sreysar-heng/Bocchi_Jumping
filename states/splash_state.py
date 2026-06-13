"""states/splash_state.py"""
import math
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, C_WHITE, C_BTN_GREEN


class SplashState(BaseState):
    def __init__(self, game):
        super().__init__(game)
        self._progress = 0.0

    def update(self):
        self._progress += 1.8
        if self._progress >= 100:
            self.game.change_state("main_menu")

    def draw(self):
        g  = self.game
        ui = g.ui
        tk = g.tick

        # pulsing glow title
        gv = int(180 + math.sin(tk * 0.12) * 75)
        ui.text("BOCCHI JUMPING", SCREEN_W // 2 + 2, 282, g.fonts.lg, (gv, gv, 40), shadow=False)
        ui.text("BOCCHI JUMPING", SCREEN_W // 2,     280, g.fonts.lg, C_WHITE)

        # subtitle
        ui.text("Ultra Premium Edition", SCREEN_W // 2, 330, g.fonts.sm, (200, 200, 255))

        # player sprite bouncing
        bob = int(math.sin(tk * 0.1) * 12)
        spr = g.factory.get("player_right")
        g.screen.blit(spr, (SCREEN_W // 2 - 18, 380 + bob))

        # loading bar
        pct = min(self._progress / 100, 1.0)
        ui.text("Loading...", SCREEN_W // 2, 498, g.fonts.sm, (180, 190, 210))
        ui.progress_bar(SCREEN_W // 2, 520, 240, 18, pct, C_BTN_GREEN)

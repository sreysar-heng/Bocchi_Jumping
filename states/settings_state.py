"""states/settings_state.py"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, C_WHITE, C_GOLD, C_BTN_GREEN, C_BTN_RED, C_BTN_BLUE, C_BTN_YELLOW
from core.save_manager import SaveManager


class SettingsState(BaseState):
    def draw(self):
        g, ui = self.game, self.game.ui
        ui.panel("SETTINGS", SCREEN_W // 2, 360, 350, 360)

        vol_pct = int(g.sound.master_volume * 100)

        # Volume row
        ui.text("Master Volume", SCREEN_W // 2, 268, color=C_WHITE)
        ui.progress_bar(SCREEN_W // 2, 296, 240, 16, vol_pct / 100, C_BTN_GREEN)
        ui.text(f"{vol_pct}%", SCREEN_W // 2, 318, g.fonts.sm, C_GOLD)

        b_up   = ui.button("+", SCREEN_W // 2 - 50, 348, 70, 38, C_BTN_GREEN)
        b_down = ui.button("–", SCREEN_W // 2 + 50, 348, 70, 38, C_BTN_RED)

        # Divider
        pygame.draw.line(g.screen, (60, 70, 90), (SCREEN_W // 2 - 140, 378), (SCREEN_W // 2 + 140, 378), 1)

        # High score reset
        ui.text(f"High Score: {g.save_data['high_score']:,}", SCREEN_W // 2, 404, color=C_WHITE)
        b_reset = ui.button("Reset Score", SCREEN_W // 2, 440, 180, 40, C_BTN_YELLOW)

        # Controls reminder
        ui.text("← → / A D  to move", SCREEN_W // 2, 480, g.fonts.sm, (170, 180, 200))
        ui.text("ESC = Pause", SCREEN_W // 2, 502, g.fonts.sm, (170, 180, 200))

        b_save = ui.button("SAVE & BACK", SCREEN_W // 2, 548, 200, 46, C_BTN_BLUE)

        if g.mouse_clicked:
            if b_up.collidepoint(g.mouse_pos):
                g.sound.set_master(g.sound.master_volume + 0.1)
                g.save_data["master_volume"] = g.sound.master_volume
                g.sound.play("click")
            elif b_down.collidepoint(g.mouse_pos):
                g.sound.set_master(g.sound.master_volume - 0.1)
                g.save_data["master_volume"] = g.sound.master_volume
                g.sound.play("click")
            elif b_reset.collidepoint(g.mouse_pos):
                g.save_data["high_score"] = 0
                g.sound.play("click")
            elif b_save.collidepoint(g.mouse_pos):
                SaveManager.save(g.save_data)
                g.sound.play("click")
                g.change_state("main_menu")

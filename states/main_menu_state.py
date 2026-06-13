"""states/main_menu_state.py"""
import math
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, SCREEN_H, C_WHITE, C_GOLD, C_WOOD_D
from core.constants import C_BTN_GREEN, C_BTN_YELLOW, C_BTN_BLUE, C_BTN_RED


class MainMenuState(BaseState):
    def draw(self):
        g, ui = self.game, self.game.ui
        tk = g.tick

        # menu icon and logo
        icon_center = (SCREEN_W // 2, 72)
        bob = int(math.sin(tk * 0.12) * 4)

        pygame.draw.circle(g.screen, (18, 28, 42), (icon_center[0] + 2, icon_center[1] + 3), 42)
        pygame.draw.circle(g.screen, (255, 215, 90), icon_center, 40)
        pygame.draw.circle(g.screen, (220, 145, 30), icon_center, 40, width=3)
        g.screen.blit(g.factory.get("player_right"), (icon_center[0] - 18, icon_center[1] - 26 + bob))

        gv = int(200 + math.sin(tk * 0.08) * 55)
        ui.text("BOCCHI", SCREEN_W // 2, 110, g.fonts.xl, (gv, gv, 60), shadow=True)
        ui.text("JUMPING", SCREEN_W // 2, 158, g.fonts.xl, C_WHITE, shadow=True)

        # high score badge
        panel = ui.small_panel(SCREEN_W // 2, 212, 260, 38, color=(20, 35, 60))
        hs = g.fonts.sm.render(f"  BEST SCORE:  {g.save_data['high_score']:,}", True, C_GOLD)
        g.screen.blit(hs, hs.get_rect(center=panel.center))

        # wallet top-right
        pygame.draw.rect(g.screen, (0, 0, 0), (SCREEN_W - 118, 12, 105, 30), border_radius=14)
        g.screen.blit(g.factory.get("coin"), (SCREEN_W - 112, 15))
        ui.text_left(str(g.save_data["wallet_coins"]), SCREEN_W - 82, 15, color=C_GOLD)

        b_play = ui.button("PLAY GAME",  SCREEN_W // 2, 310, 250, 54, C_BTN_GREEN)
        b_shop = ui.button("COIN SHOP",  SCREEN_W // 2, 378, 250, 54, C_BTN_YELLOW)
        b_sett = ui.button("SETTINGS",   SCREEN_W // 2, 446, 250, 54, C_BTN_BLUE)
        b_exit = ui.button("EXIT",        SCREEN_W // 2, 514, 250, 54, C_BTN_RED)

        if g.mouse_clicked:
            if b_play.collidepoint(g.mouse_pos): g.sound.play("click"); g.change_state("level_select")
            elif b_shop.collidepoint(g.mouse_pos): g.sound.play("click"); g.change_state("shop")
            elif b_sett.collidepoint(g.mouse_pos): g.sound.play("click"); g.change_state("settings")
            elif b_exit.collidepoint(g.mouse_pos): g.running = False

"""states/shop_state.py"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, C_WHITE, C_GOLD, C_BTN_RED, C_BTN_GREEN


_ITEMS = [
    {"name": "Extra Life",   "desc": "+1 life in next run",  "price": 50,  "icon": "♥"},
    {"name": "Coin Magnet",  "desc": "Auto-collect nearby",  "price": 100, "icon": "✦"},
    {"name": "Shield",       "desc": "Block one ghost hit",  "price": 150, "icon": "◈"},
    {"name": "Speed Boost",  "desc": "Run 30% faster",       "price": 200, "icon": "⚡"},
]


class ShopState(BaseState):
    def draw(self):
        g, ui = self.game, self.game.ui
        ui.panel("COIN SHOP", SCREEN_W // 2, 370, 360, 360)

        # wallet
        ui.text(f"Your Coins:  {g.save_data['wallet_coins']}", SCREEN_W // 2, 250, color=C_GOLD)

        for i, item in enumerate(_ITEMS):
            by = 295 + i * 68
            r  = ui.small_panel(SCREEN_W // 2, by, 320, 56, color=(30, 40, 60))

            # icon
            icon_font_name = None
            for family in ["Segoe UI Symbol", "Segoe UI", "Arial Unicode MS", "Noto Sans Symbols", "DejaVu Sans", "Arial"]:
                font = pygame.font.SysFont(family, 24, bold=True)
                test = font.render("♥", True, C_GOLD)
                if test.get_width() > 4:
                    icon_font_name = family
                    break
            if icon_font_name is None:
                icon_font_name = "Arial"
            icon_font = pygame.font.SysFont(icon_font_name, 24, bold=True)
            icon_bg = pygame.Rect(r.x + 10, r.y + 8, 34, 34)
            pygame.draw.rect(g.screen, (18, 28, 42), icon_bg, border_radius=10)
            pygame.draw.rect(g.screen, (70, 110, 180), icon_bg, width=2, border_radius=10)
            icon_s = icon_font.render(item["icon"], True, C_GOLD)
            g.screen.blit(icon_s, icon_s.get_rect(center=icon_bg.center))

            # name + desc
            ui.text_left(item["name"], r.x + 55, r.y + 8,  font=g.fonts.sm, color=C_WHITE)
            ui.text_left(item["desc"], r.x + 55, r.y + 28, font=g.fonts.small, color=(180, 190, 210))

            # price button
            price_btn = ui.button(f"{item['price']} ¢", r.right - 75, by, 80, 36, C_BTN_GREEN)
            if g.mouse_clicked and price_btn.collidepoint(g.mouse_pos):
                if g.save_data["wallet_coins"] >= item["price"]:
                    g.save_data["wallet_coins"] -= item["price"]
                    g.sound.play("coin")

        b_back = ui.button("← BACK", SCREEN_W // 2, 565, 160, 44, C_BTN_RED)
        if g.mouse_clicked and b_back.collidepoint(g.mouse_pos):
            g.sound.play("click"); g.change_state("main_menu")

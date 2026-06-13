"""
core/game.py
Top-level Game controller.  Owns the screen, clock, all subsystems,
and the active GameState.  States never import each other directly —
they call game.change_state(name) instead.
"""

import sys
import random
import pygame

from core.constants   import SCREEN_W, SCREEN_H, FPS, TITLE
from core.save_manager import SaveManager
from assets.sound_manager  import SoundManager
from assets.sprite_factory import SpriteFactory
from ui.font_registry  import FontRegistry
from ui.ui_renderer    import UIRenderer
from ui.particle_system import ParticleSystem


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()

        # ── subsystems ──────────────────────────────────────────────────────
        self.save_data = SaveManager.load()
        self.sound     = SoundManager(self.save_data)
        self.factory   = SpriteFactory()
        self.fonts     = FontRegistry()
        self.ui        = UIRenderer(self.screen, self.fonts)
        self.particles = ParticleSystem()

        # ── runtime ─────────────────────────────────────────────────────────
        self.tick:          int   = 0
        self.running:       bool  = True
        self.mouse_pos:     tuple = (0, 0)
        self.mouse_clicked: bool  = False

        # ── gameplay session ─────────────────────────────────────────────────
        self.level          = None   # set by start_level()
        self.camera_y:      float = 0.0
        self.current_score: float = 0.0
        self.session_coins: int   = 0
        self.lives:         int   = 3
        self.selected_level: int  = 1

        # ── environment ─────────────────────────────────────────────────────
        self.clouds = [
            {
                "x":     random.randint(0, SCREEN_W),
                "y":     random.randint(40, 580),
                "speed": random.uniform(0.15, 0.45),
                "w":     random.randint(70, 120),
            }
            for _ in range(5)
        ]
        self.stars = [
            {
                "x":    random.randint(0, SCREEN_W),
                "y":    random.randint(0, SCREEN_H),
                "size": random.randint(1, 2),
             "phase": random.uniform(0, 6.28),
            }
            for _ in range(25)
        ]

        # ── lazy-import states to avoid circular dependencies ───────────────
        self._states: dict = {}
        self._active_state = None
        self._build_states()
        self.change_state("splash")

    # ── state management ────────────────────────────────────────────────────
    def _build_states(self):
        # imported here to keep imports one-directional
        from states.splash_state       import SplashState
        from states.main_menu_state    import MainMenuState
        from states.shop_state         import ShopState
        from states.settings_state     import SettingsState
        from states.level_select_state import LevelSelectState
        from states.gameplay_state     import GameplayState
        from states.pause_state        import PauseState
        from states.game_over_state    import GameOverState
        from states.win_state          import WinState

        self._states = {
            "splash":       SplashState(self),
            "main_menu":    MainMenuState(self),
            "shop":         ShopState(self),
            "settings":     SettingsState(self),
            "level_select": LevelSelectState(self),
            "gameplay":     GameplayState(self),
            "pause":        PauseState(self),
            "game_over":    GameOverState(self),
            "win":          WinState(self),
        }

    def change_state(self, name: str):
        self._active_state = self._states[name]

    def start_level(self, number: int):
        from entities.level import Level
        self.selected_level = number
        self.current_score  = 0.0
        self.session_coins  = 0
        self.camera_y       = 0.0
        self.lives          = 3
        self.particles.clear()
        self.level = Level(number)
        self.change_state("gameplay")

    # ── main loop ───────────────────────────────────────────────────────────
    def run(self):
        while self.running:
            self.tick += 1
            self.mouse_pos     = pygame.mouse.get_pos()
            self.mouse_clicked = False

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.mouse_clicked = True
                self._active_state.handle_event(event)

            self.ui.draw_background(self.clouds, self.stars, self.tick, self.selected_level)
            self._active_state.update()
            self._active_state.draw()

            pygame.display.flip()
            self.clock.tick(FPS)

        SaveManager.save(self.save_data)
        pygame.quit()
        sys.exit()

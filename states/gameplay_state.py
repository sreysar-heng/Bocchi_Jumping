"""states/gameplay_state.py  — core game loop"""
import pygame
from states.base_state import BaseState
from core.constants import SCREEN_W, SCREEN_H, C_BTN_BLUE
from entities.player import Player

_PAUSE_BTN = pygame.Rect(SCREEN_W - 46, 15, 34, 34)


class GameplayState(BaseState):
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.change_state("pause")

    def update(self):
        g   = self.game
        lvl = g.level
        keys = pygame.key.get_pressed()

        lvl.player.update(keys)
        lvl.update(g.tick)

        # ── camera scroll ──────────────────────────────────────────────
        if lvl.player.rect.y < SCREEN_H // 2 + g.camera_y:
            delta = (SCREEN_H // 2 + g.camera_y) - lvl.player.rect.y
            g.camera_y     -= delta
            g.current_score += delta

        # ── platform collision & auto-jump ─────────────────────────────
        if lvl.player.vy > 0:
            for plat in lvl.platforms:
                if (lvl.player.rect.colliderect(plat.rect) and
                        lvl.player.rect.bottom <= plat.rect.top + 14):
                    lvl.player.vy = Player.JUMP_FORCE if hasattr(Player, 'JUMP_FORCE') else -14.5
                    from core.constants import JUMP_FORCE
                    lvl.player.vy = JUMP_FORCE
                    g.particles.emit_jump(
                        lvl.player.rect.centerx,
                        lvl.player.rect.bottom - g.camera_y
                    )
                    g.sound.play("jump")
                    break   # only one platform per frame

        # ── coin collection ────────────────────────────────────────────
        for c in lvl.coins:
            if not c.collected and lvl.player.rect.colliderect(c.rect):
                c.collected = True
                g.session_coins += 1
                g.save_data["wallet_coins"] += 10
                g.particles.emit_coin(c.rect.centerx, c.rect.centery - g.camera_y)
                g.sound.play("coin")

        # ── enemy hits ─────────────────────────────────────────────────
        for e in lvl.enemies[:]:
            if lvl.player.rect.colliderect(e.rect):
                lvl.enemies.remove(e)
                g.lives -= 1
                lvl.player.vy = -9.0
                g.particles.emit_hit(e.rect.centerx, e.rect.centery - g.camera_y)
                g.sound.play("hit")
                if g.lives <= 0:
                    g.sound.play("gameover")
                    g.change_state("game_over")
                    return

        # ── trophy reached ─────────────────────────────────────────────
        if lvl.player.rect.colliderect(lvl.trophy_rect):
            if g.current_score > g.save_data["high_score"]:
                g.save_data["high_score"] = int(g.current_score)
            stars = 3 if g.session_coins >= 5 else (2 if g.session_coins >= 2 else 1)
            key   = str(g.selected_level)
            if stars > g.save_data["level_stars"].get(key, 0):
                g.save_data["level_stars"][key] = stars
            from core.save_manager import SaveManager
            SaveManager.save(g.save_data)
            g.particles.emit_win_burst()
            g.sound.play("win")
            g.change_state("win")
            return

        # ── fall off screen ────────────────────────────────────────────
        if lvl.player.rect.y > SCREEN_H + g.camera_y + 50:
            g.lives -= 1
            g.sound.play("hit")
            if g.lives <= 0:
                g.sound.play("gameover")
                g.change_state("game_over")
            else:
                lvl.player.reset(200, int(g.camera_y) + 200)

        # ── pause button ───────────────────────────────────────────────
        if g.mouse_clicked and _PAUSE_BTN.collidepoint(g.mouse_pos):
            g.sound.play("click"); g.change_state("pause")

    def draw(self):
        g = self.game
        g.level.draw(g.screen, g.factory, g.camera_y)
        g.level.player.draw(g.screen, g.factory, g.camera_y)
        g.particles.update_and_draw(g.screen)
        g.ui.hud(int(g.current_score), g.selected_level, g.lives,
                 g.save_data["wallet_coins"], g.factory, _PAUSE_BTN)

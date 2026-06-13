"""
Bocchi Jumping — Main Entry Point
Run this file to start the game.
"""

import pygame
from core.game import Game


def main():
    pygame.init()
    pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

"""
core/constants.py
All magic numbers and colour values live here — import from everywhere.
"""

# ── Window ────────────────────────────────────────────────────────────────────
SCREEN_W  = 432
SCREEN_H  = 768
FPS       = 60
TITLE     = "Bocchi Jumping"

# ── Physics ───────────────────────────────────────────────────────────────────
GRAVITY      = 0.48
JUMP_FORCE   = -14.5
PLAYER_SPEED = 6.5

# ── Colours ───────────────────────────────────────────────────────────────────
C_SKY        = (35,  92, 148)
C_DEEP       = (16,  38,  69)
C_WOOD_D     = (46,  26,  12)
C_WOOD_L     = (133, 79,  33)
C_GOLD       = (235, 175,  25)
C_WHITE      = (255, 255, 255)
C_BLACK      = (  0,   0,   0)
C_GRASS      = ( 68, 148,  34)

C_BTN_GREEN  = ( 94, 172,  32)
C_BTN_BLUE   = ( 41, 105, 196)
C_BTN_LTBLUE = ( 53, 120, 212)
C_BTN_YELLOW = (230, 155,  18)
C_BTN_RED    = (212,  54,  40)
C_HUD_BG     = ( 15,  25,  40)

# ── File paths ────────────────────────────────────────────────────────────────
SAVE_FILE    = "save_data.json"

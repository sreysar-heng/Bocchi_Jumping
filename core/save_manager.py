"""
core/save_manager.py
Handles reading and writing player progress to JSON.
"""

import json
import os
from core.constants import SAVE_FILE


class SaveManager:

    DEFAULTS = {
        "high_score":   0,
        "wallet_coins": 250,
        "level_stars":  {str(i): 0 for i in range(1, 11)},
        "sfx_volume":   0.8,
        "master_volume": 0.7,
    }

    @staticmethod
    def load() -> dict:
        data = dict(SaveManager.DEFAULTS)
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r") as f:
                    saved = json.load(f)
                    data.update(saved)
            except Exception:
                pass
        return data

    @staticmethod
    def save(data: dict):
        try:
            with open(SAVE_FILE, "w") as f:
                json.dump(data, f, indent=2)
        except Exception:
            pass

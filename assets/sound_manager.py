"""
assets/sound_manager.py
Generates every sound effect procedurally using pure Python + array module.
No .wav/.mp3 files required.  All tones are created at init time and cached.

Public API
----------
  sound.play(name)          → plays a cached sound
  sound.set_master(0.0–1.0) → adjusts all volumes
"""

import array
import math
import random
import pygame


class SoundManager:

    _RATE = 44100   # sample rate

    # Map sound names → (volume multiplier, description)
    _CATALOGUE = {
        "jump":     0.7,
        "land":     0.6,
        "coin":     0.8,
        "hit":      0.9,
        "win":      0.6,
        "gameover": 0.7,
        "click":    0.5,
        "select":   0.6,
        "levelup":  0.7,
    }

    def __init__(self, save_data: dict):
        self._master: float = float(save_data.get("master_volume", 0.7))
        self._cache:  dict  = {}
        self._build_all()

    # ── public ──────────────────────────────────────────────────────────────
    def play(self, name: str):
        snd = self._cache.get(name)
        if snd:
            snd.play()

    def set_master(self, v: float):
        self._master = max(0.0, min(1.0, v))
        self._apply_volumes()

    @property
    def master_volume(self) -> float:
        return self._master

    # ── build ────────────────────────────────────────────────────────────────
    def _build_all(self):
        self._cache["jump"]     = self._tone(freq=520,  dur=0.09, wave="square",  env="decay")
        self._cache["land"]     = self._tone(freq=180,  dur=0.06, wave="noise",   env="sharp")
        self._cache["coin"]     = self._tone(freq=880,  dur=0.13, wave="sine",    env="decay")
        self._cache["hit"]      = self._tone(freq=120,  dur=0.20, wave="noise",   env="decay")
        self._cache["click"]    = self._tone(freq=1200, dur=0.04, wave="square",  env="sharp")
        self._cache["select"]   = self._tone(freq=660,  dur=0.07, wave="sine",    env="decay")
        self._cache["win"]      = self._chord([523, 659, 784, 1046], dur=0.55, env="sustain")
        self._cache["gameover"] = self._chord([392, 330, 261],       dur=0.65, env="fall")
        self._cache["levelup"]  = self._chord([659, 784, 1046],      dur=0.40, env="decay")
        self._apply_volumes()

    def _apply_volumes(self):
        for name, snd in self._cache.items():
            base = self._CATALOGUE.get(name, 0.7)
            snd.set_volume(base * self._master)

    # ── waveform builders ────────────────────────────────────────────────────
    def _tone(self, freq: float, dur: float, wave: str, env: str) -> pygame.mixer.Sound:
        n   = int(self._RATE * dur)
        buf = array.array("h", [0] * (n * 2))

        for i in range(n):
            t     = i / self._RATE
            phase = 2 * math.pi * freq * t

            if wave == "sine":
                s = math.sin(phase)
            elif wave == "square":
                s = 1.0 if math.sin(phase) >= 0 else -1.0
            elif wave == "sawtooth":
                s = 2.0 * (freq * t - math.floor(0.5 + freq * t))
            elif wave == "noise":
                s = random.uniform(-1.0, 1.0)
            else:
                s = math.sin(phase)

            ratio = i / n
            a = self._envelope(ratio, env)
            v = int(s * a * 28000)
            buf[i * 2]     = v
            buf[i * 2 + 1] = v

        return pygame.mixer.Sound(buffer=buf)

    def _chord(self, freqs: list, dur: float, env: str) -> pygame.mixer.Sound:
        n   = int(self._RATE * dur)
        buf = array.array("h", [0] * (n * 2))

        for i in range(n):
            t     = i / self._RATE
            s     = sum(math.sin(2 * math.pi * f * t) for f in freqs) / len(freqs)
            ratio = i / n
            a     = self._envelope(ratio, env)
            v     = int(s * a * 26000)
            buf[i * 2]     = v
            buf[i * 2 + 1] = v

        return pygame.mixer.Sound(buffer=buf)

    @staticmethod
    def _envelope(ratio: float, env: str) -> float:
        if env == "decay":
            return (1.0 - ratio) ** 1.5
        elif env == "sharp":
            return (1.0 - ratio) ** 5
        elif env == "sustain":
            return 0.9 if ratio < 0.7 else (1.0 - ratio) / 0.3 * 0.9
        elif env == "fall":
            return (1.0 - ratio) * 0.85
        else:
            return 1.0

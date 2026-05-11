"""
constants.py
------------
Tüm proje genelinde kullanılan sabit değerleri barındırır.
Magic number kullanımını önler, tek noktadan yönetim sağlar.
"""

# ── Oyun Ayarları ──────────────────────────────────────────────
MAX_WRONG_EASY: int = 8
MAX_WRONG_MEDIUM: int = 6
MAX_WRONG_HARD: int = 4

# ── Puan Sistemi ───────────────────────────────────────────────
BASE_SCORE: int = 100
BONUS_PER_REMAINING_LIFE: int = 20
PENALTY_PER_WRONG: int = 10
DIFFICULTY_MULTIPLIER: dict[str, float] = {
    "easy":   1.0,
    "medium": 1.5,
    "hard":   2.0,
}

# ── Dosya Yolları ──────────────────────────────────────────────
import os as _os
_BASE = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

WORDS_EASY_PATH:   str = _os.path.join(_BASE, "data", "words_easy.txt")
WORDS_MEDIUM_PATH: str = _os.path.join(_BASE, "data", "words_medium.txt")
WORDS_HARD_PATH:   str = _os.path.join(_BASE, "data", "words_hard.txt")
STATS_PATH:        str = _os.path.join(_BASE, "saves", "stats.json")

# ── UI Sabitleri ───────────────────────────────────────────────
LINE_WIDTH: int = 60
SEPARATOR_CHAR: str = "═"
INNER_CHAR: str = "─"

# ── Renkler (ANSI) ─────────────────────────────────────────────
class Color:
    RESET   = "\033[0m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    MAGENTA = "\033[95m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    WHITE   = "\033[97m"

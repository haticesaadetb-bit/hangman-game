"""
helpers.py
----------
Genel amaçlı yardımcı fonksiyonlar.
Oyun mantığıyla doğrudan ilgisi olmayan küçük araçlar burada toplanır.
"""

from __future__ import annotations
import os
import time
from utils.constants import Color, LINE_WIDTH, SEPARATOR_CHAR


def clear_screen() -> None:
    """İşletim sistemine uygun ekran temizleme."""
    os.system("cls" if os.name == "nt" else "clear")


def print_separator(char: str = SEPARATOR_CHAR, width: int = LINE_WIDTH) -> None:
    """Görsel ayraç yazdırır."""
    print(Color.DIM + char * width + Color.RESET)


def print_centered(text: str, width: int = LINE_WIDTH) -> None:
    """Metni ortalayarak yazdırır."""
    print(text.center(width))


def slow_print(text: str, delay: float = 0.03) -> None:
    """Metni animasyonlu şekilde karakter karakter yazdırır."""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def format_time(seconds: float) -> str:
    """Saniyeyi MM:SS formatına çevirir."""
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes:02d}:{secs:02d}"


def colorize(text: str, color: str) -> str:
    """Metni verilen ANSI renk koduyla sarar."""
    return f"{color}{text}{Color.RESET}"

"""
ascii_art.py
------------
Adam asmaca ASCII çizimlerini ve dekoratif başlıkları sağlayan modül.
Tüm görsel sanatsal içerik burada merkezi olarak yönetilir.
"""

from __future__ import annotations
from utils.constants import Color


# ── Adam Asmaca Çizimleri ──────────────────────────────────────
# Index 0 = hiç hata yok, sonraki her index bir hata daha.
# Maksimum 8 aşama desteklenir (EASY için 8 hak).

_HANGMAN_STAGES: list[str] = [
    # 0 - Temiz
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    # 1
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    # 2
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    # 3
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    # 4
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    # 5
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    # 6
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
    # 7 - Neredeyse öldü
    r"""
  +---+
  |   |
 [O   |
 /|\  |
 / \  |
      |
=========
""",
    # 8 - Tamamen asıldı
    r"""
  +---+
  |   |
 [O]  |
 /|\  |
 / \  |
      |
=========
""",
]


class AsciiArt:
    """ASCII sanat çizimlerini sunan sınıf."""

    @staticmethod
    def get_hangman(wrong_count: int, max_wrong: int) -> str:
        """
        Mevcut hata sayısına göre uygun adam asmaca çizimini döner.
        Farklı zorluk seviyelerine (farklı max_wrong) ölçeklenir.
        """
        total_stages = len(_HANGMAN_STAGES)
        # Hataları mevcut sahne sayısına orantılı olarak eşle
        stage_index = round((wrong_count / max_wrong) * (total_stages - 1))
        stage_index = min(stage_index, total_stages - 1)

        drawing = _HANGMAN_STAGES[stage_index]

        # Hata sayısına göre renk değiştir
        if wrong_count == 0:
            color = Color.GREEN
        elif wrong_count < max_wrong // 2:
            color = Color.YELLOW
        else:
            color = Color.RED

        return color + drawing + Color.RESET

    @staticmethod
    def game_logo() -> str:
        """Ana menü logosu."""
        return f"""{Color.CYAN}{Color.BOLD}
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║        █████╗ ██████╗  █████╗ ███╗   ███╗               ║
║       ██╔══██╗██╔══██╗██╔══██╗████╗ ████║               ║
║       ███████║██║  ██║███████║██╔████╔██║               ║
║       ██╔══██║██║  ██║██╔══██║██║╚██╔╝██║               ║
║       ██║  ██║██████╔╝██║  ██║██║ ╚═╝ ██║               ║
║       ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝               ║
║                                                          ║
║              A S M A C A   O Y U N U                     ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
{Color.RESET}"""

    @staticmethod
    def win_banner() -> str:
        """Kazanma ekranı."""
        return f"""{Color.GREEN}{Color.BOLD}
  ╔══════════════════════════════════╗
  ║   🎉  TEBRİKLER, KAZANDIN!  🎉   ║
  ╚══════════════════════════════════╝
{Color.RESET}"""

    @staticmethod
    def lose_banner() -> str:
        """Kaybetme ekranı."""
        return f"""{Color.RED}{Color.BOLD}
  ╔══════════════════════════════════╗
  ║   💀   OYUN BİTTİ, KAYBETTİN    ║
  ╚══════════════════════════════════╝
{Color.RESET}"""

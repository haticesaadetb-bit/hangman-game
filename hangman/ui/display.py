"""
display.py
----------
Oyun içi ekran çıktılarını yöneten modül.
Tüm print işlemleri bu katmandan geçer → UI mantığı oyun mantığından ayrılır.
"""

from __future__ import annotations
from core.player import Player
from core.score_manager import OverallStats
from ui.ascii_art import AsciiArt
from utils.constants import Color, LINE_WIDTH, SEPARATOR_CHAR, INNER_CHAR
from utils.helpers import print_separator, colorize, format_time


class Display:
    """
    Tüm ekran çıktı operasyonlarını yönetir.
    Inheritance: gelecekte GUI veya web Display türetilebilir.
    """

    # ── Oyun Ekranı ───────────────────────────────────────────

    @staticmethod
    def render_game(
        player:     Player,
        word:       str,
        difficulty: str,
        elapsed:    float,
    ) -> None:
        """Oyun sırasındaki ana ekranı çizer."""
        print_separator()

        # Başlık satırı
        title = colorize(f" ADAM ASMACA · {difficulty.upper()} ", Color.CYAN + Color.BOLD)
        print(title.center(LINE_WIDTH + 20))
        print_separator(INNER_CHAR)

        # Adam çizimi
        print(AsciiArt.get_hangman(player.wrong_count, player.max_wrong))

        # Kelime görünümü
        hidden = Display._build_hidden_word(word, player.guessed)
        print(colorize(f"  Kelime : {hidden}", Color.WHITE + Color.BOLD))
        print(f"  Uzunluk: {len(word)} harf")

        print_separator(INNER_CHAR)

        # Durum bilgisi
        lives_bar = Display._build_lives_bar(player.remaining_lives, player.max_wrong)
        print(f"  Can    : {lives_bar}  ({player.remaining_lives}/{player.max_wrong})")
        print(f"  Süre   : {colorize(format_time(elapsed), Color.YELLOW)}")
        print(f"  Oyuncu : {colorize(player.name, Color.MAGENTA)}")

        print_separator(INNER_CHAR)

        # Tahmin edilen harfler
        wrong_letters = sorted(
            ch for ch in player.guessed if ch not in word
        )
        correct_letters = sorted(
            ch for ch in player.guessed if ch in word
        )
        print(f"  ✓ Doğru : {colorize(' '.join(correct_letters) or '—', Color.GREEN)}")
        print(f"  ✗ Yanlış: {colorize(' '.join(wrong_letters)  or '—', Color.RED)}")
        print_separator()

    @staticmethod
    def render_result(
        won:      bool,
        word:     str,
        player:   Player,
        elapsed:  float,
    ) -> None:
        """Kazanma veya kaybetme sonuç ekranını gösterir."""
        print_separator()
        if won:
            print(AsciiArt.win_banner())
        else:
            print(AsciiArt.lose_banner())
            print(colorize(f"  Kelime: {word}", Color.YELLOW + Color.BOLD))

        print(f"  Oyuncu  : {player.name}")
        print(f"  Puan    : {colorize(str(player.score), Color.CYAN + Color.BOLD)}")
        print(f"  Hata    : {player.wrong_count}")
        print(f"  İpucu   : {player.hints_used}")
        print(f"  Süre    : {format_time(elapsed)}")
        print_separator()

    @staticmethod
    def render_stats(stats: OverallStats) -> None:
        """Genel istatistik ekranını gösterir."""
        print_separator()
        print(colorize(" İSTATİSTİKLER ".center(LINE_WIDTH), Color.CYAN + Color.BOLD))
        print_separator(INNER_CHAR)
        print(f"  Toplam Oyun  : {stats.total_games}")
        print(f"  Kazanılan    : {colorize(str(stats.total_wins),   Color.GREEN)}")
        print(f"  Kaybedilen   : {colorize(str(stats.total_losses), Color.RED)}")
        win_pct = f"{stats.win_rate * 100:.1f}%"
        print(f"  Kazanma Oranı: {colorize(win_pct, Color.YELLOW)}")
        print(f"  Toplam Puan  : {stats.total_score}")
        if stats.best_score:
            print(f"  Rekor Puan   : {colorize(str(stats.best_score), Color.MAGENTA)} ({stats.best_player})")
        print_separator()

    # ── Yardımcı ──────────────────────────────────────────────

    @staticmethod
    def _build_hidden_word(word: str, guessed: set[str]) -> str:
        """Kelimeyi, bilinmeyen harfleri gizleyerek döner."""
        return "  ".join(
            colorize(ch, Color.GREEN) if ch in guessed else colorize("_", Color.DIM)
            for ch in word
        )

    @staticmethod
    def _build_lives_bar(remaining: int, total: int) -> str:
        """Görsel can çubuğu oluşturur."""
        filled = colorize("♥", Color.RED)   * remaining
        empty  = colorize("♡", Color.DIM)   * (total - remaining)
        return filled + empty

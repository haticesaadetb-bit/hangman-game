"""
game.py
-------
Ana oyun motoru. Tüm oyun akışını yönetir.
Orchestrator rolü: diğer modülleri koordine eder, kendi iş mantığını sınırlar.
"""

from __future__ import annotations
import time
from core.difficulty import DifficultyConfig
from core.player import Player
from core.score_manager import ScoreManager, SessionStats
from core.word_manager import WordManager
from ui.display import Display
from ui.menu import Menu
from utils.constants import Color
from utils.helpers import clear_screen, colorize, slow_print
from utils.validator import Validator


class Game:
    """
    Tek bir oyun oturumunu yönetir.
    Sorumluluk: oyun döngüsü, durum geçişleri, koordinasyon.
    """

    def __init__(
        self,
        player:        Player,
        word_manager:  WordManager,
        score_manager: ScoreManager,
        config:        DifficultyConfig,
    ) -> None:
        self._player        = player
        self._word_manager  = word_manager
        self._score_manager = score_manager
        self._config        = config
        self._word:     str   = ""
        self._won:      bool  = False
        self._start_time: float = 0.0

    # ── Public ────────────────────────────────────────────────

    def run(self) -> bool:
        """
        Oyun döngüsünü başlatır.
        Döner: True → kazandı, False → kaybetti.
        """
        self._setup()
        self._game_loop()
        self._finish()
        return self._won

    # ── Kurulum ───────────────────────────────────────────────

    def _setup(self) -> None:
        """Yeni bir tur için durumu hazırlar."""
        self._player.reset_round()
        self._word       = self._word_manager.get_random_word()
        self._won        = False
        self._start_time = time.time()

    # ── Ana Döngü ─────────────────────────────────────────────

    def _game_loop(self) -> None:
        """Oyun bitene kadar her tur bir harf alır."""
        while self._player.is_alive and not self._is_word_complete():
            self._render()
            self._handle_turn()

    def _handle_turn(self) -> None:
        """Bir tur: harf al, doğrula, sonucu uygula."""
        letter = self._get_letter_input()
        if letter is None:
            return  # ipucu verildi, tur geçildi

        if not self._player.guess(letter):
            print(colorize(f"  '{letter}' zaten tahmin edildi!", Color.YELLOW))
            time.sleep(0.8)
            return

        if letter in self._word:
            slow_print(colorize(f"  ✓ '{letter}' kelimede var!", Color.GREEN), delay=0.02)
        else:
            self._player.register_wrong()
            slow_print(colorize(f"  ✗ '{letter}' yanlış! ({self._player.remaining_lives} can kaldı)", Color.RED), delay=0.02)
        time.sleep(0.5)

    def _get_letter_input(self) -> str | None:
        """
        Kullanıcıdan geçerli bir harf alır.
        '?' girilirse ipucu modu aktive olur → None döner.
        """
        while True:
            raw = input(colorize("  Harf gir (? = ipucu): ", Color.CYAN)).strip()

            if raw == "?":
                self._give_hint()
                return None

            letter = Validator.sanitize_letter(raw)
            if not Validator.is_single_letter(letter):
                print(colorize("  Lütfen tek bir harf gir.", Color.RED))
                continue
            return letter

    # ── İpucu ─────────────────────────────────────────────────

    def _give_hint(self) -> None:
        """İpucu isteğini işler."""
        if not Menu.ask_hint():
            return
        hint = self._word_manager.get_hint(self._word, self._player.guessed)
        if hint:
            self._player.use_hint()
            self._player.guess(hint)
            slow_print(colorize(f"  💡 İpucu: '{hint}' harfi kelimede var!", Color.MAGENTA), delay=0.02)
            time.sleep(0.8)
        else:
            print(colorize("  Tüm harfleri zaten biliyorsun!", Color.YELLOW))
            time.sleep(0.8)

    # ── Bitiş ─────────────────────────────────────────────────

    def _finish(self) -> None:
        """Oyun sonucunu hesaplar, ekrana basar ve kaydeder."""
        elapsed  = time.time() - self._start_time
        self._won = self._is_word_complete()

        score = self._player.calculate_score(len(self._word)) if self._won else 0

        clear_screen()
        Display.render_result(
            won=self._won,
            word=self._word,
            player=self._player,
            elapsed=elapsed,
        )

        session = SessionStats(
            player_name=self._player.name,
            difficulty=self._config.level.value,
            word=self._word,
            won=self._won,
            score=score,
            wrong_count=self._player.wrong_count,
            hints_used=self._player.hints_used,
            duration_secs=round(elapsed, 2),
        )
        self._score_manager.record(session)

    # ── Yardımcılar ───────────────────────────────────────────

    def _is_word_complete(self) -> bool:
        """Kelimenteki tüm harfler tahmin edildi mi?"""
        return all(ch in self._player.guessed for ch in self._word)

    def _render(self) -> None:
        """Mevcut oyun durumunu ekrana çizer."""
        clear_screen()
        Display.render_game(
            player=self._player,
            word=self._word,
            difficulty=self._config.label,
            elapsed=time.time() - self._start_time,
        )

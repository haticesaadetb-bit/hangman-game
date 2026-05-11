"""
app.py
------
Uygulama kontrolcüsü (Application Controller).
Ana menü döngüsünü, oturum başlatmayı ve tüm modüllerin
bir araya getirilmesini yönetir.
main.py bu sınıfı örnekler ve start() çağırır.
"""

from __future__ import annotations
from core.difficulty import DifficultyFactory
from core.game import Game
from core.player import Player
from core.score_manager import ScoreManager
from core.word_manager import WordManager
from ui.display import Display
from ui.menu import Menu
from utils.constants import Color
from utils.helpers import clear_screen, colorize, slow_print


class Application:
    """
    Tüm uygulamayı kapsayan üst düzey kontrolcü.
    Dependency Injection: ScoreManager dışarıdan enjekte edilebilir (test kolaylığı).
    """

    def __init__(self, score_manager: ScoreManager | None = None) -> None:
        self._score_manager: ScoreManager = score_manager or ScoreManager()
        self._player: Player | None = None

    # ── Giriş Noktası ─────────────────────────────────────────

    def start(self) -> None:
        """Uygulamayı başlatır; çıkış seçilene kadar döngü sürer."""
        slow_print(colorize("  Adam Asmaca başlatılıyor...", Color.DIM), delay=0.02)
        while True:
            choice = Menu.show_main()
            if choice == "1":
                self._run_session()
            elif choice == "2":
                self._show_stats()
            elif choice == "3":
                Menu.show_how_to_play()
            elif choice == "4":
                self._exit()
                break

    # ── Oturum Akışı ──────────────────────────────────────────

    def _run_session(self) -> None:
        """Tam bir oyun oturumunu yönetir (ad → zorluk → oyun → tekrar?)."""
        clear_screen()

        # Oyuncu adını ilk oturumda sor, sonraki oyunlarda sakla
        if self._player is None:
            name = Menu.ask_player_name()
        else:
            name = self._player.name

        config       = Menu.ask_difficulty()
        word_manager = WordManager(config)

        while True:
            self._player = Player(
                name=name,
                max_wrong=config.max_wrong,
                multiplier=config.multiplier,
            )

            game = Game(
                player=self._player,
                word_manager=word_manager,
                score_manager=self._score_manager,
                config=config,
            )
            game.run()

            if not Menu.ask_play_again():
                break

            # Tekrar oynarken yeni zorluk seçebilir
            config       = Menu.ask_difficulty()
            word_manager = WordManager(config)

    # ── İstatistikler ─────────────────────────────────────────

    def _show_stats(self) -> None:
        """İstatistik ekranını gösterir."""
        clear_screen()
        Display.render_stats(self._score_manager.stats)
        input(colorize("  Devam için ENTER'a bas...", Color.DIM))

    # ── Çıkış ─────────────────────────────────────────────────

    def _exit(self) -> None:
        """Hoşça kal mesajı ve güvenli çıkış."""
        clear_screen()
        slow_print(colorize(
            "\n  Oynadığın için teşekkürler! Görüşmek üzere 👋\n",
            Color.CYAN,
        ), delay=0.03)

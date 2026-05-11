"""
menu.py
-------
Tüm menü ekranlarını ve kullanıcı giriş döngülerini yöneten modül.
Display'den ayrı tutulur: Display yalnızca çizer, Menu etkileşim kurar.
"""

from __future__ import annotations
from core.difficulty import DifficultyConfig, DifficultyFactory, DifficultyLevel
from ui.ascii_art import AsciiArt
from utils.constants import Color
from utils.helpers import clear_screen, print_separator, colorize
from utils.validator import Validator


class Menu:
    """
    Menü ekranlarını ve kullanıcı etkileşimini yönetir.
    Her public metod bir menü ekranına karşılık gelir.
    """

    # ── Ana Menü ──────────────────────────────────────────────

    @staticmethod
    def show_main() -> str:
        """
        Ana menüyü gösterir.
        Döner: seçilen seçenek kodu ('1'–'4').
        """
        clear_screen()
        print(AsciiArt.game_logo())
        print(colorize("  Bir seçenek girin:\n", Color.DIM))
        options = [
            ("1", "Oyunu Başlat"),
            ("2", "İstatistikler"),
            ("3", "Nasıl Oynanır?"),
            ("4", "Çıkış"),
        ]
        for code, label in options:
            print(f"  [{colorize(code, Color.CYAN + Color.BOLD)}] {label}")
        print()
        return Menu._prompt("  Seçiminiz: ", valid=["1", "2", "3", "4"])

    # ── Oyuncu Adı ────────────────────────────────────────────

    @staticmethod
    def ask_player_name() -> str:
        """Oyuncu ismini sorar; boş bırakılamaz."""
        while True:
            name = input(colorize("  Oyuncu adın: ", Color.YELLOW)).strip()
            if name:
                return name
            print(colorize("  Ad boş bırakılamaz!", Color.RED))

    # ── Zorluk Seçimi ─────────────────────────────────────────

    @staticmethod
    def ask_difficulty() -> DifficultyConfig:
        """
        Zorluk seçim menüsünü gösterir.
        Döner: seçilen DifficultyConfig nesnesi.
        """
        clear_screen()
        print_separator()
        print(colorize("  ZORLUK SEVİYESİ SEÇİN".center(60), Color.CYAN + Color.BOLD))
        print_separator()

        configs = DifficultyFactory.all_configs()
        keys    = []
        for idx, cfg in enumerate(configs, start=1):
            key = str(idx)
            keys.append(key)
            label = colorize(cfg.label, Color.YELLOW + Color.BOLD)
            desc  = colorize(cfg.description, Color.DIM)
            print(f"  [{colorize(key, Color.CYAN)}] {label:30s} {desc}")

        print()
        choice = Menu._prompt("  Seçiminiz: ", valid=keys)
        return configs[int(choice) - 1]

    # ── Tur Sonu ──────────────────────────────────────────────

    @staticmethod
    def ask_play_again() -> bool:
        """Tekrar oynamak isteyip istemediğini sorar."""
        print()
        answer = Menu._prompt(
            colorize("  Tekrar oynamak ister misin? (e/h): ", Color.YELLOW),
            valid=["e", "h", "E", "H"],
        )
        return answer.lower() == "e"

    @staticmethod
    def ask_hint() -> bool:
        """İpucu kullanmak isteyip istemediğini sorar."""
        answer = Menu._prompt(
            colorize("  İpucu kullanmak ister misin? (-15 puan) (e/h): ", Color.YELLOW),
            valid=["e", "h", "E", "H"],
        )
        return answer.lower() == "e"

    # ── Nasıl Oynanır ─────────────────────────────────────────

    @staticmethod
    def show_how_to_play() -> None:
        """Oyun kurallarını gösterir."""
        clear_screen()
        print_separator()
        print(colorize("  NASIL OYNANIR?".center(60), Color.CYAN + Color.BOLD))
        print_separator()
        rules = [
            "Rastgele seçilen gizli kelimeyi tahmin etmeye çalış.",
            "Her turda tek bir harf gir.",
            "Doğru harf → kelimede gösterilir.",
            "Yanlış harf → bir can kaybedersin.",
            "Tüm canlar bitmeden kelimeyi tamamlarsan KAZANIRSIN.",
            "Canlar biterse KAYBEDERSIN.",
            "İpucu kullanabilirsin, ancak 15 puan kaybedersin.",
            "Zorluk arttıkça hak azalır, puan çarpanı yükselir.",
        ]
        for i, rule in enumerate(rules, 1):
            print(f"  {colorize(str(i)+'.', Color.YELLOW)} {rule}")
        print_separator()
        input(colorize("  Devam için ENTER'a bas...", Color.DIM))

    # ── İç Yardımcı ───────────────────────────────────────────

    @staticmethod
    def _prompt(message: str, valid: list[str]) -> str:
        """Geçerli bir seçenek girilene kadar soruyu tekrar eder."""
        while True:
            answer = input(message).strip()
            if Validator.is_valid_menu_choice(answer, valid):
                return answer
            print(colorize(f"  Lütfen şunlardan birini girin: {', '.join(valid)}", Color.RED))

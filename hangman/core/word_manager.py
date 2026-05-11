"""
word_manager.py
---------------
Kelime havuzunu yöneten modül.
Dosyadan kelime okuma, rastgele seçim ve ipucu üretme işlemleri burada yapılır.
"""

from __future__ import annotations
import random
from pathlib import Path
from core.difficulty import DifficultyConfig


class WordManager:
    """
    Kelime listesini yükler ve oyun için rastgele kelime seçer.
    Sorumluluk: yalnızca kelime yönetimi.
    """

    def __init__(self, config: DifficultyConfig) -> None:
        self._config = config
        self._words: list[str] = self._load_words()
        self._used: set[str] = set()

    # ── Public API ────────────────────────────────────────────

    def get_random_word(self) -> str:
        """
        Henüz kullanılmamış rastgele bir kelime seçer.
        Tüm kelimeler kullanıldıysa havuzu sıfırlar.
        """
        available = [w for w in self._words if w not in self._used]
        if not available:
            self._used.clear()
            available = self._words[:]
        word = random.choice(available).upper()
        self._used.add(word)
        return word

    def get_hint(self, word: str, guessed: set[str]) -> str:
        """
        Henüz bilinmeyen harflerden birini ipucu olarak verir.
        Tüm harfler biliniyorsa boş string döner.
        """
        unknown = [ch for ch in set(word) if ch not in guessed]
        return random.choice(unknown) if unknown else ""

    def word_count(self) -> int:
        """Havuzdaki toplam kelime sayısını döner."""
        return len(self._words)

    # ── Private ───────────────────────────────────────────────

    def _load_words(self) -> list[str]:
        """Kelime dosyasını okur; hata durumunda yedek listeyle devam eder."""
        path = Path(self._config.word_file)
        try:
            words = [
                line.strip().upper()
                for line in path.read_text(encoding="utf-8").splitlines()
                if line.strip() and line.strip().isalpha()
            ]
            if not words:
                raise ValueError("Kelime dosyası boş.")
            return words
        except (FileNotFoundError, ValueError) as exc:
            print(f"  [UYARI] Kelime dosyası okunamadı ({exc}); yedek liste kullanılıyor.")
            return self._fallback_words()

    @staticmethod
    def _fallback_words() -> list[str]:
        """Dosya okunamazsa kullanılan gömülü yedek kelime listesi."""
        return [
            "PYTHON", "YAZILIM", "BILGISAYAR", "ALGORITMA",
            "DEGISKEN", "FONKSIYON", "SINIF", "NESNE",
            "VERITABANI", "ARAYUZ", "PROGRAM", "GELISTIRICI",
        ]

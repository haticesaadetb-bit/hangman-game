"""
player.py
---------
Oyuncu durumunu (can, tahminler, skor) temsil eden modül.
Tüm oyuncu verisi bu sınıf üzerinden yönetilir.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from utils.constants import BASE_SCORE, BONUS_PER_REMAINING_LIFE, PENALTY_PER_WRONG


@dataclass
class Player:
    """
    Bir oyun oturumundaki oyuncu durumunu tutar.
    Encapsulation: durum değişkenleri yalnızca metodlar aracılığıyla değiştirilir.
    """

    name:        str
    max_wrong:   int
    multiplier:  float
    wrong_count: int       = field(default=0, init=False)
    guessed:     set[str]  = field(default_factory=set, init=False)
    score:       int       = field(default=0, init=False)
    hints_used:  int       = field(default=0, init=False)

    # ── Tahmin işlemleri ──────────────────────────────────────

    def guess(self, letter: str) -> bool:
        """
        Harf tahminini kaydeder.
        Döner: True → harf daha önce hiç tahmin edilmemişse.
        """
        letter = letter.upper()
        if letter in self.guessed:
            return False
        self.guessed.add(letter)
        return True

    def register_wrong(self) -> None:
        """Yanlış tahmin sayacını bir artırır."""
        self.wrong_count += 1

    def use_hint(self) -> None:
        """İpucu kullanımını kaydeder."""
        self.hints_used += 1

    # ── Durum sorgulama ───────────────────────────────────────

    @property
    def remaining_lives(self) -> int:
        """Kalan can sayısı."""
        return self.max_wrong - self.wrong_count

    @property
    def is_alive(self) -> bool:
        """Oyuncunun hâlâ canı olup olmadığı."""
        return self.wrong_count < self.max_wrong

    def has_guessed(self, letter: str) -> bool:
        """Harfin daha önce tahmin edilip edilmediğini kontrol eder."""
        return letter.upper() in self.guessed

    # ── Skor hesaplama ────────────────────────────────────────

    def calculate_score(self, word_length: int) -> int:
        """
        Oyun sonunda puanı hesaplar ve kaydeder.
        Formül: (baz + kelime boyanası + kalan can bonusu − hata cezası) × çarpan
        """
        raw = (
            BASE_SCORE
            + word_length * 5
            + self.remaining_lives * BONUS_PER_REMAINING_LIFE
            - self.wrong_count * PENALTY_PER_WRONG
            - self.hints_used * 15
        )
        self.score = max(0, int(raw * self.multiplier))
        return self.score

    # ── Sıfırlama ─────────────────────────────────────────────

    def reset_round(self) -> None:
        """Yeni tur için oyuncu durumunu sıfırlar (isim ve skor korunur)."""
        self.wrong_count = 0
        self.guessed     = set()
        self.hints_used  = 0

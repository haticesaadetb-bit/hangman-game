"""
difficulty.py
-------------
Zorluk seviyelerini yöneten modül.
Enum tabanlı zorluk tanımları ve buna bağlı parametreler burada tutulur.
"""

from __future__ import annotations
from enum import Enum
from dataclasses import dataclass
from utils.constants import (
    MAX_WRONG_EASY, MAX_WRONG_MEDIUM, MAX_WRONG_HARD,
    WORDS_EASY_PATH, WORDS_MEDIUM_PATH, WORDS_HARD_PATH,
    DIFFICULTY_MULTIPLIER,
)


class DifficultyLevel(Enum):
    """Oyun zorluk seviyeleri."""
    EASY   = "easy"
    MEDIUM = "medium"
    HARD   = "hard"


@dataclass(frozen=True)
class DifficultyConfig:
    """
    Bir zorluk seviyesine ait tüm parametreleri bir arada tutar.
    frozen=True → değiştirilemez (immutable) yapı.
    """
    level:       DifficultyLevel
    max_wrong:   int
    word_file:   str
    multiplier:  float
    label:       str
    description: str


class DifficultyFactory:
    """
    DifficultyConfig nesnelerini üreten fabrika sınıfı.
    Yeni bir zorluk eklemek → buraya bir satır eklemek kadar basit.
    """

    _CONFIGS: dict[DifficultyLevel, DifficultyConfig] = {
        DifficultyLevel.EASY: DifficultyConfig(
            level=DifficultyLevel.EASY,
            max_wrong=MAX_WRONG_EASY,
            word_file=WORDS_EASY_PATH,
            multiplier=DIFFICULTY_MULTIPLIER["easy"],
            label="Kolay",
            description=f"Kısa kelimeler · {MAX_WRONG_EASY} hak",
        ),
        DifficultyLevel.MEDIUM: DifficultyConfig(
            level=DifficultyLevel.MEDIUM,
            max_wrong=MAX_WRONG_MEDIUM,
            word_file=WORDS_MEDIUM_PATH,
            multiplier=DIFFICULTY_MULTIPLIER["medium"],
            label="Orta",
            description=f"Orta kelimeler · {MAX_WRONG_MEDIUM} hak",
        ),
        DifficultyLevel.HARD: DifficultyConfig(
            level=DifficultyLevel.HARD,
            max_wrong=MAX_WRONG_HARD,
            word_file=WORDS_HARD_PATH,
            multiplier=DIFFICULTY_MULTIPLIER["hard"],
            label="Zor",
            description=f"Uzun kelimeler · {MAX_WRONG_HARD} hak",
        ),
    }

    @classmethod
    def get(cls, level: DifficultyLevel) -> DifficultyConfig:
        """Seviyeye karşılık gelen konfigürasyonu döner."""
        return cls._CONFIGS[level]

    @classmethod
    def all_configs(cls) -> list[DifficultyConfig]:
        """Tüm zorluk konfigürasyonlarını listeler."""
        return list(cls._CONFIGS.values())

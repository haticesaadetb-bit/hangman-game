"""
validator.py
------------
Kullanıcıdan gelen girdileri doğrulayan yardımcı sınıf.
Single Responsibility: yalnızca doğrulama mantığı burada.
"""

from __future__ import annotations


class Validator:
    """Oyun içi giriş doğrulama işlemlerini yönetir."""

    @staticmethod
    def is_single_letter(value: str) -> bool:
        """Girişin tam olarak tek alfabetik karakter olup olmadığını kontrol eder."""
        return len(value) == 1 and value.isalpha()

    @staticmethod
    def is_already_guessed(letter: str, guessed: set[str]) -> bool:
        """Harfin daha önce tahmin edilip edilmediğini kontrol eder."""
        return letter.upper() in guessed

    @staticmethod
    def is_valid_menu_choice(value: str, options: list[str]) -> bool:
        """Menü seçiminin geçerli seçenekler arasında olup olmadığını kontrol eder."""
        return value.strip() in options

    @staticmethod
    def sanitize_letter(value: str) -> str:
        """Ham girişi temizleyip büyük harfe çevirir."""
        return value.strip().upper()

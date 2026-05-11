"""
main.py
-------
Uygulamanın tek giriş noktası.
Yalnızca Application'ı başlatır; iş mantığı içermez.
"""

import sys
import os

# Proje kökünü sys.path'e ekle (VS Code'da doğrudan çalıştırabilmek için)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import Application


def main() -> None:
    """Uygulamayı başlatan ve hataları yakalayan ana fonksiyon."""
    try:
        app = Application()
        app.start()
    except KeyboardInterrupt:
        print("\n\n  Oyun kapatıldı. Görüşmek üzere!")
        sys.exit(0)


if __name__ == "__main__":
    main()

[README.md](https://github.com/user-attachments/files/27734601/README.md)
# 🎮 Adam Asmaca — Profesyonel Python Oyunu

Terminal tabanlı, modüler mimariye sahip, OOP prensiplerine uygun Python Adam Asmaca oyunu.

---

## ✨ Özellikler

- 🎯 **3 Zorluk Seviyesi** — Kolay / Orta / Zor
- 💯 **Skor Sistemi** — Zorluk çarpanı, kalan can bonusu, ipucu cezası
- ❤️ **Can Sistemi** — Görsel can çubuğu
- 🎨 **Renkli ASCII Grafikleri** — ANSI renk desteği, adım adım adam çizimi
- 💡 **İpucu Sistemi** — Puan karşılığı harf ipucu
- 📊 **İstatistik Sistemi** — JSON tabanlı kalıcı kayıt
- 🔁 **Tekrar Oynama** — Aynı oturumda yeni tur
- ⏱️ **Süre Takibi** — Her oyun için geçen süre

---

## 🛠️ Kullanılan Teknolojiler

| Araç | Amaç |
|------|------|
| Python 3.10+ | Programlama dili |
| `dataclasses` | Veri modelleri |
| `enum` | Tip güvenli sabitler |
| `json` | İstatistik kalıcı depolama |
| `pathlib` | Dosya yönetimi |
| ANSI escape codes | Terminal renklendirme |

---

## 🚀 Kurulum

```bash
git clone https://github.com/kullaniciadi/adam-asmaca.git
cd adam-asmaca
python main.py
```

> Python 3.10 veya üzeri gereklidir. Ek paket kurulumu gerekmez.

---

## ▶️ VS Code ile Çalıştırma

1. Projeyi VS Code'da açın: `File → Open Folder`
2. Terminali açın: `` Ctrl+` ``
3. Çalıştırın:
   ```bash
   python main.py
   ```
4. Veya `main.py` dosyasını açıp `F5` tuşuna basın.

---

## 📁 Proje Yapısı

```
hangman/
├── main.py              # Giriş noktası
├── app.py               # Uygulama kontrolcüsü
├── requirements.txt
├── README.md
│
├── core/
│   ├── game.py          # Oyun motoru (ana döngü)
│   ├── player.py        # Oyuncu durumu (can, tahmin, puan)
│   ├── word_manager.py  # Kelime yönetimi
│   ├── score_manager.py # JSON tabanlı istatistik kalıcılığı
│   └── difficulty.py    # Zorluk konfigürasyonları
│
├── ui/
│   ├── menu.py          # Menü ekranları ve etkileşim
│   ├── display.py       # Oyun içi ekran çıktıları
│   └── ascii_art.py     # ASCII çizimleri ve başlıklar
│
├── data/
│   ├── words_easy.txt
│   ├── words_medium.txt
│   └── words_hard.txt
│
├── utils/
│   ├── constants.py     # Tüm sabitler (magic number yok)
│   ├── validator.py     # Giriş doğrulama
│   └── helpers.py       # Genel yardımcı fonksiyonlar
│
└── saves/
    └── stats.json       # Otomatik oluşturulur
```

---

## 🏗️ OOP Mimarisi

| Prensip | Uygulanış |
|---------|-----------|
| **Single Responsibility** | Her sınıf tek bir işi yapar (Display yalnızca çizer, Validator yalnızca doğrular) |
| **Encapsulation** | `Player` durumu yalnızca metodlar üzerinden değiştirilir |
| **Abstraction** | `DifficultyConfig` zorluk parametrelerini soyutlar |
| **Factory Pattern** | `DifficultyFactory` → yeni zorluk ekleme tek satır |
| **Dependency Injection** | `Application`, `ScoreManager`'ı dışarıdan alır (test kolaylığı) |
| **Dataclass** | `Player`, `SessionStats`, `OverallStats` → saf veri yapıları |

---

## 🖼️ Ekran Görüntüleri

```
╔══════════════════════════════════════════════════════════╗
║        █████╗ ██████╗  █████╗ ███╗   ███╗               ║
║              ... ADAM ASMACA ...                         ║
╚══════════════════════════════════════════════════════════╝

  +---+
  |   |
  O   |
 /|\  |
 / \  |   K E L İ M E : P _ T H _ N
      |
=========  ♥♥♥♡♡♡  (3/6 can)
```

---

## 🔮 Gelecek Geliştirmeler

- [ ] Çok oyunculu mod
- [ ] Kategori bazlı kelime seçimi (spor, teknoloji, coğrafya…)
- [ ] Liderlik tablosu (online skor karşılaştırma)
- [ ] Türkçe karakter desteği iyileştirmesi
- [ ] GUI versiyonu (tkinter / pygame)
- [ ] Kelime ipucu (tanım gösterme)
- [ ] Zamana karşı yarışma modu

---

## 📄 Lisans

MIT License © 2025

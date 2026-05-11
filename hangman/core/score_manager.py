"""
score_manager.py
----------------
İstatistikleri JSON dosyasına kaydeden ve okuyan modül.
Sorumluluk: yalnızca kalıcı veri yönetimi.
"""

from __future__ import annotations
import json
from pathlib import Path
from dataclasses import dataclass, field, asdict
from utils.constants import STATS_PATH


@dataclass
class SessionStats:
    """Bir oyun oturumunun istatistiklerini tutar."""
    player_name:    str
    difficulty:     str
    word:           str
    won:            bool
    score:          int
    wrong_count:    int
    hints_used:     int
    duration_secs:  float


@dataclass
class OverallStats:
    """Tüm zamanların toplu istatistikleri."""
    total_games:  int   = 0
    total_wins:   int   = 0
    total_losses: int   = 0
    total_score:  int   = 0
    best_score:   int   = 0
    best_player:  str   = ""
    history:      list  = field(default_factory=list)

    @property
    def win_rate(self) -> float:
        """Kazanma oranı (0.0–1.0)."""
        return self.total_wins / self.total_games if self.total_games else 0.0


class ScoreManager:
    """
    İstatistikleri JSON dosyasına okur/yazar.
    Kalıcı depolama katmanını soyutlar.
    """

    def __init__(self) -> None:
        self._path = Path(STATS_PATH)
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._stats: OverallStats = self._load()

    # ── Public API ────────────────────────────────────────────

    def record(self, session: SessionStats) -> None:
        """Bir oyun oturumunu istatistiklere ekler ve diske yazar."""
        s = self._stats
        s.total_games += 1
        if session.won:
            s.total_wins  += 1
            s.total_score += session.score
            if session.score > s.best_score:
                s.best_score  = session.score
                s.best_player = session.player_name
        else:
            s.total_losses += 1

        s.history.append(asdict(session))
        if len(s.history) > 50:          # en fazla 50 kayıt tut
            s.history = s.history[-50:]
        self._save()

    @property
    def stats(self) -> OverallStats:
        """Güncel istatistik nesnesini döner."""
        return self._stats

    def reset(self) -> None:
        """Tüm istatistikleri sıfırlar."""
        self._stats = OverallStats()
        self._save()

    # ── Private ───────────────────────────────────────────────

    def _load(self) -> OverallStats:
        """Dosyadan istatistikleri yükler; dosya yoksa sıfır istatistik döner."""
        try:
            data = json.loads(self._path.read_text(encoding="utf-8"))
            history = data.pop("history", [])
            stats = OverallStats(**{k: v for k, v in data.items()
                                    if k in OverallStats.__dataclass_fields__})
            stats.history = history
            return stats
        except (FileNotFoundError, json.JSONDecodeError, TypeError):
            return OverallStats()

    def _save(self) -> None:
        """İstatistikleri JSON formatında diske yazar."""
        try:
            payload = asdict(self._stats)
            self._path.write_text(
                json.dumps(payload, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except OSError as exc:
            print(f"  [UYARI] İstatistikler kaydedilemedi: {exc}")

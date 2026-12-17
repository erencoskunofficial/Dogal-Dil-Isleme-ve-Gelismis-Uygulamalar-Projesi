"""Sorgu kayıtları ve kullanıcı geri bildirimi (SQLite).

Şema VERITABANI.md'de anlatılır. Her istek kendi bağlantısını açar; SQLite WAL modunda
eşzamanlı okuma/yazma için yeterlidir (tek API konteyneri).
"""
from __future__ import annotations

import datetime as dt
import json
import sqlite3
from contextlib import closing
from pathlib import Path

SEMA = """
CREATE TABLE IF NOT EXISTS sorgular (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    zaman            TEXT    NOT NULL,              -- ISO 8601, yerel saat dilimiyle
    soru             TEXT    NOT NULL,
    cevap            TEXT,                          -- hata olduysa NULL
    model            TEXT    NOT NULL,              -- uygulamanın istediği model (gpt-6.1-terra)
    model_yanit      TEXT,                          -- API'nin döndürdüğü model sürümü
    kaynak_chunk_ids TEXT    NOT NULL DEFAULT '[]', -- JSON dizi, modele verilen sırayla
    kaynak_skorlar   TEXT    NOT NULL DEFAULT '[]', -- JSON dizi, kosinüs benzerliği
    sure_arama_sn    REAL,
    sure_model_sn    REAL,
    girdi_token      INTEGER,
    cikti_token      INTEGER,
    finish_reason    TEXT,
    hata             TEXT
);
CREATE INDEX IF NOT EXISTS ix_sorgular_zaman ON sorgular(zaman);

CREATE TABLE IF NOT EXISTS geri_bildirim (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    sorgu_id  INTEGER NOT NULL REFERENCES sorgular(id) ON DELETE CASCADE,
    zaman     TEXT    NOT NULL,
    deger     INTEGER NOT NULL CHECK (deger IN (-1, 1)),  -- 1: faydalı, -1: faydasız
    yorum     TEXT
);
CREATE INDEX IF NOT EXISTS ix_geri_bildirim_sorgu ON geri_bildirim(sorgu_id);
"""


def _simdi() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


class Kayitci:
    def __init__(self, yol: Path):
        self.yol = Path(yol)
        self.yol.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._baglan()) as b:
            b.execute("PRAGMA journal_mode=WAL")
            b.executescript(SEMA)
            b.commit()

    def _baglan(self) -> sqlite3.Connection:
        b = sqlite3.connect(self.yol, timeout=10)
        b.execute("PRAGMA foreign_keys=ON")
        b.row_factory = sqlite3.Row
        return b

    def sorgu_yaz(self, *, soru: str, model: str, cevap=None, model_yanit=None, kaynaklar=(),
                  sure_arama_sn=None, sure_model_sn=None, girdi_token=None, cikti_token=None,
                  finish_reason=None, hata=None) -> int:
        with closing(self._baglan()) as b:
            imlec = b.execute(
                """INSERT INTO sorgular (zaman, soru, cevap, model, model_yanit, kaynak_chunk_ids, kaynak_skorlar,
                       sure_arama_sn, sure_model_sn, girdi_token, cikti_token, finish_reason, hata)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (_simdi(), soru, cevap, model, model_yanit,
                 json.dumps([k["chunk_id"] for k in kaynaklar], ensure_ascii=False),
                 json.dumps([k.get("skor") for k in kaynaklar]),
                 sure_arama_sn, sure_model_sn, girdi_token, cikti_token, finish_reason, hata))
            b.commit()
            return int(imlec.lastrowid)

    def geri_bildirim_yaz(self, sorgu_id: int, deger: int, yorum: str | None = None) -> int | None:
        """Sorgu yoksa None döner."""
        with closing(self._baglan()) as b:
            if b.execute("SELECT 1 FROM sorgular WHERE id = ?", (sorgu_id,)).fetchone() is None:
                return None
            imlec = b.execute("INSERT INTO geri_bildirim (sorgu_id, zaman, deger, yorum) VALUES (?,?,?,?)",
                              (sorgu_id, _simdi(), deger, yorum))
            b.commit()
            return int(imlec.lastrowid)

    def sorgu_oku(self, sorgu_id: int) -> dict | None:
        with closing(self._baglan()) as b:
            satir = b.execute("SELECT * FROM sorgular WHERE id = ?", (sorgu_id,)).fetchone()
            return dict(satir) if satir else None

    def sayac(self) -> dict:
        with closing(self._baglan()) as b:
            return {
                "sorgu": b.execute("SELECT COUNT(*) FROM sorgular").fetchone()[0],
                "hatali_sorgu": b.execute("SELECT COUNT(*) FROM sorgular WHERE hata IS NOT NULL").fetchone()[0],
                "geri_bildirim": b.execute("SELECT COUNT(*) FROM geri_bildirim").fetchone()[0],
            }

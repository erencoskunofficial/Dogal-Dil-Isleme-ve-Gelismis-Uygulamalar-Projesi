"""Sorgu kayıtları ve kullanıcı geri bildirimi (SQLite).

Şema VERITABANI.md'de anlatılır. Her istek kendi bağlantısını açar; SQLite WAL modunda
eşzamanlı okuma/yazma için yeterlidir (tek API konteyneri).
"""
from __future__ import annotations

import datetime as dt
import json
import sqlite3
import uuid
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

-- Sohbet arayüzü: konuşmalar ve mesajlar. Model çağrısı yapılan her asistan cevabı ayrıca
-- `sorgular` tablosuna da yazılır (sorgu_id); geri bildirim oradan bağlanır.
CREATE TABLE IF NOT EXISTS sohbetler (
    id               TEXT    PRIMARY KEY,           -- uuid4 hex
    baslik           TEXT    NOT NULL,
    olusturma        TEXT    NOT NULL,
    guncelleme       TEXT    NOT NULL,
    ozet             TEXT,                          -- sıkıştırılmış eski mesajların özeti
    ozet_son_mesaj   INTEGER,                       -- özetin kapsadığı son mesaj id'si
    baglam_token     INTEGER NOT NULL DEFAULT 0     -- bir sonraki çağrıda modele gidecek tahmini token
);
CREATE INDEX IF NOT EXISTS ix_sohbetler_guncelleme ON sohbetler(guncelleme);

CREATE TABLE IF NOT EXISTS mesajlar (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    sohbet_id        TEXT    NOT NULL REFERENCES sohbetler(id) ON DELETE CASCADE,
    zaman            TEXT    NOT NULL,
    rol              TEXT    NOT NULL CHECK (rol IN ('user', 'assistant', 'ozet')),
    icerik           TEXT    NOT NULL,
    arama_sorgusu    TEXT,                          -- asistan: aramada kullanılan sorgu (arama yoksa NULL)
    kaynaklar        TEXT    NOT NULL DEFAULT '[]', -- asistan: kaynak kartları (JSON)
    sorgu_id         INTEGER REFERENCES sorgular(id) ON DELETE SET NULL,
    sure_ms          INTEGER,
    durum            TEXT    NOT NULL DEFAULT 'tamam' CHECK (durum IN ('tamam', 'durduruldu', 'hata'))
);
CREATE INDEX IF NOT EXISTS ix_mesajlar_sohbet ON mesajlar(sohbet_id, id);
"""


def _simdi() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def _simdi_ms() -> str:
    """Sohbet sıralaması aynı saniyede oluşan kayıtları ayırabilsin diye milisaniyeli."""
    return dt.datetime.now().astimezone().isoformat(timespec="milliseconds")


class Kayitci:
    def __init__(self, yol: Path):
        self.yol = Path(yol)
        self.yol.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._baglan()) as b:
            b.execute("PRAGMA journal_mode=WAL")
            b.executescript(SEMA)
            # Geçiş: eski veritabanlarında sonradan eklenen sütunlar
            sutunlar = {r[1] for r in b.execute("PRAGMA table_info(sohbetler)")}
            if "baslik_elle" not in sutunlar:
                b.execute("ALTER TABLE sohbetler ADD COLUMN baslik_elle INTEGER NOT NULL DEFAULT 0")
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
                "sohbet": b.execute("SELECT COUNT(*) FROM sohbetler").fetchone()[0],
            }

    # --- Sohbetler ---------------------------------------------------------------------

    def sohbet_olustur(self, baslik: str = "Yeni sohbet") -> dict:
        kimlik, simdi = uuid.uuid4().hex, _simdi_ms()
        with closing(self._baglan()) as b:
            b.execute("INSERT INTO sohbetler (id, baslik, olusturma, guncelleme) VALUES (?,?,?,?)",
                      (kimlik, baslik, simdi, simdi))
            b.commit()
        return self.sohbet_oku(kimlik)

    def sohbet_oku(self, sohbet_id: str) -> dict | None:
        with closing(self._baglan()) as b:
            satir = b.execute("SELECT * FROM sohbetler WHERE id = ?", (sohbet_id,)).fetchone()
            return dict(satir) if satir else None

    def sohbetler(self, limit: int = 200) -> list[dict]:
        with closing(self._baglan()) as b:
            return [dict(s) for s in b.execute(
                """SELECT s.id, s.baslik, s.olusturma, s.guncelleme, s.baglam_token,
                          (SELECT COUNT(*) FROM mesajlar m WHERE m.sohbet_id = s.id AND m.rol != 'ozet') AS mesaj_sayisi
                   FROM sohbetler s ORDER BY s.guncelleme DESC LIMIT ?""", (limit,))]

    def sohbet_guncelle(self, sohbet_id: str, **alanlar) -> bool:
        izinli = {"baslik", "baslik_elle", "ozet", "ozet_son_mesaj", "baglam_token"}
        alanlar = {k: v for k, v in alanlar.items() if k in izinli}
        alanlar["guncelleme"] = _simdi_ms()
        with closing(self._baglan()) as b:
            imlec = b.execute(f"UPDATE sohbetler SET {', '.join(f'{k} = ?' for k in alanlar)} WHERE id = ?",
                              (*alanlar.values(), sohbet_id))
            b.commit()
            return imlec.rowcount > 0

    def sohbet_sil(self, sohbet_id: str) -> bool:
        with closing(self._baglan()) as b:
            imlec = b.execute("DELETE FROM sohbetler WHERE id = ?", (sohbet_id,))
            b.commit()
            return imlec.rowcount > 0

    def mesaj_yaz(self, sohbet_id: str, rol: str, icerik: str, *, arama_sorgusu=None, kaynaklar=(),
                  sorgu_id=None, sure_ms=None, durum="tamam") -> int:
        with closing(self._baglan()) as b:
            imlec = b.execute(
                """INSERT INTO mesajlar (sohbet_id, zaman, rol, icerik, arama_sorgusu, kaynaklar, sorgu_id, sure_ms, durum)
                   VALUES (?,?,?,?,?,?,?,?,?)""",
                (sohbet_id, _simdi_ms(), rol, icerik, arama_sorgusu, json.dumps(list(kaynaklar), ensure_ascii=False),
                 sorgu_id, sure_ms, durum))
            b.execute("UPDATE sohbetler SET guncelleme = ? WHERE id = ?", (_simdi_ms(), sohbet_id))
            b.commit()
            return int(imlec.lastrowid)

    def mesajlar(self, sohbet_id: str) -> list[dict]:
        with closing(self._baglan()) as b:
            satirlar = b.execute(
                """SELECT m.*, (SELECT g.deger FROM geri_bildirim g WHERE g.sorgu_id = m.sorgu_id
                                ORDER BY g.id DESC LIMIT 1) AS geri_bildirim
                   FROM mesajlar m WHERE m.sohbet_id = ? ORDER BY m.id""", (sohbet_id,)).fetchall()
        sonuc = []
        for s in satirlar:
            d = dict(s)
            d["kaynaklar"] = json.loads(d["kaynaklar"] or "[]")
            sonuc.append(d)
        return sonuc

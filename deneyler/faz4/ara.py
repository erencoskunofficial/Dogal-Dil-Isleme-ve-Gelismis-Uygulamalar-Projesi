"""Faz 4'te seçilen retrieval: fıkra chunk seti + intfloat/multilingual-e5-large.

Kenan'ın Faz 4 teslimindeki (teslim_kenan/) indeksleme ayarlarının aynısı kullanılır:
chunk'ların `metin` alanı "passage: " önekiyle, sorular "query: " önekiyle kodlanır,
en fazla 512 token, L2-normalize, kosinüs benzerliği.

Qdrant yerine bellek içi arama yapılır (1.684 chunk; VPN gerekmez). Chunk embedding'leri
ilk çalıştırmada hesaplanıp deneyler/faz4/onbellek/ altına kaydedilir, sonra oradan okunur.

Kullanım:
    from deneyler.faz4.ara import ara          # ya da sys.path'e deneyler/faz4 eklenerek
    sonuclar = ara("kredi kartı asgari ödeme oranı", k=5)

    python -X utf8 deneyler/faz4/ara.py "kredi kartı asgari ödeme oranı"
    python -X utf8 deneyler/faz4/ara.py "..." -k 10 --json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

KOK = Path(__file__).resolve().parents[2]
CHUNK_DOSYASI = KOK / "teslim_kenan" / "chunks" / "chunks_son_hal" / "chunks_fikra.jsonl"
ONBELLEK = Path(__file__).resolve().parent / "onbellek"
MODEL_ADI = "intfloat/multilingual-e5-large"
MAKS_TOKEN = 512
BATCH = 16

_chunklar: list[dict] | None = None
_vektorler: np.ndarray | None = None
_model = None


def _chunklari_yukle() -> list[dict]:
    with open(CHUNK_DOSYASI, encoding="utf-8") as f:
        return [json.loads(satir) for satir in f if satir.strip()]


def _model_yukle():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer

        _model = SentenceTransformer(MODEL_ADI, device="cpu")
        _model.max_seq_length = min(_model.max_seq_length, MAKS_TOKEN)
    return _model


def _parmak_izi(chunklar: list[dict]) -> str:
    h = hashlib.sha256(MODEL_ADI.encode())
    for c in chunklar:
        h.update(c["chunk_id"].encode())
        h.update(c["metin"].encode())
    return h.hexdigest()[:16]


def _hazirla() -> None:
    """Chunk'ları ve embedding'leri belleğe alır; önbellek yoksa ya da eskiyse yeniden hesaplar."""
    global _chunklar, _vektorler
    if _vektorler is not None:
        return
    chunklar = _chunklari_yukle()
    iz = _parmak_izi(chunklar)
    npy = ONBELLEK / f"e5large_fikra_{iz}.npy"
    if npy.exists():
        vektorler = np.load(npy)
    else:
        print(f"[ara] Önbellek yok, {len(chunklar)} chunk kodlanıyor (CPU, birkaç dakika)...", file=sys.stderr)
        model = _model_yukle()
        vektorler = model.encode(
            [f"passage: {c['metin']}" for c in chunklar],
            batch_size=BATCH,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True,
        ).astype(np.float32)
        ONBELLEK.mkdir(parents=True, exist_ok=True)
        np.save(npy, vektorler)
    if vektorler.shape[0] != len(chunklar):
        raise RuntimeError(f"Önbellek bozuk: {npy} ({vektorler.shape[0]} vektör, {len(chunklar)} chunk)")
    _chunklar, _vektorler = chunklar, vektorler


def _cikti(c: dict, skor: float) -> dict:
    return {
        "chunk_id": c["chunk_id"],
        "metin": c["metin"],
        "birim_ids": list(c.get("birim_idler") or [c["birim_id"]]),
        "belge_id": c["belge_kod"],
        "sayfa_baslangic": c.get("sayfa_baslangic"),
        "sayfa_bitis": c.get("sayfa_bitis"),
        "skor": round(float(skor), 4),
        # Faz 5'te atıf yazımı için ek alanlar
        "belge_kisa_ad": c.get("belge_kisa_ad"),
        "madde_no": c.get("madde_no"),
        "fikra_no": c.get("fikra_no"),
        "baslik": c.get("baslik"),
    }


def ara(soru: str, k: int = 5) -> list[dict]:
    """Seçilen yöntem + chunk setiyle ilk k chunk'ı döndürür.
    Her öğe: {"chunk_id", "metin", "birim_ids", "belge_id", "sayfa_baslangic", "sayfa_bitis", "skor", ...}"""
    return ara_toplu([soru], k=k)[0]


def soru_vektorleri(sorular: list[str]) -> np.ndarray:
    """Soruları "query: " önekiyle kodlar (L2-normalize). Faz 6 uygulaması da bunu kullanır."""
    model = _model_yukle()
    return model.encode(
        [f"query: {s}" for s in sorular],
        batch_size=BATCH,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    ).astype(np.float32)


def chunk_vektorleri() -> tuple[list[dict], np.ndarray, str]:
    """Bütün chunk'lar, embedding'leri (önbellekten) ve parmak izi. Faz 6'da Qdrant'a yüklemek için."""
    _hazirla()
    return _chunklar, _vektorler, _parmak_izi(_chunklar)


def ara_toplu(sorular: list[str], k: int = 5) -> list[list[dict]]:
    """Birden çok soruyu tek seferde kodlayarak arar (Faz 5'te 100 soru için hızlı yol)."""
    _hazirla()
    q = soru_vektorleri(sorular)
    skorlar = q @ _vektorler.T
    sonuc = []
    for satir in skorlar:
        sira = np.argsort(-satir, kind="stable")[:k]
        sonuc.append([_cikti(_chunklar[i], satir[i]) for i in sira])
    return sonuc


def main() -> None:
    p = argparse.ArgumentParser(description="Fıkra + multilingual-e5-large ile mevzuat araması")
    p.add_argument("soru")
    p.add_argument("-k", type=int, default=5)
    p.add_argument("--json", action="store_true", help="Tam çıktıyı JSON olarak yaz")
    a = p.parse_args()
    sonuclar = ara(a.soru, k=a.k)
    if a.json:
        print(json.dumps(sonuclar, ensure_ascii=False, indent=2))
        return
    for i, r in enumerate(sonuclar, 1):
        sayfa = r["sayfa_baslangic"] if r["sayfa_baslangic"] == r["sayfa_bitis"] else f"{r['sayfa_baslangic']}-{r['sayfa_bitis']}"
        print(f"{i}. [{r['skor']:.4f}] {r['chunk_id']}  (s. {sayfa})")
        print("   " + r["metin"].replace("\n", " ")[:200])


if __name__ == "__main__":
    main()

"""FastAPI uygulaması: soru-cevap servisi, kaynak gösterimi ve tek sayfalık arayüz.

Çalıştırma (proje kökünden):
    .venv/Scripts/python -m uvicorn uygulama.api:app --port 8000
"""
from __future__ import annotations

import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

from . import ayarlar
from .kayit import Kayitci
from .rag import ModelHatasi, RagServisi, belge_bilgileri, openai_cagir

STATIK = Path(__file__).resolve().parent / "statik"
ISINMA_SORULARI = [
    "kredi kartı",
    "Mevduat hesabı nasıl açılır?",
    "Kredi kartı asgari ödeme tutarı süresinde ödenmezse kart hamiline ne olur?",
    "Bankalar müşterilerinden hangi ücretleri alabilir ve bu ücretler için önceden onay gerekir mi?",
    "Kişisel verilerin işlenmesinde açık rıza aranmayan haller nelerdir ve veri sorumlusunun "
    "aydınlatma yükümlülüğü kapsamında ilgili kişiye hangi bilgileri vermesi gerekir?",
    "Tüketici kredisi sözleşmesinde erken ödeme yapılırsa faiz indirimi uygulanır mı?",
]


class SoruIstegi(BaseModel):
    soru: str = Field(..., min_length=1, max_length=ayarlar.SORU_MAKS_KARAKTER)

    @field_validator("soru")
    @classmethod
    def bos_olmasin(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Soru boş olamaz")
        return v


class Kaynak(BaseModel):
    sira: int
    chunk_id: str
    belge_id: str
    belge_ad: str
    belge_kisa_ad: str | None
    kaynak_url: str | None
    madde_no: str | None
    fikra_no: str | None
    baslik: str | None
    sayfa_baslangic: int | None
    sayfa_bitis: int | None
    skor: float | None
    metin: str


class SoruYaniti(BaseModel):
    sorgu_id: int
    soru: str
    cevap: str
    kaynaklar: list[Kaynak]
    model: str
    model_yanit: str | None
    sure_arama_sn: float
    sure_model_sn: float


class GeriBildirimIstegi(BaseModel):
    sorgu_id: int
    deger: int = Field(..., description="1: faydalı, -1: faydasız")
    yorum: str | None = Field(None, max_length=2000)

    @field_validator("deger")
    @classmethod
    def arti_eksi_bir(cls, v: int) -> int:
        if v not in (-1, 1):
            raise ValueError("deger 1 ya da -1 olmalı")
        return v


def _varsayilan_servisler():
    from .arama import QdrantArayici, istemci

    arayici = QdrantArayici(istemci())
    arayici.hazirla()
    # Isınma: modelden sonraki ilk birkaç kodlama yavaştır (Docker'da 11,6 → 6,4 → 3,3 sn, sonra ~0,5 sn).
    # Bu bedeli ilk kullanıcılar değil açılış ödesin.
    t0 = time.perf_counter()
    for metin in ISINMA_SORULARI:
        arayici.ara(metin, k=1)
    print(f"[api] Isınma: {len(ISINMA_SORULARI)} arama, {time.perf_counter() - t0:.1f} sn", file=sys.stderr)
    anahtar = ayarlar.openai_anahtari()
    if not anahtar:
        print("[api] UYARI: OPENAI_API_KEY yok; /api/sor 503 döner.", file=sys.stderr)
    rag = RagServisi(arayici, openai_cagir(anahtar) if anahtar else None)
    return rag, Kayitci(ayarlar.veritabani_yolu())


def uygulama_olustur(rag: RagServisi | None = None, kayitci: Kayitci | None = None) -> FastAPI:
    """Testler sahte arama/model ve geçici veritabanı verebilir; verilmezse gerçek servisler kurulur."""

    @asynccontextmanager
    async def yasam(app: FastAPI):
        if rag is None or kayitci is None:
            app.state.rag, app.state.kayitci = _varsayilan_servisler()
        else:
            app.state.rag, app.state.kayitci = rag, kayitci
        yield

    app = FastAPI(title="Bankacılık Mevzuatı Soru-Cevap", version="1.0", lifespan=yasam)
    app.mount("/statik", StaticFiles(directory=STATIK), name="statik")

    @app.get("/", include_in_schema=False)
    def ana_sayfa():
        return FileResponse(STATIK / "index.html")

    @app.get("/api/saglik")
    def saglik():
        r: RagServisi = app.state.rag
        arayici = r.arayici
        return {
            "durum": "hazir",
            "model": ayarlar.MODEL,
            "model_anahtari_var": r.model_cagir is not None,
            "koleksiyon": getattr(arayici, "koleksiyon", None),
            "chunk_sayisi": getattr(arayici, "nokta_sayisi", None),
            "kayitlar": app.state.kayitci.sayac(),
        }

    @app.get("/api/belgeler")
    def belgeler():
        return sorted(belge_bilgileri().values(), key=lambda b: b["belge_id"])

    @app.post("/api/sor", response_model=SoruYaniti)
    def sor(istek: SoruIstegi):
        r: RagServisi = app.state.rag
        k: Kayitci = app.state.kayitci
        if r.model_cagir is None:
            raise HTTPException(503, "Model anahtarı tanımlı değil (OPENAI_API_KEY).")
        try:
            c = r.sor(istek.soru)
        except ModelHatasi as e:
            k.sorgu_yaz(soru=istek.soru.strip(), model=ayarlar.MODEL, hata=str(e)[:800])
            raise HTTPException(502, "Dil modeline ulaşılamadı. Lütfen biraz sonra tekrar deneyin.")
        sorgu_id = k.sorgu_yaz(
            soru=c.soru, model=c.model, cevap=c.cevap, model_yanit=c.model_yanit, kaynaklar=c.kaynaklar,
            sure_arama_sn=c.sure_arama_sn, sure_model_sn=c.sure_model_sn, girdi_token=c.girdi_token,
            cikti_token=c.cikti_token, finish_reason=c.finish_reason)
        return SoruYaniti(sorgu_id=sorgu_id, soru=c.soru, cevap=c.cevap, kaynaklar=c.kaynaklar, model=c.model,
                          model_yanit=c.model_yanit, sure_arama_sn=c.sure_arama_sn, sure_model_sn=c.sure_model_sn)

    @app.post("/api/geri-bildirim", status_code=201)
    def geri_bildirim(istek: GeriBildirimIstegi):
        kimlik = app.state.kayitci.geri_bildirim_yaz(istek.sorgu_id, istek.deger, istek.yorum)
        if kimlik is None:
            raise HTTPException(404, "Sorgu bulunamadı.")
        return {"id": kimlik}

    return app


# uvicorn uygulama.api:app — ağır kurulum (model, Qdrant) içe aktarmada değil, açılışta (lifespan) yapılır.
app = uygulama_olustur()

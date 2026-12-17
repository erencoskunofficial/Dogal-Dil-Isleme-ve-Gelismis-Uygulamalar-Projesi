"""FastAPI uygulaması: soru-cevap servisi, kaynak gösterimi ve tek sayfalık arayüz.

Çalıştırma (proje kökünden):
    .venv/Scripts/python -m uvicorn uygulama.api:app --port 8000
"""
from __future__ import annotations

import json
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import FileResponse, JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

from . import ayarlar
from .giris import ACIK_YOLLAR, CEREZ, SURE_SN, Giris, https_mi, istemci_ip
from .kayit import Kayitci
from .rag import ModelHatasi, RagServisi, belge_bilgileri, openai_cagir
from .sohbet import OpenAIIstemcisi, SohbetServisi

STATIK = Path(__file__).resolve().parent / "statik"
# React arayüzü (arayuz/, `npm run build`). Derlenmemişse eski tek sayfalık arayüz sunulur.
ARAYUZ = Path(ayarlar.ayar("ARAYUZ_DIZINI", str(ayarlar.KOK / "arayuz" / "dist")))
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


class MesajIstegi(BaseModel):
    icerik: str = Field(..., min_length=1, max_length=ayarlar.SORU_MAKS_KARAKTER)

    @field_validator("icerik")
    @classmethod
    def bos_olmasin(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Mesaj boş olamaz")
        return v


class GirisIstegi(BaseModel):
    kullanici: str = Field(..., max_length=100)
    sifre: str = Field(..., max_length=200)


class SohbetGuncelleme(BaseModel):
    baslik: str = Field(..., min_length=1, max_length=120)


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
    kayitci = Kayitci(ayarlar.veritabani_yolu())
    return rag, kayitci, SohbetServisi(rag, OpenAIIstemcisi(anahtar) if anahtar else None, kayitci)


def uygulama_olustur(rag: RagServisi | None = None, kayitci: Kayitci | None = None,
                     sohbet: SohbetServisi | None = None, giris: Giris | None = None) -> FastAPI:
    """Testler sahte arama/model ve geçici veritabanı verebilir; verilmezse gerçek servisler kurulur.
    `giris` verilmezse .env'deki GIRIS_* ayarları kullanılır (test ortamında rag verildiyse giriş kapalı)."""
    if giris is None:
        giris = Giris(None, None) if rag is not None else Giris.ayarlardan()
    if giris.acik and len(giris.sifre) < 8:
        raise SystemExit("GIRIS_SIFRE en az 8 karakter olmalı.")
    print(f"[api] Giriş: {'açık (kullanıcı: ' + giris.kullanici + ')' if giris.acik else 'KAPALI (GIRIS_SIFRE yok)'}",
          file=sys.stderr)

    @asynccontextmanager
    async def yasam(app: FastAPI):
        if rag is None or kayitci is None:
            app.state.rag, app.state.kayitci, app.state.sohbet = _varsayilan_servisler()
        else:
            app.state.rag, app.state.kayitci = rag, kayitci
            app.state.sohbet = sohbet or SohbetServisi(rag, None, kayitci)
        yield

    app = FastAPI(title="Bankacılık Mevzuatı Soru-Cevap", version="2.0", lifespan=yasam)
    app.state.giris = giris
    app.mount("/statik", StaticFiles(directory=STATIK), name="statik")

    # --- Giriş ---------------------------------------------------------------------------

    @app.middleware("http")
    async def oturum_denetimi(request: Request, sonraki):
        yol = request.url.path
        korunan = yol.startswith("/api/") or yol in ("/docs", "/redoc", "/openapi.json")
        if giris.acik and korunan and yol not in ACIK_YOLLAR \
                and not giris.jeton_gecerli(request.cookies.get(CEREZ)):
            return JSONResponse({"detail": "Giriş gerekli."}, status_code=401)
        return await sonraki(request)

    @app.get("/api/oturum")
    def oturum(request: Request):
        return {"giris_gerekli": giris.acik, "girildi": giris.jeton_gecerli(request.cookies.get(CEREZ)),
                "kullanici": giris.kullanici if giris.acik else None}

    @app.post("/api/giris")
    def giris_yap(istek: GirisIstegi, request: Request, response: Response):
        if not giris.acik:
            return {"girildi": True}
        ip = istemci_ip(request)
        if giris.engelli_mi(ip):
            raise HTTPException(429, "Çok fazla hatalı deneme. Birkaç dakika sonra tekrar deneyin.")
        if not giris.dogrula(istek.kullanici, istek.sifre):
            giris.hatali_deneme(ip)
            time.sleep(0.5)  # deneme hızını yavaşlat
            raise HTTPException(401, "Kullanıcı adı veya şifre hatalı.")
        giris.basarili(ip)
        response.set_cookie(CEREZ, giris.jeton_uret(), max_age=SURE_SN, httponly=True, samesite="lax",
                            secure=https_mi(request), path="/")
        return {"girildi": True, "kullanici": giris.kullanici}

    @app.post("/api/cikis")
    def cikis(response: Response):
        response.delete_cookie(CEREZ, path="/")
        return {"girildi": False}
    react_var = (ARAYUZ / "index.html").exists()
    if react_var and (ARAYUZ / "assets").exists():
        app.mount("/assets", StaticFiles(directory=ARAYUZ / "assets"), name="assets")

    @app.get("/", include_in_schema=False)
    def ana_sayfa():
        return FileResponse(ARAYUZ / "index.html" if react_var else STATIK / "index.html")

    @app.get("/s/{sohbet_id}", include_in_schema=False)
    def sohbet_sayfasi(sohbet_id: str):
        """React arayüzünde sohbet bağlantısı (/s/<id>) yenilendiğinde aynı sayfa açılır."""
        return FileResponse(ARAYUZ / "index.html" if react_var else STATIK / "index.html")

    @app.get("/klasik", include_in_schema=False)
    def klasik_sayfa():
        """Faz 6'nın tek soruluk arayüzü (karşılaştırma için)."""
        return FileResponse(STATIK / "index.html")

    # --- Sohbetler ---------------------------------------------------------------------

    def _sohbet_bul(sohbet_id: str) -> dict:
        s = app.state.kayitci.sohbet_oku(sohbet_id)
        if s is None:
            raise HTTPException(404, "Sohbet bulunamadı.")
        return s

    @app.get("/api/sohbetler")
    def sohbet_listesi():
        return app.state.kayitci.sohbetler()

    @app.post("/api/sohbetler", status_code=201)
    def sohbet_olustur():
        s = app.state.kayitci.sohbet_olustur()
        return {**s, "baglam": app.state.sohbet.baglam_durumu(s["id"])}

    @app.get("/api/sohbetler/{sohbet_id}")
    def sohbet_detay(sohbet_id: str):
        s = _sohbet_bul(sohbet_id)
        return {**s, "mesajlar": app.state.kayitci.mesajlar(sohbet_id),
                "baglam": app.state.sohbet.baglam_durumu(sohbet_id)}

    @app.patch("/api/sohbetler/{sohbet_id}")
    def sohbet_yeniden_adlandir(sohbet_id: str, istek: SohbetGuncelleme):
        _sohbet_bul(sohbet_id)
        app.state.kayitci.sohbet_guncelle(sohbet_id, baslik=istek.baslik.strip(), baslik_elle=1)
        return app.state.kayitci.sohbet_oku(sohbet_id)

    @app.delete("/api/sohbetler/{sohbet_id}", status_code=204)
    def sohbet_sil(sohbet_id: str):
        if not app.state.kayitci.sohbet_sil(sohbet_id):
            raise HTTPException(404, "Sohbet bulunamadı.")

    @app.post("/api/sohbetler/{sohbet_id}/sikistir")
    async def sohbet_sikistir(sohbet_id: str):
        _sohbet_bul(sohbet_id)
        if app.state.sohbet.model is None:
            raise HTTPException(503, "Model anahtarı tanımlı değil (OPENAI_API_KEY).")
        sonuc = await app.state.sohbet.sikistir(sohbet_id, zorla=True)
        if sonuc is None:
            raise HTTPException(409, "Özetlenecek kadar mesaj yok.")
        return sonuc

    @app.post("/api/sohbetler/{sohbet_id}/mesaj")
    async def mesaj_gonder(sohbet_id: str, istek: MesajIstegi):
        """Server-Sent Events: her satır `data: {"tur": ...}`. Olay türleri sohbet.py'de."""
        _sohbet_bul(sohbet_id)
        servis: SohbetServisi = app.state.sohbet
        if servis.model is None:
            raise HTTPException(503, "Model anahtarı tanımlı değil (OPENAI_API_KEY).")

        async def akis():
            try:
                async for olay in servis.mesaj_gonder(sohbet_id, istek.icerik):
                    yield f"data: {json.dumps(olay, ensure_ascii=False)}\n\n"
            except Exception as e:  # beklenmeyen hata: istemciye bildir, sunucuyu düşürme
                print(f"[api] sohbet hatası: {type(e).__name__}: {e}", file=sys.stderr)
                yield f"data: {json.dumps({'tur': 'hata', 'metin': 'Beklenmeyen bir hata oluştu.'})}\n\n"

        return StreamingResponse(akis(), media_type="text/event-stream",
                                 headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})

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

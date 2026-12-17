"""Soru → arama (ilk 5 fıkra) → gpt-6.1-terra → cevap + kaynaklar.

İstem, kaynak biçimi ve model ayarları Faz 5 betiğinden (deneyler/faz5_rag.py) alınır;
burada yeniden yazılmaz. Böylece Faz 5'te ölçülen başarı (doğruluk 82,6, sadakat %100)
uygulamadaki hat için de geçerli kalır.
"""
from __future__ import annotations

import json
import time
import urllib.error
from dataclasses import dataclass, field
from typing import Callable, Protocol

from . import ayarlar
from .ayarlar import f3

import faz5_rag  # noqa: E402  (SISTEM_ISTEMI, kullanici_mesaji, belge_adlari, _saf)


class Arayici(Protocol):
    def ara(self, soru: str, k: int) -> list[dict]: ...


ModelCagir = Callable[[list[dict]], dict]


class ModelHatasi(RuntimeError):
    pass


def belge_bilgileri() -> dict[str, dict]:
    """belge_id → {resmi_ad, kisa_ad, tur, kurum, kaynak_url, rg_tarih} (surumler/v1.0'dan)."""
    bilgiler = {}
    for kisi in ("eren", "kenan"):
        yol = ayarlar.KOK / "surumler" / "v1.0" / "korpus" / kisi / "belgeler.json"
        for b in json.loads(yol.read_text(encoding="utf-8")):
            if b.get("korpusta", True):
                bilgiler[b["belge_id"]] = {k: b.get(k) for k in
                                           ("belge_id", "resmi_ad", "kisa_ad", "tur", "kurum", "kaynak_url", "rg_tarih")}
    return bilgiler


def mesajlar(soru: str, kaynaklar: list[dict], adlar: dict) -> list[dict]:
    """Faz 5'te modele giden mesajların birebir aynısı."""
    return [
        {"role": "system", "content": faz5_rag.SISTEM_ISTEMI},
        {"role": "user", "content": faz5_rag.kullanici_mesaji({"soru": soru}, kaynaklar, adlar)},
    ]


def openai_cagir(anahtar: str, zaman_asimi: int = 120, deneme: int = 2) -> ModelCagir:
    """Faz 3/5 ile aynı uç nokta, model adı ve parametreler (f3.MODELLER['gpt-6.1-terra'])."""
    model_ayari = f3.MODELLER[ayarlar.MODEL]

    def cagir(msj: list[dict]) -> dict:
        govde = {"model": model_ayari["model"], "messages": msj, **model_ayari["parametreler"]}
        son_hata = None
        for i in range(deneme):
            try:
                return f3.istek(model_ayari["url"], govde, anahtar, zaman_asimi=zaman_asimi)
            except urllib.error.HTTPError as e:
                metin = e.read().decode("utf-8", "replace")[:500]
                son_hata = f"HTTP {e.code}: {metin}"
                if e.code in (400, 401, 403, 404):
                    break
            except Exception as e:  # ağ hatası, zaman aşımı
                son_hata = f"{type(e).__name__}: {e}"
            time.sleep(2 * (i + 1))
        raise ModelHatasi(son_hata)

    return cagir


@dataclass
class Cevap:
    soru: str
    cevap: str
    kaynaklar: list[dict]
    model: str
    model_yanit: str | None
    sure_arama_sn: float
    sure_model_sn: float
    girdi_token: int | None = None
    cikti_token: int | None = None
    finish_reason: str | None = None
    ham_kaynaklar: list[dict] = field(default_factory=list, repr=False)


class RagServisi:
    def __init__(self, arayici: Arayici, model_cagir: ModelCagir, k: int = ayarlar.K):
        self.arayici = arayici
        self.model_cagir = model_cagir
        self.k = k
        self.adlar = faz5_rag.belge_adlari()
        self.belgeler = belge_bilgileri()

    def kaynak_karti(self, sira: int, c: dict) -> dict:
        """Arayüzde gösterilecek kaynak bilgisi; [Kaynak i] numarası modele verilenle aynıdır."""
        b = self.belgeler.get(c["belge_id"], {})
        return {
            "sira": sira,
            "chunk_id": c["chunk_id"],
            "belge_id": c["belge_id"],
            "belge_ad": b.get("resmi_ad") or c.get("belge_kisa_ad") or c["belge_id"],
            "belge_kisa_ad": b.get("kisa_ad") or c.get("belge_kisa_ad"),
            "kaynak_url": b.get("kaynak_url"),
            "madde_no": c.get("madde_no"),
            "fikra_no": c.get("fikra_no"),
            "baslik": c.get("baslik"),
            "sayfa_baslangic": c.get("sayfa_baslangic"),
            "sayfa_bitis": c.get("sayfa_bitis"),
            "skor": c.get("skor"),
            "metin": faz5_rag._saf(c["metin"]),
        }

    def sor(self, soru: str) -> Cevap:
        soru = soru.strip()
        t0 = time.perf_counter()
        kaynaklar = self.arayici.ara(soru, self.k)
        t1 = time.perf_counter()
        yanit = self.model_cagir(mesajlar(soru, kaynaklar, self.adlar))
        t2 = time.perf_counter()
        secim = yanit["choices"][0]
        usage = yanit.get("usage") or {}
        return Cevap(
            soru=soru,
            cevap=(secim.get("message") or {}).get("content") or "",
            kaynaklar=[self.kaynak_karti(i, c) for i, c in enumerate(kaynaklar, 1)],
            model=ayarlar.MODEL,
            model_yanit=yanit.get("model"),
            sure_arama_sn=round(t1 - t0, 3),
            sure_model_sn=round(t2 - t1, 3),
            girdi_token=usage.get("prompt_tokens"),
            cikti_token=usage.get("completion_tokens"),
            finish_reason=secim.get("finish_reason"),
            ham_kaynaklar=kaynaklar,
        )

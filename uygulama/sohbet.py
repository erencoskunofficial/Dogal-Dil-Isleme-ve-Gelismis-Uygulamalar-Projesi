"""Sohbet servisi: çok turlu konuşma, akışlı (streaming) cevap, geçmiş ve bağlam sıkıştırma.

Bir mesaj geldiğinde (`SohbetServisi.mesaj_gonder`, olay üreten async generator):
  1. Yönlendirme: hızlı bir model çağrısı (akıl yürütme kapalı) mesajın mevzuat araması
     gerektirip gerektirmediğine karar verir ("merhaba", "teşekkürler" → arama yok) ve takip
     sorularını tek başına anlaşılır bir arama sorgusuna çevirir. İlk soruda sorgu kullanıcının
     kendi cümlesidir (Faz 5 ile aynı); arama yönlendirmeyle paralel başlatılır.
  2. Arama: Faz 4/5'te seçilen arama (fıkra + e5-large, ilk 5). Kaynak kartları cevaptan önce gönderilir.
  0. Bağlam: eşik aşılacaksa önce eski mesajlar özetlenir (sıkıştırma) ve bu bir olay olarak bildirilir.
  4. Cevap: Faz 5 istemi ve model ayarlarıyla, token token akış.
  5. Kayıt: mesajlar `mesajlar` tablosuna, model çağrısı `sorgular` tablosuna yazılır.

Not: gpt-6.1-terra Chat Completions'ta araç çağırmayı yalnızca reasoning_effort='none' ile kabul
ediyor. Cevabı Faz 5'teki gibi akıl yürütme açıkken üretmek için araç çağırma yerine ayrı bir
yönlendirme çağrısı kullanılır.

Olaylar ({"tur": ...}):
  durum      {"adim": "anlama|arama|sikistirma|dusunme", "metin"}
  arama      {"sorgu"}
  kaynaklar  {"kaynaklar": [...]}
  sikistirma {"ozet", "ozetlenen_mesaj"}
  parca      {"metin"}
  bitti      {"mesaj_id", "sorgu_id", "baslik", "baglam", "sure_ms"}
  hata       {"metin"}
"""
from __future__ import annotations

import asyncio
import re
import json
import time
from typing import AsyncIterator, Protocol

import httpx

from . import ayarlar, baglam
from .ayarlar import f3
from .kayit import Kayitci
from .rag import RagServisi

import faz5_rag  # noqa: E402

SOHBET_ISTEMI = (
    "Türk bankacılık mevzuatı asistanısın. Kullanıcıyla Türkçe, kısa ve doğal konuş. "
    "Bu mesaj için mevzuat araması yapılmadı; bu yüzden mevzuata dair sayı, süre, tutar ya da kural "
    "verme. Selamlaşma, teşekkür veya sohbet ise kısaca karşılık ver; gerekirse kullanıcının bankacılık "
    "mevzuatıyla ilgili sorusunu sormasını iste. Önceki cevaplarını özetlemen ya da açıklaman istenirse "
    "yalnızca konuşmada geçen bilgileri kullan."
)

YONLENDIRME_ISTEMI = (
    "Bir bankacılık mevzuatı asistanının yönlendiricisisin. Kullanıcının SON mesajı için karar ver:\n"
    "- arama_gerekli: Mesaj bankacılık, kredi, kart, mevduat, ücret, faiz, KVKK, MASAK gibi mevzuata dair "
    "bilgi istiyorsa true. Selamlaşma, teşekkür, vedalaşma, asistanın kendisi hakkında soru, önceki cevabı "
    "kısaltma/açıklama isteği ise false.\n"
    "- sorgu: arama_gerekli true ise, önceki konuşmayı hesaba katan, tek başına anlaşılır kısa Türkçe arama "
    "sorgusu. Kullanıcının kendi ifadelerini koru, gereksiz kelime ekleme. false ise boş.\n"
    "- baslik: Konuşma için 2-6 kelimelik kısa Türkçe başlık."
)

YONLENDIRME_SEMASI = {"type": "json_schema", "json_schema": {"name": "yonlendirme", "strict": True, "schema": {
    "type": "object", "additionalProperties": False,
    "properties": {"arama_gerekli": {"type": "boolean"}, "sorgu": {"type": "string"}, "baslik": {"type": "string"}},
    "required": ["arama_gerekli", "sorgu", "baslik"]}}}

OZET_ISTEMI = (
    "Aşağıdaki konuşmayı, devam edebilmek için gereken her şeyi koruyarak özetle. Kullanıcının sorduğu "
    "konuları, verilen cevaplardaki somut bilgileri (sayı, süre, tutar, şart) ve dayandıkları kaynakları "
    "(belge adı, madde/fıkra) mutlaka koru. Madde işaretleriyle, en fazla 250 kelime, Türkçe yaz."
)


class ModelIstemcisi(Protocol):
    async def yonlendir(self, mesajlar: list[dict]) -> dict: ...
    def akis(self, mesajlar: list[dict], hizli: bool = False) -> AsyncIterator[dict]: ...
    async def ozetle(self, metin: str) -> str: ...


class ModelHatasi(RuntimeError):
    pass


class OpenAIIstemcisi:
    """Faz 5 ile aynı uç nokta ve model ayarları; cevap çağrısı akışlıdır."""

    def __init__(self, anahtar: str, zaman_asimi: float = 180):
        self.ayar = f3.MODELLER[ayarlar.MODEL]
        self.basliklar = {"Authorization": f"Bearer {anahtar}", "Content-Type": "application/json"}
        self.zaman_asimi = zaman_asimi

    async def _tek(self, govde: dict) -> dict:
        async with httpx.AsyncClient(timeout=self.zaman_asimi) as c:
            for deneme in range(2):
                try:
                    r = await c.post(self.ayar["url"], headers=self.basliklar, json=govde)
                except httpx.HTTPError as e:
                    if deneme:
                        raise ModelHatasi(f"{type(e).__name__}: {e}")
                    await asyncio.sleep(1)
                    continue
                if r.status_code == 200:
                    return r.json()
                if r.status_code in (400, 401, 403, 404) or deneme:
                    raise ModelHatasi(f"HTTP {r.status_code}: {r.text[:500]}")
                await asyncio.sleep(1)
        raise ModelHatasi("yanıt yok")

    async def yonlendir(self, mesajlar: list[dict]) -> dict:
        d = await self._tek({"model": self.ayar["model"], "reasoning_effort": "none", "max_completion_tokens": 300,
                             "response_format": YONLENDIRME_SEMASI,
                             "messages": [{"role": "system", "content": YONLENDIRME_ISTEMI}, *mesajlar]})
        return json.loads(d["choices"][0]["message"]["content"])

    async def ozetle(self, metin: str) -> str:
        d = await self._tek({"model": self.ayar["model"], "reasoning_effort": "none", "max_completion_tokens": 900,
                             "messages": [{"role": "system", "content": OZET_ISTEMI}, {"role": "user", "content": metin}]})
        return (d["choices"][0]["message"]["content"] or "").strip()

    async def akis(self, mesajlar: list[dict], hizli: bool = False) -> AsyncIterator[dict]:
        """hizli=True: arama yapılmayan turlar (selamlaşma vb.) için akıl yürütme kapalı.
        Mevzuat cevapları her zaman Faz 5 ayarlarıyla (hizli=False) üretilir."""
        govde = {"model": self.ayar["model"], "messages": mesajlar, "stream": True,
                 "stream_options": {"include_usage": True}, **self.ayar["parametreler"]}
        if hizli:
            govde["reasoning_effort"] = "none"
        async with httpx.AsyncClient(timeout=httpx.Timeout(self.zaman_asimi, connect=15)) as c:
            async with c.stream("POST", self.ayar["url"], headers=self.basliklar, json=govde) as r:
                if r.status_code != 200:
                    raise ModelHatasi(f"HTTP {r.status_code}: {(await r.aread()).decode('utf-8', 'replace')[:500]}")
                son = {}
                async for satir in r.aiter_lines():
                    if not satir.startswith("data: ") or satir == "data: [DONE]":
                        continue
                    d = json.loads(satir[6:])
                    if d.get("usage"):
                        son["usage"] = d["usage"]
                    if d.get("model"):
                        son["model"] = d["model"]
                    for secim in d.get("choices") or []:
                        if secim.get("finish_reason"):
                            son["finish_reason"] = secim["finish_reason"]
                        parca = (secim.get("delta") or {}).get("content")
                        if parca:
                            yield {"parca": parca}
                yield {"son": son}


_KUCUK_KONUSMA = re.compile(
    r"^(merhaba(lar)?|selam(lar)?|s\.?a\.?|slm|hey|günaydın|iyi (günler|akşamlar|geceler)|nasılsın(ız)?|"
    r"teşekkür(ler| ederim)?|çok teşekkürler|sağ ?ol(un)?|eyvallah|tşk|tamam(dır)?|anladım|ok(ey)?|"
    r"görüşürüz|hoşça ?kal(ın)?|bye)([\s,!.?]+(merhaba|selam|teşekkürler|sağ ?ol|tamam|hocam|dostum))*[\s!.?,:)]*$",
    re.IGNORECASE)


def kucuk_konusma(metin: str) -> bool:
    """Açık selamlaşma/teşekkür: yönlendirme çağrısı ve arama gerekmez."""
    return bool(_KUCUK_KONUSMA.match(metin.strip().replace("İ", "i").lower()))


def _kisalt(metin: str, n: int = 1500) -> str:
    return metin if len(metin) <= n else metin[:n] + " …"


def _varsayilan_baslik(metin: str) -> str:
    metin = " ".join(metin.split())
    return metin if len(metin) <= 60 else metin[:57].rsplit(" ", 1)[0] + "…"


class SohbetServisi:
    def __init__(self, rag: RagServisi, model: ModelIstemcisi | None, kayitci: Kayitci):
        self.rag = rag            # arayıcı, kaynak kartları ve belge adları buradan
        self.model = model
        self.kayitci = kayitci

    # --- Bağlam ---------------------------------------------------------------------------

    def tasinan_token(self, sohbet: dict, mesajlar: list[dict]) -> int:
        """Bir sonraki çağrıda sistem istemi + özet + geçmiş olarak taşınacak tahmini token."""
        return baglam.mesaj_tokenleri([{"role": "system", "content": faz5_rag.SISTEM_ISTEMI},
                                       *baglam.ozet_mesaji(sohbet.get("ozet")),
                                       *baglam.gecmis(mesajlar, sohbet.get("ozet_son_mesaj"))])

    def baglam_durumu(self, sohbet_id: str) -> dict:
        sohbet = self.kayitci.sohbet_oku(sohbet_id)
        return baglam.doluluk(self.tasinan_token(sohbet, self.kayitci.mesajlar(sohbet_id)))

    async def sikistir(self, sohbet_id: str, zorla: bool = False) -> dict | None:
        """Eski mesajları özetler. Özetlenecek mesaj yoksa None döner."""
        sohbet = self.kayitci.sohbet_oku(sohbet_id)
        mesajlar = self.kayitci.mesajlar(sohbet_id)
        hedef = baglam.ozetlenecekler(mesajlar, sohbet.get("ozet_son_mesaj"))
        if zorla and not hedef:
            adaylar = [m for m in mesajlar if m["rol"] in ("user", "assistant")
                       and m["id"] > (sohbet.get("ozet_son_mesaj") or 0) and m["durum"] != "hata"]
            hedef = adaylar[:-2] if len(adaylar) > 2 else []
        if not hedef:
            return None
        metin = ""
        if sohbet.get("ozet"):
            metin += f"ÖNCEKİ ÖZET:\n{sohbet['ozet']}\n\n"
        metin += "KONUŞMA:\n" + "\n\n".join(
            f"{'Kullanıcı' if m['rol'] == 'user' else 'Asistan'}: {m['icerik']}" for m in hedef)
        ozet = await self.model.ozetle(metin)
        son_id = hedef[-1]["id"]
        self.kayitci.sohbet_guncelle(sohbet_id, ozet=ozet, ozet_son_mesaj=son_id)
        self.kayitci.mesaj_yaz(sohbet_id, "ozet", ozet)
        sohbet = self.kayitci.sohbet_oku(sohbet_id)
        token = self.tasinan_token(sohbet, self.kayitci.mesajlar(sohbet_id))
        self.kayitci.sohbet_guncelle(sohbet_id, baglam_token=token)
        return {"ozet": ozet, "ozetlenen_mesaj": len(hedef), "baglam": baglam.doluluk(token)}

    # --- Bir tur --------------------------------------------------------------------------

    async def mesaj_gonder(self, sohbet_id: str, icerik: str) -> AsyncIterator[dict]:
        t0 = time.perf_counter()
        icerik = icerik.strip()
        sohbet = self.kayitci.sohbet_oku(sohbet_id)
        onceki = self.kayitci.mesajlar(sohbet_id)
        ilk_tur = not any(m["rol"] == "user" for m in onceki)

        # 0) Bağlam: bu turun kaynaklarıyla eşik aşılacaksa önce eski mesajlar özetlenir. Kullanıcı
        #    mesajından önce yapılır ki özet ayracı sohbette doğru yerde (bu sorudan önce) dursun.
        if not ilk_tur and baglam.sikistirma_gerekli(self.tasinan_token(sohbet, onceki)):
            yield {"tur": "durum", "adim": "sikistirma", "metin": "Bağlam doldu, eski mesajlar özetleniyor"}
            try:
                s = await self.sikistir(sohbet_id, zorla=True)   # kısa ama uzun mesajlı sohbette son 2 mesajı korur
                if s:
                    yield {"tur": "sikistirma", **s}
            except Exception as e:
                yield {"tur": "durum", "adim": "sikistirma", "metin": f"Özetleme yapılamadı ({type(e).__name__})"}
            sohbet = self.kayitci.sohbet_oku(sohbet_id)
            onceki = self.kayitci.mesajlar(sohbet_id)

        self.kayitci.mesaj_yaz(sohbet_id, "user", icerik)

        # 1) Yönlendirme. Açık selamlaşma/teşekkür yerelde tanınır (model çağrısı yok). Henüz arama
        #    yapılmamış bir sohbette sorgu kullanıcının kendi cümlesidir (Faz 5 ile aynı) ve arama
        #    yönlendirmeyle paralel başlar.
        ilk_arama = not any(m["rol"] == "assistant" and m.get("arama_sorgusu") for m in onceki)
        if kucuk_konusma(icerik):
            yon = {"arama_gerekli": False, "sorgu": "", "baslik": ""}
            on_arama = None
        else:
            yield {"tur": "durum", "adim": "anlama", "metin": "Mesajınız değerlendiriliyor"}
            gecmis = baglam.gecmis(onceki, None)[-ayarlar.YONLENDIRME_GECMIS:]
            yon_mesajlar = [{"role": m["role"], "content": _kisalt(m["content"])} for m in gecmis] + \
                           [{"role": "user", "content": icerik}]
            on_arama = asyncio.create_task(asyncio.to_thread(self.rag.arayici.ara, icerik, self.rag.k)) \
                if ilk_arama else None
            try:
                yon = await self.model.yonlendir(yon_mesajlar)
            except Exception:  # yönlendirme başarısızsa güvenli taraf: ara
                yon = {"arama_gerekli": True, "sorgu": icerik, "baslik": ""}
        arama_gerekli = bool(yon.get("arama_gerekli"))
        sorgu = icerik if ilk_arama else ((yon.get("sorgu") or "").strip() or icerik)

        # Başlık: kullanıcı elle değiştirmediyse ilk mevzuat sorusundan (selamlaşmadan değil) üretilir
        baslik = sohbet["baslik"]
        if not sohbet.get("baslik_elle") and arama_gerekli and ilk_arama:
            baslik = (yon.get("baslik") or "").strip() or _varsayilan_baslik(icerik)
            self.kayitci.sohbet_guncelle(sohbet_id, baslik=baslik)

        # 2) Arama
        ham, kartlar, sure_arama = [], [], 0.0
        if arama_gerekli:
            yield {"tur": "durum", "adim": "arama", "metin": "Mevzuatta aranıyor"}
            yield {"tur": "arama", "sorgu": sorgu}
            ta = time.perf_counter()
            ham = await on_arama if on_arama else await asyncio.to_thread(self.rag.arayici.ara, sorgu, self.rag.k)
            sure_arama = time.perf_counter() - ta
            kartlar = [self.rag.kaynak_karti(i, c) for i, c in enumerate(ham, 1)]
            yield {"tur": "kaynaklar", "kaynaklar": kartlar}
        elif on_arama:
            on_arama.cancel()

        # 3) Modele gidecek mesajlar: sistem + özet + özetten sonraki geçmiş + bu tur
        sohbet = self.kayitci.sohbet_oku(sohbet_id)
        onceki_mesajlar = onceki
        sistem = faz5_rag.SISTEM_ISTEMI if arama_gerekli else SOHBET_ISTEMI
        son_mesaj = faz5_rag.kullanici_mesaji({"soru": icerik}, ham, self.rag.adlar) if arama_gerekli else icerik
        mesajlar = [{"role": "system", "content": sistem}, *baglam.ozet_mesaji(sohbet.get("ozet")),
                    *baglam.gecmis(onceki_mesajlar, sohbet.get("ozet_son_mesaj")),
                    {"role": "user", "content": son_mesaj}]

        # 4) Cevap akışı
        yield {"tur": "durum", "adim": "dusunme", "metin": "Cevap hazırlanıyor"}
        metin, son, durum, hata = "", {}, "tamam", None
        tm = time.perf_counter()
        try:
            async for olay in self.model.akis(mesajlar, hizli=not arama_gerekli):
                if "parca" in olay:
                    metin += olay["parca"]
                    yield {"tur": "parca", "metin": olay["parca"]}
                else:
                    son = olay.get("son") or {}
        except asyncio.CancelledError:
            durum = "durduruldu"
            raise
        except Exception as e:
            durum, hata = "hata", f"{type(e).__name__}: {e}"[:800]
        finally:
            sure_model = time.perf_counter() - tm
            usage = son.get("usage") or {}
            sorgu_id = self.kayitci.sorgu_yaz(
                soru=icerik, model=ayarlar.MODEL, cevap=metin or None, model_yanit=son.get("model"),
                kaynaklar=kartlar, sure_arama_sn=round(sure_arama, 3), sure_model_sn=round(sure_model, 3),
                girdi_token=usage.get("prompt_tokens"), cikti_token=usage.get("completion_tokens"),
                finish_reason=son.get("finish_reason") or (durum if durum != "tamam" else None), hata=hata)
            sure_ms = int((time.perf_counter() - t0) * 1000)
            mesaj_id = self.kayitci.mesaj_yaz(
                sohbet_id, "assistant", metin if durum != "hata" else (metin or ""),
                arama_sorgusu=sorgu if arama_gerekli else None, kaynaklar=kartlar,
                sorgu_id=sorgu_id, sure_ms=sure_ms, durum=durum)
            sohbet = self.kayitci.sohbet_oku(sohbet_id)
            token = self.tasinan_token(sohbet, self.kayitci.mesajlar(sohbet_id))
            self.kayitci.sohbet_guncelle(sohbet_id, baglam_token=token)

        if durum == "hata":
            yield {"tur": "hata", "metin": "Dil modeline ulaşılamadı. Lütfen biraz sonra tekrar deneyin.",
                   "mesaj_id": mesaj_id}
            return
        yield {"tur": "bitti", "mesaj_id": mesaj_id, "sorgu_id": sorgu_id, "baslik": baslik,
               "baglam": baglam.doluluk(token), "sure_ms": sure_ms,
               "model_token": usage.get("prompt_tokens")}

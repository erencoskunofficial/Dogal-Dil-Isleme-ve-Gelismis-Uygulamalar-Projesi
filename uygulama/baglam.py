"""Sohbet bağlamı: token sayımı, modele giden mesajların kurulması ve sıkıştırma kararı.

Bir turda modele giden mesajlar:
    [system]   Faz 5 sistem istemi (arama yapılan tur) ya da sohbet istemi (arama yapılmayan tur)
    [system]   "Önceki konuşmanın özeti: ..."            (sohbet sıkıştırıldıysa)
    [user/assistant ...]  özetten sonraki mesajlar         (eski turların kaynak metinleri taşınmaz)
    [user]     bu turun mesajı; arama yapıldıysa Faz 5 biçiminde: "Mevzuat kaynakları: ... Soru: ..."

Geçmişi olmayan bir sohbetin ilk mevzuat sorusunda mesajlar Faz 5'tekiyle birebir aynıdır;
böylece Faz 5'te ölçülen doğruluk ilk soruda aynen geçerlidir.

Token sayımı tiktoken (o200k_base, açık kaynak) ile yapılır; kodlayıcı yüklenemezse
karakter/3,5 yaklaşımına düşülür. Gerçek değer her turdan sonra API'nin `usage` alanından okunur.
"""
from __future__ import annotations

from functools import lru_cache

from . import ayarlar

MESAJ_EK_TOKEN = 4   # rol ve ayraçlar için mesaj başına yaklaşık ek


@lru_cache(maxsize=1)
def _kodlayici():
    try:
        import tiktoken
        return tiktoken.get_encoding("o200k_base")
    except Exception:  # paket yok ya da kodlama dosyası indirilemedi
        return None


def token_say(metin: str) -> int:
    kod = _kodlayici()
    if kod is None:
        return int(len(metin) / 3.5) + 1
    return len(kod.encode(metin, disallowed_special=()))


def mesaj_tokenleri(mesajlar: list[dict]) -> int:
    return sum(token_say(m.get("content") or "") + MESAJ_EK_TOKEN for m in mesajlar) + 3


def ozet_mesaji(ozet: str | None) -> list[dict]:
    if not ozet:
        return []
    return [{"role": "system", "content": f"Önceki konuşmanın özeti (eski mesajlar sıkıştırıldı):\n{ozet}"}]


def gecmis(mesajlar: list[dict], ozet_son_mesaj: int | None) -> list[dict]:
    """Veritabanı mesajlarından modele gidecek geçmiş: özetten sonraki user/assistant mesajları."""
    sinir = ozet_son_mesaj or 0
    return [{"role": m["rol"], "content": m["icerik"]} for m in mesajlar
            if m["rol"] in ("user", "assistant") and m["id"] > sinir and m["durum"] != "hata" and m["icerik"]]


def doluluk(token: int) -> dict:
    pencere = ayarlar.BAGLAM_PENCERESI
    return {"kullanilan": token, "pencere": pencere, "oran": round(min(token / pencere, 1.0), 4),
            "esik": ayarlar.SIKISTIRMA_ESIGI}


def sikistirma_gerekli(tasinan_token: int) -> bool:
    """Bu turda eklenecek kaynaklarla birlikte eşik aşılacaksa sıkıştır."""
    return tasinan_token + ayarlar.KAYNAK_PAYI > ayarlar.SIKISTIRMA_ESIGI * ayarlar.BAGLAM_PENCERESI


def ozetlenecekler(mesajlar: list[dict], ozet_son_mesaj: int | None) -> list[dict]:
    """Son KORUNAN_SON_MESAJ mesaj dışında, henüz özetlenmemiş user/assistant mesajları."""
    adaylar = [m for m in mesajlar if m["rol"] in ("user", "assistant") and m["id"] > (ozet_son_mesaj or 0)
               and m["durum"] != "hata"]
    return adaylar[:-ayarlar.KORUNAN_SON_MESAJ] if len(adaylar) > ayarlar.KORUNAN_SON_MESAJ else []

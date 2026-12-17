"""Sohbet servisi testleri: yönlendirme, akış, geçmiş, bağlam sıkıştırma ve uç noktalar.

Gerçek model yerine sahte bir istemci kullanılır; arama Faz 5'in kayıtlı bağlamından gelir.
"""
import json

import pytest
from fastapi.testclient import TestClient

import faz5_rag
from uygulama import ayarlar, baglam
from uygulama.api import uygulama_olustur
from uygulama.kayit import Kayitci
from uygulama.rag import RagServisi
from uygulama.sohbet import SOHBET_ISTEMI, ModelHatasi, SohbetServisi

from test_birim import KayitliArayici, sahte_model

SELAM = {"merhaba", "teşekkürler"}


class SahteIstemci:
    def __init__(self, cevap="Asgari tutar ödenmezse bildirim yapılır. Dayanak: [Kaynak 1]", bozuk=False):
        self.cevap, self.bozuk = cevap, bozuk
        self.akis_cagrilari, self.yonlendirme_cagrilari, self.ozetler = [], [], []

    async def yonlendir(self, mesajlar):
        self.yonlendirme_cagrilari.append(mesajlar)
        son = mesajlar[-1]["content"]
        if son.lower() in SELAM:
            return {"arama_gerekli": False, "sorgu": "", "baslik": "Selamlaşma"}
        return {"arama_gerekli": True, "sorgu": f"YENİDEN YAZILMIŞ: {son}", "baslik": "Kredi kartı borcu"}

    async def ozetle(self, metin):
        self.ozetler.append(metin)
        return "- Kullanıcı kredi kartı borcunu sordu; 5464 md. 8/2 anlatıldı."

    async def akis(self, mesajlar, hizli=False):
        self.hizli_cagrilar = getattr(self, "hizli_cagrilar", []) + [hizli]
        self.akis_cagrilari.append(mesajlar)
        if self.bozuk:
            raise ModelHatasi("HTTP 500")
        for parca in self.cevap.split(" "):
            yield {"parca": parca + " "}
        yield {"son": {"usage": {"prompt_tokens": 1500, "completion_tokens": 60}, "model": "sahte",
                       "finish_reason": "stop"}}


@pytest.fixture
def ornek(sorular):
    return next(s for s in sorular if s["soru_id"] == "E001")


@pytest.fixture
def kur(sorular, faz5_baglam, tmp_path):
    def _kur(**kw):
        kayitci = Kayitci(tmp_path / "k.sqlite3")
        rag = RagServisi(KayitliArayici(sorular, faz5_baglam), sahte_model())
        model = SahteIstemci(**kw)
        c = TestClient(uygulama_olustur(rag, kayitci, SohbetServisi(rag, model, kayitci)))
        c.__enter__()
        c.model, c.kayitci = model, kayitci
        return c
    return _kur


def gonder(c, sohbet_id, icerik):
    r = c.post(f"/api/sohbetler/{sohbet_id}/mesaj", json={"icerik": icerik})
    assert r.status_code == 200, r.text
    assert r.headers["content-type"].startswith("text/event-stream")
    return [json.loads(s[6:]) for s in r.text.split("\n\n") if s.startswith("data: ")]


def test_selamlasmada_arama_yok(kur):
    c = kur()
    sid = c.post("/api/sohbetler").json()["id"]
    olaylar = gonder(c, sid, "merhaba")
    turler = [o["tur"] for o in olaylar]
    assert "kaynaklar" not in turler and "arama" not in turler
    assert turler[-1] == "bitti" and turler.count("parca") > 1
    assert c.model.akis_cagrilari[0][0] == {"role": "system", "content": SOHBET_ISTEMI}
    assert c.model.hizli_cagrilar == [True]                     # selamlaşmada akıl yürütme kapalı
    m = c.get(f"/api/sohbetler/{sid}").json()["mesajlar"]
    assert [x["rol"] for x in m] == ["user", "assistant"] and m[1]["kaynaklar"] == []


def test_ilk_soru_faz5_ile_birebir_ayni(kur, ornek, faz5_baglam):
    """Geçmişi olmayan ilk soruda modele giden mesajlar Faz 5'tekinin aynısı."""
    c = kur()
    sid = c.post("/api/sohbetler").json()["id"]
    olaylar = gonder(c, sid, ornek["soru"])
    arama = next(o for o in olaylar if o["tur"] == "arama")
    assert arama["sorgu"] == ornek["soru"]                      # yeniden yazılmış sorgu değil, kendi cümlesi
    kaynaklar = next(o for o in olaylar if o["tur"] == "kaynaklar")["kaynaklar"]
    assert [k["chunk_id"] for k in kaynaklar] == [k["chunk_id"] for k in faz5_baglam["E001"]]
    beklenen = [{"role": "system", "content": faz5_rag.SISTEM_ISTEMI},
                {"role": "user", "content": faz5_rag.kullanici_mesaji(ornek, faz5_baglam["E001"], faz5_rag.belge_adlari())}]
    assert c.model.akis_cagrilari[0] == beklenen
    assert c.model.hizli_cagrilar == [False]                    # mevzuat cevabı Faz 5 ayarlarıyla
    # sıra: durum → arama → kaynaklar → ... → parça → bitti (kaynaklar cevaptan önce gelir)
    turler = [o["tur"] for o in olaylar]
    assert turler.index("kaynaklar") < turler.index("parca") < turler.index("bitti")
    bitti = olaylar[-1]
    assert bitti["baslik"] == "Kredi kartı borcu" and 0 < bitti["baglam"]["oran"] < 1


def test_takip_sorusu_gecmisle_ve_yeniden_yazilmis_sorguyla(kur, ornek):
    c = kur()
    sid = c.post("/api/sohbetler").json()["id"]
    gonder(c, sid, ornek["soru"])
    olaylar = gonder(c, sid, "peki banka kartı da kapanır mı?")
    assert next(o for o in olaylar if o["tur"] == "arama")["sorgu"].startswith("YENİDEN YAZILMIŞ")
    ikinci = c.model.akis_cagrilari[1]
    assert [m["role"] for m in ikinci] == ["system", "user", "assistant", "user"]
    assert ikinci[1]["content"] == ornek["soru"]                # eski turun kaynak metni taşınmaz
    assert ikinci[-1]["content"].startswith("Mevzuat kaynakları:")
    # yönlendirmeye geçmiş gider
    assert len(c.model.yonlendirme_cagrilari[1]) == 3


def test_baglam_dolunca_sikistirma(kur, ornek, monkeypatch):
    monkeypatch.setattr(ayarlar, "BAGLAM_PENCERESI", 2_000)   # her cevap ~800 token
    monkeypatch.setattr(ayarlar, "KAYNAK_PAYI", 500)
    c = kur(cevap=("uzun cevap " * 400).strip())
    sid = c.post("/api/sohbetler").json()["id"]
    olaylar = []
    for _ in range(3):
        olaylar += gonder(c, sid, ornek["soru"])
    assert any(o["tur"] == "sikistirma" for o in olaylar)
    d = c.get(f"/api/sohbetler/{sid}").json()
    assert d["ozet"] and any(m["rol"] == "ozet" for m in d["mesajlar"])
    roller = [m["rol"] for m in d["mesajlar"]]
    assert roller[-3:] == ["ozet", "user", "assistant"]          # ayraç bu turun sorusundan önce
    son = c.model.akis_cagrilari[-1]
    assert son[1]["role"] == "system" and son[1]["content"].startswith("Önceki konuşmanın özeti")
    # özetlenen mesajlar modele tekrar gitmez; korunan son mesajlar gider
    assert sum(1 for m in son if m["role"] == "assistant") <= ayarlar.KORUNAN_SON_MESAJ // 2


def test_elle_sikistirma(kur, ornek):
    c = kur()
    sid = c.post("/api/sohbetler").json()["id"]
    assert c.post(f"/api/sohbetler/{sid}/sikistir").status_code == 409
    gonder(c, sid, ornek["soru"])
    gonder(c, sid, "peki banka kartı?")
    r = c.post(f"/api/sohbetler/{sid}/sikistir")
    assert r.status_code == 200 and r.json()["ozetlenen_mesaj"] == 2


def test_liste_adlandirma_silme_ve_geri_bildirim(kur, ornek):
    c = kur()
    a = c.post("/api/sohbetler").json()["id"]
    b = c.post("/api/sohbetler").json()["id"]
    olaylar = gonder(c, a, ornek["soru"])
    liste = c.get("/api/sohbetler").json()
    assert liste[0]["id"] == a and liste[0]["mesaj_sayisi"] == 2      # son güncellenen üstte
    assert c.patch(f"/api/sohbetler/{a}", json={"baslik": "Kart borcu"}).json()["baslik"] == "Kart borcu"
    sorgu_id = olaylar[-1]["sorgu_id"]
    assert c.post("/api/geri-bildirim", json={"sorgu_id": sorgu_id, "deger": 1}).status_code == 201
    assert c.get(f"/api/sohbetler/{a}").json()["mesajlar"][1]["geri_bildirim"] == 1
    assert c.delete(f"/api/sohbetler/{b}").status_code == 204
    assert c.get(f"/api/sohbetler/{b}").status_code == 404
    assert c.post("/api/sohbetler/yok/mesaj", json={"icerik": "x"}).status_code == 404


def test_model_hatasi_kullaniciya_sizmaz(kur, ornek):
    c = kur(bozuk=True)
    sid = c.post("/api/sohbetler").json()["id"]
    olaylar = gonder(c, sid, ornek["soru"])
    assert olaylar[-1]["tur"] == "hata" and "HTTP 500" not in olaylar[-1]["metin"]
    m = c.get(f"/api/sohbetler/{sid}").json()["mesajlar"]
    assert m[-1]["durum"] == "hata"
    assert c.kayitci.sayac()["hatali_sorgu"] == 1


def test_selamdan_sonra_ilk_soru_ham_sorguyla_ve_basligi_belirler(kur, ornek):
    c = kur()
    sid = c.post("/api/sohbetler").json()["id"]
    gonder(c, sid, "Merhaba!")
    assert c.model.yonlendirme_cagrilari == []                 # selamlaşmada yönlendirme çağrısı yok
    assert c.get(f"/api/sohbetler/{sid}").json()["baslik"] == "Yeni sohbet"
    olaylar = gonder(c, sid, ornek["soru"])
    assert next(o for o in olaylar if o["tur"] == "arama")["sorgu"] == ornek["soru"]   # henüz arama yoktu → ham sorgu
    assert olaylar[-1]["baslik"] == "Kredi kartı borcu"


def test_elle_verilen_baslik_korunur(kur, ornek):
    c = kur()
    sid = c.post("/api/sohbetler").json()["id"]
    c.patch(f"/api/sohbetler/{sid}", json={"baslik": "Benim başlığım"})
    gonder(c, sid, ornek["soru"])
    assert c.get(f"/api/sohbetler/{sid}").json()["baslik"] == "Benim başlığım"


@pytest.mark.parametrize("metin,beklenen", [
    ("merhaba", True), ("Merhaba!", True), ("selam hocam", True), ("Teşekkürler, sağ ol", True),
    ("İyi günler", True), ("tamam", True),
    ("merhaba, kredi kartı limitim neden düştü?", False), ("Teşekkürler ama faiz oranı ne?", False),
    ("Kredi kartı asgari ödemesi", False),
])
def test_kucuk_konusma(metin, beklenen):
    from uygulama.sohbet import kucuk_konusma
    assert kucuk_konusma(metin) is beklenen


def test_token_sayimi():
    assert baglam.token_say("Kredi kartı asgari ödemesini 3 ay ödemezsem ne olur?") > 5
    assert baglam.doluluk(16_000)["oran"] == round(16_000 / ayarlar.BAGLAM_PENCERESI, 4)

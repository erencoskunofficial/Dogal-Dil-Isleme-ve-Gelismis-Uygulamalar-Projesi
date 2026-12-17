"""Birim testleri: istem, kaynak kartları, kayıtlar ve API sözleşmesi.

Embedding modeli, Qdrant ve OpenAI kullanılmaz: arama Faz 5'in kayıtlı bağlamından,
model cevabı sahte bir fonksiyondan gelir.
"""
import sqlite3

import pytest
from fastapi.testclient import TestClient

import faz3_baseline as f3
import faz5_rag
from uygulama import ayarlar
from uygulama.api import uygulama_olustur
from uygulama.kayit import Kayitci
from uygulama.rag import ModelHatasi, RagServisi, mesajlar


class KayitliArayici:
    """Soruya Faz 5'te verilen ilk 5 fıkrayı döndürür."""

    def __init__(self, sorular, baglam):
        self.harita = {s["soru"]: baglam[s["soru_id"]] for s in sorular}
        self.koleksiyon, self.nokta_sayisi = "sahte", 1684

    def ara(self, soru, k):
        return self.harita.get(soru, next(iter(self.harita.values())))[:k]


def sahte_model(cevap="Cevap metni. Dayanak: [Kaynak 1]", kayit=None):
    def cagir(msj):
        if kayit is not None:
            kayit.append(msj)
        return {"model": "gpt-6.1-terra-sahte", "usage": {"prompt_tokens": 1200, "completion_tokens": 80},
                "choices": [{"finish_reason": "stop", "message": {"content": cevap}}]}
    return cagir


@pytest.fixture
def ornek(sorular):
    return next(s for s in sorular if s["soru_id"] == "E001")


@pytest.fixture
def kayitci(tmp_path):
    return Kayitci(tmp_path / "kayitlar.sqlite3")


@pytest.fixture
def istemci(sorular, faz5_baglam, kayitci):
    gidenler = []
    rag = RagServisi(KayitliArayici(sorular, faz5_baglam), sahte_model(kayit=gidenler))
    with TestClient(uygulama_olustur(rag, kayitci)) as c:
        c.gidenler, c.rag, c.kayitci = gidenler, rag, kayitci
        yield c


# --- Faz 5 ile aynılık ---------------------------------------------------------------

def test_secilen_model_ve_parametreler_faz5_ile_ayni():
    assert ayarlar.MODEL == "gpt-6.1-terra"
    assert ayarlar.K == faz5_rag.K == 5
    assert f3.MODELLER[ayarlar.MODEL]["parametreler"] == {"max_completion_tokens": 4000}


def test_mesajlar_faz5_istemiyle_ayni(ornek, faz5_baglam):
    kaynaklar = faz5_baglam["E001"]
    adlar = faz5_rag.belge_adlari()
    msj = mesajlar(ornek["soru"], kaynaklar, adlar)
    assert msj[0] == {"role": "system", "content": faz5_rag.SISTEM_ISTEMI}
    assert msj[1]["content"] == faz5_rag.kullanici_mesaji(ornek, kaynaklar, adlar)
    assert msj[1]["content"].startswith("Mevzuat kaynakları:\n\n[Kaynak 1] ")
    assert msj[1]["content"].endswith(f"Soru: {ornek['soru']}")
    assert msj[1]["content"].count("[Kaynak ") == 5


def test_kaynak_karti_alanlari(istemci, faz5_baglam):
    c = faz5_baglam["E001"][0]
    kart = istemci.rag.kaynak_karti(1, c)
    assert kart["sira"] == 1 and kart["chunk_id"] == c["chunk_id"]
    assert not kart["metin"].startswith("[Madde")          # chunk etiketi atılır
    assert kart["kaynak_url"].startswith("https://")       # belgeler.json'dan
    assert kart["belge_ad"] and kart["madde_no"] == c["madde_no"]


# --- API --------------------------------------------------------------------------------

def test_ana_sayfa_ve_statik(istemci):
    from uygulama.api import ARAYUZ
    r = istemci.get("/")
    beklenen = "Mevzuat Asistanı" if (ARAYUZ / "index.html").exists() else "Bankacılık Mevzuatı Soru-Cevap"
    assert r.status_code == 200 and beklenen in r.text
    assert "Bankacılık Mevzuatı Soru-Cevap" in istemci.get("/klasik").text      # eski arayüz
    assert istemci.get("/s/" + "a" * 32).status_code == 200                       # sohbet bağlantısı
    assert istemci.get("/statik/uygulama.js").status_code == 200
    assert istemci.get("/statik/stil.css").status_code == 200


def test_saglik(istemci):
    d = istemci.get("/api/saglik").json()
    assert d["durum"] == "hazir" and d["model"] == "gpt-6.1-terra"
    assert d["model_anahtari_var"] is True and d["chunk_sayisi"] == 1684


def test_belgeler_13(istemci):
    belgeler = istemci.get("/api/belgeler").json()
    assert len(belgeler) == 13
    assert all(b["kaynak_url"] for b in belgeler)


def test_sor_cevap_kaynak_ve_kayit(istemci, ornek, faz5_baglam):
    r = istemci.post("/api/sor", json={"soru": f"  {ornek['soru']}  "})
    assert r.status_code == 200, r.text
    d = r.json()
    assert d["soru"] == ornek["soru"]                     # baştaki/sondaki boşluk atılır
    assert d["cevap"].startswith("Cevap metni")
    assert [k["chunk_id"] for k in d["kaynaklar"]] == [c["chunk_id"] for c in faz5_baglam["E001"]]
    assert [k["sira"] for k in d["kaynaklar"]] == [1, 2, 3, 4, 5]
    # modele giden mesaj Faz 5'tekiyle aynı
    assert istemci.gidenler[-1][1]["content"].endswith(f"Soru: {ornek['soru']}")
    # kayıt
    satir = istemci.kayitci.sorgu_oku(d["sorgu_id"])
    assert satir["soru"] == ornek["soru"] and satir["hata"] is None
    assert satir["model_yanit"] == "gpt-6.1-terra-sahte"
    assert satir["girdi_token"] == 1200 and satir["cikti_token"] == 80
    assert faz5_baglam["E001"][0]["chunk_id"] in satir["kaynak_chunk_ids"]


@pytest.mark.parametrize("govde", [{}, {"soru": ""}, {"soru": "   "}, {"soru": "a" * 1001}, {"soru": 5}])
def test_gecersiz_soru_422(istemci, govde):
    assert istemci.post("/api/sor", json=govde).status_code == 422


def test_geri_bildirim(istemci, ornek):
    sorgu_id = istemci.post("/api/sor", json={"soru": ornek["soru"]}).json()["sorgu_id"]
    assert istemci.post("/api/geri-bildirim", json={"sorgu_id": sorgu_id, "deger": 1}).status_code == 201
    assert istemci.post("/api/geri-bildirim", json={"sorgu_id": sorgu_id, "deger": -1, "yorum": "eksik"}).status_code == 201
    assert istemci.post("/api/geri-bildirim", json={"sorgu_id": sorgu_id, "deger": 0}).status_code == 422
    assert istemci.post("/api/geri-bildirim", json={"sorgu_id": 99999, "deger": 1}).status_code == 404
    assert istemci.kayitci.sayac()["geri_bildirim"] == 2


def test_model_hatasi_502_ve_kayit(sorular, faz5_baglam, kayitci):
    def bozuk(msj):
        raise ModelHatasi("HTTP 503: servis yok")
    rag = RagServisi(KayitliArayici(sorular, faz5_baglam), bozuk)
    with TestClient(uygulama_olustur(rag, kayitci)) as c:
        r = c.post("/api/sor", json={"soru": "Herhangi bir soru"})
    assert r.status_code == 502
    assert "HTTP 503" not in r.text                       # iç hata kullanıcıya sızmaz
    assert kayitci.sayac() == {"sorgu": 1, "hatali_sorgu": 1, "geri_bildirim": 0, "sohbet": 0}


def test_anahtar_yoksa_503(sorular, faz5_baglam, kayitci):
    rag = RagServisi(KayitliArayici(sorular, faz5_baglam), None)
    with TestClient(uygulama_olustur(rag, kayitci)) as c:
        assert c.get("/api/saglik").json()["model_anahtari_var"] is False
        assert c.post("/api/sor", json={"soru": "Soru"}).status_code == 503


# --- Veritabanı -------------------------------------------------------------------------

def test_sema_ve_yabanci_anahtar(kayitci):
    with sqlite3.connect(kayitci.yol) as b:
        tablolar = {r[0] for r in b.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert {"sorgular", "geri_bildirim"} <= tablolar
    assert kayitci.geri_bildirim_yaz(12345, 1) is None
    Kayitci(kayitci.yol)                                   # şema ikinci kez kurulunca bozulmaz

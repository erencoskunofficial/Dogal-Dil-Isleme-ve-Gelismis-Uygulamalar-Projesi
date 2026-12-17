"""Giriş koruması: şifre tanımlıyken API oturum çerezi ister, kaba kuvvet denemeleri sınırlanır."""
import pytest
from fastapi.testclient import TestClient

from uygulama import giris as giris_mod
from uygulama.api import uygulama_olustur
from uygulama.giris import Giris
from uygulama.kayit import Kayitci
from uygulama.rag import RagServisi

from test_birim import KayitliArayici, sahte_model

SIFRE = "dogru-sifre-123"


@pytest.fixture
def istemci(sorular, faz5_baglam, tmp_path):
    rag = RagServisi(KayitliArayici(sorular, faz5_baglam), sahte_model())
    g = Giris("admin", SIFRE, "test-anahtari")
    with TestClient(uygulama_olustur(rag, Kayitci(tmp_path / "k.sqlite3"), giris=g)) as c:
        yield c


def test_girissiz_api_kapali_sayfa_ve_saglik_acik(istemci):
    assert istemci.get("/api/sohbetler").status_code == 401
    assert istemci.post("/api/sor", json={"soru": "x"}).status_code == 401
    assert istemci.post("/api/sohbetler").status_code == 401
    assert istemci.get("/openapi.json").status_code == 401
    assert istemci.get("/").status_code == 200                   # giriş ekranı React içinde
    assert istemci.get("/api/saglik").status_code == 200         # Docker sağlık kontrolü
    assert istemci.get("/api/oturum").json() == {"giris_gerekli": True, "girildi": False, "kullanici": "admin"}


def test_hatali_ve_dogru_giris(istemci):
    r = istemci.post("/api/giris", json={"kullanici": "admin", "sifre": "yanlis"})
    assert r.status_code == 401 and "mevzuat_oturum" not in r.cookies
    r = istemci.post("/api/giris", json={"kullanici": "admin", "sifre": SIFRE})
    assert r.status_code == 200
    cerez = r.headers["set-cookie"].lower()
    assert "httponly" in cerez and "samesite=lax" in cerez
    assert istemci.get("/api/oturum").json()["girildi"] is True
    assert istemci.get("/api/sohbetler").status_code == 200
    istemci.post("/api/cikis")
    assert istemci.get("/api/sohbetler").status_code == 401


def test_sahte_ve_suresi_dolmus_jeton(istemci, monkeypatch):
    g = istemci.app.state.giris
    jeton = g.jeton_uret()
    kullanici, bitis, imza = jeton.split("|")
    assert not g.jeton_gecerli(f"{kullanici}|{int(bitis) + 999}|{imza}")      # süre uzatılamaz
    assert not g.jeton_gecerli(f"baska|{bitis}|{imza}")
    assert not g.jeton_gecerli("bozuk")
    assert not Giris("admin", SIFRE, "baska-anahtar").jeton_gecerli(jeton)    # farklı gizli anahtar
    monkeypatch.setattr(giris_mod, "SURE_SN", -1)
    assert not g.jeton_gecerli(g.jeton_uret())


def test_kaba_kuvvet_siniri(istemci):
    for _ in range(giris_mod.DENEME_SINIRI):
        assert istemci.post("/api/giris", json={"kullanici": "admin", "sifre": "x"}).status_code == 401
    r = istemci.post("/api/giris", json={"kullanici": "admin", "sifre": SIFRE})
    assert r.status_code == 429                                  # doğru şifre de pencere bitene kadar reddedilir


def test_kisa_sifre_reddedilir(sorular, faz5_baglam, tmp_path):
    rag = RagServisi(KayitliArayici(sorular, faz5_baglam), sahte_model())
    with pytest.raises(SystemExit):
        uygulama_olustur(rag, Kayitci(tmp_path / "k.sqlite3"), giris=Giris("admin", "kisa"))


def test_sifre_yoksa_giris_kapali(sorular, faz5_baglam, tmp_path):
    rag = RagServisi(KayitliArayici(sorular, faz5_baglam), sahte_model())
    with TestClient(uygulama_olustur(rag, Kayitci(tmp_path / "k.sqlite3"))) as c:
        assert c.get("/api/sohbetler").status_code == 200
        assert c.get("/api/oturum").json()["giris_gerekli"] is False

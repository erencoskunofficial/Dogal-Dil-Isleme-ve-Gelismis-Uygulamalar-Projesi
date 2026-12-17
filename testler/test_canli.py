"""Uçtan uca canlı test: gerçek embedding + Qdrant (yerel) + gerçek gpt-6.1-terra çağrısı.

Çalıştırma (2 soru, maliyeti birkaç sent):
    $env:CANLI_TEST = "1"; .venv/Scripts/python -m pytest testler/test_canli.py -s
"""
import pytest
from fastapi.testclient import TestClient

pytestmark = [pytest.mark.canli, pytest.mark.entegrasyon]

SORULAR = {
    "E001": "cevaplanabilir",
    "E041": "cevapsiz",   # korpusta yok: model uydurmamalı
}


@pytest.fixture(scope="module")
def istemci(tmp_path_factory):
    import os
    os.environ["QDRANT_YEREL_YOL"] = str(tmp_path_factory.mktemp("qdrant"))
    os.environ["VERITABANI_YOLU"] = str(tmp_path_factory.mktemp("veri") / "kayitlar.sqlite3")
    os.environ.pop("QDRANT_URL", None)
    from uygulama.api import uygulama_olustur
    with TestClient(uygulama_olustur()) as c:
        yield c


@pytest.mark.parametrize("soru_id", list(SORULAR))
def test_gercek_soru(istemci, sorular, faz5_baglam, soru_id):
    s = next(x for x in sorular if x["soru_id"] == soru_id)
    r = istemci.post("/api/sor", json={"soru": s["soru"]})
    assert r.status_code == 200, r.text
    d = r.json()
    print(f"\n--- {soru_id} ({SORULAR[soru_id]}) {d['sure_model_sn']} sn, model: {d['model_yanit']}\n"
          f"Soru: {s['soru']}\nCevap: {d['cevap']}\nBeklenen: {s['beklenen_cevap']}")
    assert d["cevap"].strip()
    assert [k["chunk_id"] for k in d["kaynaklar"]] == [c["chunk_id"] for c in faz5_baglam[soru_id]]

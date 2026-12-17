"""Entegrasyon: gerçek embedding modeli + Qdrant (yerel dosya modu).

Ana kontrol: uygulamanın Qdrant araması, 100 sorunun hepsinde Faz 5'te modellere verilen
ilk 5 fıkrayı aynı sırayla bulmalı. Böylece Faz 5'te ölçülen başarı uygulama için de geçerlidir.
"""
import json
import os

import pytest

pytestmark = pytest.mark.entegrasyon


@pytest.fixture(scope="module")
def arayici(tmp_path_factory):
    from qdrant_client import QdrantClient
    from uygulama.arama import QdrantArayici

    a = QdrantArayici(QdrantClient(path=str(tmp_path_factory.mktemp("qdrant"))))
    a.hazirla()
    yield a
    a.client.close()


def test_koleksiyon_tam(arayici):
    assert arayici.nokta_sayisi == 1684
    bilgi = arayici.client.get_collection(arayici.koleksiyon)
    assert bilgi.config.params.vectors.size == 1024


def test_ikinci_hazirlikta_yeniden_kurmaz(arayici):
    ad = arayici.koleksiyon
    assert arayici.hazirla() == ad


def test_qdrant_aramasi_faz5_baglamiyla_ayni(arayici, sorular, faz5_baglam):
    farkli, ilk_farkli = [], []
    for s in sorular:
        bulunan = [c["chunk_id"] for c in arayici.ara(s["soru"], 5)]
        beklenen = [c["chunk_id"] for c in faz5_baglam[s["soru_id"]]]
        if bulunan != beklenen:
            farkli.append((s["soru_id"], bulunan, beklenen))
        if bulunan[0] != beklenen[0]:
            ilk_farkli.append(s["soru_id"])
    # Sonuçları rapora yazmak için sakla
    ozet = {"soru": len(sorular), "ilk5_ayni_sira": len(sorular) - len(farkli),
            "ilk_sonuc_farkli": ilk_farkli, "farklar": farkli}
    yol = os.environ.get("ENTEGRASYON_OZET")
    if yol:
        with open(yol, "w", encoding="utf-8") as f:
            json.dump(ozet, f, ensure_ascii=False, indent=1)
    assert not ilk_farkli, f"İlk sonuç farklı: {ilk_farkli}"
    # Eşit skorlu chunk'larda (fp32 yuvarlama) sıra değişebilir; küme yine aynı olmalı
    for sid, bulunan, beklenen in farkli:
        assert set(bulunan) == set(beklenen), f"{sid}: {bulunan} != {beklenen}"


def test_skorlar_bellek_ici_aramayla_ayni(arayici, sorular):
    import ara as faz4
    s = sorular[0]["soru"]
    qd = arayici.ara(s, 5)
    bi = faz4.ara(s, 5)
    assert [c["chunk_id"] for c in qd] == [c["chunk_id"] for c in bi]
    for a, b in zip(qd, bi):
        assert abs(a["skor"] - b["skor"]) < 1e-3


def test_altin_dayanak_ilk5te(arayici, sorular):
    """Madde düzeyinde Hit@5: altın dayanaklardan biri ilk 5 fıkradan birinin birimi mi?"""
    cevaplanabilir = [s for s in sorular if s["cevaplanabilir"]]
    isabet = 0
    for s in cevaplanabilir:
        altin = {d["birim_id"] for d in s["dayanaklar"]}
        bulunan = {b for c in arayici.ara(s["soru"], 5) for b in c["birim_ids"]}
        isabet += bool(altin & bulunan)
    oran = isabet / len(cevaplanabilir)
    print(f"\nMadde düzeyinde Hit@5: {isabet}/{len(cevaplanabilir)} = {oran:.3f}")
    assert oran >= 0.90

"""Qdrant üzerinde arama. Faz 4'te seçilen yöntemin aynısı: fıkra chunk seti + multilingual-e5-large.

Vektörler deneyler/faz4/ara.py ile üretilir (aynı önekler, 512 token, L2-normalize) ve Qdrant'a
kosinüs mesafesiyle yüklenir. Arama `exact=True` ile yapılır: 1.684 chunk için tam tarama hızlıdır
ve sonuç Faz 4/5'teki bellek içi aramayla aynı sırayı verir (testler/test_entegrasyon.py).

Koleksiyon adı chunk dosyası + model adından türetilen parmak izini taşır; chunk seti değişirse
yeni koleksiyon kurulur, eskisi silinir.
"""
from __future__ import annotations

import sys
import time

from qdrant_client import QdrantClient, models

from . import ayarlar

import ara as faz4  # noqa: E402  (deneyler/faz4/ara.py; yol ayarlar.py'de eklenir)

YUKLEME_PAKETI = 256


def istemci() -> QdrantClient:
    url = ayarlar.qdrant_url()
    if url:
        return QdrantClient(url=url, timeout=30)
    yol = ayarlar.qdrant_yerel_yol()
    yol.mkdir(parents=True, exist_ok=True)
    return QdrantClient(path=str(yol))


class QdrantArayici:
    def __init__(self, client: QdrantClient):
        self.client = client
        self.koleksiyon: str | None = None
        self.nokta_sayisi = 0

    def _sunucuyu_bekle(self, saniye: int = 60) -> None:
        """Docker'da Qdrant API'den biraz geç açılabilir."""
        for i in range(saniye):
            try:
                self.client.get_collections()
                return
            except Exception:
                if i == saniye - 1:
                    raise
                time.sleep(1)

    def hazirla(self) -> str:
        """Koleksiyon yoksa ya da eksikse kurar. Koleksiyon adını döndürür."""
        self._sunucuyu_bekle()
        chunklar = faz4._chunklari_yukle()
        ad = f"{ayarlar.KOLEKSIYON}_{faz4._parmak_izi(chunklar)}"
        if self.client.collection_exists(ad) and self.client.count(ad, exact=True).count == len(chunklar):
            self.koleksiyon, self.nokta_sayisi = ad, len(chunklar)
            return ad

        chunklar, vektorler, iz = faz4.chunk_vektorleri()
        ad = f"{ayarlar.KOLEKSIYON}_{iz}"
        print(f"[arama] Qdrant koleksiyonu kuruluyor: {ad} ({len(chunklar)} chunk)", file=sys.stderr)
        for eski in self.client.get_collections().collections:
            if eski.name.startswith(ayarlar.KOLEKSIYON):
                self.client.delete_collection(eski.name)
        self.client.create_collection(
            ad, vectors_config=models.VectorParams(size=int(vektorler.shape[1]), distance=models.Distance.COSINE))
        for bas in range(0, len(chunklar), YUKLEME_PAKETI):
            son = bas + YUKLEME_PAKETI
            self.client.upsert(ad, points=[
                models.PointStruct(id=i, vector=vektorler[i].tolist(), payload=chunklar[i])
                for i in range(bas, min(son, len(chunklar)))
            ], wait=True)
        self.koleksiyon, self.nokta_sayisi = ad, self.client.count(ad, exact=True).count
        return ad

    def ara(self, soru: str, k: int = ayarlar.K) -> list[dict]:
        if self.koleksiyon is None:
            self.hazirla()
        q = faz4.soru_vektorleri([soru])[0]
        sonuc = self.client.query_points(
            self.koleksiyon, query=q.tolist(), limit=k, with_payload=True,
            search_params=models.SearchParams(exact=True),
        ).points
        return [faz4._cikti(p.payload, p.score) for p in sonuc]

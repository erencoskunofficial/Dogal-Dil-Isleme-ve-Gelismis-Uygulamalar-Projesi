"""Uygulama ayarları. Ortam değişkeni önce gelir, yoksa proje kökündeki .env dosyasına bakılır.

Faz 5'te ölçülen hattın parçaları (istem, kaynak biçimi, model ayarları, arama) buradan
değil, deney betiklerinden içe aktarılır; böylece uygulama ölçülen hattın aynısı kalır.
"""
from __future__ import annotations

import os
import sys
from functools import lru_cache
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
for _yol in (KOK / "deneyler", KOK / "deneyler" / "faz4"):
    if str(_yol) not in sys.path:
        sys.path.insert(0, str(_yol))

import faz3_baseline as f3  # noqa: E402  (MODELLER, env_oku)

MODEL = "gpt-6.1-terra"          # Faz 5 seçim kuralıyla seçildi (deneyler/faz5_secim_kurali.md)
K = 5                             # Faz 5'te modele verilen fıkra sayısı
KOLEKSIYON = "mevzuat_fikra_e5large"
SORU_MAKS_KARAKTER = 1000

# Sohbet bağlamı (sohbet.py, baglam.py). Pencere modelin teknik sınırı değil, bir sohbetin modele
# taşıyacağı bütçedir: maliyeti ve gecikmeyi sınırlar. Doluluk eşiği aşılınca eski mesajlar özetlenir.
BAGLAM_PENCERESI = 32_000         # token
SIKISTIRMA_ESIGI = 0.75           # pencerenin bu oranı dolunca otomatik sıkıştırma
KAYNAK_PAYI = 3_000               # o turda eklenecek 5 fıkra için ayrılan tahmini token
KORUNAN_SON_MESAJ = 4             # sıkıştırmada özetlenmeyen son mesaj sayısı (2 tur)
YONLENDIRME_GECMIS = 6            # yönlendirme çağrısına giden son mesaj sayısı


@lru_cache(maxsize=1)
def _env_dosyasi() -> dict:
    return f3.env_oku()


def ayar(ad: str, varsayilan: str | None = None) -> str | None:
    deger = os.environ.get(ad)
    if deger:
        return deger
    return _env_dosyasi().get(ad) or varsayilan


def openai_anahtari() -> str | None:
    return ayar("OPENAI_API_KEY")


def qdrant_url() -> str | None:
    """Docker'da http://qdrant:6333. Boşsa yerel dosya modunda çalışılır (geliştirme ve testler)."""
    return ayar("QDRANT_URL")


def qdrant_yerel_yol() -> Path:
    return Path(ayar("QDRANT_YEREL_YOL", str(KOK / "veri" / "qdrant_yerel")))


def veritabani_yolu() -> Path:
    return Path(ayar("VERITABANI_YOLU", str(KOK / "veri" / "kayitlar.sqlite3")))

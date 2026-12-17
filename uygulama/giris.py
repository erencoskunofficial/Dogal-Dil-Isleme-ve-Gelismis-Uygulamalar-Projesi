"""Tek kullanıcılı giriş (admin). Kullanıcı adı ve şifre `.env` dosyasından okunur:

    GIRIS_KULLANICI=admin
    GIRIS_SIFRE=...              # en az 8 karakter
    GIRIS_GIZLI_ANAHTAR=...      # isteğe bağlı; yoksa her açılışta rastgele (oturumlar yeniden başlatmada düşer)

GIRIS_SIFRE tanımlı değilse giriş kapalıdır (yerel geliştirme ve testler). Tanımlıysa /api/giris ve
/api/saglik dışındaki bütün /api uç noktaları geçerli oturum çerezi ister; yoksa 401 döner.

Oturum çerezi: "kullanici|bitis|imza" (HMAC-SHA256), HttpOnly, SameSite=Lax; HTTPS üzerinden
(ör. Cloudflare Tunnel) gelindiğinde Secure. Şifre denemeleri IP başına sınırlanır.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import threading
import time
from collections import defaultdict, deque

from . import ayarlar

CEREZ = "mevzuat_oturum"
SURE_SN = 7 * 24 * 3600
DENEME_SINIRI = 5            # pencere içinde izin verilen hatalı deneme
DENEME_PENCERESI_SN = 300
ACIK_YOLLAR = {"/api/giris", "/api/cikis", "/api/oturum", "/api/saglik"}


class Giris:
    def __init__(self, kullanici: str | None, sifre: str | None, gizli: str | None = None):
        self.kullanici = (kullanici or "admin").strip()
        self.sifre = sifre or None
        self.anahtar = (gizli or secrets.token_hex(32)).encode()
        self._denemeler: dict[str, deque] = defaultdict(deque)
        self._kilit = threading.Lock()

    @classmethod
    def ayarlardan(cls) -> "Giris":
        return cls(ayarlar.ayar("GIRIS_KULLANICI"), ayarlar.ayar("GIRIS_SIFRE"), ayarlar.ayar("GIRIS_GIZLI_ANAHTAR"))

    @property
    def acik(self) -> bool:
        """Giriş zorunlu mu?"""
        return self.sifre is not None

    def _imza(self, govde: str) -> str:
        return base64.urlsafe_b64encode(hmac.new(self.anahtar, govde.encode(), hashlib.sha256).digest()).decode().rstrip("=")

    def dogrula(self, kullanici: str, sifre: str) -> bool:
        k = hmac.compare_digest(kullanici.strip().encode(), self.kullanici.encode())
        s = hmac.compare_digest(sifre.encode(), (self.sifre or "").encode())
        return bool(self.sifre) and k and s

    def jeton_uret(self) -> str:
        govde = f"{self.kullanici}|{int(time.time()) + SURE_SN}"
        return f"{govde}|{self._imza(govde)}"

    def jeton_gecerli(self, jeton: str | None) -> bool:
        if not self.acik:
            return True
        if not jeton or jeton.count("|") != 2:
            return False
        kullanici, bitis, imza = jeton.split("|")
        if not hmac.compare_digest(imza, self._imza(f"{kullanici}|{bitis}")):
            return False
        return kullanici == self.kullanici and bitis.isdigit() and int(bitis) > time.time()

    # --- kaba kuvvet koruması ------------------------------------------------------------

    def engelli_mi(self, ip: str) -> bool:
        with self._kilit:
            q = self._denemeler[ip]
            while q and q[0] < time.time() - DENEME_PENCERESI_SN:
                q.popleft()
            return len(q) >= DENEME_SINIRI

    def hatali_deneme(self, ip: str) -> None:
        with self._kilit:
            self._denemeler[ip].append(time.time())

    def basarili(self, ip: str) -> None:
        with self._kilit:
            self._denemeler.pop(ip, None)


def istemci_ip(request) -> str:
    """Tünel/vekil arkasında gerçek istemci adresi (Cloudflare: CF-Connecting-IP)."""
    for baslik in ("cf-connecting-ip", "x-forwarded-for"):
        deger = request.headers.get(baslik)
        if deger:
            return deger.split(",")[0].strip()
    return request.client.host if request.client else "?"


def https_mi(request) -> bool:
    return request.url.scheme == "https" or request.headers.get("x-forwarded-proto") == "https"

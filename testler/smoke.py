"""Smoke testi: çalışan uygulamaya (Docker ya da yerel uvicorn) dışarıdan istek atar.

    py -X utf8 -I testler/smoke.py                       # http://127.0.0.1:8000
    py -X utf8 -I testler/smoke.py --url http://... --soru-yok   # OpenAI çağrısı yapmadan
    $env:GIRIS_SIFRE = "..."; py -X utf8 -I testler/smoke.py      # giriş açıksa (kullanıcı: --kullanici, varsayılan admin)

Yalnızca standart kütüphane kullanır. Bir kontrol başarısız olursa çıkış kodu 1'dir.
"""
import argparse
import http.cookiejar
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

# Oturum çerezi bütün isteklerde taşınır (giriş açıksa)
_ACICI = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
SORU = "Kredi kartı asgari ödeme tutarı süresinde ödenmezse ne olur?"


def istek(url, yol, govde=None, zaman_asimi=180, method=None):
    veri = json.dumps(govde).encode("utf-8") if govde is not None else None
    req = urllib.request.Request(url + yol, data=veri, headers={"Content-Type": "application/json"}, method=method)
    try:
        with _ACICI.open(req, timeout=zaman_asimi) as r:
            return r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def sohbet_akisi(url, sid, mesaj, t0):
    """SSE olaylarını okur; (olaylar, ilk metin parçasına kadar geçen sn) döndürür."""
    req = urllib.request.Request(f"{url}/api/sohbetler/{sid}/mesaj", data=json.dumps({"icerik": mesaj}).encode(),
                                 headers={"Content-Type": "application/json"})
    olaylar, ilk = [], None
    with _ACICI.open(req, timeout=240) as r:
        for satir in r:
            satir = satir.decode("utf-8").strip()
            if satir.startswith("data: "):
                o = json.loads(satir[6:])
                if o["tur"] == "parca" and ilk is None:
                    ilk = time.time() - t0
                olaylar.append(o)
    return olaylar, ilk or 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:8000")
    ap.add_argument("--soru-yok", action="store_true", help="/api/sor ile gerçek model çağrısı yapma")
    ap.add_argument("--kullanici", default=os.environ.get("GIRIS_KULLANICI", "admin"))
    a = ap.parse_args()

    sonuclar = []

    def kontrol(ad, kosul, ayrinti=""):
        sonuclar.append(bool(kosul))
        print(f"[{'TAMAM' if kosul else 'HATA '}] {ad}" + (f" — {ayrinti}" if ayrinti else ""), flush=True)

    kod, govde = istek(a.url, "/api/oturum")
    oturum = json.loads(govde) if kod == 200 else {}
    if oturum.get("giris_gerekli"):
        kod, _ = istek(a.url, "/api/sohbetler")
        kontrol("Girişsiz API isteği → 401", kod == 401)
        kod, _ = istek(a.url, "/api/giris", {"kullanici": a.kullanici, "sifre": "kesinlikle-yanlis"})
        kontrol("Yanlış şifre → 401", kod == 401)
        sifre = os.environ.get("GIRIS_SIFRE")
        kod, _ = istek(a.url, "/api/giris", {"kullanici": a.kullanici, "sifre": sifre or ""})
        kontrol("Giriş (GIRIS_SIFRE ortam değişkeninden)", kod == 200,
                "" if sifre else "GIRIS_SIFRE ortam değişkeni verilmedi")
        if kod != 200:
            print("Giriş yapılamadı; diğer kontroller atlandı."); sys.exit(1)

    kod, govde = istek(a.url, "/api/saglik")
    saglik = json.loads(govde) if kod == 200 else {}
    kontrol("GET /api/saglik", kod == 200 and saglik.get("durum") == "hazir",
            f"{saglik.get('koleksiyon')} · {saglik.get('chunk_sayisi')} chunk · anahtar: {saglik.get('model_anahtari_var')}")
    kontrol("Qdrant koleksiyonu 1.684 chunk", saglik.get("chunk_sayisi") == 1684)

    kod, govde = istek(a.url, "/")
    kontrol("GET / (React arayüzü)", kod == 200 and "Mevzuat Asistanı" in govde and "/assets/" in govde)
    js = re.search(r'src="(/assets/[^"]+\.js)"', govde)
    kod, _ = istek(a.url, js.group(1)) if js else (0, "")
    kontrol("GET /assets/*.js", kod == 200)
    kod, govde = istek(a.url, "/klasik")
    kontrol("GET /klasik (eski arayüz)", kod == 200 and "Bankacılık Mevzuatı Soru-Cevap" in govde)

    kod, govde = istek(a.url, "/api/belgeler")
    kontrol("GET /api/belgeler (13 belge)", kod == 200 and len(json.loads(govde)) == 13)

    kod, _ = istek(a.url, "/api/sor", {"soru": ""})
    kontrol("POST /api/sor boş soru → 422", kod == 422)

    if not a.soru_yok:
        t0 = time.time()
        kod, govde = istek(a.url, "/api/sor", {"soru": SORU})
        d = json.loads(govde) if kod == 200 else {}
        kontrol("POST /api/sor gerçek soru", kod == 200 and d.get("cevap") and len(d.get("kaynaklar", [])) == 5,
                f"{time.time() - t0:.1f} sn · {d.get('model_yanit')} · ilk kaynak: "
                f"{(d.get('kaynaklar') or [{}])[0].get('chunk_id')}" if kod == 200 else govde[:300])
        if d:
            print("\nCevap:\n" + d["cevap"] + "\n")
            kod, _ = istek(a.url, "/api/geri-bildirim", {"sorgu_id": d["sorgu_id"], "deger": 1})
            kontrol("POST /api/geri-bildirim", kod == 201)

        # Sohbet: selamlaşma (arama yok) → mevzuat sorusu (arama + akış) → takip sorusu (geçmiş)
        kod, govde = istek(a.url, "/api/sohbetler", {})
        sid = json.loads(govde)["id"] if kod == 201 else None
        kontrol("POST /api/sohbetler", bool(sid))
        if sid:
            for ad, mesaj, arama_beklenir in [("selamlaşma", "merhaba", False), ("mevzuat sorusu", SORU, True),
                                              ("takip sorusu", "peki banka kartım da kapanır mı?", True)]:
                t0 = time.time()
                olaylar, ilk_parca = sohbet_akisi(a.url, sid, mesaj, t0)
                turler = [o["tur"] for o in olaylar]
                arama = next((o["sorgu"] for o in olaylar if o["tur"] == "arama"), None)
                kontrol(f"Sohbet akışı: {ad}",
                        turler[-1:] == ["bitti"] and turler.count("parca") > 1 and ("kaynaklar" in turler) == arama_beklenir,
                        f"ilk kelime {ilk_parca:.1f} sn · toplam {time.time() - t0:.1f} sn · {turler.count('parca')} parça"
                        + (f" · sorgu: {arama}" if arama else "") + f" · bağlam %{olaylar[-1].get('baglam', {}).get('oran', 0) * 100:.0f}")
            kod, govde = istek(a.url, f"/api/sohbetler/{sid}")
            d = json.loads(govde) if kod == 200 else {}
            kontrol("GET /api/sohbetler/{id} (6 mesaj kayıtlı)", len(d.get("mesajlar", [])) == 6)
            kod, _ = istek(a.url, f"/api/sohbetler/{sid}", method="DELETE")
            kontrol("DELETE /api/sohbetler/{id}", kod == 204)

    print(f"\n{sum(sonuclar)}/{len(sonuclar)} kontrol geçti.")
    sys.exit(0 if all(sonuclar) else 1)


if __name__ == "__main__":
    main()

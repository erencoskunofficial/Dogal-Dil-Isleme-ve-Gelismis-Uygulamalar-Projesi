"""Smoke testi: çalışan uygulamaya (Docker ya da yerel uvicorn) dışarıdan istek atar.

    py -X utf8 -I testler/smoke.py                       # http://127.0.0.1:8000
    py -X utf8 -I testler/smoke.py --url http://... --soru-yok   # OpenAI çağrısı yapmadan

Yalnızca standart kütüphane kullanır. Bir kontrol başarısız olursa çıkış kodu 1'dir.
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.request

SORU = "Kredi kartı asgari ödeme tutarı süresinde ödenmezse ne olur?"


def istek(url, yol, govde=None, zaman_asimi=180):
    veri = json.dumps(govde).encode("utf-8") if govde is not None else None
    req = urllib.request.Request(url + yol, data=veri, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=zaman_asimi) as r:
            return r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:8000")
    ap.add_argument("--soru-yok", action="store_true", help="/api/sor ile gerçek model çağrısı yapma")
    a = ap.parse_args()

    sonuclar = []

    def kontrol(ad, kosul, ayrinti=""):
        sonuclar.append(bool(kosul))
        print(f"[{'TAMAM' if kosul else 'HATA '}] {ad}" + (f" — {ayrinti}" if ayrinti else ""), flush=True)

    kod, govde = istek(a.url, "/api/saglik")
    saglik = json.loads(govde) if kod == 200 else {}
    kontrol("GET /api/saglik", kod == 200 and saglik.get("durum") == "hazir",
            f"{saglik.get('koleksiyon')} · {saglik.get('chunk_sayisi')} chunk · anahtar: {saglik.get('model_anahtari_var')}")
    kontrol("Qdrant koleksiyonu 1.684 chunk", saglik.get("chunk_sayisi") == 1684)

    kod, govde = istek(a.url, "/")
    kontrol("GET / (arayüz)", kod == 200 and "Bankacılık Mevzuatı Soru-Cevap" in govde)
    kod, _ = istek(a.url, "/statik/uygulama.js")
    kontrol("GET /statik/uygulama.js", kod == 200)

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

    print(f"\n{sum(sonuclar)}/{len(sonuclar)} kontrol geçti.")
    sys.exit(0 if all(sonuclar) else 1)


if __name__ == "__main__":
    main()

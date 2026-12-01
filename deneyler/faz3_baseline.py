"""Faz 3: RAG'sız baseline. Modeller belge verilmeden 100 soruyu cevaplar.

Kullanım (proje kökünden):
    py -X utf8 -I deneyler/faz3_baseline.py --model gpt-6.1-terra --limit 3
    py -X utf8 -I deneyler/faz3_baseline.py --model hepsi

Çıktı: deneyler/sonuclar/faz3/<model>.jsonl (her satır bir soru).
Kaldığı yerden devam eder: dosyada hatasız cevabı olan soru tekrar sorulmaz.
Yalnızca surumler/v1.0 okunur. API anahtarları proje kökündeki .env dosyasından gelir.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import pathlib
import threading
import time
import urllib.error
import urllib.request

KOK = pathlib.Path(__file__).resolve().parent.parent
TESTSETI = KOK / "surumler" / "v1.0" / "testseti"
CIKTI = KOK / "deneyler" / "sonuclar" / "faz3"

SISTEM_ISTEMI = (
    "Türk bankacılık mevzuatı uzmanısın. Soruyu yalnızca bildiğin mevzuata dayanarak Türkçe cevapla. "
    "Emin değilsen veya mevzuatta bu konuda bir hüküm bilmiyorsan 'bilmiyorum' de; tahmin yürütme. "
    "Cevabının sonunda dayandığın mevzuatı kanun/yönetmelik adı ve madde numarasıyla belirt. "
    "Sorudaki bir varsayım yanlışsa bunu açıkça düzelt."
)
MAKS_CIKTI = 4000

MODELLER = {
    "gpt-6.1-terra": {
        "url": "https://api.openai.com/v1/chat/completions",
        "model": "gpt-6.1-terra",
        "anahtar": "OPENAI_API_KEY",
        # temperature yalnızca varsayılan (1) kabul ediliyor; reasoning modeli
        "parametreler": {"max_completion_tokens": MAKS_CIKTI},
    },
    "deepseek-flash": {
        "url": "https://api.deepseek.com/chat/completions",
        "model": "deepseek-flash",
        "anahtar": "DEEPSEEK_API_KEY",
        # düşünme modu açık, pilotta 2.500-4.000 düşünce tokenı harcadı; sınır yüksek tutuldu
        "parametreler": {"max_tokens": 16000, "temperature": 0},
    },
    "gemma4": {
        "url": "http://192.168.0.239:5521/v1/chat/completions",
        "model": "gemma4",  # /models/gemma-4-26b-a4b-awq (vLLM)
        "anahtar": None,
        "parametreler": {"max_tokens": MAKS_CIKTI, "temperature": 0},
    },
}


def env_oku():
    env = {}
    yol = KOK / ".env"
    if yol.exists():
        for satir in yol.read_text(encoding="utf-8-sig").splitlines():
            satir = satir.strip()
            if satir and not satir.startswith("#") and "=" in satir:
                k, v = satir.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def sorulari_oku():
    sorular = []
    for dosya in sorted(TESTSETI.glob("*_sorular.jsonl")):
        for satir in dosya.read_text(encoding="utf-8").splitlines():
            if satir.strip():
                sorular.append(json.loads(satir))
    return sorular


def istek(url, govde, anahtar, zaman_asimi=300):
    basliklar = {"Content-Type": "application/json"}
    if anahtar:
        basliklar["Authorization"] = f"Bearer {anahtar}"
    req = urllib.request.Request(url, data=json.dumps(govde).encode("utf-8"), headers=basliklar)
    with urllib.request.urlopen(req, timeout=zaman_asimi) as r:
        return json.load(r)


def sor(ayar, anahtar, soru, parametreler):
    govde = {
        "model": ayar["model"],
        "messages": [
            {"role": "system", "content": SISTEM_ISTEMI},
            {"role": "user", "content": soru["soru"]},
        ],
        **parametreler,
    }
    son_hata = None
    for deneme in range(4):
        try:
            t0 = time.time()
            yanit = istek(ayar["url"], govde, anahtar)
            return yanit, time.time() - t0
        except urllib.error.HTTPError as e:
            metin = e.read().decode("utf-8", "replace")[:800]
            if e.code == 400:
                raise RuntimeError(f"HTTP 400: {metin}")
            son_hata = f"HTTP {e.code}: {metin}"
        except Exception as e:  # ağ hatası, zaman aşımı
            son_hata = f"{type(e).__name__}: {e}"
        time.sleep(5 * (deneme + 1))
    raise RuntimeError(son_hata)


def calistir(ad, limit, paralel):
    ayar = MODELLER[ad]
    env = env_oku()
    anahtar = env.get(ayar["anahtar"]) if ayar["anahtar"] else None
    if ayar["anahtar"] and not anahtar:
        raise SystemExit(f"{ayar['anahtar']} .env dosyasında yok")

    CIKTI.mkdir(parents=True, exist_ok=True)
    cikti = CIKTI / f"{ad}.jsonl"
    tamam = set()
    if cikti.exists():
        for satir in cikti.read_text(encoding="utf-8").splitlines():
            if satir.strip():
                k = json.loads(satir)
                if not k.get("hata"):
                    tamam.add(k["soru_id"])
        # hatalı satırları at, yeniden sorulacak
        temiz = [s for s in cikti.read_text(encoding="utf-8").splitlines()
                 if s.strip() and not json.loads(s).get("hata")]
        cikti.write_text("".join(s + "\n" for s in temiz), encoding="utf-8")

    sorular = [s for s in sorulari_oku() if s["soru_id"] not in tamam]
    if limit:
        sorular = sorular[:limit]
    print(f"[{ad}] sorulacak: {len(sorular)} (önceden tamam: {len(tamam)})")

    parametreler = dict(ayar["parametreler"])
    # Bazı modeller temperature=0'ı kabul etmez: ilk soruda dene, reddederse kaldır.
    kilit = threading.Lock()

    def tek(soru):
        nonlocal parametreler
        try:
            try:
                yanit, sure = sor(ayar, anahtar, soru, parametreler)
            except RuntimeError as e:
                if "temperature" in str(e) and "temperature" in parametreler:
                    with kilit:
                        parametreler.pop("temperature", None)
                    print(f"[{ad}] temperature desteklenmiyor, varsayılanla devam")
                    yanit, sure = sor(ayar, anahtar, soru, parametreler)
                else:
                    raise
            secim = yanit["choices"][0]
            mesaj = secim.get("message", {})
            kayit = {
                "soru_id": soru["soru_id"],
                "model_adi": ad,
                "model_yanit": yanit.get("model"),
                "system_fingerprint": yanit.get("system_fingerprint"),
                "cevap": mesaj.get("content") or "",
                "dusunce": mesaj.get("reasoning_content") or mesaj.get("reasoning"),
                "finish_reason": secim.get("finish_reason"),
                "usage": yanit.get("usage"),
                "sure_sn": round(sure, 2),
                "parametreler": dict(parametreler),
                "tarih": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            }
        except Exception as e:
            kayit = {"soru_id": soru["soru_id"], "model_adi": ad, "hata": str(e)[:800],
                     "tarih": dt.datetime.now().astimezone().isoformat(timespec="seconds")}
        with kilit:
            with cikti.open("a", encoding="utf-8") as f:
                f.write(json.dumps(kayit, ensure_ascii=False) + "\n")
        durum = "HATA " + kayit["hata"][:120] if kayit.get("hata") else f"{kayit['sure_sn']} sn"
        print(f"[{ad}] {soru['soru_id']}: {durum}", flush=True)
        return kayit

    with cf.ThreadPoolExecutor(paralel) as ex:
        sonuclar = list(ex.map(tek, sorular))
    hatali = sum(1 for k in sonuclar if k.get("hata"))
    print(f"[{ad}] bitti: {len(sonuclar) - hatali} başarılı, {hatali} hatalı → {cikti}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, choices=[*MODELLER, "hepsi"])
    ap.add_argument("--limit", type=int, default=0, help="yalnızca ilk N soru (pilot için)")
    ap.add_argument("--paralel", type=int, default=4)
    a = ap.parse_args()
    for ad in (MODELLER if a.model == "hepsi" else [a.model]):
        calistir(ad, a.limit, a.paralel)


if __name__ == "__main__":
    main()

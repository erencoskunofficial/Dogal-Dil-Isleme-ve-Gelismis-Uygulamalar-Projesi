"""Faz 5: RAG + model. Her soruya Faz 4'te seçilen aramayla (fıkra + multilingual-e5-large,
deneyler/faz4/ara.py) bulunan ilk 5 fıkra bağlam olarak verilir; 3 model aynı 100 soruyu cevaplar.

Kullanım (proje kökünden):
    py -X utf8 -I deneyler/faz5_rag.py baglam                      # 100 sorunun ilk 5 fıkrası (bir kez)
    py -X utf8 -I deneyler/faz5_rag.py sor --model gpt-6.1-terra --limit 3
    py -X utf8 -I deneyler/faz5_rag.py sor --model hepsi

Çıktılar: deneyler/sonuclar/faz5/baglam.jsonl (bütün modeller aynı bağlamı görür)
          deneyler/sonuclar/faz5/<model>.jsonl (her satır bir soru)
Kaldığı yerden devam eder: dosyada hatasız cevabı olan soru tekrar sorulmaz.
Model ayarları ve API çağrısı Faz 3 ile aynıdır (deneyler/faz3_baseline.py); yalnız istem değişir.
Gemma 4 için Forti VPN gerekir.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import pathlib
import sys
import threading
import time
import urllib.error

KOK = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "deneyler"))
sys.path.insert(0, str(KOK / "deneyler" / "faz4"))
import faz3_baseline as f3  # noqa: E402  (MODELLER, env_oku, istek, sorulari_oku)

CIKTI = KOK / "deneyler" / "sonuclar" / "faz5"
BAGLAM = CIKTI / "baglam.jsonl"
K = 5

SISTEM_ISTEMI = (
    "Türk bankacılık mevzuatı uzmanısın. Soruyu YALNIZCA kullanıcının verdiği mevzuat kaynaklarına "
    "dayanarak Türkçe cevapla; kendi bilginle bilgi ekleme veya tahmin yürütme. "
    "Kaynaklarda sorunun cevabı yoksa bunu açıkça söyle (ör. 'Verilen mevzuatta bu konuda bir hüküm "
    "bulunmuyor.') ve bir sayı, süre, tutar veya kural uydurma. "
    "Cevabının sonunda dayandığın kaynakları belge adı ve madde numarasıyla (varsa fıkra numarasıyla) belirt. "
    "Sorudaki bir varsayım yanlışsa bunu açıkça düzelt."
)


def belge_adlari():
    adlar = {}
    for kisi in ("eren", "kenan"):
        yol = KOK / "surumler" / "v1.0" / "korpus" / kisi / "belgeler.json"
        for b in json.loads(yol.read_text(encoding="utf-8")):
            adlar[b["belge_id"]] = (b.get("resmi_ad") or b["kisa_ad"], b["kisa_ad"])
    return adlar


def _saf(metin):
    """Chunk metninin başındaki '[Madde 4 | Fıkra 1]' etiketini at (başlığı biz yazıyoruz)."""
    satirlar = metin.split("\n", 1)
    return satirlar[1].strip() if len(satirlar) == 2 and satirlar[0].startswith("[") else metin.strip()


def baglam_uret(_):
    from ara import ara_toplu

    sorular = f3.sorulari_oku()
    sonuc = ara_toplu([s["soru"] for s in sorular], k=K)
    CIKTI.mkdir(parents=True, exist_ok=True)
    with BAGLAM.open("w", encoding="utf-8") as f:
        for s, kaynaklar in zip(sorular, sonuc):
            f.write(json.dumps({
                "soru_id": s["soru_id"],
                "kaynaklar": [{k: c[k] for k in ("chunk_id", "birim_ids", "belge_id", "madde_no", "fikra_no",
                                                  "baslik", "sayfa_baslangic", "sayfa_bitis", "skor", "metin")}
                              for c in kaynaklar],
            }, ensure_ascii=False) + "\n")
    print(f"{len(sorular)} soru için ilk {K} fıkra → {BAGLAM}")


def baglam_oku():
    if not BAGLAM.exists():
        raise SystemExit("Önce: py -X utf8 -I deneyler/faz5_rag.py baglam")
    return {k["soru_id"]: k["kaynaklar"] for k in map(json.loads, BAGLAM.read_text(encoding="utf-8").splitlines()) if k}


def kaynak_metni(kaynaklar, adlar):
    parcalar = []
    for i, c in enumerate(kaynaklar, 1):
        resmi, kisa = adlar.get(c["belge_id"], (c["belge_id"], c["belge_id"]))
        ad = resmi if resmi == kisa else f"{resmi} ({kisa})"
        yer = f"Madde {c['madde_no']}" + (f", fıkra {c['fikra_no']}" if c.get("fikra_no") else "")
        baslik = f" — {c['baslik']}" if c.get("baslik") else ""
        sayfa = c["sayfa_baslangic"] if c["sayfa_baslangic"] == c["sayfa_bitis"] else \
            f"{c['sayfa_baslangic']}-{c['sayfa_bitis']}"
        parcalar.append(f"[Kaynak {i}] {ad} — {yer}{baslik} (s. {sayfa})\n{_saf(c['metin'])}")
    return "\n\n".join(parcalar)


def kullanici_mesaji(soru, kaynaklar, adlar):
    return f"Mevzuat kaynakları:\n\n{kaynak_metni(kaynaklar, adlar)}\n\n---\n\nSoru: {soru['soru']}"


def sor(ayar, anahtar, mesaj, parametreler):
    govde = {"model": ayar["model"],
             "messages": [{"role": "system", "content": SISTEM_ISTEMI}, {"role": "user", "content": mesaj}],
             **parametreler}
    son_hata = None
    for deneme in range(4):
        try:
            t0 = time.time()
            return f3.istek(ayar["url"], govde, anahtar), time.time() - t0
        except urllib.error.HTTPError as e:
            metin = e.read().decode("utf-8", "replace")[:800]
            if e.code == 400:
                raise RuntimeError(f"HTTP 400: {metin}")
            son_hata = f"HTTP {e.code}: {metin}"
        except Exception as e:  # ağ hatası, zaman aşımı
            son_hata = f"{type(e).__name__}: {e}"
        time.sleep(5 * (deneme + 1))
    raise RuntimeError(son_hata)


def calistir(ad, limit, paralel, baglam, adlar):
    ayar = f3.MODELLER[ad]
    env = f3.env_oku()
    anahtar = env.get(ayar["anahtar"]) if ayar["anahtar"] else None
    if ayar["anahtar"] and not anahtar:
        raise SystemExit(f"{ayar['anahtar']} .env dosyasında yok")

    CIKTI.mkdir(parents=True, exist_ok=True)
    cikti = CIKTI / f"{ad}.jsonl"
    tamam = set()
    if cikti.exists():
        temiz = [s for s in cikti.read_text(encoding="utf-8").splitlines() if s.strip() and not json.loads(s).get("hata")]
        tamam = {json.loads(s)["soru_id"] for s in temiz}
        cikti.write_text("".join(s + "\n" for s in temiz), encoding="utf-8")

    sorular = [s for s in f3.sorulari_oku() if s["soru_id"] not in tamam]
    if limit:
        sorular = sorular[:limit]
    print(f"[{ad}] sorulacak: {len(sorular)} (önceden tamam: {len(tamam)})", flush=True)

    parametreler = dict(ayar["parametreler"])
    kilit = threading.Lock()

    def tek(soru):
        nonlocal parametreler
        kaynaklar = baglam[soru["soru_id"]]
        mesaj = kullanici_mesaji(soru, kaynaklar, adlar)
        try:
            try:
                yanit, sure = sor(ayar, anahtar, mesaj, parametreler)
            except RuntimeError as e:
                if "temperature" in str(e) and "temperature" in parametreler:
                    with kilit:
                        parametreler.pop("temperature", None)
                    yanit, sure = sor(ayar, anahtar, mesaj, parametreler)
                else:
                    raise
            secim = yanit["choices"][0]
            m = secim.get("message", {})
            kayit = {
                "soru_id": soru["soru_id"], "model_adi": ad, "model_yanit": yanit.get("model"),
                "system_fingerprint": yanit.get("system_fingerprint"),
                "cevap": m.get("content") or "",
                "dusunce": m.get("reasoning_content") or m.get("reasoning"),
                "finish_reason": secim.get("finish_reason"), "usage": yanit.get("usage"),
                "sure_sn": round(sure, 2), "parametreler": dict(parametreler),
                "baglam_chunk_ids": [c["chunk_id"] for c in kaynaklar],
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
    print(f"[{ad}] bitti: {len(sonuclar) - hatali} başarılı, {hatali} hatalı → {cikti}", flush=True)


def sor_komutu(a):
    baglam, adlar = baglam_oku(), belge_adlari()
    for ad in (f3.MODELLER if a.model == "hepsi" else [a.model]):
        calistir(ad, a.limit, a.paralel, baglam, adlar)


def main():
    ap = argparse.ArgumentParser()
    alt = ap.add_subparsers(dest="adim", required=True)
    alt.add_parser("baglam")
    s = alt.add_parser("sor")
    s.add_argument("--model", required=True, choices=[*f3.MODELLER, "hepsi"])
    s.add_argument("--limit", type=int, default=0, help="yalnızca ilk N soru (pilot için)")
    s.add_argument("--paralel", type=int, default=4)
    a = ap.parse_args()
    (baglam_uret if a.adim == "baglam" else sor_komutu)(a)


if __name__ == "__main__":
    main()

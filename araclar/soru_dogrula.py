"""Test seti otomatik kalite kontrolü (Faz 2.3).

Kullanım:
    py -X utf8 -I araclar/soru_dogrula.py --kisi eren
    py -X utf8 -I araclar/soru_dogrula.py --birlesik   # eren + kenan birlikte

Kontroller:
  - şema: zorunlu alanlar, geçerli enum değerleri, benzersiz soru_id
  - dayanak: birim_id korpusta var mı, belge_id/madde tutarlı mı, sayfa birimin sayfa aralığında mı
  - alıntı: alıntı birim metninde birebir (boşluk normalize) geçiyor mu
  - cevapsız sorularda dayanak boş mu
  - dağılım: tip / zorluk / persona / belge sayıları, SORU_TASARIMI.md hedefleriyle fark
  - tekrar: aynı/çok benzer soru metinleri
  - sözcük örtüşmesi: soru ile dayanak metni arasındaki içerik kelimesi örtüşme oranı
Çıktı: testseti/<kisi>_kalite_raporu.md
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent

TIPLER = {
    "tek_madde_olgu": 16, "tek_madde_kosul": 10, "cok_madde_ayni_belge": 7,
    "cok_belge": 7, "cevapsiz": 7, "yanlis_oncul": 3,
}
ZORLUK = {"kolay", "orta", "zor"}
PERSONA = {"musteri", "personel", "uzman"}
ZORUNLU = ["soru_id", "hazirlayan", "soru", "soru_tipi", "zorluk", "persona",
           "cevaplanabilir", "beklenen_cevap", "anahtar_bilgiler", "dayanaklar"]

DURAK = set("""ve veya ile bir bu şu o da de mi mı mu mü için gibi kadar daha en çok ne nasıl
hangi neden ki ise olan olarak olup olur olması göre üzere ait her ya yahut ancak fakat
ben benim bana beni bankam banka bankanın bankalar bankaların var yok mıdır midir mudur
müdür dır dir""".split())


def norm(s: str) -> str:
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'")
    s = s.replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-")
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def kelimeler(s: str) -> set:
    return {w for w in re.findall(r"[a-zçğıöşüâîû0-9]+", norm(s)) if len(w) > 2 and w not in DURAK}


def birimleri_yukle(kisiler):
    birimler = {}
    for k in kisiler:
        p = KOK / "korpus" / k / "maddeler.jsonl"
        if not p.exists():
            print(f"UYARI: {p} yok", file=sys.stderr)
            continue
        for satir in p.read_text(encoding="utf-8").splitlines():
            if satir.strip():
                b = json.loads(satir)
                birimler[b["birim_id"]] = b
    return birimler


def sorulari_yukle(kisiler):
    sorular = []
    for k in kisiler:
        p = KOK / "testseti" / f"{k}_sorular.jsonl"
        if not p.exists():
            print(f"UYARI: {p} yok", file=sys.stderr)
            continue
        for i, satir in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if satir.strip():
                try:
                    sorular.append(json.loads(satir))
                except json.JSONDecodeError as e:
                    sorular.append({"_hata": f"{p.name} satır {i}: JSON hatası {e}"})
    return sorular


def denetle(sorular, birimler):
    hatalar, uyarilar = [], []
    ids = Counter(s.get("soru_id") for s in sorular)
    for sid, n in ids.items():
        if n > 1:
            hatalar.append(f"{sid}: soru_id {n} kez tekrar ediyor")
    ortusmeler = []
    for s in sorular:
        if "_hata" in s:
            hatalar.append(s["_hata"])
            continue
        sid = s.get("soru_id", "?")
        for alan in ZORUNLU:
            if alan not in s:
                hatalar.append(f"{sid}: '{alan}' alanı eksik")
        if s.get("soru_tipi") not in TIPLER:
            hatalar.append(f"{sid}: geçersiz soru_tipi {s.get('soru_tipi')}")
        if s.get("zorluk") not in ZORLUK:
            hatalar.append(f"{sid}: geçersiz zorluk {s.get('zorluk')}")
        if s.get("persona") not in PERSONA:
            hatalar.append(f"{sid}: geçersiz persona {s.get('persona')}")
        dayanak = s.get("dayanaklar") or []
        cevapsiz = s.get("soru_tipi") == "cevapsiz"
        if cevapsiz != (s.get("cevaplanabilir") is False):
            hatalar.append(f"{sid}: soru_tipi ile cevaplanabilir alanı çelişiyor")
        if cevapsiz and dayanak:
            hatalar.append(f"{sid}: cevapsız soruda dayanak olmamalı")
        if not cevapsiz and not dayanak:
            hatalar.append(f"{sid}: cevaplanabilir soruda dayanak yok")
        belgeler = {d.get("belge_id") for d in dayanak}
        tip = s.get("soru_tipi")
        if tip == "cok_belge" and len(belgeler) < 2:
            hatalar.append(f"{sid}: cok_belge sorusu ama {len(belgeler)} belge var")
        if tip == "cok_madde_ayni_belge" and (len({d.get('birim_id') for d in dayanak}) < 2 or len(belgeler) != 1):
            hatalar.append(f"{sid}: cok_madde_ayni_belge en az 2 birim ve tek belge gerektirir")
        if tip in ("tek_madde_olgu", "tek_madde_kosul") and len({d.get('birim_id') for d in dayanak}) != 1:
            uyarilar.append(f"{sid}: tek_madde sorusunda {len(dayanak)} dayanak var")
        dayanak_metni = ""
        for d in dayanak:
            bid = d.get("birim_id")
            b = birimler.get(bid)
            if not b:
                hatalar.append(f"{sid}: birim_id korpusta yok: {bid}")
                continue
            dayanak_metni += " " + b.get("metin", "")
            if d.get("belge_id") != b.get("belge_id"):
                hatalar.append(f"{sid}: {bid} belge_id uyuşmuyor")
            sayfa = d.get("sayfa")
            if sayfa is not None and not (b.get("sayfa_baslangic", 0) <= sayfa <= b.get("sayfa_bitis", 10**6)):
                hatalar.append(f"{sid}: {bid} sayfa {sayfa} birim aralığı dışında "
                               f"({b.get('sayfa_baslangic')}-{b.get('sayfa_bitis')})")
            alinti = d.get("alinti") or ""
            if not alinti:
                hatalar.append(f"{sid}: {bid} alıntı boş")
            elif norm(alinti) not in norm(b.get("metin", "")):
                hatalar.append(f"{sid}: {bid} alıntı birim metninde birebir bulunamadı: «{alinti[:80]}»")
        if dayanak_metni:
            sk = kelimeler(s.get("soru", ""))
            if sk:
                oran = len(sk & kelimeler(dayanak_metni)) / len(sk)
                ortusmeler.append((sid, oran))
    # tekrar
    goruldu = {}
    for s in sorular:
        if "soru" in s:
            k = frozenset(kelimeler(s["soru"]))
            for sid2, k2 in goruldu.items():
                if k and k2 and len(k & k2) / len(k | k2) > 0.7:
                    uyarilar.append(f"{s['soru_id']} ile {sid2} çok benzer")
            goruldu[s["soru_id"]] = k
    return hatalar, uyarilar, ortusmeler


def rapor(kisi, sorular, birimler, hatalar, uyarilar, ortusmeler, hedef_carpan):
    gecerli = [s for s in sorular if "_hata" not in s]
    tip = Counter(s.get("soru_tipi") for s in gecerli)
    zor = Counter(s.get("zorluk") for s in gecerli)
    per = Counter(s.get("persona") for s in gecerli)
    belge = Counter()
    for s in gecerli:
        for b in {d.get("belge_id") for d in s.get("dayanaklar") or []}:
            belge[b] += 1
    L = [f"# Test seti kalite raporu: {kisi}", "",
         f"- Soru sayısı: **{len(gecerli)}**",
         f"- Korpus birimi: {len(birimler)}",
         f"- Hata: **{len(hatalar)}**, uyarı: {len(uyarilar)}", "",
         "## Soru tipi dağılımı", "", "| Tip | Adet | Hedef |", "|---|---|---|"]
    for t, h in TIPLER.items():
        L.append(f"| {t} | {tip.get(t, 0)} | {h * hedef_carpan} |")
    L += ["", "## Zorluk", "", "| Zorluk | Adet | Oran |", "|---|---|---|"]
    for z in ["kolay", "orta", "zor"]:
        L.append(f"| {z} | {zor.get(z, 0)} | %{100 * zor.get(z, 0) / max(len(gecerli), 1):.0f} |")
    L += ["", "## Persona", "", "| Persona | Adet |", "|---|---|"]
    for p in sorted(PERSONA):
        L.append(f"| {p} | {per.get(p, 0)} |")
    L += ["", "## Belge başına soru (dayanak olarak geçtiği soru sayısı)", "", "| Belge | Soru |", "|---|---|"]
    for b, n in belge.most_common():
        L.append(f"| {b} | {n} |")
    if ortusmeler:
        oranlar = sorted(o for _, o in ortusmeler)
        yuksek = sum(1 for o in oranlar if o >= 0.6)
        L += ["", "## Soru–dayanak sözcük örtüşmesi", "",
              f"İçerik kelimelerinin dayanak metninde geçme oranı. Medyan: %{100 * oranlar[len(oranlar) // 2]:.0f}; "
              f"%60 ve üzeri olan soru: {yuksek}/{len(oranlar)} (yüksek örtüşme BM25'i kolaylaştırır)."]
    L += ["", "## Hatalar", ""] + ([f"- {h}" for h in hatalar] or ["- Yok"])
    L += ["", "## Uyarılar", ""] + ([f"- {u}" for u in uyarilar] or ["- Yok"])
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kisi", default="eren")
    ap.add_argument("--birlesik", action="store_true")
    a = ap.parse_args()
    kisiler = ["eren", "kenan"] if a.birlesik else [a.kisi]
    ad = "birlesik" if a.birlesik else a.kisi
    birimler = birimleri_yukle(["eren", "kenan"])  # alıntı/birim kontrolü iki korpusa karşı
    sorular = sorulari_yukle(kisiler)
    hatalar, uyarilar, ort = denetle(sorular, birimler)
    metin = rapor(ad, sorular, birimler, hatalar, uyarilar, ort, len(kisiler))
    cikti = KOK / "testseti" / f"{ad}_kalite_raporu.md"
    cikti.write_text(metin, encoding="utf-8")
    print(metin)
    sys.exit(1 if hatalar else 0)


if __name__ == "__main__":
    main()

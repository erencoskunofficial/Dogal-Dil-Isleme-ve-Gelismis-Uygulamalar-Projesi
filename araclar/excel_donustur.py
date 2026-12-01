"""Kenan'ın Excel test setini (Mevzuat_RAG_Benchmark_v2.xlsx, QA_Dataset sayfası) ortak JSONL şemasına çevirir.

Kullanım:
    py -X utf8 -I araclar/excel_donustur.py --excel <yol.xlsx> --kisi kenan --onek K
Çıktı: testseti/<kisi>_sorular.jsonl + testseti/<kisi>_donusum_raporu.md

Yapılan eşlemeler:
  - DOC_xx → belge_id (Corpus_Envanteri dosya adına göre, aşağıdaki DOC_ESLEME)
  - "MADDE 8/2", "MADDE 24/A-1", "MADDE 4/1-c", "KARAR_11605" → birim_id + fıkra + bent
  - sayfa: fıkranın (yoksa birimin) başlangıç sayfası
  - alıntı: Excel'deki "dayanak_metin_ozeti" kısaltılmış/serbest yazılmış olduğu için birim metninde,
    özetle en çok sözcük paylaşan cümle otomatik seçilir (birebir madde metni). Eşleşme zayıfsa raporlanır.
  - soru tipi: Tek_Madde→tek_madde_olgu, Sayisal_Kosullu→tek_madde_kosul (çok dayanaklıysa cok_madde_ayni_belge),
    Coklu_Madde→cok_madde_ayni_belge, Capraz_Belge→cok_belge, Cevapsiz→cevapsiz. Orijinal tip notlar'da saklanır.
  - persona Excel'de yok → soru metninden sezgisel (müşteri ağzından 1. tekil şahıs → musteri, aksi halde uzman).
"""
import argparse
import json
import re
from pathlib import Path

from openpyxl import load_workbook

KOK = Path(__file__).resolve().parent.parent

DOC_ESLEME = {
    "DOC_01": "5464_banka_kartlari_kanunu",
    "DOC_02": "bddk_kart_yonetmeligi",
    "DOC_03": "tcmb_azami_faiz_tebligi",
    "DOC_04": "bddk_asgari_odeme_11605",
    "DOC_05": "masak_tedbirler_yonetmeligi",
    "DOC_06": "6698_kvkk_kanunu",
}
TIP = {"Tek_Madde": "tek_madde_olgu", "Sayisal_Kosullu": "tek_madde_kosul",
       "Coklu_Madde": "cok_madde_ayni_belge", "Capraz_Belge": "cok_belge", "Cevapsiz": "cevapsiz"}
DURAK = set("ve veya ile bir bu şu da de için gibi olan olarak göre üzere her ya ancak madde uyarınca sayılı".split())


def kel(s):
    return {w for w in re.findall(r"[a-zçğıöşüâîû0-9]+", s.lower().replace("İ", "i").replace("I", "ı")) if len(w) > 2 and w not in DURAK}


def cumleler(metin):
    metin = re.sub(r"\s+", " ", metin)
    parcalar = re.split(r"(?<=[.;:])\s+(?=[(A-ZÇĞİÖŞÜa-z])", metin)
    return [p.strip() for p in parcalar if len(p.strip()) > 15]


def birimleri_yukle(kisiler):
    B = {}
    for k in kisiler:
        for s in (KOK / "korpus" / k / "maddeler.jsonl").read_text(encoding="utf-8").splitlines():
            if s.strip():
                b = json.loads(s)
                B[b["birim_id"]] = b
    return B


def dayanak_coz(belge_id, ref, B):
    """'MADDE 24/A-1' → (birim_id, fikra, bent)."""
    ref = ref.strip()
    if ref.upper().startswith("KARAR"):
        # kurul kararı: hüküm içeren paragrafı seç (en uzun '-' ile başlayan paragraf)
        adaylar = [b for b in B.values() if b["belge_id"] == belge_id and b["metin"].startswith("-")]
        adaylar.sort(key=lambda b: -len(b["metin"]))
        return (adaylar[0]["birim_id"] if adaylar else None), None, None
    m = re.match(r"(?:GEÇİCİ\s+)?MADDE\s+(\d+)(?:/([A-Z]))?(?:/(\d+))?(?:-([A-ZÇĞİÖŞÜ]+|\d+))?", ref.upper())
    if not m:
        return None, None, None
    no, harf, fikra, ek = m.groups()
    gecici = ref.upper().startswith("GEÇİCİ")
    # "24/A-1": harf=A, fikra=None, ek=1  → md24-A fıkra 1
    if harf and fikra is None and ek and ek.isdigit():
        fikra, ek = ek, None
    bent = ek.replace("Ç", "ç").replace("Ğ", "ğ").replace("Ö", "ö").replace("Ş", "ş").replace("Ü", "ü").lower() if ek and not ek.isdigit() else None
    bid = f"{belge_id}#{'gecici' if gecici else 'md'}{no}{('-' + harf) if harf else ''}"
    return (bid if bid in B else None), fikra, bent


def alinti_bul(birim, fikra, ozet, bent=None):
    kaynak = birim["metin"]
    sayfa = birim.get("sayfa_baslangic")
    if fikra:
        for f in birim.get("fikralar") or []:
            if str(f.get("no")) == str(fikra):
                kaynak, sayfa = f["metin"], f.get("sayfa_baslangic", sayfa)
                if bent:
                    for bt in f.get("bentler") or []:
                        if str(bt.get("bent")).lower() == bent:
                            metin = re.sub(r"\s+", " ", bt["metin"]).strip()
                            if len(metin) > 400:
                                metin = metin[:400].rsplit(" ", 1)[0]
                            return metin, bt.get("sayfa_baslangic", sayfa), 1.0
                break
    ok = kel(ozet)
    en_iyi, skor = None, -1.0
    for c in cumleler(kaynak):
        ck = kel(c)
        if not ck:
            continue
        s = len(ok & ck) / max(len(ok), 1)
        if s > skor:
            en_iyi, skor = c, s
    if en_iyi and len(en_iyi) > 400:
        en_iyi = en_iyi[:400].rsplit(" ", 1)[0]
    return en_iyi, sayfa, round(skor, 2)


def persona_tahmin(soru):
    s = soru.lower()
    if re.search(r"\b(benim|bana|kartım|borcum|hesabım|yapabilir miyim|miyim|ödersem|kapatırsam)\b", s):
        return "musteri"
    if re.search(r"\b(bankamız|müşterimiz|şubemiz)\b", s):
        return "personel"
    return "uzman"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--excel", required=True)
    ap.add_argument("--kisi", default="kenan")
    ap.add_argument("--onek", default="K")
    a = ap.parse_args()
    B = birimleri_yukle([a.kisi])
    ws = load_workbook(a.excel)["QA_Dataset"]
    satirlar = list(ws.iter_rows(min_row=2, values_only=True))
    cikti, rapor = [], []
    for r in satirlar:
        sid = r[0]
        if not sid or not str(sid).startswith(a.onek) or not r[4]:
            continue
        (sid, hazirlayan, tip, zorluk, soru, cevap, cevaplanabilir, belgeler, maddeler, ozet, guncellik, kontrol_eden, onay) = r[:13]
        yeni_id = re.sub(r"_", "", sid)  # K_001 → K001
        notlar = [f"Kenan orijinal tip: {tip}", f"güncellik: {guncellik}"]
        dayanaklar = []
        if tip != "Cevapsiz":
            belge_list = [DOC_ESLEME.get(x.strip()) for x in str(belgeler).split(";")]
            madde_list = [x.strip() for x in str(maddeler).split(";")]
            # tek belge + çok madde → hepsi o belgeye; çok belge → madde ile sıra eşleşmesi
            if len(belge_list) == 1:
                belge_list = belge_list * len(madde_list)
            elif len(belge_list) != len(madde_list):
                rapor.append(f"{yeni_id}: belge ({len(belge_list)}) ve madde ({len(madde_list)}) sayısı eşleşmiyor → sıra ile eşlendi, kontrol edin")
                belge_list = (belge_list + [belge_list[-1]] * len(madde_list))[:len(madde_list)]
            ozet_parcalar = re.split(r"(?:Kanun |Yönetmelik |Tebliğ |MASAK |KVKK |BDDK |Kartlar Yönetmeliği )?(?:Md\.|Madde) ?[\d/A-Za-z\-, ve]+:", str(ozet or ""))
            for i, (bel, ref) in enumerate(zip(belge_list, madde_list)):
                if not bel:
                    rapor.append(f"{yeni_id}: belge kodu çözülemedi ({belgeler})")
                    continue
                bid, fikra, bent = dayanak_coz(bel, ref, B)
                if not bid:
                    rapor.append(f"{yeni_id}: madde bulunamadı: {bel} / {ref}")
                    continue
                ozet_i = " ".join(p for p in ozet_parcalar if p.strip()) or str(ozet)
                alinti, sayfa, skor = alinti_bul(B[bid], fikra, ozet_i + " " + str(soru) + " " + str(cevap), bent)
                if skor < 0.35:
                    rapor.append(f"{yeni_id}: {bid} f.{fikra} için alıntı eşleşmesi zayıf (skor {skor}) — elle kontrol")
                dayanaklar.append({"birim_id": bid, "belge_id": bel, "madde": B[bid]["madde_no"], "fikra": fikra,
                                   "bent": bent, "sayfa": sayfa, "alinti": alinti or "", "alinti_otomatik": True,
                                   "kenan_ref": ref})
        yeni_tip = TIP.get(tip, tip)
        if yeni_tip == "tek_madde_kosul" and len({d["birim_id"] for d in dayanaklar}) > 1:
            yeni_tip = "cok_madde_ayni_belge"
        if yeni_tip in ("tek_madde_olgu",) and len({d["birim_id"] for d in dayanaklar}) > 1:
            yeni_tip = "cok_madde_ayni_belge"
        cevapsiz = yeni_tip == "cevapsiz"
        if cevapsiz:
            notlar.append(f"Kenan gerekçesi: {ozet}")
        cikti.append({
            "soru_id": yeni_id, "hazirlayan": "kenan", "soru": soru, "soru_tipi": yeni_tip,
            "zorluk": str(zorluk).lower(), "persona": persona_tahmin(soru),
            "cevaplanabilir": not cevapsiz,
            "beklenen_cevap": "Korpusta bu sorunun cevabı bulunmamaktadır." if cevapsiz else cevap,
            "anahtar_bilgiler": [], "dayanaklar": dayanaklar,
            "notlar": " | ".join(notlar) + " | persona otomatik tahmin; anahtar_bilgiler boş (Kenan doldurmalı)",
            "dogrulama": {"ajan_kontrolu": None, "insan_kontrolu": None, "kontrol_eden": None, "tarih": None},
        })
    p = KOK / "testseti" / f"{a.kisi}_sorular.jsonl"
    p.write_text("".join(json.dumps(s, ensure_ascii=False) + "\n" for s in cikti), encoding="utf-8")
    (KOK / "testseti" / f"{a.kisi}_donusum_raporu.md").write_text(
        f"# Excel → JSONL dönüşüm raporu ({a.kisi})\n\nKaynak: `{a.excel}`\nSoru: {len(cikti)}\n\n## Elle bakılacaklar\n\n"
        + ("\n".join(f"- {x}" for x in rapor) or "- Yok") + "\n", encoding="utf-8")
    print(f"{len(cikti)} soru yazıldı → {p}")
    print("\n".join(rapor) or "dönüşüm uyarısı yok")


if __name__ == "__main__":
    main()

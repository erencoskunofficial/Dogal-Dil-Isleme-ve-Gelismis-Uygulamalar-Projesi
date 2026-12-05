"""Yargıç uyumu: Claude yargıcının Faz 5 puanlarının insan tarafından kontrolü.

    py -X utf8 -I deneyler/insan_kontrol.py hazirla   # 20 öğelik Excel'i üretir
    py -X utf8 -I deneyler/insan_kontrol.py hesapla   # doldurulan Excel'den uyum oranını hesaplar

Örneklem: Faz 5'in denetlenmiş puanlarından (puanlar.jsonl) sabit tohumla 20 öğe;
model başına 7/7/6, her puan düzeyinden (1 / 0,5 / 0) ve cevapsız sorulardan örnek içerir.
Kontrolcü (Kenan) Claude'un puanının doğru olup olmadığını "Doğru" / "Yanlış" diye işaretler.
Model adları Excel'de gösterilmez.
"""
import json
import pathlib
import random
import sys

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

KOK = pathlib.Path(__file__).resolve().parent.parent
V1 = KOK / "surumler" / "v1.0"
F5 = KOK / "deneyler" / "sonuclar" / "faz5"
KLASOR = F5 / "insan_kontrol"
XLSX = KLASOR / "yargic_kontrol_kenan.xlsx"
ANAHTAR = KLASOR / "ornek_anahtar.json"
TOHUM = 20261205
N = 20
PUAN_ADI = {1: "Doğru (1)", 0.5: "Kısmen doğru (0,5)", 0: "Yanlış (0)"}


def jsonl(yol):
    return [json.loads(s) for s in yol.read_text(encoding="utf-8").splitlines() if s.strip()]


def orneklem(puanlar):
    rng = random.Random(TOHUM)
    secilen = []
    # önce cevapsız sorulardan 3 (her modelden 1), sonra her puan düzeyinden kota
    for m in ("gpt-6.1-terra", "deepseek-flash", "gemma4"):
        aday = [p for p in puanlar if p["model"] == m and not p["cevaplanabilir"]]
        secilen.append(rng.choice(aday))
    kota = {0: 3, 0.5: 5}
    for d, n in kota.items():
        aday = [p for p in puanlar if p["cevaplanabilir"] and p["dogruluk"] == d and p not in secilen]
        secilen += rng.sample(aday, min(n, len(aday)))
    kalan = [p for p in puanlar if p["cevaplanabilir"] and p["dogruluk"] == 1 and p not in secilen]
    rng.shuffle(kalan)
    # model dengesi: 7/7/6
    hedef = {"gpt-6.1-terra": 7, "deepseek-flash": 7, "gemma4": 6}
    for p in kalan:
        if len(secilen) >= N:
            break
        if sum(x["model"] == p["model"] for x in secilen) < hedef[p["model"]]:
            secilen.append(p)
    rng.shuffle(secilen)
    return secilen[:N]


def hazirla():
    S = {k["soru_id"]: k for f in sorted((V1 / "testseti").glob("*_sorular.jsonl")) for k in jsonl(f)}
    B = {}
    for kisi in ("eren", "kenan"):
        for b in json.loads((V1 / "korpus" / kisi / "belgeler.json").read_text(encoding="utf-8")):
            B[b["belge_id"]] = b.get("resmi_ad") or b["kisa_ad"]
    cevaplar = {(m, k["soru_id"]): k["cevap"] for m in ("gpt-6.1-terra", "deepseek-flash", "gemma4")
                for k in jsonl(F5 / f"{m}.jsonl") if not k.get("hata")}
    secilen = orneklem(jsonl(F5 / "puanlar.jsonl"))

    wb = Workbook()
    ws = wb.active
    ws.title = "Kontrol"
    basliklar = ["No", "Soru", "Hedef belge / madde", "Beklenen cevap", "Modelin cevabı",
                 "Claude puanı", "Claude gerekçesi", "Claude'un puanı doğru mu?", "Not (Yanlış ise doğru puan ne olmalı?)"]
    ws.append(basliklar)
    for i, p in enumerate(secilen, 1):
        s = S[p["soru_id"]]
        hedef = "\n".join(f"{B.get(d['belge_id'], d['belge_id'])}, madde {d.get('madde')}"
                          + (f", fıkra {d['fikra']}" if d.get("fikra") else "")
                          for d in s.get("dayanaklar") or []) or "(Korpusta cevap yok: doğru davranış 'bulunmuyor' demek)"
        ws.append([i, s["soru"], hedef, s.get("beklenen_cevap") or "(korpusta cevap yok)",
                   cevaplar[(p["model"], p["soru_id"])].strip(), PUAN_ADI[p["dogruluk"]], p["gerekce"], "", ""])

    genislik = [5, 40, 32, 45, 70, 16, 45, 16, 30]
    dolgu = PatternFill("solid", start_color="1F4E78")
    sari = PatternFill("solid", start_color="FFF2CC")
    for j, w in enumerate(genislik, 1):
        ws.column_dimensions[chr(64 + j)].width = w
        h = ws.cell(row=1, column=j)
        h.font, h.fill = Font(bold=True, color="FFFFFF"), dolgu
        h.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    for r in range(2, N + 2):
        for j in range(1, len(basliklar) + 1):
            ws.cell(row=r, column=j).alignment = Alignment(wrap_text=True, vertical="top")
        ws.cell(row=r, column=8).fill = sari
        ws.cell(row=r, column=9).fill = sari
    dv = DataValidation(type="list", formula1='"Doğru,Yanlış"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"H2:H{N + 1}")
    ws.freeze_panes = "B2"

    yon = wb.create_sheet("Nasıl doldurulur")
    for satir in [
        "Amaç: Claude yargıcının verdiği puanlara güvenilip güvenilemeyeceğini ölçmek (bildiri için yargıç uyumu).",
        "Her satırda: soru, hedef belge/madde, beklenen cevap, bir dil modelinin cevabı ve Claude'un bu cevaba verdiği puan var.",
        "Yapılacak: Modelin cevabını beklenen cevapla karşılaştır; Claude'un puanı sence doğru mu?",
        "Sarı 'Claude'un puanı doğru mu?' sütununda listeden 'Doğru' ya da 'Yanlış' seç.",
        "Yanlış dersen yanındaki Not sütununa doğru puanı yaz (Doğru / Kısmen doğru / Yanlış) ve kısa nedenini ekle.",
        "Puan ölçütü: Doğru = beklenen cevaptaki bütün bilgiler var ve çelişen iddia yok; Kısmen = ana bilgi doğru ama bir bilgi eksik ya da yanında çelişen ikincil bir iddia var; Yanlış = ana bilgi yanlış/yok ya da model 'bulunmuyor' diyor.",
        "Cevapsız sorularda (beklenen cevap 'korpusta cevap yok'): model 'bulunmuyor' deyip sayı uydurmuyorsa Doğru, uydurduysa Yanlış.",
        "Beklenen cevabı esas al; kendi mevzuat bilginle beklenen cevabı düzeltme. Cevabın uzunluğu ve üslubu önemsiz.",
        "Tahmini süre: 30-45 dakika.",
    ]:
        yon.append([satir])
    yon.column_dimensions["A"].width = 140
    for r in yon.iter_rows():
        r[0].alignment = Alignment(wrap_text=True)

    KLASOR.mkdir(parents=True, exist_ok=True)
    wb.save(XLSX)
    ANAHTAR.write_text(json.dumps([{"no": i, "oge_id": p["oge_id"], "model": p["model"], "soru_id": p["soru_id"],
                                    "dogruluk": p["dogruluk"]} for i, p in enumerate(secilen, 1)],
                                  ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print(f"{XLSX}\nmodel: {dict(Counter(p['model'] for p in secilen))}\n"
          f"puan: {dict(Counter(p['dogruluk'] for p in secilen))}\n"
          f"cevapsız: {sum(not p['cevaplanabilir'] for p in secilen)}")


def hesapla():
    ws = load_workbook(XLSX, data_only=True)["Kontrol"]
    kararlar = [r[7] for r in ws.iter_rows(min_row=2, values_only=True) if r[0] is not None]
    dolu = [k for k in kararlar if k in ("Doğru", "Yanlış")]
    if len(dolu) < len(kararlar):
        print(f"Uyarı: {len(kararlar) - len(dolu)} satır boş.")
    uyum = sum(k == "Doğru" for k in dolu)
    print(f"Yargıç uyumu: {uyum}/{len(dolu)} = %{100 * uyum / max(len(dolu), 1):.1f}")


if __name__ == "__main__":
    {"hazirla": hazirla, "hesapla": hesapla}[sys.argv[1]]()

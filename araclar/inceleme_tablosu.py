"""İnsan kontrolü için Excel inceleme tablosu üretir ve doldurulmuş tabloyu soru dosyasına geri yazar (Faz 2.3).

Üret:   py -X utf8 -I araclar/inceleme_tablosu.py --kisi eren
        → testseti/<kisi>_insan_kontrol.xlsx
Kontrol eden kişi her satırda "Karar" sütununa ONAY / DÜZELT / ÇIKAR yazar, gerekirse "Not" doldurur.
Geri al: py -X utf8 -I araclar/inceleme_tablosu.py --kisi eren --geri-al --kontrol-eden "Ad Soyad"
        → <kisi>_sorular.jsonl içindeki dogrulama.insan_kontrolu / kontrol_eden / tarih alanları doldurulur.
"""
import argparse
import datetime as dt
import json
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

KOK = Path(__file__).resolve().parent.parent
SUTUNLAR = ["soru_id", "Tip", "Zorluk", "Persona", "Soru", "Beklenen cevap", "Anahtar bilgiler",
            "Dayanak (birim / fıkra / sayfa)", "Alıntı (madde metninden)", "Notlar (hazırlayan)",
            "Karar", "Not (kontrol eden)"]
GENISLIK = [8, 16, 8, 10, 45, 60, 35, 32, 60, 35, 10, 35]


def kisiler(kisi):
    return ["eren", "kenan"] if kisi == "birlesik" else [kisi]


def oku(k):
    p = KOK / "testseti" / f"{k}_sorular.jsonl"
    return [json.loads(s) for s in p.read_text(encoding="utf-8").splitlines() if s.strip()]


def uret(kisi):
    sorular = [s for k in kisiler(kisi) for s in oku(k)]
    wb = Workbook()
    ws = wb.active
    ws.title = "Sorular"
    ws.append(SUTUNLAR)
    for i, g in enumerate(GENISLIK, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = g
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E79")
    for s in sorular:
        d = s.get("dayanaklar") or []
        ws.append([
            s["soru_id"], s["soru_tipi"], s["zorluk"], s["persona"], s["soru"], s["beklenen_cevap"],
            "\n".join(f"• {a}" for a in s.get("anahtar_bilgiler") or []),
            "\n".join(f"{x['birim_id']} / f.{x.get('fikra') or '-'} / s.{x.get('sayfa') or '-'}" for x in d) or "(cevapsız)",
            "\n\n".join(f"[{x['birim_id'].split('#')[-1]}] {x.get('alinti', '')}" for x in d),
            s.get("notlar", ""),
            (s.get("dogrulama") or {}).get("insan_kontrolu") or "",
            "",
        ])
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    dv = DataValidation(type="list", formula1='"ONAY,DÜZELT,ÇIKAR"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"K2:K{len(sorular) + 1}")
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    yonerge = wb.create_sheet("Yönerge")
    for satir in [
        "Her soru için kontrol edin:",
        "1. Beklenen cevap, alıntılanan madde metniyle birebir uyumlu mu? (sayı, süre, şart, istisna)",
        "2. Cevap için gereken tüm maddeler dayanakta var mı?",
        "3. Sorunun tek bir savunulabilir doğru cevabı var mı?",
        "4. Cevapsız sorularda: korpusta gerçekten cevap yok mu?",
        "5. Soru gerçek bir kullanıcının soracağı türden mi?",
        "Karar sütunu: ONAY / DÜZELT / ÇIKAR. DÜZELT ve ÇIKAR için 'Not (kontrol eden)' doldurun.",
        "Kaynak PDF'ler: korpus/eren/pdf/ — sayfa numaraları PDF sayfa numarasıdır.",
    ]:
        yonerge.append([satir])
    yonerge.column_dimensions["A"].width = 110
    cikti = KOK / "testseti" / f"{kisi}_insan_kontrol.xlsx"
    wb.save(cikti)
    print(f"Yazıldı: {cikti} ({len(sorular)} soru)")


def geri_al(kisi, kontrol_eden):
    ws = load_workbook(KOK / "testseti" / f"{kisi}_insan_kontrol.xlsx")["Sorular"]
    kararlar = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] and row[10]:
            kararlar[row[0]] = (str(row[10]).strip().upper(), row[11] or "")
    bugun = dt.date.today().isoformat()
    eksik = []
    for k in kisiler(kisi):
        p = KOK / "testseti" / f"{k}_sorular.jsonl"
        sorular = oku(k)
        for s in sorular:
            if s["soru_id"] in kararlar:
                karar, not_ = kararlar[s["soru_id"]]
                dg = s.setdefault("dogrulama", {})
                dg.update({"insan_kontrolu": karar, "kontrol_eden": kontrol_eden, "tarih": bugun})
                if not_:
                    dg["insan_notu"] = not_
            else:
                eksik.append(s["soru_id"])
        p.write_text("".join(json.dumps(s, ensure_ascii=False) + "\n" for s in sorular), encoding="utf-8")
    print(f"{len(kararlar)} karar işlendi. Kararsız kalan: {eksik or 'yok'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--kisi", default="eren")
    ap.add_argument("--geri-al", action="store_true")
    ap.add_argument("--kontrol-eden", default="")
    a = ap.parse_args()
    geri_al(a.kisi, a.kontrol_eden) if a.geri_al else uret(a.kisi)

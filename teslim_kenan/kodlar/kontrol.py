import json
from pathlib import Path
from collections import defaultdict

KORPUS_KOK = Path(r"D:\Code\Yuksek_Lisans\Dogal_Dil\Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi\surumler\v1.0\korpus")

for kisi in ["kenan", "eren"]:
    kisi_dir = KORPUS_KOK / kisi
    pdf_dir = kisi_dir / "pdf"
    metin_dir = kisi_dir / "metin"

    print(f"\n{'='*70}\nKİŞİ: {kisi.upper()}\n{'='*70}")

    pdf_dosyalari = sorted(pdf_dir.glob("*.pdf"))
    jsonl_dosyalari = list(kisi_dir.rglob("*.jsonl"))
    print(f"PDF sayısı: {len(pdf_dosyalari)} | Bulunan JSONL: {[p.name for p in jsonl_dosyalari]}")

    jsonl_belgeler = defaultdict(list)
    for jpath in jsonl_dosyalari:
        with open(jpath, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                row = json.loads(line)
                # birim_id -> "5411_bankacilik_kanunu#md54" içinden belge kök adını al
                birim_id = row.get("birim_id", "")
                kok = birim_id.split("#")[0] if "#" in birim_id else (row.get("belge_kisa_ad") or "bilinmeyen")
                jsonl_belgeler[kok].append(row)

    for pdf_path in pdf_dosyalari:
        kok_ad = pdf_path.stem
        txt_path = metin_dir / f"{kok_ad}.txt"
        dipnot_path = metin_dir / f"{kok_ad}.dipnotlar.json"

        txt_karakter = len(txt_path.read_text(encoding="utf-8")) if txt_path.exists() else 0
        kayitlar = jsonl_belgeler.get(kok_ad, [])

        jsonl_karakter = sum(len(r.get("metin", "")) for r in kayitlar)
        kapsam_orani = (jsonl_karakter / txt_karakter * 100) if txt_karakter > 0 else 0.0

        aktif_sayisi = sum(1 for r in kayitlar if not r.get("mulga") and r.get("birim_turu") not in ("giris", "ek_bolum"))

        sayisal_maddeler = sorted({
            int(r["madde_no"]) for r in kayitlar
            if str(r.get("madde_no", "")).isdigit()
        })
        eksik_no = []
        if sayisal_maddeler:
            beklenen = set(range(sayisal_maddeler[0], sayisal_maddeler[-1] + 1))
            eksik_no = sorted(beklenen - set(sayisal_maddeler))

        print(f"\nBelge: {kok_ad}")
        print(f"  - Karakter     : TXT={txt_karakter:,} | JSONL={jsonl_karakter:,} | Aktarım=%{kapsam_orani:.1f}")
        print(f"  - Birim Sayısı : Toplam={len(kayitlar)} | Aktif={aktif_sayisi} | Madde aralığı: {sayisal_maddeler[0] if sayisal_maddeler else '-'} -> {sayisal_maddeler[-1] if sayisal_maddeler else '-'}")
        if eksik_no:
            print(f"  - [UYARI] Atlanmış görünen madde numaraları: {eksik_no}")
        if kapsam_orani < 80.0:
            print(f"  - [DİKKAT] Aktarım oranı %80 altında, manuel kontrol önerilir!")
from __future__ import annotations

import hashlib
import json
import re
import shutil
from collections import defaultdict
from pathlib import Path

# Varsa tiktoken (BPE) kullan, yoksa Türkçe kelime/alt-kelime kalibre sayacı kullan
try:
    import tiktoken
    _ENC = tiktoken.get_encoding("cl100k_base")
except ImportError:
    _ENC = None

# ==============================================================================
# 1. DİZİN YAPISI (GitHub kaynağı salt okunur, tüm üretim Rag_Proje altında)
# ==============================================================================
GITHUB_KORPUS = Path(
    r"D:\Code\Yuksek_Lisans\Dogal_Dil\Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi\surumler\v1.0\korpus"
)
PROJE_KOK = Path(r"D:\Code\Yuksek_Lisans\Dogal_Dil\Rag_Proje")

HAM_DIR = PROJE_KOK / "veri" / "ham"
ISLENMIS_DIR = PROJE_KOK / "veri" / "islenmis"
CHUNKS_DIR = PROJE_KOK / "veri" / "chunks"

for d in (HAM_DIR, ISLENMIS_DIR, CHUNKS_DIR):
    d.mkdir(parents=True, exist_ok=True)

HEDEF_TOKEN = 500
OVERLAP_TOKEN = 50

BIRIM_TURU_ETIKET = {
    "madde": "MADDE",
    "gecici": "GEÇİCİ MADDE",
    "ek": "EK MADDE",
    "ek_kalem": "EK KALEM",
    "paragraf": "PARAGRAF",
}


# ==============================================================================
# 2. YARDIMCI FONKSİYONLAR
# ==============================================================================
def sha256_hesapla(yol: Path) -> str:
    h = hashlib.sha256()
    with open(yol, "rb") as f:
        for blok in iter(lambda: f.read(65536), b""):
            h.update(blok)
    return h.hexdigest()


def token_say(metin: str) -> int:
    if not metin:
        return 0
    if _ENC is not None:
        return len(_ENC.encode(metin))
    # Türkçe mevzuat metinlerinde ortalama ~4.3 karakter = 1 BPE token
    return sum(max(1, round(len(k) / 4.3)) for k in metin.split())


def baglam_etiketi(row: dict, fikra_no: str | None = None) -> str:
    belge = (row.get("belge_kisa_ad") or "").strip()
    ust_yapi = " > ".join(u.strip() for u in (row.get("ust_yapi") or []) if u and u.strip())
    ham_tur = (row.get("birim_turu") or "madde").strip().lower()
    tur_etiket = BIRIM_TURU_ETIKET.get(ham_tur, ham_tur.upper())

    no = str(row.get("madde_no") if row.get("madde_no") is not None else "").strip()
    baslik = (row.get("baslik") or "").strip()

    madde_kismi = f"{tur_etiket} {no}".strip()
    if baslik:
        madde_kismi += f" - {baslik}"
    if fikra_no:
        madde_kismi += f" | Fıkra {fikra_no}"

    return " | ".join(p for p in (belge, ust_yapi, madde_kismi) if p)


def fikralari_ayikla(row: dict) -> list[tuple[str, str]]:
    """
    JSON'daki 'fikralar' yapısını (dict veya str, alt bentler dahil) eksiksiz çözer.
    Fıkra listesi boşsa veya tek bloksa maddenin ana metnini tek fıkra olarak döndürür.
    """
    ana_metin = (row.get("metin") or "").strip()
    ham_fikralar = row.get("fikralar") or []
    sonuc: list[tuple[str, str]] = []

    for idx, f in enumerate(ham_fikralar, start=1):
        if isinstance(f, dict):
            f_no = str(
                f.get("fikra_no")
                or f.get("no")
                or f.get("numara")
                or idx
            ).strip()
            f_metin = (f.get("metin") or "").strip()

            # Eğer f['metin'] sadece giriş cümlesini tutup bentleri ayrı listede bıraktıysa ekle
            bentler = f.get("bentler") or []
            if bentler:
                eklenecek_bentler = []
                for b in bentler:
                    b_metin = (b.get("metin") if isinstance(b, dict) else str(b)).strip()
                    if b_metin and b_metin not in f_metin:
                        eklenecek_bentler.append(b_metin)
                if eklenecek_bentler:
                    f_metin = f"{f_metin}\n" + "\n".join(eklenecek_bentler)
                    f_metin = f_metin.strip()
        else:
            f_no = str(idx)
            f_metin = str(f).strip()

        if f_metin:
            sonuc.append((f_no, f_metin))

    if not sonuc and ana_metin:
        sonuc.append(("1", ana_metin))

    return sonuc


def chunk_kaydi_olustur(
    row: dict,
    chunk_id: str,
    strateji: str,
    metin: str,
    birim_idler: list[str] | None = None,
    fikra_no: str | None = None,
) -> dict:
    idler = birim_idler or [row["birim_id"]]
    return {
        "chunk_id": chunk_id,
        "strateji": strateji,
        "birim_id": row["birim_id"],
        "birim_idler": idler,
        "kisi": row["kisi"],
        "belge_kod": row["birim_id"].split("#")[0],
        "belge_kisa_ad": row.get("belge_kisa_ad"),
        "birim_turu": row.get("birim_turu"),
        "madde_no": row.get("madde_no"),
        "fikra_no": fikra_no,
        "baslik": row.get("baslik"),
        "ust_yapi": row.get("ust_yapi") or [],
        "sayfa_baslangic": row.get("sayfa_baslangic"),
        "sayfa_bitis": row.get("sayfa_bitis"),
        "ic_atiflar": row.get("ic_atiflar") or [],
        "karakter_sayisi": len(metin),
        "token_sayisi": token_say(metin),
        "metin": metin,
    }


def jsonl_yaz(yol: Path, kayitlar: list[dict]) -> None:
    with open(yol, "w", encoding="utf-8") as f:
        for k in kayitlar:
            f.write(json.dumps(k, ensure_ascii=False) + "\n")


# ==============================================================================
# 3. ADIM 1: GITHUB'DAN GÜVENLİ KOPYALAMA, DOĞRULAMA VE BİRLEŞTİRME
# ==============================================================================
tum_kayitlar: list[dict] = []
aktif_kayitlar: list[dict] = []
gorulen_birim_idler: set[str] = set()

print("=" * 84)
print("1. KAYNAK KOPYALAMA VE BİRLEŞTİRME KONTROLÜ")
print("=" * 84)

for kisi in ["kenan", "eren"]:
    kaynak = GITHUB_KORPUS / kisi / "maddeler.jsonl"
    if not kaynak.exists():
        raise FileNotFoundError(f"Kaynak dosya bulunamadı: {kaynak}")

    hedef = HAM_DIR / f"{kisi}_maddeler.jsonl"
    shutil.copy2(kaynak, hedef)

    if sha256_hesapla(kaynak) != sha256_hesapla(hedef):
        raise RuntimeError(f"SHA-256 doğrulama hatası: {hedef}")

    kisi_toplam = 0
    kisi_aktif = 0
    with open(hedef, "r", encoding="utf-8") as f:
        for satir_no, line in enumerate(f, start=1):
            if not line.strip():
                continue
            row = json.loads(line)
            row["kisi"] = kisi
            tum_kayitlar.append(row)
            kisi_toplam += 1

            # Mülga maddeleri ve yalnızca bölüm başlığı taşıyan satırları ayıkla
            if row.get("mulga") is True:
                continue
            if (row.get("birim_turu") or "").strip().lower() in ("giris", "ek_bolum"):
                continue
            if not (row.get("metin") or "").strip():
                continue

            bid = row["birim_id"]
            if bid in gorulen_birim_idler:
                raise ValueError(f"Tekrarlayan birim_id tespit edildi ({kisi}:{satir_no}): {bid}")
            gorulen_birim_idler.add(bid)

            aktif_kayitlar.append(row)
            kisi_aktif += 1

    print(f"  - {kisi.upper():<6}: Kopyalandı (SHA-256 OK) | Toplam={kisi_toplam:>3} | Aktif={kisi_aktif:>3}")

jsonl_yaz(ISLENMIS_DIR / "birlesik_maddeler.jsonl", tum_kayitlar)
jsonl_yaz(ISLENMIS_DIR / "aktif_maddeler.jsonl", aktif_kayitlar)
print(f"  - BİRLEŞİK HAVUZ: Toplam={len(tum_kayitlar)} | Aktif Hukuki Birim={len(aktif_kayitlar)}")


# ==============================================================================
# 4. STRATEJİ 1: MADDE BAZLI PARÇALAMA
# ==============================================================================
chunks_madde: list[dict] = []
for r in aktif_kayitlar:
    etiket = baglam_etiketi(r)
    metin = f"[{etiket}]\n{(r.get('metin') or '').strip()}"
    cid = f"{r['birim_id']}#madde"
    chunks_madde.append(chunk_kaydi_olustur(r, cid, "madde_bazli", metin))


# ==============================================================================
# 5. STRATEJİ 2: FIKRA BAZLI PARÇALAMA
# ==============================================================================
chunks_fikra: list[dict] = []
for r in aktif_kayitlar:
    fikralar = fikralari_ayikla(r)
    for idx, (f_no, f_metin) in enumerate(fikralar, start=1):
        etiket = baglam_etiketi(r, fikra_no=f_no)
        metin = f"[{etiket}]\n{f_metin}"
        # Aynı madde içinde aynı fıkra numarası tekrarlarsa benzersiz ID üret
        cid = f"{r['birim_id']}#fikra_{f_no}_{idx}"
        chunks_fikra.append(chunk_kaydi_olustur(r, cid, "fikra_bazli", metin, fikra_no=f_no))


# ==============================================================================
# 6. STRATEJİ 3: SABİT 500 TOKEN (50 TOKEN ÖRTÜŞMELİ, BELGE AKIŞI)
# ==============================================================================
chunks_sabit_500: list[dict] = []
belge_gruplari: dict[str, list[dict]] = defaultdict(list)
for r in aktif_kayitlar:
    belge_gruplari[r["birim_id"].split("#")[0]].append(r)

for belge_kod, satirlar in belge_gruplari.items():
    bloklar: list[str] = []
    araliklar: list[tuple[int, int, dict]] = []
    imlec = 0

    for r in satirlar:
        blok = f"[{baglam_etiketi(r)}]\n{(r.get('metin') or '').strip()}\n\n"
        bloklar.append(blok)
        araliklar.append((imlec, imlec + len(blok), r))
        imlec += len(blok)

    tam_belge = "".join(bloklar)

    # Boşlukları koruyarak kelime parçaları ve token ağırlıkları çıkar
    parcalar: list[tuple[str, int, int, int]] = []
    for m in re.finditer(r"\S+\s*", tam_belge):
        p_str = m.group(0)
        parcalar.append((p_str, token_say(p_str), m.start(), m.end()))

    bas_idx = 0
    chunk_sira = 1
    while bas_idx < len(parcalar):
        top_tok = 0
        bit_idx = bas_idx
        while bit_idx < len(parcalar) and (
            top_tok + parcalar[bit_idx][1] <= HEDEF_TOKEN or bit_idx == bas_idx
        ):
            top_tok += parcalar[bit_idx][1]
            bit_idx += 1

        secilen = parcalar[bas_idx:bit_idx]
        chunk_metin = "".join(x[0] for x in secilen).strip()
        c_start = secilen[0][2]
        c_end = secilen[-1][3]

        kapsanan_rowlar = [
            r for (a_start, a_end, r) in araliklar if a_end > c_start and a_start < c_end
        ]
        ana_row = kapsanan_rowlar[0] if kapsanan_rowlar else satirlar[0]
        birim_idler = list(dict.fromkeys(r["birim_id"] for r in kapsanan_rowlar))

        cid = f"{belge_kod}#sabit500_{chunk_sira}"
        chunks_sabit_500.append(
            chunk_kaydi_olustur(ana_row, cid, "sabit_500_token", chunk_metin, birim_idler=birim_idler)
        )
        chunk_sira += 1

        if bit_idx >= len(parcalar):
            break

        # 50 token geri giderek sonraki pencerenin başlangıcını belirle (sonsuz döngü korumalı)
        geri_tok = 0
        yeni_bas = bit_idx
        while yeni_bas > bas_idx + 1 and geri_tok < OVERLAP_TOKEN:
            yeni_bas -= 1
            geri_tok += parcalar[yeni_bas][1]
        bas_idx = max(bas_idx + 1, yeni_bas)


# ==============================================================================
# 7. BÜTÜNLÜK DOĞRULAMASI, KAYIT VE ÖZET TABLO
# ==============================================================================
def dogrula_ve_kaydet(ad: str, yol: Path, liste: list[dict]) -> dict:
    # 1) Benzersiz chunk_id kontrolü
    idler = [x["chunk_id"] for x in liste]
    if len(idler) != len(set(idler)):
        raise ValueError(f"[{ad}] Tekrarlayan chunk_id bulundu!")

    # 2) Boş metin kontrolü
    if any(not x["metin"].strip() for x in liste):
        raise ValueError(f"[{ad}] Boş metin içeren chunk bulundu!")

    # 3) 527 aktif birimin tamamının temsil edildiğini doğrula
    kapsanan_birimler = {bid for x in liste for bid in x["birim_idler"]}
    eksik_birimler = gorulen_birim_idler - kapsanan_birimler
    if eksik_birimler:
        raise ValueError(f"[{ad}] Eksik kalan aktif birim sayısı: {len(eksik_birimler)}")

    jsonl_yaz(yol, liste)
    toklar = [x["token_sayisi"] for x in liste]
    karlar = [x["karakter_sayisi"] for x in liste]
    return {
        "strateji": ad,
        "dosya": yol.name,
        "chunk_sayisi": len(liste),
        "ort_token": round(sum(toklar) / len(toklar), 1),
        "min_token": min(toklar),
        "maks_token": max(toklar),
        "ort_karakter": round(sum(karlar) / len(karlar), 1),
        "kapsanan_aktif_birim": len(kapsanan_birimler),
    }


stratejiler = [
    ("madde_bazli", CHUNKS_DIR / "chunks_madde.jsonl", chunks_madde),
    ("fikra_bazli", CHUNKS_DIR / "chunks_fikra.jsonl", chunks_fikra),
    ("sabit_500_token", CHUNKS_DIR / "chunks_sabit_500.jsonl", chunks_sabit_500),
]

sayac_bilgi = "tiktoken (cl100k_base)" if _ENC else "BPE kalibre token sayacı"
print("\n" + "=" * 84)
print(f"2. PARÇALAMA SONUÇLARI (Token Sayıcı: {sayac_bilgi})")
print("=" * 84)
print(f"{'Strateji':<18} | {'Chunk':>6} | {'Ort.Tok':>7} | {'Min.Tok':>7} | {'Maks.Tok':>8} | {'Kapsam':>8}")
print("-" * 84)

ozet_rapor = {
    "token_sayici": sayac_bilgi,
    "toplam_ham_kayit": len(tum_kayitlar),
    "aktif_birim_sayisi": len(aktif_kayitlar),
    "stratejiler": [],
}

for ad, yol, liste in stratejiler:
    istatistik = dogrula_ve_kaydet(ad, yol, liste)
    ozet_rapor["stratejiler"].append(istatistik)
    print(
        f"{ad:<18} | {istatistik['chunk_sayisi']:>6} | {istatistik['ort_token']:>7.1f} | "
        f"{istatistik['min_token']:>7} | {istatistik['maks_token']:>8} | "
        f"{istatistik['kapsanan_aktif_birim']}/{len(aktif_kayitlar)}"
    )

with open(ISLENMIS_DIR / "parcalama_ozeti.json", "w", encoding="utf-8") as f:
    json.dump(ozet_rapor, f, ensure_ascii=False, indent=2)

print("=" * 84)
print(f"Tüm chunk dosyaları doğrulandı ve kaydedildi: {CHUNKS_DIR}")
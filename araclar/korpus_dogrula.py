# -*- coding: utf-8 -*-
"""
Faz 2.1 / 2.4 - Yapisal korpus veri butunlugu kontrolleri.

Kullanim:
    py -X utf8 -I araclar/korpus_dogrula.py --kisi eren

Girdi : korpus/<kisi>/maddeler.jsonl, metin/*.txt, metin/*.dipnotlar.json, pdf/*.pdf, (varsa) belgeler.json
Cikti : korpus/<kisi>/dogrulama_raporu.md   (ve ekrana ozet)
Cikis kodu: HATA varsa 1, yoksa 0 (UYARI'lar cikis kodunu etkilemez).
"""
import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

PROJE_KOK = Path(__file__).resolve().parent.parent
MADDE_TURLERI = ("madde", "gecici", "ek", "mukerrer")
ISARET_RE = re.compile(r"\s*<<<SAYFA (\d+)>>>\s*")
# korpus_olustur.py ile ayni madde etiketi deseni (bagimsiz calissin diye kopyalandi)
MADDE_RE = re.compile(
    r"^\s*(?:(?:Geçici|GEÇİCİ|Ek|EK|Mükerrer|MÜKERRER)\s+)?(?:Madde|MADDE)\s+\d{1,4}(?:\s*/\s*[A-ZÇĞİÖŞÜa-zçğıöşü])?"
    r"\s*(?:\(?\s*(?:Mükerrer|MÜKERRER|mükerrer)\s*\)?)?\s*(?:[—–−‐-]+|\.(?!\d))"
)


SIRA_SOZ = {k: i for i, k in enumerate(
    ["birinci", "ikinci", "üçüncü", "dördüncü", "beşinci", "altıncı", "yedinci", "sekizinci", "dokuzuncu", "onuncu",
     "onbirinci", "onikinci", "onüçüncü", "ondördüncü", "onbeşinci", "onaltıncı", "onyedinci", "onsekizinci",
     "ondokuzuncu", "yirminci"], 1)}
FIKRA_IBARE_RE = re.compile(
    r"^\s*\((?:Değişik|Ek|Mülga|İptal)\s+(?P<sira>[a-zçğıöşü]+)\s+fıkra\b", re.IGNORECASE)


SATIR_SONU_RE = re.compile(r"[a-zçğıöşü,;]\n[a-zçğıöşü]")
SATIR_SONU_BENT_DISI_RE = re.compile(r"[a-zçğıöşü,;]\n(?![a-zçğıöşü]{1,2}\)\s|\d{1,2}\)\s)[a-zçğıöşü]")


def sha256_dosya(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def no_anahtar(no):
    m = re.match(r"(\d+)(?:/([A-Za-zÇĞİÖŞÜçğıöşü]))?", no or "")
    if not m:
        return None
    return (int(m.group(1)), m.group(2) or "")


def sayfa_sayisi(pdf):
    try:
        import pymupdf
        with pymupdf.open(pdf) as d:
            return d.page_count
    except Exception:
        return None


def belgeler_json(kisi_dizin):
    yol = kisi_dizin / "belgeler.json"
    if not yol.exists():
        return None
    veri = json.loads(yol.read_text(encoding="utf-8"))
    if isinstance(veri, dict):
        for k in ("belgeler", "documents", "kayitlar"):
            if isinstance(veri.get(k), list):
                veri = veri[k]
                break
        else:
            veri = [dict(v, belge_id=v.get("belge_id", k)) for k, v in veri.items() if isinstance(v, dict)]
    return [x for x in veri if isinstance(x, dict)]


def main():
    ap = argparse.ArgumentParser(description="Yapisal korpus dogrulama")
    ap.add_argument("--kisi", required=True)
    ap.add_argument("--korpus-kok", default=str(PROJE_KOK / "korpus"))
    args = ap.parse_args()
    kisi_dizin = Path(args.korpus_kok) / args.kisi
    jsonl = kisi_dizin / "maddeler.jsonl"
    if not jsonl.exists():
        sys.exit(f"HATA: {jsonl} yok; once korpus_olustur.py calistirin")

    birimler = [json.loads(s) for s in jsonl.read_text(encoding="utf-8").splitlines() if s.strip()]
    belgeye_gore = collections.OrderedDict()
    for b in birimler:
        belgeye_gore.setdefault(b["belge_id"], []).append(b)

    hatalar, uyarilar = [], []
    rapor = ["# Doğrulama raporu", "", f"Kişi/klasör: `{args.kisi}` — `araclar/korpus_dogrula.py`", ""]
    ozet_tablo = ["| Belge | Birim | Madde | Atlanan no | Boş birim | Sayfa hatası | Kayıp metin % | Dipnot (ref'siz) | SHA256 |",
                  "|---|---:|---:|---|---:|---:|---:|---:|---|"]
    detay = []

    # 1) birim_id benzersizligi (tum korpus)
    say = collections.Counter(b["birim_id"] for b in birimler)
    yinelenen = [k for k, v in say.items() if v > 1]
    if yinelenen:
        hatalar.append(f"Yinelenen birim_id: {yinelenen}")
    zorunlu = ["birim_id", "belge_id", "madde_no", "madde_turu", "baslik", "ust_yapi", "metin", "fikralar",
               "sayfa_baslangic", "sayfa_bitis", "mulga", "dipnotlar", "karakter_sayisi", "kelime_sayisi", "ic_atiflar"]
    eksik_alan = [(b["birim_id"], [k for k in zorunlu if k not in b]) for b in birimler]
    eksik_alan = [x for x in eksik_alan if x[1]]
    if eksik_alan:
        hatalar.append(f"Zorunlu alanı eksik birimler: {eksik_alan[:10]}")

    meta = belgeler_json(kisi_dizin)
    meta_soz = {}
    if meta is not None:
        for m in meta:
            for k in ("belge_id", "dosya", "dosya_adi", "pdf"):
                if isinstance(m.get(k), str):
                    meta_soz[Path(m[k]).stem] = m

    # kaynak dosyalar: pdf/*.pdf (korpusta:false haric) + belgeler.json'daki korpusta:true .docx kayitlari
    korpus_disi = {k for k, m in meta_soz.items() if m.get("korpusta") is False}
    pdfler = {p.stem: p for p in (kisi_dizin / "pdf").glob("*.pdf") if p.stem not in korpus_disi}
    if korpus_disi & {p.stem for p in (kisi_dizin / "pdf").glob("*.pdf")}:
        uyarilar.append(f"pdf/ klasöründe korpusta:false işaretli PDF var (işlenmedi): "
                        f"{sorted(korpus_disi & {p.stem for p in (kisi_dizin / 'pdf').glob('*.pdf')})}")
    if meta is not None:
        for m in meta:
            if m.get("korpusta") is False:
                continue
            bid = m.get("belge_id") or Path(str(m.get("dosya", ""))).stem
            dosya = str(m.get("dosya", ""))
            if bid and bid not in pdfler:
                if dosya.lower().endswith(".docx") and (kisi_dizin / dosya).exists():
                    pdfler[bid] = kisi_dizin / dosya
                else:
                    uyarilar.append(f"belgeler.json'da korpusta olan ama kaynak dosyası bulunamayan/desteklenmeyen kayıt: "
                                    f"{bid} ({dosya})")
    islenmemis = sorted(set(pdfler) - set(belgeye_gore))
    if islenmemis:
        hatalar.append(f"maddeler.jsonl'de olmayan kaynak belgeler (korpus_olustur yeniden çalıştırılmalı): {islenmemis}")
    pdfsiz = sorted(set(belgeye_gore) - set(pdfler))
    if pdfsiz:
        hatalar.append(f"maddeler.jsonl'de olup kaynağı olmayan ya da korpus dışı belgeler: {pdfsiz}")

    for belge_id, bl in belgeye_gore.items():
        d = [f"## {belge_id}", ""]
        pdf = pdfler.get(belge_id)
        if pdf is not None and pdf.suffix.lower() == ".docx":
            npage = 1  # DOCX: sayfa bilgisi yok, tum birimler sayfa 1
        else:
            npage = sayfa_sayisi(pdf) if pdf else None

        # 2) numara sirasi / atlanan numaralar
        atlanan_ozet = []
        for tur in MADDE_TURLERI:
            nolar = [no_anahtar(b["madde_no"]) for b in bl if b["madde_turu"] == tur]
            nolar = [n for n in nolar if n]
            if not nolar:
                continue
            ana = [n[0] for n in nolar]
            sirasiz = [(a, b) for a, b in zip(nolar, nolar[1:]) if b <= a]
            if sirasiz:
                hatalar.append(f"{belge_id}: {tur} numaraları sıralı değil: {sirasiz[:5]}")
            tekrar = [k for k, v in collections.Counter(nolar).items() if v > 1]
            if tekrar:
                hatalar.append(f"{belge_id}: {tur} numarası tekrar ediyor: {tekrar}")
            beklenen = set(range(1, max(ana) + 1))
            eksik = sorted(beklenen - set(ana))
            if eksik:
                atlanan_ozet.append(f"{tur}: {eksik}")
                uyarilar.append(f"{belge_id}: atlanan {tur} numaraları {eksik} (mülga/çıkarılmış olabilir; PDF'ten kontrol edin)")
            ekli = [f"{a}/{b}" for (a, b) in nolar if b]
            d.append(f"- {tur}: {len(nolar)} birim, {min(ana)}–{max(ana)}" + (f"; ara (ek) maddeler: {ekli}" if ekli else "")
                     + (f"; **atlanan:** {eksik}" if eksik else "; atlanan yok"))
        mulga = [b["birim_id"].split("#")[1] for b in bl if b.get("mulga")]
        d.append(f"- Mülga birimler ({len(mulga)}): {mulga}")

        # 3) bos birimler
        bos = []
        for b in bl:
            govde = b["metin"]
            if b["madde_turu"] in MADDE_TURLERI:
                govde = MADDE_RE.sub("", govde, count=1)
            if not norm(govde):
                bos.append(b["birim_id"])
        if bos:
            hatalar.append(f"{belge_id}: boş metinli birimler: {bos}")
        fikrasiz = [b["birim_id"].split("#")[1] for b in bl if b["madde_turu"] in MADDE_TURLERI and not b["mulga"] and not b["fikralar"]]
        if fikrasiz:
            uyarilar.append(f"{belge_id}: mülga olmadığı halde fıkrası çıkarılamayan maddeler: {fikrasiz}")
        basliksiz = [b["birim_id"].split("#")[1] for b in bl if b["madde_turu"] == "madde" and not b.get("baslik")]
        if basliksiz:
            uyarilar.append(f"{belge_id}: başlığı bulunamayan (normal) maddeler: {basliksiz}")

        # 4) sayfa araliklari
        sayfa_hata = []
        onceki = 0
        for b in bl:
            s1, s2 = b.get("sayfa_baslangic"), b.get("sayfa_bitis")
            if not isinstance(s1, int) or not isinstance(s2, int) or s1 < 1 or s2 < s1 or (npage and s2 > npage):
                sayfa_hata.append(f"{b['birim_id']}: {s1}-{s2}")
                continue
            if s1 < onceki:
                sayfa_hata.append(f"{b['birim_id']}: başlangıç sayfası ({s1}) önceki birimden ({onceki}) küçük")
            onceki = s1
            for f in b.get("fikralar", []):
                if not (s1 <= f["sayfa_baslangic"] <= f["sayfa_bitis"] <= s2):
                    sayfa_hata.append(f"{b['birim_id']} fıkra {f['sira']}: {f['sayfa_baslangic']}-{f['sayfa_bitis']} birim aralığı ({s1}-{s2}) dışında")
            ofs = b.get("sayfa_ofsetleri") or []
            if ofs and ([o for o, _ in ofs] != sorted(o for o, _ in ofs) or any(o > len(b["metin"]) for o, _ in ofs)):
                sayfa_hata.append(f"{b['birim_id']}: sayfa_ofsetleri tutarsız")
        if sayfa_hata:
            hatalar.extend(f"{belge_id}: sayfa: {x}" for x in sayfa_hata)

        # 5) fikra metinleri birim metninde mi; madde etiketi kacirilmis mi
        fikra_disi = []
        gizli_madde = []
        nb = norm
        for b in bl:
            bm = nb(b["metin"])
            for f in b.get("fikralar", []):
                if nb(f["metin"]) not in bm:
                    fikra_disi.append(f"{b['birim_id']}/{f['sira']}")
            for satir in b["metin"].split("\n")[1:]:
                if MADDE_RE.match(satir):
                    gizli_madde.append(f"{b['birim_id']}: {satir[:60]}")
        # 5b) capraz kontrol: "(Değişik üçüncü fıkra: ...)" gibi ibarelerdeki sira, ayristirilan fikra sirasiyla tutarli mi
        sira_uyusmaz, sira_kontrol = [], 0
        for b in bl:
            for f in b.get("fikralar", []):
                for ic_satir in f["metin"].split("\n")[1:]:
                    mi = FIKRA_IBARE_RE.match(ic_satir)
                    if mi and SIRA_SOZ.get(mi.group("sira").lower()):
                        sira_uyusmaz.append(f"{b['birim_id'].split('#')[1]}: fıkra {f['no']} içinde '{mi.group('sira')} fıkra' ile başlayan paragraf (bölünmemiş fıkra?)")
                m = FIKRA_IBARE_RE.match(f["metin"])
                if not m:
                    continue
                sira_kontrol += 1
                beklenen = SIRA_SOZ.get(m.group("sira").lower())
                if beklenen and str(beklenen) != str(f["no"]):
                    sira_uyusmaz.append(f"{b['birim_id'].split('#')[1]}: ibare '{m.group('sira')} fıkra' ama fıkra no={f['no']}")
        d.append(f"- Fıkra sırası çapraz kontrolü (değişiklik ibaresindeki sıra numarasıyla): {sira_kontrol} fıkra kontrol edildi, {len(sira_uyusmaz)} uyumsuz")
        if sira_uyusmaz:
            uyarilar.append(f"{belge_id}: fıkra sırası değişiklik ibaresiyle uyuşmuyor (fıkra bölme hatası olabilir): {sira_uyusmaz[:10]}")
        if fikra_disi:
            hatalar.append(f"{belge_id}: birim metninde bulunmayan fıkra metinleri: {fikra_disi[:10]}")
        if gizli_madde:
            uyarilar.append(f"{belge_id}: birim içinde madde etiketiyle başlayan satır (bölünmemiş madde olabilir): {gizli_madde[:10]}")

        # 5c) paragraf ici satir sonu: kucuk harf/virgul/noktali virgulden sonra satir sonu ve kucuk harf
        satir_sonu = [b["birim_id"] for b in bl
                      if SATIR_SONU_RE.search(b["metin"]) or any(SATIR_SONU_RE.search(f["metin"]) for f in b.get("fikralar", []))]
        bent_disi = [b["birim_id"] for b in bl
                     if SATIR_SONU_BENT_DISI_RE.search(b["metin"]) or any(SATIR_SONU_BENT_DISI_RE.search(f["metin"]) for f in b.get("fikralar", []))]
        d.append(f"- Paragraf içi satır sonu şüphesi (`[a-zçğıöşü,;]\\n[a-zçğıöşü]`): {len(satir_sonu)} birim; "
                 f"bunlardan bent başı (a), b), 1) …) olmayan: {len(bent_disi)}")
        if satir_sonu:
            uyarilar.append(f"{belge_id}: paragraf içi satır sonu deseni {len(satir_sonu)} birimde "
                            f"(bent başı olmayan: {len(bent_disi)} {bent_disi[:5]}); bent başlarından önceki satır sonları meşrudur")
        # 6) kayip metin: metin/<belge>.txt satirlari birimlere dagitilmis mi
        txt = kisi_dizin / "metin" / f"{belge_id}.txt"
        kayip_yuzde = None
        if txt.exists():
            ham = txt.read_text(encoding="utf-8")
            isaretler = [int(x) for x in re.findall(r"<<<SAYFA (\d+)>>>", ham)]
            if isaretler != sorted(isaretler) or len(set(isaretler)) != len(isaretler):
                hatalar.append(f"{belge_id}: metin dosyasındaki sayfa işaretleri sıralı/benzersiz değil")
            if npage and isaretler and max(isaretler) > npage:
                hatalar.append(f"{belge_id}: sayfa işareti PDF sayfa sayısını aşıyor")
            bos_sayfa = sorted(set(range(1, (npage or 0) + 1)) - set(isaretler)) if npage else []
            if bos_sayfa:
                uyarilar.append(f"{belge_id}: metin dosyasında işareti olmayan (metinsiz?) sayfalar: {bos_sayfa}")
            kapsam = "\n".join(
                [nb(b["metin"]) for b in bl] + [nb(b.get("baslik") or "") for b in bl] + [nb(u) for b in bl for u in b.get("ust_yapi", [])]
            )
            toplam = kayip = 0
            kayip_satirlar = []
            for satir in ham.split("\n"):
                satir = nb(ISARET_RE.sub(" ", satir))
                if not satir:
                    continue
                toplam += len(satir)
                if satir in kapsam:
                    continue
                # cok parcali basliklar (or. "KISIM — Ad") icin parca parca dene
                if all(p.strip() in kapsam for p in satir.split(" — ")):
                    continue
                kayip += len(satir)
                kayip_satirlar.append(satir[:100])
            kayip_yuzde = round(100 * kayip / toplam, 3) if toplam else 0.0
            d.append(f"- Kayıp metin: {kayip} / {toplam} karakter (%{kayip_yuzde}); birimlere dağıtılmamış satır sayısı: {len(kayip_satirlar)}")
            if kayip_satirlar:
                (hatalar if kayip_yuzde > 0.1 else uyarilar).append(f"{belge_id}: birimlere dağıtılmamış satırlar (%{kayip_yuzde}): {kayip_satirlar[:5]}")
            # ters yon: birim metni txt'de var mi
            duz = nb(ISARET_RE.sub(" ", ham))
            yabanci = [b["birim_id"] for b in bl if nb(b["metin"])[:200] not in duz]
            if yabanci:
                hatalar.append(f"{belge_id}: metni .txt'de bulunamayan birimler: {yabanci[:10]}")
        else:
            hatalar.append(f"{belge_id}: metin dosyası yok: {txt}")

        # 7) dipnotlar
        dn_yol = kisi_dizin / "metin" / f"{belge_id}.dipnotlar.json"
        refsiz = []
        if dn_yol.exists():
            tum_dn = json.loads(dn_yol.read_text(encoding="utf-8"))
            dn = [x for x in tum_dn if x.get("tur", "dipnot") == "dipnot"]
            sn = [x for x in tum_dn if x.get("tur") == "sonnot"]
            if sn:
                sn_refli = {x["no"] for bb in bl for x in bb.get("dipnotlar", []) if x.get("tur") == "sonnot"}
                d.append(f"- Son not (mevzuat.gov.tr): {len(sn)}; metinde atfı bulunan: {sorted(sn_refli)}")
            nos = [x["no"] for x in dn if x.get("no") is not None]
            refli = {x["no"] for bb in bl for x in bb.get("dipnotlar", []) if x.get("tur", "dipnot") == "dipnot"}
            refsiz = sorted(set(nos) - refli)
            eslesmeyen = sorted({x["no"] for b in bl for x in b.get("dipnotlar", []) if x.get("metin") is None})
            numarasiz = sum(1 for x in dn if x.get("no") is None)
            if nos and sorted(nos) != list(range(min(nos), max(nos) + 1)):
                uyarilar.append(f"{belge_id}: dipnot numaraları ardışık değil: eksik {sorted(set(range(min(nos), max(nos)+1)) - set(nos))}")
            if refsiz:
                uyarilar.append(f"{belge_id}: metinde atfı bulunamayan dipnotlar: {refsiz}")
            if eslesmeyen:
                uyarilar.append(f"{belge_id}: metni bulunamayan dipnot atıfları: {eslesmeyen}")
            if numarasiz:
                uyarilar.append(f"{belge_id}: numarası okunamayan {numarasiz} dipnot parçası")
            d.append(f"- Dipnot: {len(dn)}; birimlere bağlanan: {len(refli)}; atıfsız: {refsiz}; metni bulunamayan atıf: {eslesmeyen}")

        # 8) sha256
        sha_durum = "belgeler.json yok"
        if meta is not None:
            m = meta_soz.get(belge_id)
            if not m:
                sha_durum = "kayıt yok"
                uyarilar.append(f"{belge_id}: belgeler.json'da kaydı yok")
            elif not m.get("sha256"):
                sha_durum = "sha256 alanı yok"
                uyarilar.append(f"{belge_id}: belgeler.json kaydında sha256 yok")
            elif pdf is None:
                sha_durum = "kaynak dosya yok"
            else:
                gercek = sha256_dosya(pdf)
                if gercek.lower() == str(m["sha256"]).lower():
                    sha_durum = "eşleşiyor"
                else:
                    sha_durum = "**UYUŞMUYOR**"
                    hatalar.append(f"{belge_id}: PDF sha256 belgeler.json ile uyuşmuyor ({gercek[:12]}… ≠ {str(m['sha256'])[:12]}…)")
            if m and m.get("sayfa_sayisi") and npage and int(m["sayfa_sayisi"]) != npage:
                uyarilar.append(f"{belge_id}: belgeler.json sayfa_sayisi ({m['sayfa_sayisi']}) ≠ PDF ({npage})")
        d.append(f"- Kaynak dosya sha256: {sha_durum}")
        d.append("")

        nmadde = sum(1 for b in bl if b["madde_turu"] in MADDE_TURLERI)
        ozet_tablo.append(f"| {belge_id} | {len(bl)} | {nmadde} | {'; '.join(atlanan_ozet) or '—'} | {len(bos)} | {len(sayfa_hata)} | "
                          f"{kayip_yuzde if kayip_yuzde is not None else '?'} | {len(refsiz)} | {sha_durum} |")
        detay.extend(d)

    rapor += ["## Özet", "", f"- Birim: {len(birimler)}, belge: {len(belgeye_gore)}, kaynak dosya: {len(pdfler)} "
              f"(PDF {sum(1 for x in pdfler.values() if x.suffix.lower() == '.pdf')}, DOCX {sum(1 for x in pdfler.values() if x.suffix.lower() == '.docx')})",
              f"- birim_id benzersiz: {'evet' if not yinelenen else 'HAYIR'}",
              f"- **HATA: {len(hatalar)}**, UYARI: {len(uyarilar)}", ""] + ozet_tablo + [""]
    rapor += ["## Hatalar", ""] + ([f"- {h}" for h in hatalar] or ["- yok"]) + [""]
    rapor += ["## Uyarılar", ""] + ([f"- {u}" for u in uyarilar] or ["- yok"]) + [""]
    rapor += ["## Belge ayrıntıları", ""] + detay
    (kisi_dizin / "dogrulama_raporu.md").write_text("\n".join(rapor), encoding="utf-8")
    print("\n".join(ozet_tablo))
    print(f"HATA: {len(hatalar)}  UYARI: {len(uyarilar)}  -> {kisi_dizin / 'dogrulama_raporu.md'}")
    for h in hatalar:
        print("  HATA:", h[:300])
    for u in uyarilar:
        print("  UYARI:", u[:300])
    sys.exit(1 if hatalar else 0)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
Faz 2.1 - Yapisal korpus olusturma.

Kullanim:
    py -X utf8 -I araclar/korpus_olustur.py --kisi eren
    py -X utf8 -I araclar/korpus_olustur.py --kisi kenan --belge 5411_bankacilik_kanunu

Girdi : korpus/<kisi>/pdf/*.pdf   (opsiyonel: korpus/<kisi>/belgeler.json)
Cikti : korpus/<kisi>/metin/<belge_id>.txt              temiz tam metin + <<<SAYFA n>>> isaretleri
        korpus/<kisi>/metin/<belge_id>.dipnotlar.json   sayfa dipnotlari (degisiklik notlari)
        korpus/<kisi>/maddeler.jsonl                    her satir bir yapisal birim (madde/gecici/ek/giris/...)
        korpus/<kisi>/istatistik.json, istatistik.md     korpus istatistikleri

Bu betik CHUNKING yapmaz; chunking stratejileri (Faz 4) bu yapisal ciktinin uzerinden uretilir.
"""
import argparse
import collections
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path

import pymupdf

PROJE_KOK = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Yardimcilar
# ---------------------------------------------------------------------------
_TR_UPPER = str.maketrans({"i": "İ", "ı": "I"})
_TR_LOWER = str.maketrans({"İ": "i", "I": "ı"})


def tr_upper(s):
    return s.translate(_TR_UPPER).upper()


def tr_lower(s):
    return s.translate(_TR_LOWER).lower()


def kelime_say(s):
    return len(re.findall(r"\S+", s))


def sha256_dosya(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def bold_mu(span):
    return bool(span["flags"] & 16) or "bold" in span["font"].lower()


SAYFA_ISARET = "<<<SAYFA {}>>>"
TIRE = "—–−‐-"  # tire karakter sinifinin sonunda olmali

# Madde basligi (etiketi) - tum varyasyonlar:
#   Madde 1 —   MADDE 1 –   MADDE 1-   Geçici Madde 3 —   GEÇİCİ MADDE 3 –   Ek Madde 1
#   Madde 66/A –   Mükerrer Madde 12 –   Madde 12 (Mükerrer) –   Madde 129 —.(Değişik...)
MADDE_RE = re.compile(
    r"^\s*(?P<on>(?:Geçici|GEÇİCİ|Gecici|GECICI|Ek|EK|Mükerrer|MÜKERRER)\s+)?"
    r"(?:Madde|MADDE)\s+(?P<no>\d{1,4}(?:\s*/\s*[A-ZÇĞİÖŞÜa-zçğıöşü])?)"
    r"\s*(?P<muk>\(?\s*(?:Mükerrer|MÜKERRER|mükerrer)\s*\)?)?"
    r"\s*(?:[" + TIRE + r"]+\s*\.?|\.(?!\d))\s*"
)
# Kisim/bolum basliklari
SEVIYE_RE = re.compile(
    r"^(?:[A-ZÇĞİÖŞÜÂÎÛ]+\s*){1,3}(KİTAP|KISIM|ALT\s*BÖLÜM|BÖLÜM)\s*$"
)
SEVIYE_SIRA = {"KİTAP": 0, "KISIM": 1, "BÖLÜM": 2, "ALTBÖLÜM": 3}
# Degisiklik ibareleri: (Değişik:...), (Ek:...), (Mülga ...), (İptal ...), (Başlığı ile birlikte değişik ...)
DEGISIKLIK_RE = re.compile(
    r"\((?:\s*)(?:Değişik|Ek|Mülga|İptal|Başlığı ile [Bb]irlikte|Yeniden düzenle|Değişen|Ek cümle|Ek fıkra|Ek bent)[^()]*\)"
)
SADECE_DEGISIKLIK_RE = re.compile(
    r"^\s*\.?\s*(?:" + DEGISIKLIK_RE.pattern + r"\s*)+$"
)
MULGA_MADDE_RE = re.compile(
    r"^\s*\.?\s*\((?:[^()]*?\b(?:Başlığı ile [Bb]irlikte )?[Mm]ülga\b)\s*[^()]*\)\s*(?:\((?:…|\.\.\.)\)\s*)?\.?\s*$"
)
SONNOT_REF_RE = re.compile(r"(?:" + DEGISIKLIK_RE.pattern + r")\s*\((?P<sn>\d{1,3})\)")
BENT_RE = re.compile(r"^\(?(?P<b>[a-zçğıöşü]{1,2}|[A-ZÇĞİÖŞÜ])\)\s")
ALT_BENT_RE = re.compile(r"^\(?(?P<b>\d{1,2})\)\s")
NUMARALI_FIKRA_RE = re.compile(r"^(?:" + DEGISIKLIK_RE.pattern + r"\s*)*\((?P<n>\d{1,3})\)\s*")
UST_HARF_FIKRA_RE = re.compile(r"^(?P<n>[A-ZÇĞİÖŞÜ])\)\s")
CUMLE_SONU_YAPISAL_RE = re.compile(r"[.:;,!?)]\s*$")
YAPISAL_BAS_RE = re.compile(
    r"^(?:\(\d{1,3}\)\s|\(?[a-zçğıöşüA-ZÇĞİÖŞÜ]\)\s|\d{1,3}\s*[-–.)]\s|[-–•]\s|(?:Geçici|GEÇİCİ|Ek|EK)?\s*(?:Madde|MADDE)\s+\d)")
WEB_ARTIFAKT_RE = re.compile(
    r"^(?:_{3,}|-{5,}|(?:Yönetmeliğin |Tebliğin |Kararın )?[Ee]k(?:i|leri|ini|lerini)\s+(?:görmek\s+)?için\s+tıklayınız\.?)$")
CUMLE_SONU_RE = re.compile(r"(?:[.!?…]|\(…\)|\(\.\.\.\))[\"”’')\]]*\s*$")

# ---------------------------------------------------------------------------
# Ic atiflar (ham, regex)
# ---------------------------------------------------------------------------
_SIRA_EKI = r"\s*['’]?\s*(?:[iıuü]?nc[iıuü]|nci|ncı|ncu|ncü)"
_NO_LISTE = r"(?P<nolar>\d{1,4}(?:/[A-Za-z])?(?:\s*(?:,|ve|ile|veya|ila|-)\s*\d{1,4}(?:/[A-Za-z])?)*)"
MADDE_ATIF_RE = re.compile(
    r"(?P<gecici>[Gg]eçici\s+)?" + _NO_LISTE + _SIRA_EKI + r"\s+(?P<madde>madde\w*)"
    r"(?P<fikra>\s+(?:birinci|ikinci|üçüncü|dördüncü|beşinci|altıncı|yedinci|sekizinci|dokuzuncu|onuncu|"
    r"on\s?birinci|on\s?ikinci|son|\d+\s*['’]?\s*[iıuü]?nc[iıuü])\s+fıkra\w*)?"
    r"(?P<bent>\s+\(\s*[a-zçğıöşüA-Z]{1,2}\s*\)(?:\s*(?:,|ve|ile|veya)\s*\(\s*[a-zçğıöşüA-Z]{1,2}\s*\))*\s+bend\w*)?"
)
KANUN_ATIF_RE = re.compile(
    r"(?:(?P<tarih>\d{1,2}[./]\d{1,2}[./]\d{4})\s+tarihli\s+ve\s+)?"
    r"(?P<no>\d{2,5})\s+sayılı\s+(?P<ad>[^.;:,()]{0,120}?"
    r"(?:Kanun|Kararname|KHK|Yönetmeli|Tebliğ|Karar)[a-zçğıöşüİ’'nu]*)"
)
GECICI_KISA_RE = re.compile(r"[Gg]eçici\s+(?P<no>\d{1,3})(?:/[a-z])?\s+(?:nci|ncı|ncu|ncü|inci|ıncı|uncu|üncü)?\s*madde\w*")


def ic_atiflari_cikar(metin):
    sonuc = []
    kanunlar = [(m.start(), m.end(), m) for m in KANUN_ATIF_RE.finditer(metin)]
    for m in kanunlar:
        sonuc.append({
            "tur": "kanun",
            "ham": m[2].group(0).strip(),
            "kanun_no": m[2].group("no"),
            "tarih": m[2].group("tarih"),
            "baslangic": m[0],
        })
    for m in MADDE_ATIF_RE.finditer(metin):
        nolar = re.findall(r"\d{1,4}(?:/[A-Za-z])?", m.group("nolar"))
        # dis atif mi? hemen oncesinde "... sayili ... Kanununun" varsa
        dis = None
        for (b, e, km) in kanunlar:
            if e <= m.start() and m.start() - e <= 3:
                dis = km.group("no")
        onceki = metin[max(0, m.start() - 25):m.start()]
        kayit = {
            "tur": "gecici_madde" if m.group("gecici") else "madde",
            "ham": m.group(0).strip(),
            "hedef_maddeler": nolar,
            "fikra": (m.group("fikra") or "").strip() or None,
            "bent": (m.group("bent") or "").strip() or None,
            "hedef": ("dis:" + dis) if dis else ("ic" if re.search(r"(?:[Bb]u|[İi]şbu)\s+(?:Kanun|Yönetmelik|Tebliğ|Karar)\w*\s*$", onceki) or not re.search(r"(?:Kanun|Yönetmelik|Tebliğ|Kararname|KHK)\w*\s*$", onceki) else "belirsiz"),
            "baslangic": m.start(),
        }
        sonuc.append(kayit)
    for m in GECICI_KISA_RE.finditer(metin):
        if not any(a["tur"] == "gecici_madde" and a["baslangic"] <= m.start() < a["baslangic"] + len(a["ham"]) + 10 for a in sonuc):
            sonuc.append({"tur": "gecici_madde", "ham": m.group(0).strip(), "hedef_maddeler": [m.group("no")],
                          "fikra": None, "bent": None, "hedef": "ic", "baslangic": m.start()})
    sonuc.sort(key=lambda a: a["baslangic"])
    return sonuc


# ---------------------------------------------------------------------------
# 1) PDF -> satirlar
# ---------------------------------------------------------------------------
class Satir:
    __slots__ = ("sayfa", "x0", "y0", "x1", "y1", "spans", "metin", "refs", "kalin", "bos", "boyut", "tablo")

    def __init__(self, sayfa, bbox, spans):
        self.sayfa = sayfa
        self.x0, self.y0, self.x1, self.y1 = bbox
        self.spans = spans  # list of dict(text,size,flags,font,bbox)
        self.metin = "".join(s["text"] for s in spans)
        self.refs = []
        self.kalin = False
        self.bos = not self.metin.strip()
        self.boyut = 0.0
        self.tablo = None


def ham_satirlar(sayfa, sno):
    """Sayfanin satirlarini (birlestirilmemis) dondurur."""
    satirlar = []
    for b in sayfa.get_text("dict", flags=pymupdf.TEXT_PRESERVE_WHITESPACE)["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"] != ""]
            if not spans:
                continue
            if abs(l["dir"][1]) > 0.1:  # dikey yazi
                continue
            satirlar.append(Satir(sno, l["bbox"], spans))
    satirlar.sort(key=lambda s: (round(s.y1), s.x0))
    return satirlar


def etkin_x0(s):
    """Satirin ilk gorunur karakterinin x konumu. Bazi PDF'lerde ilk satir girintisi geometrik degil,
    satir basindaki bosluk karakterleriyle yapilir ("       (1) ..."); bbox x0 bu durumda girintiyi gostermez."""
    for sp in s.spans:
        t = sp["text"]
        if not t.strip():
            continue
        bas = len(t) - len(t.lstrip())
        if bas and len(t):
            gen = (sp["bbox"][2] - sp["bbox"][0]) / len(t)
            return sp["bbox"][0] + bas * gen
        return sp["bbox"][0]
    return s.x0


def ayni_satirlari_birlestir(satirlar, sno):
    satirlar = sorted(satirlar, key=lambda s: (round(s.y1), s.x0))
    # ayni satirdakileri birlestir (or. "Kanun Numarası" + ": 5411")
    birlesik = []
    for s in satirlar:
        if birlesik:
            p = birlesik[-1]
            ust_ust = min(p.y1, s.y1) - max(p.y0, s.y0)
            if ust_ust > 0.5 * min(p.y1 - p.y0, s.y1 - s.y0) and s.x0 >= p.x1 - 2:
                # ust simge (dipnot no) ayni satirda: yuksekligi kucuk; yine de birlestir
                bosluk = [] if (p.metin.endswith(" ") or s.metin.startswith(" ") or s.x0 - p.x1 < 1.5) else [
                    {"text": " ", "size": p.spans[-1]["size"], "flags": p.spans[-1]["flags"], "font": p.spans[-1]["font"], "bbox": p.spans[-1]["bbox"]}]
                yeni = Satir(sno, (p.x0, min(p.y0, s.y0), max(p.x1, s.x1), max(p.y1, s.y1)), p.spans + bosluk + s.spans)
                birlesik[-1] = yeni
                continue
        birlesik.append(s)
    return birlesik


def govde_boyutu(doc):
    c = collections.Counter()
    for sayfa in doc:
        for b in sayfa.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    c[round(s["size"] * 2) / 2] += len(s["text"].strip())
    return c.most_common(1)[0][0] if c else 12.0


def dipnot_ayiricisi(sayfa, sol_kenar, govde):
    """Word dipnot ayirici cizgisi: sol kenardan baslayan kisa yatay cizgi (sayfanin alt %60'inda)."""
    h = sayfa.rect.height
    w = sayfa.rect.width
    adaylar = []
    try:
        cizimler = sayfa.get_drawings()
    except Exception:
        return None
    for d in cizimler:
        r = d["rect"]
        if r.height <= 2.0 and 40 <= r.width <= w * 0.9 and abs(r.x0 - sol_kenar) <= 15 and r.y0 > h * 0.35:
            adaylar.append(r.y0)
    return sorted(set(round(a, 1) for a in adaylar))


def tablolari_bul(sayfa):
    try:
        if len(sayfa.get_drawings()) < 6:
            return []
        tf = sayfa.find_tables()
    except Exception:
        return []
    sonuc = []
    for t in tf.tables:
        if t.row_count >= 2 and t.col_count >= 2:
            sonuc.append(t)
    return sonuc


# ---------------------------------------------------------------------------
# 2) Belge isleme
# ---------------------------------------------------------------------------
class Paragraf:
    def __init__(self, tur, sayfa):
        self.tur = tur  # 'para' | 'baslik' | 'tablo'
        self.parcalar = []  # metin parcalari
        self.sayfalar = [(0, sayfa)]  # (ofset, sayfa)
        self.refs = []  # (dipnot_no, ofset)
        self.ortali = False
        self.kalin = True
        self.satir_sayisi = 0
        self.ilk_x0 = None
        self.italik = True

    @property
    def metin(self):
        return "".join(self.parcalar)

    def ekle(self, satir_metni, sayfa, refs, tireli_birlestir):
        mevcut = self.metin
        if mevcut:
            if tireli_birlestir:
                # satir sonu tirelemesi: "kuru-" + "luş" -> "kuruluş"
                mevcut_k = mevcut.rstrip()
                self.parcalar = [mevcut_k[:-1]]
                ayir = ""
            else:
                self.parcalar = [mevcut.rstrip()]
                ayir = " "
        else:
            ayir = ""
        bas = len(self.metin) + len(ayir)
        if sayfa != self.sayfalar[-1][1]:
            self.sayfalar.append((bas, sayfa))
        for (no, ofs) in refs:
            self.refs.append((no, bas + ofs))
        self.parcalar.append(ayir + satir_metni)
        self.satir_sayisi += 1

    def son(self):
        t = self.metin
        t2 = re.sub(r"[ \t ]+", " ", t).strip()
        if t2 != t:
            # ofsetleri yeniden esle (bosluk sikistirma): basit esleme tablosu
            esle = []
            j = 0
            i = 0
            # bastaki bosluklar
            lstrip_n = len(t) - len(t.lstrip(" \t "))
            out = []
            onceki_bosluk = False
            for i, ch in enumerate(t):
                esle.append(len(out))
                if i < lstrip_n:
                    continue
                if ch in " \t ":
                    if not onceki_bosluk:
                        out.append(" ")
                    onceki_bosluk = True
                else:
                    out.append(ch)
                    onceki_bosluk = False
            esle.append(len(out))
            yeni = "".join(out).rstrip()
            self.sayfalar = [(min(esle[o], len(yeni)), s) for (o, s) in self.sayfalar]
            self.refs = [(n, min(esle[o], len(yeni))) for (n, o) in self.refs]
            self.parcalar = [yeni]
        return self


def italik_satir(s):
    dolu = [sp for sp in s.spans if sp["text"].strip()]
    return bool(dolu) and all((sp["flags"] & 2) or "italic" in sp["font"].lower() or "oblique" in sp["font"].lower() for sp in dolu)


def satir_metni_ve_refler(satir, govde):
    """Ust simge dipnot numaralarini (or. 'bakanı,1') metinden ayirir."""
    out = []
    refs = []
    for s in satir.spans:
        t = s["text"]
        kucuk = s["size"] <= govde * 0.8
        ust = bool(s["flags"] & 1)
        if t.strip() and re.fullmatch(r"\s*\d{1,4}(?:\s*[,-]\s*\d{1,4})*\s*", t) and (ust or kucuk) and s["size"] < govde - 0.5:
            konum = len("".join(out))
            for n in re.findall(r"\d{1,4}", t):
                refs.append((int(n), konum))
            # numaradan sonra bosluk gerekiyorsa koru
            if t.endswith(" ") and out and not "".join(out).endswith(" "):
                out.append(" ")
            continue
        out.append(t)
    metin = "".join(out)
    metin = metin.replace("­", "")  # yumusak tire
    metin = metin.replace("\t", " ")
    # basta bosluk varsa refs ofsetlerini kaydir
    lstrip_n = len(metin) - len(metin.lstrip())
    metin2 = metin.strip()
    refs = [(n, max(0, min(len(metin2), o - lstrip_n))) for (n, o) in refs]
    return metin2, refs


def belge_isle(pdf_yolu, belge_id, tablo_tespit=True):
    doc = pymupdf.open(pdf_yolu)
    govde = govde_boyutu(doc)
    rapor = {"ust_alt_bilgi_silinen": 0, "sayfa_no_silinen": 0, "tireleme_birlestirilen": 0,
             "dipnot_ref_ayiklanan": 0, "tablo_sayisi": 0,
             "web_artifakt_silinen": 0}

    # --- tum sayfalarin satirlari
    sayfa_satirlari = []
    for i, sayfa in enumerate(doc):
        sayfa_satirlari.append(ham_satirlar(sayfa, i + 1))

    # --- kenar bosluklari (govde boyutundaki satirlardan)
    x0c, x1c = collections.Counter(), collections.Counter()
    for ss in sayfa_satirlari:
        for s in ss:
            if s.bos:
                continue
            ana = max(s.spans, key=lambda sp: len(sp["text"].strip()))
            if abs(ana["size"] - govde) < 0.6:
                x0c[round(s.x0)] += 1
                x1c[round(s.x1)] += 1
    sol = x0c.most_common(1)[0][0] if x0c else 70
    # girinti: soldan 5-80 pt sagdaki en sik x0
    girinti_adaylar = [(n, x) for x, n in x0c.items() if sol + 5 < x <= sol + 80]
    girinti = max(girinti_adaylar)[1] if girinti_adaylar else None
    toplam_satir = sum(x0c.values()) or 1
    girintili_belge = girinti is not None and max(girinti_adaylar)[0] > 0.08 * toplam_satir
    # sag kenar: en sik uzun satir sonu
    sag_adaylar = [x for x, n in x1c.most_common(10)]
    sag = max(sag_adaylar[:3]) if sag_adaylar else 520

    # Sayfa bazli kenarlar: bazi PDF'lerde (or. mevzuat.gov.tr yonetmelikleri) sayfalarin sol/sag kenari farkli.
    # Global kenar kullanilinca baska sayfadaki her devam satiri "girintili" sanilip yeni paragraf aciliyordu.
    sol_s, sag_s = {}, {}
    rel_c = collections.Counter()
    for i, ss in enumerate(sayfa_satirlari):
        xs, x1s = collections.Counter(), collections.Counter()
        for s in ss:
            if s.bos:
                continue
            ana = max(s.spans, key=lambda sp: len(sp["text"].strip()))
            if abs(ana["size"] - govde) < 0.6:
                xs[round(etkin_x0(s))] += 1
                x1s[round(s.x1)] += 1
        adaylar = sorted(x for x, n in xs.items() if n >= 2)
        sol_s[i + 1] = adaylar[0] if (adaylar and sum(xs.values()) >= 4) else sol
        sag_ad = [x for x, n in x1s.most_common(3) if n >= 2]
        sag_s[i + 1] = max(sag_ad) if sag_ad else sag
        for x, n in xs.items():
            rel_c[x - sol_s[i + 1]] += n
    rel_aday = [(n, r) for r, n in rel_c.items() if 5 < r <= 80]
    girinti_rel = max(rel_aday)[1] if rel_aday else None
    toplam_rel = sum(rel_c.values()) or 1
    girintili_belge = girinti_rel is not None and max(rel_aday)[0] > 0.08 * toplam_rel

    # --- ust/alt bilgi tespiti: sayfa kenar bolgelerinde tekrarlayan satirlar
    sayfa_sayisi = len(doc)
    kenar_say = collections.Counter()
    for i, ss in enumerate(sayfa_satirlari):
        h = doc[i].rect.height
        gorulen = set()
        for s in ss:
            if s.bos:
                continue
            if s.y1 < h * 0.08 or s.y0 > h * 0.92:
                anahtar = re.sub(r"\d+", "#", s.metin.strip())
                gorulen.add(anahtar)
        for a in gorulen:
            kenar_say[a] += 1
    tekrar = {a for a, n in kenar_say.items() if sayfa_sayisi >= 3 and n >= max(3, 0.4 * sayfa_sayisi)}

    dipnotlar = []  # {no, metin, sayfa}
    govde_satirlari = []
    for i, ss in enumerate(sayfa_satirlari):
        sayfa = doc[i]
        h = sayfa.rect.height
        sno = i + 1
        temiz = []
        for s in ss:
            if s.bos:
                temiz.append(s)
                continue
            kenar = s.y1 < h * 0.08 or s.y0 > h * 0.92
            if kenar and re.sub(r"\d+", "#", s.metin.strip()) in tekrar:
                rapor["ust_alt_bilgi_silinen"] += 1
                continue
            if kenar and re.fullmatch(r"\s*(?:[Ss]ayfa\s*)?[-–]?\s*\d{1,4}\s*[-–]?\s*(?:/\s*\d{1,4})?\s*", s.metin):
                rapor["sayfa_no_silinen"] += 1
                continue
            temiz.append(s)
        ss = temiz

        # --- dipnot bolgesi
        ayiricilar = dipnot_ayiricisi(sayfa, sol, govde) or []
        dipnot_sat, govde_sat = [], []
        ayirici = None
        for ay in ayiricilar:  # ustten alta: altindaki tum metin kucuk puntolu olan ilk cizgi
            dolu = [s for s in ss if s.y0 >= ay - 1 and not s.bos]
            if dolu and all(max(sp["size"] for sp in s.spans if sp["text"].strip()) < govde - 0.4 for s in dolu):
                ayirici = ay
                break
        if ayirici is not None:
            dipnot_sat = [s for s in ss if s.y0 >= ayirici - 1 and not s.bos]
            govde_sat = [s for s in ss if s.y0 < ayirici - 1]
        else:
            # yedek: sayfa altinda, kucuk puntolu ve ust simge numarayla baslayan blok
            k = len(ss)
            while k > 0 and (ss[k - 1].bos or max(sp["size"] for sp in ss[k - 1].spans) < govde - 0.9):
                k -= 1
            aday = [s for s in ss[k:] if not s.bos]
            if aday and aday[0].spans and re.match(r"\s*\d", aday[0].metin) and aday[0].y0 > h * 0.5:
                dipnot_sat = aday
                govde_sat = ss[:k]
            else:
                govde_sat = ss
        dipnot_sat = ayni_satirlari_birlestir(dipnot_sat, sno)
        for s in dipnot_sat:
            spans = [sp for sp in s.spans if sp["text"].strip()]
            if not spans:
                continue
            ilk = spans[0]
            maks = max(sp["size"] for sp in spans)
            m = re.match(r"\s*(\d{1,4})\s*", ilk["text"])
            if m and (ilk["size"] < maks - 1.0 or ilk["flags"] & 1):
                kalan = (ilk["text"][m.end():] + "".join(sp["text"] for sp in spans[1:])).strip()
                dipnotlar.append({"no": int(m.group(1)), "metin": kalan, "sayfa": sno})
            elif dipnotlar:
                onceki = dipnotlar[-1]["metin"]
                ek = s.metin.strip()
                if onceki.endswith("-") and ek[:1].islower():
                    dipnotlar[-1]["metin"] = onceki[:-1] + ek
                else:
                    dipnotlar[-1]["metin"] = (onceki + " " + ek).strip()
                if dipnotlar[-1].get("sayfa_bitis", dipnotlar[-1]["sayfa"]) != sno:
                    dipnotlar[-1]["sayfa_bitis"] = sno
            else:
                dipnotlar.append({"no": None, "metin": s.metin.strip(), "sayfa": sno})

        # --- tablolar
        tablolar = tablolari_bul(sayfa) if tablo_tespit else []
        tablo_satirlari = []
        if tablolar:
            kalan = []
            for s in govde_sat:
                cx, cy = (s.x0 + s.x1) / 2, (s.y0 + s.y1) / 2
                ti = None
                for k, t in enumerate(tablolar):
                    bx0, by0, bx1, by1 = t.bbox
                    if bx0 - 1 <= cx <= bx1 + 1 and by0 - 1 <= cy <= by1 + 1:
                        ti = k
                        break
                if ti is None:
                    kalan.append(s)
                else:
                    s.tablo = ti
                    tablo_satirlari.append(s)
            govde_sat = ayni_satirlari_birlestir(kalan, sno)
            for k, t in enumerate(tablolar):
                rapor["tablo_sayisi"] += 1
                icindekiler = [s for s in tablo_satirlari if s.tablo == k and not s.bos]
                satir_metinleri = []
                tablo_refleri = []
                for row in t.rows:
                    hucreler = []
                    for c in row.cells:
                        if c is None:
                            continue
                        cx0, cy0, cx1, cy1 = c
                        parca = [s for s in icindekiler
                                 if cx0 - 1 <= (s.x0 + s.x1) / 2 <= cx1 + 1 and cy0 - 1 <= (s.y0 + s.y1) / 2 <= cy1 + 1]
                        parca.sort(key=lambda s: (round(s.y0), s.x0))
                        hm = [satir_metni_ve_refler(s, govde) for s in parca]
                        tablo_refleri.extend(n for (_, rr) in hm for (n, _) in rr)
                        hucre = " ".join(x[0] for x in hm)
                        hucreler.append(re.sub(r"\s+", " ", hucre).strip())
                    if any(hucreler):
                        satir_metinleri.append(" | ".join(hucreler))
                tsat = Satir(sno, t.bbox, [{"text": "\n".join(satir_metinleri), "size": govde, "flags": 0, "font": "tablo", "bbox": t.bbox}])
                tsat.tablo = k
                tsat.metin = "\n".join(satir_metinleri)
                tsat.refs = [(n, 0) for n in tablo_refleri]
                govde_sat.append(tsat)
            govde_sat.sort(key=lambda s: (round(s.y0) if s.tablo is not None else round(s.y1), s.x0))
        else:
            govde_sat = ayni_satirlari_birlestir(govde_sat, sno)

        for s in govde_sat:
            if s.tablo is None:
                dolu = [sp for sp in s.spans if sp["text"].strip()]
                s.kalin = bool(dolu) and all(bold_mu(sp) for sp in dolu if not re.fullmatch(r"\s*\d+\s*", sp["text"]) or sp["size"] >= govde - 0.5)
                s.boyut = max((sp["size"] for sp in dolu), default=govde)
            govde_satirlari.append(s)

    # --- 3) satirlari paragraflara birlestir
    paragraflar = []
    cur = None
    onceki = None
    kesme = True
    sayfa_ort = None
    satir_araliklari = []
    for a, b in zip(govde_satirlari, govde_satirlari[1:]):
        if a.sayfa == b.sayfa and not a.bos and not b.bos and a.tablo is None and b.tablo is None:
            d = b.y0 - a.y0
            if 5 < d < 60:
                satir_araliklari.append(d)
    tipik_aralik = statistics.median(satir_araliklari) if satir_araliklari else 15

    def paragrafi_kapat():
        nonlocal cur
        if cur is not None and cur.metin.strip():
            paragraflar.append(cur.son())
        cur = None

    kesme_kalici = False  # tablo/artifakt kaynakli kesme sayfa gecisinde de gecerli

    # Yerel sol kenar: ayni sayfadaki komsu (+-8) govde satirlarinda en az 2 kez gorulen en kucuk etkin x0.
    # Bazi PDF'lerde degistirilmis maddeler farkli sol kenarli blok halinde dizilir (or. mevduat yon. md. 6),
    # sayfa ya da belge geneli kenar bu durumda devam satirlarini "girintili" gosteriyordu.
    yerel_sol = {}
    gecerli = [(k, s) for k, s in enumerate(govde_satirlari) if not s.bos and s.tablo is None
               and abs(max((sp["size"] for sp in s.spans if sp["text"].strip()), default=0) - govde) < 0.6]
    for j, (k, s) in enumerate(gecerli):
        komsu = [round(etkin_x0(t)) for (_, t) in gecerli[max(0, j - 8): j + 9] if t.sayfa == s.sayfa]
        say = collections.Counter(komsu)
        aday = sorted(x for x, n in say.items() if n >= 2)
        yerel_sol[k] = aday[0] if aday else None
    girinti_esik = max(5.0, 0.5 * girinti_rel) if girinti_rel else 5.0
    for k_sat, s in enumerate(govde_satirlari):
        if s.bos:
            kesme = True
            continue
        sw = doc[s.sayfa - 1].rect.width
        if s.tablo is not None:
            paragrafi_kapat()
            p = Paragraf("tablo", s.sayfa)
            p.parcalar = [s.metin]
            p.refs = list(s.refs)
            p.kalin = False
            paragraflar.append(p)
            onceki = s
            kesme = True
            kesme_kalici = True
            continue
        metin, refs = satir_metni_ve_refler(s, govde)
        rapor["dipnot_ref_ayiklanan"] += len(refs)
        if not metin:
            continue
        if kesme and onceki is not None and onceki.tablo is None and s.sayfa != onceki.sayfa and not kesme_kalici:
            # sayfa sonu/basindaki bos satirlar (or. Word dipnot alani oncesindeki bos paragraf) paragraf sonu degildir;
            # sayfa gecisinde karar girinti ile verilir
            kesme = False
        if WEB_ARTIFAKT_RE.match(metin):
            # ayirici cizgiler ve mevzuat.gov.tr "Eki icin tiklayiniz" baglanti metinleri
            rapor["web_artifakt_silinen"] += 1
            kesme = True
            kesme_kalici = True
            continue
        sol_p, sag_p = sol_s[s.sayfa], sag_s[s.sayfa]
        sol_y = yerel_sol.get(k_sat) or sol_p
        sag_o = sag_s[onceki.sayfa] if onceki is not None else sag_p
        x0e = etkin_x0(s)
        merkez = (x0e + s.x1) / 2
        ortali = (abs(merkez - sw / 2) < 25 and x0e > sol_p + 10 and (s.x1 < max(sag_p, sag) - 15)
                  and (girinti_rel is None or abs(x0e - (sol_p + girinti_rel)) > 3))
        baslik_satiri = (s.kalin and not MADDE_RE.match(metin) and len(metin) < 250
                         and (ortali or (not BENT_RE.match(metin) and not re.match(r"^[\(\[\d]", metin))))
        bosluk = (onceki is not None and onceki.sayfa == s.sayfa and (s.y0 - onceki.y0) > 1.7 * tipik_aralik)
        if cur is None or kesme or bosluk:
            yeni = True
        elif girintili_belge:
            yeni = x0e > sol_y + girinti_esik or (
                # kisa kalmis onceki satirdan sonra yapisal isaretle (madde, (1), a), 1-, -) baslayan satir
                onceki is not None and onceki.x1 < sag_o - 40 and CUMLE_SONU_YAPISAL_RE.search(cur.metin) is not None
                and YAPISAL_BAS_RE.match(metin) is not None)
        else:
            yeni = (x0e > sol_y + 5) or (onceki is not None and onceki.x1 < sag_o - 40 and CUMLE_SONU_RE.search(cur.metin) is not None) \
                or bool(MADDE_RE.match(metin)) or bool(NUMARALI_FIKRA_RE.match(metin) and CUMLE_SONU_RE.search(cur.metin))
        # baslik paragrafinin devami: ortali ardisik baslik satirlari birlesir
        if not yeni and cur is not None and cur.tur == "baslik" and not (ortali and cur.ortali):
            # baslik satiri ancak onceki satir sag kenara dayanmissa (sarilmis uzun baslik) devam eder
            if not (baslik_satiri and onceki is not None and onceki.x1 >= sag_o - 15):
                yeni = True
        if cur is not None and cur.tur == "baslik" and yeni and ortali and cur.ortali and baslik_satiri and onceki is not None \
                and onceki.sayfa == s.sayfa and (s.y0 - onceki.y0) < 1.7 * tipik_aralik \
                and not SEVIYE_RE.match(tr_upper(cur.metin)) and not SEVIYE_RE.match(tr_upper(metin)):
            yeni = False  # cok satirli ortali baslik
        if cur is not None and cur.tur != "baslik" and not yeni and baslik_satiri and ortali:
            yeni = True
        if yeni:
            paragrafi_kapat()
            cur = Paragraf("baslik" if baslik_satiri else "para", s.sayfa)
            cur.ortali = ortali
            cur.ilk_x0 = x0e
            cur.italik = italik_satir(s)
            cur.ekle(metin, s.sayfa, refs, False)
        else:
            tireli = bool(re.search(r"[A-Za-zÇĞİÖŞÜçğıöşüâîû]-$", cur.metin.rstrip())) and metin[:1].islower()
            if tireli:
                rapor["tireleme_birlestirilen"] += 1
            if cur.tur == "baslik" and not baslik_satiri:
                cur.tur = "para"
            cur.ekle(metin, s.sayfa, refs, tireli)
            cur.italik = cur.italik and italik_satir(s)
        onceki = s
        kesme = False
        kesme_kalici = False
    paragrafi_kapat()

    # Kucuk harfle baslayan (bent isareti olmayan) paragraf, kucuk harf / virgul / noktali virgulle biten onceki
    # paragrafin devamidir: bent listesini kapatan "ifade eder.", "şarttır." gibi satirlar ve kaynak PDF'te
    # cumle ortasinda girintiyle bolunmus satirlar ("Kuruma" / "verirler."). Boslukla birlestirilir.
    birlesik = []
    for p in paragraflar:
        if (birlesik and p.tur == "para" and birlesik[-1].tur == "para"
                and re.match(r"^[a-zçğıöşüâîû]", p.metin) and not BENT_RE.match(p.metin) and not ALT_BENT_RE.match(p.metin)
                and re.search(r"[a-zçğıöşüâîû,;]$", birlesik[-1].metin)):
            q = birlesik[-1]
            taban = len(q.metin) + 1
            for (o, sy) in p.sayfalar:
                if sy != q.sayfalar[-1][1]:
                    q.sayfalar.append((taban + o, sy))
            q.refs.extend((n, taban + o) for (n, o) in p.refs)
            q.parcalar = [q.metin + " " + p.metin]
            q.italik = q.italik and p.italik
            rapor["devam_paragrafi_birlestirilen"] = rapor.get("devam_paragrafi_birlestirilen", 0) + 1
            continue
        birlesik.append(p)
    paragraflar = birlesik

    return doc, paragraflar, dipnotlar, rapor, {"govde_punto": govde, "sol_kenar": sol, "girinti": girinti,
                                                 "girintili_belge": girintili_belge, "sag_kenar": sag,
                                                 "girinti_goreli": girinti_rel,
                                                 "sayfa_sol_kenarlari": sorted(set(sol_s.values()))}


# ---------------------------------------------------------------------------
# 3) Paragraflar -> yapisal birimler
# ---------------------------------------------------------------------------
def madde_eslesmesi(p):
    if p.tur == "tablo":
        return None
    return MADDE_RE.match(p.metin)


def birim_bilgisi(m):
    on = (m.group("on") or "").strip()
    no = re.sub(r"\s+", "", m.group("no"))
    on_l = tr_lower(on)
    if on_l.startswith("geç") or on_l.startswith("gec"):
        tur = "gecici"
    elif on_l == "ek":
        tur = "ek"
    elif on_l.startswith("mük") or m.group("muk"):
        tur = "mukerrer"
    else:
        tur = "madde"
    sonek = {"madde": "md", "gecici": "gecici", "ek": "ek", "mukerrer": "mukerrer"}[tur]
    kimlik_no = no.replace("/", "-")
    return tur, no, f"{sonek}{kimlik_no}"


def fikralara_bol(govde_paragraflari):
    """govde_paragraflari: [(metin, ilk_sayfa, son_sayfa)] (madde etiketi cikarilmis).
    Donus: (fikralar, mod)"""
    pars = [list(x) for x in govde_paragraflari if x[0].strip()]
    if not pars:
        return [], "bos"
    # sadece degisiklik ibaresinden ibaret ilk parcayi sonrakine onek yap
    while len(pars) > 1 and SADECE_DEGISIKLIK_RE.match(pars[0][0]):
        pars[1][0] = pars[0][0].strip() + " " + pars[1][0]
        pars[1][1] = pars[0][1]
        pars.pop(0)
    ilk = re.sub(r"^\s*\.\s*", "", pars[0][0])
    ilk_temiz = re.sub(r"^(?:" + DEGISIKLIK_RE.pattern + r"\s*)+", "", ilk)
    if NUMARALI_FIKRA_RE.match(ilk) and NUMARALI_FIKRA_RE.match(ilk).group("n") == "1":
        mod = "numarali"
    elif UST_HARF_FIKRA_RE.match(ilk_temiz) and UST_HARF_FIKRA_RE.match(ilk_temiz).group("n") == "A":
        mod = "ust_harf"
    else:
        mod = "numarasiz"

    gruplar = []  # her grup: list of (metin, s1, s2)
    son_no = 1
    for i, (t, s1, s2) in enumerate(pars):
        t_temiz = re.sub(r"^(?:" + DEGISIKLIK_RE.pattern + r"\s*)+", "", t)
        if not gruplar:
            gruplar.append([(t, s1, s2)])
            continue
        if mod == "numarali":
            mn = NUMARALI_FIKRA_RE.match(t)
            # fikra numaralari artan olmali; (1) alt listeleri veya sona eklenmis notlar yeni fikra sayilmaz
            yeni = bool(mn) and son_no < int(mn.group("n")) <= son_no + 3
            if yeni:
                son_no = int(mn.group("n"))
        elif mod == "ust_harf":
            yeni = bool(UST_HARF_FIKRA_RE.match(t_temiz))
        else:
            onceki = gruplar[-1][-1][0]
            bent = bool(BENT_RE.match(t_temiz) or ALT_BENT_RE.match(t_temiz))
            kucuk_harf = t_temiz[:1].islower()
            yeni = (not bent) and (not kucuk_harf) and CUMLE_SONU_RE.search(onceki) is not None
        if yeni:
            gruplar.append([(t, s1, s2)])
        else:
            gruplar[-1].append((t, s1, s2))

    fikralar = []
    for sira, g in enumerate(gruplar, 1):
        metin = "\n".join(x[0] for x in g)
        no = str(sira)
        if mod == "numarali":
            m = NUMARALI_FIKRA_RE.match(g[0][0])
            if m:
                no = m.group("n")
        elif mod == "ust_harf":
            m = UST_HARF_FIKRA_RE.match(re.sub(r"^(?:" + DEGISIKLIK_RE.pattern + r"\s*)+", "", g[0][0]))
            if m:
                no = m.group("n")
        bentler = []
        for j, (t, s1, s2) in enumerate(g):
            if j == 0 and mod != "numarali":
                # ilk paragraf bent olabilir (or. madde 'a)' ile basliyorsa)
                pass
            t_temiz = re.sub(r"^(?:" + DEGISIKLIK_RE.pattern + r"\s*)+", "", t)
            if j == 0:
                continue
            mb = BENT_RE.match(t_temiz) if not (mod == "ust_harf" and UST_HARF_FIKRA_RE.match(t_temiz)) else None
            ma = ALT_BENT_RE.match(t_temiz)
            if mb:
                bentler.append({"bent": mb.group("b"), "metin": t, "sayfa_baslangic": s1, "sayfa_bitis": s2, "alt_bentler": []})
            elif ma and bentler:
                bentler[-1]["alt_bentler"].append({"bent": ma.group("b"), "metin": t, "sayfa_baslangic": s1, "sayfa_bitis": s2})
                bentler[-1]["sayfa_bitis"] = s2
            elif ma:
                bentler.append({"bent": ma.group("b"), "metin": t, "sayfa_baslangic": s1, "sayfa_bitis": s2, "alt_bentler": []})
        fikralar.append({
            "sira": sira,
            "no": no,
            "metin": metin,
            "bentler": bentler,
            "sayfa_baslangic": g[0][1],
            "sayfa_bitis": g[-1][2],
            "mulga": bool(MULGA_MADDE_RE.match(metin)),
        })
    return fikralar, mod


def dipnot_no_coz(n, sozluk):
    """Bitisik ust simge numaralari (or. 15 ve 16 -> '1516') tek sayi gibi okunabilir; bilinen dipnotlara bolmeyi dener."""
    if n in sozluk or not sozluk:
        return [n]
    s = str(n)
    for i in range(1, len(s)):
        a, b = s[:i], s[i:]
        if a[0] != "0" and b[0] != "0" and int(a) in sozluk and int(b) in sozluk and int(a) < int(b):
            return [int(a), int(b)]
    return [n]


def yapilandir(belge_id, paragraflar, dipnotlar, belge_adi=None):
    # madde etiketlerinin konumlari
    madde_idx = [i for i, p in enumerate(paragraflar) if madde_eslesmesi(p)]
    son_madde_idx = madde_idx[-1] if madde_idx else -1
    madde_yapisi = len(madde_idx) >= 2

    birimler = []
    ust_yapi = []  # [(seviye, metin)]
    bekleyen = []  # bekleyen baslik paragraflari
    cur = None

    def yeni_birim(tur, no, kimlik, baslik, bolumleme):
        b = {
            "birim_id": f"{belge_id}#{kimlik}",
            "belge_id": belge_id,
            "sira": len(birimler) + 1,
            "madde_no": no,
            "madde_turu": tur,
            "baslik": baslik,
            "ust_yapi": [m for (_, m) in ust_yapi],
            "bolumleme": bolumleme,
            "_paragraflar": [],
        }
        if belge_adi:
            b["belge_adi"] = belge_adi
        birimler.append(b)
        return b

    def seviye_isle(bas_listesi):
        """bekleyen basliklardan ust yapiyi gunceller; madde basligi icin artakalani dondurur."""
        nonlocal ust_yapi
        kalan = []
        i = 0
        while i < len(bas_listesi):
            p = bas_listesi[i]
            u = tr_upper(p.metin.strip())
            m = SEVIYE_RE.match(u)
            if m:
                sev = SEVIYE_SIRA.get(m.group(1).replace(" ", ""), 2)
                ad = p.metin.strip()
                # sonraki baslik seviyenin adi mi?
                if i + 1 < len(bas_listesi):
                    q = bas_listesi[i + 1]
                    q_sev = SEVIYE_RE.match(tr_upper(q.metin.strip()))
                    son_mu = (i + 1 == len(bas_listesi) - 1)
                    if not q_sev and (q.ortali or not son_mu or p.ortali):
                        # p ortali ise ve q son baslik ise: q ortali degilse madde basligidir
                        if q.ortali or not son_mu:
                            ad = ad + " — " + q.metin.strip()
                            i += 1
                ust_yapi = [(s, t) for (s, t) in ust_yapi if s < sev] + [(sev, ad)]
            else:
                kalan.append(p)
            i += 1
        return kalan

    for i, p in enumerate(paragraflar):
        m = madde_eslesmesi(p) if madde_yapisi else None
        if m:
            if cur is None and bekleyen:
                # ilk maddeden once gelen, kisim/bolum basligindan onceki basliklar (belge adi, kunye): giris birimi
                ilk_sev = next((k for k, q in enumerate(bekleyen) if SEVIYE_RE.match(tr_upper(q.metin.strip()))), None)
                if ilk_sev is None:
                    ilk_sev = max(0, len(bekleyen) - 1)  # son baslik madde basligi sayilir
                if ilk_sev > 0:
                    g = yeni_birim("giris", "0", "giris", None, "giris")
                    g["_baslik_paragraflari"] = []
                    g["_paragraflar"].extend(bekleyen[:ilk_sev])
                    bekleyen = bekleyen[ilk_sev:]
            kalan = seviye_isle(bekleyen)
            baslik = None
            if kalan:
                son = kalan[-1]
                if not son.ortali or all(q.ortali for q in kalan):
                    baslik = son.metin.strip()
                    kalan = kalan[:-1]
                for q in kalan:  # ara basliklar: en alt seviyeye ekle
                    ust_yapi = ust_yapi + [(9, q.metin.strip())]
            tur, no, kimlik = birim_bilgisi(m)
            cur = yeni_birim(tur, no, kimlik, baslik, "madde")
            cur["_baslik_paragraflari"] = list(bekleyen)
            cur["_etiket"] = m.group(0)
            cur["_paragraflar"].append(p)
            # ara basliklar bir sonraki madde icin gecerli olmasin
            ust_yapi = [(s, t) for (s, t) in ust_yapi if s != 9]
            bekleyen = []
            continue
        if (madde_yapisi and i > son_madde_idx and cur is not None and bekleyen
                and (p.tur != "baslik" or p.ortali)):
            # son maddeden sonra: bekleyen basliklar madde basligi olamaz; metin sirasini korumak icin
            # yeni ek bolum acilmadan once mevcut birime aktar
            cur["_paragraflar"].extend(bekleyen)
            bekleyen = []
        if (madde_yapisi and i > son_madde_idx and cur is not None and cur["madde_turu"] in ("madde", "gecici", "ek", "mukerrer")
                and (p.tur == "tablo" or (p.italik and re.match(r"^\(\d{1,3}\)\s", p.metin)))):
            # son maddeden sonra gelen tablo (or. Resmi Gazete tablosu) veya italik son notlar: ek bolum
            n = sum(1 for b in birimler if b["madde_turu"] == "ek_bolum") + 1
            cur = yeni_birim("ek_bolum", str(n), f"ekbolum{n}", None, "ek_bolum")
            cur["ust_yapi"] = []
            cur["_baslik_paragraflari"] = []
            cur["_paragraflar"].append(p)
            continue
        if p.tur == "baslik":
            if madde_yapisi and i > son_madde_idx and p.ortali and cur is not None and cur["madde_turu"] in ("madde", "gecici", "ek", "mukerrer"):
                # son maddeden sonraki ortali baslik: ek bolum (cetvel, liste vb.)
                n = sum(1 for b in birimler if b["madde_turu"] == "ek_bolum") + 1
                cur = yeni_birim("ek_bolum", str(n), f"ekbolum{n}", p.metin.strip(), "ek_bolum")
                cur["ust_yapi"] = []
                cur["_baslik_paragraflari"] = [p]
                continue
            if cur is not None and cur["madde_turu"] == "ek_bolum" and p.ortali:
                # ek bolum icinde yeni ortali baslik: yeni ek bolum
                if cur["_paragraflar"]:
                    n = sum(1 for b in birimler if b["madde_turu"] == "ek_bolum") + 1
                    cur = yeni_birim("ek_bolum", str(n), f"ekbolum{n}", p.metin.strip(), "ek_bolum")
                    cur["ust_yapi"] = []
                    cur["_baslik_paragraflari"] = [p]
                else:
                    cur["baslik"] = (cur["baslik"] + " / " + p.metin.strip()).strip(" /")
                    cur["_baslik_paragraflari"].append(p)
                continue
            if (bekleyen and not bekleyen[-1].ortali and not p.ortali and p.metin[:1].islower()
                    and not SEVIYE_RE.match(tr_upper(bekleyen[-1].metin.strip()))):
                # iki satira bolunmus madde basligi ("... ile" + "ilişkiler")
                onceki_b = bekleyen[-1]
                taban = len(onceki_b.metin) + 1
                if p.sayfalar[0][1] != onceki_b.sayfalar[-1][1]:
                    onceki_b.sayfalar.append((taban, p.sayfalar[0][1]))
                onceki_b.refs.extend((n, taban + o) for (n, o) in p.refs)
                onceki_b.parcalar = [onceki_b.metin + " " + p.metin]
                continue
            bekleyen.append(p)
            continue
        # govde paragrafi
        if bekleyen:
            seviyeli = [q for q in bekleyen if SEVIYE_RE.match(tr_upper(q.metin.strip()))]
            if seviyeli and madde_yapisi:
                seviye_isle(bekleyen)
                if cur is None:
                    cur = yeni_birim("giris", "0", "giris", None, "giris")
                    cur["_baslik_paragraflari"] = []
                cur.setdefault("_baslik_paragraflari", []).extend(bekleyen)
            else:
                if cur is None:
                    cur = yeni_birim("giris", "0", "giris", None, "giris")
                    cur["_baslik_paragraflari"] = []
                cur["_paragraflar"].extend(bekleyen)
            bekleyen = []
        if cur is None:
            cur = yeni_birim("giris", "0", "giris", None, "giris")
            cur["_baslik_paragraflari"] = []
        cur["_paragraflar"].append(p)
    if bekleyen:
        if cur is None:
            cur = yeni_birim("giris", "0", "giris", None, "giris")
            cur["_baslik_paragraflari"] = []
        cur["_paragraflar"].extend(bekleyen)

    # --- madde yapisi yoksa: yedek bolumleme
    if not madde_yapisi:
        birimler = yedek_bolumle(belge_id, paragraflar, belge_adi)

    return birimleri_sonlandir(birimler, dipnotlar), madde_yapisi


def birimleri_sonlandir(birimler, dipnotlar):
    """_paragraflar listesi tasiyan ham birimlerden nihai alanlari (metin, sayfa, fikra, dipnot, atif...) uretir."""
    dipnot_sozluk = collections.defaultdict(list)
    for d in dipnotlar:
        d.setdefault("tur", "dipnot")
        if d.get("no") is not None:
            dipnot_sozluk[d["no"]].append(d)
    # mevzuat.gov.tr son notlari: ek bolumdeki italik "(n) ..." paragraflari; metinde "(Değişik:...)(n)" ile atif yapilir
    sonnotlar = {}
    for b in birimler:
        if b["madde_turu"] == "ek_bolum":
            for p in b["_paragraflar"]:
                ms = re.match(r"^\((\d{1,3})\)\s+(.*)$", p.metin, re.S)
                if ms and p.italik and int(ms.group(1)) not in sonnotlar:
                    sonnotlar[int(ms.group(1))] = {"no": int(ms.group(1)), "metin": ms.group(2).strip(),
                                                   "sayfa": p.sayfalar[0][1], "tur": "sonnot"}
    dipnotlar.extend(sonnotlar.values())
    # Ek bölümlerde (başvuru formları vb.) yalnızca başlıktan oluşan birimler boş metinli kalmasın:
    # başlık metni birimin metni olarak da yazılır (içerik kaybı olmaz, doğrulamada "boş birim" çıkmaz).
    for b in birimler:
        if b["madde_turu"] == "ek_bolum" and not "".join(p.metin for p in b["_paragraflar"]).strip() and b.get("baslik"):
            b["_bos_ek_baslik"] = True
    kimlik_say = collections.Counter()
    for b in birimler:
        pars = b.pop("_paragraflar")
        bas_par = b.pop("_baslik_paragraflari", [])
        etiket = b.pop("_etiket", None)
        metin_parcalari = []
        sayfa_ofsetleri = []
        refler = []
        ofs = 0
        govde_pars = []
        for k, p in enumerate(pars):
            t = p.metin
            for (o, s) in p.sayfalar:
                if not sayfa_ofsetleri or sayfa_ofsetleri[-1][1] != s:
                    sayfa_ofsetleri.append([ofs + o, s])
            for (n, o) in p.refs:
                refler.append((n, ofs + o))
            metin_parcalari.append(t)
            son_sayfa = p.sayfalar[-1][1]
            if k == 0 and etiket is not None:
                govde_pars.append((t[len(etiket):] if t.startswith(etiket) else MADDE_RE.sub("", t, count=1), p.sayfalar[0][1], son_sayfa))
            else:
                govde_pars.append((t, p.sayfalar[0][1], son_sayfa))
            ofs += len(t) + 1
        metin = "\n".join(metin_parcalari)
        if not metin.strip() and b.pop("_bos_ek_baslik", False):
            metin = b["baslik"]
        b["metin"] = metin
        tum_sayfalar = [s for (_, s) in sayfa_ofsetleri] + [p.sayfalar[0][1] for p in bas_par]
        b["sayfa_baslangic"] = sayfa_ofsetleri[0][1] if sayfa_ofsetleri else (min(tum_sayfalar) if tum_sayfalar else None)
        b["sayfa_bitis"] = max(s for (_, s) in sayfa_ofsetleri) if sayfa_ofsetleri else b["sayfa_baslangic"]
        b["baslik_sayfasi"] = bas_par[-1].sayfalar[0][1] if bas_par else None
        b["sayfa_ofsetleri"] = sayfa_ofsetleri
        if b["madde_turu"] == "ek_kalem":
            # DOCX ek: ilk satir ust kategori ("1. Bireysel Krediler"), sonrakiler alt kalemler ("1.1. ...")
            b["mulga"] = False
            b["fikra_modu"] = "ek_alt_kalem"
            b["fikralar"] = []
            for p in pars[1:]:
                mk = ALT_KALEM_RE.match(p.metin)
                b["fikralar"].append({"sira": len(b["fikralar"]) + 1, "no": mk.group(1) if mk else str(len(b["fikralar"]) + 1),
                                      "metin": p.metin, "bentler": [], "sayfa_baslangic": p.sayfalar[0][1],
                                      "sayfa_bitis": p.sayfalar[-1][1], "mulga": False})
        elif b["madde_turu"] in ("madde", "gecici", "ek", "mukerrer"):
            govde_metni = "\n".join(x[0] for x in govde_pars).strip()
            b["mulga"] = bool(MULGA_MADDE_RE.match(govde_metni)) if govde_metni else False
            if b["mulga"]:
                b["fikralar"], b["fikra_modu"] = [], "mulga"
            else:
                b["fikralar"], b["fikra_modu"] = fikralara_bol(govde_pars)
        else:
            b["mulga"] = False
            b["fikralar"], b["fikra_modu"] = [], None
        b["fikra_sayisi"] = len(b["fikralar"])
        b["bent_sayisi"] = sum(len(f["bentler"]) for f in b["fikralar"])
        b["dipnotlar"] = []
        tum_refler = [(n, None, "baslik") for p in bas_par for (n, _) in p.refs] + [(n, o, "metin") for (n, o) in refler]
        for (n, o, konum) in tum_refler:
            for n2 in dipnot_no_coz(n, dipnot_sozluk):
                adaylar = dipnot_sozluk.get(n2, [])
                d = adaylar[0] if adaylar else None
                b["dipnotlar"].append({"no": n2, "tur": "dipnot", "konum": konum, "ofset": o, "sayfa": d["sayfa"] if d else None,
                                       "metin": d["metin"] if d else None})
        if sonnotlar and b["madde_turu"] != "ek_bolum":
            for x in SONNOT_REF_RE.finditer(metin):
                n = int(x.group("sn"))
                if n in sonnotlar:
                    d = sonnotlar[n]
                    b["dipnotlar"].append({"no": n, "tur": "sonnot", "konum": "metin", "ofset": x.start("sn") - 1,
                                           "sayfa": d["sayfa"], "metin": d["metin"]})
        b["degisiklik_ibareleri"] = [x.group(0) for x in DEGISIKLIK_RE.finditer(metin)]
        b["karakter_sayisi"] = len(metin)
        b["kelime_sayisi"] = kelime_say(metin)
        b["ic_atiflar"] = ic_atiflari_cikar(metin)
        kimlik_say[b["birim_id"]] += 1
        if kimlik_say[b["birim_id"]] > 1:
            b["birim_id"] = f"{b['birim_id']}_{kimlik_say[b['birim_id']]}"
            b["uyari"] = "yinelenen birim kimligi; sonek eklendi"
    return birimler


UST_KALEM_RE = re.compile(r"^(\d{1,2})\s*\.\s*(?!\d)(\S.*)$")
ALT_KALEM_RE = re.compile(r"^(\d{1,2}\.\d{1,2})\.?\s*(.*)$")


def docx_isle(docx_yolu, belge_id, belge_adi):
    """DOCX ekleri (or. teblig ekleri): sayfa bilgisi yoktur, tum birimler sayfa 1 kabul edilir.
    Numarali ust kategoriler ('1. Bireysel Krediler') -> 'ek_kalem' birimi; '1.1. ...' alt kalemleri -> fikralar."""
    import docx
    d = docx.Document(str(docx_yolu))
    satirlar = []
    for par in d.paragraphs:
        t = re.sub(r"[ 	 ]+", " ", par.text).strip()
        if t:
            satirlar.append(t)
    for tablo in d.tables:  # olasi tablolar: satir satir ' | ' ile
        for row in tablo.rows:
            hucre = [re.sub(r"\s+", " ", c.text).strip() for c in row.cells]
            if any(hucre):
                satirlar.append(" | ".join(hucre))
    paragraflar = []
    for t in satirlar:
        p = Paragraf("para", 1)
        p.parcalar = [t]
        p.italik = False
        paragraflar.append(p)
    birimler = []

    def yeni(tur, no, kimlik, baslik, bolumleme):
        b = {"birim_id": f"{belge_id}#{kimlik}", "belge_id": belge_id, "sira": len(birimler) + 1, "madde_no": no,
             "madde_turu": tur, "baslik": baslik, "ust_yapi": [], "bolumleme": bolumleme,
             "_paragraflar": [], "_baslik_paragraflari": []}
        if belge_adi:
            b["belge_adi"] = belge_adi
        birimler.append(b)
        return b

    kategorili = sum(1 for p in paragraflar if UST_KALEM_RE.match(p.metin)) >= 2
    cur = None
    for p in paragraflar:
        mu = UST_KALEM_RE.match(p.metin) if kategorili else None
        if mu and not ALT_KALEM_RE.match(p.metin):
            ust = [x for x in birimler if x["madde_turu"] == "giris"]
            cur = yeni("ek_kalem", mu.group(1), f"k{mu.group(1)}", mu.group(2).strip(), "ek_kalem")
            if ust and ust[0]["_paragraflar"]:
                cur["ust_yapi"] = [ust[0]["_paragraflar"][0].metin]
        elif cur is None:
            cur = yeni("giris", "0", "giris", None, "giris") if kategorili else                 yeni("paragraf", str(len(birimler) + 1), f"p{len(birimler) + 1}", None, "yedek_paragraf")
        elif not kategorili:
            cur = yeni("paragraf", str(len(birimler) + 1), f"p{len(birimler) + 1}", None, "yedek_paragraf")
        cur["_paragraflar"].append(p)
    birimler = birimleri_sonlandir(birimler, [])
    return paragraflar, birimler, kategorili


NUMARALI_PARAGRAF_RE = re.compile(r"^\s*(?:\((?P<a>\d{1,3})\)|(?P<b>\d{1,3})\s*[.)\-–]\s)")


def yedek_bolumle(belge_id, paragraflar, belge_adi):
    """Madde yapisi olmayan belgeler (or. kurul karari): numarali paragraflar, yoksa paragraf bazli."""
    numarali = [(i, NUMARALI_PARAGRAF_RE.match(p.metin)) for i, p in enumerate(paragraflar)]
    numarali = [(i, m) for i, m in numarali if m and paragraflar[i].tur != "tablo"]
    birimler = []

    def yeni(tur, no, kimlik, bolumleme, baslik=None):
        b = {"birim_id": f"{belge_id}#{kimlik}", "belge_id": belge_id, "sira": len(birimler) + 1,
             "madde_no": no, "madde_turu": tur, "baslik": baslik, "ust_yapi": [], "bolumleme": bolumleme,
             "_paragraflar": [], "_baslik_paragraflari": []}
        if belge_adi:
            b["belge_adi"] = belge_adi
        birimler.append(b)
        return b

    if len(numarali) >= 2:
        baslar = {i: (m.group("a") or m.group("b")) for i, m in numarali}
        cur = None
        for i, p in enumerate(paragraflar):
            if i in baslar:
                cur = yeni("paragraf", baslar[i], f"p{baslar[i]}", "yedek_numarali_paragraf")
            elif cur is None:
                cur = yeni("giris", "0", "giris", "yedek_numarali_paragraf")
            cur["_paragraflar"].append(p)
    else:
        cur = None
        n = 0
        for p in paragraflar:
            if p.tur == "baslik" and cur is not None and not cur["_paragraflar"]:
                cur["_paragraflar"].append(p)
                continue
            n += 1
            cur = yeni("paragraf", str(n), f"p{n}", "yedek_paragraf")
            cur["_paragraflar"].append(p)
    return birimler


# ---------------------------------------------------------------------------
# 4) Cikti yazimi
# ---------------------------------------------------------------------------
def metin_dosyasi(paragraflar):
    """<<<SAYFA n>>> isaretli temiz tam metin. Paragraf ici sayfa gecisi satir ici isaretlenir."""
    satirlar = []
    son_sayfa = None
    for p in paragraflar:
        t = p.metin
        ilk = p.sayfalar[0][1]
        if ilk != son_sayfa:
            satirlar.append(SAYFA_ISARET.format(ilk))
            son_sayfa = ilk
        parcalar = []
        onceki_o = 0
        for (o, s) in p.sayfalar[1:]:
            parcalar.append(t[onceki_o:o].rstrip())
            parcalar.append(SAYFA_ISARET.format(s))
            onceki_o = o
            son_sayfa = s
        parcalar.append(t[onceki_o:])
        satirlar.append(" ".join(x for x in parcalar if x != ""))
    return "\n".join(satirlar) + "\n"


def belgeler_json_oku(kisi_dizin):
    yol = kisi_dizin / "belgeler.json"
    if not yol.exists():
        return {}
    try:
        veri = json.loads(yol.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"  UYARI: belgeler.json okunamadi: {e}")
        return {}
    if isinstance(veri, dict):
        for k in ("belgeler", "documents", "kayitlar"):
            if isinstance(veri.get(k), list):
                veri = veri[k]
                break
        else:
            veri = [dict(v, belge_id=v.get("belge_id", k)) if isinstance(v, dict) else {"belge_id": k} for k, v in veri.items()]
    sozluk = {}
    for kayit in veri if isinstance(veri, list) else []:
        if not isinstance(kayit, dict):
            continue
        anahtarlar = set()
        for k in ("belge_id", "id", "dosya", "dosya_adi", "pdf", "pdf_dosyasi", "dosya_yolu", "yerel_dosya"):
            v = kayit.get(k)
            if isinstance(v, str) and v:
                anahtarlar.add(Path(v).stem)
        for a in anahtarlar:
            sozluk[a] = kayit
    return sozluk


def belge_adi_bul(kayit, paragraflar):
    for k in ("resmi_ad", "baslik", "ad", "belge_adi", "tam_ad", "title", "adi"):
        if kayit and isinstance(kayit.get(k), str) and kayit[k].strip():
            return kayit[k].strip()
    for p in paragraflar[:5]:
        if p.tur == "baslik" and len(p.metin) > 5:
            return p.metin.strip()
    return None


def istatistik_hesapla(belge_id, sayfa_sayisi, birimler, temiz_metin, dipnotlar, rapor, madde_yapisi):
    maddeler = [b for b in birimler if b["madde_turu"] in ("madde", "gecici", "ek", "mukerrer")]
    canli = [b for b in maddeler if not b["mulga"]]
    turler = collections.Counter(b["madde_turu"] for b in birimler)
    uzunluk = [b["kelime_sayisi"] for b in canli] or [0]
    duz = re.sub(r"\s*<<<SAYFA \d+>>>\s*", " ", temiz_metin)
    en_uzun = sorted(maddeler, key=lambda b: -b["kelime_sayisi"])[:3]
    return {
        "belge_id": belge_id,
        "sayfa": sayfa_sayisi,
        "bolumleme": "madde" if madde_yapisi else (birimler[0]["bolumleme"] if birimler else None),
        "birim_sayisi": len(birimler),
        "birim_turleri": dict(turler),
        "madde_sayisi_toplam": len(maddeler),
        "madde_normal": turler.get("madde", 0),
        "madde_gecici": turler.get("gecici", 0),
        "madde_ek": turler.get("ek", 0),
        "madde_mukerrer": turler.get("mukerrer", 0),
        "madde_mulga": sum(1 for b in maddeler if b["mulga"]),
        "madde_disi_birim": {t: n for t, n in turler.items() if t not in ("madde", "gecici", "ek", "mukerrer")},
        "fikra_sayisi": sum(b["fikra_sayisi"] for b in birimler),
        "bent_sayisi": sum(b["bent_sayisi"] for b in birimler),
        "dipnot_sayisi": len(dipnotlar),
        "kelime_sayisi": kelime_say(duz),
        "karakter_sayisi": len(re.sub(r"\s+", " ", duz).strip()),
        "madde_uzunlugu_kelime": {
            "kapsam": "mulga olmayan madde/gecici/ek birimleri",
            "ortalama": round(statistics.mean(uzunluk), 1),
            "medyan": round(float(statistics.median(uzunluk)), 1),
            "maks": max(uzunluk),
            "min": min(uzunluk),
        },
        "en_uzun_3_madde": [{"birim_id": b["birim_id"], "baslik": b["baslik"], "kelime": b["kelime_sayisi"]} for b in en_uzun],
        "temizlik": rapor,
    }


def istatistik_md(ist):
    sat = ["# Korpus istatistikleri", "",
           f"Kişi/klasör: `{ist['kisi']}` — üretim: `araclar/korpus_olustur.py`", "",
           "| Belge | Kaynak | Sayfa | Birim (top.) | Madde-dışı birim | Madde (top.) | Normal | Geçici | Ek | Mülga | Fıkra | Bent | Kelime | Karakter | Ort. madde (kel.) | Medyan | Maks |",
           "|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    tr_ad = {"giris": "giriş", "ek_bolum": "ek bölüm", "paragraf": "karar paragrafı", "ek_kalem": "ek kalemi"}

    def disi(d):
        return ", ".join(f"{tr_ad.get(k, k)} {v}" for k, v in sorted(d.items())) or "—"
    for b in ist["belgeler"]:
        u = b["madde_uzunlugu_kelime"]
        sat.append(f"| {b['belge_id']} | {b.get('kaynak_turu', 'pdf')} | {b['sayfa']} | {b['birim_sayisi']} | {disi(b.get('madde_disi_birim', {}))} | "
                   f"{b['madde_sayisi_toplam']} | {b['madde_normal']} | {b['madde_gecici']} | "
                   f"{b['madde_ek']} | {b['madde_mulga']} | {b['fikra_sayisi']} | {b['bent_sayisi']} | {b['kelime_sayisi']:,} | "
                   f"{b['karakter_sayisi']:,} | {u['ortalama']} | {u['medyan']} | {u['maks']} |")
    t = ist["toplam"]
    sat.append(f"| **TOPLAM** ({t['belge_sayisi']} belge) | | {t['sayfa']} | {t['birim_sayisi']} | {disi(t.get('madde_disi_birim', {}))} | {t['madde_sayisi_toplam']} | {t['madde_normal']} | {t['madde_gecici']} | {t['madde_ek']} | "
               f"{t['madde_mulga']} | {t['fikra_sayisi']} | {t['bent_sayisi']} | {t['kelime_sayisi']:,} | {t['karakter_sayisi']:,} | "
               f"{t['madde_uzunlugu_kelime']['ortalama']} | {t['madde_uzunlugu_kelime']['medyan']} | {t['madde_uzunlugu_kelime']['maks']} |")
    sat += ["", "Notlar:",
            "- *Madde (top.)* = normal + geçici + ek + mükerrer maddeler (mülga dahil). *Mülga* = metni tamamen yürürlükten kaldırılmış maddeler.",
            "- Madde uzunluğu istatistikleri mülga olmayan maddeler üzerinden, kelime = boşlukla ayrılmış dizgi.",
            "- Kelime/karakter sayıları temiz tam metin üzerinden (sayfa işaretleri ve dipnotlar hariç).",
            "- Fıkra sayısı yapısal ayrıştırmaya dayanır; numarasız fıkralı eski tip metinlerde sezgiseldir (bkz. SEMA.md). DOCX ekte 'Fıkra' sütunu alt kalem (1.1, 1.2 …) sayısıdır.",
            "- *Madde-dışı birim*: giriş (künye/başlangıç), ek bölüm (son maddeden sonraki cetvel/tablo/son notlar), karar paragrafı (madde yapısı olmayan kurul kararı; yedek bölümleme), ek kalemi (DOCX tebliğ ekinin üst kategorileri). Bunlar madde sayısına ve madde uzunluğu istatistiklerine katılmaz.",
            "- DOCX kaynakta sayfa bilgisi yoktur; sayfa = 1 kabul edilir.", ""]
    for b in ist["belgeler"]:
        sat.append(f"## {b['belge_id']}")
        sat.append(f"- Bölümleme: {b['bolumleme']}; birim türleri: {b['birim_turleri']}")
        sat.append(f"- Dipnot sayısı: {b['dipnot_sayisi']}; temizlik: {b['temizlik']}")
        sat.append("- En uzun 3 madde: " + "; ".join(f"{x['birim_id'].split('#')[1]} ({x['baslik']}, {x['kelime']} kel.)" for x in b["en_uzun_3_madde"]))
        sat.append("")
    return "\n".join(sat)


def main():
    ap = argparse.ArgumentParser(description="Yapisal korpus olusturucu (Faz 2.1)")
    ap.add_argument("--kisi", required=True, help="korpus/<kisi>/ klasoru (or. eren, kenan)")
    ap.add_argument("--korpus-kok", default=str(PROJE_KOK / "korpus"), help="korpus kok klasoru")
    ap.add_argument("--belge", action="append", help="yalniz bu belge_id(ler)i isle (dosya adi govdesi)")
    ap.add_argument("--tablo-yok", action="store_true", help="tablo tespitini kapat (hizli)")
    args = ap.parse_args()

    kisi_dizin = Path(args.korpus_kok) / args.kisi
    pdf_dizin = kisi_dizin / "pdf"
    if not pdf_dizin.is_dir():
        sys.exit(f"HATA: {pdf_dizin} yok")
    metin_dizin = kisi_dizin / "metin"
    metin_dizin.mkdir(exist_ok=True)
    meta = belgeler_json_oku(kisi_dizin)

    # kaynaklar: pdf/*.pdf (belgeler.json'da korpusta:false olanlar haric) + belgeler.json'daki korpusta:true .docx kayitlari
    kaynaklar = []
    for pdf in sorted(pdf_dizin.glob("*.pdf")):
        kayit = meta.get(pdf.stem)
        if kayit and kayit.get("korpusta") is False:
            print(f"[{args.kisi}] {pdf.name}: belgeler.json'da korpusta:false, atlandi")
            continue
        bid = kayit["belge_id"].strip() if kayit and isinstance(kayit.get("belge_id"), str) and kayit["belge_id"].strip() else pdf.stem
        kaynaklar.append((bid, pdf, kayit, "pdf"))
    gorulen = set()
    for kayit in meta.values():
        if id(kayit) in gorulen:
            continue
        gorulen.add(id(kayit))
        dosya = kayit.get("dosya")
        if kayit.get("korpusta") is False or not isinstance(dosya, str) or not dosya.lower().endswith(".docx"):
            continue
        yol = kisi_dizin / dosya
        if not yol.exists():
            print(f"   UYARI: belgeler.json'daki DOCX bulunamadi: {yol}")
            continue
        kaynaklar.append((kayit.get("belge_id") or yol.stem, yol, kayit, "docx"))
    if args.belge:
        kaynaklar = [k for k in kaynaklar if k[0] in set(args.belge)]
    if not kaynaklar:
        sys.exit("HATA: islenecek belge yok")

    # --belge ile kismi calistirmada diger belgelerin birimleri korunur
    jsonl_yol = kisi_dizin / "maddeler.jsonl"
    ist_yol = kisi_dizin / "istatistik.json"
    islenen = {k[0] for k in kaynaklar}
    eski_birimler, eski_ist = [], []
    if args.belge and jsonl_yol.exists():
        for satir in jsonl_yol.read_text(encoding="utf-8").splitlines():
            if satir.strip():
                b = json.loads(satir)
                if b["belge_id"] not in islenen:
                    eski_birimler.append(b)
        if ist_yol.exists():
            eski_ist = [x for x in json.loads(ist_yol.read_text(encoding="utf-8"))["belgeler"] if x["belge_id"] not in islenen]

    tum_birimler = list(eski_birimler)
    belge_ist = list(eski_ist)
    for belge_id, pdf, kayit, kaynak_turu in kaynaklar:
        print(f"[{args.kisi}] {pdf.name} -> {belge_id}")
        if kaynak_turu == "docx":
            belge_adi = belge_adi_bul(kayit, [])
            paragraflar, birimler, kategorili = docx_isle(pdf, belge_id, belge_adi)
            if kayit:
                for b in birimler:
                    b["belge_kisa_ad"] = kayit.get("kisa_ad")
                    b["belge_turu"] = kayit.get("tur")
            temiz = metin_dosyasi(paragraflar)
            (metin_dizin / f"{belge_id}.txt").write_text(temiz, encoding="utf-8")
            (metin_dizin / f"{belge_id}.dipnotlar.json").write_text("[]", encoding="utf-8")
            rapor = {"kaynak": "docx (sayfa bilgisi yok; tum birimler sayfa 1)", "pdf_sha256": None,
                     "kaynak_sha256": sha256_dosya(pdf)}
            ist = istatistik_hesapla(belge_id, 1, birimler, temiz, [], rapor, False)
            ist["bolumleme"] = "ek_kalem" if kategorili else "yedek_paragraf"
            ist["pdf"] = None
            ist["kaynak_dosya"] = pdf.relative_to(kisi_dizin).as_posix()
            ist["kaynak_turu"] = "docx"
            belge_ist.append(ist)
            tum_birimler.extend(birimler)
            print(f"   birim={len(birimler)} alt_kalem={ist['fikra_sayisi']} kelime={ist['kelime_sayisi']} bolumleme={ist['bolumleme']}")
            continue
        doc, paragraflar, dipnotlar, rapor, duzen = belge_isle(pdf, belge_id, tablo_tespit=not args.tablo_yok)
        belge_adi = belge_adi_bul(kayit, paragraflar)
        birimler, madde_yapisi = yapilandir(belge_id, paragraflar, dipnotlar, belge_adi)
        if kayit:
            for b in birimler:
                b["belge_kisa_ad"] = kayit.get("kisa_ad")
                b["belge_turu"] = kayit.get("tur")
        temiz = metin_dosyasi(paragraflar)
        (metin_dizin / f"{belge_id}.txt").write_text(temiz, encoding="utf-8")
        (metin_dizin / f"{belge_id}.dipnotlar.json").write_text(
            json.dumps(dipnotlar, ensure_ascii=False, indent=1), encoding="utf-8")
        rapor["duzen"] = duzen
        rapor["pdf_sha256"] = sha256_dosya(pdf)
        ist = istatistik_hesapla(belge_id, len(doc), birimler, temiz, dipnotlar, rapor, madde_yapisi)
        ist["pdf"] = pdf.name
        ist["kaynak_dosya"] = "pdf/" + pdf.name
        ist["kaynak_turu"] = "pdf"
        belge_ist.append(ist)
        tum_birimler.extend(birimler)
        print(f"   sayfa={len(doc)} birim={len(birimler)} madde={ist['madde_normal']} gecici={ist['madde_gecici']} "
              f"ek={ist['madde_ek']} mulga={ist['madde_mulga']} fikra={ist['fikra_sayisi']} kelime={ist['kelime_sayisi']}"
              f" bolumleme={ist['bolumleme']}")
        doc.close()

    if not args.belge:
        # tam calistirmada PDF'i artik olmayan belgelerin eski metin ciktilarini temizle
        gecerli = {x["belge_id"] for x in belge_ist}
        for f in list(metin_dizin.glob("*.txt")) + list(metin_dizin.glob("*.dipnotlar.json")):
            kok = f.name[:-len(".dipnotlar.json")] if f.name.endswith(".dipnotlar.json") else f.stem
            if kok not in gecerli:
                print(f"   eski cikti silindi (kaynagi yok / korpus disi): {f.name}")
                f.unlink()

    sira = {b["belge_id"]: i for i, b in enumerate(sorted(belge_ist, key=lambda x: x["belge_id"]))}
    tum_birimler.sort(key=lambda b: (sira.get(b["belge_id"], 999), b["sira"]))
    belge_ist.sort(key=lambda x: x["belge_id"])
    with open(jsonl_yol, "w", encoding="utf-8") as f:
        for b in tum_birimler:
            f.write(json.dumps(b, ensure_ascii=False) + "\n")

    maddeler = [b for b in tum_birimler if b["madde_turu"] in ("madde", "gecici", "ek", "mukerrer") and not b["mulga"]]
    uz = [b["kelime_sayisi"] for b in maddeler] or [0]
    toplam = {k: sum(x[k] for x in belge_ist) for k in
              ("sayfa", "birim_sayisi", "madde_sayisi_toplam", "madde_normal", "madde_gecici", "madde_ek", "madde_mukerrer",
               "madde_mulga", "fikra_sayisi", "bent_sayisi", "dipnot_sayisi", "kelime_sayisi", "karakter_sayisi")}
    toplam["belge_sayisi"] = len(belge_ist)
    md = collections.Counter()
    for x in belge_ist:
        md.update(x.get("madde_disi_birim", {}))
    toplam["madde_disi_birim"] = dict(md)
    toplam["madde_uzunlugu_kelime"] = {"ortalama": round(statistics.mean(uz), 1), "medyan": round(float(statistics.median(uz)), 1), "maks": max(uz)}
    ist = {"kisi": args.kisi, "belgeler": belge_ist, "toplam": toplam}
    ist_yol.write_text(json.dumps(ist, ensure_ascii=False, indent=1), encoding="utf-8")
    (kisi_dizin / "istatistik.md").write_text(istatistik_md(ist), encoding="utf-8")
    print(f"Yazildi: {jsonl_yol} ({len(tum_birimler)} birim), {ist_yol}, istatistik.md, metin/")


if __name__ == "__main__":
    main()

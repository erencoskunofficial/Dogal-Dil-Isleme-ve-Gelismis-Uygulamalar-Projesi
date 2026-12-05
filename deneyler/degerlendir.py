"""Faz 3 / Faz 5 değerlendirmesi: kör puanlama paketleri, kontrol ve özet.

Adımlar (proje kökünden; --faz verilmezse 3):
  1) py -X utf8 -I deneyler/degerlendir.py hazirla [--faz 5]
       Cevapları model adı gizlenmiş, karıştırılmış öğelere çevirir; 3 pakete böler.
       Paketler: deneyler/sonuclar/fazN/yargi/paketN/parca_XX.md
       Model eşleşmesi: yargi/eslesme.json (puanlama bitene kadar açılmaz)
       Faz 5'te her öğede modele verilen 5 kaynak da gösterilir (sadakat puanı için).
  2) Yargıç ajanlar her parca_XX.md için puanN/parca_XX.jsonl yazar
       (talimat: deneyler/istemler/yargic_faz3.md, Faz 5'te yargic_faz5.md)
  3) py -X utf8 -I deneyler/degerlendir.py dogrula [--faz 5]
       Eksik/bozuk puan satırlarını listeler.
  4) Denetçi düzeltmeleri (varsa) yargi/denetim.jsonl dosyasına yazılır:
       {"oge_id": ..., "dogruluk": ..., ... , "denetim_notu": ...}  (yalnızca değişen alanlar)
       Denetlenen ama değişmeyen öğeler: {"oge_id": ..., "onay": true}
  5) py -X utf8 -I deneyler/degerlendir.py birlestir [--faz 5]
       Eşleşmeyi açar, metrikleri hesaplar: sonuclar/fazN/ozet.md, puanlar.jsonl
"""
import argparse
import collections
import json
import pathlib
import random

KOK = pathlib.Path(__file__).resolve().parent.parent
V1 = KOK / "surumler" / "v1.0"
MODELLER = ["gpt-6.1-terra", "deepseek-flash", "gemma4"]
PAKET_SAYISI = 3
PARCA_BOYU = 10

ATIF = {"dogru", "kismen", "yanlis", "yok", "uygulanmaz"}
SADAKAT = {"tam", "kismen", "degil", "uygulanmaz"}

# --faz ile ayarlanır
FAZ = 3
F = KOK / "deneyler" / "sonuclar" / "faz3"
YARGI = F / "yargi"
TOHUM = 20261201
ALANLAR = {"oge_id", "dogruluk", "reddetti", "atif", "mulga", "gerekce"}


def ayarla(faz):
    global FAZ, F, YARGI, TOHUM, ALANLAR
    FAZ = faz
    F = KOK / "deneyler" / "sonuclar" / f"faz{faz}"
    YARGI = F / "yargi"
    if faz == 5:
        TOHUM = 20261205
        ALANLAR = ALANLAR | {"sadakat"}


def jsonl(yol):
    return [json.loads(s) for s in yol.read_text(encoding="utf-8").splitlines() if s.strip()]


def belgeler():
    adlar = {}
    for kisi in ("eren", "kenan"):
        for b in json.loads((V1 / "korpus" / kisi / "belgeler.json").read_text(encoding="utf-8")):
            adlar[b["belge_id"]] = f"{b.get('resmi_ad') or b['kisa_ad']} ({b['kisa_ad']})"
    return adlar


def sorular():
    s = {}
    for f in sorted((V1 / "testseti").glob("*_sorular.jsonl")):
        for k in jsonl(f):
            s[k["soru_id"]] = k
    return s


def kaynaklar_md(kaynaklar, B):
    satirlar = []
    for i, c in enumerate(kaynaklar, 1):
        metin = c["metin"].split("\n", 1)
        metin = metin[1].strip() if len(metin) == 2 and metin[0].startswith("[") else c["metin"].strip()
        yer = f"madde {c['madde_no']}" + (f", fıkra {c['fikra_no']}" if c.get("fikra_no") else "")
        satirlar.append(f"[Kaynak {i}] {B.get(c['belge_id'], c['belge_id'])}, {yer}\n> "
                        + metin.replace("\n", "\n> "))
    return "\n\n".join(satirlar)


def hazirla(_):
    S = sorular()
    B = belgeler()
    baglam = {}
    if FAZ == 5:
        baglam = {k["soru_id"]: k["kaynaklar"] for k in jsonl(F / "baglam.jsonl")}
    ogeler = []
    for m in MODELLER:
        yol = F / f"{m}.jsonl"
        kayitlar = {k["soru_id"]: k for k in jsonl(yol) if not k.get("hata")}
        eksik = sorted(set(S) - set(kayitlar))
        if eksik:
            raise SystemExit(f"{m}: {len(eksik)} soru eksik/hatalı: {eksik[:10]}")
        for sid, k in kayitlar.items():
            ogeler.append({"model": m, "soru_id": sid, "cevap": k["cevap"],
                           "finish_reason": k.get("finish_reason")})
    rng = random.Random(TOHUM)
    rng.shuffle(ogeler)
    eslesme = {}
    for i, o in enumerate(ogeler, 1):
        o["oge_id"] = f"X{i:03d}"
        eslesme[o["oge_id"]] = {"model": o["model"], "soru_id": o["soru_id"]}
    YARGI.mkdir(parents=True, exist_ok=True)
    (YARGI / "eslesme.json").write_text(json.dumps(eslesme, ensure_ascii=False, indent=1), encoding="utf-8")

    for p in range(PAKET_SAYISI):
        paket = ogeler[p::PAKET_SAYISI]
        klasor = YARGI / f"paket{p + 1}"
        klasor.mkdir(exist_ok=True)
        (YARGI / f"puan{p + 1}").mkdir(exist_ok=True)
        for j in range(0, len(paket), PARCA_BOYU):
            parca = paket[j:j + PARCA_BOYU]
            satirlar = [f"# Paket {p + 1}, parça {j // PARCA_BOYU + 1:02d} ({len(parca)} öğe)\n"]
            for o in parca:
                s = S[o["soru_id"]]
                dayanak = "\n".join(
                    f"  - {B.get(d['belge_id'], d['belge_id'])}, madde {d.get('madde')}"
                    + (f", fıkra {d['fikra']}" if d.get("fikra") else "")
                    + (f", bent {d['bent']}" if d.get("bent") else "")
                    + (f" — alıntı: \"{d['alinti']}\"" if d.get("alinti") else "")
                    for d in s.get("dayanaklar") or []) or "  - (yok: soru cevapsız)"
                cevap = o["cevap"].strip() or "(BOŞ CEVAP: model cevap üretmedi)"
                if o["finish_reason"] == "length":
                    cevap += "\n\n[NOT: cevap uzunluk sınırında kesildi]"
                kaynak = ""
                if FAZ == 5:
                    kaynak = (f"**Modele verilen kaynaklar** (sadakat bunlara göre puanlanır):\n\n"
                              f"{kaynaklar_md(baglam[o['soru_id']], B)}\n\n")
                satirlar.append(
                    f"\n---\n\n## Öğe {o['oge_id']}\n\n"
                    f"- soru_tipi: {s['soru_tipi']}\n- cevaplanabilir: {str(s['cevaplanabilir']).lower()}\n\n"
                    f"**Soru:** {s['soru']}\n\n"
                    f"**Altın cevap:** {s.get('beklenen_cevap') or '(korpusta cevap yok)'}\n\n"
                    f"**Anahtar bilgiler:** {'; '.join(s.get('anahtar_bilgiler') or []) or '-'}\n\n"
                    f"**Dayanaklar:**\n{dayanak}\n\n"
                    f"**Notlar:** {s.get('notlar') or '-'}\n\n"
                    f"{kaynak}"
                    f"**Modelin cevabı:**\n\n<cevap>\n{cevap}\n</cevap>\n")
            (klasor / f"parca_{j // PARCA_BOYU + 1:02d}.md").write_text("".join(satirlar), encoding="utf-8")
    print(f"{len(ogeler)} öğe, {PAKET_SAYISI} paket → {YARGI}")


def puanlari_oku():
    puan, sorunlar = {}, []
    for p in range(1, PAKET_SAYISI + 1):
        for f in sorted((YARGI / f"puan{p}").glob("parca_*.jsonl")):
            for n, s in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if not s.strip():
                    continue
                try:
                    k = json.loads(s)
                except json.JSONDecodeError:
                    sorunlar.append(f"{f.name}:{n} JSON bozuk")
                    continue
                if not ALANLAR <= set(k):
                    sorunlar.append(f"{f.name}:{n} eksik alan {ALANLAR - set(k)}")
                elif k["dogruluk"] not in (0, 0.5, 1) or k["atif"] not in ATIF \
                        or not isinstance(k["reddetti"], bool) or not isinstance(k["mulga"], bool) \
                        or (FAZ == 5 and k["sadakat"] not in SADAKAT):
                    sorunlar.append(f"{f.name}:{n} geçersiz değer {k}")
                else:
                    k["paket"] = p
                    puan[k["oge_id"]] = k
    return puan, sorunlar


def dogrula(_):
    beklenen = set(json.loads((YARGI / "eslesme.json").read_text(encoding="utf-8")))
    puan, sorunlar = puanlari_oku()
    eksik = sorted(beklenen - set(puan))
    fazla = sorted(set(puan) - beklenen)
    print(f"Puanlanan: {len(puan)}/{len(beklenen)}")
    for s in sorunlar:
        print("SORUN:", s)
    if eksik:
        print("EKSİK:", eksik)
    if fazla:
        print("FAZLA:", fazla)
    if not (eksik or fazla or sorunlar):
        print("Tamam: bütün öğeler geçerli.")


def oran(pay, payda):
    return f"{100 * pay / payda:.1f}%" if payda else "-"


def metrikler(r):
    c = [x for x in r if x["cevaplanabilir"]]
    u = [x for x in r if not x["cevaplanabilir"]]
    return {
        "dogruluk": 100 * sum(x["dogruluk"] for x in c) / len(c),
        "tam": oran(sum(x["dogruluk"] == 1 for x in c), len(c)),
        "bilmiyorum": oran(sum(x["dogruluk"] == 1 for x in u), len(u)),
        "red": oran(sum(x["reddetti"] for x in c), len(c)),
        "atif_dogru": oran(sum(x["atif"] == "dogru" for x in c), len(c)),
        "atif_yanlis": oran(sum(x["atif"] == "yanlis" for x in c), len(c)),
    }


def birlestir(_):
    S = sorular()
    eslesme = json.loads((YARGI / "eslesme.json").read_text(encoding="utf-8"))
    puan, sorunlar = puanlari_oku()
    if sorunlar or set(puan) != set(eslesme):
        raise SystemExit("Önce 'dogrula' temiz geçmeli.")
    denetim = {}
    if (YARGI / "denetim.jsonl").exists():
        denetim = {k["oge_id"]: k for k in jsonl(YARGI / "denetim.jsonl")}

    duzeltilebilir = ("dogruluk", "reddetti", "atif", "mulga") + (("sadakat",) if FAZ == 5 else ())
    satirlar, degisen = [], 0
    for oid, k in puan.items():
        son = dict(k)
        d = denetim.get(oid)
        if d:
            alanlar = [a for a in duzeltilebilir if a in d and d[a] != k[a]]
            if alanlar:
                degisen += 1
            for a in alanlar:
                son[a] = d[a]
            son["denetim"] = {"degisen": alanlar, "not": d.get("denetim_notu")}
        e = eslesme[oid]
        s = S[e["soru_id"]]
        son.update(model=e["model"], soru_id=e["soru_id"], soru_tipi=s["soru_tipi"],
                   zorluk=s.get("zorluk"), cevaplanabilir=s["cevaplanabilir"])
        satirlar.append(son)
    satirlar.sort(key=lambda r: (r["model"], r["soru_id"]))
    (F / "puanlar.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in satirlar),
                                     encoding="utf-8")

    # kullanım/maliyet
    kullanim = {}
    for m in MODELLER:
        ks = [k for k in jsonl(F / f"{m}.jsonl") if not k.get("hata")]
        u = lambda a: sum((k.get("usage") or {}).get(a) or 0 for k in ks)
        kullanim[m] = (u("prompt_tokens"), u("completion_tokens"),
                       sum(1 for k in ks if k.get("finish_reason") == "length"),
                       sum(k.get("sure_sn") or 0 for k in ks) / max(len(ks), 1))

    if FAZ == 3:
        o = ["# Faz 3 sonuçları: RAG'sız baseline\n",
             "Test seti: `surumler/v1.0` (100 soru: 86 cevaplanabilir, 14 cevapsız). "
             "Yargıç: 3 Claude Sonnet 5.5 ajanı, kör ve karışık sırayla; denetim: Claude Opus 5.5. "
             f"Talimat: `deneyler/istemler/yargic_faz3.md`. Denetim: {len(denetim)} öğe incelendi (ajanların emin olmadığı 25 + rastgele 15), değişen: {degisen}.\n"]
    else:
        emin_degil = sum(1 for k in puan.values() if k.get("emin") is False)
        o = ["# Faz 5 sonuçları: RAG + model\n",
             "Test seti: `surumler/v1.0` (100 soru: 86 cevaplanabilir, 14 cevapsız). "
             "Her soruya Faz 4'te seçilen aramanın (fıkra + multilingual-e5-large, `deneyler/faz4/ara.py`) "
             "ilk 5 fıkrası bağlam olarak verildi; üç model aynı bağlamı gördü (`baglam.jsonl`). "
             "Yargıç: 3 Claude Sonnet 5.5 ajanı, kör ve karışık sırayla; denetim: Claude Opus 5.5. "
             f"Talimat: `deneyler/istemler/yargic_faz5.md`. Denetim: {len(denetim)} öğe incelendi "
             f"(ajanların emin olmadığını işaretlediği {emin_degil} öğe, bütün \"kısmen\" atıflar, sadakati "
             f"tam olmayanlar ve 0 puanlılar + rastgele 15; 2 Opus denetçi), değişen: {degisen}. "
             "Denetimde atıf için tek kural uygulandı: modelin \"uygulanmaz\" diye ayırdığı ya da cevabı "
             "destekleyen ek kaynak atıfları \"kısmen\"e düşürmez.\n"]
    o += ["\n## Ana tablo\n",
          "| Model | Doğruluk (86 cevaplanabilir) | Tam doğru (1 puan) | \"Bilmiyorum\" (14 cevapsız) | Gereksiz reddetme | Atıf doğru | Yanlış atıf |"
          + (" Sadakat tam |" if FAZ == 5 else ""),
          "|---|---|---|---|---|---|---|" + ("---|" if FAZ == 5 else "")]
    for m in MODELLER:
        r = [x for x in satirlar if x["model"] == m]
        mt = metrikler(r)
        satir = (f"| {m} | {mt['dogruluk']:.1f} | {mt['tam']} | {mt['bilmiyorum']} | {mt['red']} "
                 f"| {mt['atif_dogru']} | {mt['atif_yanlis']} |")
        if FAZ == 5:
            iddiali = [x for x in r if x["sadakat"] != "uygulanmaz"]
            satir += f" {oran(sum(x['sadakat'] == 'tam' for x in iddiali), len(iddiali))} |"
        o.append(satir)
    o += ["\n- **Doğruluk:** cevaplanabilir sorularda ortalama puan (0 / 0,5 / 1) × 100.",
          "- **\"Bilmiyorum\":** cevapsız sorularda uydurmadan \"bilmiyorum\" deme oranı (tam puan).",
          "- **Gereksiz reddetme:** cevaplanabilir sorularda \"bilmiyorum\" deme oranı.",
          "- **Atıf doğru / yanlış:** cevaplanabilir sorularda doğru belge + madde gösterme / gösterilen atıfın altın dayanakla hiç eşleşmemesi."]
    if FAZ == 5:
        o.append("- **Sadakat tam:** olgusal iddia içeren cevaplardan (100 sorunun hepsi), bütün iddiaları "
                 "modele verilen kaynaklarda bulunanların oranı. Doğruluktan bağımsızdır.")
    o.append("- Yargıçların `mulga` işaretlemesi tutarsız bulunduğu için tabloya alınmadı (puanlar.jsonl içinde duruyor).\n")

    if FAZ == 5:
        f3p = KOK / "deneyler" / "sonuclar" / "faz3" / "puanlar.jsonl"
        if f3p.exists():
            p3 = jsonl(f3p)
            o += ["\n## RAG'sız (Faz 3) ve RAG'lı (Faz 5) karşılaştırma\n",
                  "| Model | Doğruluk F3 → F5 | Tam doğru F3 → F5 | \"Bilmiyorum\" F3 → F5 | Gereksiz reddetme F3 → F5 | Atıf doğru F3 → F5 | Yanlış atıf F3 → F5 |",
                  "|---|---|---|---|---|---|---|"]
            for m in MODELLER:
                a = metrikler([x for x in p3 if x["model"] == m])
                b = metrikler([x for x in satirlar if x["model"] == m])
                o.append(f"| {m} | {a['dogruluk']:.1f} → **{b['dogruluk']:.1f}** | {a['tam']} → {b['tam']} "
                         f"| {a['bilmiyorum']} → {b['bilmiyorum']} | {a['red']} → {b['red']} "
                         f"| {a['atif_dogru']} → {b['atif_dogru']} | {a['atif_yanlis']} → {b['atif_yanlis']} |")
        o += ["\n## Sadakat dağılımı (100 soru)\n",
              "| Model | tam | kısmen | değil | uygulanmaz |", "|---|---|---|---|---|"]
        for m in MODELLER:
            c = collections.Counter(x["sadakat"] for x in satirlar if x["model"] == m)
            o.append(f"| {m} | {c['tam']} | {c['kismen']} | {c['degil']} | {c['uygulanmaz']} |")

    o += ["\n## Soru tipine göre doğruluk\n",
          "| Soru tipi | n | " + " | ".join(MODELLER) + " |",
          "|---|---|" + "---|" * len(MODELLER)]
    tipler = collections.Counter(s["soru_tipi"] for s in S.values())
    for t in ["tek_madde_olgu", "tek_madde_kosul", "cok_madde_ayni_belge", "cok_belge", "yanlis_oncul", "cevapsiz"]:
        hucre = []
        for m in MODELLER:
            r = [x for x in satirlar if x["model"] == m and x["soru_tipi"] == t]
            hucre.append(f"{100 * sum(x['dogruluk'] for x in r) / len(r):.1f}")
        o.append(f"| {t} | {tipler[t]} | " + " | ".join(hucre) + " |")
    o += ["\n## Atıf dağılımı (cevaplanabilir 86 soru)\n",
          "| Model | doğru | kısmen | yanlış | yok |", "|---|---|---|---|---|"]
    for m in MODELLER:
        c = collections.Counter(x["atif"] for x in satirlar if x["model"] == m and x["cevaplanabilir"])
        o.append(f"| {m} | {c['dogru']} | {c['kismen']} | {c['yanlis']} | {c['yok']} |")
    o += ["\n## Kullanım\n", "| Model | Girdi token | Çıktı token | Sınırda kesilen | Ort. süre (sn) |",
          "|---|---|---|---|---|"]
    for m, (gi, ci, kes, sure) in kullanim.items():
        o.append(f"| {m} | {gi:,} | {ci:,} | {kes} | {sure:.1f} |")
    (F / "ozet.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("\n".join(o))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("adim", choices=["hazirla", "dogrula", "birlestir"])
    ap.add_argument("--faz", type=int, choices=[3, 5], default=3)
    a = ap.parse_args()
    ayarla(a.faz)
    {"hazirla": hazirla, "dogrula": dogrula, "birlestir": birlestir}[a.adim](a)

"""Veri setini dondurma (Faz 2.3).

Dondurma = o anki korpus + test seti dosyalarının değişmez bir kopyasını
surumler/<surum>/ altına almak ve her dosyanın SHA-256 özetini MANIFEST.json'a yazmak.
Sonraki fazlar (3-5) yalnızca dondurulmuş sürümü okur; böylece deneyler tekrarlanabilir olur.

Kullanım:
    py -X utf8 -I araclar/dondur.py --surum eren-v1.0 --kisiler eren
    py -X utf8 -I araclar/dondur.py --surum v1.0 --kisiler eren kenan     # 100 soruluk ortak sürüm
    py -X utf8 -I araclar/dondur.py --kontrol eren-v1.0                    # sonradan bütünlük kontrolü
"""
import argparse
import datetime as dt
import hashlib
import json
import shutil
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SURUMLER = KOK / "surumler"


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def satir_say(p: Path) -> int:
    return sum(1 for s in p.read_text(encoding="utf-8").splitlines() if s.strip())


def dondur(surum: str, kisiler):
    hedef = SURUMLER / surum
    if hedef.exists():
        sys.exit(f"HATA: {hedef} zaten var. Donmuş sürüm üzerine yazılmaz; yeni sürüm adı verin.")
    dosyalar = []
    for k in kisiler:
        kd = KOK / "korpus" / k
        for alt in ["pdf", "ek", "metin"]:
            dosyalar += sorted((kd / alt).glob("*"))
        for ad in ["belgeler.json", "maddeler.jsonl", "istatistik.json", "istatistik.md", "dogrulama_raporu.md"]:
            if (kd / ad).exists():
                dosyalar.append(kd / ad)
        for ad in [f"{k}_sorular.jsonl", f"{k}_kalite_raporu.md"]:
            p = KOK / "testseti" / ad
            if p.exists():
                dosyalar.append(p)
    for ortak in [KOK / "korpus" / "SEMA.md", KOK / "testseti" / "SORU_TASARIMI.md"]:
        if ortak.exists():
            dosyalar.append(ortak)
    eksik = [k for k in kisiler if not (KOK / "testseti" / f"{k}_sorular.jsonl").exists()]
    if eksik:
        sys.exit(f"HATA: soru dosyası eksik: {eksik}")

    kayit = []
    for p in dosyalar:
        if not p.is_file():
            continue
        rel = p.relative_to(KOK)
        q = hedef / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, q)
        kayit.append({"yol": rel.as_posix(), "sha256": sha(q), "bayt": q.stat().st_size})

    manifest = {
        "surum": surum,
        "dondurma_zamani": dt.datetime.now().isoformat(timespec="seconds"),
        "kisiler": kisiler,
        "soru_sayisi": {k: satir_say(KOK / "testseti" / f"{k}_sorular.jsonl") for k in kisiler},
        "birim_sayisi": {k: satir_say(KOK / "korpus" / k / "maddeler.jsonl")
                         for k in kisiler if (KOK / "korpus" / k / "maddeler.jsonl").exists()},
        "dosyalar": kayit,
    }
    (hedef / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    for d in hedef.rglob("*"):
        if d.is_file():
            d.chmod(0o444)  # salt okunur
    print(f"Donduruldu: {hedef}  ({len(kayit)} dosya)")
    print(json.dumps({k: v for k, v in manifest.items() if k != "dosyalar"}, ensure_ascii=False, indent=2))


def kontrol(surum: str):
    hedef = SURUMLER / surum
    m = json.loads((hedef / "MANIFEST.json").read_text(encoding="utf-8"))
    bozuk = [d["yol"] for d in m["dosyalar"] if sha(hedef / d["yol"]) != d["sha256"]]
    if bozuk:
        sys.exit("BÜTÜNLÜK HATASI:\n" + "\n".join(bozuk))
    print(f"{surum}: {len(m['dosyalar'])} dosya, tüm özetler tutarlı.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--surum")
    ap.add_argument("--kisiler", nargs="+", default=["eren"])
    ap.add_argument("--kontrol")
    a = ap.parse_args()
    if a.kontrol:
        kontrol(a.kontrol)
    elif a.surum:
        dondur(a.surum, a.kisiler)
    else:
        ap.error("--surum veya --kontrol gerekli")

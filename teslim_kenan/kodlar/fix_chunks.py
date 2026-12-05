import json
import re
from collections import defaultdict
from pathlib import Path
from transformers import AutoTokenizer

# --- AYARLAR ---
BASE_DIR = Path("D:/Code/Yuksek_Lisans/Dogal_Dil/Rag_Proje")
INPUT_FIKRA_JSONL = BASE_DIR / "veri/chunks/chunks_fikra.jsonl"
OUT_DIR = BASE_DIR / "veri/processed_chunks"
OUT_DIR.mkdir(parents=True, exist_ok=True)

TOKENIZER_NAME = "BAAI/bge-m3"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

tokenizer = AutoTokenizer.from_pretrained(TOKENIZER_NAME)

ATIF_PATTERN = re.compile(
    r"(\d+\s*sayılı\s*(?:Kanun|Kararname|Yönetmelik|Tebliğ)\w*|"
    r"\d+\s*(?:inci|ıncı|uncu|üncü|nci|ncı|ncu|ncü)\s*madde\w*|"
    r"Madde\s*\d+|geçici\s*\d+\s*(?:inci|ıncı|uncu|üncü)\s*madde\w*)",
    re.IGNORECASE,
)

MULGA_PATTERN = re.compile(r"^\(\d+\)\s*\(Mülga:[^)]+\)\s*$", re.IGNORECASE)


def count_tokens(text: str) -> int:
    return len(tokenizer.encode(text, add_special_tokens=False))


def extract_clean_body(enriched_text: str) -> str:
    if enriched_text.startswith("[") and "]\n" in enriched_text:
        return enriched_text.split("]\n", 1)[1].strip()
    return enriched_text.strip()


def to_hashable_key(val, fallback: str = "") -> str:
    if isinstance(val, list):
        parts = [str(x) for x in val if x is not None]
        return " > ".join(parts) if parts else fallback
    if val is None or val == "":
        return fallback
    return str(val)


def load_and_fix_fikra_chunks(filepath: Path):
    cleaned = []
    skipped_broken = 0
    skipped_mulga = 0

    with open(filepath, "r", encoding="utf-8") as f:
        for line_no, raw_line in enumerate(f, 1):
            raw_line = raw_line.strip()
            if not raw_line:
                continue
            try:
                rec = json.loads(raw_line)
            except json.JSONDecodeError:
                print(f"[UYARI] Satır {line_no} bozuk/kesik JSON, atlandı: {raw_line[:60]}...")
                skipped_broken += 1
                continue

            chunk_id = str(rec.get("chunk_id", ""))
            body = extract_clean_body(rec.get("metin", ""))

            if MULGA_PATTERN.match(body) or len(body) < 15:
                skipped_mulga += 1
                continue

            if "#gecici" in chunk_id:
                gecici_no = re.search(r"#gecici(\d+)", chunk_id)
                g_num = gecici_no.group(1) if gecici_no else to_hashable_key(rec.get("madde_no"), "1")
                rec["madde_no"] = f"Geçici {g_num}"
                rec["madde_baslik"] = f"GEÇİCİ MADDE {g_num}"
            elif "#ek" in chunk_id:
                ek_no = re.search(r"#ek(\d+)", chunk_id)
                e_num = ek_no.group(1) if ek_no else to_hashable_key(rec.get("madde_no"), "1")
                rec["madde_no"] = f"Ek {e_num}"
                rec["madde_baslik"] = f"EK MADDE {e_num}"

            kanun_adi = to_hashable_key(rec.get("kanun_adi"), "")
            bolum = to_hashable_key(rec.get("bolum"), "")
            madde_str = to_hashable_key(rec.get("madde_no"), "")
            madde_lbl = madde_str if madde_str.startswith(("Geçici", "Ek")) else f"Madde {madde_str}"
            fikra_no = to_hashable_key(rec.get("fikra_no"), "1")

            header_parts = [p for p in [kanun_adi, bolum, madde_lbl, f"Fıkra {fikra_no}"] if p]
            rec["metin"] = f"[{' | '.join(header_parts)}]\n{body}"
            rec["saf_metin"] = body

            rec["ic_atiflar"] = [
                {"metin": m.group(0), "baslangic": m.start(), "bitis": m.end()}
                for m in ATIF_PATTERN.finditer(body)
            ]

            rec["karakter_sayisi"] = len(rec["metin"])
            rec["token_sayisi"] = count_tokens(rec["metin"])
            cleaned.append(rec)

    print(f"Fıkra Chunk Hazır: {len(cleaned)} adet | Kesik atlanan: {skipped_broken} | Mülga atlanan: {skipped_mulga}")
    return cleaned


def build_madde_chunks(fikra_chunks):
    grouped = defaultdict(list)
    for rec in fikra_chunks:
        chunk_id = str(rec.get("chunk_id", ""))
        fallback_id = chunk_id.split("#fikra")[0] if "#fikra" in chunk_id else chunk_id
        ust_id = to_hashable_key(rec.get("ust_yapi"), fallback_id)
        if "#fikra" in chunk_id:
            ust_id = chunk_id.split("#fikra")[0]
        grouped[ust_id].append(rec)

    madde_chunks = []
    for ust_id, items in grouped.items():
        first = items[0]
        kanun_adi = to_hashable_key(first.get("kanun_adi"), "")
        bolum = to_hashable_key(first.get("bolum"), "")
        madde_no = to_hashable_key(first.get("madde_no"), "")
        madde_baslik = to_hashable_key(first.get("madde_baslik"), "")

        madde_lbl = madde_no if madde_no.startswith(("Geçici", "Ek")) else f"Madde {madde_no}"
        header_parts = [p for p in [kanun_adi, bolum, madde_lbl, madde_baslik] if p]

        combined_body = "\n".join(item["saf_metin"] for item in items)
        full_text = f"[{' | '.join(header_parts)}]\n{combined_body}"

        madde_chunks.append({
            "chunk_id": ust_id,
            "kanun_no": to_hashable_key(first.get("kanun_no"), ""),
            "kanun_adi": kanun_adi,
            "bolum": bolum,
            "madde_no": madde_no,
            "madde_baslik": madde_baslik,
            "metin": full_text,
            "saf_metin": combined_body,
            "karakter_sayisi": len(full_text),
            "token_sayisi": count_tokens(full_text),
        })

    print(f"Madde Chunk Hazır: {len(madde_chunks)} adet")
    return madde_chunks


def build_fixed_500_chunks(madde_chunks):
    by_kanun = defaultdict(list)
    for m in madde_chunks:
        k_key = to_hashable_key(m.get("kanun_no")) or to_hashable_key(m.get("kanun_adi"), "unknown")
        by_kanun[k_key].append(m)

    fixed_chunks = []
    for kanun_key, maddeler in by_kanun.items():
        kanun_adi = to_hashable_key(maddeler[0].get("kanun_adi"), kanun_key)
        prefix = f"[{kanun_adi}]\n"
        prefix_tokens = tokenizer.encode(prefix, add_special_tokens=False)
        body_budget = max(50, CHUNK_SIZE - len(prefix_tokens))

        full_kanun_text = "\n\n".join(
            f"{m['madde_baslik']} (Madde {m['madde_no']})\n{m['saf_metin']}" for m in maddeler
        )
        all_tokens = tokenizer.encode(full_kanun_text, add_special_tokens=False)

        step = max(1, body_budget - CHUNK_OVERLAP)
        idx = 0
        for start in range(0, len(all_tokens), step):
            window = all_tokens[start : start + body_budget]
            if not window:
                break
            idx += 1
            chunk_body = tokenizer.decode(window, skip_special_tokens=True).strip()
            full_text = f"{prefix}{chunk_body}"

            fixed_chunks.append({
                "chunk_id": f"{kanun_key}#fixed500_{idx}",
                "kanun_no": kanun_key,
                "kanun_adi": kanun_adi,
                "chunk_index": idx,
                "metin": full_text,
                "saf_metin": chunk_body,
                "karakter_sayisi": len(full_text),
                "token_sayisi": count_tokens(full_text),
            })
            if start + body_budget >= len(all_tokens):
                break

    print(f"Sabit 500 Token Chunk Hazır: {len(fixed_chunks)} adet")
    return fixed_chunks


def save_jsonl(records, path: Path):
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    fikra = load_and_fix_fikra_chunks(INPUT_FIKRA_JSONL)
    madde = build_madde_chunks(fikra)
    fixed500 = build_fixed_500_chunks(madde)

    save_jsonl(fikra, OUT_DIR / "chunks_fikra.jsonl")
    save_jsonl(madde, OUT_DIR / "chunks_madde.jsonl")
    save_jsonl(fixed500, OUT_DIR / "chunks_sabit500.jsonl")
    print(f"Tamamlandı! Çıktılar: {OUT_DIR}")
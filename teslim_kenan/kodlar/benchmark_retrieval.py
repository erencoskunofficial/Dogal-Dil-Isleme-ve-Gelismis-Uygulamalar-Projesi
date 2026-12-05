import gc
import json
import math
import os
import re
import time
from collections import Counter, defaultdict
from pathlib import Path

os.environ.setdefault("HF_HOME", r"D:\hf_cache")
os.environ.setdefault("TMP", r"D:\Temp")
os.environ.setdefault("TEMP", r"D:\Temp")

import numpy as np
import pandas as pd
import torch
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

# --- DOSYA VE DİZİN YOLLARI ---
BASE_DIR = Path(r"D:\Code\Yuksek_Lisans\Dogal_Dil\Rag_Proje")
CHUNKS_DIR = BASE_DIR / "veri" / "processed_chunks"
QDRANT_PATH = BASE_DIR / "veri" / "qdrant_storage2"
BENCHMARK_XLSX = BASE_DIR / "veri" / "birlesik_insan_kontrol.xlsx"
OUTPUT_XLSX = BASE_DIR / "veri" / "benchmark_sonuclari_duzeltilmis.xlsx"

DATASETS = {
    "fikra": CHUNKS_DIR / "chunks_fikra.jsonl",
    "madde": CHUNKS_DIR / "chunks_madde.jsonl",
    "sabit500": CHUNKS_DIR / "chunks_sabit500.jsonl",
}

DENSE_MODELS = {
    "bge-m3": ("bge_m3", "BAAI/bge-m3", 1024),
    "multilingual-e5-large": ("e5_large", "intfloat/multilingual-e5-large", 512),
}

TOP_K_CANDIDATES = 50
TOP_K_EVAL = 10
RRF_K = 60


# --- METİN VE TOKENİZASYON ---
def tr_lower(text: str) -> str:
    if not text:
        return ""
    return text.replace("İ", "i").replace("I", "ı").lower()


def normalize_text(text: str) -> str:
    t = tr_lower(str(text))
    t = re.sub(r"\[[^\]]+\]", " ", t)
    t = re.sub(r"[^\w\s]", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def tokenize_tr(text: str) -> list[str]:
    return re.findall(r"\w+", tr_lower(str(text)))


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        raise FileNotFoundError(f"Chunk dosyası bulunamadı: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


# --- OKAPI BM25 ---
class OkapiBM25:
    def __init__(self, corpus_texts: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.doc_tokens = [tokenize_tr(t) for t in corpus_texts]
        self.n_docs = len(self.doc_tokens)
        self.doc_freqs = []
        self.idf = {}
        df = Counter()

        total_len = 0
        for tokens in self.doc_tokens:
            total_len += len(tokens)
            freqs = Counter(tokens)
            self.doc_freqs.append(freqs)
            for tok in freqs:
                df[tok] += 1

        self.avgdl = total_len / max(self.n_docs, 1)
        for tok, freq in df.items():
            self.idf[tok] = math.log((self.n_docs - freq + 0.5) / (freq + 0.5) + 1.0)

    def search(self, query: str, top_k: int = 50) -> list[tuple[int, float]]:
        q_tokens = tokenize_tr(query)
        scores = np.zeros(self.n_docs, dtype=np.float64)
        for tok in q_tokens:
            if tok not in self.idf:
                continue
            idf_val = self.idf[tok]
            for idx, freqs in enumerate(self.doc_freqs):
                tf = freqs.get(tok, 0)
                if tf > 0:
                    dl = len(self.doc_tokens[idx])
                    denom = tf + self.k1 * (1.0 - self.b + self.b * (dl / self.avgdl))
                    scores[idx] += idf_val * ((tf * (self.k1 + 1.0)) / denom)

        top_indices = np.argsort(scores)[::-1][:top_k]
        return [(int(i), float(scores[i])) for i in top_indices if scores[i] > 0]


# --- DAYANAK AYRIŞTIRMA VE CHUNK EŞLEŞTİRME ---
def parse_dayanak(raw_val) -> list[dict]:
    if pd.isna(raw_val):
        return []
    text = str(raw_val).strip()
    if not text or text == "(cevapsız)":
        return []

    items = []
    seen = set()
    for line in text.splitlines():
        line = line.strip()
        if not line or line == "(cevapsız)":
            continue
        m = re.match(r"^([^#\s]+)#([^\s/]+)\s*/\s*f\.([^\s/]+)\s*/\s*s\.([^\s/]+)$", line)
        if m:
            doc_id, unit, fikra, sayfa = m.groups()
        else:
            parts = [p.strip() for p in line.split("/")]
            doc_unit = parts[0] if parts else line
            doc_id, unit = doc_unit.split("#", 1) if "#" in doc_unit else (doc_unit, "")
            fikra = parts[1].replace("f.", "").strip() if len(parts) > 1 else ""
            sayfa = parts[2].replace("s.", "").strip() if len(parts) > 2 else ""

        fikra_clean = None if fikra in ("-", "") else fikra
        key = (tr_lower(doc_id), tr_lower(unit), tr_lower(fikra_clean or ""))
        if key not in seen:
            seen.add(key)
            items.append({
                "raw": line,
                "doc_id": tr_lower(doc_id),
                "unit": tr_lower(unit),
                "fikra": tr_lower(fikra_clean) if fikra_clean else None,
                "sayfa": tr_lower(sayfa),
            })
    return items


def extract_quote_snippets(raw_quote) -> list[str]:
    if pd.isna(raw_quote):
        return []
    snippets = []
    for line in str(raw_quote).splitlines():
        norm = normalize_text(line)
        if len(norm) >= 20:
            snippets.append(norm)
    return snippets


def extract_chunk_meta(payload: dict) -> dict:
    chunk_id = tr_lower(str(payload.get("chunk_id", "")))
    doc_id = tr_lower(
        str(
            payload.get("doc_id")
            or payload.get("belge_id")
            or payload.get("kaynak_belge")
            or payload.get("kaynak")
            or payload.get("source")
            or (chunk_id.split("#")[0] if "#" in chunk_id else "")
        )
    )
    doc_id = re.sub(r"\.pdf$|\.json$|\.txt$", "", doc_id).strip()

    raw_unit = tr_lower(
        str(payload.get("birim") or payload.get("madde") or payload.get("unit") or "")
    ).strip()
    if not raw_unit and "#" in chunk_id:
        after_hash = chunk_id.split("#", 1)[1]
        m_u = re.match(r"^([a-z0-9\-]+)", after_hash)
        if m_u:
            raw_unit = m_u.group(1)

    # DÜZELTME 1: fikra_9_9 ve fikra_5.1_1 kalıplarını yakala
    raw_fikra = tr_lower(str(payload.get("fikra") or "")).replace("f.", "").strip()
    if not raw_fikra:
        m_f = re.search(r"(?:fikra[_\-\.]?|#f\.?)([0-9]+(?:\.[0-9]+)?)", chunk_id)
        if m_f:
            raw_fikra = m_f.group(1)

    return {
        "chunk_id": payload.get("chunk_id", ""),
        "doc_id": doc_id,
        "unit": raw_unit,
        "fikra": raw_fikra if raw_fikra not in ("", "-", "none") else None,
        "norm_text": normalize_text(payload.get("metin", "")),
        "raw_text_low": tr_lower(str(payload.get("metin", ""))),
    }


def unit_matches(chunk_unit: str, cit_unit: str) -> bool:
    if not chunk_unit or not cit_unit:
        return False
    if chunk_unit == cit_unit:
        return True
    c_num = re.sub(r"^(md|madde[_\s]*|p|k|gecici[_\s]*)", "", chunk_unit)
    t_num = re.sub(r"^(md|madde[_\s]*|p|k|gecici[_\s]*)", "", cit_unit)
    return bool(c_num and c_num == t_num)


def match_citation(chunk_meta: dict, citation: dict, quote_snippets: list[str], ds_name: str) -> bool:
    # DÜZELTME 2: sabit500 (unknown#fixed500_...) için alıntı metni örtüşmesiyle eşleştir
    if ds_name == "sabit500" or chunk_meta["doc_id"] in ("", "unknown"):
        chunk_norm = chunk_meta["norm_text"]
        for snip in quote_snippets:
            # Alıntının başı, ortası veya sonundan 35+ karakterlik parçalarla sınır bölünmelerine dayanıklı kontrol
            if len(snip) <= 45 and snip in chunk_norm:
                return True
            for start in range(0, max(1, len(snip) - 34), 20):
                probe = snip[start : start + 40]
                if len(probe) >= 30 and probe in chunk_norm:
                    return True
        return False

    if chunk_meta["doc_id"] != citation["doc_id"]:
        return False

    cit_unit = citation["unit"]
    cit_fikra = citation["fikra"]

    if ds_name == "fikra":
        if unit_matches(chunk_meta["unit"], cit_unit):
            if cit_fikra and chunk_meta["fikra"]:
                return chunk_meta["fikra"] == cit_fikra
            return True
        return False

    if ds_name == "madde":
        return unit_matches(chunk_meta["unit"], cit_unit)

    return False


# --- METRİK HESAPLAMA ---
def evaluate_rankings(
    ranked_chunks: list[dict],
    gt_citations: list[dict],
    quote_snippets: list[str],
    ds_name: str,
) -> dict:
    n_gt = len(gt_citations)
    first_hit_rank = None
    matched_gt_at_3 = set()
    matched_gt_at_5 = set()
    already_counted_ndcg = set()
    rel_gains = []

    for rank_idx, ch in enumerate(ranked_chunks[:TOP_K_EVAL], start=1):
        meta = ch["meta"]
        matched_here = [
            gt_idx
            for gt_idx, cit in enumerate(gt_citations)
            if match_citation(meta, cit, quote_snippets, ds_name)
        ]
        is_rel = 1 if matched_here else 0
        if is_rel and first_hit_rank is None:
            first_hit_rank = rank_idx
        if rank_idx <= 3:
            matched_gt_at_3.update(matched_here)
        if rank_idx <= 5:
            matched_gt_at_5.update(matched_here)
            # DÜZELTME 3: nDCG@5 için yalnızca henüz bulunmamış yeni dayanaklara kazanç ver (0..1 aralığı)
            new_for_ndcg = [g for g in matched_here if g not in already_counted_ndcg]
            already_counted_ndcg.update(new_for_ndcg)
            rel_gains.append(1.0 if new_for_ndcg else 0.0)

    hit_1 = 1.0 if (first_hit_rank is not None and first_hit_rank <= 1) else 0.0
    hit_3 = 1.0 if (first_hit_rank is not None and first_hit_rank <= 3) else 0.0
    hit_5 = 1.0 if (first_hit_rank is not None and first_hit_rank <= 5) else 0.0
    hit_10 = 1.0 if (first_hit_rank is not None and first_hit_rank <= 10) else 0.0
    recall_3 = len(matched_gt_at_3) / max(n_gt, 1)
    recall_5 = len(matched_gt_at_5) / max(n_gt, 1)
    rr_10 = (1.0 / first_hit_rank) if first_hit_rank is not None else 0.0

    dcg = sum(rel / math.log2(i + 2) for i, rel in enumerate(rel_gains))
    ideal_hits = min(n_gt, 5)
    idcg = sum(1.0 / math.log2(i + 2) for i in range(ideal_hits))
    ndcg_5 = min(1.0, (dcg / idcg)) if idcg > 0 else 0.0

    return {
        "hit_1": hit_1,
        "hit_3": hit_3,
        "hit_5": hit_5,
        "hit_10": hit_10,
        "recall_3": recall_3,
        "recall_5": recall_5,
        "rr_10": rr_10,
        "ndcg_5": ndcg_5,
        "first_hit_rank": first_hit_rank if first_hit_rank is not None else "-",
    }


def qdrant_search_compat(client: QdrantClient, col_name: str, query_vec: list[float], limit: int):
    if hasattr(client, "query_points"):
        res = client.query_points(
            collection_name=col_name,
            query=query_vec,
            limit=limit,
            with_payload=True,
        )
        return [(p.payload, float(p.score)) for p in res.points]
    res = client.search(
        collection_name=col_name,
        query_vector=query_vec,
        limit=limit,
        with_payload=True,
    )
    return [(p.payload, float(p.score)) for p in res]


def rrf_fuse(list_a: list[dict], list_b: list[dict], top_k: int = 10, k: int = 60) -> list[dict]:
    fused_scores = defaultdict(float)
    chunk_lookup = {}

    for rank, item in enumerate(list_a, start=1):
        cid = item["chunk_id"]
        fused_scores[cid] += 1.0 / (k + rank)
        chunk_lookup[cid] = item

    for rank, item in enumerate(list_b, start=1):
        cid = item["chunk_id"]
        fused_scores[cid] += 1.0 / (k + rank)
        if cid not in chunk_lookup:
            chunk_lookup[cid] = item

    ordered = sorted(fused_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
    return [
        {"chunk_id": cid, "score": sc, "meta": chunk_lookup[cid]["meta"]}
        for cid, sc in ordered
    ]


# --- EXCEL BİÇİMLENDİRME ---
def style_worksheet(ws, percent_cols: set[str] = None, float_cols: set[str] = None):
    percent_cols = percent_cols or set()
    float_cols = float_cols or set()

    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=10)
    zebra_fill = PatternFill(start_color="F5F8FC", end_color="F5F8FC", fill_type="solid")

    headers = {}
    for col_idx in range(1, ws.max_column + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        headers[col_idx] = str(cell.value or "")

    for row_idx in range(2, ws.max_row + 1):
        for col_idx in range(1, ws.max_column + 1):
            cell = ws.cell(row=row_idx, column=col_idx)
            col_name = headers[col_idx]
            if row_idx % 2 == 0:
                cell.fill = zebra_fill
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            if col_name in percent_cols and isinstance(cell.value, (int, float)):
                cell.number_format = "0.0%"
            elif col_name in float_cols and isinstance(cell.value, (int, float)):
                cell.number_format = "0.000"

    for col_idx in range(1, ws.max_column + 1):
        col_letter = get_column_letter(col_idx)
        max_len = 11
        for row_idx in range(1, min(ws.max_row + 1, 120)):
            val = str(ws.cell(row=row_idx, column=col_idx).value or "")
            first_line = val.splitlines()[0] if val else ""
            max_len = max(max_len, min(len(first_line) + 3, 45))
        ws.column_dimensions[col_letter].width = max_len

    ws.freeze_panes = "A2"


# --- ANA DEĞERLENDİRME AKIŞI ---
def main():
    if not BENCHMARK_XLSX.exists():
        raise FileNotFoundError(f"Benchmark Excel bulunamadı: {BENCHMARK_XLSX}")

    df = pd.read_excel(BENCHMARK_XLSX, sheet_name="Sorular")

    if "Karar" in df.columns and df["Karar"].notna().any():
        valid_mask = ~df["Karar"].astype(str).str.lower().isin(["red", "iptal", "cikar"])
        df = df[valid_mask].reset_index(drop=True)

    df["gt_citations"] = df["Dayanak (birim / fıkra / sayfa)"].apply(parse_dayanak)
    df["quote_snippets"] = df["Alıntı (madde metninden)"].apply(extract_quote_snippets)
    df["is_answerable"] = df["Tip"] != "cevapsiz"

    print(
        f"Soru Seti Yüklendi -> Toplam: {len(df)} | Cevaplı: {df['is_answerable'].sum()} | Cevapsız: {(~df['is_answerable']).sum()}"
    )

    datasets_records = {}
    datasets_meta = {}
    bm25_indexes = {}

    for ds_name, jsonl_path in DATASETS.items():
        recs = load_jsonl(jsonl_path)
        datasets_records[ds_name] = recs
        datasets_meta[ds_name] = [extract_chunk_meta(r) for r in recs]
        bm25_indexes[ds_name] = OkapiBM25([r["metin"] for r in recs])
        print(f"[BM25 Hazır] {ds_name}: {len(recs)} chunk indekslendi.")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\nSorgu vektörleri hesaplanıyor (Cihaz: {device})...")
    queries = df["Soru"].astype(str).tolist()
    query_vectors = {}
    query_encode_ms = {}

    for model_label, (col_suffix, model_hf_id, max_len) in DENSE_MODELS.items():
        model = SentenceTransformer(
            model_hf_id,
            device=device,
            trust_remote_code=True,
            model_kwargs={"torch_dtype": torch.float16} if device == "cuda" else {},
        )
        model.max_seq_length = min(model.max_seq_length, max_len)
        t0 = time.perf_counter()
        with torch.inference_mode():
            q_texts = [f"query: {q}" for q in queries] if col_suffix == "e5_large" else queries
            vecs = model.encode(
                q_texts,
                batch_size=32,
                normalize_embeddings=True,
                show_progress_bar=False,
                convert_to_numpy=True,
            )
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        query_vectors[model_label] = vecs
        query_encode_ms[model_label] = elapsed_ms / len(queries)
        del model
        gc.collect()
        if device == "cuda":
            torch.cuda.empty_cache()

    client = QdrantClient(path=str(QDRANT_PATH))
    summary_rows = []
    detail_rows = []
    abstention_rows = []

    try:
        for ds_name in DATASETS:
            recs = datasets_records[ds_name]
            metas = datasets_meta[ds_name]
            bm25 = bm25_indexes[ds_name]

            bm25_per_q = []
            bm25_lats = []
            for q_text in queries:
                t0 = time.perf_counter()
                hits = bm25.search(q_text, top_k=TOP_K_CANDIDATES)
                bm25_lats.append((time.perf_counter() - t0) * 1000.0)
                bm25_per_q.append([
                    {"chunk_id": recs[idx]["chunk_id"], "score": sc, "meta": metas[idx]}
                    for idx, sc in hits
                ])

            dense_per_q = {}
            dense_lats = {}
            for model_label, (col_suffix, _, _) in DENSE_MODELS.items():
                col_name = f"{ds_name}_{col_suffix}"
                q_vecs = query_vectors[model_label]
                res_list = []
                lats = []
                for q_idx in range(len(queries)):
                    t0 = time.perf_counter()
                    hits = qdrant_search_compat(
                        client, col_name, q_vecs[q_idx].tolist(), limit=TOP_K_CANDIDATES
                    )
                    lats.append((time.perf_counter() - t0) * 1000.0 + query_encode_ms[model_label])
                    res_list.append([
                        {
                            "chunk_id": payload.get("chunk_id", ""),
                            "score": sc,
                            "meta": extract_chunk_meta(payload),
                        }
                        for payload, sc in hits
                    ])
                dense_per_q[model_label] = res_list
                dense_lats[model_label] = lats

            base_methods = {
                "BM25": (bm25_per_q, bm25_lats),
                "bge-m3": (dense_per_q["bge-m3"], dense_lats["bge-m3"]),
                "multilingual-e5-large": (
                    dense_per_q["multilingual-e5-large"],
                    dense_lats["multilingual-e5-large"],
                ),
            }

            ds_dense_composite = {}
            for m_name in DENSE_MODELS:
                tmp_scores = []
                for q_idx, row in df.iterrows():
                    if row["is_answerable"]:
                        ev = evaluate_rankings(
                            dense_per_q[m_name][q_idx],
                            row["gt_citations"],
                            row["quote_snippets"],
                            ds_name,
                        )
                        comp = 0.30 * ev["hit_1"] + 0.30 * ev["recall_5"] + 0.25 * ev["rr_10"] + 0.15 * ev["ndcg_5"]
                        tmp_scores.append(comp)
                ds_dense_composite[m_name] = float(np.mean(tmp_scores))

            best_dense_for_ds = max(ds_dense_composite, key=ds_dense_composite.get)
            print(
                f"[{ds_name}] En iyi yoğun model: {best_dense_for_ds} "
                f"(bge-m3={ds_dense_composite['bge-m3']:.3f}, e5-large={ds_dense_composite['multilingual-e5-large']:.3f})"
            )

            hybrid_label = f"Hibrit (BM25 + {best_dense_for_ds})"
            base_methods[hybrid_label] = (
                [
                    rrf_fuse(bm25_per_q[i], dense_per_q[best_dense_for_ds][i], top_k=TOP_K_EVAL, k=RRF_K)
                    for i in range(len(queries))
                ],
                [bm25_lats[i] + dense_lats[best_dense_for_ds][i] for i in range(len(queries))],
            )

            for method_name, (q_rankings, q_lats) in base_methods.items():
                is_hybrid = method_name.startswith("Hibrit")
                method_group = "Hibrit (BM25 + En İyi Embedding)" if is_hybrid else method_name
                config_label = f"{ds_name} | {method_name}"

                ans_metrics = []
                ans_top1_scores = []
                unans_top1_scores = []

                for q_idx, row in df.iterrows():
                    ranked = q_rankings[q_idx]
                    top1_score = ranked[0]["score"] if ranked else 0.0
                    top3_ids = " | ".join(r["chunk_id"] for r in ranked[:3])

                    if row["is_answerable"]:
                        m = evaluate_rankings(
                            ranked, row["gt_citations"], row["quote_snippets"], ds_name
                        )
                        ans_metrics.append(m)
                        ans_top1_scores.append(top1_score)

                        detail_rows.append({
                            "Parçalama": ds_name,
                            "Yöntem Grubu": method_group,
                            "Yöntem": method_name,
                            "Konfigürasyon": config_label,
                            "soru_id": row["soru_id"],
                            "Tip": row["Tip"],
                            "Zorluk": row["Zorluk"],
                            "Persona": row["Persona"],
                            "Soru": row["Soru"],
                            "Beklenen Dayanak": row["Dayanak (birim / fıkra / sayfa)"],
                            "Hit@1": m["hit_1"],
                            "Hit@3": m["hit_3"],
                            "Hit@5": m["hit_5"],
                            "Recall@5": m["recall_5"],
                            "MRR@10": m["rr_10"],
                            "nDCG@5": m["ndcg_5"],
                            "İlk Doğru Sıra": m["first_hit_rank"],
                            "Top-1 Skor": round(top1_score, 4),
                            "Top-3 Getirilen Chunk": top3_ids,
                        })
                    else:
                        unans_top1_scores.append(top1_score)
                        if method_name in DENSE_MODELS:
                            abstention_rows.append({
                                "Parçalama": ds_name,
                                "Model": method_name,
                                "soru_id": row["soru_id"],
                                "Zorluk": row["Zorluk"],
                                "Persona": row["Persona"],
                                "Soru": row["Soru"],
                                "Top-1 Benzerlik Skoru": round(top1_score, 4),
                                "Top-1 Getirilen Chunk": ranked[0]["chunk_id"] if ranked else "-",
                            })

                m_df = pd.DataFrame(ans_metrics)
                hit1 = m_df["hit_1"].mean()
                hit3 = m_df["hit_3"].mean()
                hit5 = m_df["hit_5"].mean()
                hit10 = m_df["hit_10"].mean()
                rec3 = m_df["recall_3"].mean()
                rec5 = m_df["recall_5"].mean()
                mrr10 = m_df["rr_10"].mean()
                ndcg5 = m_df["ndcg_5"].mean()
                composite = 0.30 * hit1 + 0.30 * rec5 + 0.25 * mrr10 + 0.15 * ndcg5

                mean_ans_sc = float(np.mean(ans_top1_scores)) if ans_top1_scores else 0.0
                mean_unans_sc = float(np.mean(unans_top1_scores)) if unans_top1_scores else 0.0

                summary_rows.append({
                    "Parçalama": ds_name,
                    "Yöntem Grubu": method_group,
                    "Yöntem": method_name,
                    "Konfigürasyon": config_label,
                    "Hit@1": hit1,
                    "Hit@3": hit3,
                    "Hit@5": hit5,
                    "Hit@10": hit10,
                    "Recall@3": rec3,
                    "Recall@5": rec5,
                    "MRR@10": mrr10,
                    "nDCG@5": ndcg5,
                    "Bileşik Skor": composite,
                    "Cevaplı Ort. Top-1 Skor": round(mean_ans_sc, 4),
                    "Cevapsız Ort. Top-1 Skor": round(mean_unans_sc, 4),
                    "Skor Ayrım Farkı": round(mean_ans_sc - mean_unans_sc, 4),
                    "Ort. Süre (ms/soru)": round(float(np.mean(q_lats)), 2),
                })

    finally:
        client.close()

    df_summary = (
        pd.DataFrame(summary_rows)
        .sort_values(by=["Bileşik Skor", "Recall@5", "MRR@10"], ascending=False)
        .reset_index(drop=True)
    )
    df_summary.insert(0, "Sıra", range(1, len(df_summary) + 1))

    df_method_avg = (
        df_summary.groupby("Yöntem Grubu", as_index=False)
        .agg(
            En_Iyi_Parcalama=("Parçalama", "first"),
            En_Iyi_Bilesik_Skor=("Bileşik Skor", "max"),
            **{
                "Ort. Hit@1": ("Hit@1", "mean"),
                "Ort. Hit@5": ("Hit@5", "mean"),
                "Ort. Recall@5": ("Recall@5", "mean"),
                "Ort. MRR@10": ("MRR@10", "mean"),
                "Ort. nDCG@5": ("nDCG@5", "mean"),
                "Ort. Bileşik Skor": ("Bileşik Skor", "mean"),
            },
        )
        .sort_values(by="En_Iyi_Bilesik_Skor", ascending=False)
        .reset_index(drop=True)
    )
    df_method_avg.insert(0, "Sıra", range(1, len(df_method_avg) + 1))

    df_detail = pd.DataFrame(detail_rows)

    df_by_type = (
        df_detail.groupby(["Parçalama", "Yöntem", "Tip"], as_index=False)
        .agg(
            Soru_Sayisi=("soru_id", "count"),
            **{
                "Hit@1": ("Hit@1", "mean"),
                "Hit@5": ("Hit@5", "mean"),
                "Recall@5": ("Recall@5", "mean"),
                "MRR@10": ("MRR@10", "mean"),
                "nDCG@5": ("nDCG@5", "mean"),
            },
        )
        .sort_values(by=["Tip", "Recall@5", "MRR@10"], ascending=[True, False, False])
    )

    df_by_diff_persona = df_detail.groupby(
        ["Parçalama", "Yöntem", "Zorluk", "Persona"], as_index=False
    ).agg(
        Soru_Sayisi=("soru_id", "count"),
        **{
            "Hit@1": ("Hit@1", "mean"),
            "Hit@5": ("Hit@5", "mean"),
            "Recall@5": ("Recall@5", "mean"),
            "MRR@10": ("MRR@10", "mean"),
        },
    )

    winner_config = df_summary.loc[0, "Konfigürasyon"]
    df_errors = df_detail[
        (df_detail["Konfigürasyon"] == winner_config)
        & ((df_detail["Hit@5"] == 0) | (df_detail["Recall@5"] < 1.0))
    ].copy()

    df_abstention = pd.DataFrame(abstention_rows)

    with pd.ExcelWriter(OUTPUT_XLSX, engine="openpyxl") as writer:
        df_summary.to_excel(writer, sheet_name="1_Tum_Kombinasyonlar", index=False)
        df_method_avg.to_excel(writer, sheet_name="2_4_Yontem_Ozeti", index=False)
        df_by_type.to_excel(writer, sheet_name="3_Soru_Tipine_Gore", index=False)
        df_by_diff_persona.to_excel(writer, sheet_name="4_Zorluk_ve_Persona", index=False)
        df_abstention.to_excel(writer, sheet_name="5_Cevapsiz_Esik_Analizi", index=False)
        df_detail.to_excel(writer, sheet_name="6_Soru_Bazli_Detay", index=False)
        df_errors.to_excel(writer, sheet_name="7_Kazanan_Hata_Analizi", index=False)

        pct_cols = {
            "Hit@1", "Hit@3", "Hit@5", "Hit@10", "Recall@3", "Recall@5", "Bileşik Skor",
            "Ort. Hit@1", "Ort. Hit@5", "Ort. Recall@5", "Ort. Bileşik Skor", "En_Iyi_Bilesik_Skor",
        }
        flt_cols = {"MRR@10", "nDCG@5", "Ort. MRR@10", "Ort. nDCG@5"}
        for s_name in writer.sheets:
            style_worksheet(writer.sheets[s_name], percent_cols=pct_cols, float_cols=flt_cols)

        winner_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
        winner_font = Font(bold=True)
        for s_name in ("1_Tum_Kombinasyonlar", "2_4_Yontem_Ozeti"):
            ws = writer.sheets[s_name]
            for col_idx in range(1, ws.max_column + 1):
                c = ws.cell(row=2, column=col_idx)
                c.fill = winner_fill
                c.font = winner_font

    print("\n=== DÜZELTİLMİŞ 12 KOMBİNASYON SIRALAMASI ===")
    cols_show = ["Sıra", "Konfigürasyon", "Hit@1", "Hit@5", "Recall@5", "MRR@10", "nDCG@5", "Bileşik Skor"]
    print(df_summary[cols_show].to_string(index=False))

    print("\n=== 4 ARAMA YÖNTEMİ KARŞILAŞTIRMASI ===")
    print(df_method_avg[["Sıra", "Yöntem Grubu", "En_Iyi_Parcalama", "En_Iyi_Bilesik_Skor", "Ort. Recall@5", "Ort. MRR@10"]].to_string(index=False))

    print(f"\n>>> KAZANAN YÖNTEM: {winner_config}")
    print(f">>> Düzeltilmiş Excel Raporu: {OUTPUT_XLSX}")


if __name__ == "__main__":
    main()
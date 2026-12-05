import gc
import json
import os
import uuid
from pathlib import Path

os.environ.setdefault("HF_HOME", r"D:\hf_cache")
os.environ.setdefault("TMP", r"D:\Temp")
os.environ.setdefault("TEMP", r"D:\Temp")

import torch
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams
from sentence_transformers import SentenceTransformer

# --- DİZİN VE DOSYA AYARLARI ---
BASE_DIR = Path(r"D:\Code\Yuksek_Lisans\Dogal_Dil\Rag_Proje")
CHUNKS_DIR = BASE_DIR / "veri" / "processed_chunks"
QDRANT_PATH = BASE_DIR / "veri" / "qdrant_storage2"  # Eski qdrant_storage korunur

DATASETS = {
    "fikra": CHUNKS_DIR / "chunks_fikra.jsonl",
    "madde": CHUNKS_DIR / "chunks_madde.jsonl",
    "sabit500": CHUNKS_DIR / "chunks_sabit500.jsonl",
}

MODELS = {
    "bge_m3": "BAAI/bge-m3",
    "e5_large": "intfloat/multilingual-e5-large",
}

# e5-large XLM-RoBERTa maksimum pozisyon sınırı 512 tokendir
MODEL_MAX_SEQ_LEN = {
    "bge_m3": 1024,
    "e5_large": 512,
}

DEVICE = "cuda"
BATCH_SIZE = 16
UPSERT_BATCH = 250


def ensure_cuda():
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA bulunamadı! CPU fallback kapalı.")
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.benchmark = True


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        raise FileNotFoundError(f"Chunk dosyası bulunamadı: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def encode_documents(model: SentenceTransformer, model_key: str, texts: list[str]):
    encode_kwargs = {
        "batch_size": BATCH_SIZE,
        "normalize_embeddings": True,
        "show_progress_bar": True,
        "convert_to_numpy": True,
    }
    with torch.inference_mode():
        if model_key == "e5_large":
            return model.encode([f"passage: {t}" for t in texts], **encode_kwargs)
        return model.encode(texts, **encode_kwargs)


def main():
    ensure_cuda()
    print(f"Cihaz: {DEVICE} ({torch.cuda.get_device_name(0)})")
    print(f"Hedef Qdrant Dizini: {QDRANT_PATH}")

    QDRANT_PATH.mkdir(parents=True, exist_ok=True)
    client = QdrantClient(path=str(QDRANT_PATH))

    try:
        # qdrant_storage2 içinde önceden kalmış koleksiyon varsa sıfırdan kurulum için temizle
        existing_cols = [c.name for c in client.get_collections().collections]
        for col_name in existing_cols:
            print(f"[TEMİZLE] Eski koleksiyon siliniyor: {col_name}")
            client.delete_collection(col_name)

        datasets_data = {name: load_jsonl(path) for name, path in DATASETS.items()}

        for model_key, model_hf_id in MODELS.items():
            max_len = MODEL_MAX_SEQ_LEN[model_key]
            print(f"\n=== Model GPU'ya Yükleniyor: {model_hf_id} (max_seq_length={max_len}) ===")

            model = SentenceTransformer(
                model_hf_id,
                device=DEVICE,
                trust_remote_code=True,
                model_kwargs={"torch_dtype": torch.float16},
            )
            model.max_seq_length = min(model.max_seq_length, max_len)
            vec_dim = model.get_embedding_dimension()

            for ds_name, records in datasets_data.items():
                collection_name = f"{ds_name}_{model_key}"
                print(f"--> Oluşturuluyor: {collection_name} ({len(records)} kayıt, dim={vec_dim})")

                client.create_collection(
                    collection_name=collection_name,
                    vectors_config=VectorParams(size=vec_dim, distance=Distance.COSINE),
                )

                texts = [r["metin"] for r in records]
                try:
                    embeddings = encode_documents(model, model_key, texts)
                except torch.OutOfMemoryError:
                    torch.cuda.empty_cache()
                    raise RuntimeError(
                        f"VRAM yetersiz ({collection_name}). BATCH_SIZE değerini 8 yapıp tekrar deneyin."
                    )

                points = [
                    PointStruct(
                        id=str(uuid.uuid5(uuid.NAMESPACE_DNS, r["chunk_id"])),
                        vector=emb.tolist(),
                        payload=r,
                    )
                    for r, emb in zip(records, embeddings)
                ]

                for i in range(0, len(points), UPSERT_BATCH):
                    client.upsert(collection_name=collection_name, points=points[i : i + UPSERT_BATCH])

                saved_count = client.count(collection_name=collection_name, exact=True).count
                print(f"[TAMAM] {collection_name} -> {saved_count} vektör kaydedildi.")

            del model
            gc.collect()
            torch.cuda.empty_cache()

        print("\n=== ÖZET (qdrant_storage2) ===")
        for col in client.get_collections().collections:
            cnt = client.count(collection_name=col.name, exact=True).count
            print(f" - {col.name}: {cnt} kayıt")
        print("\nTüm işlemler başarıyla tamamlandı!")

    finally:
        client.close()


if __name__ == "__main__":
    main()
# Faz 6: Bankacılık mevzuatı soru-cevap uygulaması

Kullanıcı sorusunu korpustaki 13 mevzuat belgesinde arar, en yakın 5 fıkrayı **gpt-6.1-terra**'ya verir ve cevabı kaynaklarıyla gösterir. Hat, Faz 5'te ölçülenin aynısıdır:

| Parça | Nereden | Faz 5'teki ölçüm |
|---|---|---|
| Arama: fıkra chunk'ları + multilingual-e5-large, ilk 5 | `deneyler/faz4/ara.py` (vektörler Qdrant'ta) | Hit@5 0,930 |
| İstem ve kaynak biçimi | `deneyler/faz5_rag.py` (içe aktarılır, kopyalanmaz) | |
| Model ve parametreler | `deneyler/faz3_baseline.py` → `MODELLER["gpt-6.1-terra"]` | Doğruluk 82,6 · sadakat %100 · "bilmiyorum" %100 |

Aynılık testlerle korunur: `testler/test_entegrasyon.py` uygulamanın Qdrant aramasının 100 sorunun hepsinde Faz 5'te modele verilen 5 fıkrayı bulduğunu kontrol eder.

## Docker ile çalıştırma

Gerekenler: Docker (Compose v2) ve kökte `.env` dosyası (`.env.example`'dan kopyalayın, `OPENAI_API_KEY` yazın).

```powershell
docker compose up -d --build
```

- Arayüz: http://127.0.0.1:8000
- API belgeleri (Swagger): http://127.0.0.1:8000/docs
- İlk açılış uzun sürer: embedding modeli (~2,2 GB) indirilir ve 1.684 chunk CPU'da kodlanır. Durumu `docker compose logs -f api` ile izleyin; `Application startup complete` görünce hazırdır. Sonraki açılışlar volume'daki önbellekten okur.
- Durdurma: `docker compose down` (veriler volume'larda kalır). Her şeyi silmek için `docker compose down -v`.

| Konteyner | İmaj | Port | Volume |
|---|---|---|---|
| `api` | `mevzuat-soru-cevap:1.0` (bu klasörün `Dockerfile`'ı) | 127.0.0.1:8000 | `hf_onbellek` (model), `embedding_onbellek` (vektörler), `uygulama_veri` (SQLite) |
| `qdrant` | `qdrant/qdrant:v1.20.4` | dışarı açık değil | `qdrant_veri` |

## Docker'sız (geliştirme)

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
.venv\Scripts\python -m pip install -r uygulama\requirements.txt pytest httpx
.venv\Scripts\python -m uvicorn uygulama.api:app --port 8000
```

`QDRANT_URL` tanımlı değilse Qdrant yerel dosya modunda çalışır (`veri/qdrant_yerel/`), kayıtlar `veri/kayitlar.sqlite3`'e yazılır.

## API

| Uç nokta | Açıklama |
|---|---|
| `POST /api/sor` | `{"soru": "..."}` (1–1.000 karakter) → `sorgu_id`, `cevap`, `kaynaklar[5]` (belge, madde, fıkra, başlık, sayfa, benzerlik, metin, resmî metin bağlantısı), model sürümü, süreler. Model hatasında 502, anahtar yoksa 503 |
| `POST /api/geri-bildirim` | `{"sorgu_id": 1, "deger": 1 \| -1, "yorum": "..."}` → 201; sorgu yoksa 404 |
| `GET /api/belgeler` | Korpustaki 13 belgenin künyesi |
| `GET /api/saglik` | Durum, model, Qdrant koleksiyonu ve chunk sayısı, kayıt sayaçları |

Cevaptaki `[Kaynak N]` numaraları, modele verilen ve arayüzde listelenen kaynak sırasıyla aynıdır.

## Ayarlar (ortam değişkeni ya da `.env`)

| Ad | Varsayılan | |
|---|---|---|
| `OPENAI_API_KEY` | — | Zorunlu (yoksa uygulama açılır, `/api/sor` 503 döner) |
| `QDRANT_URL` | boş → yerel dosya modu | Docker'da `http://qdrant:6333` |
| `QDRANT_YEREL_YOL` | `veri/qdrant_yerel` | |
| `VERITABANI_YOLU` | `veri/kayitlar.sqlite3` | |

## Testler

```powershell
.venv\Scripts\python -m pytest -m "not entegrasyon"          # birim (saniyeler)
.venv\Scripts\python -m pytest                                # + entegrasyon (embedding modeli gerekir)
$env:CANLI_TEST = "1"; .venv\Scripts\python -m pytest testler\test_canli.py -s   # gerçek OpenAI, 2 soru
py -X utf8 -I testler\smoke.py                                # çalışan uygulamaya (Docker) smoke testi
```

Veri tabanı tasarımı: [VERITABANI.md](VERITABANI.md) · Test sonuçları: [../FAZ6_RAPOR.md](../FAZ6_RAPOR.md)

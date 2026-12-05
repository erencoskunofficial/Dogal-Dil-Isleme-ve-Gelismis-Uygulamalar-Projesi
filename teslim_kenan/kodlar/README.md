# Mevzuat RAG — Veri Doğrulama, Parçalama (Chunking) ve Retrieval Benchmark Kodları

Bu klasör; Türk bankacılık ve finans mevzuatı korpusunun bütünlük kontrolü, üç farklı stratejiyle parçalanması, vektör veritabanına indekslenmesi ve 100 soruluk insan kontrol veri seti üzerinde 12 farklı retrieval konfigürasyonunun kıyaslanması için geliştirilen Python betiklerini içerir.

---

## 1. Çalıştırma Sırası ve Betik Açıklamaları

Pipeline, ham korpustan nihai benchmark Excel raporuna kadar aşağıdaki sırayla ilerler:

| Sıra | Betik Adı | Görevi | Temel Girdi | Temel Çıktı |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `kontrol.py` | Ham korpus aktarım ve madde sürekliliği denetimi | `korpus/{kenan,eren}/` (`pdf`, `metin`, `maddeler.jsonl`) | Konsol doğrulama raporu |
| **2** | `parcala.py` | Ham maddelerden 3 stratejiyle ilk chunk üretimi | `korpus/{kenan,eren}/maddeler.jsonl` | `veri/chunks/*.jsonl`, `parcalama_ozeti.json` |
| **3** | `fix_chunks.py` | Temizleme, normalizasyon ve `bge-m3` tokenizer ile yeniden parçalama | `veri/chunks/chunks_fikra.jsonl` | `veri/processed_chunks/*.jsonl` |
| **4** | `index_qdrant.py` | 3 veri setini 2 yoğun embedding modeliyle Qdrant'a indeksleme | `veri/processed_chunks/*.jsonl` | `veri/qdrant_storage2/` (6 koleksiyon) |
| **5** | `benchmark_retrieval.py` | 12 kombinasyonlu retrieval değerlendirmesi ve hata analizi | `qdrant_storage2/`, `processed_chunks/, | `benchmark_sonuclari.xlsx` |

---

### `1. kontrol.py` — Ham Korpus Bütünlük Kontrolü
* `kenan` ve `eren` klasörlerindeki PDF belgeleri, `.txt` metin çıkarımları ve yapılandırılmış `maddeler.jsonl` dosyalarını belge bazında karşılaştırır.
* TXT–JSONL karakter aktarım oranını hesaplar (`%80` altındaki belgeler için manuel kontrol uyarısı verir).
* Mülga ve başlık/giriş satırlarını ayırarak aktif madde sayısını raporlar; ardışık madde numaralarında atlama olup olmadığını tespit eder.

### `2. parcala.py` — İlk Parçalama (Chunking) Üretimi
* Kaynak korpustaki `kenan` ve `eren` JSONL dosyalarını **SHA-256** bütünlük doğrulamasıyla `veri/ham/` dizinine kopyalar; mülga ve boş kayıtları eleyerek `aktif_maddeler.jsonl` havuzunu oluşturur.
* Her chunk başına `[Belge Kısa Adı | Üst Yapı | Madde/Fıkra]` formatında bağlam etiketi ekleyerek 3 ayrı strateji üretir:
  * **Madde Bazlı (`chunks_madde.jsonl`):** Her hukuki maddeyi tek parça olarak tutar.
  * **Fıkra Bazlı (`chunks_fikra.jsonl`):** Maddeleri fıkralarına ayırır; ayrı listede duran alt bentleri ilgili fıkra metnine ekler.
  * **Sabit 500 Token (`chunks_sabit_500.jsonl`):** Belge akışını koruyarak `500 token` hedef ve `50 token` örtüşme (overlap) ile pencereleme yapar.
* Benzersiz `chunk_id` ve aktif birim kapsama kontrollerini yaparak istatistikleri `parcalama_ozeti.json` dosyasına yazar.

### `3. fix_chunks.py` — Temizleme ve Tokenizer Uyumlu Nihai Parçalama
* İlk üretimdeki bozuk/kesik JSON satırlarını, mülga kalıntılarını ve 15 karakterden kısa gürültülü parçaları ayıklar.
* Geçici ve ek maddelerin (`#gecici`, `#ek`) başlık etiketlerini standartlaştırır ve metin içi mevzuat atıflarını (`ic_atiflar`) regex ile çıkarır.
* Temizlenen fıkralardan (`1.684` chunk) madde bazlı (`561` chunk) ve `BAAI/bge-m3` tokenizer kullanarak 500 token / 50 overlap penceresiyle sabit boyutlu (`391` chunk) nihai JSONL dosyalarını `veri/processed_chunks/` altına üretir. *(Benchmark aşamasında bu dosyalar kullanılmıştır.)*

### `4. index_qdrant.py` — Qdrant Vektör İndeksleme
* `veri/processed_chunks/` altındaki 3 veri setini (`fikra`, `madde`, `sabit500`) CUDA (FP16) üzerinde iki farklı çok dilli embedding modeliyle vektörleştirir:
  * **`BAAI/bge-m3` (`bge_m3`):** `max_seq_length = 1024`
  * **`intfloat/multilingual-e5-large` (`e5_large`):** `max_seq_length = 512`, belgeler `"passage: "` ön ekiyle kodlanır.
* Kosinüs benzerliği (`Distance.COSINE`) ve deterministik `uuid5(chunk_id)` kimlikleriyle yerel Qdrant dizininde (`veri/qdrant_storage2`) **6 ayrı koleksiyon** (`fikra_bge_m3`, `madde_bge_m3`, `sabit500_bge_m3`, `fikra_e5_large`, `madde_e5_large`, `sabit500_e5_large`) oluşturur.

### `5. benchmark_retrieval.py` — 12 Kombinasyonlu Retrieval Benchmark
* `birlesik_insan_kontrol.xlsx` içindeki **100 soruyu** (`86` cevaplı, `14` cevapsız) kullanarak her parçalama stratejisi için 4 arama yöntemini test eder (**toplam 12 konfigürasyon**):
  1. **BM25:** Türkçe karakter duyarlı (`İ -> i`, `I -> ı`) `OkapiBM25` ($k_1 = 1.5, b = 0.75$).
  2. **bge-m3:** Qdrant yoğun vektör araması.
  3. **multilingual-e5-large:** Sorgular `"query: "` ön ekiyle kodlanarak Qdrant yoğun vektör araması.
  4. **Hibrit (BM25 + En İyi Embedding):** Reciprocal Rank Fusion (`RRF_K = 60`) ile seyrek ve yoğun sıralamaların birleştirilmesi.
* **Değerlendirme Metrikleri:** `Hit@1`, `Hit@3`, `Hit@5`, `Hit@10`, `Recall@3`, `Recall@5`, `MRR@10`, `nDCG@5`, ağırlıklı `Bileşik Skor`, cevapsız soru benzerlik skoru dağılımı ve sorgu başına gecikme (`ms/soru`).
* Tüm sonuçları 7 sekmeli `benchmark_sonuclari_duzeltilmis.xlsx` raporuna kaydeder.

---

## 2. Özet Benchmark Bulguları

| Sıra | Konfigürasyon | Hit@1 | Hit@5 | Hit@10 | Recall@5 | MRR@10 | nDCG@5 | Bileşik Skor |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **fikra \| multilingual-e5-large** | **%74.4** | **%93.0** | **%98.8** | %82.3 | **0.824** | **0.772** | **%79.2** |
| **2** | fikra \| bge-m3 | %69.8 | %89.5 | %95.3 | %79.2 | 0.788 | 0.736 | %75.4 |
| **3** | madde \| bge-m3 | %66.3 | %88.4 | %91.9 | **%83.9** | 0.755 | 0.688 | %74.2 |
| **4** | madde \| multilingual-e5-large | %65.1 | %88.4 | %94.2 | %80.0 | 0.753 | 0.663 | %72.3 |
| **5** | sabit500 \| multilingual-e5-large | %59.3 | %89.5 | %91.9 | %89.5 | 0.719 | 0.606 | %71.7 |

* **Kazanan Mimari (`fikra | multilingual-e5-large`):** 86 cevaplı sorunun 85'inde (%98.8) doğru dayanak fıkrasını ilk 10 sonuç içine getirmektedir.

---

## 3. Başka Bilgisayarda Çalıştırma Notu

Betiklerin üst kısmındaki `BASE_DIR` / `PROJE_KOK` yolları yerel çalışma dizinine (`D:\Code\Yuksek_Lisans\Dogal_Dil\Rag_Proje`) ayarlıdır. Farklı bir ortamda çalıştırmadan önce ilgili dosyalardaki kök dizin değişkenini kendi proje yolunuza göre güncelleyiniz.
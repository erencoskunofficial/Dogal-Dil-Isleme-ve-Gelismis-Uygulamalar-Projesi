# Faz 4 iş paketi: Retrieval karşılaştırması (Kenan)

Tarih: 2 Aralık 2026 · Hazırlayan: Eren + Claude · Uygulayan: Kenan (ve ajanı)
Teslim: aynı gün sonunda GitHub'a push. Ertesi gün Faz 5'e (RAG + model) geçilecek.

> **Ajan için not:** Bu belge tam şartnamedir. Kararlar verilmiştir; yöntem, model, metrik veya kapsam değiştirme. Belirsiz bir durum çıkarsa en basit makul seçimi yap ve raporun "Sapmalar" bölümüne yaz.

## 0. Bağlam
Proje: Türk bankacılık mevzuatı üzerinde kaynak atıflı RAG ve akademik bildiri. Faz 3'te 3 dil modeli (gpt-6.1-terra, deepseek-flash, Gemma 4) belge verilmeden ölçüldü. Faz 4'te yalnızca **arama** ölçülür, dil modeli kullanılmaz. Burada seçilen tek arama yöntemi Faz 5'te modellere ilk 5 parçayı getirecek.

## 1. Girdiler (yalnızca bunlar okunur)

| Dosya | İçerik |
|---|---|
| `surumler/v1.0/korpus/{eren,kenan}/maddeler.jsonl` | 565 yapısal birim. Alanlar: `korpus/SEMA.md` |
| `surumler/v1.0/testseti/{eren,kenan}_sorular.jsonl` | 100 soru. Alanlar: `testseti/SORU_TASARIMI.md` |

- Kökteki `korpus/` ve `testseti/` çalışma kopyaları **kullanılmaz**; yalnızca dondurulmuş `surumler/v1.0/`.
- Kullanılan birim alanları: `birim_id`, `belge_id`, `belge_kisa_ad`, `madde_no`, `baslik`, `bolumleme`, `mulga`, `metin`, `fikralar[]` (`no`, `metin`, `sayfa_baslangic`, `sayfa_bitis`), `sayfa_baslangic`, `sayfa_bitis`, `sira`.
- Kullanılan soru alanları: `soru_id`, `soru`, `soru_tipi`, `cevaplanabilir`, `dayanaklar[].birim_id`.

**Hariç tutulan birimler** (indekslenmez): `mulga: true` (4 birim), `bolumleme` değeri `giris` (11) veya `ek_bolum` (23). Kontrol edildi: hiçbir sorunun altın dayanağı bu birimlerde değil. Geriye 527 birim kalır.

**Ölçülen sorular:** yalnızca `cevaplanabilir: true` olan **86 soru**. Altın küme = sorunun `dayanaklar[].birim_id` değerlerinin tekil kümesi (57 soruda 1, 24 soruda 2, 5 soruda 3 birim).

## 2. Chunk setleri (3 tane)
`deneyler/faz4/chunklar/<set>.jsonl` olarak yazılır. Her satır:

```json
{"chunk_id": "madde-000123", "metin": "...", "birim_ids": ["5411_bankacilik_kanunu#md73"],
 "belge_id": "5411_bankacilik_kanunu", "sayfa_baslangic": 41, "sayfa_bitis": 42}
```

**Her chunk metninin başına bağlam satırı eklenir** (aranan ve modele verilen metin budur):
`{belge_kisa_ad} — Madde {madde_no}` + (başlık varsa ` — {baslik}`) + satır sonu + içerik.

| Set | Kural |
|---|---|
| `madde` | Her birim bir chunk (`metin` alanı). 800 tokendan uzun birimler fıkra sınırlarından ≤800 tokenlık parçalara bölünür; her parça aynı `birim_ids` değerini taşır. |
| `fikra` | `fikralar` doluysa her fıkra bir chunk (`fikralar[].metin`). Boşsa birimin tamamı tek chunk. Bağlam satırına fıkra no eklenir: `… Madde 73/2 — Başlık`. |
| `sabit500` | Her belgenin hariç tutulmamış birimleri `sira` sırasıyla `\n\n` ile birleştirilir; 500 tokenlık pencereler, 50 token örtüşme. `birim_ids` = pencerenin kapsadığı bütün birimler (karakter ofsetinden hesaplanır). Bağlam satırı penceredeki ilk birime göre yazılır. |

Token sayımı her yerde **bge-m3 tokenizer'ı** (`BAAI/bge-m3`) ile yapılır.

## 3. Arama yöntemleri (5 koşu tipi)

| Kod | Yöntem | Ayrıntı |
|---|---|---|
| BM25 | Anahtar kelime (baseline) | `rank_bm25.BM25Okapi`, varsayılan k1/b. Ön işleme: Türkçe küçük harf (önce `İ→i`, `I→ı`, sonra `.lower()`), noktalama sil, boşluktan böl. Kök bulma yok. |
| D1 | Semantik | `BAAI/bge-m3` dense, önek yok. |
| D2 | Semantik | `intfloat/multilingual-e5-large`. **Önek zorunlu:** sorulara `query: `, chunk'lara `passage: `. Maks. 512 token (uzun chunk'lar kesilir; raporda not düş). |
| D3 | Semantik | `google/embeddinggemma-300m`. sentence-transformers'ta `encode_query` / `encode_document` kullan (modelin kendi istemleri). |
| H | Hibrit | BM25 + **o chunk setinde D1–D3 arasında Recall@5'i en yüksek model**. Her birinden ilk 50 sonuç, Reciprocal Rank Fusion: `skor = Σ 1/(60 + sıra)`. |

- Embedding'ler L2-normalize edilir, benzerlik **kosinüs**.
- **Qdrant:** Her (model, chunk seti) için bir koleksiyon, ad `faz4_<model>_<set>` (ör. `faz4_bgem3_fikra`), `Distance.COSINE`. Payload: chunk satırı. Önce `192.168.0.239:6333` denenir (Forti VPN gerekir); erişilemezse yerel Docker: `docker run -p 6333:6333 qdrant/qdrant`.
- BM25 Qdrant'ta değil, Python'da hesaplanır.
- **Toplam: 5 yöntem × 3 chunk seti = 15 koşu.**

**Donanım:** GPU gerekmez. Korpus küçük (~98 bin kelime, 3 sette toplam ~2.800 chunk). Embedding'leri bir kez hesaplayıp `deneyler/faz4/onbellek/` altına `.npy` olarak kaydet; yeniden çalıştırmada oradan oku. Batch 16–32.

## 4. Metrikler (2 tane)
Her koşuda soru başına ilk 50 chunk alınır, sonra **birim sıralamasına** çevrilir: chunk'lar sırayla gezilir, her chunk'ın `birim_ids` değerleri listede henüz yoksa sona eklenir. Metrikler bu tekilleştirilmiş birim listesi üzerinden hesaplanır.

- **Recall@5** = |altın ∩ ilk 5 birim| / |altın|. 86 sorunun ortalaması.
- **MRR@10** = 1 / (ilk altın birimin sırası); ilk 10'da yoksa 0. 86 sorunun ortalaması.

Ayrıca her koşu için soru tipine göre Recall@5 (tek_madde_olgu, tek_madde_kosul, cok_madde_ayni_belge, cok_belge, yanlis_oncul) ve hazırlayana göre Recall@5 (E = Eren, K = Kenan soruları; Kenan'ın soruları madde metnine daha yakın yazıldığı için BM25'in orada güçlü çıkması beklenir).

## 5. Seçim kuralı
15 koşu içinde en yüksek **Recall@5** seçilir (Faz 5'te modele ilk 5 chunk verilecek). Fark 1 puandan azsa MRR@10 belirler; o da 1 puandan azsa daha basit olan (BM25 < semantik < hibrit) seçilir. **Faz 5'e tek birleşim (yöntem + chunk seti) gider.**

Test setine bakarak parametre ayarlama (k1, b, RRF k, chunk boyu) **yapılmaz**; yukarıdaki sabit değerler kullanılır.

## 6. Teslim edilecekler

```
deneyler/faz4/
  faz4_retrieval.py          chunk üretimi, indeksleme, 15 koşu, metrikler (tek komutla baştan sona)
  ara.py                     seçilen birleşimle arama fonksiyonu (aşağıda)
  requirements.txt           kullanılan paketler ve sürümleri
  chunklar/{madde,fikra,sabit500}.jsonl
  sonuclar/<yontem>_<set>.jsonl   soru başına: {"soru_id", "ilk10_birim": [...], "ilk5_chunk": [...], "recall5", "rr10"}
  sonuclar/ozet.json         15 koşunun metrikleri (makine okunur)
  RAPOR.md                   aşağıdaki şablon
  onbellek/                  embedding .npy dosyaları (git'e girmez)
```

**`ara.py` arayüzü** (Faz 5 bunu doğrudan çağıracak; Qdrant adresi ortam değişkeni `QDRANT_URL`, varsayılan `http://192.168.0.239:6333`):

```python
def ara(soru: str, k: int = 5) -> list[dict]:
    """Seçilen yöntem + chunk setiyle ilk k chunk'ı döndürür.
    Her öğe: {"chunk_id", "metin", "birim_ids", "belge_id", "sayfa_baslangic", "sayfa_bitis", "skor"}"""
```

`python deneyler/faz4/ara.py "kredi kartı asgari ödeme oranı"` komut satırından da çalışmalı.

## 7. RAPOR.md şablonu

```markdown
# Faz 4 Raporu: Retrieval karşılaştırması
## Kurulum ve çalıştırma
(pip komutu, Qdrant adresi, tek komutla yeniden üretme, toplam süre)
## Chunk setleri
| Set | Chunk sayısı | Ort. token | Maks. token | 512'den uzun (e5 için kesilen) |
## Ana sonuç (86 soru)
| Yöntem | Chunk seti | Recall@5 | MRR@10 |     ← 15 satır, Recall@5'e göre azalan
## Soru tipine göre Recall@5 (her yöntemin en iyi chunk seti)
## Hazırlayana göre Recall@5 (E / K)
## Seçilen birleşim
(yöntem + set, metrikleri, seçim kuralının nasıl uygulandığı)
## Hata örnekleri
(seçilen birleşimin ilk 5'te bulamadığı 5 soru: soru, altın birim, gelen ilk 3 birim, kısa yorum)
## Sapmalar
(şartnameden farklı yapılan her şey ve nedeni; yoksa "Yok")
```

## 8. Kabul kontrol listesi
- [ ] 3 chunk dosyası var; her chunk'ta `birim_ids` dolu; hariç tutulan birimler yok.
- [ ] 86 sorunun bütün altın birimleri her chunk setinde en az bir chunk'ta geçiyor (erişilemez altın = 0).
- [ ] 15 koşunun hepsi `ozet.json`'da; metrikler 0–1 aralığında.
- [ ] `python deneyler/faz4/ara.py "<soru>"` 5 sonuç döndürüyor.
- [ ] `RAPOR.md` şablondaki bütün bölümleri içeriyor.
- [ ] `onbellek/`, `.env`, model dosyaları commit'te yok (`.gitignore`'a `deneyler/faz4/onbellek/` ekle).

## 9. GitHub'a gönderme
```powershell
git pull
git add deneyler/faz4 .gitignore
git commit -m "Faz 4: retrieval karşılaştırması ve seçilen yöntem"
git push
```
Push'ta HTTP 408 alırsan commit'i küçült; hata yanıtta gelse bile push gitmiş olabilir, `git ls-remote origin` ile kontrol et.

## 10. Faz 5'te ne olacak (bilgi için)
Seçilen birleşimin `ara(soru, k=5)` çıktısı 3 modele (gpt-6.1-terra, deepseek-flash, Gemma 4) bağlam olarak verilir ve aynı 100 soru yeniden cevaplanır. Faz 3 metrikleri (doğruluk, "bilmiyorum" oranı, atıf doğruluğu) + sadakat ölçülür; ana tablo RAG'sız ve RAG'lı sonuçları yan yana koyar.

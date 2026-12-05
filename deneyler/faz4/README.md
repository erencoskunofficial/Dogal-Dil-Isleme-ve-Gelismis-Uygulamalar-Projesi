# Faz 4: Seçilen retrieval ve Faz 5 arayüzü

Faz 4 karşılaştırmasını Kenan yaptı; kodlar, chunk dosyaları ve açıklama `teslim_kenan/` altındadır (PR #1, 5 Aralık 2026). Sonuçlar oradan alınmıştır, testler yeniden koşulmamıştır.

## Seçilen birleşim

**Fıkra chunk seti + `intfloat/multilingual-e5-large`**: `teslim_kenan/chunks/chunks_son_hal/chunks_fikra.jsonl` (1.684 chunk).

| Ölçüt (86 cevaplanabilir soru) | Değer |
|---|---|
| Hit@1 | 0,744 |
| Hit@5 | 0,930 |
| Hit@10 | 0,988 |
| Recall@5 | 0,823 |
| MRR@10 | 0,824 |

12 koşunun tamamı Kenan'ın raporundadır (`teslim_kenan/kodlar/README.md`). Seçimi ağırlıklı bileşik skor belirledi: 0,30·Hit@1 + 0,30·Recall@5 + 0,25·MRR@10 + 0,15·nDCG@5.

## Faz 5 arayüzü: `ara.py`

```python
import sys; sys.path.insert(0, "deneyler/faz4")
from ara import ara, ara_toplu
ara("kredi kartı asgari ödeme oranı", k=5)   # -> list[dict]
ara_toplu(sorular, k=5)                        # 100 soru için tek seferde
```

Her sonuçta şu alanlar bulunur: `chunk_id`, `metin`, `birim_ids`, `belge_id`, `sayfa_baslangic`, `sayfa_bitis`, `skor`. Atıf yazımı için ek olarak `belge_kisa_ad`, `madde_no`, `fikra_no` ve `baslik` döner.

Komut satırından:

```powershell
pip install -r deneyler/faz4/requirements.txt
python -X utf8 deneyler/faz4/ara.py "kredi kartı asgari ödeme oranı"
```

İlk çalıştırmada model (~2,2 GB) indirilir ve chunk embedding'leri hesaplanıp `deneyler/faz4/onbellek/` altına kaydedilir. Bu klasör git'e girmez. Sonraki çalıştırmalar önbellekten okur. GPU gerekmez.

**Kenan'ın ayarlarıyla aynı:** `metin` alanı `passage: ` önekiyle, soru `query: ` önekiyle kodlanır; en fazla 512 token; L2-normalize; kosinüs benzerliği.

## Şartnameden (`FAZ4_KENAN_IS_PAKETI.md`) sapmalar

Aşağıdakiler bilerek kabul edildi ve bildiride not edilecek:

- **EmbeddingGemma koşulamadı.** 15 yerine 12 koşu yapıldı.
- **Seçim ölçütü farklı.** Recall@5 kuralı yerine bileşik skor kullanıldı. Recall@5'e göre sıralamada madde + bge-m3 (0,839) fıkra + e5'in (0,823) önündedir.
- **Puanlama düzeyi farklı.** Fıkra seti fıkra düzeyinde puanlandı; şartnamede madde düzeyi isteniyordu. Bu, fıkra setinin aleyhinedir.
- **sabit500 sonuçları güvenilir değil.** sabit500 parçalarında birim bilgisi yok ve eşleştirme alıntı metniyle yapıldı; Recall@5 her soruda Hit@5'e eşit çıkıyor.
- **İndeks kapsamı farklı.** Giriş ve ek bölüm birimleri indekse dahil edildi.
- **Qdrant kullanılmadı.** `ara.py` bellek içi arama yapar; 1.684 chunk için Qdrant gerekmez.

## Tutarlılık kontrolü (5 Aralık 2026)

`ara.py`, Kenan'ın 86 cevaplanabilir soruluk detay tablosundaki (`6_Soru_Bazli_Detay`, fikra | e5) sonuçlarla karşılaştırıldı:

- **İlk sonuç:** 86 sorunun 86'sında aynı.
- **İlk 3 sonuç:** 86 sorunun 85'inde sırasıyla aynı.

Tek fark K029'da 3. sıradadır. Orada iki chunk'ın skoru 0,8756'da eşit; fark, Kenan'ın GPU'da fp16, bizim CPU'da fp32 hesaplamamızdan gelen yuvarlamadır.

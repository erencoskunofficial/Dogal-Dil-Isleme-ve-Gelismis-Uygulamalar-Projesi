# Bankacılık Mevzuatı RAG Benchmark'ı

Kurumsal dokümanlar ve bankacılık mevzuatı üzerinde **metne bağlı ve kaynak atıflı** RAG mimarisi geliştirme projesinin veri seti (Faz 2).

- **Korpus:** 13 belge (kanun, yönetmelik, tebliğ, BDDK kurul kararı), madde/fıkra/bent ve sayfa düzeyinde yapılandırılmış **565 birim**
- **Test seti:** 100 soru (50 Eren `E001–E050`, 50 Kenan `K001–K050`). Her soruda beklenen cevap, dayanak madde, sayfa ve madde metninden birebir alıntı var.
- **Dondurulmuş sürüm:** `surumler/v1.0/`. Faz 3–5 deneyleri yalnızca bu sürümü kullanır.

## Klasörler

| Yol | İçerik |
|---|---|
| `korpus/<kisi>/pdf/`, `ek/` | Resmî kaynaklardan alınmış belgeler |
| `korpus/<kisi>/belgeler.json` | Belge künyeleri: Resmî Gazete, kaynak URL, SHA-256 |
| `korpus/<kisi>/maddeler.jsonl` | Yapısal birimler (madde → fıkra → bent, sayfa) |
| `korpus/<kisi>/metin/` | Temiz tam metinler (`<<<SAYFA n>>>` işaretli) |
| `korpus/<kisi>/istatistik.md` | Korpus istatistikleri |
| `korpus/SEMA.md` | Korpus alanlarının açıklaması |
| `testseti/<kisi>_sorular.jsonl` | Sorular (asıl kaynak dosya) |
| `testseti/SORU_TASARIMI.md` | Soru tipleri, dağılım ve şema |
| `testseti/*_insan_kontrol.xlsx` | İnsan kontrolü tabloları (JSONL'den üretilir) |
| `araclar/` | Betikler |
| `surumler/v1.0/` | Dondurulmuş veri seti + `MANIFEST.json` |

## Kurulum

```bash
pip install pymupdf python-docx openpyxl
```

## Komutlar

```bash
py -X utf8 -I araclar/korpus_olustur.py --kisi eren       # PDF → yapısal korpus
py -X utf8 -I araclar/korpus_dogrula.py --kisi eren       # korpus bütünlük kontrolü
py -X utf8 -I araclar/soru_dogrula.py --birlesik          # 100 sorunun otomatik kalite kontrolü
py -X utf8 -I araclar/inceleme_tablosu.py --kisi eren     # insan kontrolü için xlsx
py -X utf8 -I araclar/dondur.py --kontrol v1.0            # dondurulmuş sürümün bütünlüğü
```

## Soru tipleri (kişi başı)

| Tip | Adet |
|---|---|
| Tek madde – olgu | 16 |
| Tek madde – koşul/istisna | 10 |
| Aynı belgede çok madde | 7 |
| Çok belge | 7 |
| Cevapsız ("bilmiyorum" testi) | 7 |
| Yanlış öncül | 3 |

## Not

Faz 2.1'deki "madde bazında ayrıştırma" RAG chunking'i **değildir**. Yapısal birimler; altın etiket, atıf ve retrieval ölçümü için sabit referans görevi görür. Chunking yöntemleri Faz 4'te bu birimlerden üretilerek karşılaştırılır.

Ayrıntılar: `FAZ2_EREN_RAPOR.md`, `BIRLESTIRME_RAPORU.md`.

# HANDOFF — Bankacılık Mevzuatı RAG Projesi

Son güncelleme: 1 Aralık 2026 · Yazan: Claude (Eren'in oturumu) · Yeni bilgisayarda bu dosyayla devam edilir.

## Hedef
Türk bankacılık mevzuatı üzerinde **kaynak atıflı RAG** sistemi ve buna ait akademik bildiri. Ekip: **Eren** (kullanıcı) ve **Kenan**. Plan: `Proje_Plani.docx`, fazlar 1–8.

## Şu anki durum

| Faz | Durum |
|---|---|
| 1. Literatür ve gereksinim | ✅ Bitti (`Literatur_Taramasi.docx`, `Bankacilik_Mevzuati_Alt_Alan_Secimi.docx`) |
| 2.1 Korpus | ✅ 13 belge, 565 yapısal birim (madde → fıkra → bent + sayfa) |
| 2.2 Test seti | ✅ 100 soru: E001–E050 (Eren), K001–K050 (Kenan) |
| 2.3 Kalite kontrolü | ✅ Otomatik kontrol 0 hata, bağımsız ajan denetimi yapıldı, **`surumler/v1.0` donduruldu** |
| 2.3 İnsan kontrolü | ⏳ Eren soruları okudu, "okey" dedi. Excel'e resmî ONAY yazılmadı; gerekirse `testseti/birlesik_insan_kontrol.xlsx` |
| 2.4 Faz sonu test raporu | ⏭️ Eren'in kararıyla atlandı |
| **3. RAG'sız model seçimi** | **▶️ SIRADAKİ İŞ** |
| 4. Retrieval karşılaştırması | Kenan. Chunk setleri henüz üretilmedi (aşağıya bakın) |
| 5–8 | Başlanmadı |

## Yeni bilgisayarda kurulum

```bash
git clone https://github.com/erencoskunofficial/Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi.git
cd Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi
pip install pymupdf python-docx openpyxl
python -X utf8 -I araclar/dondur.py --kontrol v1.0           # "tüm özetler tutarlı" demeli
python -X utf8 -I araclar/soru_dogrula.py --birlesik         # Hata: 0 demeli
```

- Windows'ta `python` yerine `py` kullanılabilir.
- `.gitattributes` dosyasındaki `* -text` ayarı satır sonu dönüşümünü kapatır. Bunu silmeyin; silinirse dondurulmuş dosyaların SHA-256 özetleri bozulur.

## Önemli kararlar (tekrar tartışmayın)
1. **2.1'deki "madde bazında parçalama" chunking değildir.** `maddeler.jsonl` yapısal bir korpustur ve altın etiket ile atıf için sabit referanstır. Chunking yöntemleri (madde, fıkra, sabit 500/1000 token) Faz 4'te bu dosyadan üretilip karşılaştırılacak. Ölçüm `birim_id` üzerinden yapılır.
2. **Deneyler yalnızca `surumler/v1.0/` klasörünü okur.** `korpus/` ve `testseti/` çalışma kopyalarıdır. Değişiklik olursa yeni sürüm (`v1.1`) dondurulur; v1.0'ın üzerine yazılmaz (`dondur.py` buna izin vermez).
3. **Asıl veri JSONL dosyalarıdır.** Excel yalnızca inceleme tablosudur; `araclar/inceleme_tablosu.py` ile üretilir, kararlar `--geri-al` ile JSONL'e geri yazılır.
4. **Belge seçimleri:**
   - Kredi Yönetmeliği'nin 2023 tarihli yeni sürümü alındı; 2006 tarihli eski sürüm mülga.
   - Borç yapılandırma için yalnızca BDDK 11366 kararı korpusta. Eski 11240 ve 10972 kararları `korpus/eren/arsiv/` klasöründe, korpus dışı.
   - TCMB Ücret Tebliği Ek-1 korpusa eklendi.
5. **11366 kararının başvuru süresi doldu.** Bu karara dayanan soruların hepsi geçmiş zamanla yazıldı ve "zamana duyarlı" olarak işaretlendi.

## Veri yapısı (kısa)
- `korpus/<kisi>/maddeler.jsonl`: her satır bir birim. Alanlar: `birim_id` (ör. `5411_bankacilik_kanunu#md73`), `metin`, `fikralar[].bentler[]`, `sayfa_baslangic/bitis`, `baslik`, `ust_yapi`, `mulga`. Ayrıntılar `korpus/SEMA.md` içinde.
- `testseti/<kisi>_sorular.jsonl`: alanlar `soru`, `soru_tipi`, `zorluk`, `persona`, `cevaplanabilir`, `beklenen_cevap`, `anahtar_bilgiler`, `dayanaklar[{birim_id, fikra, bent, sayfa, alinti}]`, `notlar`. Şema `testseti/SORU_TASARIMI.md` içinde.
- **Soru tipleri (kişi başı):** tek_madde_olgu 16, tek_madde_kosul 10, cok_madde_ayni_belge 7, cok_belge 7, cevapsiz 7, yanlis_oncul 3.
  - Cevapsız sorular: E041–E047, K022, K044, K045, K046, K048, K049, K050.
  - Bunlarda doğru davranış "korpusta yok" demektir.
  - K048 ve K050 sınırda: "ceza var ama tutarı korpusta yok" diyen cevap doğru sayılmalı.

## SIRADAKİ İŞ: Faz 3, RAG'sız baseline

**Amaç:** Planda 3–4 model var, açık ve kapalı kaynak karışık. Modeller belge verilmeden 100 soruyu cevaplar. Ölçülecekler:
- doğruluk
- "bilmiyorum" davranışı: cevapsız sorularda reddetme oranı, cevaplanabilir sorularda gereksiz reddetme
- yanlış öncülü düzeltme

**Önerilen adımlar:**
1. Eren'e sorulacak: hangi modeller ve hangi API anahtarları var (OpenAI, Anthropic, Google, Ollama ile yerel Qwen/Llama/Gemma vb.)? Planda "kapalı model referans olarak tutulur" diyor.
2. `deneyler/faz3_baseline.py` yazılacak:
   - `surumler/v1.0/testseti/*_sorular.jsonl` okunur.
   - Her modele aynı Türkçe sistem istemi verilir: "Türk bankacılık mevzuatı uzmanısın; emin değilsen 'bilmiyorum' de; dayandığın mevzuatı belirt."
   - Cevaplar `deneyler/sonuclar/faz3/<model>.jsonl` dosyasına yazılır.
   - Sıcaklık 0 olur, tekrarlanabilirlik için model sürümü ve tarih kaydedilir.
3. `deneyler/degerlendir.py` yazılacak:
   - Doğruluk: LLM yargıç beklenen cevap ve `anahtar_bilgiler` ile karşılaştırır, 0/0,5/1 puan verir.
   - Cevapsız sorularda reddetme oranı.
   - Yanlış öncül sorularında öncülü düzeltme oranı.
   - Sonuçlar soru tipi, zorluk ve belgeye göre kırılır.
   - Yargıç istemi sabit tutulur, bir örneklem elle kontrol edilir.
4. Çıktı: `deneyler/sonuclar/faz3/ozet.md` (RAG'sız başarı tablosu) → 3.3'te Faz 5'e girecek 2–3 model seçilir.

**Faz 4 için hazırlık (Kenan'ın işi, istenirse öne alınabilir):** `chunklar/madde.jsonl`, `chunklar/fikra.jsonl` ve `chunklar/sabit500.jsonl` dosyaları `maddeler.jsonl`'den üretilecek.
- Her chunk `birim_id` ve sayfa taşır.
- Çok uzun maddeler (5411 md. 134: 2.409 kelime) madde bazlı sette fıkralara bölünür.
- Mülga maddeler ve kart yönetmeliğinin başvuru formu ekleri (`ekbolum*`) hariç tutulabilir.
- Vektör veritabanı Qdrant (planda sabit).

## Araçlar
| Betik | İş |
|---|---|
| `araclar/korpus_olustur.py --kisi X` | PDF/DOCX → `maddeler.jsonl`, `metin/`, `istatistik` |
| `araclar/korpus_dogrula.py --kisi X` | Korpus bütünlük kontrolü |
| `araclar/soru_dogrula.py --birlesik` | Soru kalite kontrolü |
| `araclar/excel_donustur.py` | Kenan'ın Excel formatı → JSONL (bir kez kullanıldı) |
| `araclar/inceleme_tablosu.py --kisi birlesik [--geri-al]` | İnsan kontrolü xlsx |
| `araclar/dondur.py --surum vX --kisiler eren kenan` / `--kontrol vX` | Dondurma / bütünlük |

## Bilinen tuzaklar
- **GitHub push'ta HTTP 408:** Büyük commit'i parçalara bölün. Hata yanıt aşamasında gelebilir; push aslında gitmiş olabilir, önce `git ls-remote origin` ile kontrol edin.
- **Python:** pdftotext Türkçe karakterleri bozuyor; PyMuPDF kullanın. Betikler `-X utf8 -I` ile çalıştırılır.
- **Fıkra ayrımı:** Eski kanunlarda (5411, 5464) fıkra numarası yok; girintiye göre sezgisel olarak ayrıldı.
- **Ayrı yayımlanan ekler:** Kredi Yönetmeliği Ek-1 ve Mevduat Yönetmeliği eki korpusta yok (müşteri sorularıyla ilgisi düşük).

## Raporlar
`FAZ2_EREN_RAPOR.md` · `BIRLESTIRME_RAPORU.md` · `testseti/eren_denetim_raporu.md` · `testseti/*_kalite_raporu.md` · `korpus/*/istatistik.md`

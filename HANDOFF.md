# HANDOFF — Bankacılık Mevzuatı RAG Projesi

Son güncelleme: 5 Aralık 2026 · Yazan: Claude (Eren'in oturumu) · Yeni bilgisayarda bu dosyayla devam edilir.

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
| 3. RAG'sız baseline | ✅ Bitti (`deneyler/sonuclar/faz3/ozet.md`). 20 cevabın elle kontrolü (yargıç uyumu) bekliyor |
| 4. Retrieval karşılaştırması | ✅ Kenan (`teslim_kenan/`, 5 Aralık). Seçilen: **fıkra + multilingual-e5-large**. Faz 5 arayüzü `deneyler/faz4/ara.py`; ayrıntı ve sapmalar `deneyler/faz4/README.md` |
| 5. RAG + model | ✅ 5 Aralık (`deneyler/sonuclar/faz5/ozet.md`). Doğruluk: DeepSeek 84,9 · Terra 82,6 · Gemma 78,5 (Faz 3: 32,6 / 47,7 / 27,3). Seçim kuralı (`deneyler/faz5_secim_kurali.md`, puanlar açılmadan yazıldı) → **gpt-6.1-terra** (Eren onayladı, tekrar tartışmayın). Yeniden çalıştırma: `py -X utf8 -I deneyler/faz5_rag.py baglam` / `sor --model hepsi`, `degerlendir.py hazirla|dogrula|birlestir --faz 5` |
| 6–8 | Başlanmadı |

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

## Faz 3 özeti (2 Aralık 2026)

**Kararlar (tekrar tartışmayın):**
- Modeller: `gpt-6.1-terra` (OpenAI), `deepseek-flash` (DeepSeek), Gemma 4 (`gemma4` = gemma-4-26b-a4b-awq, vLLM `http://192.168.0.239:5521/v1`, Forti VPN gerekir). Faz 3'te eleme yok; üçü de Faz 5'e girer, uygulama için tek model Faz 5 sonunda seçilir. Claude modelleri aday değil, çünkü yargıç Claude.
- Metrikler (az tutuldu): doğruluk (0/0,5/1), cevapsız sorularda "bilmiyorum" oranı, atıf doğruluğu; Faz 5'te + sadakat. Faz 4: Recall@5 ve MRR@10.
- Yargıç: 3 Claude Sonnet 5.5 ajanı kör puanlar (talimat `deneyler/istemler/yargic_faz3.md`), Claude Opus 5.5 denetler. API anahtarı yok; Claude Code aboneliği.
- API anahtarları kökteki `.env` dosyasında (gitignore'da): `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`.

**Sonuç:** Doğruluk Terra 47,7 · DeepSeek 32,6 · Gemma 27,3. Gemma neredeyse hiç "bilmiyorum" demiyor, atıflarının %52'si yanlış; Terra ve DeepSeek cevaplanabilir soruların ~%35'inde gereksiz reddediyor. Maliyet < 1,5 $.

**Yeniden çalıştırma:**
```bash
py -X utf8 -I deneyler/faz3_baseline.py --model hepsi      # kaldığı yerden devam eder
py -X utf8 -I deneyler/degerlendir.py hazirla|dogrula|birlestir
```
Notlar: Terra `temperature` kabul etmiyor (varsayılan 1); DeepSeek düşünme modunda, çıktı sınırı 16.000.

**Açık işler:**
1. ✅ Yargıç uyumu (5 Aralık): Faz 5'ten dengeli 20 öğe (`deneyler/insan_kontrol.py`, `sonuclar/faz5/insan_kontrol/`); Eren 20/20 Claude kararını doğru buldu (%100; %95 güven aralığının alt sınırı ≈ %83). Kontrolcü Claude puanını görerek karar verdi: bildiride "insan doğrulaması" diye yazılır, bağımsız puanlama denmez.
2. Faz 5: `deneyler/faz4/ara.py` (`ara_toplu(sorular, k=5)`) ile ilk 5 chunk modele verilir, aynı 100 soru, aynı yargıç süreci + sadakat. Faz 4 kararı (tekrar tartışmayın): Kenan'ın sonuçlarına güvenildi, testler yeniden koşulmadı; EmbeddingGemma kapsam dışı.
3. `Proje_Plani.docx` 3.3 ve 5.1 satırları güncellenmeli (eleme yok, 3 model devam).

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

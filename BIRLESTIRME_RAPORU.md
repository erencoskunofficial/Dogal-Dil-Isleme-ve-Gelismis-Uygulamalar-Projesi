# Eren + Kenan Birleştirme Raporu

Tarih: 1 Aralık 2026 · Durum: **TAMAMLANDI.** Aşağıdaki Kenan bulgularının hepsi düzeltildi (v2). Kenan'ın belge künyeleri resmî kaynaklarla doğrulandı. 100 soru 0 hata ile `surumler/v1.0` olarak donduruldu. Son insan kontrolü için `testseti/birlesik_insan_kontrol.xlsx` hazır; kontrol sonrası değişiklik olursa `v1.1` dondurulur.

> Aşağıdaki metin düzeltme öncesi tespitleri kayıt amaçlı içerir.

## Yapılanlar

1. **Kenan'ın PDF'leri ortak korpusa alındı.** Kaynak: `Veri_Seti_Hazirlik_Kenan/`, orijinallere dokunulmadı. Dosyalar standart adlarla `korpus/kenan/pdf/` klasörüne kopyalandı, künyeleri `korpus/kenan/belgeler.json` dosyasına yazıldı.
2. **Aynı betikle Kenan'ın korpusu üretildi.** 6 belge, 87 sayfa, **236 birim** (209 madde), ~36.300 kelime.
   - **Birleşik korpus:** 13 belge, **565 birim**.
   - **Doğrulama:** SHA-256 6/6 eşleşiyor, kayıp metin %0.
   - Tek hata: kart yönetmeliğinin sonundaki başvuru formunda boş bir tablo başlığı (`#ekbolum11`). Mevzuat içeriği değil, zararsız.
3. **Kenan'ın Excel'i ortak formata çevrildi.** Betik `araclar/excel_donustur.py`, çıktı `testseti/kenan_sorular.jsonl`.
   - 50 sorunun **hepsinde madde kimliği bulundu.**
   - Sayfa numaraları otomatik eklendi.
   - Excel'deki özet serbest yazıldığı için alıntılar madde metninden otomatik seçildi. 32 alıntı "zayıf eşleşme" olarak işaretli (`testseti/kenan_donusum_raporu.md`); bunların Kenan tarafından kontrol edilmesi gerekiyor.
4. **Birleşik doğrulama yapıldı.** `soru_dogrula.py --birlesik` 100 soruyu 565 birime karşı taradı. Biçim hatası: **1** (K032).
5. **Çapraz kontrol tabloları üretildi.**
   - `testseti/kenan_insan_kontrol.xlsx`: Eren, Kenan'ın sorularını kontrol eder.
   - `testseti/eren_insan_kontrol.xlsx`: Kenan, Eren'in sorularını kontrol eder.

## Bulgular

### Kenan'ın soruları: düzeltilmesi gerekenler

| Soru | Sorun | Öneri |
|---|---|---|
| **K047** | "Cevapsız" olarak işaretli ama Eren'in korpusunda cevap var: TCMB Ücret Tebliği md. 10/1-2'ye göre tahsis ücreti anaparanın binde beşini geçemez, ekspertizde yalnızca üçüncü kişilere ödenen ücret alınabilir. | **Yanlış öncüllü soruya çevrilsin.** Soru "kaç TL üst sınır" diye soruyor; doğru cevap "TL tavanı yok, binde beş oranı ve üçüncü kişi ücreti kuralı var". |
| **K048** | E041 ile neredeyse aynı soru (TMSF sigorta tutarı). | Biri değiştirilsin. |
| **K032** | "Çok madde" olarak etiketli, ama iki fıkra da aynı maddede (Kart Yön. md. 12). | Etiket "tek madde koşul" yapılsın. |
| **K049** | Doğru şekilde cevapsız. Ama Eren'in korpusundaki 11366 kararında "48 ay" geçiyor, sistem buna kayabilir. | Not alanına çeldirici olarak yazılsın. |
| Yanlış öncül | Kenan'da hiç yok (Eren'de 3). | 3 soru eklensin. K047'nin dönüştürülmesi bunlardan biri olabilir. |
| Cevapsız sayısı | 6 (Eren'de 7). | Değiştirilen K048 ile birlikte 7'ye tamamlanabilir. |
| Persona | 50 sorunun 50'si resmi, üçüncü şahıs dilinde. Müşteri ağzından soru yok. | En az 15–20 soru günlük dille yeniden yazılsın. |
| **Sözcük örtüşmesi** | Soru metni ile madde metni arasında medyan **%61** (Eren: %30); 44 sorunun 24'ünde %60'ın üzerinde. | Sorular madde metnine çok yakın. Bu, Faz 4'te anahtar kelime aramasını (BM25) yapay olarak güçlü gösterir. Aynı kaydırma önerilir. |
| Anahtar bilgiler | Excel'de bu alan yok; dönüşümde boş kaldı. | Cevapta mutlaka geçmesi gereken olgular eklensin. |

İçerik doğruluğu: 5464 sayılı Kanunun 8, 11 ve 26. maddeleri metinle karşılaştırıldı, Kenan'ın cevapları doğru. Diğer sorular insan kontrolünde gözden geçirilecek.

### Eren'in cevapsız sorularının Kenan korpusuna karşı kontrolü

| Soru | Sonuç |
|---|---|
| E041, E042, E044, E045, E046 | Kenan'ın belgelerinde cevap yok ✓ |
| E043 (havale ücreti şikâyetine cevap süresi) | Cevap yok. Çeldiriciler: 5464 md. 11 (kart şikâyetine 20 gün) ve KVKK md. 13 (30 gün). Not alanında zaten yazıyor ✓ |
| E047 (günlük transfer limiti) | Cevap yok. Çeldirici: MASAK md. 5/1-c'deki 30.000 TL'lik elektronik transfer kimlik tespiti eşiği bir transfer limiti değil. **Not alanına eklenmeli.** |

## Sıradaki adımlar

1. Kenan yukarıdaki tabloyu uygular. Düzeltmeler doğrudan `testseti/kenan_sorular.jsonl` dosyasında yapılır; Excel artık kaynak dosya değil.
2. Kenan `kenan_donusum_raporu.md` dosyasındaki 32 zayıf alıntıya bakar. Gerekirse alıntıyı madde metninden birebir kopyalar.
3. Çapraz insan kontrolü yapılır (iki xlsx). Kararlar betikle geri yazılır:
   ```powershell
   py -X utf8 -I araclar/inceleme_tablosu.py --kisi kenan --geri-al --kontrol-eden "Eren"
   ```
4. Birleşik doğrulama 0 hata verdiğinde ortak sürüm dondurulur:
   ```powershell
   py -X utf8 -I araclar/soru_dogrula.py --birlesik
   ```
   ```powershell
   py -X utf8 -I araclar/dondur.py --surum v1.0 --kisiler eren kenan
   ```
5. Kenan'dan eksik iki bilgi alınır: belgelerin kaynak URL'leri ve indirme tarihleri. Ayrıca kart yönetmeliğinin Resmî Gazete künyesi doğrulanmalı (10/3/2007, 26458 yazıldı; PDF'te geçmiyor).

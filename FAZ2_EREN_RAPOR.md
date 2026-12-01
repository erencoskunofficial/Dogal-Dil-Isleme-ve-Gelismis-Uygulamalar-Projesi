# Faz 2 Raporu: Eren'in Yarısı (2.1 Korpus · 2.2 Test Seti · 2.3 Kalite Kontrolü)

Tarih: 26 Kasım 2026 · Durum: **aday sürüm donduruldu (`surumler/eren-v1.0-rc`)**. Kesin v1.0 için insan kontrolü ve Kenan'ın yarısı bekleniyor.

## 0. 2.1'deki "parçalama" sorusu

**Soru:** Parçalama (chunking) Faz 4'te RAG için denenecekse, 2.1'de neden "madde bazında parçalama" yazıyor?

**Cevap:** İkisi farklı işler. Planda aynı kelime kullanıldığı için karışıyor.

| | Faz 2.1: yapısal ayrıştırma | Faz 4.2: chunking |
|---|---|---|
| Ne | Belgenin kendi hukuki yapısını (madde → fıkra → bent) ve sayfa numaralarını işaretlemek | Retrieval için metni parçalara bölmek |
| Sayı | Tek ve sabit. Belgenin doğal yapısı, tasarım tercihi değil | Birden çok, denenecek: sabit token (500/1000), madde bazlı, fıkra bazlı, semantik… |
| Neden gerekli | 1) Test setindeki "dayanak madde" etiketleri buna bağlanır. 2) Hangi chunking denenirse denensin, retrieval başarısı (Recall@k) aynı altın etikete göre ölçülür. 3) Cevapta "Kredi Yön. md. 12/4, s. 5" gibi atıf bundan üretilir. | En iyi retrieval yöntemini bulmak |

2.1'de chunking yapılsaydı test seti o chunk'lara bağımlı olurdu ve Faz 4'teki karşılaştırma adil olmazdı. Bu yüzden 2.1'de yalnızca yapısal ayrıştırma yapıldı, chunking yapılmadı. Faz 4'teki her chunking yöntemi `maddeler.jsonl` veya `metin/*.txt` üzerinden üretilebilir. Madde bazlı chunking o yöntemlerden yalnızca biri.

**Plana öneri:** 2.1 satırı "madde bazında parçalanması" yerine "madde/fıkra yapısının ve sayfa bilgisinin çıkarılması" olarak değiştirilsin.

## 1. Belgeler (2.1)

| # | Dosya | Resmi ad / tür | RG | Sayfa | Not |
|---|---|---|---|---|---|
| 1 | `5411_bankacilik_kanunu.pdf` | Bankacılık Kanunu | 1/11/2005, 25983 | 119 | Konsolide; son değişiklik CK 24/12/2025 |
| 2 | `bddk_kredi_yonetmeligi.pdf` | Bankaların Kredi İşlemlerine İlişkin Yönetmelik | **21/12/2023, 32406** | 8 | ⚠ 2006 tarihli eski yönetmelik **mülga**; indirilen yeni metin |
| 3 | `bddk_mevduat_yonetmeligi.pdf` | Mevduat ve Katılım Fonunun Kabulüne, Çekilmesine ve Zamanaşımına Uğrayan … Usul ve Esaslar Hk. Yönetmelik | 1/11/2006, 26333 | 6 | Son değişiklik 23/1/2024 |
| 4 | `bddk_borc_yapilandirma_11366.pdf` | BDDK Kurul Kararı 11366 (kredi kartı ve ihtiyaç kredisi yapılandırması) | RG'de yok | 1 | Listedeki "BDDK Kararları" belirsizdi; en güncel karar seçildi |
| 5 | `tcmb_tuketici_ucretleri.pdf` | Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hk. **Tebliğ (2020/7)**, TCMB | 7/3/2020, 31061 | 6 | Adı listede doğru yazılmış |
| 5a | `ek/tcmb_tuketici_ucretleri_ek1.docx` | Aynı tebliğin Ek-1'i: ücret alınabilecek hizmetler listesi | – | – | **Eklendi**; B alt alanı (ücretler) için gerekli |
| 6 | `bddk_bilgi_sistemleri.pdf` | Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hk. Yönetmelik | 15/3/2020, 31069 | 16 | |

Koordinatör kararları:
- 11240 ve 10972 sayılı eski yapılandırma kararları `korpus/eren/arsiv/` klasörüne alındı, korpusa girmedi. 11366 ile aynı konuyu farklı şartlarla (48 ve 60 ay vade) düzenliyorlar; test setinde belirsizlik yaratırlar.
- ⚠ 11366'nın başvuru süresi (3 ay) doldu. Karar içeriği geçerli ama "bugün başvurabilir miyim" türü sorular yanıltıcı olur. Bu yüzden test setinde bu türden soru yok.

**Korpus özeti** (`korpus/eren/istatistik.md`): 7 belge, 157 sayfa, **329 yapısal birim** (307 madde: 268 normal, 38 geçici, 1 ek, 4 mülga), 1.062 fıkra, 471 bent, ~64.600 kelime. En uzun madde: 5411 md. 134 (2.409 kelime). Bu, sabit boyutlu chunking için önemli bir uç durum.

**Veri bütünlüğü** (`korpus/eren/dogrulama_raporu.md`): 0 hata. Kontrol edilenler:
- SHA-256 değerleri: 7/7 eşleşiyor.
- Kayıp metin: %0.
- Atlanan madde numarası: yok.
- Paragraf içi satır sonu: 0.

## 2. Test seti (2.2): 50 soru

Dosya: `testseti/eren_sorular.jsonl`. Tasarım ve şema: `testseti/SORU_TASARIMI.md`. Kenan aynı şemayı kullanmalı.

| Tip | Adet | Ne ölçer |
|---|---|---|
| Tek madde, olgu (sayı, süre, oran) | 16 | Temel retrieval ve doğruluk |
| Tek madde, koşul/istisna | 10 | Şart okuma |
| Aynı belgede birden çok madde | 7 | Çok pasajlı retrieval |
| Birden çok belge (iki ayrı düzenleme) | 7 | Belgeler arası sentez; Faz 5.3 agentic deneyi için |
| Cevapsız | 7 | "Bilmiyorum" davranışı (5'i yakın tuzak) |
| Yanlış öncül | 3 | Sorudaki yanlış varsayımı düzeltme |

- **Zorluk:** kolay %34, orta %42, zor %24.
- **Persona:** müşteri 24, personel 14, uzman 12.
- **Belge dağılımı:** 5411'de 12, Bilgi Sist. 10, TCMB 10, Mevduat 7, Kredi 6, 11366'da 4, Ek-1'de 2.
- **Sözcük örtüşmesi:** soru ile madde metni arasındaki örtüşmenin medyanı %30. Sorular madde metnini kopyalamıyor, bu yüzden BM25 yapay olarak avantajlı değil.

Her soruda şunlar var: beklenen cevap, anahtar bilgiler, dayanak birim (`birim_id`), fıkra, sayfa ve madde metninden birebir alıntı.

## 3. Kalite kontrolü (2.3)

1. **Otomatik kontrol** (`araclar/soru_dogrula.py`): şema, birim kimliği, alıntının birebir varlığı, sayfa aralığı, dağılım ve tekrar. Sonuç: **0 hata, 0 uyarı**.
2. **Bağımsız içerik denetimi:** Soruları yazmamış ayrı bir ajan 50 soruyu madde metinleriyle tek tek karşılaştırdı (`testseti/eren_denetim_raporu.md`).
   - İlk sonuç: 33 soru doğru, 17 soru düzeltilmeli, çıkarılacak soru yok.
   - 17 düzeltmenin tamamı uygulandı (v2). İki "çok belgeli" soru aslında tek düzenlemeyi (tebliğ + kendi eki) okuyordu; bunların yerine gerçekten iki ayrı düzenlemeyi gerektiren yeni sorular yazıldı.
   - Düzeltilen her sorunun `notlar` alanında gerekçe var.
3. **Koordinatör kontrolü:** Değişen kritik sorular (E005, E035, E036, E049, E050) kaynak metinle yeniden karşılaştırıldı.
4. **Dondurma** (`araclar/dondur.py`): `surumler/eren-v1.0-rc/`. Dosyalar salt okunur; her dosyanın SHA-256'sı `MANIFEST.json`'da. Bütünlük kontrolü: `py -X utf8 -I araclar/dondur.py --kontrol eren-v1.0-rc`

## 4. Kalan işler

| İş | Kim | Nasıl |
|---|---|---|
| **İnsan kontrolü** (planda "elle doğrulama" olarak geçiyor) | Eren | `testseti/eren_insan_kontrol.xlsx` → her soruya ONAY, DÜZELT veya ÇIKAR yazılır → `py -X utf8 -I araclar/inceleme_tablosu.py --kisi eren --geri-al --kontrol-eden "Eren"` |
| Kenan'ın korpusu | Kenan | PDF'ler `korpus/kenan/pdf/`, `belgeler.json` aynı şemada → `py -X utf8 -I araclar/korpus_olustur.py --kisi kenan` → `korpus_dogrula.py --kisi kenan` (bkz. `korpus/SEMA.md`) |
| Kenan'ın 50 sorusu | Kenan | `testseti/kenan_sorular.jsonl`, aynı şema ve dağılım, soru_id K001–K050 |
| Çapraz çeldirici kontrolü | Eren ve Kenan | Kenan'ın korpusu oluşunca `soru_dogrula.py --birlesik` çalıştırılır. Cevapsız sorular (özellikle E041, E043, E045) Kenan'ın belgelerinde de aranır. E043 için bilinen çeldiriciler: 5464 md. 11 (kart şikâyetine 20 gün içinde cevap) ve KVKK md. 13. |
| Kesin sürüm | Eren ve Kenan | `py -X utf8 -I araclar/dondur.py --surum v1.0 --kisiler eren kenan` |
| 2.4 faz sonu testleri | Eren ve Kenan | `korpus_dogrula.py` ve `soru_dogrula.py` birim testlerine dönüştürülebilir |

**Öneriler** (karar sizin):
- B alt alanı için TCMB Tebliğ 2020/7 Uygulama Talimatı korpusa eklenebilir. Güncel ücret tavanları bu belgede; şu an korpusta yalnızca tebliğdeki başlangıç tutarları var.
- A alt alanı için Uzaktan Kimlik Tespiti Yönetmeliği eklenebilir.
- Planda eski Kredi Yönetmeliği (2006) adı geçiyorsa düzeltilmeli.

## Dosya haritası

```
korpus/SEMA.md                     alan açıklamaları + Kenan için kullanım
korpus/eren/pdf/  ek/  arsiv/      kaynak belgeler (arsiv = korpus dışı)
korpus/eren/belgeler.json          belge künyeleri (RG, URL, sha256)
korpus/eren/maddeler.jsonl         329 yapısal birim
korpus/eren/metin/                 temiz tam metinler (<<<SAYFA n>>> işaretli)
korpus/eren/istatistik.md          bildiri için korpus istatistikleri
testseti/eren_sorular.jsonl        50 soru
testseti/eren_insan_kontrol.xlsx   insan kontrolü tablosu
testseti/*_raporu.md               kalite + denetim raporları
araclar/                           betikler (korpus_olustur, korpus_dogrula, soru_dogrula, inceleme_tablosu, dondur)
surumler/eren-v1.0-rc/             dondurulmuş aday sürüm
```

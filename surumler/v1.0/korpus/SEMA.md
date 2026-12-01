# Yapısal korpus şeması (Faz 2.1)

Bu klasördeki çıktı **chunking değildir**. Temiz metin ile her maddenin sınırları, numarası, fıkraları ve sayfaları burada tutulur. Faz 4'teki chunking stratejileri (sabit token, madde, fıkra, semantik) bu yapının üzerinden üretilir. Aynı yapı test setinde dayanak maddesini etiketlemek ve cevapta "Belge X md. 9/2, s. 14" biçiminde atıf vermek için de kullanılır.

## Klasör yapısı

```
korpus/
  SEMA.md                      bu dosya
  <kisi>/                      eren, kenan, ...
    pdf/*.pdf                  GİRDİ: ham PDF'ler (dosya adı gövdesi = belge_id)
    ek/*.docx                  GİRDİ: DOCX ekler (yalnızca belgeler.json'da korpusta:true kaydı varsa işlenir)
    arsiv/                     korpus dışı tutulan dosyalar (işlenmez)
    belgeler.json              GİRDİ (opsiyonel): metadata; resmi_ad, kisa_ad, tur, sha256, korpusta okunur
    metin/<belge_id>.txt       temiz tam metin, sayfa işaretli
    metin/<belge_id>.dipnotlar.json   dipnotlar ve son notlar
    maddeler.jsonl             her satır bir yapısal birim
    istatistik.json / .md      korpus istatistikleri (bildiri tablosu)
    dogrulama_raporu.md        bütünlük kontrolleri
araclar/
  korpus_olustur.py            PDF -> metin + maddeler.jsonl + istatistik
  korpus_dogrula.py            bütünlük kontrolleri -> dogrulama_raporu.md
```

## Kullanım (Kenan için)

1. PDF'leri `korpus/kenan/pdf/` klasörüne koy. Dosya adı belge kimliği olur, örneğin `bddk_kredi_yonetmeligi.pdf` dosyasının kimliği `bddk_kredi_yonetmeligi` olur. Küçük harf, Türkçe karaktersiz ve boşluksuz ad kullan.
2. İstersen `korpus/kenan/belgeler.json` dosyasını ekle. Bu dosya bir liste olur ve her kayıtta `belge_id`, `dosya` (kişi klasörüne göre yol, ör. `pdf/x.pdf`, `ek/y.docx`), `resmi_ad`, `kisa_ad`, `tur`, `sha256`, `korpusta` alanları yer alır. Alanların hepsi zorunlu değildir.
   - `korpusta: false` olan kayıtlar işlenmez ve doğrulamaya (sha256 dahil) katılmaz. Dosya `pdf/` içinde dursa bile atlanır; yine de korpus dışı dosyaları `arsiv/` klasörüne koymak daha temizdir.
   - PDF'ler `pdf/` klasöründen kendiliğinden bulunur; belgeler.json kaydı zorunlu değildir.
   - **DOCX** dosyaları yalnızca belgeler.json'da `korpusta: true` ve `dosya` alanı `.docx` ile biten bir kayıt varsa işlenir. Okuma `python-docx` ile yapılır (`import docx`).
3. Proje kökünde şu komutları çalıştır:
   ```
   py -X utf8 -I araclar/korpus_olustur.py --kisi kenan
   py -X utf8 -I araclar/korpus_dogrula.py --kisi kenan
   ```
   - Tek belgeyi yeniden işlemek için `--belge <belge_id>` ver. Bu bayrak tekrarlanabilir. Diğer belgelerin birimleri korunur, ama istatistik yine tüm belgeler için yazılır.
   - `--tablo-yok` tablo tespitini kapatır ve işlemi hızlandırır.
   - Betikler yeniden çalıştırılabilir; her tam çalıştırma çıktıları baştan yazar.
4. `dogrulama_raporu.md` dosyasında HATA 0 olmalı. UYARI'ları PDF ile karşılaştırarak kontrol et; atlanan madde numarası çoğu zaman gerçekten kaldırılmış bir maddedir.

Gereksinim: Python 3.13 ve PyMuPDF (`import pymupdf`). pdftotext kullanılmaz, çünkü Türkçe karakterleri bozar.

## metin/<belge_id>.txt

- Her satır bir paragraf ya da başlıktır. Satır içi kırılmalar birleştirilir; madde, fıkra ve bent başları ayrı satırda kalır.
- `<<<SAYFA n>>>` işareti, bir sayfanın başladığı yere konur. Sayfa paragraf sınırında başlıyorsa işaret kendi satırında durur. Paragrafın ortasında başlıyorsa satır içinde ` <<<SAYFA n>>> ` olarak yer alır. Düz metin için işaretleri `re.sub(r"\s*<<<SAYFA \d+>>>\s*", " ", t)` ile silebilirsin.
- Temizlenenler şunlardır: tekrarlanan üst/alt bilgiler, sayfa numaraları, satır sonu tirelemesi, dipnot bölgesi (ayrı dosyaya alınır), metindeki üst simge dipnot numaraları ("bakanı,¹" → "bakanı,"), "____" ayırıcıları ve mevzuat.gov.tr'deki "Eki için tıklayınız" bağlantı metinleri.
- Korunanlar şunlardır: "(Değişik:…)", "(Ek:…)", "(Mülga:…)" gibi konsolide metin ibareleri ve "(…)". Tablolar satır satır, hücreleri ` | ` ile ayrılmış olarak yazılır.

## metin/<belge_id>.dipnotlar.json

`[{no, metin, sayfa, [sayfa_bitis], tur}]`

- `tur="dipnot"`: sayfa altı dipnotlarıdır. mevzuat.gov.tr kanun metinlerinde bunlar değişiklik notlarıdır.
- `tur="sonnot"`: mevzuat.gov.tr yönetmeliklerinin sonundaki italik "(n) …" notlarıdır. Metinde "(Değişik:…)(n)" biçiminde atıf alırlar.

## maddeler.jsonl alanları

| Alan | Açıklama |
|---|---|
| `birim_id` | `<belge_id>#<kimlik>`. Kimlik biçimleri: `md12`, `md66-A` (Madde 66/A), `gecici3`, `ek1`, `mukerrer12`, `giris`, `ekbolum1`, `p3` (yedek bölümleme). Korpus içinde benzersizdir. |
| `belge_id`, `belge_adi`, `belge_kisa_ad`, `belge_turu` | Belge kimliği ve belgeler.json'dan gelen adlar. |
| `sira` | Belge içindeki sıra (1'den başlar). |
| `madde_no` | Metin olarak tutulur: `"12"`, `"66/A"`; giriş için `"0"`. |
| `madde_turu` | `madde` \| `gecici` \| `ek` \| `mukerrer`. Madde dışı birimler: `giris` (ilk maddeden önceki künye veya başlangıç metni), `ek_bolum` (son maddeden sonraki cetvel, değişiklik tablosu, son notlar), `paragraf` (madde yapısı olmayan belgelerde yedek bölümleme), `ek_kalem` (DOCX tebliğ ekinin numaralı üst kategorisi, ör. "1. Bireysel Krediler"). |
| `bolumleme` | `madde` \| `giris` \| `ek_bolum` \| `ek_kalem` \| `yedek_numarali_paragraf` ("1-", "2." gibi numaralı karar maddeleri) \| `yedek_paragraf`. |
| `baslik` | Madde başlığı, örneğin "Kapsam". Geçici maddelerde başlık olmayabilir (`null`). |
| `ust_yapi` | Kısım ve bölüm zinciri, örneğin `["İKİNCİ KISIM — İzne Tâbi İşlemler", "BİRİNCİ BÖLÜM — Kuruluş ve Faaliyet İzinleri"]`. |
| `metin` | Birimin tam metni. "Madde 12 —" etiketiyle başlar, başlık hariçtir, paragraflar `\n` ile ayrılır, sayfa işareti içermez. |
| `sayfa_baslangic`, `sayfa_bitis` | Madde metninin ilk ve son PDF sayfası (1'den başlar). |
| `baslik_sayfasi` | Başlık önceki sayfadaysa o sayfa. |
| `sayfa_ofsetleri` | `[[karakter_ofseti, sayfa], …]`: `metin` içinde her sayfa geçişinin konumu. Bir chunk'ın sayfası buradan hesaplanır. |
| `mulga` | Madde bütünüyle kaldırılmışsa `true` ("Madde 72 — (Mülga: …)"). Kısmen mülga fıkralarda `false` kalır. |
| `fikralar` | `[{sira, no, metin, bentler, sayfa_baslangic, sayfa_bitis, mulga}]`. `no` numaralı fıkralarda "(3)" ifadesindeki 3'tür, numarasızlarda sıradır, md. 168 gibi maddelerde "A", "B" olur. `metin` madde etiketini içermez. |
| `bentler` | `[{bent: "a", metin, sayfa_baslangic, sayfa_bitis, alt_bentler: [{bent: "1", …}]}]` |
| `fikra_modu` | `numarali` ("(1)" ile başlayan fıkralar) \| `numarasiz` (eski tip; girintili paragraflardan sezgisel) \| `ust_harf` (A), B)) \| `mulga` \| `ek_alt_kalem` (DOCX ekte `fikralar` = alt kalemler; `no` = "1.1", "3.4" …). |
| `fikra_sayisi`, `bent_sayisi` | Sayılar. |
| `dipnotlar` | `[{no, tur, konum: "metin"/"baslik", ofset, sayfa, metin}]`. `ofset`, atfın `metin` içindeki konumudur. |
| `degisiklik_ibareleri` | Metindeki "(Değişik:…)", "(Ek:…)", "(Mülga …)", "(İptal …)" ibarelerinin ham listesi. |
| `karakter_sayisi`, `kelime_sayisi` | `metin` üzerinden hesaplanır. Kelime, boşlukla ayrılmış dizgidir. |
| `ic_atiflar` | Ham regex çıkarımıdır ve doğrulanmamıştır. Biçimi `[{tur: "madde"/"gecici_madde"/"kanun", ham, hedef_maddeler, fikra, bent, hedef, kanun_no, tarih, baslangic}]`. `hedef` değerleri: `ic` (aynı belge), `dis:<kanun_no>` (hemen önündeki "… sayılı X Kanununun"), `belirsiz`. |
| `uyari` | Yalnızca sorunlu birimlerde bulunur, örneğin yinelenen kimlik. |

## DOCX ekler (ör. `tcmb_tuketici_ucretleri_ek1`)

- Birim kimlikleri: `<belge_id>#giris` (ana başlık, ör. "Ek-1 Ürün veya Hizmet Sınıflandırmaları") ve üst kategori başına `<belge_id>#k1`, `#k2`, … (`madde_turu: "ek_kalem"`, `madde_no` = kategori numarası, `baslik` = kategori adı, `ust_yapi` = [ana başlık]). Alt kalemler (1.1, 1.2, …) `fikralar` listesindedir.
- DOCX'te sayfa bilgisi yoktur. Tüm birimler için `sayfa_baslangic = sayfa_bitis = 1` kabul edilir ve metin dosyasında tek bir `<<<SAYFA 1>>>` işareti bulunur. Atıf "Ek-1 md. 3.4" biçiminde yapılır, sayfa verilmez.
- Değişiklik ibareleri ("(Ek:RG-31/12/2020-31351)", kalem 3.4) metinde kalır ve `degisiklik_ibareleri` alanına alınır.
- Numaralı kategori yoksa yedek olarak her paragraf bir `paragraf` birimi olur.
- **Ana tebliğle bağlantı:** Ana tebliğ PDF'inde (`tcmb_tuketici_ucretleri.pdf`) "Eki için tıklayınız." satırı s. 6'dadır. Bu satır belgenin en sonunda, md. 17'den (Yürütme) ve italik son notlardan (1)–(4) sonra, Resmî Gazete tablosundan önce yer alır. Satır bir web bağlantı metni olduğu için temizlikte silinir; metin dosyasında ve hiçbir birimde yer almaz (konumu `tcmb_tuketici_ucretleri#ekbolum1` bölgesine denk gelir). Eke içerik olarak atıf yapan hüküm **md. 6/1**'dir ("ürün veya hizmetler Ek-1'de sınıflandırılmıştır", s. 2). Ek-1 birimleri ile md. 6 arasında otomatik bir bağlantı alanı yoktur; `belge_id` adından (`<ana>_ek1`) çıkarılabilir.

**Atıf örneği:** `belge_kisa_ad + " md. " + madde_no + "/" + fikra.no + ", s. " + fikra.sayfa_baslangic` → "5411 sayılı Bankacılık Kanunu md. 127/3, s. 72".

## Bilinen sınırlılıklar

- Numarasız fıkralı eski kanunlarda (5411 gibi) fıkra ayrımı sezgiseldir. Girintili paragraf yeni fıkra sayılır; ancak önceki paragraf ":", ";", "," ile bitiyorsa ya da paragraf bent ise (a), b)) fıkra devam eder. Değişiklik ibaresindeki sıra ile çapraz kontrol (`dogrulama_raporu.md`) 5411'de 22 fıkrada uyumsuzluk bulmadı. Yine de tam doğruluk garanti değildir.
- Tablolar PyMuPDF `find_tables` ile bulunur ve yalnızca çizgili tablolarda çalışır. Birleşik hücreli tablolarda satır ve hücre düzeni bozulabilir (5411'in sonundaki cetveller ve değişiklik tablosu, `ek_bolum` birimleri).
- Taranmış (görüntü) PDF'lerde metin çıkmaz; OCR yoktur. DOCX desteği yalnızca paragraf ve basit tabloları okur: sayfa yoktur, dipnot ve başlık stilleri kullanılmaz.
- Satır sonu tirelemesini birleştirme kodu var, ama eldeki belgelerde hiç tireleme bulunmadığı için gerçek veride sınanmadı.

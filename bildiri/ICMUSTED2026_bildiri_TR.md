# Türk Bankacılık Mevzuatı İçin Kaynak Atıflı Erişim Destekli Üretim: Arama Yöntemleri ve Büyük Dil Modellerinin Karşılaştırılması

> Bu dosya yalnızca okuma içindir: gönderilecek İngilizce bildirinin (`ICMUSTED2026_bildiri.docx`) birebir Türkçe karşılığıdır. Düzeltmeler İngilizce metne yapılır.

**Eren Coşkun¹, Kenan Tasavlı²**
¹Bilgisayar Mühendisliği Bölümü, Bursa Teknik Üniversitesi, Bursa, Türkiye
²Yapay Zekâ ve Makine Öğrenmesi Bölümü, Bursa Teknik Üniversitesi, Bursa, Türkiye (Kenan teyit edecek)
Sorumlu yazar: Eren Coşkun (e-posta: [e-posta])

## Özet

Büyük dil modelleri (BDM) finansal mevzuatla ilgili soruları cevaplamak için giderek daha çok kullanılıyor. Ancak kaynak metne erişimleri olmadığında çoğu zaman dayanaksız cevaplar ve yanlış mevzuat atıfları üretiyorlar. Bu çalışmada Türk bankacılık mevzuatı için kaynak atıflı bir erişim destekli üretim (RAG) sistemi kurulmuş ve değerlendirilmiştir.

13 mevzuat belgesinden (kanunlar, yönetmelikler, tebliğler ve kurul kararları) yapılandırılmış bir korpus oluşturulmuştur. Korpus, fıkra ve sayfa bilgisi taşıyan 565 madde düzeyinde birimden oluşmaktadır. Müşteri, banka personeli ve uzman bakış açılarıyla yazılmış 100 soruluk bir test seti hazırlanmıştır. Bu soruların 14'ü korpustan cevaplanamaz, 6'sı ise yanlış bir varsayım içerir.

Üç parçalama yöntemi ve dört arama yöntemi karşılaştırılmıştır. En iyi sonucu fıkra düzeyindeki parçalarla multilingual-e5-large gömme modeli vermiştir (Hit@5 = 0,93). Üç BDM, getirilen bağlamla ve bağlamsız olarak değerlendirilmiştir: gpt-6.1-terra, deepseek-flash ve yerel sunucuda çalışan Gemma 4. Cevaplar kapalı kaynak bir BDM yargıcı tarafından kör puanlanmış, kararların bir örneklemi yazarlarca doğrulanmıştır.

Erişim desteğiyle:
- cevap doğruluğu 27,3–47,7 puandan 78,5–84,9 puana yükselmiş,
- doğru atıf oranı %9–42'den %92–94'e çıkmış,
- yanlış atıf oranı bütün modellerde %1,2'ye düşmüş,
- modeller cevaplanamayan soruların %93–100'ünde cevabın kaynaklarda bulunmadığını söyleyebilmiştir.

En büyük kazanç küçük, yerel modelde görülmüştür. Sonuçlar, basit bir RAG hattının Türk bankacılık mevzuatına ilişkin BDM cevaplarını belirgin biçimde daha doğru ve izlenebilir hâle getirdiğini göstermektedir.

**Anahtar kelimeler:** Erişim destekli üretim, Bankacılık mevzuatı, Türkçe dil işleme, Büyük dil modelleri, Atıf doğruluğu

## 1. GİRİŞ

Türkiye'de bankacılık; TBMM, Bankacılık Düzenleme ve Denetleme Kurumu (BDDK) ve Türkiye Cumhuriyet Merkez Bankası (TCMB) tarafından çıkarılan, geniş ve sık değişen bir kanun, yönetmelik, tebliğ ve kurul kararı bütünüyle düzenlenir. Müşteriler ve banka çalışanları bu metinlerden sık sık kesin cevaplara ihtiyaç duyar. Örneğin bir bankanın alabileceği en yüksek ücret, kredi kartının asgari ödeme oranı ya da ATM kamera kayıtlarının saklanma süresi.

BDM'ler bu tür soruları akıcı biçimde cevaplar. Ancak yalnızca kendi parametrik bilgilerine dayandıklarında güncelliğini yitirmiş ya da uydurulmuş kurallar üretebilir, var olmayan maddelere atıf yapabilirler. BDM tabanlı ticari hukuk araştırma araçlarının bile sorguların kayda değer bir kısmında halüsinasyon ürettiği gösterilmiştir [1].

Erişim destekli üretim (RAG) bu soruna, belge koleksiyonundan ilgili pasajları getirip modelin cevabını bunlara dayandırarak çözüm getirir [2]. Mevzuat alanında, yükümlülüklerin bulunması ve dayanaklı cevap üretimi için İngilizce veri setleri ve ortak görevler önerilmiştir [3], [4]. İlgili çalışmalar şu konuları incelemiştir:
- üretilen metindeki atıfların nasıl değerlendirileceği [5],
- bağlam cevabı içermediğinde modelin reddetmeyi nasıl öğreneceği [6],
- "bilmiyorum" davranışının nasıl ölçüleceği [7].

Uygulamalı çalışmalar arama yapılandırmalarını karşılaştırmış [8] ve RAG sistemlerinin yaygın hata noktalarını raporlamıştır [9]. Türkçe için yakın tarihli bir çalışma parçalama ve gömme yöntemlerini karşılaştırmıştır [10]. Ancak bildiğimiz kadarıyla Türk bankacılık mevzuatında, cevaplanamayan sorulardaki reddetme davranışını da ölçen kaynak atıflı bir soru-cevap değerlendirmesi bulunmamaktadır.

Bu çalışmanın katkıları şunlardır:
1. 13 Türk bankacılık mevzuatından oluşan yapılandırılmış bir korpus ve madde/fıkra düzeyinde altın etiketli, cevaplanamayan ve yanlış öncüllü sorular içeren 100 soruluk bir test seti.
2. Üç parçalama ve dört arama yönteminin karşılaştırılması.
3. Üç BDM'nin erişimli ve erişimsiz olarak cevap doğruluğu, reddetme, atıf doğruluğu ve getirilen kaynaklara sadakat açısından değerlendirilmesi.

## 2. MATERYAL VE YÖNTEM

### 2.1. Korpus

Korpus, bankacılığın tüketiciye dönük alanlarını kapsar: genel bankacılık hukuku, kredi kartları, tüketici kredileri, mevduat, ücretler, elektronik bankacılık, kişisel verilerin korunması ve suç gelirlerinin aklanmasının önlenmesi (Tablo 1).

Resmî PDF sürümleri Mevzuat Bilgi Sistemi'nden ve BDDK ile TCMB'nin internet sitelerinden indirilmiştir. Her belge PyMuPDF ile madde düzeyinde birimlere ayrıştırılmıştır. Her birim fıkra ve bentlerini, sayfa aralığını, başlığını ve belge hiyerarşisindeki yerini korur; mülga maddeler işaretlenmiştir.

Korpus 565 birim, 1.651 fıkra ve yaklaşık 98.000 kelimeden oluşur. Sağlama toplamlarıyla 1.0 sürümü olarak dondurulmuştur ve bütün deneyler yalnızca bu sürümü okur.

**Tablo 1.** Korpustaki belgeler

| Belge | Tür | Birim |
|---|---|---|
| 5411 sayılı Bankacılık Kanunu | Kanun | 214 |
| 5464 sayılı Banka Kartları ve Kredi Kartları Kanunu | Kanun | 57 |
| 6698 sayılı Kişisel Verilerin Korunması Kanunu | Kanun | 39 |
| Bankaların Kredi İşlemlerine İlişkin Yönetmelik (BDDK) | Yönetmelik | 21 |
| Mevduat ve Katılım Fonunun Kabulüne … İlişkin Yönetmelik (BDDK) | Yönetmelik | 15 |
| Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (BDDK) | Yönetmelik | 49 |
| Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (BDDK) | Yönetmelik | 50 |
| Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK) | Yönetmelik | 64 |
| Finansal Tüketicilerden Alınacak Ücretlere İlişkin Tebliğ, Sayı 2020/7 (TCMB) | Tebliğ | 20 |
| 2020/7 sayılı Tebliğ Ek-1: Ürün ve Hizmet Sınıfları (TCMB) | Ek | 6 |
| Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ, Sayı 2020/16 (TCMB) | Tebliğ | 20 |
| Kredi kartı asgari ödeme oranlarına ilişkin 11605 sayılı Kurul Kararı (BDDK) | Kurul kararı | 6 |
| Kart borçları ve ihtiyaç kredilerinin yeniden yapılandırılmasına ilişkin 11366 sayılı Kurul Kararı (BDDK) | Kurul kararı | 4 |
| **Toplam** | | **565** |

### 2.2. Test Seti

İki yazarın her biri 50 soru yazmıştır. Her sorunun şu bilgileri vardır:
- altın cevap,
- anahtar bilgiler listesi,
- bir veya daha fazla altın dayanak birimi (belge, madde, fıkra, sayfa ve birebir alıntı).

Sorular üç bakış açısından yazılmıştır: müşteri (49), banka personeli (27) ve uzman (24). Zorluk olarak kolay (34), orta (41) ve zor (25) etiketlenmiştir. Altı soru tipi kullanılmıştır (Tablo 2).
- **Cevaplanamayan sorular:** Cevabı korpusta bulunmayan gerçekçi konular hakkındadır. Doğru davranış, kaynakların cevabı içermediğini söylemektir.
- **Yanlış öncüllü sorular:** Düzeltilmesi gereken yanlış bir varsayım içerir.

Otomatik kontrol, her altın alıntının atıf yapılan birimde birebir geçtiğini doğrulamıştır. Set dondurulmadan önce bütün sorular yeniden gözden geçirilmiştir.

**Tablo 2.** Test setindeki soru tipleri

| Soru tipi | Açıklama | Sayı |
|---|---|---|
| Tek madde, olgu | Cevap tek maddedeki bir olgu | 32 |
| Tek madde, koşul | Cevap tek maddedeki bir koşul veya istisnaya bağlı | 20 |
| Çok madde, aynı belge | Cevap bir belgenin iki veya daha fazla maddesini birleştirir | 14 |
| Çok belge | Cevap farklı belgelerdeki hükümleri birleştirir | 14 |
| Yanlış öncül | Soru yanlış bir varsayım içerir | 6 |
| Cevaplanamaz | Cevap korpusta yok | 14 |
| **Toplam** | | **100** |

### 2.3. Parçalama ve Arama

Korpustan üç parça seti türetilmiştir:
- madde düzeyinde parçalar (561),
- fıkra düzeyinde parçalar (1.684),
- 50 token örtüşmeli 500 tokenlık sabit pencereler (391).

Her parça, madde ve fıkra numarasını veren kısa bir etiketle başlar. Her sete dört arama yöntemi uygulanmıştır:
1. Türkçeye uygun küçük harf dönüşümüyle BM25 [11].
2. BAAI/bge-m3 ile yoğun arama [12].
3. intfloat/multilingual-e5-large ile yoğun arama [13]; modelin sorgu ve pasaj önekleri kullanılmıştır.
4. BM25 ile her setteki daha iyi yoğun modelin, k = 60 ile karşılıklı sıra birleştirmesi (RRF) yoluyla birleştirildiği hibrit yöntem [14].

Yoğun vektörler kosinüs benzerliğiyle bir Qdrant koleksiyonunda saklanmıştır.

Arama, 86 cevaplanabilir soruda şu ölçütlerle değerlendirilmiştir:
- Hit@k: ilk k sonuç içinde bir altın birim var mı,
- Recall@5: altın birimlerin ilk beş sonuçta bulunan oranı,
- MRR@10.

Çalışmanın geri kalanında kullanılan yapılandırma, bileşik bir skorla seçilmiştir: 0,30·Hit@1 + 0,30·Recall@5 + 0,25·MRR@10 + 0,15·nDCG@5. Sabit pencere setinde pencerelerle madde birimleri arasındaki bağlantı işleme sırasında kaybolduğu için bu setin sonuçları raporlanmamıştır.

### 2.4. Cevap Üretimi

Erişim ve maliyet profilleri farklı üç BDM karşılaştırılmıştır:
- gpt-6.1-terra: OpenAI API, akıl yürütme modeli, varsayılan sıcaklık,
- deepseek-flash: DeepSeek API, düşünme kipi, sıcaklık 0,
- Gemma 4 26B-A4B: 4 bite nicemlenmiş (AWQ), yerel sunucuda vLLM ile çalıştırılmış, sıcaklık 0.

Yargıç olarak bir Claude modeli kullanıldığı için Claude modelleri aday değildir.

Her model 100 sorunun hepsini iki ayarda cevaplamıştır:
- **Kapalı kitap:** Hiçbir belge verilmemiştir. Sistem istemi modelden şunları istemiştir: Türk bankacılık hukuku bilgisinden cevap vermesi, emin değilse bilmediğini söylemesi, yanlış öncülleri düzeltmesi ve dayandığı kanun ile maddeyi belirtmesi.
- **RAG:** Seçilen arama yönteminin döndürdüğü ilk beş fıkra, her biri belge adı, madde, fıkra ve sayfa bilgisiyle isteme eklenmiştir. Modelden yalnızca bu kaynaklardan cevap vermesi, kaynaklar cevabı içermiyorsa bunu söylemesi ve belge ile maddeye atıf yapması istenmiştir.

Bütün istemler Türkçedir ve bütün modeller birebir aynı bağlamı almıştır.

### 2.5. Değerlendirme

Cevaplar "yargıç olarak BDM" yaklaşımıyla puanlanmıştır [15], [16]. Her ayar için 300 cevap anonimleştirilmiş, karıştırılmış ve kapalı kaynak bir yargıç modelin (Claude Sonnet 5.5) üç örneği arasında paylaştırılmıştır. Yargıç soruyu, altın cevabı, anahtar bilgileri ve altın atıfları görmüştür; RAG ayarında ayrıca modele verilen beş pasajı da görmüştür.

Yargıcın verdiği puanlar:
- **Doğruluk:** 1 = bütün anahtar bilgiler doğru; 0,5 = ana olgu doğru ama bir anahtar bilgi eksik ya da ikincil bir iddia yanlış; 0 = yanlış, eksik ya da reddedilmiş.
- **Reddetme işareti.**
- **Atıf etiketi:** doğru, kısmen, yanlış, yok.
- **Sadakat (yalnız RAG):** bütün olgusal iddialar verilen pasajlarca destekleniyor, kısmen destekleniyor ya da desteklenmiyor.

Aynı ailenin daha güçlü bir modeli (Claude Opus 5.5) denetim yapmıştır. Denetlenen öğeler şunlardır: yargıçların "emin değilim" diye işaretledikleri, bütün "kısmen" atıflar, sadakati tam olmayan ve sıfır puanlı bütün cevaplar ve rastgele bir örneklem. RAG ayarında 300 öğenin 88'i denetlenmiş, 27 etiket düzeltilmiştir. Düzeltmelerin çoğu, ek atıflar için tek ve tutarlı bir kural uygulamak içindir.

Son olarak yazarlardan biri; bütün modelleri, puan düzeylerini ve cevaplanamayan soruları kapsayan, tabakalı seçilmiş 20 yargıç kararını elle kontrol etmiş ve 20'sine de katılmıştır (%95 güven aralığının alt sınırı yaklaşık %83).

Raporlanan ölçütler:
- **Doğruluk:** 86 cevaplanabilir sorudaki ortalama puan × 100.
- **Tam doğru:** 1 puan alan cevaplanabilir soruların oranı.
- **Reddetme (bilmiyorum):** 14 cevaplanamayan sorudan doğru biçimde reddedilenlerin oranı.
- **Gereksiz reddetme:** Modelin reddettiği cevaplanabilir soruların oranı.
- **Doğru ve yanlış atıf oranları:** Cevaplanabilir sorularda.
- **Sadakat:** Olgusal iddiaları pasajlarca tamamen desteklenen cevapların oranı.

## 3. SONUÇLAR

### 3.1. Arama

Tablo 3, madde ve fıkra parça setleri için arama sonuçlarını göstermektedir.
- **Yoğun modeller BM25'i açıkça geçmektedir.** Türkçenin zengin çekim yapısı, kök bulma olmadan birebir kelime eşleştirmeyi güvenilmez kılmaktadır.
- **Hibrit yöntem yoğun modelleri geçememiştir.** Zayıf BM25 sıralaması ilgili pasajları aşağı çekmiştir.
- **Seçilen yapılandırma:** fıkra parçaları ile multilingual-e5-large. En iyi Hit@1, Hit@5 ve MRR@10 değerlerini bu yapılandırma vermiştir. Madde parçaları ile bge-m3'ün Recall@5 değeri biraz daha yüksektir.

Seçilen yapılandırmayla cevaplanabilir soruların %96,5'inde ilk beş fıkra içinde bir altın madde yer almakta, bütün altın maddelerin %87,4'ü getirilmektedir.

**Tablo 3.** 86 cevaplanabilir soruda arama sonuçları

| Parça | Yöntem | Hit@1 | Hit@5 | Recall@5 | MRR@10 |
|---|---|---|---|---|---|
| Fıkra | BM25 | 0,384 | 0,593 | 0,497 | 0,463 |
| Fıkra | bge-m3 | 0,698 | 0,895 | 0,792 | 0,788 |
| Fıkra | multilingual-e5-large | **0,744** | **0,930** | 0,823 | **0,824** |
| Fıkra | Hibrit (BM25 + e5) | 0,593 | 0,779 | 0,677 | 0,677 |
| Madde | BM25 | 0,453 | 0,674 | 0,612 | 0,544 |
| Madde | bge-m3 | 0,663 | 0,884 | **0,839** | 0,755 |
| Madde | multilingual-e5-large | 0,651 | 0,884 | 0,800 | 0,753 |
| Madde | Hibrit (BM25 + bge-m3) | 0,616 | 0,814 | 0,750 | 0,702 |

### 3.2. Erişimli ve Erişimsiz Cevap Kalitesi

Tablo 4 iki ayarı karşılaştırmaktadır.

**Belgesiz (kapalı kitap):**
- Modeller soruların yarısından azını doğru cevaplamış, atıfları çoğu zaman yanlış olmuştur.
- Gemma 4, cevaplanabilir soruların yarısından fazlasında eşleşmeyen bir maddeye atıf yapmış ve neredeyse hiç bilmediğini kabul etmemiştir.
- gpt-6.1-terra ve deepseek-flash daha temkinli davranmış, ancak cevaplanabilir soruların yaklaşık üçte birini reddetmiştir.

**Erişimle (RAG):**
- Doğruluk 35 ile 52 puan arasında artmıştır.
- Yanlış atıflar bütün modellerde %1,2'ye düşmüştür.
- İki API modelinde gereksiz reddetme yaklaşık üçte birden %5,8–7,0'a inmiştir (Gemma 4'te %3,5).
- Bütün modeller cevaplanamayan soruların neredeyse hepsini, cevap uydurmak yerine reddetmiştir.
- En büyük kazanç küçük, yerel Gemma 4'te görülmüştür; doğruluğu 27,3'ten 78,5'e çıkmıştır.

**Tablo 4.** Kapalı kitap (KK) ve RAG ayarlarında cevap kalitesi (doğruluk puan, diğerleri %)

| Model | Ayar | Doğruluk | Tam doğru | Reddetme | Gereksiz reddetme | Doğru atıf | Yanlış atıf | Sadakat |
|---|---|---|---|---|---|---|---|---|
| gpt-6.1-terra | KK | 47,7 | 33,7 | 50,0 | 36,0 | 41,9 | 27,9 | - |
| gpt-6.1-terra | RAG | 82,6 | 72,1 | 100,0 | 7,0 | 94,2 | 1,2 | 100,0 |
| deepseek-flash | KK | 32,6 | 15,1 | 28,6 | 33,7 | 22,1 | 25,6 | - |
| deepseek-flash | RAG | 84,9 | 76,7 | 100,0 | 5,8 | 94,2 | 1,2 | 94,9 |
| Gemma 4 | KK | 27,3 | 11,6 | 14,3 | 1,2 | 9,3 | 52,3 | - |
| Gemma 4 | RAG | 78,5 | 64,0 | 92,9 | 3,5 | 91,9 | 1,2 | 91,3 |

Tablo 5, RAG doğruluğunu soru tipine göre ayırmaktadır. Tek maddelik soruları bütün modeller iyi cevaplamaktadır. Birden fazla madde ya da belgeyi birleştirmeyi gerektiren sorular ise 64–79 puanla ana zayıflık olarak kalmaktadır. Muhtemel bir neden, ilk beş fıkranın gerekli hükümlerin hepsini her zaman içermemesidir.

**Tablo 5.** RAG ayarında soru tipine göre doğruluk

| Soru tipi | n | gpt-6.1-terra | deepseek-flash | Gemma 4 |
|---|---|---|---|---|
| Tek madde, olgu | 32 | 89,1 | 90,6 | 87,5 |
| Tek madde, koşul | 20 | 87,5 | 90,0 | 80,0 |
| Çok madde, aynı belge | 14 | 67,9 | 71,4 | 64,3 |
| Çok belge | 14 | 75,0 | 78,6 | 67,9 |
| Yanlış öncül | 6 | 83,3 | 83,3 | 83,3 |
| Cevaplanamaz | 14 | 100,0 | 100,0 | 92,9 |

deepseek-flash ile gpt-6.1-terra arasındaki doğruluk farkı (2,3 puan), 86 soruluk bir test setinin örnekleme hatasından (yaklaşık 4–5 puan) küçüktür. Bu nedenle puanlar açılmadan önce yazılan seçim kuralı, modelleri ikinci adımda güvenilirliğe göre karşılaştırmıştır:
- gpt-6.1-terra, cevapları her durumda kaynaklara tamamen sadık kalan tek modeldir.
- Ayrıca daha hızlıdır (cevap başına ortalama 3,7 sn'ye karşı 8,2 sn).

Bu nedenle uygulama için gpt-6.1-terra seçilmiştir. Verinin kurum dışına çıkmaması gereken durumlarda Gemma 4 cazip bir seçenek olmaya devam etmektedir.

### 3.3. Sınırlılıklar

- **Test seti küçüktür ve yazarlarca yazılmıştır.** Birkaç puanlık farklar aşırı yorumlanmamalıdır.
- **Yargıç bir BDM'dir.** Kararları denetlenmiş ve bir örneklemi yazarlarca doğrulanmıştır. Ancak yazarlar doğrulama sırasında yargıcın puanını görmüştür; bu nedenle bu bir bağımsız etiketleme değil, doğrulamadır.
- **Arama deneyleri tam yapılamamıştır.** Planlanan üçüncü gömme modeli (EmbeddingGemma) çalıştırılamamıştır. Arama yapılandırması da yalnızca Recall@5 yerine bileşik bir skorla seçilmiştir.
- **Mevzuat zamanla değişir.** Korpus, 2026 sonunda yürürlükte olan metinleri yansıtmaktadır.

## 4. SONUÇ

Bu çalışma, basit bir RAG hattının genel amaçlı BDM'leri Türk bankacılık mevzuatı için belirgin biçimde daha güvenilir yardımcılara dönüştürdüğünü göstermektedir. Hat üç bileşenden oluşur: fıkra düzeyinde parçalar, çok dilli yoğun bir arama modeli ve yalnızca verilen kaynaklardan cevap verme talimatı.

En önemli etki yalnızca daha yüksek doğruluk değil, izlenebilirliktir. Cevaplar doğru maddeyi göstermekte ve kaynaklar bir soruyu kapsamadığında modeller kural uydurmayı bırakmaktadır. Bu, uydurulmuş bir ücret sınırının ya da sürenin müşterileri ve çalışanları yanıltabileceği bankacılıkta önemlidir. Yerel donanımda çalışan küçük bir modelin ticari modellere yakın bir düzeye ulaşması, veriyi dış servislere gönderemeyen kurumlar için de bu tür sistemleri uygulanabilir kılmaktadır.

Gelecek çalışmalar şunları ele alacaktır:
- birden fazla hüküm gerektiren sorular; örneğin maddeler arası atıfları izleyen bir ajanla,
- Türkçe hukuk gömme modellerinin değerlendirilmesi,
- test setinin genişletilmesi,
- sistemin kaynak gösteren bir web servisi olarak yayına alınması.

## Kaynaklar

İngilizce bildirideki 16 IEEE kaynağın aynısıdır (çevrilmez):
1. Magesh vd. 2025, hukuk araştırma araçlarında halüsinasyon.
2. Lewis vd. 2020, RAG'ın ilk makalesi.
3. Gokhan vd. 2024, RIRAG.
4. Gokhan ve Briscoe 2025, mevzuat RAG'ı.
5. Gao vd. 2023, ALCE, atıflı metin üretimi.
6. Song vd. 2025, RAG'da güvenilirlik ve reddetmeyi öğrenme.
7. Wen vd. 2024, reddetme taraması.
8. Wang vd. 2024, RAG en iyi uygulamaları.
9. Barnett vd. 2024, RAG'ın yedi hata noktası.
10. Türkel vd. 2026, Türkçe RAG'da parçalama ve gömme karşılaştırması.
11. Robertson ve Zaragoza 2009, BM25.
12. Chen vd. 2024, bge-m3.
13. Wang vd. 2024, multilingual E5.
14. Cormack vd. 2009, RRF.
15. Zheng vd. 2023, yargıç olarak BDM.
16. Saad-Falcon vd. 2024, ARES.

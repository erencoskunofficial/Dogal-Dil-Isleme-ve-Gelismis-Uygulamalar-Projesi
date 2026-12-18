"""Bildirinin Türkçe içeriği (hoca için; kongreye İngilizce gider).
Kullanım: py -X utf8 -I bildiri/olustur_bildiri.py tr  → bildiri/ICMUSTED2026_bildiri_TR.docx
İngilizce metinde (olustur_bildiri.py) yapılan her içerik değişikliği buraya da işlenmeli.
"""

BASLIK = ("Türkçe Mevzuat Metinleri İçin Kaynak Atıflı Erişim Destekli Üretim: "
          "Arama Yöntemleri Ve Büyük Dil Modellerinin Karşılaştırılması")
YAZARLAR = [("Eren Coşkun", "1"), ("Kenan Taşavlı", "2")]
KURUMLAR = ["1Bilgisayar Mühendisliği Bölümü, Bursa Teknik Üniversitesi, Bursa, Türkiye",
            "2Yapay Zekâ ve Makine Öğrenmesi Bölümü, Bursa Teknik Üniversitesi, Bursa, Türkiye"]
SORUMLU = "Sorumlu yazar: Eren Coşkun (e-posta: eren.coskun@iletisimyazilim.com)"
ETIKET = {"ozet": "Özet", "anahtar": "Anahtar Kelimeler: ", "kaynak": "Kaynaklar", "tablo": "Tablo"}

OZET = (
    "Büyük dil modelleri (BDM) finansal mevzuatla ilgili soruları cevaplamak için giderek daha çok kullanılmaktadır; "
    "ancak kaynak metne erişimleri olmadığında çoğu zaman dayanaksız cevaplar ve yanlış mevzuat atıfları "
    "üretmektedirler. Bu çalışmada Türk bankacılık mevzuatı için kaynak atıflı bir erişim destekli üretim (RAG) "
    "sistemi kurulmuş ve değerlendirilmiştir. 13 mevzuat belgesinden (kanunlar, yönetmelikler, tebliğler ve kurul "
    "kararları) fıkra ve sayfa bilgisi taşıyan 565 madde düzeyinde birimden oluşan yapılandırılmış bir korpus "
    "oluşturulmuştur. Müşteri, banka personeli ve uzman bakış açılarıyla yazılmış 100 soruluk bir test seti "
    "hazırlanmıştır; soruların 14'ü korpustan cevaplanamaz, 6'sı yanlış bir varsayım içerir. Üç parçalama ve dört "
    "arama yöntemi karşılaştırılmış, en iyi sonucu fıkra düzeyindeki parçalarla multilingual-e5-large gömme modeli "
    "vermiştir (Hit@5 = 0,93). Üç BDM (gpt-6.1-terra, deepseek-flash ve yerel sunucuda çalışan Gemma 4) getirilen "
    "bağlamla ve bağlamsız olarak değerlendirilmiştir. Cevaplar kapalı kaynak bir BDM yargıcı tarafından kör "
    "puanlanmış, kararların bir örneklemi yazarlarca doğrulanmıştır. Erişim desteği cevap doğruluğunu 27,3-47,7 "
    "puandan 78,5-84,9 puana yükseltmiş, doğru atıf oranını %9-42'den %92-94'e çıkarmış, yanlış atıf oranını bütün "
    "modellerde %1,2'ye düşürmüş ve modellerin cevaplanamayan soruların %93-100'ünde cevabın kaynaklarda "
    "bulunmadığını söylemesini sağlamıştır. En büyük kazanç küçük, yerel modelde görülmüştür. Sonuçlar, basit bir "
    "RAG hattının Türk bankacılık mevzuatına ilişkin BDM cevaplarını belirgin biçimde daha doğru ve izlenebilir "
    "hâle getirdiğini göstermektedir."
)
ANAHTAR = "Erişim destekli üretim, Bankacılık mevzuatı, Türkçe dil işleme, Büyük dil modelleri, Atıf doğruluğu"

GOVDE = [
    ("h1", "1. GİRİŞ"),
    ("p", "Türkiye'de bankacılık; Türkiye Büyük Millet Meclisi, Bankacılık Düzenleme ve Denetleme Kurumu (BDDK) ve "
          "Türkiye Cumhuriyet Merkez Bankası (TCMB) tarafından çıkarılan, geniş ve sık değişen bir kanun, yönetmelik, "
          "tebliğ ve kurul kararı bütünüyle düzenlenir. Müşteriler ve banka çalışanları bu metinlerden sık sık kesin "
          "cevaplara ihtiyaç duyar; örneğin bir bankanın alabileceği en yüksek ücret, kredi kartının asgari ödeme "
          "oranı ya da ATM kamera kayıtlarının saklanma süresi. BDM'ler bu tür soruları akıcı biçimde cevaplar; ancak "
          "yalnızca kendi parametrik bilgilerine dayandıklarında güncelliğini yitirmiş ya da uydurulmuş kurallar "
          "üretebilir ve var olmayan maddelere atıf yapabilirler. BDM tabanlı ticari hukuk araştırma araçlarının bile "
          "sorguların kayda değer bir kısmında halüsinasyon ürettiği gösterilmiştir [1]."),
    ("p", "Erişim destekli üretim (RAG), belge koleksiyonundan ilgili pasajları getirip modelin cevabını bunlara "
          "dayandırarak bu soruna çözüm getirir [2]. Mevzuat alanında yükümlülüklerin bulunması ve dayanaklı cevap "
          "üretimi için İngilizce veri setleri ve ortak görevler önerilmiştir [3], [4]. İlgili çalışmalar üretilen "
          "metindeki atıfların nasıl değerlendirileceğini [5], bağlam cevabı içermediğinde modelin reddetmeyi nasıl "
          "öğreneceğini [6] ve reddetme davranışının nasıl ölçüleceğini [7] incelemiştir. Uygulamalı çalışmalar arama "
          "yapılandırmalarını karşılaştırmış [8] ve RAG sistemlerinin yaygın hata noktalarını raporlamıştır [9]. "
          "Türkçe için yakın tarihli bir çalışma parçalama ve gömme yöntemlerini karşılaştırmıştır [10]; ancak "
          "bildiğimiz kadarıyla Türk bankacılık mevzuatında, cevaplanamayan sorulardaki reddetme davranışını da ölçen "
          "kaynak atıflı bir soru-cevap değerlendirmesi bulunmamaktadır."),
    ("p", "Bu çalışmanın katkıları şunlardır: (i) 13 Türk bankacılık mevzuatından oluşan yapılandırılmış bir korpus "
          "ve madde/fıkra düzeyinde altın etiketli, cevaplanamayan ve yanlış öncüllü sorular içeren 100 soruluk bir "
          "test seti; (ii) üç parçalama ve dört arama yönteminin karşılaştırılması; (iii) üç BDM'nin erişimli ve "
          "erişimsiz olarak cevap doğruluğu, reddetme, atıf doğruluğu ve getirilen kaynaklara sadakat açısından "
          "değerlendirilmesi."),

    ("h1", "2. MATERYAL VE YÖNTEM"),
    ("h2", "2.1. Korpus"),
    ("p", "Korpus, bankacılığın tüketiciye dönük alanlarını kapsar: genel bankacılık hukuku, kredi kartları, tüketici "
          "kredileri, mevduat, ücretler, elektronik bankacılık, kişisel verilerin korunması ve suç gelirlerinin "
          "aklanmasının önlenmesi (Tablo 1). Resmî PDF sürümleri Mevzuat Bilgi Sistemi'nden ve BDDK ile TCMB'nin "
          "internet sitelerinden indirilmiştir. Her belge PyMuPDF ile madde düzeyinde birimlere ayrıştırılmıştır; her "
          "birim fıkra ve bentlerini, sayfa aralığını, başlığını ve belge hiyerarşisindeki yerini korur, mülga maddeler "
          "işaretlenmiştir. Korpus 565 birim, 1.651 fıkra ve yaklaşık 98.000 kelimeden oluşur. Sağlama toplamlarıyla "
          "1.0 sürümü olarak dondurulmuştur ve bütün deneyler yalnızca bu sürümü okur."),
    ("tablo", 1, "Korpustaki belgeler (BDDK: Bankacılık Düzenleme ve Denetleme Kurumu, TCMB: Türkiye Cumhuriyet Merkez "
                 "Bankası, MASAK: Mali Suçları Araştırma Kurulu)",
     [["Belge", "Tür", "Birim"],
      ["5411 sayılı Bankacılık Kanunu", "Kanun", "214"],
      ["5464 sayılı Banka Kartları ve Kredi Kartları Kanunu", "Kanun", "57"],
      ["6698 sayılı Kişisel Verilerin Korunması Kanunu", "Kanun", "39"],
      ["Bankaların Kredi İşlemlerine İlişkin Yönetmelik (BDDK)", "Yönetmelik", "21"],
      ["Mevduat ve Katılım Fonunun Kabulüne İlişkin Yönetmelik (BDDK)", "Yönetmelik", "15"],
      ["Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (BDDK)", "Yönetmelik", "49"],
      ["Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (BDDK)", "Yönetmelik", "50"],
      ["Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK)", "Yönetmelik", "64"],
      ["Finansal Tüketicilerden Alınacak Ücretlere İlişkin Tebliğ, Sayı 2020/7 (TCMB)", "Tebliğ", "20"],
      ["2020/7 sayılı Tebliğ Ek-1: Ürün ve Hizmet Sınıfları (TCMB)", "Ek", "6"],
      ["Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ, Sayı 2020/16 (TCMB)", "Tebliğ", "20"],
      ["Kredi kartı asgari ödeme oranlarına ilişkin 11605 sayılı Kurul Kararı (BDDK)", "Kurul kararı", "6"],
      ["Kart borçları ve ihtiyaç kredilerinin yeniden yapılandırılmasına ilişkin 11366 sayılı Kurul Kararı (BDDK)", "Kurul kararı", "4"],
      ["Toplam", "", "565"]], [6370, 1600, 1100]),

    ("h2", "2.2. Test Seti"),
    ("p", "İki yazarın her biri 50 soru yazmıştır. Her sorunun bir altın cevabı, anahtar bilgiler listesi ve bir veya "
          "daha fazla altın dayanak birimi (belge, madde, fıkra, sayfa ve birebir alıntı) vardır. Sorular müşteri (49), "
          "banka personeli (27) ve uzman (24) bakış açılarıyla yazılmış; kolay (34), orta (41) ve zor (25) olarak "
          "etiketlenmiştir. Altı soru tipi kullanılmıştır (Tablo 2). Cevaplanamayan sorular, cevabı korpusta "
          "bulunmayan gerçekçi konular hakkındadır ve doğru davranış kaynakların cevabı içermediğini söylemektir. "
          "Yanlış öncüllü sorular düzeltilmesi gereken yanlış bir varsayım içerir. Otomatik kontrol, her altın "
          "alıntının atıf yapılan birimde birebir geçtiğini doğrulamış; set dondurulmadan önce bütün sorular yeniden "
          "gözden geçirilmiştir."),
    ("tablo", 2, "Test setindeki soru tipleri",
     [["Soru tipi", "Açıklama", "Sayı"],
      ["Tek madde, olgu", "Cevap tek maddedeki bir olgu", "32"],
      ["Tek madde, koşul", "Cevap tek maddedeki bir koşul veya istisnaya bağlı", "20"],
      ["Çok madde, aynı belge", "Cevap bir belgenin iki veya daha fazla maddesini birleştirir", "14"],
      ["Çok belge", "Cevap farklı belgelerdeki hükümleri birleştirir", "14"],
      ["Yanlış öncül", "Soru yanlış bir varsayım içerir", "6"],
      ["Cevaplanamaz", "Cevap korpusta yok", "14"],
      ["Toplam", "", "100"]], [2600, 5470, 1000]),

    ("h2", "2.3. Parçalama ve Arama"),
    ("p", "Korpustan üç parça seti türetilmiştir: madde düzeyinde parçalar (561), fıkra düzeyinde parçalar (1.684) ve "
          "50 token örtüşmeli 500 tokenlık sabit pencereler (391). Her parça madde ve fıkra numarasını veren kısa bir "
          "etiketle başlar. Her sete dört arama yöntemi uygulanmıştır: Türkçeye uygun küçük harf dönüşümüyle BM25 [11]; "
          "BAAI/bge-m3 ile yoğun arama [12]; sorgu ve pasaj önekleri kullanılarak intfloat/multilingual-e5-large ile "
          "yoğun arama [13]; ve BM25 ile her setteki daha iyi yoğun modelin k = 60 ile karşılıklı sıra birleştirmesi "
          "(RRF) yoluyla birleştirildiği hibrit yöntem [14]. Yoğun vektörler kosinüs benzerliğiyle bir Qdrant "
          "koleksiyonunda saklanmıştır."),
    ("p", "Arama, 86 cevaplanabilir soruda Hit@k (ilk k sonuç içinde bir altın birim bulunması), Recall@5 (altın "
          "birimlerin ilk beş sonuçta bulunan oranı) ve 10'a kadar ortalama karşılıklı sıra (MRR@10) ile "
          "değerlendirilmiştir. Çalışmanın geri kalanında kullanılan yapılandırma bileşik bir skorla seçilmiştir "
          "(0,30·Hit@1 + 0,30·Recall@5 + 0,25·MRR@10 + 0,15·nDCG@5; nDCG normalleştirilmiş indirimli birikimli "
          "kazançtır). Sabit pencere setinde pencerelerle madde birimleri arasındaki bağlantı işleme sırasında "
          "kaybolduğu için bu setin sonuçları raporlanmamıştır."),

    ("h2", "2.4. Cevap Üretimi"),
    ("p", "Erişim ve maliyet profilleri farklı üç BDM karşılaştırılmıştır: gpt-6.1-terra (OpenAI API, akıl yürütme "
          "modeli, varsayılan sıcaklık), deepseek-flash (DeepSeek API, düşünme kipi, sıcaklık 0) ve aktivasyona duyarlı "
          "ağırlık nicemlemesiyle (AWQ) 4 bite nicemlenmiş, yerel sunucuda vLLM ile çalıştırılan Gemma 4 26B-A4B "
          "(sıcaklık 0). Yargıç olarak bir Claude modeli kullanıldığı için Claude modelleri aday değildir. Her model "
          "100 sorunun hepsini iki ayarda cevaplamıştır. Kapalı kitap ayarında hiçbir belge verilmemiş; sistem istemi "
          "modelden Türk bankacılık hukuku bilgisinden cevap vermesini, emin değilse bilmediğini söylemesini, yanlış "
          "öncülleri düzeltmesini ve dayandığı kanun ile maddeyi belirtmesini istemiştir. RAG ayarında seçilen arama "
          "yönteminin döndürdüğü ilk beş fıkra, her biri belge adı, madde, fıkra ve sayfa bilgisiyle isteme eklenmiş; "
          "modelden yalnızca bu kaynaklardan cevap vermesi, kaynaklar cevabı içermiyorsa bunu söylemesi ve belge ile "
          "maddeye atıf yapması istenmiştir. Bütün istemler Türkçedir ve bütün modeller birebir aynı bağlamı almıştır."),

    ("h2", "2.5. Değerlendirme"),
    ("p", "Cevaplar \"yargıç olarak BDM\" yaklaşımıyla puanlanmıştır [15], [16]. Her ayar için 300 cevap "
          "anonimleştirilmiş, karıştırılmış ve kapalı kaynak bir yargıç modelin (Claude Sonnet 5.5) üç örneği arasında "
          "paylaştırılmıştır. Yargıç soruyu, altın cevabı, anahtar bilgileri ve altın atıfları; RAG ayarında ayrıca "
          "modele verilen beş pasajı görmüştür. Yargıç doğruluk (1: bütün anahtar bilgiler doğru; 0,5: ana olgu doğru "
          "ama bir anahtar bilgi eksik ya da ikincil bir iddia yanlış; 0: yanlış, eksik ya da reddedilmiş), reddetme "
          "işareti, atıf etiketi (doğru, kısmen, yanlış, yok) ve RAG için sadakat (bütün olgusal iddialar verilen "
          "pasajlarca destekleniyor, kısmen destekleniyor ya da desteklenmiyor) puanları vermiştir. Aynı ailenin daha "
          "güçlü bir modeli (Claude Opus 5.5); yargıçların emin olmadığını işaretlediği öğeleri, bütün kısmen "
          "atıfları, sadakati tam olmayan ve sıfır puanlı bütün cevapları ve rastgele bir örneklemi denetlemiştir "
          "(RAG ayarında 300 öğenin 88'i); 27 etiket, çoğunlukla ek atıflar için tek ve tutarlı bir kural uygulamak "
          "amacıyla düzeltilmiştir. Son olarak yazarlardan biri; bütün modelleri, puan düzeylerini ve cevaplanamayan "
          "soruları kapsayan, tabakalı seçilmiş 20 yargıç kararını elle kontrol etmiş ve 20'sine de katılmıştır (%95 "
          "güven aralığının alt sınırı yaklaşık %83)."),
    ("p", "Raporlanan ölçütler şunlardır: doğruluk, 86 cevaplanabilir sorudaki ortalama puanın 100 ile çarpımı; tam "
          "doğru, 1 puan alan cevaplanabilir soruların oranı; reddetme, 14 cevaplanamayan sorudan doğru biçimde "
          "reddedilenlerin oranı; gereksiz reddetme, modelin reddettiği cevaplanabilir soruların oranı; cevaplanabilir "
          "sorularda doğru ve yanlış atıf oranları; ve sadakat, olgusal iddiaları pasajlarca tamamen desteklenen "
          "cevapların oranı."),

    ("h1", "3. BULGULAR"),
    ("h2", "3.1. Arama"),
    ("p", "Tablo 3, madde ve fıkra parça setleri için arama sonuçlarını göstermektedir. Yoğun modeller BM25'i açıkça "
          "geçmektedir; Türkçenin zengin çekim yapısı, kök bulma olmadan birebir kelime eşleştirmeyi güvenilmez "
          "kılmaktadır. Hibrit yöntem yoğun modelleri geçememiştir, çünkü zayıf BM25 sıralaması ilgili pasajları aşağı "
          "çekmiştir. En iyi Hit@1, Hit@5 ve MRR@10 değerlerini fıkra parçaları ile multilingual-e5-large vermiş ve bu "
          "yapılandırma seçilmiştir; madde parçaları ile bge-m3'ün Recall@5 değeri biraz daha yüksektir. Seçilen "
          "yapılandırmayla cevaplanabilir soruların %96,5'inde ilk beş fıkra içinde bir altın madde yer almakta, bütün "
          "altın maddelerin %87,4'ü getirilmektedir."),
    ("tablo", 3, "86 cevaplanabilir soruda arama sonuçları",
     [["Parça", "Yöntem", "Hit@1", "Hit@5", "Recall@5", "MRR@10"],
      ["Fıkra", "BM25", "0,384", "0,593", "0,497", "0,463"],
      ["Fıkra", "bge-m3", "0,698", "0,895", "0,792", "0,788"],
      ["Fıkra", "multilingual-e5-large", "0,744", "0,930", "0,823", "0,824"],
      ["Fıkra", "Hibrit (BM25 + e5)", "0,593", "0,779", "0,677", "0,677"],
      ["Madde", "BM25", "0,453", "0,674", "0,612", "0,544"],
      ["Madde", "bge-m3", "0,663", "0,884", "0,839", "0,755"],
      ["Madde", "multilingual-e5-large", "0,651", "0,884", "0,800", "0,753"],
      ["Madde", "Hibrit (BM25 + bge-m3)", "0,616", "0,814", "0,750", "0,702"]],
     [1300, 2770, 1250, 1250, 1250, 1250]),

    ("h2", "3.2. Erişimli ve Erişimsiz Cevap Kalitesi"),
    ("p", "Tablo 4 iki ayarı karşılaştırmaktadır. Belgesiz ayarda modeller soruların yarısından azını doğru cevaplamış "
          "ve atıfları çoğu zaman yanlış olmuştur; Gemma 4 cevaplanabilir soruların yarısından fazlasında eşleşmeyen "
          "bir maddeye atıf yapmış ve neredeyse hiç bilmediğini kabul etmemiştir. gpt-6.1-terra ve deepseek-flash daha "
          "temkinli davranmış, ancak cevaplanabilir soruların yaklaşık üçte birini reddetmiştir. Erişimle doğruluk 35 "
          "ile 52 puan arasında artmış, yanlış atıflar bütün modellerde %1,2'ye düşmüş ve iki API modelinde gereksiz "
          "reddetme yaklaşık üçte birden %5,8-7,0'a inmiştir (Gemma 4'te %3,5). Bütün modeller cevaplanamayan soruların "
          "neredeyse hepsini, cevap uydurmak yerine reddetmiştir. En büyük kazanç küçük, yerel Gemma 4'te görülmüş; "
          "doğruluğu 27,3'ten 78,5'e çıkmıştır."),
    ("tablo", 4, "Kapalı kitap (KK) ve RAG ayarlarında cevap kalitesi (doğruluk puan, diğer değerler %)",
     [["Model", "Ayar", "Doğruluk", "Tam doğru", "Reddetme", "Gereksiz reddetme", "Doğru atıf", "Yanlış atıf", "Sadakat"],
      ["gpt-6.1-terra", "KK", "47,7", "33,7", "50,0", "36,0", "41,9", "27,9", "-"],
      ["gpt-6.1-terra", "RAG", "82,6", "72,1", "100,0", "7,0", "94,2", "1,2", "100,0"],
      ["deepseek-flash", "KK", "32,6", "15,1", "28,6", "33,7", "22,1", "25,6", "-"],
      ["deepseek-flash", "RAG", "84,9", "76,7", "100,0", "5,8", "94,2", "1,2", "94,9"],
      ["Gemma 4", "KK", "27,3", "11,6", "14,3", "1,2", "9,3", "52,3", "-"],
      ["Gemma 4", "RAG", "78,5", "64,0", "92,9", "3,5", "91,9", "1,2", "91,3"]],
     [1700, 760, 920, 940, 1000, 950, 1000, 950, 850]),
    ("p", "Tablo 5, RAG doğruluğunu soru tipine göre ayırmaktadır. Tek maddelik soruları bütün modeller iyi "
          "cevaplarken birden fazla madde ya da belgeyi birleştirmeyi gerektiren sorular 64-79 puanla ana zayıflık "
          "olarak kalmaktadır. Muhtemel bir neden, ilk beş fıkranın gerekli hükümlerin hepsini her zaman "
          "içermemesidir."),
    ("tablo", 5, "RAG ayarında soru tipine göre doğruluk",
     [["Soru tipi", "n", "gpt-6.1-terra", "deepseek-flash", "Gemma 4"],
      ["Tek madde, olgu", "32", "89,1", "90,6", "87,5"],
      ["Tek madde, koşul", "20", "87,5", "90,0", "80,0"],
      ["Çok madde, aynı belge", "14", "67,9", "71,4", "64,3"],
      ["Çok belge", "14", "75,0", "78,6", "67,9"],
      ["Yanlış öncül", "6", "83,3", "83,3", "83,3"],
      ["Cevaplanamaz", "14", "100,0", "100,0", "92,9"]],
     [3170, 700, 1730, 1730, 1740]),
    ("p", "deepseek-flash ile gpt-6.1-terra arasındaki doğruluk farkı (2,3 puan), 86 soruluk bir test setinin "
          "örnekleme hatasından (yaklaşık 4-5 puan) küçüktür. Bu nedenle puanlar açılmadan önce yazılan seçim kuralı "
          "modelleri ikinci adımda güvenilirliğe göre karşılaştırmıştır: gpt-6.1-terra cevapları her durumda "
          "kaynaklara tamamen sadık kalan tek modeldir ve aynı zamanda daha hızlıdır (cevap başına ortalama 3,7 sn'ye "
          "karşı 8,2 sn); bu yüzden uygulama için seçilmiştir. Verinin kurum dışına çıkmaması gereken durumlarda "
          "Gemma 4 cazip bir seçenek olmaya devam etmektedir."),

    ("h2", "3.3. Sınırlılıklar"),
    ("p", "Test seti küçüktür ve yazarlarca yazılmıştır; bu nedenle birkaç puanlık farklar aşırı yorumlanmamalıdır. "
          "Yargıç bir BDM'dir; kararları denetlenmiş ve bir örneklemi yazarlarca doğrulanmış olsa da yazarlar "
          "doğrulama sırasında yargıcın puanını gördüğünden bu bağımsız bir etiketleme değil, bir doğrulamadır. "
          "Planlanan üçüncü gömme modeli (EmbeddingGemma) çalıştırılamamış, arama yapılandırması da yalnızca Recall@5 "
          "yerine bileşik bir skorla seçilmiştir. Son olarak mevzuat zamanla değişir; korpus 2026 sonunda yürürlükte "
          "olan metinleri yansıtmaktadır."),

    ("h1", "4. SONUÇ"),
    ("p", "Bu çalışma; fıkra düzeyinde parçalar, çok dilli yoğun bir arama modeli ve yalnızca verilen kaynaklardan "
          "cevap verme talimatından oluşan basit bir RAG hattının, genel amaçlı BDM'leri Türk bankacılık mevzuatı için "
          "belirgin biçimde daha güvenilir yardımcılara dönüştürdüğünü göstermektedir. En önemli etki yalnızca daha "
          "yüksek doğruluk değil, izlenebilirliktir: cevaplar doğru maddeyi göstermekte ve kaynaklar bir soruyu "
          "kapsamadığında modeller kural uydurmayı bırakmaktadır. Bu, uydurulmuş bir ücret sınırının ya da sürenin "
          "müşterileri ve çalışanları yanıltabileceği bankacılıkta önemlidir. Yerel donanımda çalışan küçük bir modelin "
          "ticari modellere yakın bir düzeye ulaşması, veriyi dış servislere gönderemeyen kurumlar için de bu tür "
          "sistemleri uygulanabilir kılmaktadır. Gelecek çalışmalar, birden fazla hüküm gerektiren soruları (örneğin "
          "maddeler arası atıfları izleyen bir ajanla) ele alacak, Türkçe hukuk gömme modellerini değerlendirecek, test "
          "setini genişletecek ve sistemi kaynak gösteren bir web servisi olarak yayına alacaktır."),
]

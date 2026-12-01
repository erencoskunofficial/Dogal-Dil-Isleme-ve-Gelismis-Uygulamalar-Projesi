# Paket 1, parça 01 (10 öğe)

---

## Öğe X001

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Bu yıl kartımın en düşük ödemesini üç kez yatıramadım ama bunlar art arda değildi. Kartım tamamen kullanılmaz hâle gelir mi?

**Altın cevap:** Hayır, tamamen değil. Kart Yönetmeliği md. 22/6'ya göre bir takvim yılı içinde asgari ödeme tutarı toplam üç kez ödenmeyen kredi kartları nakit kullanımına kapatılır; üst üste üç kez ödenmeyen kartlar ise hem nakit kullanımına hem de mal ve hizmet alımına kapatılır. Bu kartların limiti dönem borcunun tamamı ödenene kadar artırılamaz.

**Anahtar bilgiler:** toplam üç kez: nakit kullanımına kapanır; üst üste üç kez: alışverişe de kapanır; borç tamamen ödenene kadar limit artırılmaz

**Dayanaklar:**
  - Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (Kart Yönetmeliği), madde 22, fıkra 6 — alıntı: "Bir takvim yılı içinde asgari ödeme tutarı; toplam üç kez ödenmeyen kredi kartları nakit kullanımına, üst üste üç kez ödenmeyen kredi kartları nakit kullanımı ile mal ve hizmet alımına kapatılır. Söz konusu kredi kartlarının limitleri dönem borcunun tamamının ödenmesine kadar arttırılamaz"

**Notlar:** v2: müşteri senaryosuna çevrildi; cevap 'toplam' ve 'üst üste' ayrımını yaptırıyor.

**Modelin cevabı:**

<cevap>
**Hayır.** Bir takvim yılı içinde asgari ödeme tutarı art arda olmamak üzere üç kez ödenmezse kredi kartı **nakit kullanımına** kapatılır. Sırf bu nedenle mal ve hizmet alımına kapatılması gerekmez.

Alışverişe de kapatılma, asgari ödeme tutarının **üst üste üç kez** ödenmemesi hâlinde uygulanır. Nakit kullanımına kapatılan kartın yeniden açılması için dönem borcunun tamamının ödenmesi gerekir.

**Dayanak:** Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, madde 22.
</cevap>

---

## Öğe X004

- soru_tipi: cok_madde_ayni_belge
- cevaplanabilir: true

**Soru:** Kartımın dönem borcu 200 bin lirayı aştı ve ödemeyi geciktirdim. Bana uygulanabilecek gecikme faizinin tavanı, referans orana toplam kaç baz puan eklenerek bulunuyor?

**Altın cevap:** TCMB 2020/16 sayılı Tebliğ md. 4/1-c'ye göre dönem borcu 180.000 TL'nin üzerindeki kartlarda aylık azami akdi faiz oranı referans orana 114 baz puan eklenerek belirlenir. Md. 5/1'e göre aylık azami gecikme faizi, azami akdi faiz oranına 30 baz puan eklenerek bulunur. Toplamda referans orana 144 baz puan eklenir.

**Anahtar bilgiler:** 180.000 TL üzeri: referans + 114 baz puan; gecikme faizi: akdi faiz + 30 baz puan; toplam 144 baz puan

**Dayanaklar:**
  - Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ (Sayı: 2020/16) (TCMB Azami Faiz Tebliği), madde 4, fıkra 1, bent c — alıntı: "Dönem borcu (Değişik ibare:RG-13/12/2025-33106) yüz seksen bin Türk lirasının üzerinde olan kredi kartları için (Değişik ibare:RG-13/12/2025-33106) 114, baz puan eklenerek belirlenir."
  - Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ (Sayı: 2020/16) (TCMB Azami Faiz Tebliği), madde 5, fıkra 1 — alıntı: "Türk lirası cinsinden kredi kartı işlemlerinde uygulanacak aylık azami gecikme faiz oranları, Türk lirası cinsinden kredi kartı işlemlerinde uygulanacak aylık azami akdi faiz oranlarına 30 baz puan eklenerek belirlenir."

**Notlar:** v2: müşteri senaryosuna çevrildi; md. 5/1 alıntısı cevabı taşıyan cümleyle değiştirildi. Zamana duyarlı.

**Modelin cevabı:**

<cevap>
Kredi kartı borcunun ödenmemesi durumunda uygulanacak gecikme faizi oranı, Türkiye Cumhuriyet Merkez Bankası (TCMB) tarafından belirlenen referans oran üzerinden hesaplanır.

Mevzuat uyarınca, kredi kartı borcunun asgari tutarının ödenmemesi durumunda uygulanacak **gecikme faiz oranı**, TCMB tarafından ilan edilen aylık akdi faiz oranına **en fazla 0,30 (yüzde otuz) puan** eklenerek belirlenir.

Ancak sorunuzdaki "referans orana toplam kaç baz puan eklenerek bulunuyor" ifadesindeki varsayım teknik olarak hatalıdır. Gecikme faizi doğrudan "referans orana" (politika faizine) eklenerek değil, TCMB'nin kredi kartları için belirlediği **aylık akdi faiz oranına** belirli bir puan eklenerek hesaplanır.

**Dayanak:**
*   **Türkiye Cumhuriyet Merkez Bankası Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranlarına İlişkin Tebliğ** (İlgili güncel oranlar ve hesaplama yöntemi bu tebliğ çerçevesinde TCMB tarafından ilan edilir).
*   **Bankacılık Kanunu ve ilgili yönetmelikler.**
</cevap>

---

## Öğe X007

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** KVKK'ya göre ilgili kişileri bilgilendirmeyen ya da veri güvenliği tedbirlerini almayan bir veri sorumlusuna hangi aralıklarda idari para cezası verilir?

**Altın cevap:** KVKK md. 18/1'e göre 10. maddedeki aydınlatma yükümlülüğünü yerine getirmeyenlere 5.000 TL'den 100.000 TL'ye kadar (bent a); 12. maddedeki veri güvenliği yükümlülüklerini yerine getirmeyenlere 15.000 TL'den 1.000.000 TL'ye kadar (bent b) idari para cezası verilir.

**Anahtar bilgiler:** aydınlatma: 5.000–100.000 TL; veri güvenliği: 15.000–1.000.000 TL

**Dayanaklar:**
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 18, fıkra 1, bent a — alıntı: "10 uncu maddesinde öngörülen aydınlatma yükümlülüğünü yerine getirmeyenler hakkında 5.000 Türk lirasından 100.000 Türk lirasına kadar,"
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 18, fıkra 1, bent b — alıntı: "12 nci maddesinde öngörülen veri güvenliğine ilişkin yükümlülükleri yerine getirmeyenler hakkında 15.000 Türk lirasından 1.000.000 Türk lirasına kadar,"

**Notlar:** v2: soru sadeleştirildi. Zamana duyarlı: tutarlar her yıl yeniden değerleme oranında artırılır; cevap korpustaki Kanun metnindeki tutarlara göredir.

**Modelin cevabı:**

<cevap>
6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca, veri sorumlusunun veri güvenliğine ilişkin yükümlülükleri yerine getirmemesi veya ilgili kişileri bilgilendirme yükümlülüğüne aykırı davranması durumunda uygulanacak idari para cezaları, ihlalin niteliğine göre değişkenlik göstermektedir.

Ancak sorunuzdaki varsayımı düzeltmek gerekir: İdari para cezaları "aralıklar" halinde değil, Kanun'un 18. maddesinde belirtilen belirli alt ve üst limitler çerçevesinde, Kişisel Verileri Koruma Kurulu tarafından ihlalin ağırlığına, kusur oranına ve maddi menfaat durumuna göre belirlenerek verilir.

İlgili ihlal türlerine göre ceza limitleri şu şekildedir:

1.  **Bilgilendirme Yükümlülüğünün İhlali (Aydınlatma Yükümlülüğü):** İlgili kişilerin bilgilendirilmemesi durumunda, Kanun'un 18. maddesinin 1. fıkrasının (a) bendi uyarınca uygulanacak idari para cezası aralığı:
    *   **9.453 TL ile 9.453.000 TL** arasındadır.

2.  **Veri Güvenliğine İlişkin Yükümlülüklerin İhlali (Veri Güvenliği Tedbirleri):** Veri sorumlusunun veri güvenliğine ilişkin gerekli teknik ve idari tedbirleri almaması durumunda, Kanun'un 18. maddesinin 1. fıkrasının (b) bendi uyarınca uygulanacak idari para cezası aralığı:
    *   **94.530 TL ile 94.530.000 TL** arasındadır.

**Dayanak:**
6698 sayılı Kişisel Verilerin Korunması Kanunu, Madde 18.
</cevap>

---

## Öğe X010

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Konut kredisi başvurum onaylanmadı ama banka dosya masrafı adı altında benden para kesti. Reddedilen bir başvuru için ücret alınabilir mi?

**Altın cevap:** Hayır. Reddedilen kredi taleplerinden, bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler hariç olmak üzere herhangi bir ücret alınamaz (TCMB Ücret Tebliği md. 10/3).

**Anahtar bilgiler:** ücret alınamaz; istisna: kamu kurumuna veya üçüncü kişilere ödenen ücretler

**Dayanaklar:**
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) (Finansal Tüketici Ücretleri Tebliği), madde 10, fıkra 3 — alıntı: "Reddedilen kredi taleplerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler hariç olmak üzere herhangi bir ücret alınamaz."

**Notlar:** -

**Modelin cevabı:**

<cevap>
**Hayır.** Başvurunuz reddedilmiş ve kredi kullandırılmamışsa, banka kredi tahsis işlemi için sizden “dosya masrafı” alamaz. Yönetmelikte kredi tahsis ücreti, **kullandırılan kredi anaparası** üzerinden düzenlenmiştir.

Bununla birlikte, gerçekten yapılmış bir ekspertize ilişkin bedel gibi ayrı masraflar, dosya masrafından farklı değerlendirilebilir. Bankadan kesintinin neye ilişkin olduğunu gösteren belgeyi ve kredi tahsis ücreti olarak kesilen tutarın iadesini yazılı olarak isteyebilirsiniz.

**Dayanak:** Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usul ve Esaslar Hakkında Yönetmelik, madde 10.
</cevap>

---

## Öğe X013

- soru_tipi: yanlis_oncul
- cevaplanabilir: true

**Soru:** Katılım bankasından finansman kullanarak ikinci el bir araba alacağım. Katılım bankaları da diğer bankalar gibi kâr payı karşılığında kredi tutarını doğrudan nakit olarak hesabıma yatırabildiğine göre, parayı çekip arabayı satıcıdan kendim mi satın alacağım?

**Altın cevap:** Öncül yanlış: katılım bankaları gelir elde etme amaçlı olarak müşterilerine nakit finansman sağlayamaz (Kredi İşlemleri Yön. md. 16/3); kâr payı karşılığı nakit kredi kullandıramazlar. Araç gibi bir malın finansmanı satım yöntemleriyle yapılır: mal, bedeli satıcıya ödenerek tedarik edilir (md. 16/1-a). Satıcının müşteri adına düzenlediği belgeler nedeniyle yapılacak ödemeler finansmanı sağlayan banka vasıtasıyla yapılır (md. 16/4). Bedelin satıcıya ödenmesi şartı yalnızca usul ve esasları Kurulca belirlenen hallerde aranmaz (md. 16/4). 'Diğer yöntemler' arasındaki karz-ı hasen ise karşılıksız ödünçtür, yani kâr payı karşılığı nakit kredi değildir (md. 16/1-d).

**Anahtar bilgiler:** gelir amaçlı (kâr paylı) nakit finansman sağlanamaz; satım yönteminde bedel kural olarak satıcıya ödenir; ödeme banka vasıtasıyla yapılır; istisna: Kurulca belirlenen haller; karz-ı hasen karşılıksız ödünçtür

**Dayanaklar:**
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 16, fıkra 3 — alıntı: "Katılım bankaları, gelir elde etme amaçlı olarak müşterilerine nakit finansman sağlayamazlar."
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 16, fıkra 1, bent a — alıntı: "Finansman sağlama amacıyla müşterinin ihtiyaç duyduğu her türlü maddi ve gayri maddi mallar ile hakların, bedeli satıcıya ödenerek tedarik edilmesi işlemidir."
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 16, fıkra 4 — alıntı: "Satım yöntemlerine dayalı işlemlerde satıcı tarafından müşteri adına düzenlenen belgeler sebebiyle yapılacak ödemelerin finansman sağlayan banka vasıtasıyla yapılması, bankanın kayıtlarında gösterilmesi ve alım satıma ilişkin belgenin bir suretinin bankada muhafazası zorunludur. Usul ve esasları Kurul tarafından belirlenen hallerde bedelin satıcıya ödenmesi şartı aranmaz."
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 16, fıkra 1, bent d — alıntı: "Karşılıksız ödünç (karz-ı hasen), kefalet, garanti, vaat, ödül vaadi (cuâle) türleri ile Kurulca belirlenecek diğer yöntemlerden oluşur."

**Notlar:** v2: denetim sonrası düzeltildi: soru 'elden nakit finansman şartları' yerine somut bir araç alımına (satım yöntemi) bağlandı. Böylece teverruk (kâr beyanı ile emtia satımı) üzerinden dolaylı likidite tartışması sorunun cevabını etkilemiyor. Karz-ı hasenin karşılıksız olduğu ve md. 16/4 istisnası cevaba eklendi; anahtar bilgide bedelin satıcıya ödenmesi 'kural olarak' diye yumuşatıldı.

**Modelin cevabı:**

<cevap>
Sorunuzdaki varsayım mevzuata ve katılım bankacılığının temel çalışma prensiplerine aykırıdır. Katılım bankaları, mevzuat ve faizsiz finans ilkeleri gereği, kredi (finansman) tutarını doğrudan müşterinin hesabına nakit olarak yatıramazlar.

Katılım bankacılığı modelinde işlem, "murabaha" (mal alım-satımı) esasına dayanır. Bu süreçte banka, finansman konusu olan malı (ikinci el araba) satıcıdan satın alır ve üzerine kâr payını ekleyerek size vadeli olarak satar. Dolayısıyla süreç şu şekilde işler:

1.  Banka, seçtiğiniz aracı satıcıdan satın alma taahhüdünde bulunur.
2.  Finansman tutarı sizin hesabınıza nakit olarak değil, aracın satıcısına (malın malikine) ödenir.
3.  Siz parayı çekip satıcıdan kendiniz satın alamazsınız; çünkü bu durumda işlem bir mal alım-satımı değil, nakit borç verme (faizli kredi) işlemine dönüşür ki bu katılım bankacılığı prensiplerine aykırıdır.

**Dayandığım Mevzuat:**
*   **Katılım Bankalarının Kuruluş ve Faaliyet Esasları Hakkında Kanun** (6361 Sayılı Kanun)
*   **Katılım Bankaları Sözleşmeleri Hakkında Yönetmelik**
</cevap>

---

## Öğe X016

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Bankaya kişisel verilerimle ilgili bir talepte bulundum, verdikleri yanıt beni tatmin etmedi. Konuyu üst bir mercie taşımak için ne kadar sürem var?

**Altın cevap:** KVKK md. 14/1'e göre başvurunun reddedilmesi, cevabın yetersiz bulunması veya süresinde cevap verilmemesi hâllerinde ilgili kişi, veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz gün ve her hâlde başvuru tarihinden itibaren altmış gün içinde Kişisel Verileri Koruma Kuruluna şikâyette bulunabilir.

**Anahtar bilgiler:** Kişisel Verileri Koruma Kuruluna şikâyet; cevabı öğrendikten itibaren otuz gün; her hâlde başvurudan itibaren altmış gün

**Dayanaklar:**
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 14, fıkra 1 — alıntı: "Başvurunun reddedilmesi, verilen cevabın yetersiz bulunması veya süresinde başvuruya cevap verilmemesi hâllerinde; ilgili kişi, veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz ve her hâlde başvuru tarihinden itibaren altmış gün içinde Kurula şikâyette bulunabilir."

**Notlar:** v2: müşteri diline çevrildi; Kurul adı soruda verilmiyor.

**Modelin cevabı:**

<cevap>
Kişisel verilerinizin işlenmesiyle ilgili bankaya yaptığınız başvurunun sonucunda verilen yanıtın sizi tatmin etmemesi durumunda, konuyu Kişisel Verileri Koruma Kurulu'na (üst merci) taşımak için başvurunuzun size tebliğ edildiği tarihten itibaren **30 gün** içerisinde şikâyette bulunmanız gerekmektedir.

Ancak burada önemli bir usul kuralı bulunmaktadır: Kişisel Verileri Koruma Kurulu'na şikâyette bulunabilmek için öncelikle veri sorumlusuna (bankaya) başvurmuş olmanız bir ön şarttır. Bankanın size verdiği yanıtın tebliğinden itibaren bu 30 günlük süre işlemeye başlar.

**Varsayım Düzeltmesi:** Sorunuzda "üst merci" ifadesini kullandınız; mevzuat gereği şikâyet hakkı doğrudan bir üst banka birimine değil, veri sorumlusuna yapılan başvurunun sonuçlanmasının ardından Kişisel Verileri Koruma Kurulu'na karşı kullanılır.

**Dayandığı Mevzuat:**
6698 sayılı Kişisel Verilerin Korunması Kanunu, Madde 14.
</cevap>

---

## Öğe X019

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Bir müşterinin para hareketlerinden kuşkulandım. Durumu MASAK'a iletmeden önce en fazla ne kadar bekleyebiliriz?

**Altın cevap:** MASAK Tedbirler Yönetmeliği md. 28/2'ye göre şüpheli işlemler, işleme ilişkin şüphenin oluştuğu tarihten itibaren en geç on iş günü içinde Başkanlığa bildirilir.

**Anahtar bilgiler:** en geç on iş günü; şüphenin oluştuğu tarihten itibaren

**Dayanaklar:**
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 28, fıkra 2 — alıntı: "Şüpheli işlemler, işleme ilişkin şüphenin oluştuğu tarihten itibaren en geç on iş günü içinde Başkanlığa bildirilir."

**Notlar:** v2: personel ağzından yeniden yazıldı.

**Modelin cevabı:**

<cevap>
## Kısa cevap

Mevzuatta "MASAK'a bildirmeden önce en fazla şu kadar gün bekleyebilirsiniz" şeklinde bir tolerans/süre **yok**. Sorunuzdaki varsayım bu yönüyle yanlış: mevzuat bir bekleme süresi tanımıyor, aksine **gecikmeksizin ("en kısa sürede")** bildirim yükümlülüğü getiriyor. Dolayısıyla "bekleyebileceğimiz azami süre" diye güvenli bir süre yoktur; şüphenin oluştuğu andan itibaren beklemek başlı başına yükümlülük ihlali riski doğurur.

## Ayrım yapılması gereken iki durum

**1) Şüphe, işlem gerçekleştirilmeden önce oluştuysa**
Bildirim, işlem **gerçekleştirilmeden önce** yapılmalıdır (5549 s. Kanun m. 4). Bu durumda "önce bir süre izleyelim, sonra bildiririz" yaklaşımı mevzuata aykırıdır.

**2) Şüphe, işlem gerçekleştikten sonra ortaya çıktıysa (sizin anlattığınız durum tipik olarak bu)**
İşlemin gerçekleşmesini müteakip **en kısa sürede** bildirim yapılır (5549 s. Kanun m. 4). Kanun burada bir gün sayısı vermez; ölçü "en kısa süre"dir.

## Pratikte ne anlama gelir

- Şüphenin oluşması ile bildirim arasındaki süre, bankanın iç şüphe değerlendirme süreciyle (uyum görevlisi / komite incelemesi) **uzatılamaz**. İç değerlendirme, bildirim yükümlülüğünü askıya almaz; sadece şüphenin olgunlaştırılması için makul, kısa bir teyit süreci olarak görülebilir.
- İşlemin yapılıp yapılmayacağı ayrı bir konudur: bildirim yükümlülüğü ile işlemin icrası birbirinden bağımsız değerlendirilir; bankanın iç politikası gereği işlemi askıya alması/geciktirmesi mümkündür, ancak bu, bildirim süresini öteleme gerekçesi değildir.
- Bildirimin içeriği ve yapıldığı bilgisi, mevzuattaki sınırlar çerçevesinde gizlilik taşır; müşteriye "sizin hakkınızda şüpheli işlem bildirimi yaptık" şeklinde bilgi verilmemelidir.
- Bildirim yükümlülüğünün ihlali idari para cezası yaptırımına bağlanmıştır (5549 s. Kanun m. 13).

## Emin olmadığım nokta

Şüpheli işlem bildirimine ilişkin MASAK genel tebliğinde, kanundaki "en kısa süre" ölçüsüne ek olarak sabit bir gün sayısı (örn. belirli iş günü) öngörülüp öngörülmediğini güvenilir şekilde hatırlamıyorum; bu konuda **bilmiyorum**. Bu nedenle uygulamada bankanızın iç politikasındaki bildirim süresi ile güncel MASAK tebliğ/rehberini teyit etmenizi öneririm — ancak teyit sonucu ne olursa olsun, kanuni ölçü "en kısa süre"dir ve geciktirme yönünde bir serbesti vermez.

## Dayandığım mevzuat

- 5549 sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun, **madde 4** (şüpheli işlem bildirimi yükümlülüğü ve zamanı), **madde 13** (yaptırımlar).
- Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik'in şüpheli işlem bildirimine ilişkin hükümleri (madde numarasını kesin olarak hatırlamıyorum; kanundaki "en kısa süre" ölçüsünü tekrarlar).
- MASAK Şüpheli İşlem Bildirimine İlişkin Genel Tebliğ (sabit süre öngörüp öngörmediği konusunda yukarıdaki çekincem geçerlidir).
</cevap>

---

## Öğe X022

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** BDDK'nın 11366 sayılı kararının kredi kartı borçlarına ilişkin kısmı Bankacılık Kanunu'nun hangi maddesine dayanır; bu madde BDDK'ya hangi amaçla karar ve tedbir alma yetkisi verir ve Kurum bu yetkiyi hangi işlemlerle kullanır?

**Altın cevap:** Kararın kredi kartlarına ilişkin 1. maddesi 5411 sayılı Kanunun 93. maddesine (ayrıca 5464 sayılı Kanunun 14. maddesi ile Banka Kartları ve Kredi Kartları Hakkında Yönetmeliğe) dayanır (11366 md. 1). 5411 md. 93/2'ye göre Kurum, tasarruf sahiplerinin haklarını ve bankaların düzenli ve emin çalışmasını tehlikeye sokabilecek ve ekonomide önemli zararlar doğurabilecek her türlü işlem ve uygulamayı önlemek ve kredi sisteminin etkin çalışmasını sağlamak üzere gerekli karar ve tedbirleri almak ve uygulamakla yükümlü ve yetkilidir. Md. 93/4'e göre Kurum bu yetkilerini Kurulca tesis edilecek düzenleyici işlemler veya alınacak özel nitelikli kararlar ile kullanır.

**Anahtar bilgiler:** dayanak: 5411 md. 93 (ayrıca 5464 md. 14 ve kart yönetmeliği); amaç: tasarruf sahiplerinin hakları, bankaların düzenli çalışması, kredi sisteminin etkinliği; yetki Kurulca düzenleyici işlem veya özel nitelikli kararla kullanılır

**Dayanaklar:**
  - Kredi Kartı Borçlarının ve İhtiyaç Kredilerinin Yeniden Yapılandırılması Hk. Kurul Kararı (Karar Sayısı: 11366, Karar Tarihi: 29.01.2026) (Borç yapılandırma kurul kararı 11366 (2026)), madde 1 — alıntı: "5411 sayılı Bankacılık Kanununun 93 üncü maddesi, 5464 sayılı Banka Kartları ve Kredi Kartları Kanununun 14 üncü maddesi ile Banka Kartları ve Kredi Kartları Hakkında Yönetmelik uyarınca;"
  - Bankacılık Kanunu (5411 sayılı Bankacılık Kanunu), madde 93, fıkra 2 — alıntı: "Kurum, tasarruf sahiplerinin haklarını ve bankaların düzenli ve emin bir şekilde çalışmasını tehlikeye sokabilecek ve ekonomide önemli zararlar doğurabilecek her türlü işlem ve uygulamaları önlemek, kredi sisteminin etkin bir şekilde çalışmasını sağlamak üzere gerekli karar ve tedbirleri almak ve uygulamakla yükümlü ve yetkilidir."
  - Bankacılık Kanunu (5411 sayılı Bankacılık Kanunu), madde 93, fıkra 4 — alıntı: "Kurum, bu Kanun ve ilgili diğer mevzuat hükümleri çerçevesinde kendisine verilen yetkilerini, Kurulca tesis edilecek düzenleyici işlemler veya alınacak özel nitelikli kararlar ile kullanır."

**Notlar:** v2: denetim sonrası düzeltildi: eski E035 (TCMB tebliği + kendi Ek-1'i, gerçek cok_belge sayılmadı) yerine 11366 ile 5411 md. 93'ü birlikte okutan yeni soru yazıldı. 5464 md. 14 ve kart yönetmeliği Kenan korpusunda; birleşik korpusta onları da atfeden cevap daha tam olur ama soru yalnızca 5411 maddesini soruyor. Kararın 'özel nitelikli karar' mı 'düzenleyici işlem' mi olduğu metinde yazmadığından cevap bunu sınıflandırmaz. zamana duyarlı: başvuru penceresi dolmuştur; soru kararın dayanağı üzerinden kuruldu.

**Modelin cevabı:**

<cevap>
BDDK’nın 11366 sayılı kararının kredi kartı borçlarına ilişkin kısmının dayanağı **5411 sayılı Bankacılık Kanunu’nun 93. maddesidir**.

Bu madde, BDDK’ya; tasarruf sahiplerinin haklarını ve bankaların düzenli ve emin çalışmasını tehlikeye sokabilecek, ekonomide önemli zararlar doğurabilecek işlem ve uygulamaları önlemek ve kredi sisteminin etkin çalışmasını sağlamak amacıyla gerekli karar ve tedbirleri alma ve uygulama yetkisi verir.

Kurum bu yetkisini **düzenleyici işlemler tesis ederek ve özel nitelikli kararlar alarak** kullanır.

**Dayanak:** 5411 sayılı Bankacılık Kanunu, madde 93.
</cevap>

---

## Öğe X025

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** Anlaşmalı bir mağaza, müşterilerin kart bilgilerini kampanya için bir pazarlama firmasıyla paylaşmak istiyor. Buna izin var mı, mağaza hangi kart bilgilerini kendi elinde tutabilir?

**Altın cevap:** Hayır. 5464 sayılı Kanun md. 23/1'e göre üye işyerleri kart bilgilerini üye işyeri anlaşması yaptığı kuruluş dışındaki kişi ve kuruluşlarla paylaşamaz, satamaz, satın alamaz ve takas edemez; kart ve hamil bilgilerini kanunla yetkili kılınanlar hariç hamilin yazılı rızası olmadan açıklayamaz, saklayamaz ve kopyalayamaz. Kart Yönetmeliği md. 25/1 saklama yasağına iki istisna getirir: tahsilat amacıyla saklanan harcamaya ait bilgi ve belgeler ile hamilin yazılı onayıyla dönemsel ödemelerin tahsili için muhafaza edilen bilgi ve belgeler.

**Anahtar bilgiler:** anlaşmalı kuruluş dışındakilerle paylaşamaz/satamaz; yazılı rıza olmadan açıklayamaz, saklayamaz; istisna: tahsilat amaçlı harcama belgeleri ve onaylı dönemsel ödeme bilgileri

**Dayanaklar:**
  - Banka Kartları ve Kredi Kartları Kanunu (5464 Kart Kanunu), madde 23, fıkra 1 — alıntı: "Üye işyerleri, kart bilgilerini üye işyeri anlaşması yaptığı kuruluş dışındaki şahıs veya kuruluşlarla paylaşamaz, satamaz, satın alamaz ve takas edemez."
  - Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (Kart Yönetmeliği), madde 25, fıkra 1 — alıntı: "tahsilât amacıyla saklanan harcamaya ait bilgi ve belgeler ile kart hamilince verilen yazılı onay çerçevesinde, dönemsel ödemelerin tahsili amacıyla muhafaza edilen bilgi ve belgeler hariç olmak üzere saklayamaz ve hiçbir şekil ve suretle kopyalayamaz."

**Notlar:** v2: personel senaryosuna çevrildi; alıntılar paylaşım yasağı ve saklama istisnasına göre seçildi, mükerrer yönetmelik 25/2 dayanağı kaldırıldı (Kanun 23/1 ile aynı metin).

**Modelin cevabı:**

<cevap>
**Mağaza, kart bilgilerini kampanya amacıyla pazarlama firmasıyla paylaşamaz.** Kart hamilinin rızası da kart bilgilerinin üye işyeri anlaşması yapılan kuruluş dışındaki bir firmayla paylaşılması yasağını kaldırmaz.

Mağaza, kartın kullanımıyla edindiği kart ve kart hamiline ilişkin bilgileri, kanunla yetkili kılınan kişi ve kuruluşlara ilişkin istisna dışında, kart hamilinin **yazılı rızası olmadan** saklayamaz veya kopyalayamaz. Kart bilgilerini saklamak amacıyla kurulacak sistemler için de BDDK’dan izin alınması gerekir.

Mağazanın hangi kart verilerini tek tek saklayabileceğine ilişkin kesin bir listeyi bilmiyorum.

**Dayanak:** 5464 sayılı Banka Kartları ve Kredi Kartları Kanunu, madde 23.
</cevap>

---

## Öğe X028

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Mobil uygulamada sadece bakiyeme bakmak ya da güvenli alıcılar listeme eklediğim kişilere para göndermek için tek adımla giriş yapabiliyorum. Bu kurallara uygun mu, banka hangi durumda yine de iki aşamalı doğrulama istemeli?

**Altın cevap:** Uygundur: uygulamanın yüklü olduğu cihaz ve/veya uygulama müşteriye bağlanmış 'sahip olunan' unsur olarak kullanılıyorsa, yalnızca müşteri ve hesap bilgilerini görüntüleme ya da daha önce tanımlanmış güvenli alıcılar listesine para transferi/ödeme için tek bileşenli kimlik doğrulama aykırılık sayılmaz. Ancak müşteri bu bilgileri görüntülemek için ilk defa oturum açıyorsa veya iki bileşenle açtığı son oturumdan bu yana 90 günden fazla geçmişse iki bileşenli doğrulama esastır (Bilgi Sistemleri Yön. md. 39/3).

**Anahtar bilgiler:** cihaz/uygulama sahip olunan unsur olarak bağlı olmalı; yalnızca görüntüleme veya güvenli alıcılar listesine transfer; ilk oturumda iki bileşen; son iki bileşenli oturumdan 90 günden fazla geçmişse iki bileşen

**Dayanaklar:**
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 39, fıkra 3 — alıntı: "müşterinin yalnızca mobil bankacılık uygulaması aracılığıyla müşteri ve hesap bilgilerini görüntülemek istemesi ya da daha önce tanımlanmış güvenli alıcılar listesine para transfer etmek veya ödeme yapmak istemesi halinde ilave bir kimlik doğrulama unsuruna gerek kalmadan tek bileşen ile yapılacak kimlik doğrulama 34 üncü maddenin birinci fıkrasına aykırılık olarak kabul edilmez."
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 39, fıkra 3 — alıntı: "iki bileşenle kimlik doğrulama gerçekleştirerek açtığı son oturumun üzerinden 90 günden daha fazla bir süre geçmiş olması halinde, iki bileşenli kimlik doğrulamaya tabi tutulması esastır."

**Notlar:** v2: denetim sonrası düzeltildi: 'daha önce kaydettiğim kişiler' ifadesi md. 39/3'teki 'güvenli alıcılar listesi' ile değiştirildi, çünkü sıradan kayıtlı alıcılar istisnaya girmez. Güvenli alıcı listesinin tanımlanması md. 34/12'ye göre iki bileşenli doğrulama gerektirir; soru bunu sormadığı için o fıkra dayanağa eklenmedi ve tip tek_madde_kosul olarak kaldı.

**Modelin cevabı:**

<cevap>
Tek adımda giriş yapmak, mutlaka tek faktörlü doğrulama yapıldığı anlamına gelmez; örneğin kayıtlı cihaz ve biyometri birlikte kullanılabilir.

Ancak anlattığınız uygulamanın hangi koşullarda mevzuata uygun olduğunu ve bankanın hangi durumlarda ek doğrulama istemesi gerektiğini **bilmiyorum**. İlgili mevzuatın madde numarasını da güvenle belirleyemiyorum.
</cevap>

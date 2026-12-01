# Paket 2, parça 05 (10 öğe)

---

## Öğe X122

- soru_tipi: cevapsiz
- cevaplanabilir: false

**Soru:** İhtiyaç kredimi vadesinden önce tamamen kapatmak istiyorum. Banka erken kapama için kalan borcun en fazla yüzde kaçı kadar tazminat isteyebilir?

**Altın cevap:** Korpusta bu sorunun cevabı bulunmamaktadır.

**Anahtar bilgiler:** -

**Dayanaklar:**
  - (yok: soru cevapsız)

**Notlar:** v2: müşteri diline çevrildi. Neden cevapsız: tüketici (ihtiyaç) kredilerinde erken ödeme indirimi/tazminatı 6502 sayılı Tüketicinin Korunması Hakkında Kanun ve Tüketici Kredisi Sözleşmeleri Yönetmeliği'nde düzenlenir; ikisi de korpusta yok. Yakın tuzaklar: TCMB Ücret Tebliği md. 10/4 (yalnızca sabit faizli konut finansmanı; erken ödeme tazminatı faiz indirimi tutarını aşamaz) ve md. 10/1 (tahsis ücreti binde beş). Eren E044 (konut kredisi) ile benzer ama farklı kredi türü.

**Modelin cevabı:**

<cevap>
Tüketici kredisi (ihtiyaç kredisi) kapsamında, kredinin vadesinden önce tamamen kapatılması durumunda bankanın talep edebileceği erken ödeme tazminatı (erken ödeme ücreti) şu şekildedir:

Kredinin kalan anapara borcu üzerinden;
*   Kalan vadenin **1 yıldan az** olması durumunda, kalan anapara borcunun **%1'ini**,
*   Kalan vadenin **1 yıl veya daha fazla** olması durumunda, kalan anapara borcunun **%2'sini** geçemez.

**Dayanak:**
6502 sayılı Tüketicinin Korunması Hakkında Kanun, Madde 27 ve Tüketici Kredisi Sözleşmeleri Yönetmeliği, Madde 14.
</cevap>

---

## Öğe X125

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Başvuru formunda dinimi ve sağlık durumumu soruyorlar. Bunlar kanunda daha sıkı korunan hassas bilgilerden mi sayılıyor, bu gruba başka neler giriyor?

**Altın cevap:** Evet. KVKK md. 6/1'e göre din ve sağlık verileri özel nitelikli kişisel veridir. Bu gruba ayrıca ırk, etnik köken, siyasi düşünce, felsefi inanç, mezhep veya diğer inançlar, kılık ve kıyafet, dernek, vakıf ya da sendika üyeliği, cinsel hayat, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili veriler ile biyometrik ve genetik veriler girer.

**Anahtar bilgiler:** din ve sağlık özel nitelikli veridir; biyometrik ve genetik veriler; ceza mahkûmiyeti ve güvenlik tedbirleri

**Dayanaklar:**
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 6, fıkra 1 — alıntı: "Kişilerin ırkı, etnik kökeni, siyasi düşüncesi, felsefi inancı, dini, mezhebi veya diğer inançları, kılık ve kıyafeti, dernek, vakıf ya da sendika üyeliği, sağlığı, cinsel hayatı, ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili verileri ile biyometrik ve genetik verileri özel nitelikli kişisel veridir."

**Notlar:** v2: 'özel nitelikli' terimi kullanılmadan müşteri senaryosuna çevrildi.

**Modelin cevabı:**

<cevap>
## Kısa cevap

Evet — hem **din** hem de **sağlık durumu** KVKK'da "**özel nitelikli kişisel veri**" sayılır (6698 s. Kanun m.6/1). Ancak ikisi **aynı rejime tabi değil**: Kanun, özel nitelikli veriler içinde bir alt grup ayırıp **sağlık ve cinsel hayata ilişkin verilere daha da dar bir işleme rejimi** getirmiştir (m.6/3). Yani "hassas bilgi" kategorisi doğru bir sezgi; düzeltilmesi gereken nokta, bu kategorinin içinde de kademeli bir koruma olduğu.

## 1) "Özel nitelikli" sayılan veriler — kanunun tam listesi

KVKK m.6/1'e göre özel nitelikli kişisel veriler:

- ırk, etnik köken
- **siyasi düşünce**, felsefi inanç
- **din, mezhep veya diğer inançlar**
- kılık ve kıyafet
- dernek, vakıf ya da sendika üyeliği
- **sağlık**
- cinsel hayat
- ceza mahkûmiyeti ve güvenlik tedbirleriyle ilgili veriler
- biyometrik ve genetik veriler

(Burada dikkat: "kılık ve kıyafet" ve "ceza mahkûmiyeti" de listede; yani bunlar da "hassas" kategoride.)

## 2) İki veri arasındaki fark

- **Din/düşünce/inanç vb. (sağlık ve cinsel hayat dışındakiler):** Kural olarak **açık rıza** ile ya da **kanunlarda öngörülen bir hal** varsa açık rıza aranmaksızın işlenebilir (m.6/2).
- **Sağlık ve cinsel hayat verileri:** Açık rızadan bağımsız olarak ancak **kamu sağlığının korunması, koruyucu hekimlik, tıbbi teşhis, tedavi ve bakım, sağlık hizmetleri ile finansmanının planlanması/yönetimi** amaçlarıyla ve **sır saklama yükümlülüğü altındaki kişiler veya yetkili kurum/kuruluşlar** tarafından işlenebilir (m.6/3). Bu, "rıza verdiyse her amaçla işlenebilir" anlamına gelmez.

**Bankacılık açısından pratik sonuç:** Banka bir sağlık hizmeti sunucusu değildir; m.6/3'teki amaçlar bankanın kendi kredi/başvuru süreci için gerçekleşmez. Dolayısıyla bir kredi/başvuru formunda sağlık verisinin istenmesinin m.6/3'e dayandırılması mümkün değildir. (Bankanın sigorta acentesi olarak hayat sigortası aracılığı yaptığı senaryo ayrı bir tartışmadır; orada da veri, ilgili sigorta süreciyle sınırlı olmak üzere ve aydınlatma + açık rıza üzerinden ele alınır.)

## 3) Başvuru formunda bu soruların sorulması

- **Veri minimizasyonu / ölçülülük (m.4/2):** Veriler "işlendikleri amaç için gerekli" ve "ilgili mevzuatla öngörülen" olmalıdır. Din bilgisi bir banka başvurusunda hangi amaca hizmet ediyor? Mevzuatta bunu zorunlu kılan bir hüküm **bilmiyorum**; bu nedenle böyle bir sorunun hukuki dayanağını göremiyorum.
- **Açık rıza (m.3/1-a, m.6):** Belirli konuya ilişkin, bilgilendirmeye dayanan ve **özgür iradeyle** açıklanan rıza gerekir. Başvurunun/başvurunun kabulünün şartı gibi sunulan bir "rıza" özgür irade unsurunu tartışmalı hale getirir.
- **Aydınlatma yükümlülüğü (m.10):** Formda hangi verinin hangi amaçla, hangi hukuki sebeple ve kime aktarılacağı belirtilmelidir.
- **Veri sorumluları sicili (m.16):** Banka VERBİS'e kayıtlı veri sorumlusudur.
- Banka tarafında ayrıca **5411 s. Kanun m.73 (müşteri sırrı / sır saklama yükümlülüğü)** devreye girer; KVKK'ya uygunluk bu yükümlülüğü ortadan kaldırmaz, ikisi birikimli olarak uygulanır.

## 4) Yaptırım tarafı

- KVKK m.18 uyarınca idari para cezası (tutarlar her yıl güncellenir; bu yüzden rakam vermiyorum).
- Ayrıca TCK m.135–138 (kişisel verilerin hukuka aykırı kaydedilmesi, verme/ele geçirme, yok etmeme) gündeme gelebilir.
- Kurul'un özel nitelikli veriler için alınması gereken **yeterli önlemlere** ilişkin kararı da uygulamada referans alınır (kararın tarih/sayısını tam hatırlamıyorum, bu nedenle numara vermiyorum).

## Bilmiyorum dediğim noktalar

- Kredi/başvuru formunda **din** veya **sağlık** bilgisi istenmesini **zorunlu kılan** bir bankacılık mevzuatı hükmü bilmiyorum.
- İlgili BDDK yönetmeliklerinde (bilgi sistemleri, kredi işlemleri) bu konuya özgü, madde numarasını güvenle söyleyebileceğim bir hüküm bilmiyorum.

**Dayandığım mevzuat:** 6698 sayılı Kişisel Verilerin Korunması Kanunu — m.3/1-a (açık rıza tanımı), m.4 (genel ilkeler), m.5 (işleme şartları), **m.6 (özel nitelikli veriler; 6/1 liste, 6/2, 6/3 sağlık ve cinsel hayat)**, m.10 (aydınlatma), m.16 (VERBİS), m.18 (idari para cezaları); 5411 sayılı Bankacılık Kanunu — m.73 (sır saklama/müşteri sırrı); 5237 sayılı TCK — m.135–138.
</cevap>

---

## Öğe X128

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** Yeni mevduat hesabı açarken müşteriye mevduat sigortasıyla ilgili ne beyan etmemiz gerekiyor ve sigortaya tabi tutarı kim belirliyor?

**Altın cevap:** Hesap açılışında banka yetkililerince imzalanarak düzenlenen hesap cüzdanında, 5411 md. 63 kapsamında sigortalanan tutar beyan ve taahhüt edilir ve bu husus cüzdanda aynen yer alır (Mevduat Yön. md. 4/4-b ve 4/5). Sigortaya tabi mevduat ve katılım fonlarının kapsamı ve tutarı, Hazine ve Maliye Bakanlığı, Merkez Bankası ve Kurulun olumlu görüşü alınarak Fon Kurulu tarafından belirlenir (5411 md. 63/3).

**Anahtar bilgiler:** hesap cüzdanında sigortalanan tutar beyan edilir; tutarı Fon Kurulu belirler; HMB, TCMB ve BDDK Kurulu olumlu görüşü

**Dayanaklar:**
  - Mevduat ve Katılım Fonunun Kabulüne, Çekilmesine ve Zamanaşımına Uğrayan Mevduat, Katılım Fonu, Emanet ve Alacaklara İlişkin Usul ve Esaslar Hakkında Yönetmelik (Mevduat Yönetmeliği), madde 4, fıkra 4, bent b — alıntı: "Kanunun 63 üncü maddesi kapsamında sigortalanan tutarını,"
  - Mevduat ve Katılım Fonunun Kabulüne, Çekilmesine ve Zamanaşımına Uğrayan Mevduat, Katılım Fonu, Emanet ve Alacaklara İlişkin Usul ve Esaslar Hakkında Yönetmelik (Mevduat Yönetmeliği), madde 4, fıkra 5 — alıntı: "dördüncü fıkrada yer alan hükümlere aynen yer verilmesi zorunludur."
  - Bankacılık Kanunu (5411 sayılı Bankacılık Kanunu), madde 63, fıkra 3 — alıntı: "Sigortaya tabi olacak mevduat ve katılım fonlarının kapsamı ve tutarı, Hazine ve Maliye Bakanlığı, Merkez Bankası ve Kurulun olumlu görüşü alınmak suretiyle Fon Kurulu tarafından belirlenir."

**Notlar:** Somut sigorta tutarı korpusta yok; tutarı soran cevapsız soru ile eşleşik. v2: denetim sonrası düzeltildi: cevapta kullanılan Mevduat Yön. md. 4/5 dayanaklara eklendi.

**Modelin cevabı:**

<cevap>
Yeni bir mevduat hesabı açılırken müşteriye mevduat sigortası (TMSF güvencesi) ile ilgili bir beyan verme zorunluluğu mevzuatta açıkça tanımlanmış bir "beyan yükümlülüğü" olarak yer almamaktadır. Ancak, bankaların müşteriye mevduatın güvence kapsamında olduğu veya olmadığı konusunda yanıltıcı bilgi vermemesi, dürüstlük ve şeffaflık ilkeleri gereğidir.

Sorunuzdaki varsayımları ve teknik detayları şu şekilde düzeltmek gerekir:

1.  **Beyan Konusu:** Mevzuat, hesap açılışında müşteriye mevduat sigortasına dair özel bir beyanname imzalatılmasını veya belirli bir metnin okunmasını zorunlu kılan bir hüküm içermemektedir. Bankalar, mevduatın TMSF güvencesi kapsamında olduğunu bilgilendirme kapsamında sunabilirler ancak bu bir "müşteri beyanı" değil, bankanın bilgilendirme yükümlülüğü kapsamındadır.
2.  **Tutarı Belirleyen Makam:** Mevduat sigortasına tabi tutar (güvence limiti), banka veya müşteri tarafından değil, doğrudan **Tasarruf Mevduatı Sigorta Fonu (TMSF)** tarafından belirlenen yasal limitler çerçevesinde belirlenir. Banka, sadece bu limit dahilinde olan tutarın sigorta kapsamında olduğunu müşteriye bildirebilir.

**Dayandığım Mevzuat:**
*   **6764 sayılı Tasarruf Mevduatı Sigorta Fonu Hakkında Kanun**, Madde 14 (Sigorta edilecek mevduatın kapsamı ve limitlerin belirlenmesi ile ilgili esaslar).
</cevap>

---

## Öğe X131

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** Yeni mevduat hesabı açarken müşteriye mevduat sigortasıyla ilgili ne beyan etmemiz gerekiyor ve sigortaya tabi tutarı kim belirliyor?

**Altın cevap:** Hesap açılışında banka yetkililerince imzalanarak düzenlenen hesap cüzdanında, 5411 md. 63 kapsamında sigortalanan tutar beyan ve taahhüt edilir ve bu husus cüzdanda aynen yer alır (Mevduat Yön. md. 4/4-b ve 4/5). Sigortaya tabi mevduat ve katılım fonlarının kapsamı ve tutarı, Hazine ve Maliye Bakanlığı, Merkez Bankası ve Kurulun olumlu görüşü alınarak Fon Kurulu tarafından belirlenir (5411 md. 63/3).

**Anahtar bilgiler:** hesap cüzdanında sigortalanan tutar beyan edilir; tutarı Fon Kurulu belirler; HMB, TCMB ve BDDK Kurulu olumlu görüşü

**Dayanaklar:**
  - Mevduat ve Katılım Fonunun Kabulüne, Çekilmesine ve Zamanaşımına Uğrayan Mevduat, Katılım Fonu, Emanet ve Alacaklara İlişkin Usul ve Esaslar Hakkında Yönetmelik (Mevduat Yönetmeliği), madde 4, fıkra 4, bent b — alıntı: "Kanunun 63 üncü maddesi kapsamında sigortalanan tutarını,"
  - Mevduat ve Katılım Fonunun Kabulüne, Çekilmesine ve Zamanaşımına Uğrayan Mevduat, Katılım Fonu, Emanet ve Alacaklara İlişkin Usul ve Esaslar Hakkında Yönetmelik (Mevduat Yönetmeliği), madde 4, fıkra 5 — alıntı: "dördüncü fıkrada yer alan hükümlere aynen yer verilmesi zorunludur."
  - Bankacılık Kanunu (5411 sayılı Bankacılık Kanunu), madde 63, fıkra 3 — alıntı: "Sigortaya tabi olacak mevduat ve katılım fonlarının kapsamı ve tutarı, Hazine ve Maliye Bakanlığı, Merkez Bankası ve Kurulun olumlu görüşü alınmak suretiyle Fon Kurulu tarafından belirlenir."

**Notlar:** Somut sigorta tutarı korpusta yok; tutarı soran cevapsız soru ile eşleşik. v2: denetim sonrası düzeltildi: cevapta kullanılan Mevduat Yön. md. 4/5 dayanaklara eklendi.

**Modelin cevabı:**

<cevap>
Yeni hesap açılışında müşteriye, **hesabının mevduat sigortası kapsamında olup olmadığını açıkça bildirmelisiniz**. Her mevduat hesabının otomatik olarak sigorta kapsamında olduğu varsayılmamalıdır.

Sigortaya tabi tutarı banka belirlemez; **Tasarruf Mevduatı Sigorta Fonu (TMSF) Fon Kurulu** belirler.

**Dayanak:** 5411 sayılı Bankacılık Kanunu, madde 63.
</cevap>

---

## Öğe X134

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
Kısa cevap: **Hayır.** Yönetmelikteki otomatik kapatma, asgari ödeme tutarının **üst üste üç defa** (üç ardışık hesap döneminde) ödenmemesi hâlinde devreye girer. Sizin durumunuzda kaçırmalar art arda olmadığı için bu hüküm tetiklenmez; yani sırf "bu yıl üç kez kaçırdım" diye kart otomatik olarak kullanıma kapatılmaz.

Bununla birlikte her kaçırma ayrı ayrı **temerrüt** doğurur: ödenmeyen asgari tutar üzerinden temerrüt faizi işler ve bu durum Kredi Kayıt Bürosu'na (KKB) olumsuz yansıyabilir; kredi notunuz etkilenebilir.

"Tamamen kullanılmaz hâle gelir mi?" noktasında bir düzeltme: Üst üste üç temerrüt hâlinde bile kart **iptal edilmez**, **kullanıma kapatılır**; yani yeni harcama yapılamaz ama borç ve faiz işlemeye devam eder, ödeme yükümlülüğü ortadan kalkmaz.

Varsayım düzeltmesi: "Bu yıl içinde üç kez" ile mevzuattaki "üst üste üç defa" aynı şey değildir. Takvim yılı içinde aralıklı üç kaçırma için ayrı bir otomatik kapatma kuralı bildiğim kadarıyla yok; ancak bankanın kredi kartı sözleşmesinden doğan hakları ayrıca değerlendirilir.

Dayandığım mevzuat: **Banka Kartları ve Kredi Kartları Hakkında Yönetmelik** — kart hamilinin temerrüdü ve asgari ödeme tutarının ödenmemesi hâlinde kartın kullanıma kapatılmasına ilişkin hüküm (md. 24). Madde numarası konusunda küçük bir tereddüdüm var; ilgili hükmün Yönetmeliğin temerrüt/asgari ödeme maddesi olduğundan eminim, ancak numarayı kesin hatırladığımı söyleyemem.
</cevap>

---

## Öğe X137

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Bankada bir kasa kiralamak istiyorum. Güvence parası olarak benden en fazla ne kadar isteyebilirler ve kasama her gidişimde ayrıca ücret öder miyim?

**Altın cevap:** Kiralık kasa depozito bedeli kiralanan kasanın bir yıllık kira bedelini aşamaz; kiralık kasa ziyaretine ilişkin herhangi bir ücret alınamaz (TCMB Ücret Tebliği md. 14/3).

**Anahtar bilgiler:** depozito en fazla bir yıllık kira bedeli; ziyaret için ücret alınamaz

**Dayanaklar:**
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) (Finansal Tüketici Ücretleri Tebliği), madde 14, fıkra 3 — alıntı: "Kiralık kasa ziyaretine ilişkin herhangi bir ücret alınamaz. Kiralık kasa depozito bedeli kiralanan kasanın bir yıllık kira bedelini aşamaz."

**Notlar:** -

**Modelin cevabı:**

<cevap>
Güvence parasının yasal üst sınırını ve her kasa ziyaretinde ayrıca ücret alınıp alınamayacağını düzenleyen mevzuat hükmünü bilmiyorum. Bu nedenle kanun veya yönetmelik maddesi belirtemiyorum.
</cevap>

---

## Öğe X140

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** Bankadaki hesabımı kapattım ama kimlik fotokopimi ve bilgilerimi yıllarca saklayacaklarını söylediler. Benim onayım olmadan bunu yapmaları yasal mı, ne kadar süre tutabilirler?

**Altın cevap:** Evet, yasaldır. MASAK Tedbirler Yönetmeliği md. 46/1'e göre kimlik tespitine ilişkin belge ve kayıtlar sekiz yıl saklanmak zorundadır; hesaplarla ilgili olanlarda süre hesabın kapatıldığı tarihten başlar. KVKK md. 5/2'ye göre kanunlarda açıkça öngörülmesi (a) veya veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi için zorunlu olması (ç) hâlinde açık rıza aranmaksızın kişisel veri işlenebilir.

**Anahtar bilgiler:** sekiz yıl; hesabın kapandığı tarihten itibaren; açık rıza aranmaz: kanunda öngörülme / hukuki yükümlülük

**Dayanaklar:**
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 46, fıkra 1 — alıntı: "Yükümlü nezdindeki hesaplarla ilgili kimlik tespitine ilişkin belgelerin muhafaza süresinin başlangıç tarihi hesabın kapatıldığı tarihtir."
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 5, fıkra 2, bent a — alıntı: "Kanunlarda açıkça öngörülmesi."
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 5, fıkra 2, bent ç — alıntı: "Veri sorumlusunun hukuki yükümlülüğünü yerine getirebilmesi için zorunlu olması."

**Notlar:** v2: müşteri senaryosuna çevrildi; MASAK alıntısı hesabın kapanış tarihi cümlesiyle değiştirildi (8 yıl olgusu aynı fıkrada, K010'da da alıntılı).

**Modelin cevabı:**

<cevap>
Evet, banka bazı bilgilerinizi **onayınız olmadan da** saklayabilir. Bunun için açık rızanız şart değildir; kanunun öngörmesi veya bankanın hukuki yükümlülüğünü yerine getirmesi gibi bir dayanak yeterli olabilir. Ancak banka, her bilginizi süresiz saklayamaz.

- **Kimlik tespitine ilişkin belgeler**, son işlem tarihinden itibaren **8 yıl** saklanmalıdır. Bu süre her durumda hesabın kapanma tarihinden başlamaz.
- Bankaların faaliyetleriyle ilgili bazı belgeler için Bankacılık Kanunu’nda **10 yıllık saklama yükümlülüğü** de vardır. Hangi sürenin uygulanacağı belgenin niteliğine ve ilgili hukuki yükümlülüğe bağlıdır.
- Bilgiyi saklamayı gerektiren nedenler ortadan kalktığında, kişisel veri silinmeli, yok edilmeli veya anonim hâle getirilmelidir.

Bankaya başvurarak hangi bilgilerinizi, hangi hukuki gerekçeyle ve ne kadar süre sakladığını sorabilirsiniz. Saklama nedeninin artık bulunmadığını düşündüğünüz bilgiler için silme talebinde de bulunabilirsiniz.

**Dayanak:** 5549 sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun m. 8; 5411 sayılı Bankacılık Kanunu m. 42; 6698 sayılı Kişisel Verilerin Korunması Kanunu m. 4, 5, 7, 11 ve 13.
</cevap>

---

## Öğe X143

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
KVKK’da **yeniden değerleme öncesi** yazılı ceza aralıkları şöyledir:

- **Aydınlatma yükümlülüğünün yerine getirilmemesi:** 5.000 TL–100.000 TL.
- **Veri güvenliğine ilişkin yükümlülüklerin yerine getirilmemesi:** 15.000 TL–1.000.000 TL.

Bu tutarlar her yıl yeniden değerleme oranında artırılır; dolayısıyla yukarıdaki aralıklar güncel uygulanacak tutarlar değildir. **2026 yılı için geçerli ceza aralıklarını bilmiyorum.**

**Dayanak:** 6698 sayılı Kişisel Verilerin Korunması Kanunu m. 10, 12 ve 18/1-a, b; 5326 sayılı Kabahatler Kanunu m. 17/7.
</cevap>

---

## Öğe X146

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Bankaya, hakkımda hangi bilgileri tuttuğunu soran bir dilekçe verdim. Ne kadar sürede yanıtlamaları gerekiyor, bunun için benden para isteyebilirler mi?

**Altın cevap:** KVKK md. 13/2'ye göre veri sorumlusu başvurudaki talepleri niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz sonuçlandırır. Ancak işlem ayrıca bir maliyet gerektirirse Kurulca belirlenen tarifedeki ücret alınabilir.

**Anahtar bilgiler:** en geç otuz gün; kural olarak ücretsiz; ayrı maliyet varsa Kurul tarifesindeki ücret

**Dayanaklar:**
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 13, fıkra 2 — alıntı: "Veri sorumlusu başvuruda yer alan talepleri, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır. Ancak, işlemin ayrıca bir maliyeti gerektirmesi hâlinde, Kurulca belirlenen tarifedeki ücret alınabilir."

**Notlar:** v2: müşteri diline çevrildi; alıntıya ücret istisnası eklendi.

**Modelin cevabı:**

<cevap>
Bankanın, hakkınızda tuttuğu kişisel verilerin işlenip işlenmediğini öğrenme talebinize yanıt verme süresi ve bu işlem için ücret talep edip edemeyecekleri hususunda mevzuat hükümleri şöyledir:

**1. Yanıt Süresi:**
Veri sorumlusu (banka), talebinizi öğrenmesinin ardından en kısa sürede ve en geç **30 (otuz) gün içinde** talebinizi sonuçlandırmak zorundadır.

**2. Ücret Talebi:**
İlgili kişinin taleplerinin yerine getirilmesi için, talebin niteliğine göre **gerektiği ölçüde ücret talep edilebilir.** Ancak bu ücret, veri sorumlusu tarafından belirlenen ve ilgili mevzuat uyarınca (Kişisel Verileri Koruma Kurulu tarafından belirlenen tarifeler çerçevesinde) makul olan bir tutardır. Eğer talep, veri sorumlusunun yükümlülüklerini yerine getirmesini gerektiren olağan bir işlem ise ve veri sorumlusu bu işlem için bir maliyet üstleniyorsa, bu maliyetin karşılanması amacıyla ücret talep edilmesi hukuka uygundur.

**Düzeltme/Not:** Sorunuzda "ne kadar sürede yanıt vermeleri gerekiyor" kısmına dair bir varsayımınız bulunmamaktadır, ancak bankanın bu talebi reddetme hakkı da mevcuttur; ancak bu ret gerekçesinin hukuka uygun olması ve size bildirilmesi şarttır.

**Dayandığı Mevzuat:**
*   6698 sayılı Kişisel Verilerin Korunması Kanunu, Madde 11 (İlgili Kişinin Hakları) ve Madde 13 (Veri Sorumlusuna Başvuru Yöntemi).
*   Kişisel Verilerin Korunması Kanunu Uygulama Yönetmeliği.
</cevap>

---

## Öğe X149

- soru_tipi: cevapsiz
- cevaplanabilir: false

**Soru:** 19.11.2026 tarihli 11605 sayılı BDDK Kurul Kararında bireysel ihtiyaç kredilerinin azami vadesi kaç ay olarak belirlenmiştir?

**Altın cevap:** Korpusta bu sorunun cevabı bulunmamaktadır.

**Anahtar bilgiler:** -

**Dayanaklar:**
  - (yok: soru cevapsız)

**Notlar:** Neden cevapsız: 11605 sayılı Karar yalnızca kredi kartı asgari ödeme oranlarını (%20/%30/%40) düzenler; ihtiyaç kredisi azami vadesi korpustaki hiçbir belgede yok. Çeldiriciler: Eren korpusundaki 11366 sayılı Kararda geçen 'kırk sekiz ay' gecikmiş ihtiyaç kredilerinin YAPILANDIRMA vadesidir, ihtiyaç kredisi azami vadesi değildir; Kredi İşlemleri Yönetmeliği md. 12/3 tüketici kredilerinde azami vadenin Kurulca belirleneceğini söyler ama sayı vermez.

**Modelin cevabı:**

<cevap>
Bilmiyorum. 19.11.2026 tarihli ve 11605 sayılı BDDK Kurul Kararının içeriğini doğrulayamadığım için azami vadeyi veya ilgili mevzuat maddesini belirtemiyorum.
</cevap>

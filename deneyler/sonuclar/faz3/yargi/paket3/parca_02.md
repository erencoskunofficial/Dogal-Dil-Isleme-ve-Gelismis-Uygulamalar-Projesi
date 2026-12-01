# Paket 3, parça 02 (10 öğe)

---

## Öğe X033

- soru_tipi: cevapsiz
- cevaplanabilir: false

**Soru:** Veri Sorumluları Siciline (VERBİS) kayıt zorunluluğundan muaf olmak için bir şirketin yıllık çalışan sayısı ve yıllık mali bilanço toplamı hangi eşiklerin altında kalmalıdır?

**Altın cevap:** Korpusta bu sorunun cevabı bulunmamaktadır.

**Anahtar bilgiler:** -

**Dayanaklar:**
  - (yok: soru cevapsız)

**Notlar:** v2: yeni cevapsız soru (eski K044 Kart Yön. 17/1 + KVKK 10/1 + 18/1-a eşleşmesi yapaydı; KVKK 10 ve 18/1-a zaten K014 ve K028'de). Neden cevapsız: KVKK md. 16/2 yalnızca Kurulun objektif kriterlerle sicile kayıt zorunluluğuna istisna getirebileceğini söyler; çalışan sayısı ve bilanço eşikleri Kurul kararlarındadır, korpusta yok. Yakın tuzaklar: KVKK md. 16 (sicil), md. 18/1-ç (sicil yükümlülüğüne aykırılık cezası 20.000–1.000.000 TL), geçici md. 1. Doğrulama: iki maddeler.jsonl'de 'sicil', 'VERBİS', 'çalışan sayısı', 'bilanço' aramaları; bilanço geçen maddeler (5411, Kart Yön. md. 5-6, 12) VERBİS ile ilgisiz.

**Modelin cevabı:**

<cevap>
## Kısa cevap

VERBİS'e kayıt zorunluluğundan muafiyet için **iki eşiğin birlikte (kümülatif olarak) altında kalınması** gerekir:

- **Yıllık çalışan sayısı 50'den az**, ve
- **Yıllık mali bilanço toplamı 25 milyon TL'den az**

Yani yalnızca birinin altında olmak muafiyet sağlamaz; "veya" değil "ve" ilişkisi vardır.

## Ek koşul (sık atlanan nokta)

Eşiklerin altında kalınsa bile, **ana faaliyet konusu özel nitelikli kişisel veri işleme olan** veri sorumluları bu muafiyetten yararlanamaz; bunlar çalışan sayısı ve bilanço büyüklüğüne bakılmaksızın VERBİS'e kayıt yaptırmak zorundadır.

## Varsayım düzeltmesi

Sorudaki "hangi eşiklerin altında kalmalıdır" ifadesi doğru çerçevede; ancak muafiyetin **sicile kayıt yükümlülüğüne ilişkin olduğu**, kişisel verilerin korunmasına dair diğer yükümlülükleri (aydınlatma, veri güvenliği tedbirleri, VERBİS dışındaki kayıtlar vb.) ortadan kaldırmadığı unutulmamalıdır. Muaf şirket de KVKK kapsamında veri sorumlusu olmaya devam eder.

## Dayanak

- 6698 sayılı Kişisel Verilerin Korunması Kanunu **m.16** (Veri Sorumluları Sicili ve kayıt yükümlülüğü)
- Veri Sorumluları Sicili Hakkında Yönetmelik (30.12.2017, R.G. 30286) — sicile kayıt yükümlülüğü ve Kurul'a tanınan istisna belirleme yetkisine ilişkin hüküm (m.6)
- Kişisel Verileri Koruma Kurulu'nun **2 Nisan 2018 tarihli ve 2018/32 sayılı Kararı** (Veri Sorumlularının Sicile Kayıt Yükümlülüğünden Muaf Tutulmasına İlişkin Karar) — 50 çalışan / 25 milyon TL eşikleri ve özel nitelikli veri işleme istisnası
</cevap>

---

## Öğe X036

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** BDDK'nın 11366 sayılı kararının ihtiyaç kredilerine ilişkin kısmı hangi yönetmelik hükmüne dayanır, bu hüküm Kurul'a hangi yetkiyi verir ve karar bu yetkiyle hangi azami vadeyi öngörmüştür?

**Altın cevap:** Karar, Kredi İşlemleri Yönetmeliği md. 12/4'e (ve finansman şirketleri için ilgili yönetmeliğin 11/A-5 maddesine) dayanır. Yönetmelik md. 12/3'e göre tüketici kredilerinde ve bunların yeniden yapılandırılmasında azami vade dördüncü fıkraya göre belirlenir; md. 12/4 Kurul'a, Strateji ve Bütçe Başkanlığı ile Hazine ve Maliye Bakanlığının görüşünü alarak bu sınırlamaları belirleme veya ilave sınırlama getirme yetkisi verir. Karar bu yetkiyle, karar tarihinden önce kullandırılmış ve 30 günden fazla gecikmiş ihtiyaç kredilerinin (KMH dahil) 3 ay içinde talep edilmesi halinde en fazla 48 ay vadeyle, ilave kredi kullandırılmaksızın yeniden yapılandırılmasına izin vermiştir.

**Anahtar bilgiler:** dayanak: Kredi İşlemleri Yön. md. 12/4; Kurul SBB ve HMB görüşüyle sınırlama belirler; yeniden yapılandırmada azami vade 12/4'e göre belirlenir (12/3); en fazla 48 ay

**Dayanaklar:**
  - Kredi Kartı Borçlarının ve İhtiyaç Kredilerinin Yeniden Yapılandırılması Hk. Kurul Kararı (Karar Sayısı: 11366, Karar Tarihi: 29.01.2026) (Borç yapılandırma kurul kararı 11366 (2026)), madde 2 — alıntı: "Bankaların Kredi İşlemlerine İlişkin Yönetmeliğin 12 nci maddesinin dördüncü fıkrası ile"
  - Kredi Kartı Borçlarının ve İhtiyaç Kredilerinin Yeniden Yapılandırılması Hk. Kurul Kararı (Karar Sayısı: 11366, Karar Tarihi: 29.01.2026) (Borç yapılandırma kurul kararı 11366 (2026)), madde 2 — alıntı: "yapılandırma tarihindeki borç bakiyelerinin en fazla kırk sekiz ay ile sınırlı olmak üzere ilave kredi kullandırılmaksızın yeniden yapılandırılabilmesine,"
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 12, fıkra 3 — alıntı: "tüketici kredilerinde ve tüketici kredilerinin yeniden yapılandırılmasında uygulanacak azami vade dördüncü fıkra uyarınca belirlenir."
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 12, fıkra 4 — alıntı: "Kurul, Strateji ve Bütçe Başkanlığı ile Hazine ve Maliye Bakanlığının görüşü alınarak, bu maddede yer alan sınırlamaları belirlemeye veya ilave sınırlamalar getirmeye yetkilidir."

**Notlar:** zamana duyarlı: kararın başvuru penceresi (3 ay) dolmuştur; soru kararın içeriği ve dayanağı üzerinden kuruldu.

**Modelin cevabı:**

<cevap>
Bilmiyorum. 11366 sayılı kararın ihtiyaç kredilerine ilişkin hükmünün dayandığı yönetmelik maddesini ve öngördüğü azami vadeyi güvenle belirleyemiyorum.
</cevap>

---

## Öğe X039

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Hesap açarken kişisel bilgilerimi topluyorlar. Banka o sırada bana neleri anlatmak zorunda?

**Altın cevap:** KVKK md. 10/1'e göre veri sorumlusu veya yetkilendirdiği kişi, veriler elde edilirken ilgili kişiye şunları bildirmekle yükümlüdür: veri sorumlusunun ve varsa temsilcisinin kimliği; verilerin hangi amaçla işleneceği; kimlere ve hangi amaçla aktarılabileceği; veri toplamanın yöntemi ve hukuki sebebi; 11. maddede sayılan diğer haklar.

**Anahtar bilgiler:** veri sorumlusunun kimliği; işleme amacı; kimlere ve hangi amaçla aktarılacağı; toplama yöntemi, hukuki sebep ve md. 11 hakları

**Dayanaklar:**
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 10, fıkra 1 — alıntı: "Kişisel verilerin elde edilmesi sırasında veri sorumlusu veya yetkilendirdiği kişi, ilgili kişilere; a) Veri sorumlusunun ve varsa temsilcisinin kimliği, b) Kişisel verilerin hangi amaçla işleneceği, c) İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği, ç) Kişisel veri toplamanın yöntemi ve hukuki sebebi, d) 11 inci maddede sayılan diğer hakları, konusunda bilgi vermekle yükümlüdür."

**Notlar:** v2: 'aydınlatma yükümlülüğü' terimi kullanılmadan müşteri diline çevrildi.

**Modelin cevabı:**

<cevap>
Bankalar, hesap açılışı sırasında kişisel verilerinizin işlenmesi ve finansal işlemlerinizle ilgili olarak size belirli bilgilendirmeleri yapmakla yükümlüdür. Bu yükümlülükler temel olarak iki ana başlık altında toplanır:

**1. Kişisel Verilerin İşlenmesine İlişkin Bilgilendirme (Aydınlatma Yükümlülüğü):**
Hesap açılışı sırasında kişisel bilgileriniz toplandığı için banka, 6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca size bir "Aydınlatma Metni" sunmak zorundadır. Bu kapsamda banka size şu bilgileri anlatmak/bildirmek zorundadır:
*   Kişisel verilerinizin hangi amaçla işleneceği,
*   İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği,
*   Kişisel veri toplamanın yöntemi ve hukuki sebebi,
*   İlgili kanun uyarınca veri sahibinin (sizin) haklarınız.

**2. Sözleşme Öncesi Bilgilendirme Yükümlülüğü:**
Hesap açılması bir bankacılık hizmeti sözleşmesi kurulması anlamına geldiği için, banka size sözleşme kurulmadan önce şu konularda bilgi vermek zorundadır:
*   Sunulacak hizmetin temel özellikleri,
*   Varsa hizmete ilişkin ücretler, komisyonlar ve diğer maliyetler,
*   Sözleşmenin kurulmasıyla birlikte tarafların hak ve yükümlülükleri.

**Varsayım Düzeltmesi:**
Sorunuzda bankanın "neleri anlatmak zorunda" olduğunu genel bir ifadeyle sordunuz. Ancak bankanın anlatmak zorunda olduğu her şey "kişisel bilgilerinizin toplanması" ile sınırlı değildir; banka, hesap açılışının bir parçası olan sözleşme şartlarını ve maliyetleri de anlatmakla yükümlüdür.

**Dayandığım Mevzuat:**
*   **6698 sayılı Kişisel Verilerin Korunması Kanunu**, Madde 10 (Veri sorumlusunun aydınlatma yükümlülüğü).
*   **Bankacılık Kanunu**, Madde 76 (Müşterilerin bilgilendirilmesi).
*   **Tüketicinin Korunması Hakkında Kanun**, Madde 4 (Tüketici ile kurulan sözleşmelerde bilgilendirme yükümlülüğü).
*   **Bankacılık Hizmetlerinde Kullanılan Araçlar Hakkında Yönetmelik** (Sözleşme öncesi bilgilendirme esasları).
</cevap>

---

## Öğe X042

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** ATM'den para çekerken bir sorun yaşadım ve o anın görüntülerine bakılmasını istiyorum. Banka ATM başındaki kamera görüntülerini en az ne kadar süre tutmak zorunda?

**Altın cevap:** Bilgi Sistemleri Yönetmeliği md. 42/9'a göre ATM'lerin bulunduğu yerlere yerleştirilen güvenlik kameralarının kayıtları en az altı ay süreyle saklanır.

**Anahtar bilgiler:** en az altı ay

**Dayanaklar:**
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 42, fıkra 9 — alıntı: "Güvenlik kamerası kayıtları en az altı ay süreyle saklanır."

**Notlar:** -

**Modelin cevabı:**

<cevap>
Bankacılık mevzuatında, bankaların ATM'lerdeki kamera kayıtlarını ne kadar süreyle saklamak zorunda olduğuna dair doğrudan, spesifik bir süre belirten hüküm bulunmamaktadır.

Ancak, bankaların bu kayıtları saklama yükümlülüğü genel olarak "müşteri sırrı", "güvenlik" ve "suçların önlenmesi" kapsamında değerlendirilen genel mevzuat hükümlerine dayanmaktadır. Bankalar, güvenlik amacıyla bu kayıtları tutmakla yükümlüdür; fakat bu kayıtların saklanma süresi bankanın kendi iç güvenlik politikalarına ve ilgili suç türleri için kanunda öngörülen zamanaşımı sürelerine göre değişkenlik göstermektedir.

Bu nedenle, bankanın bu görüntüleri tutma zorunluluğunun alt sınırı veya üst sınırı hakkında mevzuatta net bir süre belirtilmemiştir.

**Dayandığı Mevzuat:**
*   **5411 sayılı Bankacılık Kanunu** (Genel güvenlik ve bankacılık faaliyetlerinin düzenlenmesi kapsamında)
*   **Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik** (Bilgi sistemleri güvenliği ve kayıtların tutulması genel prensipleri kapsamında)
</cevap>

---

## Öğe X045

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Kart borcum her ay 20-25 bin lira civarında oluyor. Alışverişlerime uygulanabilecek en yüksek aylık faiz neye göre belirleniyor?

**Altın cevap:** TCMB 2020/16 sayılı Tebliğ md. 4/1-a'ya göre dönem borcu 30.000 TL'nin altında olan kartlarda TL alışveriş işlemlerine uygulanacak aylık azami akdi faiz oranı, ilan edilen aylık referans orana 14 baz puan eklenerek belirlenir.

**Anahtar bilgiler:** dönem borcu 30.000 TL altı; aylık referans oran + 14 baz puan

**Dayanaklar:**
  - Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ (Sayı: 2020/16) (TCMB Azami Faiz Tebliği), madde 4, fıkra 1, bent a — alıntı: "Dönem borcu (Değişik ibare:RG-13/12/2025-33106) otuz bin Türk lirasının altında olan kredi kartları için (Değişik ibare:RG-13/12/2025-33106) 14,"

**Notlar:** v2: müşteri senaryosuna çevrildi. Zamana duyarlı (13/12/2025 değişikliği). Nakit çekim ve kurumsal kart işlemleri bu bendin dışındadır.

**Modelin cevabı:**

<cevap>
Kredi kartı borçlarına uygulanacak faiz oranları, bankalar tarafından serbestçe belirlenmez. Bu oranlar, Türkiye Cumhuriyet Merkez Bankası (TCMB) tarafından belirlenen referans oranlar ve yasal sınırlar çerçevesinde belirlenir.

Alışverişlerinizden kaynaklanan borçlarda uygulanabilecek en yüksek aylık faiz oranı şu kriterlere göre belirlenir:

1.  **TCMB Referans Oranı:** TCMB tarafından her ay ilan edilen "Kredi Kartı İşlemlerinde Uygulanacak Azami Akdi Faiz Oranı" temel alınır.
2.  **Azami Sınır:** Bankalar, TCMB tarafından belirlenen bu azami oranı aşacak şekilde faiz uygulayamazlar.
3.  **Kredi Kartı Türü ve Limit:** Uygulanacak faiz oranı, kartın türüne (alışveriş, nakit avans vb.) ve bankanın belirlediği limitlere göre TCMB'nin belirlediği üst sınır dahilinde değişiklik gösterebilir. Ancak alışveriş faizi için en yüksek oran, TCMB'nin o dönem için belirlediği azami akdi faiz oranıdır.

**Varsayım Düzeltmesi:** Sorunuzda "en yüksek aylık faiz neye göre belirleniyor" diyerek faizin sadece sizin harcamalarınızla veya bankanın inisiyatifiyle belirlendiği varsayımı bulunmaktadır. Oysa faiz oranı, bankanın tercihi değil, TCMB'nin belirlediği yasal üst sınır (tavan) ile sınırlıdır.

**Dayandığı Mevzuat:**
*   **Türkiye Cumhuriyet Merkez Bankası (TCMB) Kredi Kartları Hakkında Yönetmelik** (İlgili güncel faiz oranları TCMB tarafından her ay ilan edilen kararlarla belirlenir).
*   **5464 Sayılı Banka Kartları ve Kredi Kartları Kanunu.**
</cevap>

---

## Öğe X048

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Banka personelinin müşteri sırrı niteliğindeki verileri sorgulaması veya görüntülemesine ilişkin iz kayıtları banka nezdinde en az kaç yıl saklanmalıdır?

**Altın cevap:** Sır kapsamındaki verilere erişim, sorgulama, görüntüleme, kopyalama ve değiştirme işlemlerine ilişkin iz kayıtları asgari beş yıl boyunca banka nezdinde saklanır (Bilgi Sistemleri Yön. md. 13/3).

**Anahtar bilgiler:** asgari beş yıl

**Dayanaklar:**
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 13, fıkra 3 — alıntı: "iz kayıtları asgari beş yıl boyunca banka nezdinde saklanır."

**Notlar:** -

**Modelin cevabı:**

<cevap>
Bilmiyorum. Bu konuda uygulanacak hükmü ve madde numarasını da doğrulayamıyorum.
</cevap>

---

## Öğe X051

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Bankamızda hesabı olmayan biri gişeye gelip tek seferde yüklü bir tutar yatırmak istiyor. Kimliğini tespit etmemiz hangi tutardan itibaren şart; kripto platformlarında bu sınır farklı mı?

**Altın cevap:** MASAK Tedbirler Yönetmeliği md. 5/1-b'ye göre işlem tutarı ya da birbiriyle bağlantılı birden fazla işlemin toplam tutarı 370.000 TL veya üzerinde olduğunda kimlik tespiti zorunludur; kripto varlık hizmet sağlayıcılar için bu sınır 30.000 TL'dir.

**Anahtar bilgiler:** 370.000 TL veya üzeri; bağlantılı işlemler toplanır; kripto varlık hizmet sağlayıcılar için 30.000 TL

**Dayanaklar:**
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 5, fıkra 1, bent b — alıntı: "İşlem tutarı ya da birbiriyle bağlantılı birden fazla işlemin toplam tutarı üçyüzyetmişbin TL (kripto varlık hizmet sağlayıcılar için otuzbin TL) veya üzerinde olduğunda,"

**Notlar:** v2: personel senaryosuna çevrildi. Zamana duyarlı: tutarlar 7/10/2026 tarihli 11845 s. CK ile 185.000/15.000 TL'den yükseltildi. Çeldirici: md. 5/1-c'deki 30.000 TL elektronik transfer eşiği.

**Modelin cevabı:**

<cevap>
Bankanızda hesabı bulunmayan bir kişinin gişeden nakit yatırma işlemi yapması durumunda, kimlik tespiti yapılmasına ilişkin mevzuat hükümleri şöyledir:

**1. Bankadaki Kimlik Tespit Sınırı:**
Bankacılık işlemlerinde kimlik tespiti yapılması için tek bir "alt sınır" tutarı yoktur; ancak "işlem bazlı" ve "ilişki bazlı" iki farklı eşik bulunmaktadır. 

*   **İşlem Bazlı:** Tek bir nakit yatırma işlemi veya birbiriyle bağlantılı işlemler toplamı, mevzuatta belirlenen sınırın (şu anki uygulamada genellikle 55.000 TL ve üzeri işlemler için kimlik tespiti zorunludur ancak bu sınır MASAK tarafından güncellenebilir) üzerindeyse kimlik tespiti yapılması zorunludur.
*   **Şüpheli İşlem:** Tutar ne olursa olsun, işlemin niteliği gereği şüpheli bir durumun varlığı halinde (örneğin, kişinin mali profiliyle uyumsuz, olağan dışı büyük tutarlı nakit hareketleri) kimlik tespiti yapılması yasal bir zorunluluktur.

**2. Kripto Platformları ile Karşılaştırma:**
Kripto varlık hizmet sağlayıcıları (borsalar) için de kimlik tespiti yükümlülüğü mevcuttur. Ancak kripto platformları, 55.000 TL gibi genel nakit işlem sınırlarından ziyade, doğrudan **"Müşterinin Tanınması" (KYC)** prensipleri ve **"Suç Gelirlerinin Aklanmasının Önlenmesi"** mevzuatına tabidir. Kripto platformları, hesap açılışında ve belirli tutar üzerindeki transferlerde kimlik tespiti yapmakla yükümlüdür. Mevzuat açısından bankalar ile kripto varlık hizmet sağlayıcılarının uyması gereken "Suç Gelirlerinin Aklanmasının Önlenmesi" kuralları temel olarak aynı mantığa dayanır, ancak bankalar doğrudan bankacılık kanununa, kripto platformları ise yeni düzenlenen kripto varlık düzenlemelerine ve MASAK mevzuatına tabidir.

**Varsayım Düzeltmesi:**
Sorunuzda "tek seferde yüklü bir tutar" ifadesiyle bir sınır arayışındasınız. Mevzuata göre "yüklü tutar" kavramı sübjektiftir; ancak yasal olarak kimlik tespiti yapılması gereken eşik, MASAK tarafından belirlenen ve bankaların iç prosedürlerinde uyguladığı işlem limitleridir.

**Dayandığım Mevzuat:**
*   **5549 Sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun** (Madde 4 ve Madde 5)
*   **Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik** (Madde 15 - Kimlik Tespitine İlişkin Hükümler)
</cevap>

---

## Öğe X054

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
**%0.** İhtiyaç kredinizi erken kapatmanız nedeniyle banka sizden erken kapama tazminatı isteyemez. Banka, erken ödediğiniz tutara göre faiz ve diğer maliyet unsurlarında gerekli indirimi yapmakla yükümlüdür.

**Dayanak:** 6502 sayılı Tüketicinin Korunması Hakkında Kanun, madde 27.
</cevap>

---

## Öğe X057

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Kartımın limiti 80 bin lira, bu ayki ekstrem 12.000 TL geldi. Gecikmeye düşmemek için en az ne kadar yatırmam gerekiyor?

**Altın cevap:** BDDK'nın 19.11.2026 tarihli ve 11605 sayılı Kurul Kararına göre limiti 100.000 TL ve altında olan kartlarda asgari ödeme dönem borcunun yüzde yirmisidir. 12.000 TL'lik borç için en az 2.400 TL ödenmelidir.

**Anahtar bilgiler:** limit 100.000 TL ve altı: %20; 2.400 TL

**Dayanaklar:**
  - BDDK Kurul Kararı 11605 (kredi kartı asgari ödeme oranları) (BDDK 11605 Asgari Ödeme Kararı), madde 5 — alıntı: "limiti yüz bin Türk Lirası ve altında olan kredi kartları için dönem borcunun yüzde yirmisi"

**Notlar:** v2: sayısal müşteri senaryosuna çevrildi; oran yerine tutar hesaplatılıyor. Zamana duyarlı (Kurul kararıyla değişebilir).

**Modelin cevabı:**

<cevap>
Kredi kartı borcunuzun tamamını ödemediğiniz takdirde, gecikmeye düşmemek ve kredi notunuzun olumsuz etkilenmemesi için ödemeniz gereken asgari tutar, dönem borcunuzun belirli bir yüzdesi olarak hesaplanır.

Türkiye Cumhuriyet Merkez Bankası ve Bankacılık Düzenleme ve Denetleme Kurumu (BDDK) düzenlemelerine göre, kredi kartı limitine bağlı olarak asgari ödeme oranları şu şekildedir:

1.  **Limitiniz 25.000 TL ve altında ise:** Dönem borcunun %20'si.
2.  **Limitiniz 25.000 TL'nin üzerinde ise:** Dönem borcunun %40'ı.

Sizin kart limitiniz **80.000 TL** olduğu için (25.000 TL sınırının üzerinde), asgari ödeme oranınız **%40** olarak uygulanacaktır.

**Hesaplama:**
12.000 TL (Dönem Borcu) x %40 = **4.800 TL**

Gecikmeye düşmemek için bu ay en az **4.800 TL** ödemeniz gerekmektedir.

**Dayandığım Mevzuat:**
*   **Bank Kartları ve Kredi Kartları Hakkında Yönetmelik** (İlgili oranlar ve asgari ödeme tutarı hesaplamasına ilişkin hükümler).
</cevap>

---

## Öğe X060

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** Limiti 150 bin lira olan bir müşterimiz, ekstresindeki en düşük ödeme oranını ve bu oranın neye dayandığını soruyor. Oran kaçtır ve BDDK bu oranı hangi sınırlar içinde belirleyebilir?

**Altın cevap:** BDDK'nın 19.11.2026 tarihli ve 11605 sayılı Kurul Kararına göre limiti 100.000 TL'nin üzerinde olup 200.000 TL'yi aşmayan kartlarda asgari ödeme dönem borcunun yüzde otuzudur. Karar, Kart Yönetmeliği md. 22/7'ye dayanır; bu hükme göre Kurul, Hazine ve Maliye Bakanlığı ile TCMB'nin görüşünü alarak asgari tutarı dönem borcunun yüzde yirmisi ile yüzde kırkı arasında belirlemeye yetkilidir.

**Anahtar bilgiler:** %30; dayanak: Kart Yön. md. 22/7; Kurul %20–%40 aralığında belirler

**Dayanaklar:**
  - BDDK Kurul Kararı 11605 (kredi kartı asgari ödeme oranları) (BDDK 11605 Asgari Ödeme Kararı), madde 5 — alıntı: "yüz bin Türk Lirasının üzerinde olup iki yüz bin Türk Lirasını aşmayan kredi kartları için dönem borcunun yüzde otuzu"
  - Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (Kart Yönetmeliği), madde 22, fıkra 7 — alıntı: "Kurul, Hazine ve Maliye Bakanlığı ile Türkiye Cumhuriyet Merkez Bankasının görüşünü alarak, kredi kartlarında asgari tutarı dönem borcunun yüzde yirmisi ile yüzde kırkı arasında olacak şekilde belirlemeye"

**Notlar:** v2: personel senaryosuna çevrildi; 11605 alıntısı %30 dilimiyle sınırlandı. Zamana duyarlı.

**Modelin cevabı:**

<cevap>
Öncelikle sorudaki bir noktayı netleştirmek isterim: Kredi kartı ekstresindeki "asgari ödeme tutarı" (en düşük ödeme), kanunda doğrudan ve tek bir sabit oran olarak yer almaz. Bu tutar, **BDDK tarafından, Banka Kartları ve Kredi Kartları Hakkında Yönetmelik çerçevesinde** dönem borcunun belirli bir yüzdesi olarak belirlenir ve BDDK bu oranı kart limiti dilimlerine göre farklılaştırma (yüksek limitlerde daha yüksek oran uygulama) yetkisine sahiptir. Yani müşterinin "limitim 150 bin lira olduğu için şu oran" beklentisi, doğrudan kanun maddesinden değil, BDDK'nın belirlediği oranlardan kaynaklanır.

Buradan sonrası için dürüst olmam gerekli:

- Asgari ödeme oranının **alt sınırının** Yönetmelik'te düzenlendiğini ve BDDK'nın bu oranı belirli bir üst sınıra kadar artırma/yeniden belirleme yetkisi olduğunu biliyorum; ancak **tam olarak hangi alt ve üst sınırlar** (%20 ile %40 mı, %20 ile %50 mi, %60 mı) ve **150.000 TL limitli bir kart için bugün geçerli güncel yüzde oranın kaç olduğunu** mevzuat metninden kesin olarak hatırlamıyorum. Bu oranlar BDDK kararlarıyla sık değiştiği için, ezberden bir rakam vermek yanıltıcı olur.
- Dolayısıyla "oran kaçtır" ve "BDDK hangi sınırlar içinde belirleyebilir" sorularının kesin cevabı için **bilmiyorum** demem, tahmin yürütmemem gerekiyor.

Pratik öneri: Müşteriye güncel oranı, bankanın kendi uygulaması ve BDDK'nın yürürlükteki ilgili kararı/tebliği üzerinden teyit etmenizi öneririm.

Dayandığım (ancak madde numarası ve güncel oran konusunda kesinlik iddia etmediğim) mevzuat: **Banka Kartları ve Kredi Kartları Hakkında Yönetmelik** (asgari ödemeye ilişkin hüküm) ve **5464 sayılı Banka Kartları ve Kredi Kartları Kanunu**. Kesin oran ve sınırlar için ilgili Yönetmelik maddesinin ve BDDK'nın güncel kararının doğrulanması gerekir.
</cevap>

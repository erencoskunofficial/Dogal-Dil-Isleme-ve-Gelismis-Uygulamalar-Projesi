# Paket 3, parça 07 (10 öğe)

---

## Öğe X183

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Dükkânımda bir müşterinin tek seferlik alışverişini aynı karttan iki ayrı slip keserek bölersem başıma ne gelir?

**Altın cevap:** 5464 sayılı Kanun md. 22'ye göre aynı kart ile aynı ödeme işlemi için birden fazla harcama belgesi düzenlenemez; bu hükme aykırı davranan üye işyeri, sattığı mal veya hizmetin bedelini üye işyeri anlaşması yaptığı kuruluştan talep edemez.

**Anahtar bilgiler:** aynı işlem için birden fazla harcama belgesi düzenlenemez; bedel anlaşmalı kuruluştan talep edilemez

**Dayanaklar:**
  - Banka Kartları ve Kredi Kartları Kanunu (5464 Kart Kanunu), madde 22, fıkra 1 — alıntı: "Aynı kart ile aynı ödeme işlemi için birden fazla harcama belgesi düzenlenemez. Bu hükme aykırı davranılması halinde üye işyerleri satılan hizmet veya mal bedelini üye işyeri anlaşması yapan kuruluştan talep edemez."

**Notlar:** v2: üye işyeri sahibinin ağzından günlük dille yeniden yazıldı; alıntıya yasak cümlesi eklendi.

**Modelin cevabı:**

<cevap>
Tek bir alışveriş işlemini, aynı karttan iki ayrı slip (işlem) keserek bölmek, bankacılık ve ödeme sistemleri mevzuatı açısından "işlem bölme" (split transaction) olarak adlandırılır ve bu durumun çeşitli hukuki ve finansal sonuçları bulunmaktadır.

Bu eylemin sonuçları şunlardır:

1.  **Bankacılık ve Ödeme Kuruluşları ile Sözleşme İhlali:** POS cihazı kullanımına ilişkin banka veya ödeme kuruluşu ile imzalanan üye işyeri sözleşmelerinde, işlemlerin gerçek mahiyetine uygun şekilde gerçekleştirilmesi esastır. İşlemi bölmek, sözleşme hükümlerine aykırılık teşkil edebilir. Bu durum, bankanın veya ödeme kuruluşunun üye işyerinin POS cihazını tek taraflı olarak iptal etmesine veya sözleşmeyi feshetmesine yol açabilir.
2.  **Komisyon ve Ücretlendirme Manipülasyonu Şüphesi:** İşlemlerin bölünmesi, genellikle işlem başına alınan sabit ücretleri veya komisyon oranlarını manipüle etmek amacıyla yapıldığı varsayıldığı için, finansal kuruluşlar tarafından "şüpheli işlem" olarak değerlendirilebilir.
3.  **MASAK ve Suç Gelirlerinin Aklanması Mevzuatı:** Eğer bu işlem, nakit akışını gizlemek veya belirli bir tutarın üzerindeki işlemleri parçalara ayırarak denetimden kaçırmak amacıyla yapılıyorsa, "Suç Gelirlerinin Aklanmasının ve Yayılmasının Önlenmesine Dair Kanun" kapsamında şüpheli işlem bildirimi yapılmasına neden olabilir.

**Varsayım Düzeltmesi:** Sorunuzda bu işlemin "başıma ne gelir" şeklinde genel bir ifade kullanılmıştır. Bu eylemin doğrudan bir "suç" olup olmadığı, işlemin hangi amaçla (vergi kaçırma, komisyon manipülasyonu, kara para aklama vb.) yapıldığına göre değişir. Ancak teknik olarak POS kullanımı açısından bir **sözleşme ihlali** ve **şüpheli işlem** durumudur.

**Dayandığım Mevzuat:**
*   **6493 Sayılı Ödeme ve Menkul Kıymet Mutabakat Sistemleri, Ödeme Hizmetleri ve Elektronik Para Kuruluşları Hakkında Kanun** (İlgili maddeler ve genel denetim hükümleri).
*   **Bankaların Kredi Kartları ile Alışverişlerde Uygulanacak Esaslara Dair Yönetmelik.**
*   **Üye İşyeri Sözleşmeleri** (Bankacılık mevzuatı çerçevesinde düzenlenen özel sözleşme hukuku).
</cevap>

---

## Öğe X186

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
Kesin TL tutarını **bilmiyorum**; çünkü asgari ödeme oranı kart limitine göre kademeli olarak BDDK tarafından belirleniyor ve güncel oranları/limit eşiklerini burada güvenilir şekilde hatırlamıyorum. Ancak bildiğim çerçeve şu:

- Asgari ödeme tutarı, **dönem borcunun (12.000 TL)** kart limitinize göre belirlenen bir yüzdesidir.
- Kart limitiniz 80.000 TL olduğu için üst kademeye girer.
- Örnek: üst kademe oranı **%30** ise asgari ödeme **12.000 × %30 = 3.600 TL**; oran **%25** ise **3.000 TL** olur.

Bu nedenle gecikmeye düşmemek için **son ödeme tarihine kadar hesap özetinizde "asgari ödeme tutarı" olarak yazan tutarı** yatırmanız gerekir; kesin tutar ekstrenizde yazar.

**Varsayım düzeltmesi:** Asgari ödemeyi yatırmak sizi gecikmeye düşürmez, ancak dönem borcunun tamamını ödemek zorunda değilsiniz. Yalnızca asgariyi öderseniz kalan bakiye (örneğin 8.400 TL) **akdi faize** tabi olur. Asgari ödeme tutarının altında ödeme yaparsanız kalan kısım için **gecikme faizi** işler ve kredi notunuz olumsuz etkilenebilir. Ekstrede nakit çekim varsa asgari ödeme tutarı farklılaşabilir.

**Dayandığım mevzuat:** 5464 sayılı Banka Kartları ve Kredi Kartları Kanunu ve BDDK'nın Bankacılık Kartları Hakkında Yönetmeliği (asgari ödeme tutarına ilişkin hüküm). Yönetmeliğin ilgili **madde numarasını** ve oranların güncel halini kesin olarak hatırlamıyorum; bu nedenle kesin tutar için hesap özetinizdeki asgari ödeme tutarını esas alın.
</cevap>

---

## Öğe X189

- soru_tipi: yanlis_oncul
- cevaplanabilir: true

**Soru:** Kendi bankamın ATM'sinden, bankamın belirlediği çekim limitini aşmadan kendi hesabımdan para çektiğimde her seferinde ücret kesilmesi normal olduğuna göre, bu ücretin üst sınırı ne kadar?

**Altın cevap:** Öncül yanlış: hesabın bulunduğu kuruluşa ait ATM'lerden kendi hesabı için para yatırma, bakiye sorgulama ve kuruluşun belirlediği limit dâhilinde yapılan para çekme işlemlerinden ücret alınamaz (TCMB Ücret Tebliği md. 14/1). Bu muafiyet yalnızca limit dâhilindeki çekimleri kapsar. Ek-1'de '2.1 Para Çekme Ücreti' kalemi bulunur; limit dışındaki çekimler için tebliğde ayrı bir azami tutar yer almaz.

**Anahtar bilgiler:** kendi bankasının ATM'sinden limit dahilinde çekim ücretsiz; muafiyet yalnızca limit dahilindeki çekimler için

**Dayanaklar:**
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) (Finansal Tüketici Ücretleri Tebliği), madde 14, fıkra 1 — alıntı: "Finansal tüketicinin hesabının bulunduğu kuruluşa ait ATM’lerden kendi hesabı için para yatırma, bakiye sorgulama ve ilgili kuruluş tarafından belirlenen limit dâhilinde yapılan para çekme işlemlerinden ücret alınamaz."
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) Ek-1: Ürün veya Hizmet Sınıflandırmaları (TCMB Ücret Tebliği Ek-1), madde 2, fıkra 2.1 — alıntı: "2.1. Para Çekme Ücreti"

**Notlar:** v2: denetim sonrası düzeltildi: 'ücret ancak başka kuruluş ATM'sinde söz konusu olabilir' genellemesi kaldırıldı (md. 14/1 yalnızca limit dâhilindeki çekimi ücretsiz sayar; Ek-1'de Para Çekme Ücreti kalemi var). Soru 'limiti aşmadan' diye daraltıldı, böylece tek savunulabilir cevap 'ücret alınamaz'. md. 14/2 (başka ATM) soruyla ilgisiz olduğu için dayanaklardan çıkarıldı.

**Modelin cevabı:**

<cevap>
Varsayımınız yanlış: **Finansal tüketici olarak**, kendi bankanızın ATM’sinden günlük çekim limitini aşmadan kendi hesabınızdan para çekmeniz için ücret alınamaz. Bu işlem bakımından ücretin üst sınırı **0 TL’dir**.

Dayanak: **6502 sayılı Tüketicinin Korunması Hakkında Kanun, m. 4/3**; **Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usul ve Esaslar Hakkında Tebliğ (2020/7), Ek-1**, ATM kullanımına ilişkin ücretler.
</cevap>

---

## Öğe X192

- soru_tipi: cok_madde_ayni_belge
- cevaplanabilir: true

**Soru:** Mobil uygulamadan 800 liralık bir EFT yapacağım. Merkez Bankası düzenlemesine göre banka bu işlem için en fazla ne kadar ücret alabilir ve bu tavan sabit mi kalır?

**Altın cevap:** Tebliğ metnine göre 1.000 TL ve altındaki EFT'lerde mobil ve internet bankacılığı için azami ücret 1 TL'dir (md. 12/3). Ancak tebliğdeki parasal sınırlar ve azami ücretler her yıl TÜİK'in açıkladığı yıllık TÜFE artış oranında Merkez Bankasınca artırılarak bankalara bildirilir (md. 7/1); bu nedenle güncel tavan tebliğdeki tutardan farklı olabilir. Aynı hüküm uyarınca 1.000 TL'lik dilim eşiği de her yıl artırılır; eşik yalnızca artırıldığından 800 TL'lik işlem en düşük dilimde kalır. Güncel azami tutar TCMB'nin bankalara bildirdiği değerdir ve korpusta yer almaz.

**Anahtar bilgiler:** tebliğ metnindeki tavan 1 TL; azami ücret ve 1.000 TL dilim eşiği her yıl TÜFE oranında artırılır; 800 TL en düşük dilimde kalır; güncel tutar korpusta yok

**Dayanaklar:**
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) (Finansal Tüketici Ücretleri Tebliği), madde 12, fıkra 3 — alıntı: "EFT işlemlerinden alınacak ücret işlem tutarının 1.000 TL ve altında olması hâlinde mobil bankacılık uygulamaları ve internet bankacılığı aracılığıyla yapılan işlemler ile düzenli ödemelerde 1 TL’yi"
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) (Finansal Tüketici Ücretleri Tebliği), madde 7, fıkra 1 — alıntı: "Bu Tebliğdeki parasal sınırlar ve azami ücretler her yıl, Türkiye İstatistik Kurumunca bir önceki yıl sonu itibarıyla açıklanan yıllık tüketici fiyat endeksi artış oranında Merkez Bankasınca artırılarak"

**Notlar:** zamana duyarlı: güncel azami tutarlar TCMB uygulama talimatında (korpus dışı). Yalnızca '1 TL' diyen cevap eksik sayılmalı. v2: denetim sonrası düzeltildi: md. 7/1'in 'parasal sınırlar' ifadesiyle 1.000 TL dilim eşiğini de güncellediği ve güncel tutarın korpusta olmadığı eklendi.

**Modelin cevabı:**

<cevap>
## Kısa cevap

Sorudaki "Merkez Bankası düzenlemesiyle EFT için belirlenmiş bir azami ücret tavanı" varsayımını doğrulayamıyorum: **800 TL'lik bir EFT için TCMB tarafından belirlenmiş bir azami ücret tutarı bilmiyorum.** Dolayısıyla "en fazla şu kadar alınabilir" ve "bu tavan sabit mi kalır" sorularının ikisine de mevzuat dayanaklı bir sayı veremem.

## Bilinen çerçeve

- EFT/havale bir **ödeme hizmeti**dir ve ücretlendirmesi 6493 sayılı Kanun'un ücretlere ilişkin hükmü (m.26) kapsamında, ödeme hizmeti sağlayıcısının (bankanın) **ücret tarifesiyle** belirlenir. Banka bu tarifeyi müşteriye/önceden ilan etmek zorundadır.
- Aynı hüküm TCMB'ye ödeme hizmetleri ücretlerinde **azami ücret belirleme yetkisi** verir; ancak bu yetkinin EFT/havale için tutar bazlı bir tavan şeklinde kullanıldığına dair bir hüküm bilmiyorum.
- Bu nedenle 800 TL'lik işlemde ödeyeceğiniz tutar, **sizin bankanızın yürürlükteki ücret tarifesine** ve kanal (mobil/internet/şube) ayrımına göre değişir; tarifeler bankadan bankaya farklıdır. Tarifenizin "mobil uygulama" için ayrı bir satırı olup olmadığına bakmanız gerekir.

## Yanlış olabilecek varsayımlar

1. **"Her EFT için TCMB'nin koyduğu sabit bir tavan var"** — bildiğim mevzuatta böyle bir tavan yok.
2. **"Tavan sabit kalır"** — Tarife bankanın kararıyla değişebilir; değişikliklerin müşteriye önceden bildirilmesi gerekir. TCMB kaynaklı bir tavan olsaydı dahi bu idari bir parametre olurdu, kendiliğinden sonsuza kadar sabit kalmazdı.

Kesin tutar için bankanızın güncel ücret tarifesine bakmanız veya müşteri hizmetlerinden teyit almanız en doğrusu.

## Dayandığım mevzuat

- **6493 sayılı Ödeme ve Elektronik Para Kuruluşları Hakkında Kanun**, ücret ve masraflara ilişkin hüküm (m.26) — TCMB'nin azami ücret belirleme yetkisi burada düzenlenir.
- **Ödeme Hizmetleri ve Elektronik Para İhracı ile Ödeme Hizmeti Sağlayıcıları Hakkında Yönetmelik** (1.12.2019 tarihli) — bilgi verme/ücret tarifesi yükümlülükleri. (Madde numarası konusunda kesin değilim.)

Not: 800 TL gibi küçük tutarlı işlemlerde belirli bir ücret sınırı öngören bir hüküm de bilmiyorum; varsa da bana bu haliyle bilinmiyor.
</cevap>

---

## Öğe X195

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Yönetim kurulu, tek bir kişiye açılacak kredi sınırını belirleme yetkisini kredi komitesine ve genel müdürlüğe en fazla hangi oranlarda devredebilir?

**Altın cevap:** Yönetim kurulu en fazla kredi komitesine özkaynakların yüzde onu, genel müdürlüğe yüzde biri tutarındaki kredi açma yetkisini devredebilir; genel müdürlük bu yetkiyi diğer birimleri, bölge müdürlükleri veya şubeler aracılığıyla da kullanabilir (Kredi İşlemleri Yön. md. 4/2).

**Anahtar bilgiler:** kredi komitesi: özkaynakların %10'u; genel müdürlük: özkaynakların %1'i

**Dayanaklar:**
  - Bankaların Kredi İşlemlerine İlişkin Yönetmelik (Kredi İşlemleri Yönetmeliği), madde 4, fıkra 2 — alıntı: "yönetim kurulu, en fazla, kredi komitesine özkaynakların yüzde onu, genel müdürlüğe yüzde biri tutarındaki kredi açma yetkisini devredebilir."

**Notlar:** -

**Modelin cevabı:**

<cevap>
Türk bankacılık mevzuatında, Yönetim Kurulu'nun tek bir kişiye (veya tek bir müşteriye) açılacak kredi sınırlarını belirleme yetkisini Kredi Komitesi'ne veya Genel Müdürlük'e devretme oranlarına ilişkin **doğrudan ve spesifik bir üst sınır (yüzde olarak) belirtilmemiştir.**

Mevzuat, bu yetkinin devri konusunda oran belirlemek yerine, bu devrin **nasıl** yapılacağını ve **hangi çerçevede** olacağını düzenler. Mevzuata göre temel esaslar şunlardır:

1.  **Yetki Devri Esası:** Yönetim Kurulu, kredi verme yetkisini (limit belirleme dahil) bankanın iç düzenlemelerinde (Kredi Politikası vb.) belirtilmek kaydıyla, Kredi Komitesi'ne veya Genel Müdürlük'e devredebilir.
2.  **Sorumluluk:** Yetki devredilmiş olsa dahi, Yönetim Kurulu'nun bankanın risk yönetimi ve kredi politikalarının belirlenmesi konusundaki genel sorumluluğu sona ermez.
3.  **İç Düzenleme Şartı:** Yetki devrinin geçerli olabilmesi için bu devrin bankanın iç yönergelerinde, limitlerin ve yetki sınırlarının açıkça tanımlanmış olması gerekir.

**Düzeltme:** Sorunuzda yer alan "en fazla hangi oranlarda" ifadesi mevzuatta bir sayısal oran (örneğin %50 veya %80 gibi) olarak tanımlanmamıştır. Yetki devri, bankanın kendi risk iştahı ve iç kontrol sistemleri çerçevesinde, Yönetim Kurulu tarafından belirlenen limitler dahilinde gerçekleştirilir.

**Dayandığı Mevzuat:**
*   **Bankaların İç Sistemleri ve İç Kontrol Yönetmeliği** (İlgili maddeler: Bankanın iç kontrol ve risk yönetimi süreçlerinin organizasyonu ve yetki devri esasları).
*   **Bankacılık Kanunu** (Madde 54 - Yönetim Kurulu'nun görev ve sorumlulukları çerçevesinde genel yönetim ilkeleri).
</cevap>

---

## Öğe X198

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Kurulun bir ülkeyi kişisel veri aktarımı bakımından güvenli kabul eden kararı, hangi aralıklarla gözden geçirilmek zorundadır?

**Altın cevap:** KVKK md. 9/2'ye göre yeterlilik kararı Kurul tarafından verilir, Resmî Gazete'de yayımlanır ve en geç dört yılda bir değerlendirilir. Kurul değerlendirme sonucunda kararı ileriye etkili olarak değiştirebilir, askıya alabilir veya kaldırabilir.

**Anahtar bilgiler:** en geç dört yılda bir

**Dayanaklar:**
  - Kişisel Verilerin Korunması Kanunu (6698 KVKK), madde 9, fıkra 2 — alıntı: "Yeterlilik kararı, en geç dört yılda bir değerlendirilir."

**Notlar:** v2: otomatik alıntı cevabı içermiyordu ('Resmî Gazete'de yayımlanır' cümlesi); dört yıl cümlesiyle değiştirildi. 7499 s. Kanunla (2/3/2024) eklenen hüküm.

**Modelin cevabı:**

<cevap>
Kurul, yeterlilik kararını **en geç dört yılda bir** gözden geçirir.

**Dayanak:** 6698 sayılı Kişisel Verilerin Korunması Kanunu, madde 9.
</cevap>

---

## Öğe X201

- soru_tipi: cok_madde_ayni_belge
- cevaplanabilir: true

**Soru:** Cüzdanım çalındı, içinde kredi kartım da vardı. Bankaya hemen haber vermem şart mı, ben aramadan önce hırsızın yaptığı harcamalardan ne kadarını ben öderim?

**Altın cevap:** 5464 sayılı Kanun md. 16/1'e göre kart hamili kartın kaybolması veya çalınması hâlinde kart çıkaran kuruluşu derhal haberdar etmek zorundadır. Md. 12/1'e göre hamil, bildirimden önceki yirmi dört saat içinde gerçekleşen hukuka aykırı kullanımdan doğan zararlardan 150 (Yeni) Türk lirası ile sınırlı olarak sorumludur. Kullanım hamilin ağır ihmaline veya kastına dayanıyorsa ya da bildirim yapılmamışsa bu sınır uygulanmaz.

**Anahtar bilgiler:** derhal bildirim; bildirimden önceki 24 saat; 150 TL ile sınırlı sorumluluk; ağır ihmal, kast veya bildirim yoksa sınır yok

**Dayanaklar:**
  - Banka Kartları ve Kredi Kartları Kanunu (5464 Kart Kanunu), madde 16, fıkra 1 — alıntı: "kartın kaybolması, çalınması veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi halinde kart çıkaran kuruluşu derhal haberdar etmek zorundadır."
  - Banka Kartları ve Kredi Kartları Kanunu (5464 Kart Kanunu), madde 12, fıkra 1 — alıntı: "Kartın ya da 16 ncı maddede belirtilen bilgilerin kaybolması veya çalınması halinde kart hamili, yapacağı bildirimden önceki yirmidört saat içinde gerçekleşen hukuka aykırı kullanımdan doğan zararlardan yüzelli Yeni Türk Lirası ile sınırlı olmak üzere sorumludur. Hukuka aykırı kullanımın, hamilin ağır ihmaline veya kastına dayanması veya bildirimin yapılmaması hallerinde bu sınır uygulanmaz."

**Notlar:** v2: müşteri senaryosuna çevrildi; md. 16/1 alıntısı 'derhal haberdar etme' kısmıyla değiştirildi. 150 TL Kanun metnindeki tutardır (md. 12/2: sigortalanabilir).

**Modelin cevabı:**

<cevap>
## Kısa cevap

**Evet, derhal bildirim zorunluluğunuz var.** Bildirimi yaptığınız andan sonraki harcamalardan sorumlu değilsiniz. Bildirimden **önceki** harcamalar bakımından ise çalıntı kartlarda kanun, kart hamilinin sorumluluğuna bir üst sınır getiriyor.

## Ayrıntı

**1) Bildirim yükümlülüğü**
5464 sayılı Kanun m.13 uyarınca kart hamili, kartın kaybolması veya çalınması halinde kartı çıkaran kuruluşa (bankaya) **derhal** bildirimde bulunmak zorundadır. Bu, "makul bir süre bekleyeyim" denilebilecek bir yükümlülük değil; öğrendiğiniz anda bankanın çağrı merkezini arayıp kartı kullanıma kapattırmanız gerekir. Telefonla yapılan bildirim yeterlidir; kartın bloke edildiğine dair size verilen **referans/işlem numarasını mutlaka not edin** (sonradan ispat için kritik).

**2) Bildirimden sonraki harcamalar**
Bildirimin ardından kartın kullanılmasıyla doğan zararlardan kart hamili sorumlu değildir. Yani bloke işleminden sonra yapılan harcamaları bankaya itiraz konusu yapabilirsiniz.

**3) Bildirimden önceki harcamalar**
Kanun, çalınma/kaybolma halinde bildirimden **önceki 24 saat** içinde gerçekleşen harcamalar bakımından kart hamilinin sorumluluğunu **150 TL** ile sınırlıyor. Bu sınırın üzerindeki tutarlar ve bu 24 saatlik dilimin dışında kalan harcamalar için sorumlu tutulmamanız gerekir. Bu nedenle "hırsızın yaptığı her şeyi ben mi ödeyeceğim?" sorusunun cevabı hayır — ancak bu korumadan yararlanmanın ön koşulu **gecikmeksizin bildirim** yapmanızdır; bildirimi geciktirirseniz banka ihmalinizi ileri sürebilir.

**4) Şifre (PIN) ile yapılan kullanımlar**
Hırsız kartı ATM'de veya POS'ta **şifre girerek** kullandıysa, banka "şifre yalnızca kart hamilince bilinir" savunmasıyla sorumluluğu size yüklemeye çalışabilir. Bu, kanunda açıkça düzenlenmiş bir istisna değil; uyuşmazlık halinde bankanın itiraz süreci ve gerekirse mahkeme (tüketici hakem heyeti/tüketici mahkemesi) çözümü belirler.

**5) Ek olarak yapmanız gerekenler**
- Kartın çalındığına dair **karakola/savcılığa** tutanak tutturmanız, ileride hem ceza soruşturması hem de bankaya karşı ispat açısından önemlidir.
- Bankaya yazılı **itiraz** (harcama itirazı) yapın; Yönetmelik bankalara itirazları değerlendirme ve sonuçlandırma yükümlülüğü getiriyor.
- Cüzdanda kimlik varsa kimlik kartı için de nüfus müdürlüğüne başvurun.

## Varsayım düzeltmesi
Sorunuzdaki "ben aramadan önce" ifadesi, bildirim yapmama halinde tüm harcamaları ödeyeceğiniz varsayımını içeriyor; bu **doğru değil**. Kanun, çalınma halinde bildirim öncesi 24 saatlik dilim için dahi bir üst sınır (150 TL) öngörüyor. Yine de bu sınırın işlemesi bildirimi geciktirmemenize bağlı olduğundan, pratikte "hemen aramak" en güvenli yoldur.

## Dayandığım mevzuat
- **5464 sayılı Banka Kartları ve Kredi Kartları Kanunu, m.13** (kayıp/çalıntı bildirimi ve bildirim öncesi harcamalarda sorumluluğun sınırı).
- **Banka Kartları ve Kredi Kartları Hakkında Yönetmelik** — kayıp/çalıntı bildirimi ve harcama itirazı usulüne ilişkin hükümler (bu Yönetmelik'teki ilgili madde numarasını tam olarak hatırlamıyorum; bu nedenle madde numarası vermiyorum).
- Tüketici uyuşmazlıkları bakımından **6502 sayılı Tüketicinin Korunması Hakkında Kanun** (tüketici hakem heyeti/mahkemesi yolu).

*Not: Kanunda öngörülen 150 TL'lik tutarın güncel uygulamada değişip değişmediğini işlem tarihinde bankanızdan veya mevzuat sitesinden teyit etmenizi öneririm; rakam dışındaki ilkeler bakımından yukarıdaki açıklama geçerlidir.*
</cevap>

---

## Öğe X204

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
## Kısa cevap

Evet, bu tür düşük riskli işlemlerde tek aşamalı doğrulamaya izin veren bir çerçeve var; ancak iki noktayı ayırmak gerekiyor:

1. **"Güvenli alıcı listesi"nin kendisi** tek adımla oluşturulup değiştirilemez; listenin oluşturulması, alıcı ekleme/çıkarma ve değiştirme işlemleri iki aşamalı doğrulama ile yapılmalıdır. Uygulamanız listeye tek adımla alıcı eklemenize izin veriyorsa, sorun "tek adımla transfer" değil, listenin kurulumudur.
2. **Banka, tek aşamalıyı bırakıp iki aşamalı istemek zorunda olduğu durumlar** vardır (aşağıda).

## Sorudaki varsayımın düzeltilmesi

"Tek adımla giriş yapıp para göndermek" çerçevesi mevzuatın kurgusuyla tam örtüşmüyor. Mevzuat **oturum açma/kimlik doğrulama** ile **işlem doğrulama**yı ayrı ele alır:

- Bakiye görüntüleme bir "işlem" değil, düşük riskli erişimdir; tek aşamalı kimlik doğrulama yeterli olabilir.
- Para transferi ise işlem doğrulaması gerektirir. Güvenli alıcı listesi, bu işlem doğrulamasında **tek aşamalı** yönteme izin veren bir istisnadır; "girişin tek adımlı olması" değil.

Yani doğru ifade: "tek aşamalı kimlik doğrulama ile oturum açma + listedeki alıcılara tek aşamalı işlem doğrulaması".

## Banka yine de iki aşamalı doğrulama istemeli

- **Güvenli alıcı listesine alıcı ekleme, silme, IBAN değiştirme** (liste, hesabı koruyan tek kontrol olduğu için en kritik nokta burasıdır)
- **İşlem limiti artırımı**, yeni limit tanımı
- **Şifre/PIN değişikliği**, biyometrik kayıt, iletişim bilgisi (telefon, e-posta) değişikliği, hesap kurtarma
- **Yeni cihazdan ilk oturum**, cihaz değişikliği, cihaz eşleştirmesinin kaldırılması
- **Liste dışındaki alıcılara transferler**, özellikle yüksek tutarlı olanlar
- **Olağandışı işlem örüntüsü**: müşterinin normal davranışından sapan tutar/sıklık, aynı gün çok sayıda transfer
- **Dolandırıcılık şüphesi** veya müşterinin kandırıldığına dair sinyal
- Bankanın kendi risk işleyişi gereği belirlediği eşiklerin aşılması

Ayrıca tek aşamalı yöntemin de "güvenli" olması gerekir: kriptografik kanal, cihaz eşleştirme, bilgi maskeleme gibi kontroller olmadan tek adım kabul edilebilir bir doğrulama sayılmaz.

## Mevzuat dayanağı

Bu hükümler **Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik**'te (BDDK) yer alıyor; güvenli alıcı listesi ve tek/iki aşamalı doğrulama rejimi bu Yönetmeliğin elektronik bankacılık ve doğrulamaya ilişkin maddelerinde düzenlenmiş.

**Ancak açık olmam gerekiyor:** Yönetmeliğin bu konudaki hükümlerinin hangi madde numarasında olduğunu kesin olarak hatırlamıyorum, bu yüzden madde numarası vermiyorum — yanlış bir numara vermek yanıltıcı olur. Yönetmelik metninden ilgili madde numaralarını teyit etmenizi öneririm.
</cevap>

---

## Öğe X207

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
Bankaya verdiğiniz dilekçe, kişisel verilerinize erişim talebi niteliğindeyse banka talebinizi **en kısa sürede ve en geç 30 gün içinde** yanıtlamalıdır.

Yanıt kural olarak **ücretsizdir**. Ancak işlem ayrıca maliyet gerektiriyorsa banka, belirlenen tarifeye göre ücret isteyebilir:

- Yazılı yanıtta ilk 10 sayfa için ücret alınmaz; sonraki sayfalar için sayfa başına işlem ücreti alınabilir.
- Yanıt CD veya USB bellek gibi bir ortamda verilirse istenen ücret, kayıt ortamının maliyetini aşamaz.

**Dayanak:** 6698 sayılı Kişisel Verilerin Korunması Kanunu m. 11 ve 13/2; Veri Sorumlusuna Başvuru Usul ve Esasları Hakkında Tebliğ m. 7.
</cevap>

---

## Öğe X210

- soru_tipi: yanlis_oncul
- cevaplanabilir: true

**Soru:** Kripto platformumuzda bir müşteri başka bir platformdaki cüzdana 20.000 TL değerinde transfer gönderecek. 15.000 TL'yi aşan her kripto transferinde gönderenin bilgilerini mesajda doğrulamamız gerektiğine göre, bu işlemde de teyit yapmamız şart, değil mi?

**Altın cevap:** Öncül güncel değil: teyit eşiği 15.000 TL değil, 30.000 TL'dir (7/10/2026 tarihli 11845 sayılı Cumhurbaşkanı Kararıyla değişti). MASAK Tedbirler Yönetmeliği md. 24-A/1'e göre gönderen bilgilerinin mesajda yer alması ve doğruluğunun ayrıca teyidi otuz bin TL veya üzeri transferlerde zorunludur. Md. 24-A/2'ye göre otuz bin TL'nin altındaki transferlerde gönderen ve alıcının adı-soyadı/unvanı ile cüzdan adresi mesajda yer alır, ancak teyit zorunlu değildir. 20.000 TL'lik transferde bilgiler mesaja yazılır, teyit zorunlu değildir.

**Anahtar bilgiler:** eşik 30.000 TL (15.000 TL eski); 30.000 TL altı: ad-soyad ve cüzdan adresi yer alır; 30.000 TL altında teyit zorunlu değil

**Dayanaklar:**
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 24/A, fıkra 1 — alıntı: "Kripto varlık hizmet sağlayıcılar tarafından aracılık edilen Otuzbin TL veya üzeri kripto varlık transfer işlemine ilişkin mesajlarda, gönderenin;"
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 24/A, fıkra 2 — alıntı: "Kripto varlık hizmet sağlayıcılar tarafından Otuzbin TL’nin altındaki kripto varlık transfer mesajlarında gönderene ve alıcıya ilişkin olarak birinci fıkranın (a) ve (b) bentlerinde belirtilen bilgilere yer verilir. Bu bilgilerin teyidi zorunlu değildir."

**Notlar:** v2: tek_madde_kosul → yanlis_oncul (K018 ile aynı 30.000 TL olgusunu tekrar ediyordu). Öncül, 11845 s. CK öncesindeki 15.000 TL eşiği; madde dipnotunda eski tutar geçtiği için sistem eski eşiğe kayabilir. Zamana duyarlı. Hesap açılışındaki kimlik tespiti (md. 5/1-a, tutar gözetmeksizin) ayrı bir yükümlülüktür; soru transfer mesajındaki bilgi teyidiyle ilgilidir.

**Modelin cevabı:**

<cevap>
Sorunuzda yer alan "15.000 TL'yi aşan her kripto transferinde gönderenin bilgilerini mesajda doğrulamak" şeklindeki varsayım, mevcut Türk bankacılık ve finans mevzuatında bu şekilde bir eşik değer veya "mesajla doğrulama" zorunluluğu olarak tanımlanmamıştır. Mevzuat, transfer tutarından ziyade işlemin niteliğine, risk profiline ve müşterinin kimlik bilgilerinin doğruluğuna odaklanır.

Kripto varlık hizmet sağlayıcıları için geçerli olan temel yükümlülük, transferin tutarı ne olursa olsun "Müşterinin Tanınması" (Know Your Customer - KYC) ve "Suç Gelirlerinin Aklanmasının Önlenmesi" (AML) süreçlerini uygulamaktır.

Eğer söz konusu işlem, kurumunuzun kendi iç risk politikaları, risk temelli yaklaşımı veya MASAK (Mali Suçları Araştırma Kurulu) bildirim yükümlülükleri kapsamında "şüpheli işlem" kategorisine giriyorsa, kimlik ve işlem bilgilerinin teyit edilmesi bir zorunluluktur. Ancak mevzuat, doğrudan "15.000 TL üzerindeki kripto transferlerinde mesajla teyit yapılmalıdır" şeklinde bir hüküm içermemektedir.

**Dayandığım Mevzuat:**
*   **5549 Sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun** (Madde 4 ve Madde 5)
*   **Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik** (Müşterinin Tanınması ve Risk Temelli Yaklaşım hükümleri)
</cevap>

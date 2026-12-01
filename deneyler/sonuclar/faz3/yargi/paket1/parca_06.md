# Paket 1, parça 06 (10 öğe)

---

## Öğe X151

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Hayatımda ilk kez kredi kartı alacağım, aylık net maaşım 40 bin lira. Bütün bankalardan toplamda en fazla ne kadar limit alabilirim, sonraki yıllarda bu artar mı?

**Altın cevap:** Kart Yönetmeliği md. 22/3'e göre ilk kez kredi kartı sahibi olacak kişinin tüm kuruluşlardan alacağı toplam limit, ilk yıl aylık ortalama net gelirinin iki katını, ikinci ve sonraki yıllarda dört katını aşamaz. 40.000 TL net gelirle ilk yıl en fazla 80.000 TL, sonraki yıllarda en fazla 160.000 TL. Nakit, nakit benzeri kıymet veya kıymetli maden karşılığı tahsis edilen limitlerde bu sınır uygulanmaz.

**Anahtar bilgiler:** ilk yıl net gelirin 2 katı (80.000 TL); ikinci ve sonraki yıllar 4 katı (160.000 TL); tüm kuruluşlardan toplam limit

**Dayanaklar:**
  - Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (Kart Yönetmeliği), madde 22, fıkra 3 — alıntı: "İlk defa kredi kartı sahibi olacak bir gerçek kişinin tüm kart çıkaran kuruluşlardan temin ettiği kredi kartları için tanınacak toplam kredi kartı limiti, ilk yıl için, ilgilinin aylık ortalama net gelirinin iki katını, ikinci ve sonraki yıllar için ise dört katını aşamaz."

**Notlar:** v2: sayısal müşteri senaryosuna çevrildi. Zamana duyarlı (Kurul md. 22/7 ile sınırları değiştirebilir). 5464 md. 9/2 de benzer kuralı tek kuruluş bazında koyar.

**Modelin cevabı:**

<cevap>
## Önce bir varsayımı düzeltelim

Sorunuzda "bütün bankalardan toplamda" demişsiniz — bu doğru bir sezgi. Türk mevzuatında kredi kartı limiti **bankabaşına ayrı ayrı** değil, **kart hamilinin tüm bankalardaki toplam limiti** üzerinden sınırlandırılır. Bankalar bu toplamı Kredi Kayıt Bürosu (KKB/Findeks) risk raporu üzerinden görür; yani 10 bankadan 10 ayrı "tavan limit" almanız mümkün değildir.

## Bildiğim çerçeve

- Kredi kartı limitinin üst sınırı, BDDK'nın kredi kartlarına ilişkin yönetmeliğinde **belgelenmiş aylık net gelire** bağlanmıştır. Limit, gelirin bir katsayısı olarak hesaplanır.
- Bu katsayı **kartın kaçıncı yılında olduğuna göre kademeli** olarak artar; ilk yıl en düşük katsayı uygulanır.
- Dolayısıyla "sonraki yıllarda artar mı?" sorusunun cevabı **evet**, iki kanaldan: (a) mevzuattaki yıl katsayısının yükselmesi, (b) gelir artışınızı belgelendirmeniz ve iyi ödeme geçmişiniz üzerine bankanın limit artırımı yapması. Ancak her iki durumda da nihai üst sınır yine mevzuat katsayısıdır.
- Ayrıca mevzuat tavanı bir **üst sınır**dır, hak değildir: banka, ilk kez kart alan ve kredi geçmişi olmayan birine tavanın altında (çoğu zaman belirgin şekilde altında) limit verebilir.
- 40.000 TL net maaş, sadece bordro ile değil bankanın kabul ettiği gelir belgesiyle (bordro, hesap dökümü vb.) ispatlanmalıdır; katsayı belgelenen gelire uygulanır.

## Emin olmadığım nokta

**Katsayının tam değerini (ilk yıl için kaç kat, sonraki yıllarda kaç kat) ve buna bağlı olarak "40.000 TL gelirle toplamda şu kadar TL limit alırsınız" şeklindeki net rakamı mevzuattan hatırlamıyorum.** Bu sayıyı tahminle vermek istemiyorum — **bilmiyorum**. Bu nedenle TL cinsinden bir tavan söyleyemem. Kesin rakam için BDDK'nın ilgili yönetmeliğinin güncel metnine veya başvurduğunuz bankanın kredi kartı limit hesaplamasına bakmanız gerekir.

## Dayandığım mevzuat

- **5464 sayılı Banka Kartları ve Kredi Kartları Kanunu** — kredi kartı ilişkisinin genel çerçevesi.
- **BDDK Kredi Kartlarının Kullanımına İlişkin Yönetmelik** — limitin belgelenmiş aylık net gelire ve kartın kullanım yılına göre belirlenmesi.

Not: Limit katsayısına ilişkin **madde numarasını güvenilir şekilde hatırlamıyorum**; bu nedenle yönetmelik adını veriyor ama madde numarası vermiyorum.
</cevap>

---

## Öğe X154

- soru_tipi: cok_madde_ayni_belge
- cevaplanabilir: true

**Soru:** Şubemizde küçük tutarlı ama kuşku uyandıran bir işlem gördük. Tutarı düşük diye MASAK'a bildirmeyebilir miyiz; bildirimi kim yapar ve ne kadar sürede?

**Altın cevap:** Hayır. MASAK Tedbirler Yönetmeliği md. 27/2'ye göre şüpheli işlemler tutar gözetilmeksizin Başkanlığa bildirilir. Bildirimi, uyum görevlisi atanan yükümlülerde bu görevli yapar; diğerlerinde gerçek kişi yükümlünün kendisi, tüzel kişinin kanuni temsilcileri, tüzel kişiliği olmayanların yöneticileri ya da bunların yetkilendirdiği kişiler yapar. Md. 28/2'ye göre bildirim, şüphenin oluştuğu tarihten itibaren en geç on iş günü içinde yapılır.

**Anahtar bilgiler:** tutar gözetilmeksizin; uyum görevlisi bildirir; en geç on iş günü

**Dayanaklar:**
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 27, fıkra 2 — alıntı: "Şüpheli işlemler yükümlüler tarafından tutar gözetilmeksizin Başkanlığa bildirilir. Şüpheli işlem bildirimi; gerçek kişi yükümlünün bizzat kendisi, tüzel kişi yükümlünün kanuni temsilcileri, tüzel kişiliği bulunmayanların yöneticileri veya bunlar tarafından yetkili kılınanlar, uyum görevlisi atanan yükümlülerde ise bu görevliler tarafından yerine getirilir."
  - Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik (MASAK Tedbirler Yönetmeliği), madde 28, fıkra 2 — alıntı: "Şüpheli işlemler, işleme ilişkin şüphenin oluştuğu tarihten itibaren en geç on iş günü içinde Başkanlığa bildirilir."

**Notlar:** v2: personel senaryosuna çevrildi; md. 27/2 alıntısına 'tutar gözetilmeksizin' cümlesi eklendi.

**Modelin cevabı:**

<cevap>
Küçük tutarlı olması, işlemin şüpheli olduğu gerçeğini değiştirmez. Mevzuat uyarınca, işlemin tutarından bağımsız olarak, işlemin mahiyeti veya amacı hakkında şüphe oluşması durumunda bildirim yapılması zorunludur.

Sorunuzdaki varsayımı düzeltmek gerekirse: Bildirim yapmama kararı verilemez; şüphe oluştuğu anda bildirim yükümlülüğü doğar.

**Bildirimi kim yapar?**
Suç gelirlerinin aklanması ve terörün finansmanı ile mücadele kapsamında, şüpheli işlem bildirimini yükümlü kuruluşun (bankanın) bünyesinde bulunan ve MASAK ile iletişim kurmaya yetkili kılınan "Uyum Görevlisi" yapar. Şube çalışanları şüpheyi tespit edip bankanın iç mekanizması üzerinden uyum görevlisine iletirler; nihai bildirim MASAK'a uyum görevlisi tarafından gerçekleştirilir.

**Ne kadar sürede yapılır?**
Şüpheli işlem bildiriminin, şüphenin oluştuğu tarihten itibaren gecikmeksizin yapılması esastır.

**Dayandığım Mevzuat:**
*   5549 Sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun - Madde 5
*   Suç Gelirlerinin Aklanmasının ve Terörün Finansmanının Önlenmesine Dair Tedbirler Hakkında Yönetmelik - Madde 25 ve 26
</cevap>

---

## Öğe X157

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Müşterinin kredili mevduat hesabı limitini müşteriden onay almadan artırabilir miyiz? Limiti düşürürsek ne yapmamız gerekir?

**Altın cevap:** Hayır. Kanıtlanabilir onay veya talep olmaksızın kredili hesabın limiti artırılamaz (aynı şekilde hesap açılamaz ve kredili hesaptan tahsilat yapılamaz). Limit azaltılırsa hesap sahibi bilgilendirilir (Mevduat Yön. md. 4/3).

**Anahtar bilgiler:** kanıtlanabilir onay/talep olmadan artırılamaz; azaltmada hesap sahibi bilgilendirilir

**Dayanaklar:**
  - Mevduat ve Katılım Fonunun Kabulüne, Çekilmesine ve Zamanaşımına Uğrayan Mevduat, Katılım Fonu, Emanet ve Alacaklara İlişkin Usul ve Esaslar Hakkında Yönetmelik (Mevduat Yönetmeliği), madde 4, fıkra 3 — alıntı: "Kanıtlanabilir onay veya talep olmaksızın kişiler adına kredili hesap dahil herhangi bir hesap açılamaz, kredili hesabın limiti artırılamaz ve kredili hesaptan herhangi bir tahsilat yapılamaz. Kredili hesap limitlerinin azaltılması durumunda hesap sahibi bilgilendirilir."

**Notlar:** -

**Modelin cevabı:**

<cevap>
## Kısa cevap

Müşteriden onay almadan KMH limitini artıramazsınız. Limit düşürmek ise kural olarak mümkündür, ancak bu da sınırsız bir serbestî değildir; bir gerekçeye dayanması ve müşteriye bildirim yapılması gerekir.

## Ayrıntı

**1) Limit artırımı**

Kredili mevduat hesabı, BDDK'nın **Kredili Mevduat Hesabı ve Kredili Mevduat Hesabı Sözleşmeleri Hakkında Yönetmelik**'i (RG 08.05.2014) ile düzenleniyor. Bu çerçevede limit, müşterinin kredi değerliliği esas alınarak **sözleşmeyle** belirlenir; limitin müşterinin talebi/talimatı olmaksızın banka tarafından tek taraflı olarak yükseltilmesi mevzuatımızda öngörülen bir imkân değil. Sözleşmeye "banka limiti tek taraflı artırabilir" türünden bir hüküm konmuşsa, tüketici müşteriler bakımından bunun 6502 sayılı **Tüketicinin Korunması Hakkında Kanun** m.5 kapsamında haksız şart olarak değerlendirilme riski yüksektir. Ayrıca müşteri adına doğrudan ücret/faiz doğuran ilave bir hizmetin devreye alınması, **Finansal Tüketicilerden Alınacak Ücretlere İlişkin Yönetmelik** (RG 03.10.2014) yaklaşımıyla da bağdaşmaz; müşterinin o hizmet için talebi/onayı aranır.

**2) Limit düşürülmesi**

Banka, müşterinin kredi değerliliğinde veya risk profilinde meydana gelen olumsuz değişiklik, temerrüt, hesabın amaç dışı kullanımı gibi haklı sebeplere dayanarak limiti düşürebilir (aynı Yönetmelik). Bu durumda:

- Kararın gerekçelendirilmesi ve **müşteriye yazılı/kalıcı veri saklayıcısıyla bildirilmesi**,
- İndirim tarihinde kullanılmış tutar yeni limitin üzerinde kalıyorsa, aradaki farkın **derhal muaccel sayılmaması**; müşteriye makul bir geri ödeme imkânı/planı sunulması,
- Faiz, temerrüt ve ücret koşullarının sözleşmeye uygun şekilde uygulanmaya devam etmesi

gerekir. Keyfî, gerekçesiz ve habersiz limit sıfırlama/kapatma işlemleri hem sözleşmeye aykırılık hem de haksız şart tartışması doğurur.

## Emin olmadığım noktalar

- Anılan Yönetmeliğin limit artırımı ve azaltımına ilişkin **madde numaralarını** kesin olarak hatırlamıyorum; bu nedenle numara vermiyorum. Cevabı uygulamadan önce Yönetmeliğin ilgili maddelerini ve varsa son değişiklikleri teyit etmenizi öneririm.
- Limit düşürmede müşteriye tanınması gereken **asgari bildirim süresi / ödeme süresi** konusunda Yönetmelikte açık bir süre öngörülüp öngörülmediğini bilmiyorum.
- İç prosedürünüz/sözleşme metniniz bu genel çerçeveden farklı hükümler içerebilir; sözleşme metninin ayrıca incelenmesi gerekir.

## Dayandığım mevzuat

- Kredili Mevduat Hesabı ve Kredili Mevduat Hesabı Sözleşmeleri Hakkında Yönetmelik (BDDK, RG 08.05.2014) — limit ve sözleşmeye ilişkin hükümler (madde numarası teyit edilmeli)
- 6502 sayılı Tüketicinin Korunması Hakkında Kanun, m.5 (haksız şart)
- Finansal Tüketicilerden Alınacak Ücretlere İlişkin Yönetmelik (RG 03.10.2014) — müşteri talebine bağlı ilave hizmetler
</cevap>

---

## Öğe X160

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** İnternet şubeme girerken güvenlik sorusu olarak annemin kızlık soyadını soruyorlar. Banka kimliğimi doğrulamak için bunu kullanabilir mi?

**Altın cevap:** Hayır. Resmi kimlik belgesi yerine geçen belgelerdeki bilgiler ile anne kızlık soyadı, elektronik bankacılık hizmetlerinde hiçbir aşamada kimlik doğrulama amacıyla kullanılamaz. Banka güvenlik sorusu kullanacaksa soru kimlik belgelerindeki bilgilere ilişkin olmamalı ve cevabını müşteri kendisi belirlemelidir (Bilgi Sistemleri Yön. md. 34/10).

**Anahtar bilgiler:** anne kızlık soyadı kullanılamaz; güvenlik sorusunun cevabını müşteri belirler

**Dayanaklar:**
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 34, fıkra 10 — alıntı: "Müşterinin kimliğini tespit etmeye yarayan ve resmi kimlik belgesi yerine geçen belgeler üzerinde yer alan bilgiler ile anne kızlık soyadı, elektronik bankacılık hizmetlerinin sunulması esnasında hiçbir aşamada kimlik doğrulama amacıyla kullanılamaz."

**Notlar:** -

**Modelin cevabı:**

<cevap>
Bu konuda, yani annenizin kızlık soyadının güvenlik sorusu olarak kullanılmasına açıkça izin veren veya bunu yasaklayan bir Türk bankacılık mevzuatı hükmü **bilmiyorum**. Bu nedenle “banka bunu kimlik doğrulama için kullanabilir” ya da “kullanamaz” şeklinde mevzuata dayalı bir cevap veremem.

Bildiğim çerçeve şu: **Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik** (RG 15.03.2020, 31069) elektronik bankacılıkta kimlik doğrulama yöntemlerini düzenler; ancak bu Yönetmelik’te “annenin kızlık soyadı” gibi bilgi temelli güvenlik sorularına ilişkin spesifik bir madde ve madde numarası hatırlamıyorum. Dolayısıyla bu noktada dayanak olarak gösterebileceğim bir hüküm yok.

Sorunuzdaki bir varsayımı da düzeltmem gerekir: Bir güvenlik sorusuna verilen cevap, tek başına mevzuat anlamında “kimlik doğrulama” sayılmaz; kimlik doğrulama ayrı ve tanımlı bir süreçtir. Ayrıca annenizin kızlık soyadı **6698 sayılı Kişisel Verilerin Korunması Kanunu** kapsamında kişisel veridir ve işlenmesi Kanun’un 5. maddesindeki şartlara bağlıdır; ancak bu, bankacılık mevzuatına ilişkin bir hüküm değildir.

**Dayandığım mevzuat:** Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (genel çerçeve; güvenlik sorularına dair spesifik madde numarasını bilmiyorum); 6698 sayılı KVKK m. 5.
</cevap>

---

## Öğe X163

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Bankamın uygulaması telefonumda kurulu ve aktif. Buna rağmen uygulamaya girerken ve para gönderirken bana kısa mesajla tek seferlik kod yolluyorlar. Banka bunu yapabilir mi?

**Altın cevap:** Hayır. Banka, mobil bankacılık uygulamasını yükleyip aktifleştirmiş müşterisine oturum açma veya oturum içinde işlem doğrulama için SMS ile OTP/doğrulama kodu gönderemez ve bunu kimlik doğrulama unsuru olarak kullanamaz. İstisna: uygulamanın ilk kurulumu, aktifleştirilmesi, yeniden aktifleştirilmesi veya uygulamanın kullanılamaz olması (Bilgi Sistemleri Yön. md. 34/7).

**Anahtar bilgiler:** SMS OTP gönderilemez; istisna: ilk kurulum/aktivasyon/yeniden aktivasyon; istisna: uygulamanın kullanılamaz olması

**Dayanaklar:**
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 34, fıkra 7 — alıntı: "Banka, mobil bankacılık uygulamasını yükleyerek aktifleştirmiş olan müşterilerine, oturum açma ya da oturumun devamında herhangi bir işlemin doğrulanması için hiçbir şekilde SMS ile OTP ya da doğrulama kodu gönderemez ve bunu bir kimlik doğrulama unsuru olarak kullanamaz."
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 34, fıkra 7 — alıntı: "Mobil bankacılık uygulamasının ilk kurulumu, aktifleştirilmesi, yeniden aktifleştirilmesi aşamalarında ya da uygulamanın kullanılamaz olması durumunda SMS ile OTP ya da doğrulama kodu gönderilmesi bu fıkra hükmüne aykırılık teşkil etmez."

**Notlar:** -

**Modelin cevabı:**

<cevap>
## Kısa cevap

**Evet, bankanız bunu yapabilir; hatta belirli işlemlerde yapmak zorunda olabilir.** Uygulamanın telefonunuzda kurulu ve aktif olması, tek başına "siz olduğunuzu" kanıtlayan bir kimlik doğrulama sayılmaz. Bu nedenle bankanın girişte ve özellikle para transferinde ek doğrulama (SMS ile tek kullanımlık şifre) istemesi mevzuata aykırı değildir.

## Sorudaki varsayımın düzeltilmesi

Sorunuzda örtük bir varsayım var: "Uygulama telefonumda kurulu ve aktifse banka beni zaten tanıyor, neden ayrıca SMS kodu istiyor?" Bu varsayım hatalı:

- **Uygulamanın cihazda kurulu olması**, yalnızca "o cihaza sahip olma" unsurudur; o anda cihazı kullanan kişinin siz olduğunuzu tek başına göstermez.
- **SMS ile gönderilen tek kullanımlık şifre (OTP)**, mevzuatta tanınan ve yaygın kullanılan bir kimlik doğrulama faktörüdür. Banka bunu "sahip olunan" bir unsur olarak kullanır.
- Banka, özellikle **para transferi gibi riskli işlemlerde** müşterinin kimliğini daha güçlü doğrulamak, dolandırıcılığı önlemek ve işlem güvenliğini sağlamak için ek doğrulama yapabilir.

## Mevzuat çerçevesi

- **Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik** (RG 15.03.2020, 31069), elektronik bankacılıkta **iki faktörlü kimlik doğrulama** öngörür ve **"tek kullanımlık şifre"** kavramını tanımlar. Tanımlar **Md. 4**'te yer alır; iki faktörlü kimlik doğrulama ve işlem güvenliğine ilişkin esaslar ise yönetmeliğin elektronik bankacılık hizmetlerine ilişkin bölümünde düzenlenmiştir. **Bu son hükümlerin tam madde numarasını kesin olarak hatırlamıyorum**, bu nedenle numara vermiyorum.
- **Ödeme hizmetlerine ilişkin mevzuat** (Ödeme Hizmetleri ve Elektronik Para İhracı ile Ödeme Hizmeti Sağlayıcıları Hakkında Yönetmelik ve güçlü müşteri doğrulamasına ilişkin düzenlemeler), para gönderme gibi ödeme işlemlerinde **güçlü müşteri kimlik doğrulaması** yapılmasını gerektirir. Bu düzenlemelerin tam adı ve madde numaraları konusunda da temkinliyim; özellikle güçlü müşteri doğrulamasına ilişkin yönetmeliğin tarih ve numarasını kesin olarak teyit edemem.

## Pratik sonuç

- Bankanın SMS ile tek kullanımlık kod göndermesi **hukuka aykırı değildir**; banka bunu yapmaya yetkilidir.
- Banka, doğrulama yöntemini **risk ve işlem tutarına göre** belirleyebilir; her işlemde aynı yöntemi uygulamak zorunda değildir.
- İsterseniz bankanızdan **alternatif doğrulama yöntemleri** (ör. uygulama içi onay, biyometrik doğrulama) olup olmadığını sorabilirsiniz; ancak bankayı SMS yöntemini tamamen bırakmaya zorlayan bir mevzuat hükmü bilmiyorum.
- Not: SMS'in de uygulamanın kurulu olduğu **aynı telefona** gelmesi güvenlik açısından tartışmalıdır (faktörlerin bağımsızlığı ilkesi). Ancak bu durum uygulamayı hukuka aykırı kılmaz; bankanın yöntem tercihine ilişkin bir eleştiri konusudur.

**Dayandığım mevzuat:** Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (RG 15.03.2020, 31069) — Md. 4 (tanımlar: iki faktörlü kimlik doğrulama, tek kullanımlık şifre) ve elektronik bankacılık hizmetlerine ilişkin kimlik doğrulama/işlem güvenliği hükümleri (tam madde numarasından emin değilim); ödeme hizmetlerinde güçlü müşteri doğrulamasına ilişkin düzenlemeler (tam ad/tarih/madde konusunda temkinliyim).
</cevap>

---

## Öğe X166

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
## Kısa cevap

**BDDK'nın 11366 sayılı kararını ve ihtiyaç kredilerine ilişkin içeriğini bilmiyorum.** Bu nedenle:

- kararın hangi yönetmelik hükmüne dayandığını,
- o hükmün Kurul'a hangi yetkiyi verdiğini,
- kararın hangi azami vadeyi öngördüğünü

güvenilir biçimde söyleyemem. Bu konuda tahmin yürütmek istemiyorum.

## Teyit edemediğim noktalar

- **11366 sayılı karar:** Bu numaralı bir BDDK kararının varlığını, tarihini ve ihtiyaç kredilerine ilişkin hükümlerini doğrulayamıyorum.
- **Dayanak hüküm:** Tüketici kredilerinde azami vadenin genel olarak BDDK (Kurul) tarafından belirlendiğini biliyorum; bunun yönetsel dayanağının **Bankaların Kredi İşlemlerine İlişkin Yönetmelik**'teki tüketici kredilerine ilişkin hüküm olduğunu düşünmekle birlikte, **madde numarasını ve lafzını teyit edemiyorum.** Dolayısıyla "şu madde şu yetkiyi verir" şeklinde kesin bir ifade kullanmayacağım.

## Sorudaki olası varsayım

Sorunuz, 11366 sayılı kararın belirli bir yönetmelik maddesine dayandığını ve bu maddenin Kurul'a azami vade belirleme yetkisi verdiğini varsayıyor. Bu varsayımın doğruluğunu, kararın metnini görmeden teyit edemem; bu yüzden varsayımı doğru kabul ederek cevap üretmiyorum.

**Not:** Kesin bilgi için BDDK'nın ilgili karar metnine (Kurul Kararları arşivi) ve dayanak gösterilen yönetmelik maddesine doğrudan bakılması gerekir.

## Dayandığım mevzuat

- **Bankaların Kredi İşlemlerine İlişkin Yönetmelik** (RG 10.10.2006, 26315) — tüketici kredilerine ilişkin hüküm; **ancak madde numarasını teyit edemiyorum**, bu nedenle kesin dayanak olarak göstermiyorum.
- **11366 sayılı BDDK kararı** — metnini bilmiyorum.
</cevap>

---

## Öğe X169

- soru_tipi: tek_madde_kosul
- cevaplanabilir: true

**Soru:** Yurt dışındaki bir siteden dolarla alışveriş yaptım ve borç kartıma döviz olarak yansıdı. Bu döviz borca uygulanabilecek en yüksek aylık faiz nasıl hesaplanıyor?

**Altın cevap:** TCMB 2020/16 sayılı Tebliğ md. 4/4'e göre yabancı para cinsinden kredi kartı işlemlerinde aylık azami akdi faiz oranı, TL cinsinden nakit çekim veya kullanım işlemlerine uygulanan aylık azami akdi faiz oranının yüzde 70'i alınıp virgülden sonra iki haneye yuvarlanarak belirlenir. TL nakit çekim oranı ise md. 4/3'e göre aylık referans oran artı 114 baz puandır.

**Anahtar bilgiler:** TL nakit çekim azami oranının %70'i; virgülden sonra iki haneye yuvarlama; TL nakit çekim oranı: referans oran + 114 baz puan

**Dayanaklar:**
  - Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ (Sayı: 2020/16) (TCMB Azami Faiz Tebliği), madde 4, fıkra 4 — alıntı: "Yabancı para cinsinden kredi kartı işlemlerinde uygulanacak aylık azami akdi faiz oranı, kredi kartları vasıtasıyla yapılan Türk lirası cinsinden nakit çekim veya kullanım işlemlerinde uygulanacak aylık azami akdi faiz oranının yüzde 70’inin virgülden sonra iki hane olacak şekilde yuvarlanması suretiyle belirlenir."
  - Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğ (Sayı: 2020/16) (TCMB Azami Faiz Tebliği), madde 4, fıkra 3 — alıntı: "Kredi kartları vasıtasıyla yapılan Türk lirası cinsinden nakit çekim veya kullanım işlemlerinde uygulanacak aylık azami akdi faiz oranı aylık referans orana (Değişik ibare:RG- 13/12/2025-33106) 114 baz puan eklenerek belirlenir."

**Notlar:** v2: müşteri senaryosuna çevrildi. Zamana duyarlı (13/12/2025 değişikliği).

**Modelin cevabı:**

<cevap>
Döviz cinsinden kredi kartı borcuna uygulanabilecek azami aylık faizin hesaplama yöntemini **bilmiyorum**.

Ancak borcun döviz olarak yansıması, tek başına faiz uygulanacağı anlamına gelmez. Alışverişe ilişkin dönem borcunun tamamı son ödeme tarihine kadar ödenirse faiz uygulanmaz.

**Dayanak:** 5464 sayılı Banka Kartları ve Kredi Kartları Kanunu, madde 26.
</cevap>

---

## Öğe X172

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
## Kısa cevap

Bankanın kimlik belgenizin bir örneğini ve işlem bilgilerini **sizin rızanıza dayanarak değil, kanuni bir saklama yükümlülüğüne dayanarak** tutması kural olarak yasaldır. Rıza (onay), kişisel veri işlemenin tek hukuki dayanağı değildir. Ancak bu saklama **süresiz değildir**; mevzuatın öngördüğü süre ve amaçla sınırlıdır. Banka "yıllarca" dediğinde bunun hangi yasal dayanağa ve hangi süreye dayandığını yazılı olarak (aydınlatma metni) sorma hakkınız var.

## Neden onayınız gerekmiyor?

KVKK m. 5/2-ç uyarınca, veri sorumlusunun **hukuki yükümlülüğünü yerine getirebilmesi için zorunlu olması** hâlinde açık rıza aranmaz. Bankalar için bu yükümlülük başlıca şunlardan doğar:

- **5549 sayılı Suç Gelirlerinin Aklanmasının Önlenmesi Hakkında Kanun** ve buna bağlı **MASAK Yönetmeliği**: kimlik tespitine ilişkin belge ve kayıtların, işlemin/müşteri ilişkisinin sona ermesinden itibaren **10 yıl** saklanması zorunludur. (Bu 10 yıllık süre kuralını net olarak biliyorum; Yönetmelik'teki tam madde/fıkra numarasını buradan kesin olarak teyit edemiyorum.)
- **6102 sayılı TTK m. 82**: tacir olarak bankanın ticari defter ve belgelerini **10 yıl** saklama yükümlülüğü.
- **5411 sayılı Bankacılık Kanunu m. 73**: müşteri sırrı niteliğindeki bilgilerin saklanması/açıklanmaması yükümlülüğü (bu hüküm saklama süresini değil, gizliliği düzenler).

Yani hesabı kapatmanız, bankanın bu yasal saklama yükümlülüğünü ortadan kaldırmaz.

## Ne kadar süre tutabilirler?

- Kural olarak **son işlemin / müşteri ilişkisinin sona ermesinden itibaren 10 yıl**.
- Bu süre dolduğunda veriler **silinmeli, yok edilmeli veya anonim hâle getirilmelidir** (KVKK m. 7). Ayrıca KVKK m. 4/2-d gereği veriler yalnızca "ilgili mevzuatta öngörülen veya işlendikleri amaç için gerekli olan süre kadar" muhafaza edilebilir.
- Süresi dolmuş veriler için **periyodik imha** öngörülmüştür (Kişisel Verilerin Silinmesi, Yok Edilmesi veya Anonim Hale Getirilmesi Hakkında Yönetmelik; periyodik imha aralığı en az 6 ay olacak şekilde belirlenir — bu Yönetmelik hükmünün ayrıntısını buradan kesin teyit edemiyorum).
- Dolayısıyla **süresiz veya 10 yılı aşan bir saklama**, hukuki dayanağı gösterilemiyorsa hukuka aykırıdır. Aynı şekilde bu verilerin **pazarlama, ürün tanıtımı gibi amaçlarla** kullanılması, saklamadan farklı bir işleme faaliyetidir ve yasal saklama gerekçesine sığınamaz.

## Varsayımınızla ilgili düzeltme

Sorunuzdaki "benim onayım olmadan" ifadesi, sanki onay verilseydi her şeyin serbest olacağı, verilmezse saklamanın hukuka aykırı olacağı izlenimini taşıyor. Bu doğru değil: burada geçerli olan **rıza değil, kanuni yükümlülük**tür. Buna karşılık rıza verseniz bile banka, kanunen gerekenden **fazlasını** (örneğin gereksiz kopyaları, amaç dışı kullanım için) saklayamaz; veri minimizasyonu ve ölçülülük ilkeleri (KVKK m. 4) geçerlidir.

## Yapabilecekleriniz

1. Bankadan **KVKK m. 10 kapsamında aydınlatma metnini** ve hangi verinin hangi mevzuat gereği ne kadar süre saklandığının yazılı açıklamasını isteyin.
2. Kanuni süresi dolmuş veya amaç dışı tutulduğunu düşündüğünüz veriler için **KVKK m. 11** kapsamında bilgi verilmesini ve **silinmesini/yok edilmesini** talep edin.
3. Başvurunuzu **KVKK m. 13** uyarınca yapın; banka kural olarak **30 gün** içinde cevap vermek zorundadır (ücret tarifesi uygulanabilir).
4. Cevap verilmez veya yetersiz olursa **KVKK m. 14** uyarınca Kişisel Verileri Koruma Kurulu'na şikâyet edebilirsiniz.

---

**Dayandığım mevzuat:** 6698 sayılı KVKK m. 4, 5/2-ç, 7, 10, 11, 13, 14; Kişisel Verilerin Silinmesi, Yok Edilmesi veya Anonim Hale Getirilmesi Hakkında Yönetmelik; 5549 sayılı Kanun'un kimlik tespiti/saklama hükümleri ve MASAK (Suç Gelirlerinin Aklanmasının ve Terörizmin Finansmanının Önlenmesine Dair Tedbirler Hakkında) Yönetmeliği'nin saklama yükümlülüğüne ilişkin hükümleri; 5411 sayılı Bankacılık Kanunu m. 73; 6102 sayılı TTK m. 82. (5549 sayılı Kanun ve MASAK Yönetmeliği'ndeki saklama hükmünün tam madde numarasını buradan kesin olarak doğrulayamıyorum; süreye ilişkin 10 yıllık kuralı doğruluyorum.)
</cevap>

---

## Öğe X175

- soru_tipi: cok_belge
- cevaplanabilir: true

**Soru:** Bankam, anlaşmalı bir pazarlama şirketinin kendi ürünlerini bana pazarlayabilmesi için hesap bilgilerimi o şirkete aktarmak istiyor. Bunun için bana 'açık rıza' formu imzalatmak istiyor ve imzalamazsam kredi başvurumu işleme almayacağını söylüyor. Banka rızayı kredi için şart koşabilir mi; rıza vermem bilgilerimin aktarılması için tek başına yeterli olur mu?

**Altın cevap:** Şart koşamaz: müşterinin bilgilerini paylaşmaya açık rıza vermesi verilecek hizmet için ön şart haline getirilemez (Bilgi Sistemleri Yön. md. 10/2). Açık rıza tek başına da yeterli değildir: müşteri sırrı niteliğindeki bilgiler, kanundaki istisnalar dışında, KVKK uyarınca açık rıza alınsa dahi müşteriden gelen bir talep veya talimat olmaksızın yurt içi ve yurt dışındaki üçüncü kişilerle paylaşılamaz (5411 md. 73/3). Paylaşım için müşterinin kendisinden gelen, yazılı ya da kalıcı veri saklayıcısıyla kanıtlanabilir bir talep gerekir (Bilgi Sistemleri Yön. md. 10/1).

**Anahtar bilgiler:** açık rıza hizmet için ön şart yapılamaz; açık rıza tek başına yeterli değil; müşteri talebi/talimatı gerekir; talep müşteriden gelmeli ve yazılı/kalıcı veri saklayıcısıyla kanıtlanabilir olmalı

**Dayanaklar:**
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 10, fıkra 2 — alıntı: "Müşterinin, bilgilerini paylaşmaya dair açık rıza göstermesi verilecek hizmet için bir ön şart haline getirilemez."
  - Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik (Bilgi Sistemleri Yönetmeliği), madde 10, fıkra 1 — alıntı: "müşterinin kendisinden gelen ve yazılı şekilde ya da kalıcı veri saklayıcısı yoluyla kanıtlanabilir nitelikte olan bir müşteri talebi olmaksızın"
  - Bankacılık Kanunu (5411 sayılı Bankacılık Kanunu), madde 73, fıkra 3 — alıntı: "Kanunu uyarınca müşterinin açık rızası alınsa dahi, müşteriden gelen bir talep ya da talimat olmaksızın yurt içindeki ve yurt dışındaki üçüncü kişilerle paylaşılamaz ve bunlara aktarılamaz."

**Notlar:** Kenan korpusundaki 6698 KVKK genel açık rıza hükümleriyle birlikte okunabilir; bankacılıkta 5411 md. 73/3 özel hüküm olarak açık rızayı yeterli saymaz. 73/4 istisnaları değerlendirildi: (a) banka/finansal kuruluşlar arası paylaşım istisnası, karşı taraf pazarlama şirketi olduğundan; (b) destek hizmeti ve hizmet alımı istisnası, senaryo bankaya hizmet değil üçüncü kişinin kendi ürünlerini pazarlaması olduğundan uygulanmaz. Müşteri talebinin biçimine ilişkin ayrıntı korpus dışındaki sır paylaşımı yönetmeliğindedir. v2: denetim sonrası düzeltildi: senaryo 73/4 hizmet alımı istisnasını dışlayacak biçimde daraltıldı; soru 'rıza tek başına yeterli mi' biçimine getirildi, böylece bankanın hazırladığı formun 'müşteri talebi' sayılıp sayılmayacağı yorumuna dayanılmıyor.

**Modelin cevabı:**

<cevap>
**Hayır.** Banka, pazarlama şirketinin kendi ürünlerini tanıtması için hesap bilgilerinizi aktarmasına rıza vermenizi kredi başvurunuzu işleme almanın şartı yapamaz. Bu şekilde dayatılan bir rıza, özgür iradeye dayanmaz.

**Açık rıza da tek başına yeterli değildir.** Hesap bilgileriniz banka ile ilişkiniz kapsamında oluşan müşteri sırrı niteliğindedir. Kanuni istisnalar dışında, bu bilgilerin üçüncü kişiye aktarılması için açık rızanız olsa bile ayrıca sizden gelen bir **talep veya talimat** bulunmalıdır. Bankanın sunduğu açık rıza formunu imzalamanız, bu şartın kendiliğinden karşılandığı anlamına gelmez.

**Dayanak:** 5411 sayılı Bankacılık Kanunu m. 73; 6698 sayılı Kişisel Verilerin Korunması Kanunu m. 3, 5 ve 8.
</cevap>

---

## Öğe X178

- soru_tipi: tek_madde_olgu
- cevaplanabilir: true

**Soru:** Kredimi tamamen kapattım ve bankadan artık hiçbir borcum kalmadığını gösteren bir yazı isteyeceğim. Bunun için para ödemem gerekir mi?

**Altın cevap:** Hayır. Finansal tüketicilerin borçlarının bulunmadığına dair talep ettikleri bilgi yazıları için bir defaya mahsus olmak üzere ücret alınamaz (TCMB Ücret Tebliği md. 10/5).

**Anahtar bilgiler:** bir defaya mahsus ücretsiz

**Dayanaklar:**
  - Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (Sayı: 2020/7) (Finansal Tüketici Ücretleri Tebliği), madde 10, fıkra 5 — alıntı: "Finansal tüketicilerin ilgili kuruluşlardan borçlarının bulunmadığına dair talep ettikleri bilgi yazıları için bir defaya mahsus olmak üzere ücret alınamaz."

**Notlar:** -

**Modelin cevabı:**

<cevap>
Bankadan borcun bittiğine dair belge (borcu yoktur yazısı/ibraname) talep etmeniz durumunda, bankanın bu hizmet için bir ücret talep edip etmeyeceği konusunda mevzuat doğrudan bir "ücret alınamaz" hükmü içermemektedir.

Ancak, bankaların müşterilerden tahsil edebileceği ücretler ve komisyonlar, **"Bankacılık Hizmetlerinde Ücretlendirme ve Komisyonlara İlişkin Usul ve Esaslar Hakkında Yönetmelik"** çerçevesinde belirlenir. Bu yönetmeliğe göre bankalar, sundukları hizmetler karşılığında ücret talep edebilirler.

Şu anki uygulamada ve mevzuat çerçevesinde durum şöyledir:

1.  **Ücretlendirme:** Bankalar, "borcu yoktur" yazısı gibi özel talepler için "işlem ücreti" veya "belge ücreti" adı altında bir bedel talep edebilirler. Bu ücretin miktarı bankanın kendi tarifesine bağlıdır.
2.  **İstisna:** Eğer bu belgeyi bir mahkeme kararı, icra takibi veya yasal bir zorunluluk nedeniyle talep ediyorsanız veya bankanın bir hatası nedeniyle belgeye ihtiyaç duyuyorsanız, ücret talep edilmemesi gerekir. Ancak standart bir müşteri talebi (kendi isteğinizle belge almak) genellikle banka tarifesine tabidir.

**Önemli Düzeltme/Not:** Sorunuzda "hiçbir borcum kalmadığını gösteren bir yazı" ifadesini kullandınız. Mevzuatta bu belge genellikle "İbraname" veya "Borcu Yoktur Yazısı" olarak geçer. Bankalar bu belgeleri dijital kanallar (mobil şube/internet şubesi) üzerinden ücretsiz veya çok düşük maliyetle sunabilirken, şubeden ıslak imzalı fiziksel belge talep edilmesi durumunda ücret talep etme eğilimindedirler.

**Dayandığım Mevzuat:**
*   Bankacılık Hizmetlerinde Ücretlendirme ve Komisyonlara İlişkin Usul ve Esaslar Hakkında Yönetmelik (Genel hükümler ve ücretlendirme yetkisi çerçevesinde).
</cevap>

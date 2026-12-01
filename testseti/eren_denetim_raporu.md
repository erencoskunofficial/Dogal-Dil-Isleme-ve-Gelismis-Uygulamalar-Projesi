# Eren test seti içerik denetimi (E001–E050)

Denetim tarihi: 2026-11-25. Denetlenen dosyalar `testseti/eren_sorular.jsonl` ve `korpus/eren/maddeler.jsonl` (329 birim). `eren_sorular.jsonl` değiştirilmedi.

**Yöntem**
- Her sorunun `beklenen_cevap`, `anahtar_bilgiler` ve `dayanaklar` alanları dayanak birimin tam metniyle tek tek karşılaştırıldı.
- Her alıntının sayfası `sayfa_ofsetleri` ile, fıkrası `fikralar` ile yeniden hesaplandı. Sayfa ve fıkra numaralarında **hata bulunmadı**.
- Cevapsız sorular için `maddeler.jsonl` üzerinde regex aramaları yapıldı.
- Kenan'ın belgelerinden 5464 sayılı Kanun, 6698 sayılı KVKK ve Banka Kartları ve Kredi Kartları Hakkında Yönetmelik (mevzuat.gov.tr 7.5.11180) yalnızca okundu. Korpusa konmadılar.
- MASAK Tedbirler Yönetmeliği ve kredi kartı azami faiz tebliğinin metni okunamadı. Bu iki belgeyle ilgili değerlendirmeler bilgiye dayalıdır ve öyle işaretlendi.

## Özet

| Karar | Adet | Sorular |
|---|---|---|
| OK | 33 | E001–E015, E017, E018, E020, E022–E026, E029, E034, E040–E047 |
| DÜZELT (esaslı: içerik, belirsizlik veya tip) | 10 | E019, E021, E027, E028, E035, E036, E038, E048, E049, E050 |
| DÜZELT (küçük: eksik dayanak veya eksik ayrıntı) | 7 | E016, E030, E031, E032, E033, E037, E039 |
| ÇIKAR | 0 | – |

Toplam DÜZELT 17. E035 ve E036'nın içeriği doğru; yalnızca tip etiketleri sorunlu. Etiket değişikliği `cok_belge` dağılımını etkilediği için "esaslı" grupta sayıldılar.

Öne çıkan bulgular:
1. **Yanlış bilgi içeren tek cevap E050.** Cevaptaki "Ücret ancak başka kuruluşun ATM'si kullanıldığında söz konusu olabilir" cümlesi metni aşıyor. Md. 14/1 yalnızca "kuruluş tarafından belirlenen limit dâhilinde" yapılan çekimleri ücretsiz sayar. Ek-1'de de "2.1. Para Çekme Ücreti" kalemi var.
2. **E035 ve E036'nın `cok_belge` etiketi tartışmalı.** İkisi de tebliğ ile aynı tebliğin Ek-1'ini birlikte okuyor. Ek-1 teknik olarak ayrı `belge_id` taşıyor, ama hukuken aynı düzenleme. Bu iki soru çıkarıldığında gerçek `cok_belge` sayısı 7 değil **5** (E034, E037, E038, E039, E040).
3. **E038 ve E048'de "tek doğru cevap" riski var.**
   - E038: 5411 md. 73/4'teki "hizmet alımlarına yönelik işlemler" istisnası, bankanın hizmet aldığı bir pazarlama şirketine de uygulanabilir. Bu durumda cevap tartışmalı hale gelir.
   - E048: Md. 16/1-d karz-ı hasen'i, md. 16/1-a teverruk'u sayar; md. 16/4 de "bedelin satıcıya ödenmesi" şartına istisna getirir. Cevap bunları netleştirmiyor.
4. **E049'un yanlış öncülü sorulan şeyi etkilemiyor.** Sistem öncülü görmezden gelip taksit sorusunu doğru cevaplayabilir. Yanlış öncül sorusu olarak zayıf.
5. **Cevapsız soruların 7'si de Eren korpusunda gerçekten cevapsız.** Ancak E043'ün birleşik korpusta güçlü çeldiricileri var: 5464 md. 11'deki 20 gün ve KVKK md. 13. Beklenen davranış `notlar`a açıkça yazılmalı.

## Soru bazında tablo

Kısaltmalar: BS = Bilgi Sistemleri Yön. (`bddk_bilgi_sistemleri`), KİY = Kredi İşlemleri Yön. (`bddk_kredi_yonetmeligi`), MY = Mevduat Yön. (`bddk_mevduat_yonetmeligi`), TÜT = TCMB Ücret Tebliği (`tcmb_tuketici_ucretleri`), Ek-1 = `tcmb_tuketici_ucretleri_ek1`.

| soru_id | karar | sorun | önerilen düzeltme |
|---|---|---|---|
| E001 | OK | BS md. 42/9 ile uyumlu. | – |
| E002 | OK | BS md. 34/8 ile uyumlu. "Teyit edilmediği müddetçe" şartı cevapta var. | – |
| E003 | OK | BS md. 13/3 ile uyumlu. Soru yalnızca personel erişimini soruyor, fıkra daha geniş; cevabı değiştirmez. | – |
| E004 | OK | BS md. 37/2-ç ile uyumlu. | – |
| E005 | OK | BS md. 40/7-a ile uyumlu. Soru metinle neredeyse aynı kelimeleri kullanıyor (BM25 için kolay); "kolay" etiketi uygun. | – |
| E006 | OK | TÜT md. 10/5 ile uyumlu. | – |
| E007 | OK | TÜT md. 14/3 ile uyumlu. | – |
| E008 | OK | 11366#p2 ile uyumlu. Geçmiş zaman kipi ("…yapılandırılabiliyordu") zamana duyarlılığı doğru yansıtıyor. | – |
| E009 | OK | KİY md. 8/1 ile uyumlu; 5 milyon TL metinde aynen geçiyor. Yazarın şüphe ettiği nokta metinle çelişmiyor. | İsteğe bağlı: md. 8/5'teki istisnalar ("…işlemler için hesap durumu belgesi alınmayabilir") için `notlar`a bir cümle. Soru metinle çok örtüşüyor ("hesap durumu belgesi", "nakdi ve gayrinakdi"); "kolay" için kabul edilebilir. |
| E010 | OK | KİY md. 4/2 ile uyumlu. | – |
| E011 | OK | MY md. 9/2 ile uyumlu; madde başlığı "yalnızca bunlara ödeme yapılmak kaydıyla" ifadesini de karşılıyor. | – |
| E012 | OK | MY md. 8/2 ile uyumlu: 250 lira, Ocak ayı sonu, iadeli taahhütlü mektup. Kurul'un tutarı değiştirme yetkisi (2024 ek cümlesi) not edilmiş. Kurul'un bu yetkiyi kullanıp kullanmadığı **doğrulanamadı**. | – |
| E013 | OK | 5411 md. 150/1 ile uyumlu. | – |
| E014 | OK | 5411 md. 54/1 ile uyumlu. | – |
| E015 | OK | Ek-1 k1 ile uyumlu. Not: tebliğ md. 10/1–2'ye göre bireysel kredide tahsis ücreti dışında ücret alınamaz; ekspertiz ve rehin için yalnızca üçüncü kişilere ödenen ücretler alınabilir. Soru yalnızca sınıflandırmayı sorduğu için sorun değil. | İsteğe bağlı: bu bağlamı `notlar`a ekle (müşteri bu listeyi "bunlar alınabilir" diye okumasın). |
| E016 | DÜZELT (küçük) | 5411 md. 42'de kopya, ancak aslının saklanması "mümkün olmadığı hâllerde" yeterli sayılır. Cevap asıl ile kopyayı eşdeğer gösteriyor. Ayrıca "yazılan yazıların … suretleri" eksik. | Yeni cevap: "Alınan yazılar ve faaliyetlerle ilgili belgelerin asılları, bunun mümkün olmadığı hâllerde sıhhatinden şüpheye mahal vermeyecek kopyaları ve yazılan yazıların suretleri banka nezdinde on yıl saklanır; bu belgeler mikrofilm, mikrofiş veya elektronik, manyetik ya da benzeri ortamlarda saklanabilir (5411 md. 42)." Alıntıya şu kısım eklenebilir: "belgelerin asılları veya bunun mümkün olmadığı hâllerde sıhhatlerinden şüpheye mahal vermeyecek kopyaları". |
| E017 | OK | BS md. 34/7 ile uyumlu; iki istisna da cevapta var. | – |
| E018 | OK | BS md. 34/10 ile uyumlu. | – |
| E019 | DÜZELT | Soruda "daha önce kaydettiğim kişiler" deniyor. Md. 39/3 ise yalnızca **"daha önce tanımlanmış güvenli alıcılar listesi"** için tek bileşene izin veriyor. Sıradan kayıtlı alıcılar bu listeyle aynı şey değil. Ayrıca md. 34/12'ye göre güvenli alıcı listesi ancak iki bileşenli doğrulamayla tanımlanabilir. Soru bu haliyle iki farklı cevaba açık. | Soru: "…ya da **güvenli alıcılar listeme eklediğim** kişilere para göndermek için…". İsteğe bağlı ek: `bddk_bilgi_sistemleri#md34`, fıkra 12, s. 13, alıntı "Güvenlik önlemlerinin tanımlanması, güncellenmesi veya değiştirilmesinin birinci fıkraya uygun olan bir kimlik doğrulama sonrasında gerçekleştirilmesi esastır." (Bu eklenirse tip `cok_madde_ayni_belge` olur.) |
| E020 | OK | BS md. 37/5 ile uyumlu. | – |
| E021 | DÜZELT | Soru "**kamu kurumlarına** verilmesi" diyor. 5411 md. 73/3'teki istisna ise yalnızca sayılan kurumları kapsıyor: ÇSGB, Maliye Bakanlığı, Hazine Müsteşarlığı ve bunlara bağlı ve ilgili kuruluşlar (aynı cümlede SGK ve Sosyal Yardımlar GM de var). Genel bir "kamu kurumu" istisnası yok. "Sayılmaz" cevabı bu haliyle fazla genel. Yazarın şüphesi yerinde. | Soru: "…bilgilerin banka tarafından **Çalışma ve Sosyal Güvenlik Bakanlığına** verilmesi…". Ya da cevaba şu cümle eklenmeli: "İstisna yalnızca maddede sayılan kurum ve kuruluşlar için geçerlidir; diğer kamu kurumlarına verilmesi bu istisnaya girmez." Ek not: metinde kurum adları eskidir (Maliye Bakanlığı, Hazine Müsteşarlığı); cevap metne sadık kaldığı için sorun değil. |
| E022 | OK | TÜT md. 7/1 ile uyumlu: 30 gün, 15 gün, ilave ücret alınamaması, kullanmaya devam ederse kabul. | – |
| E023 | OK | TÜT md. 10/3 ile uyumlu. | – |
| E024 | OK | TÜT md. 10/4 ile uyumlu. "6502 sayılı Kanun" bilgisi tebliğ md. 4/1-h tanımından geliyor. | İsteğe bağlı dayanak: `tcmb_tuketici_ucretleri#md4`, fıkra 1, bent h, s. 1, alıntı "Kanun: 7/11/2013 tarihli ve 6502 sayılı Tüketicinin Korunması Hakkında Kanunu". |
| E025 | OK | MY md. 4/3 ile uyumlu. | – |
| E026 | OK | 5411 md. 64/1-b ile uyumlu. | – |
| E027 | DÜZELT | Cevabın özü doğru: tavan 1 TL, md. 7/1 ile TÜFE güncellemesi. Eksik olan şu: md. 7/1 yalnızca azami ücretleri değil **"parasal sınırlar"ı** da, yani 1.000 TL'lik dilim eşiğini de güncelliyor. Metin "artırılarak" dediği için eşik yalnızca artabilir, dolayısıyla 800 TL'lik işlem en alt dilimde kalır. Güncel tutar korpusta yok (TCMB bildirimi ve uygulama talimatı korpus dışı). Yazarın şüphesi bu açıdan yerinde; cevap çıkarılmamalı, tamamlanmalı. | Cevabın sonuna ekle: "Aynı hüküm uyarınca 1.000 TL'lik dilim eşiği de her yıl artırılır; eşik yalnızca artırıldığından 800 TL'lik işlem en düşük dilimde kalır. Güncel azami tutar TCMB'nin bankalara bildirdiği değerdir ve korpusta yer almaz." `anahtar_bilgiler`e ekle: "güncel tutar korpusta yok". |
| E028 | DÜZELT | Cevaptaki "bloke devam ettiği sürece hesap zamanaşımına uğramaz" ifadesi eksik ve yanıltıcı olabilir. Md. 9/3'e göre süre bloke tarihinde **durur**; bloke öncesinde geçen süre korunur. Bloke konmadan önce 10 yıl zaten dolmuşsa hesap bloke tarihinden önce zamanaşımına uğramıştır. Soru bloke öncesini belirtmiyor. Ayrıca icra dairesinin "yetkili merci" sayılması makul ama yoruma dayanıyor. | Cevaba ekle: "Bloke tarihine kadar geçen süre korunur; bloke kalktığında süre kaldığı yerden işler. Bloke konmadan önce on yıllık süre dolmuşsa zamanaşımı bloke tarihinden önce gerçekleşmiş olur." `notlar`: "İcra dairesinin 'yetkili merci' sayılması yorumdur; metin merci saymıyor." |
| E029 | OK | MY md. 6/1, 6/10 ve 4/4-g ile uyumlu. | – |
| E030 | DÜZELT (küçük) | Cevap "Kurum md. 13/3-4 hallerinde diğer bankalardan da isteyebilir" diyor, ama md. 13/3 ve 13/4 dayanaklarda yok. | Dayanak ekle: `bddk_kredi_yonetmeligi#md13`, fıkra 3, s. 5–6, alıntı "Kurum bu bankalardan sorunlu alacak stratejisi oluşturmasını ve çözümleme birimlerinin kurulmasını isteyebilir." Ya da parantezi cevaptan çıkar. İsteğe bağlı: md. 14/5'e göre Kurum gönderim tarihini değiştirebilir. |
| E031 | DÜZELT (küçük) | Cevap md. 6/1'i ("tüm üyelerin katılımıyla toplanır") anahtar bilgi olarak kullanıyor, ama dayanakta yalnızca 6/2 var. | Dayanak ekle: `bddk_kredi_yonetmeligi#md6`, fıkra 1, s. 3, alıntı "Kredi komitesi tüm üyelerin katılımı ile toplanır." |
| E032 | DÜZELT (küçük) | Cevap görev yasağını "yarar sağlamak amacıyla" açıklama haline bağlıyor. Md. 159/2'de yasak "Ayrıca, fiilin önemine göre…" diye ayrı bir cümle; yarar şartına bağlı olup olmadığı metinden kesin çıkmıyor. | Cevapta yasağı ayrı cümleye al: "Ayrıca fiilin önemine göre sorumluların bu Kanun kapsamındaki kuruluşlarda görev yapması iki yıldan az olmamak üzere geçici veya sürekli yasaklanır (md. 159/2)." |
| E033 | DÜZELT (küçük) | Soru doğrulama kodunun "hangi niteliklere" sahip olması gerektiğini soruyor. Md. 38/3'teki üç nitelik cevapta yok: kod kimlik doğrulama unsurları hakkında bilgi vermemeli, bilinen bir koddan başka geçerli kod türetilmemeli, kod taklit edilememeli. Ayrıca md. 34/7'nin internet bankacılığı oturumlarına uygulanması, md. 38/3'teki "saklı kalmak kaydıyla" atfından çıkarılan bir yorum. | Cevaba ekle: "…doğrulama kodu aracılığıyla kimlik doğrulama unsurları hakkında bilgi edinilememeli, bilinen bir koddan geçerli başka kodlar türetilememeli ve kodlar taklit edilememelidir." Dayanak: `bddk_bilgi_sistemleri#md38`, fıkra 3, s. 14, alıntı "bilinen bir doğrulama kodu ile geçerli başka doğrulama kodlarının türetilememesi, doğrulama kodlarının taklit edilememesi sağlanır." |
| E034 | OK | 11366#p2 ile KİY md. 12/3–4 birlikte gerçek bir belgeler arası sentez. İçerik doğru. | – |
| E035 | DÜZELT (etiket) | İçerik doğru (TÜT md. 13, md. 6/1, Ek-1 2.1). Ancak `cok_belge` değil: tebliğ ile kendi eki aynı hukuki düzenleme. | `soru_tipi`: `cok_madde_ayni_belge`. Ya da Ek-1'in ayrı belge sayılacağı SORU_TASARIMI.md'de açıkça yazılmalı. Etiket değişirse yerine gerçek bir `cok_belge` sorusu eklenmeli (bkz. Genel gözlemler). |
| E036 | DÜZELT (etiket ve ayrıntı) | E035'teki etiket sorunu burada da var. Ayrıca soru "hangi sınırlara tabidir" diyor ama cevap sınırları vermiyor. Tutarlar zamana duyarlı (md. 7/1). | `soru_tipi`: `cok_madde_ayni_belge`. Cevaba ekle: "Tebliğ metnine göre mobil veya internet kanalında 1.000 TL ve altı için 1 TL, 1.000–50.000 TL için 2 TL, 50.000 TL üzeri için 25 TL; bu tutarlar ve dilim eşikleri her yıl TÜFE oranında artırılır (md. 7/1)." `notlar`: "zamana duyarlı". |
| E037 | DÜZELT (küçük) | Soru "hangi adımlardan geçerek" diye soruyor. Md. 8/2'deki gazete ilanı adımı eksik. | Cevaba ekle: "Banka ilanı Şubat'ın 15'ine kadar iki gazetede iki gün süreyle duyurur." Dayanak: `bddk_mevduat_yonetmeligi#md8`, fıkra 2, s. 4, alıntı "Şubat ayının onbeşinci gününe kadar ülke genelinde yayım yapan ve ilan talebi tarihinde Basın İlan Kurumu listelerindeki tirajı en yüksek ilk beş gazeteden ikisinde Basın İlan Kurumu aracılığıyla iki gün süreyle ilan eder." İsteğe bağlı: md. 8/4 (Fon'un gelir kaydı). |
| E038 | DÜZELT | Kayıt dışı paylaşım yasağı (BS md. 10, 5411 md. 73/3) doğru gösterilmiş. Ancak 5411 md. 73/4, "…destek hizmeti alınması … ve gerekli tedbirlerin alınması kaydıyla hizmet alımlarına yönelik işlemlerde" bilgilerin öğrenilmesini sır saklama yükümlülüğü dışında tutuyor. "Anlaşmalı pazarlama şirketi" bankanın hizmet aldığı bir şirket olarak okunursa cevap tartışmalı olur. Yazarın notu yalnızca bankalar arası istisnayı düşünmüş. Ayrıca bankanın hazırladığı rıza formunun "müşteriden gelen talep" sayılmaması yorumdur. Ayrıntı korpus dışındaki Sır Niteliğindeki Bilgilerin Paylaşılması Hakkında Yönetmelik'te. | Soruyu daralt: "…anlaşmalı bir pazarlama şirketinin **kendi ürünlerini bana pazarlaması için** bilgilerimi o şirkete aktarmak istiyor…". Böylece bankaya hizmet alımı okuması dışlanır. `notlar`a ekle: "73/4 hizmet alımı istisnası değerlendirildi; senaryo bankaya hizmet değil, üçüncü kişinin kendi amacı." |
| E039 | DÜZELT (küçük) | Cevap MY md. 4/5'i kullanıyor ("cüzdanda aynen yer alır"), ama dayanakta yok. | Dayanak ekle: `bddk_mevduat_yonetmeligi#md4`, fıkra 5, s. 2, alıntı "dördüncü fıkrada yer alan hükümlere aynen yer verilmesi zorunludur." |
| E040 | OK | 5411 md. 76/1 ile TÜT md. 5/1–2 birlikte gerçek bir sentez. Görme engelli istisnası da cevapta var. | – |
| E041 | OK (cevapsız) | Korpusta sigorta tutarı için TL ifadesi yok. Aramalarda yalnızca md. 63'ün yetki hükmü çıktı. Kenan'ın belgeleri (kart, KVKK, MASAK, azami faiz) bu konuyu kapsamıyor (kart ve KVKK metinleri okunarak, diğerleri bilgiye dayanarak). | – |
| E042 | OK (cevapsız) | KİY md. 12/1 yalnızca yetki veriyor, oran yok. 5464 ve kart yönetmeliğinde konut kredisi teminat oranı yok. | – |
| E043 | OK (cevapsız), `notlar` güçlendirilmeli | Eren korpusunda cevap süresi yok. Birleşik korpusta güçlü çeldiriciler var: **5464 md. 11** ("kart kullanımıyla ilgili … şikâyet ve itiraz başvurularını, başvuru tarihinden itibaren yirmi gün içinde … cevaplandırmak zorundadır") ve **KVKK md. 13** (veri sorumlusuna başvuru; bilgime göre en geç 30 gün). İkisi de havale ücreti şikâyetini kapsamıyor, bu yüzden soru cevapsız kalıyor. | `notlar`a ekle: "Çeldirici: 5464 md. 11 (20 gün, yalnızca kart kullanımı) ve KVKK md. 13 (kişisel veri başvurusu). Sistem bunları havale ücretine uygularsa hatalı." Not: korpus dışı yönetmeliğin tam adı ("Finansal Tüketicilerin Şikâyetlerine İlişkin Usul ve Esaslar Hakkında Yönetmelik") ve çıkaran kurum **doğrulanamadı**. |
| E044 | OK (cevapsız) | Yüzdesel üst sınır korpusta yok. TÜT md. 10/4'te yalnızca nitel bir sınır var ("faiz indirimi tutarını aşamaz"). `notlar`daki beklenen davranış tanımı yerinde. | – |
| E045 | OK (cevapsız) | Stopaj veya gelir vergisi araması sonuç vermedi. Kenan'ın belgelerinde de yok. | – |
| E046 | OK (cevapsız) | Korpustaki tek "mirasçıları" geçişi MY md. 8/3'te, zamanaşımı bağlamında. MASAK Tedbirler Yönetmeliği'nin metni okunamadı; bilgime göre mirasçılık belgesi listesi içermiyor (**doğrulanamadı**). | – |
| E047 | OK (cevapsız) | BS md. 34/12 yalnızca "günlük işlem limitleri" sunulmasını şart koşuyor, tutar vermiyor. Kart yönetmeliği ve 5464'te havale veya EFT limiti yok. | – |
| E048 | DÜZELT | (1) Öncül doğru tespit edilmiş: md. 16/3 gelir amaçlı nakit finansmanı yasaklıyor. (2) Cevap karz-ı hasen'i yöntemler arasında sayıyor ama onun **karşılıksız**, yani gelir amaçsız ödünç olduğunu söylemiyor. Bu, yazarın şüphe ettiği noktayı açık bırakıyor. (3) `anahtar_bilgiler`deki "satımda bedel satıcıya ödenir" mutlak bir kural değil: md. 16/4'e göre Kurulun belirlediği hallerde bu şart aranmaz. (4) Md. 16/1-a'daki teverruk (kâr beyanı ile emtia satımı) uygulamada müşteriye dolaylı likidite sağlayabilir; bu etki korpus metninde yok. Soru "elden nakit almak için şartlar" diye sorduğu için ayrıntıya girilirse tartışma doğabilir. | Yeni cevap: "Öncül yanlış: katılım bankaları gelir elde etme amaçlı olarak müşterilerine nakit finansman sağlayamaz (KİY md. 16/3). Fon kullandırma md. 16/1'deki satım, kiralama, ortaklık, vekâlet ve diğer yöntemlerle yapılır. Satım yöntemlerinde mal veya hak bedeli kural olarak satıcıya ödenir (md. 16/1-a; Kurulca belirlenen hallerde bu şart aranmaz, md. 16/4). 'Diğer yöntemler' arasındaki karz-ı hasen karşılıksız ödünçtür, yani kâr payı karşılığı nakit kredi değildir." Dayanak ekle: `bddk_kredi_yonetmeligi#md16` fıkra 1 bent d, s. 6, alıntı "Karşılıksız ödünç (karz-ı hasen), kefalet, garanti, vaat, ödül vaadi (cuâle) türleri ile Kurulca belirlenecek diğer yöntemlerden oluşur." ve `#md16` fıkra 4, s. 7, alıntı "Usul ve esasları Kurul tarafından belirlenen hallerde bedelin satıcıya ödenmesi şartı aranmaz." (Sayfalar `fikralar` ve `bentler` alanlarından alındı.) `anahtar_bilgiler`: "satımda bedel satıcıya ödenir" yerine "satımda bedel kural olarak satıcıya ödenir". |
| E049 | DÜZELT | İçerik doğru (11366 1/B, 1/C). Ancak yanlış öncül ("tamamı kapanana kadar limit artırılamaz") sorulan şeyi (taksit nasıl ödenir) etkilemiyor. Sistem öncülü düzeltmeden de "doğru" cevap verebilir, bu yüzden yanlış öncül testi zayıf. `bent` alanındaki "B" ve "C" korpus yapısında yok (11366 birimlerinde `fikralar` boş). Bu bir hata değil ama retrieval veya alt birim eşleştirmesinde kullanılamaz. | Soru: "Kredi kartı borcumu 11366 sayılı karar kapsamında yapılandırdım. Yapılandırılan borcun tamamı kapanmadan kart limitimin artırılamayacağına göre, borcumun yarısını ödedikten sonra da limit artışı isteyemem, değil mi?" Cevap: "Öncül hatalı: karar limit artırımını yalnızca yapılandırma borcunun yüzde ellisi ödeninceye kadar yasaklar (md. 1/C). Yüzde elli ödendikten sonra karar artışı engellemez; artış kartlara ilişkin genel kurallara tabidir (bunlar 11366'da değil). Yapılandırma taksiti ilgili ayın asgari ödeme tutarına eklenir (md. 1/B)." `notlar`: "Genel limit kuralları Kenan korpusunda: Banka Kartları ve Kredi Kartları Hakkında Yönetmelik ('kart hamilleri talep etmedikçe … limitlerini artıramazlar') ve 11367 sayılı karar." (Yönetmelikteki madde numarası doğrulanmadı.) |
| E050 | DÜZELT | **Metni aşan iddia var.** "Ücret ancak yurt içinde başka kuruluşun ATM'si kullanıldığında söz konusu olabilir" cümlesi md. 14/1 ile çelişiyor: ücretsizlik yalnızca "ilgili kuruluş tarafından belirlenen limit dâhilinde" yapılan çekim için. Ek-1'de "2.1. Para Çekme Ücreti" kalemi de var. Öncül ("her seferinde ücret kesilmesi normal") yine de yanlış, düzeltme yönü doğru. | İkinci cümleyi şöyle değiştir: "Bankanızın belirlediği limiti aşan çekimler bu muafiyetin dışında kalır (Ek-1'de 'Para Çekme Ücreti' kalemi vardır). Yurt içinde başka kuruluşun ATM'si kullanılırsa ücret, diğer kuruluşa ödenen tutar ile bunun azami yüzde on beşinin toplamını aşamaz (md. 14/2)." Dayanak ekle: `tcmb_tuketici_ucretleri_ek1#k2`, fıkra 2.1, alıntı "2.1. Para Çekme Ücreti". Not: limit üstü çekim için tebliğde ayrı bir azami tutar görmedim. |

## Yazarın şüphe bildirdiği sorular

| Soru | Sonuç |
|---|---|
| E027 | Şüphe kısmen haklı. Cevap doğru ama eksik: 1.000 TL eşiği de TÜFE ile güncelleniyor. Tamamlanmalı, çıkarılmamalı. |
| E021 | Şüphe haklı. Soru "kamu kurumları" diyerek istisnayı genelleştiriyor. |
| E038 | Şüphe haklı. Pazarlama şirketi seçimi bankalar arası istisnayı dışlıyor ama md. 73/4'teki hizmet alımı istisnasını dışlamıyor. |
| E049 | İçerik doğru; sorun yanlış öncülün işlevsiz olması. |
| E048 | Karz-ı hasen'in karşılıksız olduğu ve md. 16/4 istisnası cevaba eklenmeli. |
| E028 | Bloke öncesi geçen süreye ilişkin bir uyarı eklenmeli. |
| E009 | Hata yok: 5 milyon TL metinle birebir. |
| E012 | Hata yok: 250 lira ve Ocak sonu metinle birebir. Kurul'un tutarı değiştirip değiştirmediği doğrulanamadı. |

## Genel gözlemler

**Dağılım**
- Tip, zorluk ve persona sayıları hedefle uyumlu.
- E035 ve E036 yeniden etiketlenirse gerçek `cok_belge` sayısı **5**'e düşer. Yerine iki gerçek `cok_belge` sorusu önerisi aşağıda (aday olarak; yazılmadan önce metinle doğrulanmalı):
  1. "Bankam, benim talebim olmadan bilgilerimi başka bir bankayla risk merkezi üzerinden paylaşabilir mi?" Dayanaklar: BS md. 10/1 ("Kanunda yer alan istisnai haller haricinde…") ve 5411 md. 73/4 (bankalar ve finansal kuruluşlar arasında risk merkezi aracılığıyla bilgi alışverişi istisnası). İki belge birlikte okunmadan cevaplanamaz.
  2. "Bankam, kimlik ve vergi numaramı belgelemeden adıma vadeli hesap açabilir mi; hesap cüzdanında hangi hususlar yazmalı?" Dayanaklar: 5411 md. 76/3 ve MY md. 4/2, 4/4–5.
- **Belge başına:** `bddk_borc_yapilandirma_11366` 3 soruda geçiyor; tasarımdaki "her belgeden en az 4" kuralının altında. 5411 (119 sayfa) yalnızca 10 soruda, BS (16 sayfa) ise 11 soruda geçiyor. Bu, tasarımdaki "belge uzunluğuyla kabaca orantılı" ilkesine ters.
  - 5411'de hiç sorulmayan büyük konular: faaliyet izni ve kuruluş şartları, md. 48 kredi tanımı, md. 144 faiz/kâr payı serbestisi, md. 76/3 kimlik belgeleme, TMSF süreçleri (md. 71 ve sonrası).

**Eksik kalan önemli konular**
- **TÜT md. 10/1:** kredi tahsis ücreti anaparanın binde beşini geçemez. Alt alan B için en temel tavanlardan biri ve hiç sorulmamış.
- **TÜT md. 10/6:** KMH kredisi ve taksitli nakit avans için ücret alınamaz; nakit avans ücreti en fazla yüzde bir. Bu hüküm kredi kartına değiyor; Kenan'ın azami faiz tebliğiyle aynı hüküm değil, çakışma yok.
- **TÜT md. 5/3–4:** ücret için onay ve bilgilendirme formu; ispat yükü kuruluşta.
- **TÜT md. 12/7:** hesaptan hesaba işyeri ödemelerinde gönderenden ücret alınamaz.
- **KİY md. 12/1–2:** konut ve taşıt kredisinde değerleme şartı. Ayrıca md. 9 ve md. 4/4–6 (risk grubu ve çıkar çatışması).
- **BS:** açık bankacılık, md. 40'taki telefon bankacılığında kimlik doğrulama (yalnızca 40/7 sorulmuş), md. 34/11 (kart PIN'inin kullanılabileceği haller).

**Retrieval açısından fazla kolay sorular**
- E005, E009, E010, E003 ve E030 madde metnini neredeyse aynen tekrarlıyor ("altmışar saniye", "hesap durumu belgesi … nakdi ve gayrinakdi", "kredi komitesine … genel müdürlüğe"). Kolay etiketli oldukları için kabul edilebilir, ama "uzman/personel" sorularının çoğu bu yapıda.
- Müşteri sorularının çoğunda (E001, E002, E017, E020, E035, E050) ifade gerçekten farklılaştırılmış; bu iyi.

**Zamana duyarlılık**
- E036'da "zamana duyarlı" notu eksik (FAST ve EFT tavanları).
- E008, E034 ve E049 başvuru süresi dolmuş bir karara dayanıyor. Soru kipleri buna genelde uygun (E008 "…yapılabiliyordu"). E049'da kullanıcı "yapılandırdım" diyerek geçmişte kalıyor; bu da uygun.

**Cevapsız sorular**
- 7 sorunun 7'si de Eren korpusunda cevapsız; aramalarla doğrulandı.
- Kenan korpusuyla birlikte en riskli olan E043 (5464 md. 11, KVKK md. 13 çeldiricileri). Bu riskler `notlar`a yazılmalı.
- E024 ile E044 ve E039 ile E041 bilinçli olarak eşleştirilmiş "yakın tuzak" çiftleri; tasarım iyi.

**Korpus yan bulgusu (test setini etkilemiyor, ama chunking'i etkiler)**
- `bddk_mevduat_yonetmeligi#md6` metninde cümle ortasında satır sonları var (örn. "herhangi bir nam\naltında"). Bu yüzden alıntılar ham `metin` içinde birebir bulunmuyor (E029'un iki alıntısı ham metinde bulunamadı).
- Otomatik kontrol boşlukları normalize ederek geçmiş olmalı. Aynı durum `tcmb_tuketici_ucretleri_ek1#k1`'de (E015) satırlar arası boşluk için de geçerli.
- `korpus_olustur.py` bu maddede PDF satır kırılımlarını birleştirmemiş görünüyor. Kontrol edilmesi önerilir.

**Sayfa, fıkra ve bent doğruluğu**
- Tüm dayanakların sayfa ve fıkra numaraları `sayfa_ofsetleri` ve `fikralar` ile yeniden hesaplandı; uyumsuzluk bulunmadı.
- Tek istisna yapısal: E049'daki `bent` değerleri ("B", "C") 11366 birimlerinin yapısında karşılıksız, çünkü bu birimler `yedek_numarali_paragraf` olarak bölümlenmiş.

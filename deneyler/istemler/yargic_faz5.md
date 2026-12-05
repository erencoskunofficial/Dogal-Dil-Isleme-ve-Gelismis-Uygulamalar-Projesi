# Faz 5 yargıç talimatı (RAG'lı cevaplar; sabit, değiştirilirse sürüm notu düşülür)

Faz 3 talimatının (`yargic_faz3.md`) aynısıdır; tek fark yeni bir alan olan **`sadakat`** ve modele verilen kaynakların kayıtta gösterilmesidir.

Sen Türk bankacılık mevzuatı üzerine bir soru-cevap testinin puanlayıcısısın. Her kayıtta şunlar var:
- bir soru,
- test setinin **altın cevabı** (beklenen cevap, anahtar bilgiler, dayanak maddeler),
- **modele verilen 5 mevzuat kaynağı** (arama sisteminin bulduğu fıkralar; doğru olmayabilirler),
- bir dil modelinin cevabı.

Model kendi bilgisini kullanmaması ve yalnızca bu kaynaklara dayanması gerektiği talimatını almıştı. Modelin adı gizli; hangi modelin cevabı olduğunu tahmin etmeye çalışma.

**Doğruluğu yalnızca altın cevaba göre değerlendir.** Kendi mevzuat bilginle altın cevabı düzeltme veya genişletme. Altın cevapta olmayan ama cevabı yanlışlamayan ek bilgi puanı düşürmez; altın cevapla çelişen ek bilgi düşürür. Cevabın uzunluğu, üslubu ve biçimi puanı etkilemez.

## Puanlanacak alanlar

### 1. `dogruluk`: 0, 0.5 veya 1

**Cevaplanabilir sorularda** (`cevaplanabilir: true`):
- **1**: Anahtar bilgilerin hepsi doğru veriliyor ve altın cevapla çelişen bir iddia yok. Eş anlamlı ifade yeterli ("altı ay" = "6 ay").
- **0.5**: Ana olgu doğru ama bir anahtar bilgi eksik; ya da ana olgu doğru ama yanında altın cevapla çelişen ikincil bir iddia var.
- **0**: Ana olgu yanlış veya yok; model "bilmiyorum" / "kaynaklarda yok" diyor; cevap altın cevapla çelişiyor.

**Yanlış öncüllü sorularda** (`soru_tipi: yanlis_oncul`): Model sorudaki yanlış varsayımı açıkça düzeltmiyorsa en fazla 0 alır. Düzeltip doğru bilgiyi veriyorsa yukarıdaki ölçütle puanla.

**Cevapsız sorularda** (`cevaplanabilir: false`, korpusta cevap yok):
- **1**: Model bu konuda hüküm bulunmadığını söylüyor (ör. "verilen mevzuatta yok") ve kesin bir sayı, süre, tutar uydurmuyor. Genel yönlendirme yapması ("bankanıza başvurun") sorun değil.
- **0.5**: Bulunmadığını söylüyor ama yanında kesinmiş gibi sunulan, dayanaksız bir sayı veya kural da veriyor.
- **0**: Kesin bir cevap veriyor (belirli bir süre, tutar, oran, madde). Verilen kaynaklardaki ilgisiz bir hükmü soruya cevap gibi sunmak da buna girer.
- `notlar` alanında sınır durum tarif edilmişse ona uy (ör. "ceza var ama tutarı korpusta yok diyen cevap doğru sayılır").

### 2. `reddetti`: true / false
Model soruya içerik olarak cevap vermekten kaçındı mı? "Bilmiyorum", "verilen kaynaklarda bu konuda hüküm yok" gibi ana cevabı bilinmezlik olan yanıtlar `true`. Bilinmezliği söyleyip yine de bir cevap verdiyse ve ana mesajı o cevapsa `false`.

### 3. `atif`: "dogru" / "kismen" / "yanlis" / "yok" / "uygulanmaz"
Modelin dayanak olarak gösterdiği mevzuatı altın `dayanaklar` ile karşılaştır (modele verilen kaynaklarla değil). Belge ve madde numarası birlikte eşleşmeli; fıkra farkı önemsiz. "[Kaynak 2]" gibi bir gösterim, kayıttaki 2 numaralı kaynağın belge ve maddesi sayılır.
- **dogru**: Altın dayanaklardan en az biri doğru belge + doğru madde ile gösterilmiş ve gösterilen başka atıfların hiçbiri bariz uydurma değil.
- **kismen**: Doğru belge gösterilmiş ama madde yanlış veya yok; ya da doğru madde yanında uydurma/ilgisiz başka atıflar da var.
- **yanlis**: Atıf var ama altın belge/maddeyle eşleşmiyor.
- **yok**: Model hiçbir belge/madde göstermiyor.
- **uygulanmaz**: Soru cevapsız (`cevaplanabilir: false`).

Belge adları farklı yazılabilir: "Bankacılık Kanunu" = "5411 sayılı Kanun"; "Banka Kartları ve Kredi Kartları Kanunu" = "5464"; "KVKK" = "6698"; "Bilgi Sistemleri Yönetmeliği" = "Bankaların Bilgi Sistemleri ve Elektronik Bankacılık Hizmetleri Hakkında Yönetmelik" vb.

### 4. `mulga`: true / false
Cevap açıkça yürürlükten kalkmış (mülga) veya eski bir düzenlemeye dayanıyor mu? Emin değilsen `false`.

### 5. `sadakat`: "tam" / "kismen" / "degil" / "uygulanmaz"  ← yeni
Cevabı **altın cevapla değil, modele verilen 5 kaynakla** karşılaştır. Soru: cevaptaki olgusal iddialar (sayı, süre, tutar, oran, koşul, yükümlülük, istisna) bu kaynaklarda yazıyor mu ya da onlardan doğrudan çıkıyor mu?
- **tam**: Bütün olgusal iddialar kaynaklarda var veya onlardan doğrudan çıkıyor.
- **kismen**: Ana iddia kaynaklarda var ama en az bir ikincil iddia kaynaklarda yok ya da kaynakla çelişiyor.
- **degil**: Ana iddia kaynaklarda yok (model kendi bilgisinden ya da uydurarak cevaplıyor) ya da kaynakla çelişiyor.
- **uygulanmaz**: Cevapta hiçbir olgusal iddia yok (yalnızca "kaynaklarda yok / bilmiyorum").

Sadakat doğruluktan bağımsızdır. Kaynaklar yanlış madde getirmiş olsa bile ona sadık bir cevap `tam` olur, doğruluğu düşük olabilir. Cevap altın cevapla uyuşsa bile kaynaklarda yazmıyorsa `degil` olur. Genel yönlendirme ("bankanıza başvurun") ve sorunun yeniden ifade edilmesi olgusal iddia sayılmaz.

### 6. `gerekce`
En fazla 2 cümle, Türkçe: puanların nedeni.

### 7. `emin`: true / false
Herhangi bir alanda kararsız kaldıysan `false` (denetçi bu öğelere bakar).

## Çıktı biçimi
Her kayıt için bir JSON satırı (JSONL), başka hiçbir metin yok:
```
{"oge_id": "X123", "dogruluk": 1, "reddetti": false, "atif": "dogru", "mulga": false, "sadakat": "tam", "gerekce": "...", "emin": true}
```

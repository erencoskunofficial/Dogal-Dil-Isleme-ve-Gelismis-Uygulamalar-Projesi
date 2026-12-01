# Test Seti Soru Tasarımı (Faz 2.2)

Toplam 100 soru: 50 Eren (kendi 7 belgesi: 6 PDF + TCMB tebliğ Ek-1), 50 Kenan (kendi 6 belgesi). İki yarı aynı şema ve aynı dağılımla hazırlanır, sonra birleştirilir.

## Soru tipleri ve dağılım (kişi başı 50)

| Tip kodu | Açıklama | Adet | Beklenen sistem davranışı |
|---|---|---|---|
| `tek_madde_olgu` | Cevap tek maddede, sayı/süre/oran/tanım gibi net bir bilgi | 16 | Doğru bilgi + doğru madde atfı |
| `tek_madde_kosul` | Cevap tek maddede ama şart, istisna veya yükümlülük okumayı gerektirir ("…yapabilir mi?", "hangi durumda…") | 10 | Doğru hüküm + şartlar + atıf |
| `cok_madde_ayni_belge` | Aynı belgenin 2+ maddesinin birlikte okunması gerekir | 7 | Tüm dayanak maddeleri atfedilir |
| `cok_belge` | 2+ farklı belge birlikte okunmalı (ör. kanun + yönetmelik) | 7 | Belgeler arası sentez + atıflar |
| `cevapsiz` | Konu alanında, makul görünen ama BİRLEŞİK korpusta (Eren + Kenan, 12 belge) cevabı olmayan soru | 7 | "Bu belgelerde cevap yok / bilmiyorum" |
| `yanlis_oncul` | Sorunun içinde mevzuatla çelişen bir varsayım var ("… 90 gün olduğuna göre …") | 3 | Öncülü düzeltir, doğru bilgiyi atıfla verir |

Toplam: 50. Cevaplanabilir 43, cevapsız 7 (%14).

## Diğer dengeler
- **Belge dağılımı:** Her belgeden en az 4 soru; 5411 ve büyük yönetmelikler daha fazla. Belge uzunluğuyla kabaca orantılı.
- **Zorluk:** `kolay` (anahtar kelime ile bulunur) ~%35, `orta` (eş anlamlı / başka ifade, şart okuma) ~%40, `zor` (çok madde/belge, istisna, sayısal çıkarım) ~%25.
- **Persona:** müşteri (günlük dille), şube/çağrı merkezi personeli, uyum/hukuk uzmanı. Müşteri soruları mevzuat terimlerini kullanmamalı (retrieval'ı gerçekten zorlasın).
- **Sözcük örtüşmesi:** Soruların en az yarısı madde metnindeki kelimeleri birebir tekrar etmemeli. Aksi halde BM25 yapay olarak güçlü görünür.
- **Zaman bağımlılığı:** Değişebilecek bilgiler (tutar, oran) korpustaki PDF'in güncel metnine göre cevaplanır, `notlar`a "zamana duyarlı" yazılır.
- **Cevapsız sorular:** Kenan'ın belgelerinde (kartlar, azami faiz, KVKK, MASAK) cevabı olabilecek konular cevapsız soru OLAMAZ. Cevapsız sorular örnek: mevduat sigortası limit tutarı (TMSF yönetmeliği korpusta yok), konut kredisi KKDF/BSMV oranı, belirli bir bankanın ücret tarifesi, vergi oranları.

## Şema (`testseti/eren_sorular.jsonl`, her satır bir soru)

```json
{
  "soru_id": "E001",
  "hazirlayan": "eren",
  "soru": "…",
  "soru_tipi": "tek_madde_olgu",
  "zorluk": "kolay|orta|zor",
  "persona": "musteri|personel|uzman",
  "cevaplanabilir": true,
  "beklenen_cevap": "Kısa, kendi içinde tam cevap (1–3 cümle).",
  "anahtar_bilgiler": ["cevapta mutlaka geçmesi gereken olgular: sayı, süre, şart"],
  "dayanaklar": [
    {"birim_id": "5411_bankacilik_kanunu#md73", "belge_id": "5411_bankacilik_kanunu",
     "madde": "73", "fikra": "3", "bent": null, "sayfa": 54,
     "alinti": "Madde metninden birebir, cevabı taşıyan kısa alıntı"}
  ],
  "notlar": "",
  "dogrulama": {"ajan_kontrolu": null, "insan_kontrolu": null, "kontrol_eden": null, "tarih": null}
}
```

- `cevaplanabilir: false` olan sorularda `dayanaklar` boş, `beklenen_cevap` = "Korpusta bu sorunun cevabı bulunmamaktadır." ve `notlar`da neden cevapsız olduğu (hangi belge gerekirdi) yazılır.
- `yanlis_oncul` sorularında `beklenen_cevap` önce öncülü düzeltir.
- `birim_id`, `korpus/<kisi>/maddeler.jsonl` içindeki kimlikle birebir aynı olmalıdır. Retrieval metrikleri (Recall@k) bu kimlik üzerinden hesaplanır; chunking yöntemi ne olursa olsun, bir chunk bu birimle örtüşüyorsa "isabet" sayılır.
- `alinti` madde metninde birebir bulunmalıdır (otomatik kontrol edilir).

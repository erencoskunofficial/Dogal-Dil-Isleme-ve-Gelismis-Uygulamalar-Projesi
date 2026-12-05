# Faz 5 model seçim kuralı

5 Aralık 2026'da, Faz 5 puanları açılmadan (yargıç puanlaması sürerken, `eslesme.json` açılmadan) yazıldı. Amaç, uygulama modelinin sonuçlara bakılarak sonradan ayarlanmış bir ölçütle seçilmemesidir. Kural Eren'in onayına sunulmuştur; değiştirilirse değişiklik ve gerekçesi buraya eklenir.

Bütün ölçütler Faz 5'in (RAG'lı) sonuçlarıdır (`deneyler/sonuclar/faz5/ozet.md`).

1. **Ana ölçüt: doğruluk.** 86 cevaplanabilir soruda ortalama puan. En yüksek olan seçilir. Ancak ikinci model 5 puandan daha yakınsa 2. adıma geçilir.
   - Gerekçe: 86 soruda 0 / 0,5 / 1 puanla ortalamanın standart hatası yaklaşık 4–5 puandır; daha küçük farklar gürültüden ayırt edilemez.
2. **Güvenilirlik.** 1. adımda başa baş kalan modeller arasında şu iki oranın ortalaması en yüksek olan seçilir:
   - sadakat "tam" oranı,
   - cevapsız 14 soruda "bilmiyorum" oranı.

   Bankacılık uygulamasında kaynakta olmayan bilgiyi uydurmamak, birkaç puanlık doğruluktan daha önemlidir. Fark yine 5 puandan azsa 3. adıma geçilir.
3. **İşletme.** Hâlâ başa baş kalan modeller arasında öncelik şöyledir:
   1. yerelde çalışan model (Gemma 4: veri kurum dışına çıkmaz, çağrı başına maliyet yoktur),
   2. ortalama cevap süresi düşük olan.

## Uygulama (5 Aralık 2026, puanlar açıldıktan sonra)

Kaynak: `deneyler/sonuclar/faz5/ozet.md`

1. **Doğruluk:** deepseek-flash 84,9 · gpt-6.1-terra 82,6 · gemma4 78,5.
   - Terra, DeepSeek'e 2,3 puan yakın; 2. adıma geçer.
   - Gemma 6,4 puan geride; elenir.
2. **Güvenilirlik:**
   - Terra: (sadakat tam %100 + "bilmiyorum" %100) / 2 = **100,0**
   - DeepSeek: (%94,9 + %100) / 2 = **97,4**

   Fark 2,6 puan, 5'ten az; 3. adıma geçilir.
3. **İşletme:** İki model de yerel değil. Ortalama cevap süresi Terra'da 3,7 sn, DeepSeek'te 8,2 sn.

**Kurala göre seçilen: gpt-6.1-terra.** Eren 5 Aralık 2026'da onayladı.

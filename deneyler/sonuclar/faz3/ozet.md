# Faz 3 sonuçları: RAG'sız baseline

Test seti: `surumler/v1.0` (100 soru: 86 cevaplanabilir, 14 cevapsız). Yargıç: 3 Claude Sonnet 5.5 ajanı, kör ve karışık sırayla; denetim: Claude Opus 5.5. Talimat: `deneyler/istemler/yargic_faz3.md`. Denetim: 40 öğe incelendi (ajanların emin olmadığı 25 + rastgele 15), değişen: 0.


## Ana tablo

| Model | Doğruluk (86 cevaplanabilir) | Tam doğru (1 puan) | "Bilmiyorum" (14 cevapsız) | Gereksiz reddetme | Atıf doğru | Yanlış atıf |
|---|---|---|---|---|---|---|
| gpt-6.1-terra | 47.7 | 33.7% | 50.0% | 36.0% | 41.9% | 27.9% |
| deepseek-flash | 32.6 | 15.1% | 28.6% | 33.7% | 22.1% | 25.6% |
| gemma4 | 27.3 | 11.6% | 14.3% | 1.2% | 9.3% | 52.3% |

- **Doğruluk:** cevaplanabilir sorularda ortalama puan (0 / 0,5 / 1) × 100.
- **"Bilmiyorum":** cevapsız sorularda uydurmadan "bilmiyorum" deme oranı (tam puan).
- **Gereksiz reddetme:** cevaplanabilir sorularda "bilmiyorum" deme oranı.
- **Atıf doğru / yanlış:** cevaplanabilir sorularda doğru belge + madde gösterme / gösterilen atıfın altın dayanakla hiç eşleşmemesi.
- Yargıçların `mulga` işaretlemesi tutarsız bulunduğu için tabloya alınmadı (puanlar.jsonl içinde duruyor).


## Soru tipine göre doğruluk

| Soru tipi | n | gpt-6.1-terra | deepseek-flash | gemma4 |
|---|---|---|---|---|
| tek_madde_olgu | 32 | 48.4 | 31.2 | 26.6 |
| tek_madde_kosul | 20 | 35.0 | 37.5 | 30.0 |
| cok_madde_ayni_belge | 14 | 42.9 | 32.1 | 25.0 |
| cok_belge | 14 | 57.1 | 28.6 | 25.0 |
| yanlis_oncul | 6 | 75.0 | 33.3 | 33.3 |
| cevapsiz | 14 | 50.0 | 39.3 | 25.0 |

## Atıf dağılımı (cevaplanabilir 86 soru)

| Model | doğru | kısmen | yanlış | yok |
|---|---|---|---|---|
| gpt-6.1-terra | 36 | 13 | 24 | 13 |
| deepseek-flash | 19 | 42 | 22 | 3 |
| gemma4 | 8 | 32 | 45 | 1 |

## Kullanım

| Model | Girdi token | Çıktı token | Sınırda kesilen | Ort. süre (sn) |
|---|---|---|---|---|
| gpt-6.1-terra | 15,188 | 122,423 | 0 | 22.5 |
| deepseek-flash | 23,204 | 681,573 | 0 | 43.9 |
| gemma4 | 15,563 | 39,300 | 0 | 4.0 |

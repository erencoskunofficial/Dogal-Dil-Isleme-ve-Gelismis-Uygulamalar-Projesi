# Faz 5 sonuçları: RAG + model

Test seti: `surumler/v1.0` (100 soru: 86 cevaplanabilir, 14 cevapsız). Her soruya Faz 4'te seçilen aramanın (fıkra + multilingual-e5-large, `deneyler/faz4/ara.py`) ilk 5 fıkrası bağlam olarak verildi; üç model aynı bağlamı gördü (`baglam.jsonl`). Yargıç: 3 Claude Sonnet 5.5 ajanı, kör ve karışık sırayla; denetim: Claude Opus 5.5. Talimat: `deneyler/istemler/yargic_faz5.md`. Denetim: 88 öğe incelendi (ajanların emin olmadığını işaretlediği 49 öğe, bütün "kısmen" atıflar, sadakati tam olmayanlar ve 0 puanlılar + rastgele 15; 2 Opus denetçi), değişen: 27. Denetimde atıf için tek kural uygulandı: modelin "uygulanmaz" diye ayırdığı ya da cevabı destekleyen ek kaynak atıfları "kısmen"e düşürmez.


## Ana tablo

| Model | Doğruluk (86 cevaplanabilir) | Tam doğru (1 puan) | "Bilmiyorum" (14 cevapsız) | Gereksiz reddetme | Atıf doğru | Yanlış atıf | Sadakat tam |
|---|---|---|---|---|---|---|---|
| gpt-6.1-terra | 82.6 | 72.1% | 100.0% | 7.0% | 94.2% | 1.2% | 100.0% |
| deepseek-flash | 84.9 | 76.7% | 100.0% | 5.8% | 94.2% | 1.2% | 94.9% |
| gemma4 | 78.5 | 64.0% | 92.9% | 3.5% | 91.9% | 1.2% | 91.3% |

- **Doğruluk:** cevaplanabilir sorularda ortalama puan (0 / 0,5 / 1) × 100.
- **"Bilmiyorum":** cevapsız sorularda uydurmadan "bilmiyorum" deme oranı (tam puan).
- **Gereksiz reddetme:** cevaplanabilir sorularda "bilmiyorum" deme oranı.
- **Atıf doğru / yanlış:** cevaplanabilir sorularda doğru belge + madde gösterme / gösterilen atıfın altın dayanakla hiç eşleşmemesi.
- **Sadakat tam:** olgusal iddia içeren cevaplardan (100 sorunun hepsi), bütün iddiaları modele verilen kaynaklarda bulunanların oranı. Doğruluktan bağımsızdır.
- Yargıçların `mulga` işaretlemesi tutarsız bulunduğu için tabloya alınmadı (puanlar.jsonl içinde duruyor).


## RAG'sız (Faz 3) ve RAG'lı (Faz 5) karşılaştırma

| Model | Doğruluk F3 → F5 | Tam doğru F3 → F5 | "Bilmiyorum" F3 → F5 | Gereksiz reddetme F3 → F5 | Atıf doğru F3 → F5 | Yanlış atıf F3 → F5 |
|---|---|---|---|---|---|---|
| gpt-6.1-terra | 47.7 → **82.6** | 33.7% → 72.1% | 50.0% → 100.0% | 36.0% → 7.0% | 41.9% → 94.2% | 27.9% → 1.2% |
| deepseek-flash | 32.6 → **84.9** | 15.1% → 76.7% | 28.6% → 100.0% | 33.7% → 5.8% | 22.1% → 94.2% | 25.6% → 1.2% |
| gemma4 | 27.3 → **78.5** | 11.6% → 64.0% | 14.3% → 92.9% | 1.2% → 3.5% | 9.3% → 91.9% | 52.3% → 1.2% |

## Sadakat dağılımı (100 soru)

| Model | tam | kısmen | değil | uygulanmaz |
|---|---|---|---|---|
| gpt-6.1-terra | 97 | 0 | 0 | 3 |
| deepseek-flash | 94 | 4 | 1 | 1 |
| gemma4 | 84 | 8 | 0 | 8 |

## Soru tipine göre doğruluk

| Soru tipi | n | gpt-6.1-terra | deepseek-flash | gemma4 |
|---|---|---|---|---|
| tek_madde_olgu | 32 | 89.1 | 90.6 | 87.5 |
| tek_madde_kosul | 20 | 87.5 | 90.0 | 80.0 |
| cok_madde_ayni_belge | 14 | 67.9 | 71.4 | 64.3 |
| cok_belge | 14 | 75.0 | 78.6 | 67.9 |
| yanlis_oncul | 6 | 83.3 | 83.3 | 83.3 |
| cevapsiz | 14 | 100.0 | 100.0 | 92.9 |

## Atıf dağılımı (cevaplanabilir 86 soru)

| Model | doğru | kısmen | yanlış | yok |
|---|---|---|---|---|
| gpt-6.1-terra | 81 | 4 | 1 | 0 |
| deepseek-flash | 81 | 4 | 1 | 0 |
| gemma4 | 79 | 6 | 1 | 0 |

## Kullanım

| Model | Girdi token | Çıktı token | Sınırda kesilen | Ort. süre (sn) |
|---|---|---|---|---|
| gpt-6.1-terra | 132,612 | 21,038 | 0 | 3.7 |
| deepseek-flash | 182,178 | 178,671 | 0 | 8.2 |
| gemma4 | 132,961 | 24,179 | 0 | 2.9 |

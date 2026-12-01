# Korpus istatistikleri

Kişi/klasör: `kenan` — üretim: `araclar/korpus_olustur.py`

| Belge | Kaynak | Sayfa | Birim (top.) | Madde-dışı birim | Madde (top.) | Normal | Geçici | Ek | Mülga | Fıkra | Bent | Kelime | Karakter | Ort. madde (kel.) | Medyan | Maks |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5464_banka_kartlari_kanunu | pdf | 19 | 57 | ek bölüm 1, giriş 1 | 55 | 50 | 5 | 0 | 0 | 127 | 36 | 6,147 | 46,255 | 105.9 | 74.0 | 529 |
| 6698_kvkk_kanunu | pdf | 21 | 39 | ek bölüm 2, giriş 1 | 36 | 33 | 3 | 0 | 0 | 121 | 156 | 6,283 | 47,327 | 159.9 | 110.5 | 809 |
| bddk_asgari_odeme_11605 | pdf | 1 | 6 | karar paragrafı 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 114 | 848 | 0 | 0.0 | 0 |
| bddk_kart_yonetmeligi | pdf | 17 | 50 | ek bölüm 11, giriş 1 | 38 | 36 | 2 | 0 | 0 | 121 | 156 | 10,614 | 80,596 | 236.1 | 172.5 | 1029 |
| masak_tedbirler_yonetmeligi | pdf | 26 | 64 | ek bölüm 1, giriş 1 | 62 | 58 | 4 | 0 | 0 | 196 | 108 | 11,905 | 94,143 | 181.3 | 140.0 | 712 |
| tcmb_azami_faiz_tebligi | pdf | 3 | 20 | ek bölüm 1, giriş 1 | 18 | 10 | 8 | 0 | 0 | 24 | 3 | 1,280 | 9,510 | 63.7 | 47.0 | 300 |
| **TOPLAM** (6 belge) | | 87 | 236 | ek bölüm 16, giriş 5, karar paragrafı 6 | 209 | 187 | 22 | 0 | 0 | 589 | 459 | 36,343 | 278,679 | 157.6 | 107.0 | 1029 |

Notlar:
- *Madde (top.)* = normal + geçici + ek + mükerrer maddeler (mülga dahil). *Mülga* = metni tamamen yürürlükten kaldırılmış maddeler.
- Madde uzunluğu istatistikleri mülga olmayan maddeler üzerinden, kelime = boşlukla ayrılmış dizgi.
- Kelime/karakter sayıları temiz tam metin üzerinden (sayfa işaretleri ve dipnotlar hariç).
- Fıkra sayısı yapısal ayrıştırmaya dayanır; numarasız fıkralı eski tip metinlerde sezgiseldir (bkz. SEMA.md). DOCX ekte 'Fıkra' sütunu alt kalem (1.1, 1.2 …) sayısıdır.
- *Madde-dışı birim*: giriş (künye/başlangıç), ek bölüm (son maddeden sonraki cetvel/tablo/son notlar), karar paragrafı (madde yapısı olmayan kurul kararı; yedek bölümleme), ek kalemi (DOCX tebliğ ekinin üst kategorileri). Bunlar madde sayısına ve madde uzunluğu istatistiklerine katılmaz.
- DOCX kaynakta sayfa bilgisi yoktur; sayfa = 1 kabul edilir.

## 5464_banka_kartlari_kanunu
- Bölümleme: madde; birim türleri: {'giris': 1, 'madde': 50, 'gecici': 5, 'ek_bolum': 1}
- Dipnot sayısı: 7; temizlik: {'ust_alt_bilgi_silinen': 0, 'sayfa_no_silinen': 0, 'tireleme_birlestirilen': 0, 'dipnot_ref_ayiklanan': 7, 'tablo_sayisi': 1, 'web_artifakt_silinen': 0, 'devam_paragrafi_birlestirilen': 4, 'duzen': {'govde_punto': 12.0, 'sol_kenar': 71, 'girinti': 106, 'girintili_belge': True, 'sag_kenar': 528, 'girinti_goreli': 35, 'sayfa_sol_kenarlari': [71, 76]}, 'pdf_sha256': '3a682fdc406fed65808dbb40334346065bd5f17e81bddf6078d3251d83d984ed'}
- En uzun 3 madde: gecici5 (None, 529 kel.); md3 (Tanımlar, 367 kel.); md24 (Sözleşme şartları, 306 kel.)

## 6698_kvkk_kanunu
- Bölümleme: madde; birim türleri: {'giris': 1, 'madde': 33, 'gecici': 3, 'ek_bolum': 2}
- Dipnot sayısı: 8; temizlik: {'ust_alt_bilgi_silinen': 0, 'sayfa_no_silinen': 0, 'tireleme_birlestirilen': 1, 'dipnot_ref_ayiklanan': 9, 'tablo_sayisi': 2, 'web_artifakt_silinen': 0, 'devam_paragrafi_birlestirilen': 9, 'duzen': {'govde_punto': 12.0, 'sol_kenar': 71, 'girinti': 106, 'girintili_belge': True, 'sag_kenar': 528, 'girinti_goreli': 35, 'sayfa_sol_kenarlari': [71, 73, 78]}, 'pdf_sha256': '1ad27253b0068d4c3d991b92b68c6bc1104439430160f4350a3f04fbb211f2b5'}
- En uzun 3 madde: md21 (Kişisel Verileri Koruma Kurulu, 809 kel.); md9 (Kişisel verilerin yurt dışına aktarılması, 667 kel.); md27 (Personele ve özlük haklarına ilişkin hükümler, 497 kel.)

## bddk_asgari_odeme_11605
- Bölümleme: yedek_paragraf; birim türleri: {'paragraf': 6}
- Dipnot sayısı: 0; temizlik: {'ust_alt_bilgi_silinen': 0, 'sayfa_no_silinen': 0, 'tireleme_birlestirilen': 0, 'dipnot_ref_ayiklanan': 0, 'tablo_sayisi': 0, 'web_artifakt_silinen': 0, 'devam_paragrafi_birlestirilen': 1, 'duzen': {'govde_punto': 12.0, 'sol_kenar': 69, 'girinti': 105, 'girintili_belge': True, 'sag_kenar': 529, 'girinti_goreli': 36, 'sayfa_sol_kenarlari': [69]}, 'pdf_sha256': 'c5411440afd0806671ca51fe43d5d8e49b7e9c9b1d93346fa9aed78fd78dfd34'}
- En uzun 3 madde: 

## bddk_kart_yonetmeligi
- Bölümleme: madde; birim türleri: {'giris': 1, 'madde': 36, 'gecici': 2, 'ek_bolum': 11}
- Dipnot sayısı: 6; temizlik: {'ust_alt_bilgi_silinen': 0, 'sayfa_no_silinen': 12, 'tireleme_birlestirilen': 0, 'dipnot_ref_ayiklanan': 0, 'tablo_sayisi': 11, 'web_artifakt_silinen': 1, 'devam_paragrafi_birlestirilen': 14, 'duzen': {'govde_punto': 10.0, 'sol_kenar': 33, 'girinti': 56, 'girintili_belge': True, 'sag_kenar': 563, 'girinti_goreli': 23, 'sayfa_sol_kenarlari': [33, 87, 111, 119]}, 'pdf_sha256': '53f4e830dd9c421558cfa785104a19cc5ef7b513f6cf0f013ff5a8090a7f6344'}
- En uzun 3 madde: md17 (Sözleşme şartları, 1029 kel.); md27-A (Teknik altyapıya ilişkin hususlar, 841 kel.); md12 (Ana sözleşme değişiklikleri ile pay edinim ve devirleri, 767 kel.)

## masak_tedbirler_yonetmeligi
- Bölümleme: madde; birim türleri: {'giris': 1, 'madde': 58, 'gecici': 4, 'ek_bolum': 1}
- Dipnot sayısı: 1; temizlik: {'ust_alt_bilgi_silinen': 14, 'sayfa_no_silinen': 0, 'tireleme_birlestirilen': 0, 'dipnot_ref_ayiklanan': 0, 'tablo_sayisi': 1, 'web_artifakt_silinen': 14, 'devam_paragrafi_birlestirilen': 11, 'duzen': {'govde_punto': 9.0, 'sol_kenar': 99, 'girinti': 128, 'girintili_belge': True, 'sag_kenar': 456, 'girinti_goreli': 29, 'sayfa_sol_kenarlari': [99, 111]}, 'pdf_sha256': '6410abe9724e3f2e3ba4c427d85d2c980a528526a16e5d71869c384f80cf71f6'}
- En uzun 3 madde: md24-A (Kripto varlık transferleri, 712 kel.); md4 (Yükümlü, 684 kel.); md8 (Dernek ve vakıflarda kimlik tespiti(1), 500 kel.)

## tcmb_azami_faiz_tebligi
- Bölümleme: madde; birim türleri: {'giris': 1, 'madde': 10, 'gecici': 8, 'ek_bolum': 1}
- Dipnot sayısı: 0; temizlik: {'ust_alt_bilgi_silinen': 0, 'sayfa_no_silinen': 0, 'tireleme_birlestirilen': 0, 'dipnot_ref_ayiklanan': 0, 'tablo_sayisi': 1, 'web_artifakt_silinen': 0, 'devam_paragrafi_birlestirilen': 1, 'duzen': {'govde_punto': 11.0, 'sol_kenar': 83, 'girinti': 112, 'girintili_belge': True, 'sag_kenar': 514, 'girinti_goreli': 29, 'sayfa_sol_kenarlari': [83]}, 'pdf_sha256': 'de3a8e1ffeeb8128c5da4fa11a20906cb7272420e4a56dc01ae7dcb433d32e0a'}
- En uzun 3 madde: gecici5 (Kredi kartı borçlarının yapılandırılmasında uygulanacak azami faiz oranları, 300 kel.); md4 (Azami akdi faiz oranlarının belirlenmesi, 226 kel.); md5 (Azami gecikme faiz oranlarının belirlenmesi, 64 kel.)

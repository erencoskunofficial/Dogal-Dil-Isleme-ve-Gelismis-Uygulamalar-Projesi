# HANDOFF — Bankacılık Mevzuatı RAG Projesi

Son güncelleme: 18 Aralık 2026 (Faz 6 + sohbet arayüzü v2 + giriş sayfası + Faz 8) · Yazan: Claude (Eren'in oturumu) · Yeni bir ajan ya da yeni bilgisayar bu dosyayla devam eder.

## Hedef
Türk bankacılık mevzuatı üzerinde **kaynak atıflı RAG** sistemi ve buna ait akademik bildiri. Ekip: **Eren** (kullanıcı) ve **Kenan**. Plan: `Proje_Plani.docx`, fazlar 1–8.

## Yeni ajan için: kaldığımız yer (18 Aralık 2026)

- **Faz 1–6 bitti.** Uygulama (RAG + gpt-6.1-terra, web arayüzü, Docker) yazıldı ve test edildi: `FAZ6_RAPOR.md`.
- **Aynı gün sohbet arayüzü (v2) eklendi** (commit `a84e503`). React arayüzü, streaming, geçmiş sohbetler, bağlam göstergesi ve otomatik sıkıştırma var. Ayrıntı aşağıda, "Sohbet arayüzü (v2)" bölümünde.
- **Sıradaki iş Faz 7 (canlıya alma).** Başlamadan Eren'e sorulacaklar:
  - hangi sunucu/ortam (en az 8 GB RAM; aşağıdaki "Bilinen sorun"a bakın);
  - alan adı ve HTTPS;
  - herkese açık mı, yoksa erişim kısıtlı mı (şifre/IP).
- **18 Aralık: giriş sayfası eklendi** (commit `b7fc268`). Tek kullanıcılı (admin) oturum koruması ve Cloudflare Tunnel ile telefondan geçici erişim; sunum için yapıldı. Ayrıntı aşağıda, "Giriş sayfası" bölümünde.
- **Faz 8 bitti.** ICMUSTED 2026 bildirisi gönderildi, kabul edildi, ücret ödendi, sunum 18 Aralık'ta yapıldı. Bildiri kitabı 28 Aralık'ta çıkacak. Ayrıntı aşağıda, "Faz 8" bölümünde.
- Bildiri dosyaları (`bildiri/`) Faz 6'nın yazıldığı bilgisayardan farklı bir bilgisayarda hazırlandı; 18 Aralık'a kadar git'te yoktu.
- **Okuma sırası:**
  1. bu dosya;
  2. `FAZ6_RAPOR.md` ve bu dosyadaki "Sohbet arayüzü (v2)" bölümü;
  3. `uygulama/README.md`;
  4. `deneyler/sonuclar/faz5/ozet.md`;
  5. `deneyler/faz5_secim_kurali.md`.
- **Eren'in çalışma tercihi:** Türkçe yazışır. Hızlı ilerlemek ister. "Tekrar tartışmayın" denen kararları yeniden açmayın.

## Şu anki durum

| Faz | Durum |
|---|---|
| 1. Literatür ve gereksinim | ✅ Bitti (`Literatur_Taramasi.docx`, `Bankacilik_Mevzuati_Alt_Alan_Secimi.docx`) |
| 2.1 Korpus | ✅ 13 belge, 565 yapısal birim (madde → fıkra → bent + sayfa) |
| 2.2 Test seti | ✅ 100 soru: E001–E050 (Eren), K001–K050 (Kenan) |
| 2.3 Kalite kontrolü | ✅ Otomatik kontrol 0 hata, bağımsız ajan denetimi yapıldı, **`surumler/v1.0` donduruldu** |
| 2.3 İnsan kontrolü | ⏳ Eren soruları okudu, "okey" dedi. Excel'e resmî ONAY yazılmadı; gerekirse `testseti/birlesik_insan_kontrol.xlsx` |
| 2.4 Faz sonu test raporu | ⏭️ Eren'in kararıyla atlandı |
| 3. RAG'sız baseline | ✅ Bitti (`deneyler/sonuclar/faz3/ozet.md`). Yargıç uyumu kontrolü 5 Aralık'ta yapıldı (20/20) |
| 4. Retrieval karşılaştırması | ✅ Kenan (`teslim_kenan/`, 5 Aralık). Seçilen: **fıkra + multilingual-e5-large**. Faz 5 arayüzü `deneyler/faz4/ara.py`; ayrıntı ve sapmalar `deneyler/faz4/README.md` |
| 5. RAG + model | ✅ 5 Aralık (`deneyler/sonuclar/faz5/ozet.md`). Doğruluk: DeepSeek 84,9 · Terra 82,6 · Gemma 78,5 (Faz 3: 32,6 / 47,7 / 27,3). Seçim kuralı (`deneyler/faz5_secim_kurali.md`, puanlar açılmadan yazıldı) → **gpt-6.1-terra** (Eren onayladı, tekrar tartışmayın). Yeniden çalıştırma: `py -X utf8 -I deneyler/faz5_rag.py baglam` / `sor --model hepsi`, `degerlendir.py hazirla|dogrula|birlestir --faz 5` |
| 6. Yazılım | ✅ 17 Aralık (`FAZ6_RAPOR.md`). FastAPI + Qdrant + SQLite, `docker compose up -d --build` → http://127.0.0.1:8000. Arama 100/100 soruda Faz 5 bağlamıyla aynı; testler geçti. **v2:** React sohbet arayüzü (`arayuz/`, `uygulama/sohbet.py`); eski tek soruluk sayfa `/klasik`. **18 Aralık:** giriş sayfası (`uygulama/giris.py`) |
| **7. Canlıya alma** | **▶️ SIRADAKİ İŞ** (aşağıdaki Faz 6 notlarına bakın) |
| 8. Bildiri ve sunum | ✅ 18 Aralık. ICMUSTED 2026: gönderildi, kabul edildi, ödendi, sunuldu (`bildiri/`). Bildiri kitabı 28 Aralık |

## Yeni bilgisayarda kurulum

```bash
git clone https://github.com/erencoskunofficial/Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi.git
cd Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi
pip install pymupdf python-docx openpyxl
python -X utf8 -I araclar/dondur.py --kontrol v1.0           # "tüm özetler tutarlı" demeli
python -X utf8 -I araclar/soru_dogrula.py --birlesik         # Hata: 0 demeli
```

- Windows'ta `python` yerine `py` kullanılabilir.
- Uygulama (Faz 6) için: kökte `.env.example`'ı `.env` olarak kopyalayıp `OPENAI_API_KEY` yazın, sonra `docker compose up -d --build`. React arayüzü imaj içinde derlenir; yalnızca arayüz geliştirirken `cd arayuz; npm install` gerekir. İlk açılışta model (~2,2 GB) indirilir. Chunk vektörleri 18 Aralık'tan beri repoda (`deneyler/faz4/onbellek/`, 6,9 MB) ve imaja giriyor, bu yüzden kodlama atlanır: model indikten sonra açılış ~35 sn. Daha önce vektörler her bilgisayarda yeniden hesaplanıyordu (30–45 dk). Adım adım kurulum: `uygulama/README.md`, "Docker ile çalıştırma".
- `.gitattributes` dosyasındaki `* -text` ayarı satır sonu dönüşümünü kapatır. Bunu silmeyin; silinirse dondurulmuş dosyaların SHA-256 özetleri bozulur.

## Önemli kararlar (tekrar tartışmayın)
1. **2.1'deki "madde bazında parçalama" chunking değildir.** `maddeler.jsonl` yapısal bir korpustur ve altın etiket ile atıf için sabit referanstır. Chunking yöntemleri (madde, fıkra, sabit 500/1000 token) Faz 4'te bu dosyadan üretilip karşılaştırılacak. Ölçüm `birim_id` üzerinden yapılır.
2. **Deneyler yalnızca `surumler/v1.0/` klasörünü okur.** `korpus/` ve `testseti/` çalışma kopyalarıdır. Değişiklik olursa yeni sürüm (`v1.1`) dondurulur; v1.0'ın üzerine yazılmaz (`dondur.py` buna izin vermez).
3. **Asıl veri JSONL dosyalarıdır.** Excel yalnızca inceleme tablosudur; `araclar/inceleme_tablosu.py` ile üretilir, kararlar `--geri-al` ile JSONL'e geri yazılır.
4. **Belge seçimleri:**
   - Kredi Yönetmeliği'nin 2023 tarihli yeni sürümü alındı; 2006 tarihli eski sürüm mülga.
   - Borç yapılandırma için yalnızca BDDK 11366 kararı korpusta. Eski 11240 ve 10972 kararları `korpus/eren/arsiv/` klasöründe, korpus dışı.
   - TCMB Ücret Tebliği Ek-1 korpusa eklendi.
5. **11366 kararının başvuru süresi doldu.** Bu karara dayanan soruların hepsi geçmiş zamanla yazıldı ve "zamana duyarlı" olarak işaretlendi.

## Veri yapısı (kısa)
- `korpus/<kisi>/maddeler.jsonl`: her satır bir birim. Alanlar: `birim_id` (ör. `5411_bankacilik_kanunu#md73`), `metin`, `fikralar[].bentler[]`, `sayfa_baslangic/bitis`, `baslik`, `ust_yapi`, `mulga`. Ayrıntılar `korpus/SEMA.md` içinde.
- `testseti/<kisi>_sorular.jsonl`: alanlar `soru`, `soru_tipi`, `zorluk`, `persona`, `cevaplanabilir`, `beklenen_cevap`, `anahtar_bilgiler`, `dayanaklar[{birim_id, fikra, bent, sayfa, alinti}]`, `notlar`. Şema `testseti/SORU_TASARIMI.md` içinde.
- **Soru tipleri (kişi başı):** tek_madde_olgu 16, tek_madde_kosul 10, cok_madde_ayni_belge 7, cok_belge 7, cevapsiz 7, yanlis_oncul 3.
  - Cevapsız sorular: E041–E047, K022, K044, K045, K046, K048, K049, K050.
  - Bunlarda doğru davranış "korpusta yok" demektir.
  - K048 ve K050 sınırda: "ceza var ama tutarı korpusta yok" diyen cevap doğru sayılmalı.

## Faz 3 özeti (2 Aralık 2026)

**Kararlar (tekrar tartışmayın):**
- Modeller: `gpt-6.1-terra` (OpenAI), `deepseek-flash` (DeepSeek), Gemma 4 (`gemma4` = gemma-4-26b-a4b-awq, vLLM `http://192.168.0.239:5521/v1`, Forti VPN gerekir). Faz 3'te eleme yok; üçü de Faz 5'e girer, uygulama için tek model Faz 5 sonunda seçilir. Claude modelleri aday değil, çünkü yargıç Claude.
- Metrikler (az tutuldu): doğruluk (0/0,5/1), cevapsız sorularda "bilmiyorum" oranı, atıf doğruluğu; Faz 5'te + sadakat. Faz 4: Recall@5 ve MRR@10.
- Yargıç: 3 Claude Sonnet 5.5 ajanı kör puanlar (talimat `deneyler/istemler/yargic_faz3.md`), Claude Opus 5.5 denetler. API anahtarı yok; Claude Code aboneliği.
- API anahtarları kökteki `.env` dosyasında (gitignore'da): `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`.

**Sonuç:** Doğruluk Terra 47,7 · DeepSeek 32,6 · Gemma 27,3. Gemma neredeyse hiç "bilmiyorum" demiyor, atıflarının %52'si yanlış; Terra ve DeepSeek cevaplanabilir soruların ~%35'inde gereksiz reddediyor. Maliyet < 1,5 $.

**Yeniden çalıştırma:**
```bash
py -X utf8 -I deneyler/faz3_baseline.py --model hepsi      # kaldığı yerden devam eder
py -X utf8 -I deneyler/degerlendir.py hazirla|dogrula|birlestir
```
Notlar: Terra `temperature` kabul etmiyor (varsayılan 1); DeepSeek düşünme modunda, çıktı sınırı 16.000.

**Açık işler:**
1. ✅ Yargıç uyumu (5 Aralık): Faz 5'ten dengeli 20 öğe (`deneyler/insan_kontrol.py`, `sonuclar/faz5/insan_kontrol/`); Eren 20/20 Claude kararını doğru buldu (%100; %95 güven aralığının alt sınırı ≈ %83). Kontrolcü Claude puanını görerek karar verdi: bildiride "insan doğrulaması" diye yazılır, bağımsız puanlama denmez.
2. ✅ Faz 5 yapıldı (5 Aralık). Faz 4 kararı (tekrar tartışmayın): Kenan'ın sonuçlarına güvenildi, testler yeniden koşulmadı; EmbeddingGemma kapsam dışı.
3. `Proje_Plani.docx` 3.3 ve 5.1 satırları güncellenmeli (eleme yok, 3 model devam). Hâlâ açık; aşağıdaki "Açık işler"e bakın.

## Faz 6 özeti (17 Aralık 2026)

**Ne yapıldı** (bu oturumda, Eren'in onayıyla):
- Bu bilgisayardaki klon 7 commit gerideydi; `git pull` ile güncellendi.
- **6.1 API ve arayüz (FastAPI):**
  - `POST /api/sor` → cevap + 5 kaynak (belge, madde, fıkra, sayfa, metin, resmî metin bağlantısı);
  - `POST /api/geri-bildirim` (1 / -1 + isteğe bağlı yorum);
  - `GET /api/belgeler`;
  - `GET /api/saglik`;
  - `/docs` (Swagger);
  - `/` tek sayfalık Türkçe arayüz (`uygulama/statik/`). Cevaptaki `[Kaynak N]` tıklanınca ilgili kart açılır.
- **6.2 Veritabanı:**
  - Qdrant 1.20.4: koleksiyon `mevzuat_fikra_e5large_<parmak_izi>`, 1.684 nokta, 1.024 boyut, kosinüs, `exact=True`.
  - SQLite: `sorgular` ve `geri_bildirim` tabloları. Tasarım: `uygulama/VERITABANI.md`.
- **6.3 Docker:**
  - konteynerler: `api` (python:3.13-slim, CPU torch, root olmayan kullanıcı) ve `qdrant`;
  - volume'lar: `hf_onbellek`, `embedding_onbellek`, `uygulama_veri`, `qdrant_veri`;
  - port yalnızca `127.0.0.1:8000`; `TZ=Europe/Istanbul`.
- **6.4 Testler:** sonuçlar `FAZ6_RAPOR.md`'de.

| Test | Sonuç |
|---|---|
| Birim (`testler/test_birim.py`) | 16/16 |
| Entegrasyon (`testler/test_entegrasyon.py`) | 5/5. **Qdrant araması 100/100 soruda Faz 5'te modele verilen ilk 5 fıkrayla aynı ve aynı sırada.** Madde düzeyinde Hit@5 83/86 = 0,965 |
| Canlı (`testler/test_canli.py`, gerçek Terra) | 2/2: E001 doğru, cevapsız E041'de uydurma yok |
| Smoke (`testler/smoke.py`, Docker) | 8/8, üç kez |
| Tarayıcıda arayüz | Cevap, kaynak kartları, resmî metin bağlantısı çalışıyor |

**Dosyalar:**

| Yol | İş |
|---|---|
| `uygulama/ayarlar.py` | Ortam değişkeni / `.env` okuma, sabitler (model, k=5, koleksiyon adı) |
| `uygulama/rag.py` | Soru → arama → Terra → cevap. İstem `faz5_rag`'dan, model ayarı `faz3_baseline.MODELLER`'den içe aktarılır |
| `uygulama/arama.py` | Qdrant koleksiyonunu kurar/arar. Vektörler `deneyler/faz4/ara.py` ile üretilir |
| `uygulama/kayit.py` | SQLite şeması ve yazma |
| `uygulama/api.py` | FastAPI uç noktaları, açılış (Qdrant hazırlığı + 6 ısınma araması) |
| `uygulama/statik/` | `index.html`, `stil.css`, `uygulama.js` |
| `testler/` | Birim, entegrasyon, canlı, smoke testleri; `pytest.ini` kökte |
| `deneyler/faz4/ara.py` | Yalnızca iki genel fonksiyon eklendi: `soru_vektorleri`, `chunk_vektorleri`. Davranış değişmedi |

**Kararlar (tekrar tartışmayın):**
- Uygulama istem, kaynak biçimi ve model ayarlarını deney betiklerinden içe aktarır, kopyalamaz. Bu sayede Faz 5 sonucu (doğruluk 82,6, sadakat %100) uygulama için de geçerlidir. Bu dosyalar değişirse Faz 5 sonucu geçersiz olur.
- Vektörler fp32 kalır; fp16, Faz 4/5 vektörlerini değiştirir.
- Qdrant'ta `exact=True`.
- Kişi bilgisi (IP, oturum) tutulmaz; yalnızca soru metni saklanır.

**Git'te olmayan, bu bilgisayarda duran şeyler** (yeni bilgisayarda yeniden oluşur):
- `.env`: Eren'in OpenAI anahtarı. Ajan anahtarı sohbette istemesin; Eren dosyaya kendisi yazar.
- `.venv/`: Python 3.13, torch 2.15.0+cpu ve `uygulama/requirements.txt`. `pip` bağımlılık çözümünde iki kez takıldı, bunun yerine şu kullanılmalı:
  ```
  uv pip install --python .venv/Scripts/python.exe -r uygulama/requirements.txt pytest httpx
  ```
- `deneyler/faz4/onbellek/e5large_fikra_f6dc57c14125de68.npy`: chunk vektörleri; Docker volume'undan kopyalandı.
- Docker volume'ları:
  - içerik: model, vektörler, Qdrant verisi, SQLite;
  - SQLite'ta 4 test sorgusu var; ilk ikisi UTC zamanlı, sonra TZ ayarlandı;
  - konteynerler `docker compose up -d` ile ayakta bırakıldı; durdurmak için `docker compose down`.

**Bilinen sorun: arama gecikmesi.**
- **Belirti:** Bu bilgisayarda (7,4 GB RAM, Docker'a 3,5 GB) uygulama boşta kaldıktan sonraki ilk aramada soru kodlaması 6–16 sn sürüyor; sıcakken ~1 sn. Model cevabı 4–9 sn.
- **Neden:** Bellek. fp32 e5-large tek başına 2,2 GB.
- **Denenenler:**
  - Ağırlıkları mmap yerine normal belleğe kopyalamak çözmedi.
  - Açılıştaki 6 ısınma araması yalnızca açılıştan hemen sonraki gecikmeyi azaltıyor.
  - Windows'ta doğrudan çalıştırınca da kodlama 2,6–3,6 sn.
- **Sonuç:** Faz 7 sunucusu ≥ 8 GB RAM olmalı (API konteynerine ≥ 4 GB). Sunucuda tek sorunun kodlanmasının saniyenin altında kalması beklenir; Faz 7'de ölçülmeli.

**Faz 7 için yapılacaklar** (Plan: 7.1 yayına hazırlık, 7.2 dağıtım, 7.3 gerçek kullanıcıyla doğrulama, 7.4 smoke testleri):
1. Sunucu ve erişim kararları Eren'den alınır (yukarıdaki "Yeni ajan için" bölümü).
2. HTTPS ters vekil sunucu (ör. Caddy/Nginx) ve istek sınırı eklenir. Şu an kimlik doğrulama yok.
   - Uygulamayı dışarıya açmadan önce bunlar şart, çünkü her soru OpenAI maliyeti doğurur.
   - 18 Aralık'tan beri tek kullanıcılı giriş var (`GIRIS_SIFRE`); çok kullanıcılı kullanım için yeterli değil.
   - `docker-compose.yml`'deki `127.0.0.1:8000` port bağlaması yalnızca vekil sunucu üzerinden açılmalı.
3. Sunucuda smoke testi:
   ```
   py -X utf8 -I testler/smoke.py --url https://...
   ```
   Süre ölçümü yapılır, arama gecikmesi kontrol edilir.
4. Gerçek kullanıcı denemesi (7.3):
   - SQLite `sorgular` + `geri_bildirim` tabloları bu denemenin verisidir;
   - yedeklemek için: `docker compose cp api:/app/veri/kayitlar.sqlite3 .`;
   - KVKK: kullanıcılar soruya kişisel bilgi yazabilir, kayıtlar paylaşılmadan önce gözden geçirilmeli.
5. Doğrulama ve test raporu `FAZ7_RAPOR.md` olarak yazılır.
6. **Sohbet arayüzü için kullanıcı ayrımı:** Şu an bütün sohbetler herkese aynı listede görünüyor. Dışarı açmadan önce kullanıcı ya da oturum bazlı ayrım gerekir (aşağıya bakın).

## Sohbet arayüzü (v2, 17 Aralık 2026, commit `a84e503`)

**Neden yapıldı:** Eren eski arayüzü yetersiz buldu. İki sorun vardı: "merhaba" yazınca bile mevzuat araması yapılıyordu, ve sohbet hissi yoktu. İstenenler: modern React ön yüz, streaming, geçmiş sohbetlere dönüp devam edebilme, mesajları hatırlama, bağlam dolunca sıkıştırma ve bağlam doluluğunun görünmesi ("Claude Code / Hermes gibi").

**Dosyalar:**

| Yol | İş |
|---|---|
| `arayuz/` | React 19 + Vite + Tailwind 4 + TypeScript. Bileşenler `src/components/` altında: kenar çubuğu, mesaj, kaynak listesi, bağlam göstergesi, yazma kutusu, boş ekran. API ve SSE okuma `src/api.ts`'te. `npm run dev` (5173, /api → 8000), `npm run build` → `dist/` |
| `uygulama/sohbet.py` | Bir sohbet turunu yönetir. Olay akışı (SSE) üretir: `durum`, `arama`, `kaynaklar`, `sikistirma`, `parca`, `bitti`, `hata` |
| `uygulama/baglam.py` | tiktoken `o200k_base` ile token sayımı, modele gidecek mesajların kurulması, sıkıştırma kararı |
| `uygulama/kayit.py` | Yeni `sohbetler` ve `mesajlar` tabloları (eski veritabanına sütun ekleyen geçiş dahil). Şema `uygulama/VERITABANI.md`'de |
| `uygulama/api.py` | `/api/sohbetler` uç noktaları (liste, oluştur, oku, adlandır, sil, `/mesaj` SSE, `/sikistir`); `/` → React, `/s/<id>` → React, `/klasik` → eski sayfa. `/api/sor` aynen duruyor |
| `Dockerfile` | İki aşamalı: node:24-slim React'i derler, Python imajına `arayuz/dist` kopyalanır. İmaj adı `mevzuat-soru-cevap:2.0`. tiktoken kodlaması derlemede indirilir |
| `testler/test_sohbet.py` | Sohbet testleri; `testler/smoke.py`'ye sohbet akışı eklendi |

**Bir tur nasıl işler** (`SohbetServisi.mesaj_gonder`):
1. **Bağlam kontrolü:** Bu turun kaynaklarıyla (`KAYNAK_PAYI` = 3.000 token) bağlam `BAGLAM_PENCERESI` × %75'i (32.000 × 0,75) aşacaksa, eski mesajlar önce özetlenir.
   - Son 4 mesaj korunur; yetmezse son 2 mesaj korunur.
   - Özet `rol='ozet'` olan bir mesaj olarak kullanıcı mesajından önce yazılır; arayüzde ayraç olarak görünür.
2. **Kullanıcı mesajı kaydedilir.**
3. **Yönlendirme:**
   - Açık selamlaşma ve teşekkür mesajları (`kucuk_konusma` regex'i) model çağrısı yapılmadan tanınır.
   - Diğer mesajlarda hızlı bir çağrı yapılır (`reasoning_effort=none`, JSON şeması). Çıktısı: `arama_gerekli`, `sorgu` (takip sorusunu tek başına anlaşılır hâle getirir), `baslik`.
4. **Arama:**
   - Sohbette henüz arama yapılmadıysa sorgu kullanıcının kendi cümlesidir (Faz 5 ile aynı) ve yönlendirmeyle paralel başlar.
   - Sonraki turlarda yönlendirmenin yeniden yazdığı sorgu kullanılır.
   - Kaynak kartları cevaptan önce gönderilir.
5. **Cevap:**
   - Mevzuat turunda: Faz 5 sistem istemi + varsa özet + özetten sonraki geçmiş + Faz 5 biçiminde "Mevzuat kaynakları: … Soru: …", Faz 5 model ayarlarıyla, akışlı.
   - Arama yapılmayan turda: `SOHBET_ISTEMI`, akıl yürütme kapalı (hızlı).
   - Eski turların kaynak metinleri modele taşınmaz.
6. **Kayıt:** Cevap `mesajlar` ve `sorgular` tablolarına yazılır; geri bildirim `sorgu_id` ile bağlanır. Durdurulan cevap yarım metniyle `durum='durduruldu'` olarak saklanır.
7. **Başlık:** Kullanıcı elle değiştirmediyse (`baslik_elle = 0`) ilk mevzuat sorusundan üretilir.

**Kararlar (tekrar tartışmayın):**
- **Araç çağırma yerine ayrı yönlendirme çağrısı:** gpt-6.1-terra, Chat Completions'ta araç çağırmayı yalnızca `reasoning_effort='none'` ile kabul ediyor (HTTP 400). Faz 5 cevapları ise akıl yürütme açıkken üretildi. Mevzuat cevabını Faz 5 ayarlarıyla üretmek için yönlendirme ayrı bir çağrı yapıldı.
- **Faz 5 ile aynılık:** Geçmişi olmayan bir sohbetin ilk mevzuat sorusunda modele giden mesajlar Faz 5'tekiyle birebir aynı (`test_ilk_soru_faz5_ile_birebir_ayni`). Faz 5 doğruluğu bu durumda geçerli; **çok turlu sohbetler ölçülmedi.** Bildiride böyle yazılmalı.
- **Bağlam bütçesi:** 32.000 token, modelin teknik sınırı değil, maliyet ve gecikme bütçesidir. `ayarlar.py`'de değiştirilebilir.

**Ölçümler** (bu bilgisayar, Docker, smoke testi):

| Mesaj | İlk kelime | Toplam |
|---|---|---|
| "merhaba" | 2,3 sn | 2,7 sn |
| İlk mevzuat sorusu | 8,9 sn | 12,1 sn |
| Takip sorusu | 10–12 sn | 13–15 sn |

- Gecikmenin çoğu modelin akıl yürütmesi (~9 sn), yönlendirme çağrısı (2–5 sn) ve bu makinedeki yavaş arama.
- Arayüz bu sürede adımları canlı gösteriyor.

**Testler:**
- `pytest -m "not entegrasyon"`: 35/35.
- `testler/smoke.py`: 15/15. Sohbette selamlaşma, soru ve takip sorusu kontrol ediliyor.
- Tarayıcıda denendi: geçmiş sohbet, kaynak kartları, bağlam göstergesi, tema. Konsolda hata yok.

**Açık kalanlar:**
- **Kullanıcı ayrımı yok:** Herkes bütün sohbetleri görüyor. 18 Aralık'taki giriş sayfası tek bir admin hesabıdır; ayrımı çözmez, yalnız yabancı erişimi engeller. Faz 7'de en basit çözüm: tarayıcıda rastgele bir oturum kimliği (çerez) üretip `sohbetler` tablosuna `oturum` sütunu eklemek ve listeyi bu sütuna göre süzmek. Ya da giriş sistemi kurmak.
- **Çok turlu doğruluk ölçülmedi.** İstenirse 100 sorudan takip soruları türetilip değerlendirilebilir.
- **[Kaynak N] rozetleri:** Arayüzde tıklanabilir rozet olarak hazır, ama Faz 5 istemi modelden bunu istemiyor; model genelde cevap sonunda "Kaynaklar:" satırı yazıyor. İstem değişirse Faz 5 sonucu geçersiz olur.

## Giriş sayfası (18 Aralık 2026, commit `b7fc268`)

Sunumda uygulamayı telefondan göstermek için eklendi. Ayrıntı: `uygulama/README.md`, "Giriş ve telefondan erişim".
- `.env`'de `GIRIS_KULLANICI` / `GIRIS_SIFRE` tanımlıysa `/api/saglik` dışındaki bütün API ve `/docs` oturum ister. `GIRIS_SIFRE` boşsa giriş kapalıdır.
- HMAC imzalı oturum çerezi (7 gün, HttpOnly, SameSite=Lax, HTTPS'te Secure). Aynı adresten 5 dakikada 5 hatalı denemeden sonra 429.
- Arayüzde giriş ekranı ve çıkış düğmesi. Testler: `testler/test_giris.py` (6 test); smoke testi giriş açıkken de çalışır.
- Telefondan erişim: `cloudflared tunnel --url http://127.0.0.1:8000` geçici bir `trycloudflare.com` adresi açar. **Tünelden önce `GIRIS_SIFRE` tanımlı olmalı**, yoksa her soru OpenAI hesabından ücret düşer.
- Bu, Faz 7 (kalıcı sunucu, alan adı, çok kullanıcı) değildir.

## Faz 8: Bildiri ve sunum — ICMUSTED 2026 (✅ 18 Aralık 2026)

**Durum:** Eren 18 Aralık'ta teyit etti: bildiri gönderildi, kabul edildi, kayıt ücreti ödendi, sunum yapıldı. Kalan tek adım: bildiri kitabı (ISBN'li) 28 Aralık'ta yayımlanacak. Gönderim sonrası hakem önerisi dışında metinde düzeltme yapılamaz.

**Kongre:** https://icmusted.com/. 3rd Int. Conf. on Multidisciplinary Sciences and Technological Developments, 18–21 Aralık 2026, Erzurum, hibrit. Sunum online (MS Teams), Türkçe; sunan Eren (katılım belgesi sunanın adına düzenlenir). ÜAK koşullarını sağlıyor.

**Bildiri:**
- **Başlık:** "Source-Grounded Retrieval-Augmented Generation For Turkish Regulatory Texts: Comparing Retrieval Strategies And Large Language Models". Eren'in şirketinin Ar-Ge teşviki için başlıkta "banking" geçmemeli (Ar-Ge müdürünün isteği); gövde değişmedi.
- **Yazarlar:** Eren Coşkun (sorumlu yazar ve sunan, BTÜ Bilgisayar Mühendisliği, yüksek lisans) ve Kenan Taşavlı (İngilizce metinde "Tasavli", BTÜ Yapay Zekâ ve Makine Öğrenmesi).
- **Dosyalar** (`bildiri/`):
  - `ICMUSTED2026_bildiri.docx` + `.pdf`: gönderilen İngilizce tam metin, 5 sayfa. `py -X utf8 -I bildiri/olustur_bildiri.py` ile kongre şablonundan üretilir; metin betiğin İÇERİK bölümündedir.
  - `ICMUSTED2026_form.docx`: gönderim formu (`bildiri/doldur_form.py`).
  - `ICMUSTED2026_sunum.pptx`: 14 slaytlık Türkçe sunum. Üreten betik yok; PowerPoint'te düzenlendi.
  - `ICMUSTED2026_bildiri_TR.docx` + `.pdf`: hoca (Adem Avcı) için Türkçe sürüm, `bildiri/icerik_tr.py`'den üretilir (`olustur_bildiri.py tr`). **7 Aralık düzeltmeleri bu sürüme işlenmedi.** `ICMUSTED2026_bildiri_TR.md` eski düz kopyadır.
  - `kongre/`: kongre sitesinden indirilen şablon ve form.
- **Hoca geri bildirimi (7 Aralık) uygulandı:** sınırlılıklar bölümü çıkarıldı. Parçalama yöntemi 3'ten 2'ye indi (sabit pencere ve EmbeddingGemma metinden çıkarıldı). 565/561 ve 1.651/1.684 farkı açıklandı: 4 mülga birim hariç; fıkrasız 44 birim tek parça → 1.695; 15 karakterden kısa 11 parça temizlikte atıldı → 1.684. Tablo 3'e nDCG@5 ve bileşik skor eklendi.
- **İçerik kararları:** Kısa ve sade (küçük kongre). Değerlendirme "kapalı kaynak LLM yargıç (Claude Sonnet 5.5, Opus 5.5 denetim) + yazar kontrolü (20/20)" diye anlatıldı; "bağımsız puanlama" denmedi. Sapmalar dürüstçe yazıldı: EmbeddingGemma yok, arama seçimi bileşik skorla (Kenan), yargıç Claude olduğu için Claude modelleri aday değil. Bildiri Faz 5'e kadar olan deneyleri anlatır; Faz 6 uygulaması ve sohbet arayüzü bildiride yok.
- **Sunum akışı:** problem → yaklaşım → derlem (13 belge) → test seti (100 soru) → arama sonuçları → deney düzeni (3 model × RAG'sız/RAG'lı) → değerlendirme → ana sonuç (doğruluk +35–52 puan) → atıf ve uydurma (yanlış atıf %26–52 → %1,2) → soru tipine göre (zayıf nokta: çok hükümlü sorular) → model seçimi (Terra) → sonuç → sonraki adımlar.

## Açık işler (bütün proje)

1. **Faz 7:** yukarıda.
2. **Faz 8:** ✅ Bitti. Bildiri kitabı 28 Aralık'ta çıkınca künyesi (ISBN, sayfa) buraya ve README'ye eklenebilir. Türkçe sürüm 7 Aralık düzeltmelerinden geride. `Doğal dil makale.docx` kökte duruyor, içeriği incelenmedi.
3. **Proje planı:** `Proje_Plani.docx` 3.3 ve 5.1 satırları güncellenmeli (Faz 3'te eleme yok, 3 model devam etti).
4. **2.3 insan kontrolü:** Excel'e resmî ONAY yazılmadı; Eren sözlü "okey" dedi.
5. **Planda yapılmadan kalan maddeler:**
   - 5.3 agentic deneyi (isteğe bağlı, yapılmadı);
   - 5.4 uçtan uca pipeline testleri: Faz 6 testleri bunu büyük ölçüde karşılıyor.

## Araçlar
| Betik | İş |
|---|---|
| `araclar/korpus_olustur.py --kisi X` | PDF/DOCX → `maddeler.jsonl`, `metin/`, `istatistik` |
| `araclar/korpus_dogrula.py --kisi X` | Korpus bütünlük kontrolü |
| `araclar/soru_dogrula.py --birlesik` | Soru kalite kontrolü |
| `araclar/excel_donustur.py` | Kenan'ın Excel formatı → JSONL (bir kez kullanıldı) |
| `araclar/inceleme_tablosu.py --kisi birlesik [--geri-al]` | İnsan kontrolü xlsx |
| `araclar/dondur.py --surum vX --kisiler eren kenan` / `--kontrol vX` | Dondurma / bütünlük |

## Bilinen tuzaklar
- **GitHub push'ta HTTP 408:** Büyük commit'i parçalara bölün. Hata yanıt aşamasında gelebilir; push aslında gitmiş olabilir, önce `git ls-remote origin` ile kontrol edin.
- **Python:** pdftotext Türkçe karakterleri bozuyor; PyMuPDF kullanın. Betikler `-X utf8 -I` ile çalıştırılır.
- **Fıkra ayrımı:** Eski kanunlarda (5411, 5464) fıkra numarası yok; girintiye göre sezgisel olarak ayrıldı.
- **Ayrı yayımlanan ekler:** Kredi Yönetmeliği Ek-1 ve Mevduat Yönetmeliği eki korpusta yok (müşteri sorularıyla ilgisi düşük).

## Raporlar
`FAZ2_EREN_RAPOR.md` · `BIRLESTIRME_RAPORU.md` · `testseti/eren_denetim_raporu.md` · `testseti/*_kalite_raporu.md` · `korpus/*/istatistik.md` · `deneyler/sonuclar/faz3/ozet.md` · `deneyler/faz4/README.md` · `teslim_kenan/kodlar/README.md` · `deneyler/sonuclar/faz5/ozet.md` · `FAZ6_RAPOR.md`

# Faz 6: Bankacılık mevzuatı soru-cevap uygulaması

Kullanıcı sorusunu korpustaki 13 mevzuat belgesinde arar, en yakın 5 fıkrayı **gpt-6.1-terra**'ya verir ve cevabı kaynaklarıyla gösterir. Hat, Faz 5'te ölçülenin aynısıdır:

| Parça | Nereden | Faz 5'teki ölçüm |
|---|---|---|
| Arama: fıkra chunk'ları + multilingual-e5-large, ilk 5 | `deneyler/faz4/ara.py` (vektörler Qdrant'ta) | Hit@5 0,930 |
| İstem ve kaynak biçimi | `deneyler/faz5_rag.py` (içe aktarılır, kopyalanmaz) | |
| Model ve parametreler | `deneyler/faz3_baseline.py` → `MODELLER["gpt-6.1-terra"]` | Doğruluk 82,6 · sadakat %100 · "bilmiyorum" %100 |

Aynılık testlerle korunur: `testler/test_entegrasyon.py` uygulamanın Qdrant aramasının 100 sorunun hepsinde Faz 5'te modele verilen 5 fıkrayı bulduğunu kontrol eder.

## Sohbet arayüzü (v2)

`/` adresinde React arayüzü (`arayuz/`) çalışır:
- Sohbet geçmişi kenar çubuğunda tutulur; her sohbet `/s/<id>` adresinde açılır, kaldığı yerden devam edilir.
- Cevaplar token token akar (Server-Sent Events).
- Model düşünürken adımlar canlı gösterilir: değerlendirme → arama (sorgu ve bulunan maddeler) → cevap.
- Eski tek soruluk arayüz `/klasik` adresindedir.

Bir turda olanlar (`uygulama/sohbet.py`):

1. **Bağlam kontrolü:** Bu turun kaynaklarıyla bağlam bütçesinin %75'i aşılacaksa, eski mesajlar önce özetlenir (sıkıştırma). Sohbette "Önceki mesajlar özetlendi" ayracı görünür.
2. **Yönlendirme:** Hızlı bir model çağrısı (akıl yürütme kapalı) mesajın mevzuat araması gerektirip gerektirmediğine karar verir.
   - "Merhaba" veya "teşekkürler" gibi mesajlarda arama yapılmaz.
   - Takip sorusu ("peki banka kartım da kapanır mı?") geçmişe bakılarak tek başına anlaşılır bir arama sorgusuna çevrilir.
3. **Arama:** Faz 5 ile aynı yöntem kullanılır. Kaynak kartları cevaptan önce gönderilir.
4. **Cevap:** Faz 5 istemi ve model ayarlarıyla, akışlı olarak üretilir. Modele sistem istemi, varsa özet, özetten sonraki mesajlar ve bu turun kaynaklarıyla soru gider. Eski turların kaynak metinleri taşınmaz; gerekirse yeni arama yapılır.

Geçmişi olmayan bir sohbetteki **ilk mevzuat sorusunda modele giden mesajlar Faz 5'tekiyle birebir aynıdır** (`testler/test_sohbet.py`). Faz 5 doğruluğu bu durumda aynen geçerlidir. Çok turlu sohbetler Faz 5'te ölçülmedi.

gpt-6.1-terra, Chat Completions API'de araç çağırmayı yalnızca `reasoning_effort="none"` ile kabul ediyor. Cevabın Faz 5'teki gibi akıl yürütme açıkken üretilmesi için araç çağırma yerine ayrı bir yönlendirme çağrısı kullanıldı.

**Bağlam göstergesi:** Üst çubuktaki halka, bir sonraki çağrıda taşınacak token miktarını gösterir. Bu miktar tiktoken `o200k_base` ile sayılır; bütçe `BAGLAM_PENCERESI` = 32.000 token. Halkaya tıklanınca ayrıntı açılır ve "Şimdi sıkıştır" ile elle özetleme yapılabilir.

**Arayüz geliştirme:**

```powershell
cd arayuz; npm install; npm run dev     # http://127.0.0.1:5173, /api → 127.0.0.1:8000
npm run build                            # arayuz/dist → FastAPI / adresinde sunar
```

## Docker ile çalıştırma

Gerekenler: Docker Desktop (Compose v2, çalışır durumda) ve kökte `.env` dosyası.

**Yeni bir bilgisayarda ilk kurulum:**

1. Repoyu klonlayın:
   ```powershell
   git clone https://github.com/erencoskunofficial/Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi.git
   cd Dogal-Dil-Isleme-ve-Gelismis-Uygulamalar-Projesi
   ```
2. `.env.example`'ı `.env` olarak kopyalayın. İçine `OPENAI_API_KEY` ile `GIRIS_KULLANICI` ve `GIRIS_SIFRE` yazın. Anahtar repoya ve sohbetlere yazılmaz; ekipten biri iletiyorsa özelden iletir.
3. Docker Desktop açıkken uygulamayı başlatın:
   ```powershell
   docker compose up -d --build
   ```
4. Hazır olunca http://127.0.0.1:8000 adresini açın.

İlk açılış birkaç dakika sürer: imaj derlenir ve embedding modeli (~2,2 GB) indirilir. Fıkra vektörleri repoda hazır olduğu için yeniden hesaplanmaz.

- Arayüz: http://127.0.0.1:8000
- API belgeleri (Swagger): http://127.0.0.1:8000/docs
- İlk açılışta embedding modeli (~2,2 GB) indirilir. 1.684 chunk'ın vektörleri repoda hazırdır (`deneyler/faz4/onbellek/e5large_fikra_<parmak_izi>.npy`) ve imaja girer; yeni bir `embedding_onbellek` volume'u bunlarla dolar. Model indikten sonra açılış ~35 sn sürer (18 Aralık'ta temiz volume'la ölçüldü). Chunk dosyası değişirse parmak izi tutmaz ve vektörler CPU'da yeniden hesaplanır (~30–45 dk). Durumu `docker compose logs -f api` ile izleyin; `Application startup complete` görünce hazırdır.
- Durdurma: `docker compose down` (veriler volume'larda kalır). Her şeyi silmek için `docker compose down -v`.

| Konteyner | İmaj | Port | Volume |
|---|---|---|---|
| `api` | `mevzuat-soru-cevap:2.0` (kökteki `Dockerfile`; React arayüzü imajda derlenir) | 127.0.0.1:8000 | `hf_onbellek` (model), `embedding_onbellek` (vektörler), `uygulama_veri` (SQLite) |
| `qdrant` | `qdrant/qdrant:v1.20.4` | dışarı açık değil | `qdrant_veri` |

## Giriş ve telefondan erişim (sunum için)

**Giriş:** `.env` dosyasına şu satırları ekleyin:

```
GIRIS_KULLANICI=admin
GIRIS_SIFRE=<en az 8 karakter>
```

Sonra `docker compose up -d` çalıştırın.

- Giriş yapılmadan arayüz giriş ekranını gösterir. `/api/saglik` dışındaki bütün API uç noktaları 401 döner, Swagger (`/docs`) dahil.
- Oturum 7 gün geçerlidir; çerez HttpOnly ve SameSite=Lax'tır.
- Aynı adresten 5 dakika içinde 5 hatalı denemeden sonra giriş geçici olarak kilitlenir (429).
- `GIRIS_SIFRE` boşsa giriş kapalıdır. Yalnızca kendi bilgisayarınızda kullanın.
- Çıkış: kenar çubuğunun altındaki düğme.

**Telefondan erişim (Cloudflare Tunnel, ücretsiz, hesap gerekmez):** Uygulama bilgisayarda çalışırken geçici bir HTTPS adresi açılır.

```powershell
winget install --id Cloudflare.cloudflared      # bir kez
cloudflared tunnel --url http://127.0.0.1:8000
```

- Çıktıdaki `https://<rastgele>.trycloudflare.com` adresi telefonda açılır.
- Komut kapatılınca (Ctrl+C) adres de kapanır; her çalıştırmada adres değişir.
- **Tünel açmadan önce `GIRIS_SIFRE` mutlaka tanımlı olmalı.** Yoksa adresi bilen herkes soru sorabilir ve her soru OpenAI hesabından ücret düşer.
- HTTPS üzerinden gelindiğinde çerez otomatik olarak `Secure` olur.

**Smoke testi giriş açıkken:**

```powershell
$env:GIRIS_SIFRE = "..."; py -X utf8 -I testler\smoke.py
```

## Docker'sız (geliştirme)

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
.venv\Scripts\python -m pip install -r uygulama\requirements.txt pytest httpx
.venv\Scripts\python -m uvicorn uygulama.api:app --port 8000
```

`QDRANT_URL` tanımlı değilse Qdrant yerel dosya modunda çalışır (`veri/qdrant_yerel/`), kayıtlar `veri/kayitlar.sqlite3`'e yazılır.

## API

| Uç nokta | Açıklama |
|---|---|
| `POST /api/sor` | `{"soru": "..."}` (1–1.000 karakter) → `sorgu_id`, `cevap`, `kaynaklar[5]` (belge, madde, fıkra, başlık, sayfa, benzerlik, metin, resmî metin bağlantısı), model sürümü, süreler. Model hatasında 502, anahtar yoksa 503 |
| `POST /api/geri-bildirim` | `{"sorgu_id": 1, "deger": 1 \| -1, "yorum": "..."}` → 201; sorgu yoksa 404 |
| `GET /api/belgeler` | Korpustaki 13 belgenin künyesi |
| `GET/POST /api/sohbetler` | Sohbet listesi (son güncellenen üstte) / yeni sohbet |
| `GET/PATCH/DELETE /api/sohbetler/{id}` | Mesajlar + bağlam doluluğu / yeniden adlandırma / silme |
| `POST /api/sohbetler/{id}/mesaj` | `{"icerik": "..."}` → `text/event-stream`. Olaylar: `durum`, `arama`, `kaynaklar`, `sikistirma`, `parca`, `bitti` (mesaj_id, sorgu_id, baglam), `hata` |
| `POST /api/sohbetler/{id}/sikistir` | Eski mesajları elle özetler (409: özetlenecek mesaj yok) |
| `GET /api/saglik` | Durum, model, Qdrant koleksiyonu ve chunk sayısı, kayıt sayaçları |

Cevaptaki `[Kaynak N]` numaraları, modele verilen ve arayüzde listelenen kaynak sırasıyla aynıdır.

## Ayarlar (ortam değişkeni ya da `.env`)

| Ad | Varsayılan | |
|---|---|---|
| `OPENAI_API_KEY` | — | Zorunlu (yoksa uygulama açılır, `/api/sor` 503 döner) |
| `QDRANT_URL` | boş → yerel dosya modu | Docker'da `http://qdrant:6333` |
| `QDRANT_YEREL_YOL` | `veri/qdrant_yerel` | |
| `VERITABANI_YOLU` | `veri/kayitlar.sqlite3` | |
| `GIRIS_KULLANICI` | `admin` | Giriş kullanıcı adı |
| `GIRIS_SIFRE` | boş → giriş kapalı | En az 8 karakter. Dışarı açarken zorunlu |
| `GIRIS_GIZLI_ANAHTAR` | her açılışta rastgele | Oturum imza anahtarı; verilirse oturumlar yeniden başlatmada düşmez |

## Testler

```powershell
.venv\Scripts\python -m pytest -m "not entegrasyon"          # birim (saniyeler)
.venv\Scripts\python -m pytest                                # + entegrasyon (embedding modeli gerekir)
$env:CANLI_TEST = "1"; .venv\Scripts\python -m pytest testler\test_canli.py -s   # gerçek OpenAI, 2 soru
py -X utf8 -I testler\smoke.py                                # çalışan uygulamaya (Docker) smoke testi
```

Veri tabanı tasarımı: [VERITABANI.md](VERITABANI.md) · Test sonuçları: [../FAZ6_RAPOR.md](../FAZ6_RAPOR.md)

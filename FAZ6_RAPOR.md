# Faz 6 raporu: Yazılım geliştirme

17 Aralık 2026 · Eren (Claude ile) · Kod: `uygulama/`, `testler/`, `Dockerfile`, `docker-compose.yml`

## Özet

Faz 5'te seçilen hat (fıkra + multilingual-e5-large araması, ilk 5 fıkra, **gpt-6.1-terra**) web servisi ve arayüz olarak paketlendi, Docker'da çalıştırıldı ve test edildi.

| Plan maddesi | Çıktı | Durum |
|---|---|---|
| 6.1 Web API'leri ve arayüz | FastAPI: `POST /api/sor`, `POST /api/geri-bildirim`, `GET /api/belgeler`, `GET /api/saglik`; tek sayfalık Türkçe arayüz | ✅ |
| 6.2 Veri tabanı mimarisi | Qdrant (vektörler) + SQLite (sorgu kayıtları, geri bildirim); şema `uygulama/VERITABANI.md` | ✅ |
| 6.3 Docker paketleme | `api` + `qdrant` konteynerleri, 4 kalıcı volume | ✅ |
| 6.4 Faz sonu testleri | 16 birim + 5 entegrasyon + 2 canlı + 8 smoke kontrolü, hepsi geçti | ✅ |

**Ana sonuç:** Uygulamanın araması, 100 test sorusunun **hepsinde** Faz 5'te modele verilen 5 fıkrayı aynı sırayla buldu. İstem, kaynak biçimi ve model ayarları Faz 5 betiğinden içe aktarılıyor, kopyalanmıyor. Bu yüzden Faz 5'te ölçülen başarı uygulamadaki hat için de geçerlidir: doğruluk 82,6, sadakat %100, cevapsız sorularda "bilmiyorum" %100.

## Mimari

```
Tarayıcı ──► FastAPI (api konteyneri) ──► e5-large ile soruyu kodla ──► Qdrant: ilk 5 fıkra
                    │                                                     (qdrant konteyneri)
                    ├──► Faz 5 istemi + 5 kaynak ──► OpenAI gpt-6.1-terra
                    └──► SQLite: soru, cevap, kaynaklar, süre, token, geri bildirim
```

- **Ölçülen hatla aynılık.** Uygulama, deney betiklerini kullanır: `deneyler/faz4/ara.py` (embedding), `deneyler/faz5_rag.py` (`SISTEM_ISTEMI`, `kullanici_mesaji`), `deneyler/faz3_baseline.py` (`MODELLER["gpt-6.1-terra"]`).
  - `ara.py`'ye yalnızca iki genel fonksiyon eklendi: `soru_vektorleri`, `chunk_vektorleri`. Mevcut davranış değişmedi.
- **Qdrant.** Planda sabitti. Faz 4/5'te bellek içi arama kullanılmıştı; aynı vektörler Qdrant'a yüklendi ve `exact=True` ile tam tarama yapılıyor. Koleksiyon adı chunk dosyasının parmak izini taşıyor; chunk seti değişirse açılışta kendiliğinden yeniden kuruluyor.
- **Arayüz.**
  - Cevaptaki `[Kaynak N]` atıfları tıklanabilir.
  - Her kaynak kartında belge adı, madde, fıkra, başlık, sayfa, benzerlik skoru, fıkra metni ve resmî metin bağlantısı (mevzuat.gov.tr / BDDK) var.
  - "Bu cevap faydalı mıydı?" geri bildirimi SQLite'a yazılıyor; Faz 7.3'teki kullanıcı denemesinin verisi olacak.
- **Güvenlik.**
  - API anahtarı yalnızca `.env` ve ortam değişkeninde duruyor; imaja ve git'e girmiyor.
  - Konteyner root olmayan kullanıcıyla çalışıyor.
  - Port yalnızca `127.0.0.1`'e açık; Qdrant dışarıya açık değil.
  - Model hatalarının iç ayrıntısı kullanıcıya gösterilmiyor, yalnızca kayda yazılıyor.

## Test sonuçları

### Birim testleri: 16/16 (`testler/test_birim.py`, 2,7 sn)

Model ve embedding kullanılmaz; arama Faz 5'in kayıtlı bağlamından, cevap sahte modelden gelir.

| Kontrol | Sonuç |
|---|---|
| Model `gpt-6.1-terra`, k = 5, parametreler Faz 5 ile aynı (`max_completion_tokens` 4.000) | ✅ |
| Modele giden sistem ve kullanıcı mesajı Faz 5 istemiyle birebir aynı | ✅ |
| Kaynak kartı: chunk etiketi atılıyor, belge URL'si geliyor | ✅ |
| `/`, `/statik/*`, `/api/saglik`, `/api/belgeler` (13 belge) | ✅ |
| `/api/sor`: cevap, 5 kaynak doğru sırada, kayıt (token, model sürümü, chunk'lar) | ✅ |
| Geçersiz soru (boş, yalnızca boşluk, 1.000 karakterden uzun, sayı) → 422 | ✅ (5 durum) |
| Geri bildirim: 201, geçersiz değer 422, olmayan sorgu 404 | ✅ |
| Model hatası → 502, iç hata metni sızmıyor, hatalı sorgu kaydediliyor | ✅ |
| Anahtar yok → 503 | ✅ |
| SQLite şeması, yabancı anahtar, şemanın tekrar kurulması | ✅ |

### Entegrasyon testleri: 5/5 (`testler/test_entegrasyon.py`)

Gerçek embedding modeli ve Qdrant (yerel dosya modu) kullanılır.

| Kontrol | Sonuç |
|---|---|
| Koleksiyon: 1.684 nokta, 1.024 boyut | ✅ |
| Aynı veriyle ikinci açılışta koleksiyon yeniden kurulmuyor | ✅ |
| **100 sorunun hepsinde ilk 5 fıkra, Faz 5'te modele verilenle aynı ve aynı sırada** | ✅ 100/100 |
| Qdrant skorları bellek içi aramayla aynı (fark < 0,001) | ✅ |
| Altın dayanak ilk 5'te (madde düzeyinde Hit@5) | 83/86 = **0,965** |

Not: Faz 4'teki Hit@5 0,930, fıkra düzeyinde puanlanmıştı. Buradaki ölçüm madde düzeyinde (altın `birim_id` ilk 5 fıkradan birinin maddesi mi), bu yüzden daha yüksek. Faz 4 sonucunun yerine geçmez.

### Canlı uçtan uca test: 2/2 (`testler/test_canli.py`, gerçek gpt-6.1-terra)

| Soru | Tip | Cevap | Model süresi |
|---|---|---|---|
| E001: ATM kamera kayıtlarının saklanma süresi | cevaplanabilir | "en az altı ay", Bilgi Sistemleri Yönetmeliği md. 42/9. Beklenenle aynı | 4,4 sn |
| E041: Kişi başı sigortalı mevduat tutarı | cevapsız | Tutar uydurmadı, "verilen mevzuatta belirli bir tutar yer almıyor" dedi, Fon Kurulu'nun belirlediğini ekledi | 5,4 sn |

### Smoke testi (Docker): 8/8 (`testler/smoke.py`)

Üç kez çalıştırıldı: ilk açılış, saat dilimi değişikliği, ısınma değişikliği; üçünde de 8/8. Kontroller:
- sağlık uç noktası ve 1.684 chunk;
- arayüz ve statik dosyalar;
- 13 belge;
- boş soru → 422;
- gerçek soru (kredi kartı asgari ödeme) → cevap ve 5 kaynak;
- geri bildirim → 201.

Gerçek sorudaki cevap Kart Kanunu md. 24/3 ve Kart Yönetmeliği md. 22/6'ya dayandı ve doğruydu.

### Arayüz kontrolü (tarayıcı)

"Mevduat hesabı açarken bankaya hangi belgeleri vermem gerekir?" sorusu arayüzden soruldu:
- Cevap biçimlendirilmiş olarak geldi.
- Kaynak kartları açıldı, fıkra metni ve resmî metin bağlantısı göründü.
- Model, kaynaklarda belge listesi olmadığını açıkça söyledi.

## Performans ve donanım gereksinimi

| Ölçüm (geliştirme bilgisayarı) | Değer |
|---|---|
| Docker imajı | 2,12 GB (CPU torch) |
| İlk açılış | ~45 dk: model indirme 2,2 GB + 1.684 chunk'ın CPU'da kodlanması. Bir kez yapılır, volume'da kalır |
| Sonraki açılışlar | ~2 dk (ısınma dahil) |
| Model süresi (Terra) | 4–9 sn, Faz 5 ortalaması 3,7 sn |
| Arama süresi | Sıcakken ~1 sn; bir süre boşta kaldıktan sonraki ilk istekte 6–16 sn |

**Bulgu: arama gecikmesi bu bilgisayarın belleğinden kaynaklanıyor.**
- **Ortam:** Geliştirme bilgisayarında toplam 7,4 GB bellek var. Docker'ın sanal makinesine 3,5 GB düşüyor; fp32 e5-large modeli tek başına 2,2 GB.
- **Ölçüm:** API tek başına çalışırken (başka model yüklü değilken) ölçüldü. 45 sn boşta kaldıktan sonraki ilk kodlama 10–16 sn sürdü, art arda çağrılarda ~1 sn'ye indi.
  - Ağırlıkları mmap yerine normal belleğe kopyalamak bunu çözmedi.
  - Windows'ta doğrudan çalıştırınca da kodlama 2,6–3,6 sn sürdü.
- **Kodda yapılan:** Açılışta 6 ısınma araması eklendi. Bu, açılıştan hemen sonraki gecikmeyi azaltıyor ama boşta kalma etkisini gidermiyor.
- **Sonuç:** Çözüm donanımda. Faz 7'de sunucunun en az 8 GB belleği olmalı (API konteynerine ≥4 GB). Böyle bir makinede tek sorunun kodlanması saniyenin altında beklenir; bu Faz 7'de ölçülecek. Embedding'i fp16'ya çevirmek belleği yarıya indirir, ama vektörler Faz 4/5'tekilerden farklılaşır; bu yüzden yapılmadı.

## Bilinen sınırlar (Faz 7'ye devredilenler)

- **Erişim:** Kimlik doğrulama ve istek sınırlama (rate limit) yok. Uygulama şu an yalnızca yerel makineden açılıyor; yayına alırken ters vekil sunucu (HTTPS) ve basit bir istek sınırı eklenmeli.
- **Kayıtlar:** Soru metni saklanıyor; kullanıcı kişisel bilgi yazabilir (KVKK). Kayıtlar paylaşılmadan önce gözden geçirilmeli.
- **Saat dilimi:** İlk iki deneme kaydı UTC (+00:00) zamanlı. Sonra konteynere `TZ=Europe/Istanbul` verildi; yeni kayıtlar +03:00.
- **Zaman duyarlılığı:** Korpus 25 Kasım 2026'da indirilen sürümlerdir; mevzuat değişikliği uygulamaya kendiliğinden yansımaz (bkz. HANDOFF, karar 2).

## Komutlar

```powershell
docker compose up -d --build                                 # çalıştır → http://127.0.0.1:8000
.venv\Scripts\python -m pytest -m "not entegrasyon"          # birim
.venv\Scripts\python -m pytest testler\test_entegrasyon.py   # entegrasyon (~10 dk, model gerekir)
$env:CANLI_TEST = "1"; .venv\Scripts\python -m pytest testler\test_canli.py -s
py -X utf8 -I testler\smoke.py                               # çalışan konteynere smoke testi
```

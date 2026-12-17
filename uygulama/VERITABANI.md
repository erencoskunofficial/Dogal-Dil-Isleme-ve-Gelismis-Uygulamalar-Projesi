# Faz 6.2: Veri tabanı mimarisi

Uygulamanın verisi üç katmanda durur. Her katmanın tek bir sahibi ve tek bir yönü vardır: belgeler ve chunk'lar yalnızca okunur, Qdrant onlardan üretilir, SQLite yalnızca uygulamanın kendi kayıtlarını tutar.

```
surumler/v1.0/korpus/*/belgeler.json ─┐
teslim_kenan/.../chunks_fikra.jsonl ──┼─► (açılışta) e5-large ile kodla ─► Qdrant koleksiyonu
                                      │                                     (vektör + chunk payload)
                                      └─► kaynak kartları (belge adı, URL)
kullanıcı sorusu ─► Qdrant araması ─► gpt-6.1-terra ─► cevap ─► SQLite (sorgular, geri_bildirim)
```

## 1. Belgeler ve chunk'lar (dosya, salt okunur)

| Kaynak | İçerik | Kim üretir |
|---|---|---|
| `surumler/v1.0/korpus/<kisi>/belgeler.json` | 13 belgenin künyesi: `belge_id`, resmî ad, kısa ad, tür, kurum, Resmî Gazete tarihi, `kaynak_url`, SHA-256 | Faz 2, dondurulmuş |
| `teslim_kenan/chunks/chunks_son_hal/chunks_fikra.jsonl` | 1.684 fıkra chunk'ı: `chunk_id`, `birim_id(ler)`, `belge_kod`, madde/fıkra no, başlık, sayfa aralığı, metin | Faz 4 (Kenan) |

Bunlar veritabanına kopyalanmaz. Doğruluğun kaynağı dondurulmuş dosyalardır; uygulama bunları değiştiremez. Mevzuat güncellenirse yeni korpus sürümü (`v1.1`) dondurulur, chunk'lar yeniden üretilir ve uygulama açılışta yeni koleksiyonu kendisi kurar (aşağıya bakın).

## 2. Vektör veritabanı (Qdrant 1.20.4)

| Özellik | Değer |
|---|---|
| Koleksiyon adı | `mevzuat_fikra_e5large_<parmak_izi>` |
| Nokta sayısı | 1.684 (her chunk bir nokta; `id` = dosyadaki sıra) |
| Vektör | 1.024 boyut, `intfloat/multilingual-e5-large`, `passage: ` önekiyle, L2-normalize |
| Mesafe | Kosinüs |
| Payload | Chunk satırının tamamı (metin ve künye); arama sonucu ayrıca dosya okumadan kaynak kartına dönüşür |
| Arama | `exact=True` (tam tarama). 1.684 noktada milisaniyeler sürer ve Faz 4/5'teki bellek içi aramayla aynı sırayı verir |

**Parmak izi:** Chunk dosyasının `chunk_id` + `metin` alanları ve model adından hesaplanan SHA-256'nın ilk 16 karakteri (`deneyler/faz4/ara.py`). Chunk seti ya da model değişirse ad değişir; açılışta yeni koleksiyon kurulur, eski `mevzuat_fikra_e5large_*` koleksiyonları silinir. Aynı veriyle yeniden açılışta koleksiyon yeniden kurulmaz.

**Neden Qdrant:** Planda vektör veritabanı Qdrant olarak sabitti. Faz 4/5 deneylerinde bellek içi arama kullanıldı (aynı vektörler, aynı sonuç). Uygulamada Qdrant, vektörleri kalıcı tutar ve korpus büyüdüğünde HNSW indeksine geçmeyi (`exact=False`) mümkün kılar.

**Çalışma modları:** Docker'da `QDRANT_URL=http://qdrant:6333` ile sunucuya bağlanılır. `QDRANT_URL` boşsa Qdrant istemcisinin yerel dosya modu kullanılır (`veri/qdrant_yerel/`); geliştirme ve testler içindir.

## 3. Kayıt veritabanı (SQLite)

Dosya: Docker'da `/app/veri/kayitlar.sqlite3` (`uygulama_veri` volume'u), yerelde `veri/kayitlar.sqlite3`. WAL modunda açılır; tek API konteyneri için yeterlidir. Şema kodu: `uygulama/kayit.py`.

### `sorgular`: her `/api/sor` çağrısı bir satır

| Sütun | Tür | Açıklama |
|---|---|---|
| `id` | INTEGER PK | Arayüze `sorgu_id` olarak döner |
| `zaman` | TEXT | ISO 8601, saat dilimiyle |
| `soru` | TEXT | Kullanıcının sorusu (baştaki/sondaki boşluk atılmış) |
| `cevap` | TEXT | Model cevabı; hata olduysa NULL |
| `model` | TEXT | İstenen model (`gpt-6.1-terra`) |
| `model_yanit` | TEXT | API'nin bildirdiği model sürümü (tekrarlanabilirlik için) |
| `kaynak_chunk_ids` | TEXT (JSON) | Modele verilen 5 chunk, verilen sırayla |
| `kaynak_skorlar` | TEXT (JSON) | Bu chunk'ların kosinüs benzerlikleri |
| `sure_arama_sn`, `sure_model_sn` | REAL | Arama ve model süreleri |
| `girdi_token`, `cikti_token` | INTEGER | Maliyet takibi |
| `finish_reason` | TEXT | `stop` dışı değerler kesilmiş cevabı gösterir |
| `hata` | TEXT | Model çağrısı başarısızsa iç hata metni (kullanıcıya gösterilmez) |

### `geri_bildirim`: arayüzdeki "Bu cevap faydalı mıydı?"

| Sütun | Tür | Açıklama |
|---|---|---|
| `id` | INTEGER PK | |
| `sorgu_id` | INTEGER FK → `sorgular.id` | Silinen sorguyla birlikte silinir |
| `zaman` | TEXT | |
| `deger` | INTEGER | `1` faydalı, `-1` faydasız (CHECK kısıtı) |
| `yorum` | TEXT | İsteğe bağlı, en fazla 2.000 karakter |

Bu iki tablo Faz 7.3'teki gerçek kullanıcı denemesinin ham verisidir: hangi sorularda hangi kaynakların geldiği, süre, maliyet ve kullanıcının memnuniyeti buradan çıkarılır.

**Kişisel veri notu:** Kullanıcı kimliği, IP adresi ya da oturum bilgisi tutulmaz; yalnızca soru metni saklanır. Kullanıcılar soruya kişisel bilgi yazabileceği için kayıtlar paylaşılmadan önce gözden geçirilmelidir (KVKK).

## Yedekleme

```powershell
docker compose cp api:/app/veri/kayitlar.sqlite3 ./yedek_kayitlar.sqlite3
```

Qdrant verisinin yedeği gerekmez: chunk dosyasından açılışta yeniden üretilir.

## Sohbet tabloları (v2)

`sohbetler` — bir konuşma

| Sütun | Açıklama |
|---|---|
| `id` | uuid4 (hex), adres çubuğunda `/s/<id>` |
| `baslik`, `baslik_elle` | İlk mevzuat sorusundan yönlendirme çağrısıyla üretilir; kullanıcı değiştirirse `baslik_elle = 1` olur ve artık otomatik değişmez |
| `olusturma`, `guncelleme` | Milisaniyeli ISO 8601; liste `guncelleme`'ye göre sıralanır |
| `ozet`, `ozet_son_mesaj` | Sıkıştırmada üretilen özet ve kapsadığı son mesajın id'si. Modele özet + bu id'den sonraki mesajlar gider |
| `baglam_token` | Bir sonraki çağrıda taşınacak tahmini token (tiktoken o200k_base) |

`mesajlar` — konuşmanın mesajları (`sohbet_id` → `sohbetler`, silmede CASCADE)

| Sütun | Açıklama |
|---|---|
| `rol` | `user`, `assistant` ya da `ozet` (sıkıştırma ayracı; özet metni) |
| `icerik` | Mesaj metni. Kullanıcı mesajı kaynaksız, ham hâliyle saklanır |
| `arama_sorgusu`, `kaynaklar` | Asistan: aramada kullanılan sorgu ve kaynak kartları (JSON). Arama yoksa NULL / `[]` |
| `sorgu_id` | Asistan cevabının `sorgular` satırı. Geri bildirim bu id ile bağlanır |
| `sure_ms`, `durum` | Turun toplam süresi; `tamam`, `durduruldu` (kullanıcı durdurdu, yarım metin saklanır) ya da `hata` |

Kişi bilgisi (IP, oturum, kullanıcı adı) tutulmaz. Kimlik doğrulama olmadığı için bütün sohbetler aynı listede görünür. Faz 7'de dışarı açılırken kullanıcı ayrımı gerekir.

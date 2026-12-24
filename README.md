# Raptor

Türkçe film ve dizi **katalog** eklentisi (Nuvio / Stremio uyumlu).
Sadece katalog verir: platformlar, türler, şu an sinemada olanlar (her gün yenilenir),
popüler, son eklenen,
IMDb yüksek puanlı ve yerli listeler. İzleme kaynağı vermez, içerik barındırmaz.
Canlı TV kataloğu kanal listesini verir; izleme kaynağı herkesin kendi eklentisinden gelir.

Veriler TMDB kaynaklıdır. Bu ürün TMDB API'sini kullanır ancak TMDB tarafından
onaylanmamış veya sertifikalandırılmamıştır.

## Kurulum

- Eklenti: `https://raw.githubusercontent.com/myahoka/raptor-nuvio/main/manifest.json`
- Rozetler: `https://raw.githubusercontent.com/myahoka/raptor-nuvio/main/badges.json`
- Koleksiyon: `https://raw.githubusercontent.com/myahoka/raptor-nuvio/main/collections.json`

Kataloglar her gün GitHub Actions ile yenilenir. Bunun için depo
ayarlarında `TMDB_API_KEY` adlı gizli anahtar (secret) tanımlı olmalıdır.

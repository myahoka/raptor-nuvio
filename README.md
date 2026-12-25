# Raptor

Türkçe film ve dizi **katalog** eklentisi (Nuvio / Stremio uyumlu).
Sadece katalog verir: yabancı ve Türk platformlar, türler (güncel en popülerler),
son eklenen popüler filmler (vizyon + platforma yeni düşenler), diziler (en son
çıkan popülerler), IMDb yüksek puanlı ve yerli listeler. Her liste en fazla 50.
İzleme kaynağı vermez, içerik barındırmaz.
Canlı TV kataloğu 112 kanalın listesini verir (şifreli kanallar dahil, kategoriler
ayrı ayrı seçilir); yayın kaynağı herkesin kendi eklentisinden gelir.

Veriler TMDB kaynaklıdır. Bu ürün TMDB API'sini kullanır ancak TMDB tarafından
onaylanmamış veya sertifikalandırılmamıştır.

## Kurulum

- Eklenti: `https://raw.githubusercontent.com/raptor-tr/raptor-nuvio/main/manifest.json`
- Rozetler: `https://raw.githubusercontent.com/raptor-tr/raptor-nuvio/main/badges.json`
- Koleksiyon: `https://raw.githubusercontent.com/raptor-tr/raptor-nuvio/main/collections.json`

Kataloglar her gün GitHub Actions ile yenilenir. Bunun için depo
ayarlarında `TMDB_API_KEY` adlı gizli anahtar (secret) tanımlı olmalıdır.

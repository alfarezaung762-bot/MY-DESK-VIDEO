# Stickman Komedi — Visual Bible (prototipe)

Style pack first-party untuk cerita pendek bergaya stickman. Status: **prototype**.

## Rupa

- Garis hitam tebal dan konsisten; karakter stickman minimalis dengan kepala bulat.
- Latar hangat polos dengan bayangan datar sederhana; properti secukupnya saja.
- Ekspresi dan pose berlebihan untuk komedi; jangan mengandalkan detail wajah.
- Tanpa watermark atau karakter milik pihak ketiga.

## Palet & token

| Token | Nilai | Pemakaian |
|---|---|---|
| background | `#FFF7E8` | Latar |
| surface | `#FFE8B3` | Panel/properti |
| accent | `#FF5A36` | Emosi, kejutan, highlight |
| accentSecondary | `#2A9D8F` | Lingkungan/aksen |
| ink | `#1D1B1A` | Garis dan teks |
| muted | `#7A6F63` | Detail sekunder |

## Gerak

- Bouncy: squash/stretch ringan, jeda komedi (beat), reaksi cepat.
- Ganti pose pada beat cerita; hindari interpolasi yang membuat garis bergetar.
- Animasi harus deterministik dan dapat di-seek per frame.

## Do

- Mulai dengan situasi yang langsung terbaca dalam 1–2 detik.
- Beri jeda sebelum punchline; biarkan ekspresi terbaca.
- Jaga siluet karakter tetap jelas di latar terang.

## Don't

- Jangan menambah tekstur realistis atau pencahayaan 3D berat.
- Jangan memakai karakter/font berlisensi tidak jelas.
- Jangan menganggap style pack ini sebagai skill produksi lengkap.

# Watermark @ztxalfa

**Wajib di setiap video**, dari detik pertama sampai terakhir. Permintaan pemilik 30 Desember 2026 ("samar di tengah atas, sama seperti video ku lainnya") dan ditegaskan lagi 31 Desember 2026 ("setiap pembuatan video").

## Pasang sejak awal proyek

Proyek dari `new-setup1` sudah membawanya: tulisannya di `index.html`, gayanya di `kit/setup1/caption.css`. `rakit.mjs` menolak merakit kalau watermark-nya salah. Untuk proyek lain:

Di `index.html`, di dalam `#main`:

```html
<div id="wm">@ztxalfa</div>
```

Di `styles.css` (kanvas 720 × 1280):

```css
#wm { position: absolute; left: 50%; top: 146px; transform: translateX(-50%); font: 700 18px/1 "Nunito", sans-serif; letter-spacing: 0.14em;
  color: rgba(255, 255, 255, 0.62); text-shadow: 0 1px 5px rgba(20, 40, 70, 0.55); white-space: nowrap; pointer-events: none; }
```

## Aturannya

| Hal | Ketentuan |
|---|---|
| Tulisan | `@ztxalfa`, huruf kecil semua |
| Letak | Tengah atas, `top: 146px`. Di atas 140 px tertutup kotak pencarian TikTok dan Reels |
| Kalau ada papan penghitung `#hud` | Papannya di 142 px, watermark turun ke 202 px |
| Label di atas | Mulai paling cepat di 178 px, supaya tidak bertumpuk |
| Kecerahan | Samar, putih 62%, dengan bayangan tipis supaya tetap terbaca di langit terang |
| Video 16:9 | Letaknya sama, tengah atas. Jangan dipindah ke sudut |
| Banner ZTX ALFA | Benda di latar, **bukan pengganti** watermark. Lihat [tempat-dan-benda.md](../pustaka/tempat-dan-benda.md#banner-kanal) |

Jangan menawarkan menambah watermark ke video lama yang sudah selesai, kecuali pemilik memintanya.

## Memeriksa

```powershell
node kit/cek-watermark.mjs tertinggal-di-gunung
```

Perintah itu memeriksa tulisannya, letaknya, dan apakah tampil sepanjang video. Tanpa nama proyek, semua video 3D Real Setup 1 diperiksa. Sesudah render, lihat juga satu gambar terang dan satu gambar gelap.

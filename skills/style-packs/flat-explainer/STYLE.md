# Flat Explainer — Visual Bible (prototipe)

Style pack first-party untuk video explainer code-drawn. Status: **prototype** (belum diuji dengan aset produksi).

## Rupa

- Bidang warna datar tanpa tekstur realistis; kontras tinggi antara latar gelap biru dan aksen kuning.
- Bentuk utama: lingkaran, pil, kartu bersudut membulat, garis tebal.
- Tipografi besar dan tebal; maksimum 7–9 kata per layar di 9:16.
- Tidak ada watermark, logo pihak ketiga, atau stock footage berlisensi tidak jelas.

## Palet & token

| Token | Nilai | Pemakaian |
|---|---|---|
| background | `#0B1324` | Latar |
| surface | `#17233B` | Kartu/panel |
| accent | `#FFB703` | Sorotan utama, angka, CTA |
| accentSecondary | `#4CC9F0` | Aksen pendukung, progress |
| ink | `#F8FAFC` | Teks utama |
| muted | `#9FB0C7` | Teks sekunder |

## Gerak

- Snappy: masuk 6–10 frame, tahan stabil, keluar cepat.
- Satu ide per beat; jangan animasikan semua elemen bersamaan.
- Gunakan easing yang konsisten dan dapat di-seek (deterministik).

## Do

- Letakkan teks penting di dalam safe area 9:16.
- Gunakan hierarki: hook → 2–4 poin → penutup.
- Sediakan ruang untuk caption dan tombol UI platform.

## Don't

- Jangan menumpuk lebih dari 2 jenis huruf atau 3 warna aksen.
- Jangan memakai efek sinematik berat atau 3D yang tidak perlu.
- Jangan mengklaim style ini production skill; ini panduan visual, bukan workflow runnable.

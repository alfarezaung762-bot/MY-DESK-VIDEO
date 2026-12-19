# Laporan Perbandingan Smoke Render: HyperFrames vs Remotion

Tanggal pengukuran: **19 Desember 2026**  
Mesin: Windows 10 Pro, AMD Ryzen 3 3100 (4 core / 8 thread), 12 GB RAM, NVIDIA RTX 2060 SUPER 8 GB  
Runtime: Node.js 24.18.0, FFmpeg/FFprobe 9.1, HyperFrames 0.10.49 + GSAP 3.15.0, Remotion 4.0.550 + React 19.3.1

Laporan ini membandingkan **satu smoke composition per engine** dengan target yang sama: 9:16, 720×1280, 30 fps, 5 detik, MP4 H.264 + audio AAC, tanpa watermark, tanpa cloud.

## Cara mengukur

```powershell
pnpm smoke
```

Script `scripts/smoke.mjs` menjalankan render kedua runtime secara berurutan (HyperFrames lalu Remotion), lalu memeriksa hasilnya dengan `ffprobe` dan membuat contact sheet 3×2 memakai `ffmpeg`. Semua output masuk ke folder `renders/` di root repo (gitignored):

- `renders/smoke-hyperframes.mp4`, `renders/smoke-remotion.mp4`
- `renders/smoke-<engine>-contact-sheet.png`
- `renders/smoke-<engine>.log`, `renders/smoke-<engine>.json`
- `renders/smoke-summary.json`

Filter engine tertentu: `pnpm smoke -- --engine remotion`.

## Hasil (run hangat, berurutan)

| Metrik | HyperFrames 0.10.49 | Remotion 4.0.550 |
|---|---|---|
| Status | Lulus | Lulus |
| Waktu dinding (`pnpm smoke`) | **15,3 dtk** | **11,5 dtk** |
| Waktu render internal (dari log CLI) | 11,4 dtk | tidak dilaporkan terpisah |
| Resolusi | 720×1280 | 720×1280 |
| FPS | 30 | 30 |
| Durasi | 5,000 dtk | 5,013 dtk |
| Codec video / audio | H.264 / AAC | H.264 / AAC |
| Ukuran file | 708,0 KB (725.037 byte) | 1,10 MB (1.153.089 byte) |
| Bitrate | 1,16 Mbps | 1,84 Mbps |
| Peringatan QA | 0 | 0 |
| Contact sheet | 6 sampel terbaca jelas | 6 sampel terbaca jelas |

Verifikasi otomatis yang dipakai sama untuk keduanya: resolusi harus 720×1280, fps 30 (±0,05), durasi 5 dtk (±0,35 dtk), codec video `h264`, dan ada audio stream. Keduanya lolos semua cek.

### Catatan run pertama (cold)

- **Remotion** membutuhkan sekitar **34,6 dtk** pada render pertama setelah instalasi (membundel komposisi React + pemanasan Chrome Headless Shell). Render berikutnya turun ke 11–12 dtk karena cache bundle/browser sudah hangat.
- **HyperFrames** membutuhkan sekitar **29,9 dtk** pada pemanggilan CLI pertama (startup/kompilasi awal; waktu render internalnya tetap 11,1 dtk). Render berikutnya stabil di 15–16 dtk.
- Chrome Headless Shell untuk Remotion diunduh sekali saat render pertama ke `runtimes/remotion/node_modules/.remotion/` (tidak masuk Git). HyperFrames memakai Chrome yang tersedia di mesin.

### Verifikasi lewat worker lokal

Selain `pnpm smoke`, kedua engine diuji end-to-end lewat API worker (`POST /api/projects/:id/render` + polling `GET /api/jobs/:id`):

| Engine | Status job | Waktu sampai selesai (termasuk QA + contact sheet) | Peringatan QA |
|---|---|---|---|
| HyperFrames | `succeeded` | 16,1 dtk | 0 |
| Remotion | `succeeded` | 12,1 dtk (cache hangat) | 0 |

## Interpretasi

- **HyperFrames lebih ringan dan lebih cepat untuk motion graphics code-drawn.** File MP4 5 detiknya 37% lebih kecil (708 KB vs 1,10 MB) karena preset draft yang dipakai, dan waktu render internalnya konsisten ~11 dtk. Alur HTML + GSAP lokal cocok dengan style pack `flat-explainer` dan `stickman-comedy` yang bertumpu pada bentuk, teks, dan animasi deterministik.
- **Remotion kompetitif setelah cache hangat.** Waktu dindingnya justru lebih singkat pada run berurutan (11,5 dtk vs 15,3 dtk) karena satu proses Node menjalankan bundling, capture, dan encode sekaligus tanpa startup CLI tambahan. Ukuran file lebih besar karena encoding CRF 18 (bukan preset draft). Durasi 5,013 dtk berasal dari pembulatan container/audio dan tetap di dalam toleransi QA.
- **Perbedaan waktu dinding bukan patokan kualitas.** Keduanya menghasilkan frame yang benar sesuai waktu; HyperFrames memakai `--quality draft` untuk smoke, sedangkan Remotion memakai CRF 18. Pada output produksi nanti, preset/CRF perlu disamakan sebelum membandingkan ukuran file.
- **Remotion butuh lisensi yang diperhatikan.** Runtime memakai flag `--license-key=free-license` (Remotion Free License untuk individu dan usaha sampai 3 karyawan). Jika suatu saat dipakai di luar cakupan itu, perlu lisensi komersial. HyperFrames berlisensi Apache-2.0.

## Rekomendasi

1. **HyperFrames tetap engine utama** untuk explainer, tips, motion graphics datar, dan skrip bergaya kartun/stickman yang digambar dengan kode.
2. **Remotion menjadi engine kedua** untuk komposisi yang benar-benar butuh komponen React, state, atau spring; bukan default.
3. **Engine 3D (`threejs-playwright-ffmpeg`) belum diimplementasikan** dan tetap placeholder.

## Keterbatasan pengukuran

- Hanya satu komposisi smoke 5 detik 720p30 per engine, bukan benchmark multi-scene, 16:9, atau 1080p60.
- Angka berasal dari satu mesin dan satu sesi pengukuran; variasi cache, GPU, dan beban latar bisa mengubah waktu beberapa detik.
- Target produksi **1080p60** (fallback **1080p30** untuk 3D berat) belum dihubungkan ke pipeline render; UI dan worker saat ini hanya menjalankan smoke 720p30 / 5 detik.
- Audio smoke adalah tone ambient lokal yang dihasilkan FFmpeg, bukan voice-over atau musik berlisensi.

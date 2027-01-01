# Kebijakan render

Ringkasan aturan yang dipakai prototipe; detail ada di dokumen perencanaan.

## Format

- Default **9:16** (Shorts/TikTok/Reels); **16:9** tersedia sebagai opsi.
- Target produksi **1080p60**. Untuk 3D berat boleh turun ke **1080p30** setelah diukur.
- Smoke test selalu **720p30**, 5 detik, agar cepat dan dapat dibandingkan.
- **Tidak ada watermark dari alat render.** Watermark kanal `@ztxalfa` justru wajib di video konten; aturannya di `.agents/skills/buat-video/gaya/watermark.md`.

## Engine

| Engine | Peran | Status | Lisensi |
|---|---|---|---|
| `hyperframes` | Engine utama (HTML + animasi seekable) | Smoke | Apache-2.0 |
| `remotion` | Engine kedua (React) | Smoke | Remotion License (gratis untuk individu / ≤3 karyawan) |
| `threejs-playwright-ffmpeg` | Runtime 3D umum | Direncanakan | Mengikuti dependency masing-masing |

- Versi dependency dipin tepat di `package.json` dan lockfile.
- `runtimes/*` terisolasi dari workspace pnpm dan dipanggil worker sebagai proses terpisah.
- Render berjalan sebagai job asynchronous; UI tidak menunggu proses di dalam satu request.
- Smoke composition 9:16 ada di `runtimes/hyperframes/index.html` dan `runtimes/remotion/src/Smoke.tsx`; hasil benchmark dan QA ada di [`docs/smoke-report.md`](smoke-report.md).

## Output & QA

- Output dan file sementara berada di folder proyek/`renders/` (gitignored), bukan di source repo.
- Setiap render final diperiksa dengan `ffprobe` (durasi, resolusi, fps, codec) dan contact sheet.
- Render tidak di-upload otomatis ke mana pun.

## Bahasa visual

- Default code-drawn (HTML/CSS/SVG/Canvas/Three.js/Remotion).
- AI footage (berbayar, cloud) hanya adapter opsional dan tidak aktif secara default.
- Aset pihak ketiga wajib punya catatan lisensi/atribusi di `assets/licenses/`.

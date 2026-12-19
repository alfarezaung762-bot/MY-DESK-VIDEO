# Lingkungan pengembangan

Terverifikasi pada **19 Desember 2026** di PC pengembangan (Windows).

## Mesin

| Komponen | Nilai |
|---|---|
| OS | Windows 10 Pro 10.0.19045 |
| CPU | AMD Ryzen 3 3100 (4 core / 8 logical processor) |
| RAM | 12 GB (11,9 GB terlihat) |
| GPU | NVIDIA GeForce RTX 2060 SUPER 8 GB (driver 32.0.16.1074) |
| Ruang disk bebas saat setup | ± 22,7 GB |

RAM 12 GB cukup untuk smoke render 720p, tetapi render 1080p60 dengan 3D berat harus diukur per scene sebelum dijanjikan.

## Tool

| Tool | Versi | Sumber / lokasi | Catatan |
|---|---|---|---|
| Node.js | v24.18.0 | `C:\Program Files\nodejs\node.exe` | Memenuhi syarat HyperFrames (`>=22.19.0`) dan Next.js |
| npm | 11.16.0 | bawaan Node | Dipakai untuk memasang pnpm dan dependency runtime |
| pnpm | 12.30.1 | `npm install -g pnpm@12.30.1` | Package manager workspace |
| Corepack | 0.35.0 | bawaan Node | Tidak dipakai untuk mengaktifkan pnpm |
| Git | 2.55.0.windows.3 | Git for Windows | Credential helper: Git Credential Manager |
| FFmpeg | 9.1-full_build-www.gyan.dev | `winget install --id Gyan.FFmpeg -e` | Baru muncul di `PATH` setelah terminal dibuka ulang |
| FFprobe | 9.1-full_build-www.gyan.dev | satu paket dengan FFmpeg | Dipakai untuk QA |
| uv | 0.14.0 | `https://astral.sh/uv/install.ps1` → `%USERPROFILE%\.local\bin` | Manajemen Python |
| Python | 3.12.16 | dikelola uv (`cpython-3.12.16-windows-x86_64-none`) | Alias `python` dari WindowsApps belum berfungsi; gunakan `uv run` / `uv python` |
| Google Chrome | 159.0.8154.108 | `C:\Program Files\Google\Chrome\Application\chrome.exe` | Dipakai headless renderer |
| Microsoft Edge | 159.0.4402.55 | `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` | Alternatif browser |

## Target render

- Format default: **9:16**; 16:9 opsional.
- Target produksi: **1080p60**, dengan fallback **1080p30** untuk 3D berat.
- Smoke test: **720p30**, 5 detik, tanpa watermark.
- Tidak ada layanan cloud, API key, atau akun AI yang dipakai saat build maupun smoke.

## Status

- [x] FFmpeg dan FFprobe terpasang.
- [x] uv terpasang dan Python 3.12 dikelola uv.
- [x] Node, pnpm, npm, Git, browser tercatat.
- [x] Struktur workspace, katalog, dan style pack prototipe dibuat.
- [x] Kebijakan AI dicatat di [`docs/ai-policy.md`](ai-policy.md).
- [x] Smoke HyperFrames berjalan dan lolos QA (720×1280, 30 fps, 5 dtk, H.264/AAC).
- [x] Smoke Remotion berjalan dan lolos QA (720×1280, 30 fps, 5,013 dtk, H.264/AAC).
- [x] Perbandingan smoke dicatat di [`docs/smoke-report.md`](smoke-report.md).

## Catatan Windows

- Jalankan `pnpm run doctor` untuk memeriksa ulang tool dan runtime.
- Jika `ffmpeg` tidak dikenali di terminal lama, buka terminal baru atau tambahkan `%LOCALAPPDATA%\Microsoft\WinGet\Links` ke `PATH` sesi tersebut.
- `runtimes/*` memiliki `package.json` dan lockfile sendiri serta tidak termasuk workspace pnpm.

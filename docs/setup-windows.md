# Setup Windows

Semua langkah dijalankan di PowerShell. Tidak perlu akun AI atau API key.

## 1. Tool dasar

```powershell
# Node.js 24.18.0 (LTS) harus sudah terpasang
node --version

# FFmpeg + FFprobe
winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
# buka terminal baru setelah ini agar PATH diperbarui
ffmpeg -version
ffprobe -version

# uv + Python terkelola (opsional untuk saat ini)
powershell -NoProfile -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv python install 3.12

# pnpm (versi dipin di package.json -> packageManager)
npm install -g pnpm@12.30.1
```

## 2. Dependency workspace

```powershell
pnpm install
pnpm run doctor
```

`pnpm run doctor` memeriksa Node, pnpm, Git, FFmpeg/FFprobe, uv/Python, dan kesiapan kedua runtime. Tulis lengkap dengan `run`, karena `pnpm doctor` tanpa `run` menjalankan perintah bawaan pnpm, bukan script repo ini. Peringatan tentang Python opsional atau lokasi binary pnpm tidak menghalangi render.

## 3. Dependency runtime (terpisah dari workspace pnpm)

```powershell
# HyperFrames (hyperframes 0.10.63 + gsap 3.15.0)
cd runtimes\hyperframes
npm ci
npm run render:smoke -- --output ..\..\renders\cek-hyperframes.mp4
cd ..\..

# Remotion (remotion + @remotion/cli 4.0.550, React 19.3.1)
cd runtimes\remotion
npm ci
npm run render:smoke -- --output ..\..\renders\cek-remotion.mp4
cd ..\..
```

Catatan:

- Render pertama Remotion mengunduh **Chrome Headless Shell** ke `runtimes/remotion/node_modules/.remotion/` (sekali, butuh internet) lalu tidak perlu jaringan lagi.
- HyperFrames memakai Chrome yang terpasang di mesin dan FFmpeg/FFprobe dari `PATH`.
- Jangan menambahkan `runtimes/*` ke `pnpm-workspace.yaml`; keduanya tetap memakai `npm` dan lockfile sendiri.
- Script runtime smoke menyalakan flag anti-telemetry dan (untuk Remotion) `--license-key=free-license`.

## 4. Menjalankan Motion Desk

```powershell
pnpm dev
```

- UI: http://127.0.0.1:3000 (hanya loopback)
- Worker: http://127.0.0.1:4310 (hanya loopback)

Atau jalankan terpisah di dua terminal: `pnpm dev:worker` dan `pnpm dev:ui`. Untuk mode build: `pnpm build`, lalu `pnpm start:worker` dan `pnpm start:ui`.

Data proyek disimpan di `%LOCALAPPDATA%\MY-DESK-VIDEO\projects\<project-id>\` (bisa diubah lewat `MY_DESK_DATA_DIR`). Job render ada di `%LOCALAPPDATA%\MY-DESK-VIDEO\jobs\`.

## 5. Pemeriksaan

```powershell
pnpm typecheck
pnpm test
pnpm build
pnpm smoke          # render smoke HyperFrames + Remotion + QA, hasil di renders/ (gitignored)
```

`pnpm smoke` juga bisa dibatasi ke satu engine: `pnpm smoke -- --engine hyperframes` atau `pnpm smoke -- --engine remotion`. Ringkasan hasil tertulis di `renders/smoke-summary.json`; bandingkan dengan [docs/smoke-report.md](smoke-report.md).

## Troubleshooting

- **`ffmpeg`/`ffprobe` tidak dikenali:** buka terminal baru, atau tambahkan `%LOCALAPPDATA%\Microsoft\WinGet\Links` ke `PATH` sesi: `$env:Path = "$env:LOCALAPPDATA\Microsoft\WinGet\Links;$env:Path"`.
- **`pnpm` tidak dikenali:** pastikan folder global npm (`npm prefix -g`) ada di `PATH`, atau pasang ulang dengan `npm install -g pnpm@12.30.1`.
- **Port terpakai:** worker memakai `PORT` (default 4310); UI dijalankan dengan `pnpm --filter @mydesk/motion-desk dev -- -p 3001`. Sesuaikan `MOTION_DESK_UI_ORIGINS` (daftar origin UI yang diizinkan CORS) dan `NEXT_PUBLIC_WORKER_URL` bila worker dipindah.
- **Render pertama lambat:** Remotion membundel komposisi dan menyiapkan Chrome Headless Shell; render berikutnya memakai cache (lihat laporan smoke).
- **Tombol render smoke nonaktif:** cek badge runtime di panel Render & QA; jika belum siap, jalankan `npm ci` di folder runtime engine tersebut lalu klik **Segarkan data**.
- **`ffprobe` gagal saat QA:** pastikan FFmpeg versi lengkap (bukan build minimal) ada di `PATH`; `pnpm run doctor` harus melaporkan ffmpeg dan ffprobe OK.

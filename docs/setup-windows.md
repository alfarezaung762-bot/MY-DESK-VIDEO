# Setup Windows

Semua langkah dijalankan di PowerShell. Tidak perlu akun AI atau API key.

## 1. Tool dasar

```powershell
# Node.js 24.18.0 (LTS) harus sudah terpasang
node --version

# FFmpeg + FFprobe
winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
# buka terminal baru setelah ini agar PATH diperbarui

# uv + Python terkelola
powershell -NoProfile -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv python install 3.12

# pnpm (versi dipin di package.json -> packageManager)
npm install -g pnpm@12.30.1
```

## 2. Dependency workspace

```powershell
pnpm install
pnpm doctor
```

## 3. Dependency runtime (terpisah dari workspace)

```powershell
# HyperFrames
cd runtimes\hyperframes
npm install

# Remotion
cd ..\remotion
npm install
cd ..\..
```

## 4. Menjalankan Motion Desk

```powershell
pnpm dev
```

- UI: http://localhost:3000
- Worker: http://127.0.0.1:4310 (hanya loopback)

Atau jalankan terpisah: `pnpm dev:worker` dan `pnpm dev:ui`.

Data proyek disimpan di `%LOCALAPPDATA%\MY-DESK-VIDEO\projects\` (bisa diubah lewat `MY_DESK_DATA_DIR`).

## 5. Pemeriksaan

```powershell
pnpm typecheck
pnpm test
pnpm smoke          # smoke render HyperFrames + Remotion, hasil di renders/ (gitignored)
```

## Troubleshooting

- **`ffmpeg` tidak dikenali:** buka terminal baru, atau tambahkan `%LOCALAPPDATA%\Microsoft\WinGet\Links` ke `PATH` sesi.
- **`pnpm` tidak dikenali:** pastikan folder global npm (`npm prefix -g`) ada di `PATH`, atau pasang ulang dengan `npm install -g pnpm@12.30.1`.
- **Port terpakai:** set `PORT` untuk worker dan `PORT` berbeda saat menjalankan UI (`pnpm --filter @mydesk/motion-desk dev -- -p 3001`); sesuaikan `MOTION_DESK_UI_ORIGINS` dan `NEXT_PUBLIC_WORKER_URL`.
- **Render pertama lambat:** browser headless dan cache engine disiapkan pada render pertama.

# Runtimes

Setiap runtime **di luar workspace pnpm** dan memiliki `package.json` + lockfile sendiri. Worker memanggil runtime sebagai proses terpisah.

| Runtime | Status | Keterangan |
|---|---|---|
| `hyperframes/` | Smoke composition 5 detik | Engine utama; CLI `hyperframes` dipin |
| `remotion/` | Smoke composition 5 detik | Engine kedua; paket Remotion dipin |
| `threejs-playwright-ffmpeg/` | Belum dibuat | Runtime 3D umum, bukan style pack |

Aturan: jangan menambahkan `runtimes/*` ke `pnpm-workspace.yaml`. Jangan menaruh API key di runtime.

# Runtime HyperFrames

Runtime terisolasi untuk engine utama (`hyperframes`) di Motion Desk. Folder ini **bukan** bagian workspace pnpm dan punya `package.json` + `package-lock.json` sendiri.

## Isi

| File | Fungsi |
|---|---|
| `index.html` | Smoke composition offline: 720×1280 (9:16), 30 fps, 5 detik, GSAP lokal dari `node_modules/gsap` |
| `render-smoke.mjs` | Entrypoint `npm run render:smoke -- --output "<file.mp4>"` yang memanggil CLI HyperFrames |
| `package.json` / `package-lock.json` | Pin `hyperframes@0.10.63` dan `gsap@3.15.0` |

## Pasang & jalankan

```powershell
cd runtimes/hyperframes
npm ci
npm run render:smoke -- --output ../../local-data/hyperframes-smoke.mp4
```

Syarat: Node.js >= 22.19, Chrome/Chromium (diunduh/dikelola CLI HyperFrames), FFmpeg, dan FFprobe tersedia di `PATH`. Worker lokal memanggil script yang sama secara otomatis saat proyek memakai engine `hyperframes`.

Script smoke mengunci `--fps 30 --quality draft --strict` dan menyalakan `HYPERFRAMES_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`, `CI=1` agar tidak ada telemetry saat render.

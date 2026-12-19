# Runtime Remotion

Runtime terisolasi untuk engine kedua (`remotion`) di Motion Desk. Folder ini **bukan** bagian workspace pnpm dan punya `package.json` + `package-lock.json` sendiri.

## Isi

| File | Fungsi |
|---|---|
| `src/index.ts` | Entry `registerRoot` Remotion |
| `src/Root.tsx` | Komposisi `Smoke`: 720×1280, 30 fps, 150 frame (5 detik) |
| `src/Smoke.tsx` | Adegan React (judul, fitur, penutup) dengan `useCurrentFrame`, `interpolate`, dan `spring` |
| `public/ambient.wav` | Audio latar lokal (aset yang sama dengan smoke HyperFrames) |
| `render-smoke.mjs` | Entrypoint `npm run render:smoke -- --output "<file.mp4>"` yang memanggil CLI Remotion |

## Pasang & jalankan

```powershell
cd runtimes/remotion
npm ci
npm run render:smoke -- --output ../../local-data/remotion-smoke.mp4
```

Syarat: Node.js >= 22, Chrome Headless Shell yang dikelola Remotion (diunduh sekali saat render pertama), FFmpeg, dan FFprobe tersedia di `PATH`.

Script smoke mengunci `h264`, `yuv420p`, `crf=18`, `--overwrite`, dan `--license-key=free-license` (Remotion Free License untuk individu / usaha sampai 3 karyawan; lihat https://remotion.dev/license). Tidak ada API key atau layanan cloud yang dipakai.

# Runtimes

Setiap runtime **di luar workspace pnpm** dan memiliki `package.json` + `package-lock.json` sendiri. Worker memanggil runtime sebagai proses terpisah lewat script `render:smoke`.

| Runtime | Status | Keterangan |
|---|---|---|
| `hyperframes/` | Smoke 9:16 720×1280, 30 fps, 5 dtk | Engine utama; `hyperframes@0.10.63` + `gsap@3.15.0`, komposisi `index.html` offline |
| `remotion/` | Smoke 9:16 720×1280, 30 fps, 5 dtk | Engine kedua; `remotion@4.0.550` + React 19.3.1, komposisi `src/Smoke.tsx` |
| `threejs-playwright-ffmpeg/` | Belum dibuat (placeholder) | Runtime 3D umum, bukan style pack |

Perintah dari root repo:

```powershell
pnpm smoke                                   # keduanya + QA + contact sheet ke renders/
pnpm smoke -- --engine hyperframes           # satu engine saja
```

Aturan: jangan menambahkan `runtimes/*` ke `pnpm-workspace.yaml`. Jangan menaruh API key di runtime. Hasil benchmark ada di [`docs/smoke-report.md`](../docs/smoke-report.md).

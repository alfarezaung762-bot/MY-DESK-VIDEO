# Three.js + Playwright + FFmpeg runtime

Status: **belum dibuat**. Folder ini hanya placeholder untuk runtime 3D umum.

Rencana:
- `package.json` dan lockfile sendiri (di luar workspace pnpm).
- Renderer Three.js yang deterministik (waktu dari frame, bukan wall clock).
- Playwright menangkap frame, FFmpeg meng-encode.
- Default 1080p30 untuk 3D berat; 1080p60 hanya setelah diukur.

Runtime ini bukan style pack dan bukan skill produksi.

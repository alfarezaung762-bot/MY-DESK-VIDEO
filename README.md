# MY-DESK-VIDEO

Workspace video lokal-first untuk membuat video pendek bergaya motion graphics, kartun, explainer, dan konten sosial dengan **HyperFrames** sebagai engine utama dan **Remotion** sebagai engine kedua.

> **Status:** tahap fondasi. Dokumen perencanaan sudah tersedia; implementasi kode dimulai bertahap. Jangan anggap fitur yang disebut di dokumen sudah berjalan sebelum ada kode dan smoke test.

## Keputusan utama

| Topik | Keputusan |
|---|---|
| Format default | **9:16** (Shorts/TikTok); 16:9 tersedia sebagai opsi |
| Bahasa narasi default | **Bahasa Indonesia**; bahasa lain opsional |
| Target output | **1080p60** bila memungkinkan; fallback **1080p30** untuk 3D berat |
| Watermark | **Tidak ada watermark** |
| Voice-over | Hybrid: rekaman pengguna, TTS lokal, atau online dengan persetujuan |
| Edge TTS | Boleh untuk prototipe; status online dan bukan dependency final |
| AI/LLM | **Tidak wajib** di runtime. Development memakai Gemini Pro + Antigravity secara manual; adapter API hanya opsional |
| AI footage | Opsional, `off` by default; default visual code-drawn |
| MCP | Tool development/orchestration; bukan dependency runtime aplikasi |
| Lisensi kode first-party | **Belum ada lisensi**; semua hak dilindungi sampai diputuskan |

## Dokumen

- [PLANNING_FRAMEWORK_MOTION_GRAPHICS.md](PLANNING_FRAMEWORK_MOTION_GRAPHICS.md) — arsitektur, katalog skill/style/recipe, pipeline audio, Motion Desk, keamanan, dan roadmap.

## Struktur yang direncanakan

```text
apps/
  motion-desk/                 # UI Next.js
  local-worker/                # API lokal, allowlist operasi render
  motion-desk-mcp/             # kandidat MCP server untuk agent
packages/
  contracts/                   # schema bersama
  catalog-resolver/            # pemilihan skill/style/engine
  project-core/                # buat/buka/simpan project
  media-qa/                    # ffprobe, contact sheet, QA
runtimes/
  hyperframes/                 # runtime terisolasi
  remotion/                    # runtime terisolasi
  threejs-playwright-ffmpeg/   # runtime Three.js
skills/
  router/
  production/
  style-packs/
  character-systems/
  engine-guides/
  audio-profiles/
recipes/
  schemas/
  scenes/
  components/
  adapters/
catalog/
config/
docs/
tools/
tests/
```

## Prinsip keamanan

- Project, media privat, dan data pengguna tidak masuk Git secara default.
- Rahasia (password, API key, token) tidak pernah dikirim ke layanan AI atau masuk ke project.
- `private-media` hanya boleh dikirim ke layanan eksternal per proyek jika membantu kualitas video dan sudah disetujui.
- Render dan QA berjalan lokal. Layanan berbayar seperti AI footage atau TTS online tidak aktif secara default.

## Lisensi

Kode first-party di repo ini **belum memiliki lisensi**; semua hak dilindungi. Komponen pihak ketiga yang nanti dipakai tetap mengikuti lisensi masing-masing. Jangan menyalin aset atau source pihak ketiga tanpa memeriksa lisensi dan atribusinya.

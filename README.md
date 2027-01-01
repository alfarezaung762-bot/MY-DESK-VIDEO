# MY-DESK-VIDEO

Workspace video **local-first** untuk membuat video pendek bergaya motion graphics, kartun, explainer, dan konten sosial dengan **HyperFrames** sebagai engine utama dan **Remotion** sebagai engine kedua.

> **Status saat ini:** Motion Desk (UI + local worker) sudah berjalan lokal dengan proyek, revisi per timestamp, audio lokal, dan **render smoke 720p30 / 5 detik** untuk HyperFrames dan Remotion. Render produksi sesuai durasi/resolusi/fps proyek, style pack tambahan, TTS, AI footage, dan engine 3D belum diimplementasikan. Tidak perlu akun, API key, atau layanan cloud.

## Membuat video (mulai dari sini)

| Yang dicari | Ada di |
|---|---|
| Daftar semua proyek, status, versi, dan render terakhir | [projects/INDEX.md](projects/INDEX.md) |
| Apa saja yang bisa dibuat | [docs/katalog-video.md](docs/katalog-video.md) |
| Sumber tiap video | `projects/<promo\|tutorial\|konten>/<id>/` |
| Komponen daur ulang (kamar, karakter, tangan, HP, judul, caption) | `kit/` |
| Hasil render final | `explore/video/` (tidak masuk Git) |
| Lembar kontak dan gambar pembanding | `explore/foto/` |
| Naskah, suara, dan catatan lain | `explore/umum/` |

```powershell
node kit/studio.mjs list                     # semua proyek; bisa: list promo, list --status review
node kit/studio.mjs new konten tips-fokus "Tips fokus 30 detik"
node kit/studio.mjs render tips-fokus        # versi berikutnya ke explore/video/, tidak pernah menimpa
node kit/studio.mjs status tips-fokus rilis  # draf, review, selesai, rilis, arsip
node kit/studio.mjs check                    # metadata, file render, salinan kit
```

Tiap proyek membawa salinan `kit/` miliknya, jadi video lama tetap bisa dirender persis seperti dulu.
Setelah `kit/` diperbaiki, pindahkan ke proyek dengan `node kit/studio.mjs sync <id>`.

**Cadangan:** Git hanya menyimpan sumber. File `.mp3`, `.wav`, dan `.mp4` (narasi, musik, efek suara, hasil render)
diabaikan, jadi simpan salinannya di tempat lain. Skill pihak ketiga dipasang ulang dengan
`.\scripts\update-skills.ps1` (versi terkunci di `skills/skills.lock.json`).

## Keputusan utama

| Topik | Keputusan |
|---|---|
| Format default | **9:16** (Shorts/TikTok); 16:9 tersedia sebagai opsi |
| Bahasa narasi default | **Bahasa Indonesia** (`id-ID`); bahasa lain opsional |
| Target output | **1080p60** bila memungkinkan; fallback **1080p30** untuk 3D berat |
| Smoke test | **720p30, 5 detik**, tanpa watermark |
| Watermark | **Tidak ada watermark** |
| Voice-over | Hybrid: rekaman pengguna (aktif), TTS lokal/online (belum diaktifkan) |
| Edge TTS | Boleh untuk prototipe; status online dan bukan dependency final |
| AI/LLM | **Tidak wajib** di runtime. Rp0; tidak ada API LLM di aplikasi |
| AI footage | Opsional, `off` by default; default visual code-drawn |
| MCP | Tool development/orchestration; tidak ada tombol connect di Motion Desk v1 |
| Lisensi kode first-party | **Belum ada lisensi**; semua hak dilindungi sampai diputuskan |

## Mulai cepat (Windows / PowerShell)

```powershell
# 1. Tool dasar: Node.js 24.18.0, pnpm 12.30.1, Git, FFmpeg + FFprobe
#    (lihat docs/setup-windows.md untuk perintah winget/uv)

# 2. Dependency workspace
pnpm install

# 3. Dependency runtime (terisolasi, di luar workspace pnpm)
cd runtimes\hyperframes; npm ci; cd ..\..
cd runtimes\remotion; npm ci; cd ..\..

# 4. Cek lingkungan
pnpm run doctor

# 5. Jalankan worker + Motion Desk UI
pnpm dev
```

- **UI:** http://127.0.0.1:3000 (loopback saja)
- **Worker lokal:** http://127.0.0.1:4310 (loopback saja)
- **Data proyek:** `%LOCALAPPDATA%\MY-DESK-VIDEO\projects\<project-id>\` (ubah lewat `MY_DESK_DATA_DIR`)

Panduan pemakaian lengkap: **[docs/usage.md](docs/usage.md)**.

## Yang sudah bisa dipakai

- **Motion Desk UI** (Next.js, tema gelap amber/cyan, kopi Indonesia): dashboard pembuatan proyek, panel Pengaturan dengan draft tersinkron + simpan, pratinjau draft deterministik dengan timeline beat, penanda revisi per timestamp, panel Voice-over (unggah/ganti/hapus audio lokal, mode narasi), dan panel Render & QA dengan polling serta pemutar hasil.
- **Local worker** (HTTP server loopback): katalog style/engine, CRUD proyek, revisi, unggah audio dengan dukungan `Range`, antrean render sekuensial, dan penulisan laporan QA.
- **Packages bersama:** `@mydesk/contracts` (skema Zod), `@mydesk/catalog-resolver`, `@mydesk/project-core` (penyimpanan file proyek), `@mydesk/media-qa` (probe `ffprobe`, contact sheet `ffmpeg`).
- **Runtime terisolasi:** `runtimes/hyperframes` (HTML + GSAP lokal) dan `runtimes/remotion` (React), masing-masing dengan `package.json` + lockfile sendiri dan komposisi smoke 9:16 720×1280 30 fps 5 detik.
- **Verifikasi:** `vitest` (30 test), `pnpm typecheck`, `pnpm build`, dan `pnpm smoke` (render kedua engine + QA + contact sheet).

## Hasil smoke terverifikasi

Diukur 19 Desember 2026 di mesin pengembangan (Ryzen 3 3100, 12 GB RAM, RTX 2060 SUPER) dengan `pnpm smoke`:

| Engine | Waktu dinding (hangat) | Ukuran | Hasil QA |
|---|---|---|---|
| HyperFrames 0.10.49 | 15,3 dtk (internal 11,4 dtk) | 708 KB | 720×1280, 30 fps, 5,000 dtk, H.264/AAC, 0 peringatan |
| Remotion 4.0.550 | 11,5 dtk (run pertama ~34,6 dtk) | 1,10 MB | 720×1280, 30 fps, 5,013 dtk, H.264/AAC, 0 peringatan |

Keduanya juga sudah diuji end-to-end lewat API worker (`POST /api/projects/:id/render` → polling job → QA + contact sheet). Detail metode, angka, dan rekomendasi ada di **[docs/smoke-report.md](docs/smoke-report.md)**.

## Perintah

| Perintah | Fungsi |
|---|---|
| `pnpm dev` | Worker + UI sekaligus |
| `pnpm dev:worker` / `pnpm dev:ui` | Jalankan salah satu saja |
| `pnpm build` | Build semua package workspace |
| `pnpm start:worker` / `pnpm start:ui` | Jalankan hasil build |
| `pnpm typecheck` | TypeScript check semua package |
| `pnpm test` | Test Vitest (unit + integrasi worker API + media QA) |
| `pnpm smoke` | Render smoke HyperFrames + Remotion ke `renders/` (gitignored) lalu QA |
| `pnpm run doctor` | Cek tool, versi, runtime, dan pin pnpm |

## Struktur repo

```text
projects/                      # Sumber video: promo/, tutorial/, konten/ + INDEX.md
kit/                           # Komponen daur ulang: three/, dom/, template/, studio.mjs
apps/
  motion-desk/                 # UI Next.js (loopback)
  local-worker/                # API lokal + antrean render
packages/
  contracts/                   # Schema bersama (Zod)
  catalog-resolver/            # Resolusi katalog style/engine
  project-core/                # Penyimpanan proyek & revisi berbasis file
  media-qa/                    # ffprobe, contact sheet, laporan QA
runtimes/
  hyperframes/                 # Runtime terisolasi + smoke composition (npm)
  remotion/                    # Runtime terisolasi + smoke composition (npm)
  threejs-playwright-ffmpeg/   # Placeholder (belum diimplementasikan)
skills/
  style-packs/                 # flat-explainer, stickman-comedy, cinematic-ai-footage (kandidat)
  production/hyperframes-sfx/  # source/docs + eval prompts for reusable SFX workflow
  character-systems/, engine-guides/, audio-profiles/, router/
.agents/skills/hyperframes-sfx/ # agent-discoverable copy of SKILL.md for Antigravity/OpenCode
catalog/                       # engines.yaml, compatibility.yaml
recipes/                       # schemas, scenes, components, adapters
scripts/
  doctor.mjs                   # Cek lingkungan lokal
  smoke.mjs                    # Benchmark + QA smoke render
tests/                         # Vitest
docs/
  usage.md                     # Panduan pemakaian
  smoke-report.md              # Laporan perbandingan HyperFrames vs Remotion
  setup-windows.md             # Setup tool & runtime
  environment.md               # Catatan mesin pengembangan
  rendering-policy.md          # Kebijakan format, engine, QA
  ai-policy.md, audio-policy-id.md, security-policy.md, style-intake.md
  ADRs/
config/                        # Contoh kebijakan AI
PLANNING_FRAMEWORK_MOTION_GRAPHICS.md  # Dokumen perencanaan
```

## Dokumen

- [docs/usage.md](docs/usage.md) — cara memakai Motion Desk sehari-hari
- [docs/smoke-report.md](docs/smoke-report.md) — perbandingan smoke HyperFrames vs Remotion
- [docs/setup-windows.md](docs/setup-windows.md) — setup Windows dari nol
- [docs/environment.md](docs/environment.md) — lingkungan pengembangan terverifikasi
- [docs/rendering-policy.md](docs/rendering-policy.md) — kebijakan render & QA
- [docs/ai-policy.md](docs/ai-policy.md) — batas penggunaan AI/LLM
- [docs/security-policy.md](docs/security-policy.md) — penanganan data & rahasia
- [PLANNING_FRAMEWORK_MOTION_GRAPHICS.md](PLANNING_FRAMEWORK_MOTION_GRAPHICS.md) — arsitektur dan roadmap lengkap

## Batasan dan langkah berikutnya

- Render yang tersedia baru **smoke** (720p30, 5 dtk). Pipeline produksi (durasi/rasio/resolusi/fps proyek, 1080p60, komposisi dari naskah + style pack + audio) belum ada.
- Style pack baru prototipe; `cinematic-ai-footage` berstatus kandidat berbayar dan belum tersedia. `cartoon-audio-short` belum bisa dijalankan.
- TTS lokal/Edge TTS, AI footage, dan MCP server belum diaktifkan.
- `runtimes/threejs-playwright-ffmpeg` masih placeholder. Alternatif render 3D belum diuji.

## Prinsip keamanan

- Project, media privat, dan data pengguna tidak masuk Git secara default.
- Rahasia (password, API key, token) tidak pernah dikirim ke layanan AI atau masuk ke project.
- `private-media` hanya boleh dikirim ke layanan eksternal per proyek jika membantu kualitas video dan sudah disetujui. `personal` tetap lokal; `secret` tidak pernah dikirim.
- UI dan worker hanya mendengarkan di loopback; CORS dibatasi allowlist origin UI.
- Render dan QA berjalan lokal. Layanan berbayar seperti AI footage atau TTS online tidak aktif secara default.

## Lisensi

Kode first-party di repo ini **belum memiliki lisensi**; semua hak dilindungi. Komponen pihak ketiga mengikuti lisensinya masing-masing: HyperFrames (Apache-2.0), GSAP (standar lisensi GSAP), Remotion (Remotion License — gratis untuk individu dan usaha sampai 3 karyawan; runtime smoke memakai `--license-key=free-license`), serta dependency lain sesuai `package-lock.json`.

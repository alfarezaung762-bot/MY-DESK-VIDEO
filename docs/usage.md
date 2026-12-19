# Panduan Penggunaan Motion Desk

Panduan singkat pemakaian harian workspace video lokal **MY-DESK-VIDEO**. Semua berjalan di PC sendiri: tidak perlu akun, API key, atau koneksi ke layanan AI.

## 1. Menyiapkan sekali saja

Ikuti [docs/setup-windows.md](setup-windows.md) untuk memasang Node.js 24, pnpm 12.30.1, FFmpeg/FFprobe, dependency workspace (`pnpm install`), dan dependency runtime (`npm ci` di `runtimes/hyperframes` dan `runtimes/remotion`). Cek kesiapan dengan:

```powershell
pnpm run doctor
```

## 2. Menjalankan aplikasi

```powershell
pnpm dev
```

- **Motion Desk UI:** http://127.0.0.1:3000 (hanya loopback)
- **Local worker:** http://127.0.0.1:4310 (hanya loopback)

Bisa juga dijalankan terpisah di dua terminal:

```powershell
pnpm dev:worker
pnpm dev:ui
```

Untuk memakai build produksi lokal: `pnpm build`, lalu `pnpm start:worker` dan `pnpm start:ui` di terminal terpisah. Jika port 3000 dipakai aplikasi lain, jalankan UI di port lain dan sesuaikan `MOTION_DESK_UI_ORIGINS` (default: `http://localhost:3000,http://127.0.0.1:3000`) serta `NEXT_PUBLIC_WORKER_URL` bila worker dipindah dari 4310.

## 3. Alur kerja di Motion Desk

### a. Dashboard dan membuat proyek

Isi **Mulai video baru**:

| Isi | Default | Catatan |
|---|---|---|
| Judul proyek | `Video baru` | Wajib, maksimal 80 karakter |
| Gaya visual | Flat Explainer | Pilihan lain: Stickman Komedi (prototipe). Kartu Cinematic AI Footage (opsional) dinonaktifkan |
| Engine | HyperFrames | Remotion bisa dipilih untuk gaya yang mendukung; runtime 3D belum ada |
| Rasio | 9:16 | 16:9 opsional |
| Resolusi target | 1080p | 720p juga tersedia |
| FPS target | 60 | 30 juga tersedia |
| Durasi target | 15 detik | 3–300 detik |
| Bahasa narasi | Indonesia (`id-ID`) | `en-US` dan lainnya tersedia |
| Naskah | kosong | Maksimal 20.000 karakter; satu baris/kalimat menjadi satu beat draft |

Tombol **Buat proyek & buka workspace** menyimpan proyek ke folder data lokal lalu membuka workspace. Daftar **Proyek terbaru** di dashboard bisa dipakai untuk membuka kembali proyek.

### b. Workspace: pratinjau, naskah, dan revisi

- **Pratinjau draft tersinkron** menampilkan beat aktif hasil pembagian rata dari naskah. Tombol putar memutar animasi deterministik berdasarkan waktu; slider dan klik beat di timeline melompat ke waktu tertentu.
- **Durasi pratinjau** mengikuti target proyek, kecuali mode narasi adalah **Rekaman saya** dan file audio tersedia: saat itu durasi audio menjadi master.
- **Pengaturan proyek** di panel kanan mengubah judul, naskah, gaya visual, engine, rasio, durasi target, resolusi target, fps target, dan bahasa. Perubahan langsung tercermin di pratinjau sebagai draft (badge **Belum disimpan**). Klik **Simpan perubahan** untuk menulis ke proyek; **Batalkan** mengembalikan draft ke nilai tersimpan.
- **Revisi per timestamp** menyimpan catatan pada waktu pratinjau saat ini dengan cakupan Semua / Visual / Gerak / Teks / Audio. Revisi muncul sebagai penanda di timeline, bisa ditandai **Selesai** lalu **Buka lagi**, atau dihapus.
- **Voice-over**: tarik atau pilih file audio (WAV, MP3, M4A, AAC, OGG, FLAC, WebM; maks 50 MB). File diproses dan disimpan lokal di folder proyek. Pilih mode **Rekaman saya (audio lokal)** agar audio dipakai sebagai master durasi pratinjau; pilih **Tanpa narasi** atau hapus file untuk membersihkannya. Mode TTS lokal dan Edge TTS online belum diaktifkan.

### c. Render smoke dan QA

Panel **Render & QA** di bagian bawah workspace menjalankan **render smoke** lewat worker lokal:

1. Klik **Mulai render smoke**. Job masuk antrean sekuensial (satu render dalam satu waktu) dan UI memantau statusnya otomatis.
2. Setelah selesai, panel menampilkan pemutar MP4, contact sheet, dan statistik QA: durasi, resolusi, fps, codec, ukuran, bitrate, serta peringatan bila ada.
3. File hasil tersimpan di folder proyek (`renders/`), dan laporan QA JSON di `reports/smoke-<jobId>.json`.

**Penting:** smoke render **selalu 720p30, 5 detik, 9:16 (720×1280) atau 16:9 (1280×720)** mengikuti rasio proyek, tanpa watermark. Target proyek 1080p60/1080p30 dan durasi target baru dipakai pada fase produksi yang belum diimplementasikan. Engine 3D belum tersedia.

## 4. Lokasi data dan privasi

- Data proyek default: `%LOCALAPPDATA%\MY-DESK-VIDEO\projects\<project-id>\` (ubah dengan variabel lingkungan `MY_DESK_DATA_DIR`).
- Isi folder proyek: `project.json`, `script.md`, `selection.yaml`, `edit-requests.json`, serta subfolder `media/`, `renders/`, `reports/`. Job render disimpan per file di `<dataDir>/jobs/<job-id>.json`; job yang masih berjalan saat worker mati akan ditandai gagal ketika worker mulai lagi.
- Folder `local-data/`, `renders/` di root repo, dan seluruh file media di-ignore Git.
- Tidak ada upload otomatis ke mana pun. Rahasia (password, API key, token) tidak boleh dimasukkan ke proyek atau naskah.
- UI dan worker hanya mendengarkan di `127.0.0.1`; origin UI dibatasi allowlist CORS (`MOTION_DESK_UI_ORIGINS`).

## 5. Perintah yang berguna

| Perintah | Fungsi |
|---|---|
| `pnpm dev` | Jalankan worker + UI sekaligus |
| `pnpm dev:worker` / `pnpm dev:ui` | Jalankan worker / UI saja |
| `pnpm build` | Build semua package workspace |
| `pnpm start:worker` / `pnpm start:ui` | Jalankan hasil build |
| `pnpm typecheck` | Cek TypeScript semua package |
| `pnpm test` | Jalankan seluruh test Vitest |
| `pnpm smoke` | Render smoke HyperFrames + Remotion ke `renders/`, verifikasi QA, dan tulis `renders/smoke-summary.json` |
| `pnpm smoke -- --engine hyperframes` | Smoke satu engine saja |
| `pnpm run doctor` | Cek tool, runtime, dan pin pnpm |

## 6. Batasan saat ini

- Baru tersedia **smoke render** untuk dua engine; render produksi sesuai durasi/rasio/resolusi/fps proyek belum ada.
- Style pack yang tersedia masih prototipe (`flat-explainer`, `stickman-comedy`); `cinematic-ai-footage` belum tersedia dan tidak aktif.
- TTS lokal, Edge TTS, dan AI footage belum diaktifkan. Tidak ada MCP atau tombol koneksi layanan di UI.
- Pengujian audio di pratinjau memakai elemen `<audio>` browser; belum ada waveform atau alignment kata per kata.
- Hasil perbandingan performa kedua engine ada di [docs/smoke-report.md](smoke-report.md).

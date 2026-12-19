# Kebijakan keamanan (prototipe)

## Batas lokal

- `apps/local-worker` hanya listen di **127.0.0.1**.
- Browser hanya diizinkan dari origin UI lokal yang terdaftar di `MOTION_DESK_UI_ORIGINS` (default `http://localhost:3000`, `http://127.0.0.1:3000`).
- Worker tidak menerima shell command bebas. Operasi render dibatasi ke engine dan argumen yang di-allowlist.
- Path proyek divalidasi: ID proyek harus cocok pola aman dan path turunan tidak boleh keluar dari folder proyek.
- Upload audio dibatasi tipe file, ukuran, dan nama file yang disanitasi.

## Data

- Proyek, audio, dan render disimpan di folder data lokal (default `%LOCALAPPDATA%\MY-DESK-VIDEO`), tidak masuk Git.
- `local-data/`, `renders/`, `.env`, dan file media diabaikan `.gitignore`.
- `.env.example` hanya berisi nama variabel. Jangan menaruh token di file yang di-commit.

## Rahasia

- Password, API key, token, dan private key tidak boleh masuk `project.json`, log, screenshot, atau prompt AI.
- Untuk pengembangan, gunakan kredensial terpisah dan least privilege bila kelak memakai MCP.

## MCP (kandidat)

Bila `motion-desk-mcp` dibuat nanti:

- Hanya mengekspos tool berizin (baca katalog, buat proyek, tulis draft, render preview, baca laporan QA).
- Tidak mengekspos shell bebas, path di luar root proyek, secrets, upload/publish otomatis, atau instalasi paket.
- Render final memerlukan konfirmasi pengguna.
- Server MCP bukan dependency runtime aplikasi.

## Laporan masalah

Jangan melampirkan isi proyek pribadi, audio asli, atau token saat melaporkan bug.

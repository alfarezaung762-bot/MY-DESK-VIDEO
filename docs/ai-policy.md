# Kebijakan AI (prototipe v0.1)

Selaras dengan `PLANNING_FRAMEWORK_MOTION_GRAPHICS.md` bagian 10.4 dan 17.5. Keputusan pengguna dicatat 19 Desember 2026.

## Ringkasan keputusan

| Topik | Keputusan |
|---|---|
| Model runtime | **Tidak ada LLM di runtime.** Render, proyek, dan QA berjalan lokal tanpa akun atau API key. |
| AI untuk development | **Gemini Pro + Antigravity** secara manual; tidak ada API LLM berbayar di aplikasi. |
| Akun lain | Claude **Free** (chat manual), GitHub Student **Pro gratis** (coding/development). |
| Budget LLM | **Rp0** karena memakai langganan development, bukan API metered. |
| Media privat | Boleh dikirim **per proyek** jika membantu kualitas video dan pengguna setuju eksplisit. Default tidak dikirim. |
| Data pribadi & rahasia | `personal` tetap lokal; `secret` (password, API key, token) **tidak pernah** dikirim. |
| AI footage | Opsional, `off` by default. Hanya untuk gaya sinematik/realistis/product; kartun, stickman, explainer tetap code-drawn. |
| MCP | Kandidat untuk **development/orchestration** saja; bukan dependency runtime dan belum ada tombol "connect" di Motion Desk. |
| Lisensi kode first-party | Belum ada lisensi; semua hak dilindungi. |

## Klasifikasi data

| Kelas | Contoh | Aturan kirim ke layanan eksternal |
|---|---|---|
| `public` | ide, judul, naskah yang akan dipublikasikan | Boleh |
| `internal` | brief, storyboard, catatan proyek | Boleh setelah preview payload |
| `private-media` | wajah, suara, audio mentah, footage, aset klien | Hanya dengan opt-in per proyek |
| `personal` | nama, kontak, lokasi, data pribadi non-secret | Tidak dikirim |
| `secret` | password, API key, token, private key | Tidak pernah dikirim |

## Aturan implementasi

1. Prototipe ini tidak memuat `packages/ai-adapters`, tidak memanggil LLM, dan tidak membaca API key.
2. Contoh kebijakan ada di `config/ai-policy.example.yaml`; itu bukan file aktif dan tidak berisi secret.
3. Bila adapter berbayar (AI footage, TTS online) ditambahkan nanti: tampilkan estimasi biaya, minta persetujuan per proyek, pasang cap biaya, dan jangan aktif secara default.
4. MCP hanya boleh mengekspos tool yang di-allowlist (tanpa shell bebas), dibatasi ke folder proyek, dan tidak menjadi syarat untuk menjalankan aplikasi.
5. Jangan menaruh token di `opencode.json`, config MCP, `project.json`, log, screenshot, atau chat dengan agent.

## Yang belum diputuskan

- Cakupan media privat: wajah/suara sendiri saja atau termasuk aset klien.
- Gaya selain sinematik/realistis/product yang boleh memakai AI footage.
- Apakah nanti perlu tombol "connect" di Motion Desk (rekomendasi: belum).

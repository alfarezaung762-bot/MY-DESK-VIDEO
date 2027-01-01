# Panduan untuk agen AI

Repo ini tempat membuat video animasi berbahasa Indonesia, terutama untuk YouTube. Berkas ini dibaca lebih dulu oleh Claude Code, Antigravity, OpenCode, Codex, dan agen lain.

## Mulai dari sini

**Kalau pemilik meminta naskah atau video, buka [.agents/skills/buat-video/SKILL.md](.agents/skills/buat-video/SKILL.md) dan ikuti urutannya.** Jangan langsung menulis naskah atau kode.

Urutannya: tanya → naskah → suara dari pemilik → tanya lagi → gambar uji → render. Tiap tahap menunggu persetujuan pemilik.

**Video bergaya 3D Real Setup 1 (gaya bawaan) wajib mengikuti [PROTOKOL-SETUP-1.md](.agents/skills/buat-video/PROTOKOL-SETUP-1.md).** Baca sampai habis sebelum menyentuh satu baris kode pun.

Pertanyaan yang harus diajukan ada di [pertanyaan.md](.agents/skills/buat-video/pertanyaan.md). Yang sudah disebut pemilik jangan ditanyakan lagi.

## Peta folder

| Folder | Isi |
|---|---|
| `.agents/skills/buat-video/` | Cara membuat video: pertanyaan, naskah, suara, mesin render |
| `.agents/skills/` lainnya | Skill pihak ketiga, dipasang oleh `scripts/update-skills.ps1`. Jangan diedit |
| `projects/<kategori>/<id>/` | Sumber tiap video. Daftarnya di `projects/INDEX.md` |
| `naskah-final/` | Naskah final utuh, suara, dan data pola tiap video. Baca `README.md`-nya sebelum menulis naskah baru |
| `kit/` | Komponen daur ulang dan `studio.mjs` |
| `tools/blender/` | Blender portable, tidak masuk Git |
| `explore/` | Hasil render, gambar uji, dan naskah, tidak masuk Git |
| `docs/` | Aturan monetisasi, katalog video, setup Windows |

## Mesin render

| Mesin | Pakai untuk |
|---|---|
| Blender | Adegan 3D. Bisa dirender di PC ini atau di [Google Colab](.agents/skills/buat-video/render/colab.md) |
| three.js lewat HyperFrames | 3D ringan, tampilan aplikasi, dan HP |
| Motion 2D lewat HyperFrames | Tulisan, grafik, kartun datar |

Perintah dan waktu rendernya ada di [render/mesin.md](.agents/skills/buat-video/render/mesin.md).

## Aturan

1. Jawab dalam bahasa Indonesia yang sederhana dan singkat.
2. **Repo ini publik.** Jangan menyimpan transkrip orang lain, data pribadi, atau API key. Jangan membuka atau menampilkan isi `opencode.json` dan `.env`.
3. Jangan commit, push, mengunggah, atau memasang layanan berbayar tanpa diminta.
4. Jangan menimpa hasil render atau mengubah video yang sudah selesai.
5. Folder ini dipakai beberapa sesi sekaligus. Ubah hanya berkas yang berkaitan dengan tugasmu.
6. Laporkan apa adanya: apa yang sudah diuji, apa yang belum.

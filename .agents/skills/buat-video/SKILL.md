---
name: buat-video
description: Membuat video animasi di repo ini dari ide sampai siap unggah, baik Shorts 9:16 maupun video panjang 16:9. Berisi pertanyaan yang harus diajukan ke pemilik, cara menulis naskah berpola viral, pilihan mesin (Blender, three.js, motion 2D), dan pemeriksaan sebelum render. Pakai saat pemilik meminta "buat video", "buat naskah", "ide video", atau "lanjutkan video", dan saat menyebut Shorts atau YouTube.
---

# Buat video

Jawab pemilik dalam bahasa Indonesia yang sederhana dan singkat. Kerjakan berurutan, dan berhenti di tiap tanda **tunggu**.

| # | Langkah | Baca | Tunggu pemilik? |
|---|---|---|---|
| 1 | Pastikan idenya belum pernah dibuat (`projects/INDEX.md`) dan aman (`docs/aman-monetisasi-youtube.md`) | - | - |
| 2 | Ajukan pertanyaan bagian A yang belum terjawab | [pertanyaan.md](pertanyaan.md) | **Tunggu** jawabannya |
| 3 | Lihat pola naskah lama di `naskah-final/`, tulis naskah, lalu jalankan pemeriksanya sampai lolos | [naskah-final/README.md](../../../naskah-final/README.md), lalu [naskah/pendek.md](naskah/pendek.md) atau [naskah/panjang.md](naskah/panjang.md) | **Tunggu** naskah disetujui |
| 4 | Pemilik/agen membuat suaranya (Google TTS: Puck/Orus/Charon, ElevenLabs, atau Colab TTS open-source) | [suara/google-tts.md](suara/google-tts.md), [suara/elevenlabs.md](suara/elevenlabs.md), [suara/colab-tts.md](suara/colab-tts.md) | **Tunggu** berkas suara |
| 4b | Simpan naskah final utuh dan suaranya ke `naskah-final/<nomor>-<id>/`, lalu buat waktu kata dan datanya | [naskah-final/README.md](../../../naskah-final/README.md) | - |
| 5 | Ajukan pertanyaan bagian B, simpan semuanya ke `brief.json` | [pertanyaan.md](pertanyaan.md) | **Tunggu** jawabannya |
| 6 | Buat satu gambar diam untuk tiap adegan (untuk video panjang pakai *contact sheet* pre-check) | [karakter/pemancing.md](karakter/pemancing.md), [karakter/laki-muda.md](karakter/laki-muda.md), [resep-kualitas.md](resep-kualitas.md), [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md), [render/mesin.md](render/mesin.md) | **Tunggu** gambar disetujui |
| 7 | Animasikan, pasang suara dan caption, lalu render | [render/mesin.md](render/mesin.md), [gaya/hybrid-2d-3d.md](gaya/hybrid-2d-3d.md), [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md), [kamera/sinematografi.md](kamera/sinematografi.md) | - |
| 8 | Serahkan video, judul, deskripsi, dan saran setelan "AI use" | - | Pemilik yang mengunggah |
| 9 | Catat koreksi pemilik dan hasil setelah tayang, supaya panduan ini makin pas | [naskah/catatan-tuning.md](naskah/catatan-tuning.md) | - |

Kalau pemilik hanya meminta sebagian, misalnya naskah saja, berhenti setelah bagian itu.

## Aturan tetap

- **Tiru alurnya, jangan kalimatnya.** Jangan memakai kalimat, karakter, klip, atau lagu milik orang lain.
- **Tiap video punya cerita sendiri.** Alat dan tokoh boleh dipakai ulang; masalah, urutan kejadian, dan akhirnya harus berbeda.
- **Fakta diperiksa** dan sumbernya ditulis di berkas naskah. Kalau belum terbukti, katakan belum terbukti.
- **Repo ini publik.** Jangan menyimpan transkrip orang lain, data pribadi, atau API key. Berkas mp3 dan mp4 tidak masuk Git.
- **Jangan menimpa render lama**, dan jangan commit, push, atau mengunggah tanpa diminta.
- **Tunjukkan gambar, bukan penjelasan**, saat pemilik harus menilai tampilan.

## Berkas tiap video

| Berkas | Tempat |
|---|---|
| Rancangan naskah | `explore/umum/naskah-<id>.md` (tidak masuk Git) |
| Naskah final, waktu kata, data pola | `naskah-final/<nomor>-<id>/` |
| Pilihan pemilik | `projects/<kategori>/<id>/brief.json` |
| Sumber video | `projects/<kategori>/<id>/`, dibuat dengan `node kit/studio.mjs new <kategori> <id> "<judul>"` |
| Suara | `projects/<kategori>/<id>/assets/voiceover.mp3` |
| Hasil render | `explore/video/` |
| Gambar uji | `explore/foto/` |

## Tokoh dan gaya

Tokoh yang sudah disetujui pemilik ada di `karakter/`. Pakai lagi kalau cocok dengan ceritanya, dan tanyakan dulu sebelum membuat tokoh baru.

| Tokoh | Berkas |
|---|---|
| Pemancing bercaping, dengan sandal jepit atau sepatu (3D penuh) | [karakter/pemancing.md](karakter/pemancing.md) |
| Laki muda, sprite *bold-outline* di dunia 3D PBR (**opsional sesuai naskah**) | [karakter/laki-muda.md](karakter/laki-muda.md) |

Gaya visual **dipilih tergantung naskah** — jangan memaksakan satu gaya untuk semua video:
- **Hybrid 2D-in-3D (Blender EEVEE)**: karakter 2D *bold-outline* bertinggi seragam + gerak tangan ber-pivot halus di dalam dunia 3D PBR kaya properti — lihat [gaya/hybrid-2d-3d.md](gaya/hybrid-2d-3d.md). Template produksi penuh yang siap disalin ada di `projects/konten/habiskan-23-triliun/` (`buat_rig_sprites.mjs`, `rig_2d.py`, *instancing* skala massal, `buat.mjs`, `rakit.mjs`).
- **3D penuh (Blender EEVEE)**: ikan, perahu, sungai, pantai, dan bawah air yang bisa dipakai ulang ada di `projects/konten/mancing-tiga-tempat/blender/`. Contoh adegan paling sederhana ada di `render/contoh-adegan.py`.

Selera pemilik soal gambar dicatat di [naskah/catatan-tuning.md](naskah/catatan-tuning.md); baca sebelum membuat adegan.
Standar kamera, cahaya, gerak, pemeriksaan gambar, dan daftar cacat yang harus dihindari ada di [resep-kualitas.md](resep-kualitas.md).
**Wajib dibaca sebelum membangun shader, gedung, daun, dan atmosfer 3D:** [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md) (12 teknik master realisme 3D API Blender 5.2 EEVEE).
Teknik kamera sinematik, **Formula Skala Massal 3-Lapis**, dan **Latar Belakang Hidup 5-Lapis** ada di [kamera/sinematografi.md](kamera/sinematografi.md).
Untuk produksi paralel dua video sekaligus (PC lokal merender Blender 3D sambil Gemini Web `Task` merender Three.js/Motion 2D hingga 60 detik), lihat [render/mesin.md](render/mesin.md).

Folder `kamera/` dan `gaya/` sudah tersedia — baca keduanya sesuai kebutuhan naskah.

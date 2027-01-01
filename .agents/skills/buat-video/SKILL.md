---
name: buat-video
description: Membuat video animasi di repo ini dari ide sampai siap unggah, baik Shorts 9:16 maupun video panjang 16:9. Berisi pertanyaan yang harus diajukan ke pemilik, cara menulis naskah berpola viral, pilihan mesin (Blender, three.js, motion 2D), dan pemeriksaan sebelum render. Pakai saat pemilik meminta "buat video", "buat naskah", "ide video", atau "lanjutkan video", dan saat menyebut Shorts atau YouTube.
---

# Buat video

Jawab pemilik dalam bahasa Indonesia yang sederhana dan singkat. Kerjakan berurutan, dan berhenti di tiap tanda **tunggu**.

## Pilih jalurnya dulu

| Gaya videonya | Jalurnya |
|---|---|
| **3D Real Setup 1** (gaya bawaan untuk video baru) | **[PROTOKOL-SETUP-1.md](PROTOKOL-SETUP-1.md), dari awal sampai akhir.** Tabel di bawah ini tidak dipakai |
| Gaya lain: Gaya 1, Setup 2, three.js, motion 2D | Tabel di bawah |

[Aturan tetap](#aturan-tetap) dan [Berkas tiap video](#berkas-tiap-video) berlaku untuk semuanya.

## Jalur gaya lain

| # | Langkah | Baca | Tunggu pemilik? |
|---|---|---|---|
| 1 | Pastikan idenya belum pernah dibuat (`projects/INDEX.md`) dan aman (`docs/aman-monetisasi-youtube.md`) | - | - |
| 2 | Ajukan pertanyaan bagian A yang belum terjawab | [pertanyaan.md](pertanyaan.md) | **Tunggu** jawabannya |
| 3 | Riset minimal 2–3 video nyata `> 1 Jt views` sesuai gaya naskah yang dipilih (tiru polanya saja, jangan salin kalimat), lihat pola `naskah-final/`, tulis naskah, lalu jalankan pemeriksanya sampai lolos | [naskah-final/README.md](../../../naskah-final/README.md), [naskah/katalog-naskah.md](naskah/katalog-naskah.md), lalu [naskah/pendek.md](naskah/pendek.md), [naskah/linimasa.md](naskah/linimasa.md), atau [naskah/panjang.md](naskah/panjang.md) | **Tunggu** naskah disetujui |
| 4 | Pemilik/agen membuat suaranya (Google TTS: Puck/Orus/Charon, ElevenLabs, atau Colab TTS open-source) | [suara/google-tts.md](suara/google-tts.md), [suara/elevenlabs.md](suara/elevenlabs.md), [suara/colab-tts.md](suara/colab-tts.md) | **Tunggu** berkas suara |
| 4b | Simpan naskah final utuh dan suaranya ke `naskah-final/<nomor>-<id>/`, lalu buat waktu kata dan datanya | [naskah-final/README.md](../../../naskah-final/README.md) | - |
| 5 | Ajukan pertanyaan bagian B, simpan semuanya ke `brief.json` | [pertanyaan.md](pertanyaan.md) | **Tunggu** jawabannya |
| 5b | Tulis papan cerita per kalimat: yang harus dipahami, yang terlihat, kamera, bunyi, latar | [gaya/gambar-mengajar.md](gaya/gambar-mengajar.md) | **Tunggu** papan cerita disetujui |
| 6 | Buat satu gambar diam untuk tiap adegan + **strip gerak 4 frame** pada tiap adegan aksi fisika/hewan/lantai (untuk video panjang pakai *contact sheet* pre-check) | [karakter/pemancing.md](karakter/pemancing.md), [karakter/laki-muda.md](karakter/laki-muda.md), [resep-kualitas.md](resep-kualitas.md), [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md), [gaya/mekanik-animasi.md](gaya/mekanik-animasi.md), [render/mesin.md](render/mesin.md) | **Tunggu** gambar disetujui |
| 6b | **Gerbang pemeriksaan setiap frame**: `GAGAL 0`, lembar gambarnya dilihat dan dicatat | [qa-otomatis.md](qa-otomatis.md) | Tidak boleh dilewati |
| 7 | Animasikan, pasang suara dan caption, lalu render (kualitas penuh, jangan disingkat demi cepat) | [render/mesin.md](render/mesin.md), [gaya/katalog-gaya.md](gaya/katalog-gaya.md), [gaya/hybrid-2d-3d.md](gaya/hybrid-2d-3d.md), [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md), [gaya/mekanik-animasi.md](gaya/mekanik-animasi.md), [kamera/sinematografi.md](kamera/sinematografi.md), [suara/desain-sfx.md](suara/desain-sfx.md) | - |
| 8 | Serahkan video, judul, deskripsi, dan saran setelan "AI use" | - | Pemilik yang mengunggah |
| 9 | Catat koreksi pemilik dan hasil setelah tayang, supaya panduan ini makin pas | [naskah/catatan-tuning.md](naskah/catatan-tuning.md) | - |

Kalau pemilik hanya meminta sebagian, misalnya naskah saja, berhenti setelah bagian itu.

## Aturan tetap

- **Watermark `@ztxalfa` wajib di setiap video**, samar di tengah atas, dari detik pertama. Aturan dan pemeriksanya: [gaya/watermark.md](gaya/watermark.md).
- **Efek suara dipasang menurut kejadian**, bukan ditambah di akhir. Daftarnya: [suara/kapan-pakai-sfx.md](suara/kapan-pakai-sfx.md).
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
| **Remaja 3D Real Setup 1 (pilihan pertama)**, sembilan warga, dan dua kucing | [karakter/pemeran-setup-1.md](karakter/pemeran-setup-1.md), riwayatnya di [karakter/real-setup-1.md](karakter/real-setup-1.md) |
| Warga berkebaya, berpeci, berblangkon, dan anak SD | [pustaka/README.md](pustaka/README.md#warga-berbusana-khas). Merancang yang baru: [pustaka/merancang-tokoh.md](pustaka/merancang-tokoh.md) |
| Pemancing bercaping, dengan sandal jepit atau sepatu (3D penuh) | [karakter/pemancing.md](karakter/pemancing.md) |
| Laki muda, sprite *bold-outline* di dunia 3D PBR (**opsional sesuai naskah**) | [karakter/laki-muda.md](karakter/laki-muda.md) |

**Tokoh baru wajib ditunjukkan sebagai gambar dan disetujui pemilik sebelum dianimasikan.** Tokoh Gaya 1 tanpa caping pernah ditolak karena terlihat aneh.

Gaya visual **dipilih tergantung naskah** — daftar lengkap dan cara menambah gaya baru ada di **[gaya/katalog-gaya.md](gaya/katalog-gaya.md)**:
- **3D Real Setup 1 — Tokoh Bulat Bergaris Tebal di Dunia Realistis (pilihan pertama untuk video baru)**: [gaya/garis-tebal-3d.md](gaya/garis-tebal-3d.md), tokoh [karakter/pemeran-setup-1.md](karakter/pemeran-setup-1.md), proyek acuan `projects/konten/hentikan-waktu/` (siang) dan `projects/konten/malam-tahun-baru/` (malam), dengan `kit/blender/pemeran.py`, `tokoh_bulat.py`, `hewan_bulat.py`, `latar_hidup.py`, dan aset CC0 lewat [render/aset-dan-alat.md](render/aset-dan-alat.md).
- **Gaya 1 — 3D Cerah Kartun Penuh (Blender EEVEE)**: ikan, perahu, sungai, pantai, dan bawah air di `projects/konten/mancing-tiga-tempat/blender/`.
- **3D Real Setup 2 (gaya video mesin waktu, dulu "Realistik Stikman") — Hybrid 2D-in-3D Realisme PBR (Blender EEVEE)**: karakter stikman 2D kustom *bold-outline* 3-sudut + gerak tangan ber-pivot halus di dunia 3D PBR — lihat [gaya/hybrid-2d-3d.md](gaya/hybrid-2d-3d.md), [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md), dan **[gaya/mekanik-animasi.md](gaya/mekanik-animasi.md)**. Template produksi tersedia di `projects/konten/habiskan-23-triliun/` dan `projects/konten/survival-amazon-24jam/`.

Selera pemilik soal gambar dicatat di [naskah/catatan-tuning.md](naskah/catatan-tuning.md); baca sebelum membuat adegan.
Standar kamera, cahaya, gerak, pemeriksaan gambar, dan daftar cacat yang harus dihindari ada di [resep-kualitas.md](resep-kualitas.md).
**Wajib dibaca sebelum membangun shader, gedung, daun, dan atmosfer 3D:** [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md) (16 teknik master realisme 3D API Blender 5.2 EEVEE, termasuk standar Opsi 2 High-Key & 7 modul daur ulang `kit/blender/`: `kamera.py`, `alam.py`, `buat_tekstur_botani.py`, `buat_sprite_hd.py`, `gerak_badan.py`, `properti_hd.py`, dan `koreografi.py`).
**Wajib dibaca untuk pembukaan dramatis, susun puzzle/pohon bertahap, & garis ukur 1-titik:** [gaya/koreografi-susun.md](gaya/koreografi-susun.md) (`jatuh_dari_langit`, `daftar_susun_stagger`, `GarisUkurTitik`, disarikan dari `@KalauBolehTau`, `@ManusiaArsitek`, `commotion`, & `Anima`).
**Wajib dijalankan sebelum render penuh:** [qa-otomatis.md](qa-otomatis.md) (`kit/blender/gerbang.mjs` memeriksa setiap frame; untuk 3D Real Setup 2 ditambah `kit/blender/cek_cacat.py` — cek kaki menembus/melayang, *clipping* objek, *Z-fighting*, layar ganda, karakter hantu, & framing).
**Wajib dibaca sebelum menganimasikan aksi, proses fisika, arah gerak hewan, dan tumpukan lantai:** [gaya/mekanik-animasi.md](gaya/mekanik-animasi.md) (kualitas nomor satu, dilarang prop sulapan, anti *Z-fighting*, *forward dot product*, dan pra-uji gerak 4 frame).
Hook kamera 0–6 detik ada di [kamera/hook-kamera.md](kamera/hook-kamera.md). Angle siap tempel untuk 3D Real Setup 1 ada di [kamera/angle-setup-1.md](kamera/angle-setup-1.md). Teknik kamera umum, **Formula Skala Massal 3-Lapis**, dan **Latar Belakang Hidup 5-Lapis** ada di [kamera/sinematografi.md](kamera/sinematografi.md).
Standar desain efek suara 4-lapis CC0 (7.863 file `Robj1925/free-sfx-library`), *VO sidechain ducking*, dan mastering `-14,5 LUFS` ada di [suara/desain-sfx.md](suara/desain-sfx.md).
Untuk produksi paralel dua video sekaligus (PC lokal merender Blender 3D sambil Gemini Web `Task` merender Three.js/Motion 2D hingga 60 detik), lihat [render/mesin.md](render/mesin.md).

Folder `kamera/` dan `gaya/` sudah tersedia — baca keduanya sesuai kebutuhan naskah.

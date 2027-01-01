# Katalog Gaya Visual (Modular & Terus Bertambah)

Daftar resmi pilihan **gaya visual** untuk pertanyaan Bagian B `#7` ([pertanyaan.md](../pertanyaan.md)). Agen mana pun (Claude Code, Antigravity, Codex, OpenCode, Gemini Web) dapat langsung memilih gaya berdasarkan naskah, **atau menambahkan Gaya Visual baru** tanpa mengubah gaya yang sudah ada.

> **Prinsip utama:** Jangan memaksakan satu gaya untuk semua cerita, dan jangan memotong kualitas/proses animasi demi mempercepat waktu render.

> **Nama resmi dari pemilik (30 Desember 2026):** "3D Real Setup 1" = tokoh bulat 3D penuh (`TokohBulat`). "3D Real Setup 2" = gaya video mesin waktu (`survival-amazon-24jam`). Keduanya **berbeda**: jangan mencampur tokohnya. Sejak 30 Desember 2026 malam, **wajah** Setup 1 digambar ala stikman, tetapi badannya tetap 3D penuh dan namanya tidak berubah.

| # | Nama Gaya | Mesin | Tokoh | Patokan | Cocok untuk | Panduan Utama |
|---|---|---|---|---|---|---|
| **3D Real Setup 1** (pilihan pertama) | **Tokoh Bulat Bergaris Tebal di Dunia Realistis**. Tokohnya sudah disetujui pemilik | Blender 5.2 EEVEE | Remaja berwajah stikman, badan 3D penuh, bebas diputar kamera ([pemeran-setup-1.md](../karakter/pemeran-setup-1.md)) | Malam: `projects/konten/malam-tahun-baru/`. Siang: `projects/konten/hentikan-waktu/`, videonya `explore/video/hentikan-waktu-v1-1080p60.mp4` | Hampir semua cerita: komedi, edukasi, simulasi, kampung, rumah, kota | [garis-tebal-3d.md](garis-tebal-3d.md), [gambar-mengajar.md](gambar-mengajar.md) |
| **Gaya 1** | **3D Cerah Kartun Penuh** (*Full 3D Stylized*) | Blender 5.2 EEVEE | Boneka 3D penuh ([pemancing.md](../karakter/pemancing.md)) | `explore/video/mancing-tiga-tempat-v4-1080p60.mp4` | Alam terbuka, ikan/satwa bawah air, perahu, sungai/pantai, alat fisik yang butuh kedalaman 3D penuh | [resep-kualitas.md](../resep-kualitas.md), `projects/konten/mancing-tiga-tempat/` |
| **3D Real Setup 2** | **Gaya video mesin waktu (Amazon)**. Dulu bernama Gaya 2 / Realistik Stikman (*Hybrid 2D-in-3D Realisme PBR v5 HD*) | Blender 5.2 EEVEE | Stikman 2D *bold-outline* **2× HD** 3-sudut, badan 2.5D berisi ([laki-muda.md](../karakter/laki-muda.md)) | `explore/video/habiskan-23-triliun-full-v2-1080p30.mp4`, `explore/video/survival-amazon-24jam-full-v6-1080p60.mp4`, QA v5 HD `explore/umum/uji-kamera-b1/qa_v5/` | Cerita simulasi, *survival*, drama ringan, edukasi sehari-hari, kota/warung/hutan PBR terang natural, kamera dinamis, dan mekanik proses bertahap | [hybrid-2d-3d.md](hybrid-2d-3d.md), [resep-realisme-3d.md](resep-realisme-3d.md), [mekanik-animasi.md](mekanik-animasi.md) |

*(Catatan: Untuk proyek paralel cepat di Gemini Web `Task` atau infografis ringan, tersedia juga **Three.js / Motion 2D** lewat HyperFrames — lihat [render/mesin.md](../render/mesin.md).)*

---

## Ringkasan Perbedaan Gaya 1 vs 3D Real Setup 2

- **Gaya 1 (3D Cerah Kartun Penuh):** seluruh dunia **dan** karakter berupa mesh 3D membulat dengan warna cerah ramah; kuat pada interaksi joran/senar/percikan air dan bawah air.
- **3D Real Setup 2 (dulu Gaya 2 / Realistik Stikman, Hybrid 2D-in-3D PBR v5 HD):** **karakter** berupa sprite stikman 2D *bold-outline* **2× HD** 3 sudut (`depan`, `samping`, `belakang`) dengan badan 2.5D berisi (`kit/blender/buat_sprite_hd.py`, `kit/blender/gerak_badan.py`, `SKALA_PX_HD = 0,0009375 m/px`, `tanam_kaki=True`), sedangkan **dunia & properti** memakai **16 teknik master** realisme PBR dengan standar **Opsi 2 High-Key** (`Khronos PBR Neutral`, nol kabut untuk siang/hutan cerah, `MULTIPLE_SCATTERING`, `SistemAngin`, tekstur botani/PBR `1024px`, dan `properti_hd.py`). *(Adegan malam/moody tetap boleh memakai `AgX - Punchy` + `VolumeScatter` sesuai naskah.)*

---

## Cara Menambah Gaya Visual Baru (3D Real Setup 3, dan seterusnya)

Setiap kali pemilik menyetujui gaya visual baru, agen cukup melakukan 3 langkah kecil agar rapi dan bisa dipakai semua agen:

1. Buat 1 file panduan khusus di folder ini: `.agents/skills/buat-video/gaya/<nama-gaya>.md` (isi: kapan dipakai, mesin, palet/pencahayaan, struktur rig/aset, template proyek acuan, dan jebakan yang sudah teruji).
2. Tambahkan 1 baris baru di tabel atas (**3D Real Setup 3**, dst.) beserta jalur file video patokannya di `explore/video/`.
3. Tambahkan 1 opsi huruf berikutnya di **Bagian B `#7`** pada [pertanyaan.md](../pertanyaan.md).

Jangan menimpa atau menghapus gaya lama — biarkan katalog ini terus bertambah seiring jumlah eksperimen yang berhasil.

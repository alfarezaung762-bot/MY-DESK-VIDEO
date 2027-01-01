# Mesin render

## Pilih mesinnya

| | Blender | three.js lewat HyperFrames | Motion 2D lewat HyperFrames |
|---|---|---|---|
| Cocok untuk | Alam, bangunan, air, potongan melintang | HP, tampilan aplikasi, 3D ringan | Tulisan, grafik, kartun datar |
| Tampilan | Paling dekat dengan video 3D yang sedang ramai | Lebih sederhana (contoh: `projects/konten/tol-webgl`) | Datar (contoh: `projects/konten/tol-motion`) |
| Render 60 detik | Sekitar 1 jam | Beberapa menit | Beberapa menit |
| Kalau revisi | Render ulang adegannya saja | Cepat | Cepat |

Boleh dicampur: Blender membuat gambarnya, HyperFrames memasang caption, suara, dan efek.

## Blender

### Memasang (sekali per komputer)

Jalankan dari akar repo. Nilai hash harus sama persis sebelum dibuka.

```powershell
curl.exe -L -o blender.zip https://download.blender.org/release/Blender5.2/blender-5.2.6-windows-x64.zip
(Get-FileHash blender.zip -Algorithm SHA256).Hash -eq "005457C5228EB777ADADC3587A8D8EEF864CAC730B92001F6CFFD1918C1F033E"
tar -xf blender.zip
Move-Item blender-5.2.6-windows-x64 tools\blender
New-Item -ItemType Directory tools\blender\portable
Remove-Item blender.zip
```

Folder `portable` membuat setelan Blender tersimpan di sini, bukan di AppData.

### Urutan kerja

1. **Gambar diam** untuk tiap adegan, tunjukkan ke pemilik:

   ```powershell
   tools\blender\blender.exe -b --factory-startup -P .agents\skills\buat-video\render\contoh-adegan.py -- BLENDER_EEVEE 1080 1920 32 explore\foto\uji.png
   ```

2. **Animasi** ke frame PNG. Kalau terhenti, jalankan lagi; frame yang sudah ada dilewati. Angka terakhir adalah detik:

   ```powershell
   tools\blender\blender.exe -b --factory-startup -P .agents\skills\buat-video\render\contoh-adegan.py -- BLENDER_EEVEE 1080 1920 32 explore\umum\frame-uji 2.5
   ```

3. **Gabungkan frame** menjadi klip:

   ```powershell
   ffmpeg -framerate 30 -i explore\umum\frame-uji\%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 adegan-01.mp4
   ```

4. **Pasang di HyperFrames**: simpan klip di `assets/video/` milik proyek, lalu taruh di `index.html` di bawah caption:

   ```html
   <video id="adegan-01" src="assets/video/adegan-01.mp4" muted playsinline data-track-index="0" data-start="0" data-duration="2.5"></video>
   ```

`contoh-adegan.py` adalah contoh yang sudah teruji. Salin ke folder proyek, lalu ganti tokoh, tempat, dan gerakannya. Jangan mengubah contohnya.

### Waktu render (RTX 2060 SUPER, diukur 26 Desember 2026)

| Mesin | Ukuran | Sampel | Per frame | 60 detik (30 fps) |
|---|---|---|---|---|
| EEVEE | 540×960 | 16 | 1,35 detik | sekitar 40 menit |
| **EEVEE** | **1080×1920** | **32** | **2,0 detik** | **sekitar 60 menit** |
| Cycles | 1080×1920 | 48 | 5,6 detik | sekitar 170 menit |

EEVEE sudah cukup bagus, jadi pakai itu dulu. Pemakaian pertama kali lebih lama sekitar 30 detik.
Untuk menilai gerakan, render 2–3 detik saja. Render panjang dijalankan di latar belakang, satu per satu.

### Prinsip Kualitas & 3 Mode Performa Render

- **Jangan memotong kualitas demi mempercepat waktu render.** Resolusi (`1080×1920`), jumlah sampel (`16–32 spp`), cahaya, dan efek 3D **selalu 100% identik** di ketiga mode di bawah — yang berubah hanya jeda napas antar-frame, batas thread CPU, prioritas proses OS, dan jeda pendinginan antar-adegan.
- Semua mode tetap mendukung *auto-resume* penuh (aman dihentikan dan dilanjutkan kapan saja):

| Mode | Flag `buat.mjs` | Target Beban | Jeda Antar-Frame (`PERFORMA`) | Thread CPU Blender | Prioritas OS | Jeda Antar-Adegan |
|---|---|---|---|---|---|---|
| **Standar (bawaan / saran)** | `--mode=standar` | **~80%** | `0,25 × waktu_frame` (duty cycle 80%) | `~80%` thread | `BelowNormal` | `20 detik` |
| **Irit** | `--mode=irit` (atau `--santai`) | **~50%** | `1,00 × waktu_frame` (duty cycle 50%) | `~50%` thread | `Low` | `45 detik` |
| **Performa Penuh** | `--mode=penuh` | **100%** | Tanpa jeda (`0 dtk`) | Semua (`-t 0`) | `Normal` | `10 detik` |

```powershell
node projects/konten/<id>/buat.mjs --mode=standar   # ~80% performa (bawaan)
node projects/konten/<id>/buat.mjs --mode=irit      # ~50% performa (paling adem)
node projects/konten/<id>/buat.mjs --mode=penuh     # 100% performa (paling cepat)
```

### Yang perlu diingat di Blender 5.2

- Nama mesinnya `BLENDER_EEVEE`, bukan `BLENDER_EEVEE_NEXT`.
- Node Random Value punya banyak soket. Ambil yang `enabled`, jangan memakai nomor urut.
- Pakai `random.seed(...)` supaya hasil tiap render sama.
- Adegan siang tampak kusam dengan exposure 0. Contoh ini memakai 0,6.
- Rumput dan daun disebar dengan Geometry Nodes, bukan dibuat satu per satu.
- **Cari benda yang diam-diam berat sebelum render penuh.** Pohon `polyhaven:tree_small_02` berisi 1,78 juta titik, lebih dari separuh isi adegan `halaman()`. Setelah daunnya dikurangi dengan `ringankan()` di `malam-tahun-baru/blender/pembuka.py`, waktu tiap gambar turun dari 2,3 menjadi 1,15 detik (diukur di 270×480) dan bedanya tidak terlihat di malam hari. Hitung dengan `len(o.data.vertices)`.
- Satu proses Blender untuk adegan besar memakai sekitar 3 GB RAM. Di komputer 12 GB ini jalankan **paling banyak dua**, dan satu saja saat render penuh.

### Contoh video Blender yang lengkap

`projects/konten/mancing-tiga-tempat/` berisi 23 adegan untuk 83 detik. Salin yang perlu, jangan mengubah aslinya.

| Berkas | Isi |
|---|---|
| `blender/dasar.py` | Bahan, bentuk dasar, tali, kamera, cahaya, kabut air, perintah render |
| `blender/makhluk.py` | Tokoh, pancing, umpan, enam jenis ikan, percikan air |
| `blender/alam.py` | Rumput, pohon, sungai, pantai, laut, karang, perahu |
| `blender/adegan.py` | Isi tiap adegan. Waktunya ada di `jadwal.json` |
| `efek.py` | Efek suara buatan sendiri, jadi bebas hak cipta |
| `kit/setup1/` | Untuk 3D Real Setup 1, isi `buat.mjs` dan `rakit.mjs` di bawah ini ada di sini. Berkas di proyeknya hanya memanggil |
| `buat.mjs` | Render semua adegan, lalu menjalankan `rakit.mjs`. Kalau terhenti, jalankan lagi; ia melanjutkan |
| `rakit.mjs` | Menggabung klip, suara, dan caption menjadi video (sekitar 5 menit). `node rakit.mjs uji 5.9,14.7` membuat gambar uji di detik itu |

Pelajaran dari video ini:

- Uji semua adegan dulu dengan gambar kecil (180×320, 5 sampel, 2–3 detik per adegan), perbaiki sekaligus, baru render penuh.
- Render penuh 1080×1920 dengan 20 sampel rata-rata 1 detik per frame: 0,7 di bawah air, sampai 2,2 di sungai berumput. Video 83 detik (30 fps) butuh sekitar 42 menit, di luar penggabungan.
- `rakit.mjs` sengaja tidak memakai `studio.mjs render`. Caption dipotret hanya saat berubah lalu ditempel dengan ffmpeg, jadi jauh lebih ringan untuk SSD dan RAM.
- Kalau ada yang salah di satu adegan, hapus klipnya di `assets/video/`, lalu jalankan `buat.mjs`. Hanya adegan itu yang dirender ulang. Jangan mengurai klip lama menjadi PNG lalu menyandinya lagi: terangnya bergeser sekitar satu tingkat dan terlihat sebagai kedipan di sambungannya.
- Periksa juga frame saat tokoh berkedip dan sambungan senar ke kail. Dua hal itu lolos dari gambar uji dan baru terlihat di video jadi.
- Kabut bawah air dibuat dari kotak besar, bukan dari World. Kabut di World memblokir matahari sehingga gambarnya gelap.
- Warna `Khronos PBR Neutral` lebih cerah dan bersih daripada `AgX`.
- Tangan tokoh dibuat bulat polos. Jari terlihat aneh menurut pemilik.

## HyperFrames (three.js dan motion 2D)

```powershell
node kit/studio.mjs new konten <id> "<judul>"
node kit/studio.mjs render <id>
```

`studio.mjs render` selalu 9:16 dan 60 fps. Untuk 16:9, jalankan HyperFrames langsung dengan `--resolution landscape`.
Komponen siap pakai dijelaskan di `kit/README.md`, pilihan gayanya di `docs/katalog-video.md`.

## Produksi paralel: PC lokal + Gemini Web Task

> **Jangan tertukar:** Gemini Web `Task` di bagian ini tidak punya GPU dan Blender. **Google Colab lain lagi: Blender bisa dirender di sana**, dan video `tertinggal-di-gunung` seluruhnya dibuat di Colab. Caranya di [colab.md](colab.md).

Supaya dua video atau lebih bisa berjalan bersamaan tanpa membebani RAM 12 GB di PC lokal, bagi tugas per mesin:

| Mesin | Tugas terbaik | Beban PC lokal | Biaya CU |
|---|---|---|---|
| **PC Lokal (RTX 2060 SUPER, 12 GB RAM)** | Blender 3D EEVEE (alam, air, tokoh 3D), Whisper `waktu-kata.py`, `rakit.mjs` / `ffmpeg` remux suara, `git commit/push` (tetap maks. 1 proses Blender sekaligus) | Penuh | 0 |
| **Gemini Web `Task` (paralel)** | Three.js 3D ringan (jalanan, diorama, kota, UI) dan Motion 2D/2.5D hingga **60 detik `1080×1920` `30 fps`** dalam 1 sesi | 0 | 0 |
| **Google Colab (AI Pro)** | **Render Blender 3D Real Setup 1**, gambar uji, dan suara TTS open-source. Caranya di [colab.md](colab.md), notebooknya `tools/colab/render-setup1.ipynb` | 0 | Sekitar 1,32 unit per jam (T4) dari 200 per bulan |

### Hasil uji ketahanan nyata (27 Desember 2026)

- **Lingkungan VM `Task`:** Debian Linux (`2` vCPU, `7,8 GiB` RAM, tanpa GPU, tanpa `blender`, tanpa akses internet keluar). Sudah tersedia `Node`, `Chromium`, `FFmpeg`, `Python 3.11`, dan font lokal.
- **Uji penuh 60 detik (`projects/konten/tol-webgl`, `1080×1920`, `30 fps`, `1.800 frame`, WebGL via SwiftShader CPU):**
  - Dipecah **6 segmen × 10 detik** (`seg_00.mp4`–`seg_05.mp4`, 300 frame per segmen).
  - Render frame: `2.702,65 detik` (`45,0 menit`, rata-rata `1,501 dtk/frame`, rentang `1,388–1,611 dtk/frame`).
  - Encode MP4: `140,45 detik` (`2,3 menit`). Total `~47,4 menit`, **`0` error JS**, ukuran `50,78 MB` (`H.264 yuv420p`, `+faststart`, AAC stereo 48 kHz).
  - Remux audio lengkap (teruji 27 Des 2026): TTS Google `Puck` dibuat terpisah per beat (`b1`–`b9`, tepat di timestamp pergantian adegan) + SFX, dicampur hingga **`-14,2 LUFS`** / true peak **`-1,4 dBFS`** (AAC `48 kHz` stereo, `197 kbps`), lalu digabung lewat `ffmpeg -c:v copy` menjadi **`60,00 detik`**, **`50,81 MB`** (kualitas video identik tanpa render ulang).
- **Pembanding lebih ringan:** diorama Three.js 15 detik (`~0,69 dtk/frame`, sekitar 5 menit dengan `MeshStandardMaterial`); Motion 2.5D (`~0,57 dtk/frame`).

### Menjaga PC lokal dan Gemini Web tetap sinkron

- **Satu sumber aturan (branch `main`):** setiap ada perubahan skill, panduan suara, atau komponen di repo lokal, lakukan `git push` terlebih dahulu lalu buka sesi Gemini Web `Task` baru dan lakukan **`Import code`** ulang agar kedua sisi membaca versi yang sama.
- **Anti-bentrok saat produksi paralel:** selalu gunakan `id` proyek yang berbeda antara PC lokal (mis. Blender 3D) dan Gemini Web `Task` (mis. Three.js atau Motion 2D), dan periksa `projects/INDEX.md` sebelum memulai video baru.

### Cara menjalankan sesi paralel di Gemini Web `Task`

1. Buka Gemini Web, pilih mode **`Task`**, lalu **`Upload & tools -> More uploads -> Import code`** dan masukkan URL repo GitHub publik ini (branch `main`).
2. `Import code` bersifat **snapshot satu arah** per sesi. Setiap kali skill atau kode baru di-push ke repo, buka sesi `Task` baru lalu lakukan `Import code` lagi.
3. **Standar suara sama di dua sisi:** daftar suara pilihan pemilik ada di [../suara/google-tts.md](../suara/google-tts.md) — **TTS Google (`Puck` `id-ID` kasual-informatif sebagai utama, atau `Orus` / `Charon`)**. Karena `.mp3` dan `.mp4` tidak masuk Git, kalau sesi Gemini Web mendukung TTS langsung, buat dengan suara standar itu; kalau VM `Task` sedang offline tanpa TTS, unggah `voiceover.mp3` ke chat `Task` atau minta Gemini membuat SFX sintetis sementara lalu gabungkan `voiceover.mp3` final di PC lokal tanpa render ulang video:

   ```powershell
   ffmpeg -i video-gemini.mp4 -i assets/voiceover.mp3 -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -shortest hasil-final.mp4
   ```

### Aturan teknis wajib di VM Gemini Web `Task`

- **GSAP `tl.seek(t, false)` (bukan `true`):** argumen kedua GSAP adalah `suppressEvents`. Memakai `true` mematikan `onUpdate` (`drawFrame`) sehingga adegan 3D WebGL membeku di Beat 01.
- **Bundel offline `file://`:** Chromium di VM memblokir `http://127.0.0.1`. Gabungkan modul JS, vendor (`kit/vendor/three.module.min.js`, `kit/vendor/gsap.min.js`), dan font (`assets/fonts/*.woff2`) sebagai `data:` URI atau `Blob URL` base64 ke satu berkas HTML mandiri yang dibuka lewat `file://`.
- **Atur visibilitas `.clip.beat` manual:** tanpa runner HyperFrames, nyalakan hanya elemen yang memenuhi `data-start <= t < data-start + data-duration` agar teks beat tidak saling menumpuk.
- **Viewport dan skala:** pakai `viewport 720×1280` dengan `deviceScaleFactor: 1.5` untuk menghasilkan tepat `1080×1920`.
- **Material SwiftShader:** hindari `MeshPhysicalMaterial` dengan `transmission` (memperlambat >2× di CPU); pakai `MeshStandardMaterial`.
- **Pecah per segmen 10 detik (300 frame):** wajib untuk durasi 30–60 detik agar RAM/disk stabil dan sesi tidak terputus, lalu gabungkan dengan `ffmpeg -f concat` dan `-movflags +faststart`.
- **QA wajib sebelum selesai:** periksa minimal 6 frame tersebar (misal `02s, 12s, 25s, 36s, 49s, 58s`) dan output `ffprobe`. Pastikan WebGL tidak hitam, font termuat, teks beat tidak tumpang tindih, dan tidak ada objek menghalangi judul/tokoh (catatan komposisi asli `tol-webgl`: pada `02s` palang gantry melintang di atas tulisan `JALAN TOL` dan pada `25s` tiang rambu dekat sisi kanan tokoh).

### Contoh prompt singkat siap salin untuk Gemini Web `Task`

```text
Render projects/konten/<id> selama 60 detik (1080x1920, 30 fps, H.264 yuv420p, +faststart) dari repo yang sudah di-import.
Aturan wajib:
1. Bundel semua modul JS, vendor (three.module.min.js, gsap.min.js), dan font menjadi satu HTML offline (data URI / Blob URL) dan buka via file:// (jangan pakai 127.0.0.1).
2. Saat seek timeline GSAP, WAJIB pakai tl.seek(t, false) agar onUpdate/drawFrame tetap berjalan.
3. Atur visibilitas .clip.beat manual per frame (data-start <= t < data-start + data-duration) supaya teks tidak bertumpuk.
4. Pakai viewport 720x1280 dengan deviceScaleFactor 1.5; hindari MeshPhysicalMaterial transmission.
5. Pecah render menjadi 6 segmen x 10 detik (300 frame/segmen), lalu gabungkan via ffmpeg concat (+faststart).
6. Suara standar: ikuti .agents/skills/buat-video/suara/google-tts.md — TTS Google (Puck, id-ID — bergaya kasual-informatif; alternatif: Orus atau Charon). Kalau VM tidak punya TTS langsung dan file .mp3 belum terlampir, buat SFX sintetis sementara sesuai jadwal <audio> untuk diremux dengan voiceover.mp3 nanti.
7. Sebelum selesai, laporkan waktu render tiap segmen, jumlah error JS, output ffprobe, dan hasil QA 6 frame tersebar (02s, 12s, 25s, 36s, 49s, 58s).
```

## Sebelum menyerahkan video

1. Ukuran, fps, dan durasi sesuai `brief.json` (periksa dengan `ffprobe`).
2. Ambil gambar tiap 2–3 detik, lalu lihat: caption tidak menutupi wajah, tidak ada benda terpotong atau menembus.
3. Detik pertama langsung menarik, tidak hitam dan tidak kosong.
4. Suara dan gambar cocok di awal, tengah, dan akhir.

## Kalau satu frame terlalu lama

Ukur dulu, jangan langsung menunggu semalaman. Dari video salju (31 Desember 2026):

- Lapisan bening selebar lantai (embun, kaca, es dengan `surface_render_method = "BLENDED"`) ikut dihitung bayangannya oleh semua lampu area. Satu adegan butuh **11,7 detik per frame**; setelah `visible_shadow = False` pada benda bening, jadi **3 detik** dengan gambar yang sama.
- Blur gerak, pantulan, dan kedalaman fokus hampir tidak berpengaruh di adegan itu. Jangan mematikannya tanpa mengukur.
- Pemeriksaan semua frame untuk 25 adegan makan waktu lama. Periksa dulu setiap 8 frame dengan `periksa_frame.py ... 8 --tanpa-gambar`, betulkan semuanya, baru jalankan `gerbang.mjs periksa`.
- Tokoh yang disembunyikan di luar gambar jangan ditaruh di satu titik yang sama, karena dihitung saling menembus.
- Pose yang berganti di tengah bidikan harus dihaluskan dengan `halus()`. Pergantian pada `if v > ...` harus sama persis dengan detik potongan kamera; selisih 0,02 detik saja membuat tokoh melompat satu frame.
- Blender kadang berhenti sendiri di tengah render. `buat.mjs` proyek salju mencoba lagi sampai 15 kali dan melanjutkan dari frame terakhir.

## Belum diuji

- Tokoh berjalan, atau mulutnya bergerak mengikuti suara, di Blender.
- Video 16:9 dari awal sampai akhir.
- Render 60 fps penuh untuk durasi 60 detik (3.600 frame) atau durasi lebih dari 60 detik di Gemini Web `Task`.

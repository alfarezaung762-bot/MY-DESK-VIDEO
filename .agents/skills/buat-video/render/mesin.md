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

### Yang perlu diingat di Blender 5.2

- Nama mesinnya `BLENDER_EEVEE`, bukan `BLENDER_EEVEE_NEXT`.
- Node Random Value punya banyak soket. Ambil yang `enabled`, jangan memakai nomor urut.
- Pakai `random.seed(...)` supaya hasil tiap render sama.
- Adegan siang tampak kusam dengan exposure 0. Contoh ini memakai 0,6.
- Rumput dan daun disebar dengan Geometry Nodes, bukan dibuat satu per satu.

### Contoh video Blender yang lengkap

`projects/konten/mancing-tiga-tempat/` berisi 23 adegan untuk 83 detik. Salin yang perlu, jangan mengubah aslinya.

| Berkas | Isi |
|---|---|
| `blender/dasar.py` | Bahan, bentuk dasar, tali, kamera, cahaya, kabut air, perintah render |
| `blender/makhluk.py` | Tokoh, pancing, umpan, enam jenis ikan, percikan air |
| `blender/alam.py` | Rumput, pohon, sungai, pantai, laut, karang, perahu |
| `blender/adegan.py` | Isi tiap adegan. Waktunya ada di `jadwal.json` |
| `efek.py` | Efek suara buatan sendiri, jadi bebas hak cipta |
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

## Sebelum menyerahkan video

1. Ukuran, fps, dan durasi sesuai `brief.json` (periksa dengan `ffprobe`).
2. Ambil gambar tiap 2–3 detik, lalu lihat: caption tidak menutupi wajah, tidak ada benda terpotong atau menembus.
3. Detik pertama langsung menarik, tidak hitam dan tidak kosong.
4. Suara dan gambar cocok di awal, tengah, dan akhir.

## Belum diuji

- Tokoh berjalan, atau mulutnya bergerak mengikuti suara, di Blender.
- Video 16:9 dari awal sampai akhir.

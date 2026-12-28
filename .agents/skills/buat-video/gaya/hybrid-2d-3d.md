# Gaya: Hybrid 2D-in-3D (Blender EEVEE)

Gaya **opsional, tergantung naskah**: karakter sprite 2D bergaris tepi tebal (*bold-outline*) hidup di dalam dunia 3D PBR yang kaya cahaya, bayangan, pantulan, dan properti mikro.

- **Patokan demo singkat:** `explore/video/uji-hybrid-3dtk-v3-1080p30.mp4` (`1080×1920`, `30 fps`, `~1,9 dtk/frame` di RTX 2060 SUPER `16 spp`).
- **Patokan produksi penuh:** `projects/konten/habiskan-23-triliun/` → `explore/video/habiskan-23-triliun-full-v2-1080p30.mp4` (`1080×1920`, `30 fps`, `177 dtk`, `28` adegan, `5.310` frame, rata-rata `~1,17 dtk/frame` di RTX 2060 SUPER `16 spp` dengan *shared-mesh instancing*).

## Kapan dipakai vs gaya lain

| Situasi naskah | Gaya yang cocok |
|---|---|
| Cerita simulasi, drama ringan, suasana kota/warung/kantor, edukasi sehari-hari penuh properti lokal | **Hybrid 2D-in-3D** (dokumen ini) |
| Alam terbuka, sungai, pantai, bawah air, atau objek 3D penuh yang butuh kedalaman tubuh | Boneka 3D ([pemancing.md](../karakter/pemancing.md)) di Blender EEVEE |
| Infografis cepat, alur peta, atau eksperimen paralel di Gemini Web `Task` | Three.js / Motion 2D lewat HyperFrames ([mesin.md](../render/mesin.md)) |

Selalu sesuaikan pilihan gaya dengan kebutuhan naskah — jangan memaksakan satu gaya untuk semua video.

## Empat pilar teknis

### 1. Dunia 3D PBR yang hidup (Blender 5.2 EEVEE)
- **Wajib baca & terapkan [resep-realisme-3d.md](resep-realisme-3d.md)** — jangan membuat gedung latar dari kotak polos tanpa jendela/lis/atap, dan **dilarang** memakai garis tepi hitam kartun (`stroke`) pada tekstur daun/rumput/tanah 3D (garis tebal 2D hanya untuk karakter & papan UI).
- Warna: **AgX (`AgX - Punchy`)** + Compositor `ColorBalance` (bayangan biru sejuk vs sorot emas hangat) untuk suasana sinematik semi-realistis (`16–20 sampel`, `1080×1920`).
- Material berlapis: **`ao >= 0.45`** dan **`kasar_var >= 0.14`** aktif bawaan di `bahan()`, *wet/dry puddle mask* pada lantai basah, *slope moss splatting* (`lumut_atas`) pada batu/akar, `LightProbe (PLANE)` untuk refleksi planar, dan **`ShaderNodeBsdfTranslucent`** agar daun/terpal ditembus sinar matahari.
- Cahaya & atmosfer: langit fisik `MULTIPLE_SCATTERING` + kontras hangat–dingin (tanpa lampu isi depan berlebih), **`kabut_volumetrik()`** (`VolumeScatter`, `use_volumetric_shadows=True`) + **Mist Pass** + DOF 3-bidang (`f/2.0–2.6` + rumput *foreground* buram dekat lensa), *Compositor Glare* **Fog Glow**, dan partikel debu cahaya melayang.

### 2. Karakter 2D *bold-outline* bertinggi dewasa seragam
- Gunakan panduan [laki-muda.md](../karakter/laki-muda.md) atau buat variasi tokoh dewasa dengan **skala meter-per-piksel identik** (`0,001875 m/px`) dan ukuran kepala setara agar tidak ada tokoh dewasa yang terlihat seperti anak kecil.
- Selalu beri **bayangan kontak lembut** tepat di bawah alas kaki, dan kunci titik bawah telapak kaki saat animasi bernapas (`z_tengah = z_lantai + skala_tinggi × aktif_m`) supaya sol sepatu tidak tenggelam maupun melayang.
- Saat memutar bidang karakter sedikit ke arah kamera, cek tepi kiri/kanannya tidak menembus bangku, meja, atau tiang di dekatnya.

### 3. Gerak halus berbasis pivot sendi (*smooth*)
- **Wajib pisahkan bagian bergerak** menjadi beberapa bidang anak ber-pivot tepat di sendinya (`bahu`, `siku`, `leher`, `pinggul`) dengan offset kedalaman tipis (`±0,004–0,008 m`):
  - Ayunan tangan, lambaian, mengangkat barang, dan anggukan kepala digerakkan **kontinu tiap frame** memakai kurva *easing* (`halus()`, ancang-ancang + redaman lembut).
  - *Frame swap* 1 frame **hanya** untuk kedip mata (`0,12–0,14 dtk`) atau perubahan ekspresi wajah singkat.
- Jangan menukar 1 PNG badan utuh untuk menggerakkan tangan karena hasilnya terlihat patah/melompat.

### 4. Pelengkap pemodelan, skala massal & latar 5-lapis
- **Wajib riset 2–4 foto referensi Google Images** (lewat `/browser`) untuk setiap objek, hewan, atau tanaman khas yang disebut naskah (mis. kapsul waktu, semut peluru, daun pisang hutan, kapibara, laba-laba pengembara) dan pilih foto acuan paling jelas **sebelum** menggambar sprite SVG atau memodelkan objek 3D, agar bentuk, warna, dan proporsinya tidak meleset.
- Sebelum memodelkan objek 3D kompleks (kendaraan, kipas, gerobak, bangunan), **periksa foto referensi dunia nyata** agar siluet dan proporsinya tidak kaku seperti kotak.
- **Pisahkan mesh dan titik pivot** untuk setiap bagian benda yang bergerak (setang, roda, baling-baling, pintu) sebagai objek anak terpisah supaya benda bisa bergerak mengikuti hukum fisika nyata.
- Ikuti aturan sudut kamera, **Formula Skala Massal 3-Lapis** (instancing palet uang, kerumunan warga, armada kapal sampai cakrawala), dan **Latar Belakang Hidup 5-Lapis** di [kamera/sinematografi.md](../kamera/sinematografi.md).

## Arsitektur & Aturan Teknis Produksi Penuh (template `habiskan-23-triliun`)

Saat membuat video Hybrid 2D-in-3D baru, **salin kerangka dari `projects/konten/habiskan-23-triliun/`**, jangan mulai dari nol.

### 1. Generator sprite SVG→PNG modular (`blender/buat_rig_sprites.mjs`)
- Merender puluhan sprite tajam lewat `puppeteer-core` (`runtimes/hyperframes`):
  - Tokoh utama **3 sudut** (`depan`, `samping`, `belakang`) beserta variasi ekspresi & kedip.
  - Warga pendukung bermotif (`warga1..3`, `kakek`) dan *crowd billboard* utuh 1 bidang (`crowd_bakso_1..4`, `crowd_cheer_1..4`).
  - Prop tangan (`surat`, `hp`, `bakso`, `uang20k`, `kopi`, `surat_robek`).
  - Papan/spanduk & jam digital lokal Indonesia.
- Sebelum render, cek ulang teks di sprite agar bebas merek/nama proyek atau daerah sensitif.

### 2. Rig `Tokoh2D` (`blender/rig_2d.py`) & jebakan wajib
- **Konvensi rotasi sumbu-Y di bidang `XZ`:** `0°` = lengan turun, `+90°` = kiri layar, `+180°` = lurus ke atas, `-90°` = kanan layar. Untuk menekuk siku ke dalam saat mengangkat lengan: tangan kanan (`bahu_r > 0`) pakai `siku_r` **positif** (`+40°..+68°`), tangan kiri (`bahu_l < 0`) pakai `siku_l` **negatif** (`-40°..-68°`).
- **Urutan `hide_render` prop tangan:** wajib set `hero.prop_r.hide_render` / `hero.prop_l.hide_render` **SETELAH** memanggil `Tokoh2D.atur(...)`. Jika ditulis sebelumnya, nilainya akan ditimpa otomatis oleh `atur()`.
- **Kedalaman & arah prop bertulisan:** beri offset kedalaman `y = -0,016 m` agar lingkaran telapak tangan tidak menutupi teks pada prop (mis. `20K`). Sembunyikan prop bertulisan saat `balik_x=True` agar teksnya tidak terbalik cermin.
- **Posisi terhadap bangku/gerobak:** tokoh yang berdiri di depan bangku harus diberi jarak `y` bersih agar kaki tidak menembus bangku; tokoh di belakang gerobak/meja dinaikkan `z` (`+0,40–0,45 m`) agar baju dan bahu tetap terlihat utuh (bukan kepala melayang di atas meja).

### 3. Aturan Blender 5.2 + Python
- Kembalikan durasi tiap fungsi adegan sebagai pecahan tepat **`N / FPS`** (mis. `167 / 30`), jangan angka desimal seperti `5.55` karena *banker's rounding* Python bisa memotong 1 frame.
- Semua kode warna `hx()` wajib **6 digit** (`"#222222"`, jangan `"#222"`).
- Tulis `import dasar` secara eksplisit dan panggil `dasar._BAHAN.clear()` di awal setiap fungsi adegan.
- Selalu jalankan `blender.exe` dengan `--python-exit-code 1` agar error Python langsung menghentikan proses.
- Pakai `bahan_emisi_murni` (`murni=True`) untuk surat, papan, layar HP, dan jam digital supaya tetap tajam di bawah lampu warna (merah/biru). Jaga `bloom <= 0,42` dan turunkan daya lampu praktis yang terlalu dekat wajah tokoh agar tidak *overexposed*.

### 4. Alur render bertahap & revisi overlay cepat
- Untuk video panjang (`2–3 menit`, `25–30` adegan), buat dan setujui **Bagian 1** dulu sebelum melanjutkan sisa adegan. `buat.mjs` otomatis melewati klip `.mp4` yang sudah utuh (`ffprobe -count_packets`) dan membuang PNG rusak (`<= 50 KB` atau tanpa `IEND`) bila sempat terjadi crash/restart.
- Jika QA akhir hanya menemukan cacat **overlay, papan saldo, label, caption, atau SFX**, cukup ubah `app.js` / `styles.css` / `efek.py` lalu jalankan **hanya `node projects/konten/<id>/rakit.mjs`** (`~4 menit`, 0 render ulang Blender). Skrip otomatis menaikkan nama versi (`v2`, `v3`) tanpa menimpa hasil lama.

## Daftar periksa cepat sebelum render penuh

1. Tinggi antar tokoh dewasa seimbang di gambar uji berdampingan, dan **pakaian bermotif** (flanel kotak/batik/tunik) terlihat jelas.
2. Tokoh yang berlari menjauh atau menatap objek di belakang memakai sudut **`belakang`** atau **`samping`** — bukan menghadap kamera depan.
3. Gerak tangan/kepala sudah memakai pivot sendi + *easing* (bukan swap PNG badan utuh), diuji lewat 6–8 frame berurutan.
4. Naskah yang menyebut jumlah besar (*ratusan/ribuan/jutaan/triliunan*) memakai **zoom-out/crane + instancing skala massal** dan latar belakang terisi **4–5 lapis hidup** (bukan dinding polos/2 orang).
5. Tidak ada tangan/prop menembus bangku, meja, atau tiang; tidak ada mobil/benda depan menutupi tokoh; teks surat/HP tidak memudar terkena lampu warna; `prop.hide_render` diatur **setelah** `atur()`.
6. Sol sepatu/sandal menapak utuh di bayangan lantai dan margin tepi layar aman sampai akhir gerakan kamera.
7. Untuk video panjang (`15–30` adegan), buat **contact sheet pre-check** (2 frame per adegan `270×480 8 spp` lewat `ffmpeg xstack`) + 2 frame uji `1080×1920`, periksa semuanya sebelum render penuh.
8. Pastikan seluruh elemen HUD/saldo (`#saldo`, `#s-angka`, `#s-hari`, `.dlt`, `.lbl`, `.kata`) masuk ke selector snapshot `rakit.mjs` agar perubahan angka dan warna status ikut terekam.
9. Jika render sempat terhenti/restart, periksa integritas decode tiap PNG yang sudah tersimpan sebelum digabung dengan `ffmpeg` (`-frames` wajib pas `durasi × fps`, `SCENE_JUMPS` sesuai pergantian adegan).

# Gaya: Hybrid 2D-in-3D (Blender EEVEE)

Gaya **3D Real Setup 2** (gaya video mesin waktu) di [katalog-gaya.md](katalog-gaya.md) (**opsional, tergantung naskah**): karakter sprite stikman 2D kustom bergaris tepi tebal (*bold-outline*) hidup di dalam dunia 3D PBR yang kaya cahaya, bayangan, pantulan, dan properti mikro. Wajib dipadukan dengan [resep-realisme-3d.md](resep-realisme-3d.md) dan [mekanik-animasi.md](mekanik-animasi.md).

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

### 1. Dunia 3D PBR yang hidup (Blender 5.2 EEVEE — Standar v5 Opsi 2)
- **Wajib baca & terapkan [resep-realisme-3d.md](resep-realisme-3d.md)** (16 teknik master) — jangan membuat gedung latar dari kotak polos tanpa jendela/lis/atap (pakai `kit/blender/properti_hd.py`), dan **dilarang** memakai garis tepi hitam kartun (`stroke`) pada tekstur daun/rumput/tanah 3D (garis tebal 2D hanya untuk karakter & papan UI).
- Warna (**bawaan v5 — Opsi 2 High-Key**): **`Khronos PBR Neutral`** tanpa kabut (`alam.terapkan_view(scene)`, wajib dipanggil **setelah** `dasar.siapkan(...)` karena `dasar.siapkan` mereset ke `AgX`). Preset terang natural: `rimba_pagi` (`exp=0.20`), `siang_cerah` (`exp=0.08`), `aerial_cerah` (`exp=0.12`). *(Untuk adegan malam/gelap moody, `AgX - Punchy` + `ColorBalance` & `kabut_volumetrik()` tetap boleh dipakai sesuai naskah.)*
- Material & botani HD `1024×1024`: gunakan **`kit/blender/buat_tekstur_botani.py`** (cutout edge-bled RGB, kulit kayu & tanah hutan seamless periodik FFT, bump, roughness genangan, hazard strip) bersama **`kit/blender/alam.py`** (`bahan_sprig_botani` anti-bug `DITHERED`, `bahan_kulit_kayu_hd`, `bahan_tanah_hutan_hd`, `bahan_paving_plaza_hd`, `paket_botani_opsi2`, `sebar_detail_lantai_hutan`, `buat_daun_terbang`). Tetap gunakan `ao >= 0.45`, `kasar_var >= 0.14`, *wet/dry puddle mask*, *slope moss splatting*, `LightProbe (PLANE)`, dan `ShaderNodeBsdfTranslucent`.
- Cahaya & atmosfer: langit fisik `MULTIPLE_SCATTERING` terang natural tanpa dominan kuning, *Compositor Glare* **Fog Glow** tipis, partikel debu/daun melayang tertiup `SistemAngin`, dan DOF 3-bidang (`f/2.0–2.6` + rumput *foreground* buram dekat lensa).

### 2. Karakter 2D *bold-outline* 2× HD & bertinggi dewasa seragam
- Gunakan panduan [laki-muda.md](../karakter/laki-muda.md) dengan **standar upgrade v5**: generator **`kit/blender/buat_sprite_hd.py`** (`2× HD`, skala **`SKALA_PX_HD = 0.0009375 m/px`**) dan ukuran kepala setara antar tokoh dewasa agar tidak ada yang terlihat seperti anak kecil.
- Untuk proyek lama berbasis `Tokoh2D` (`1×`), skala tetap `0,001875 m/px` — **jangan** mencampur `1×` dan `2×` tanpa menyesuaikan skala meter-per-piksel.
- Selalu beri **bayangan kontak lembut** tepat di bawah alas kaki, dan kunci titik bawah telapak kaki saat animasi bernapas/jalan/lari (`tanam_kaki=True`) supaya sol sepatu tidak tenggelam maupun melayang.
- Saat memutar bidang karakter sedikit ke arah kamera, cek tepi kiri/kanannya tidak menembus bangku, meja, atau tiang di dekatnya.

### 3. Gerak halus berbasis pivot sendi & badan 2.5D berisi (`TokohBerisi`)
- **Standar v5:** gunakan **`kit/blender/gerak_badan.py`** (`TokohBerisi` + `bidang_berisi` single-sheet cembung `8×8` **tanpa `SOLIDIFY`**) agar dada, bahu, dan kepala tampak berisi alami tanpa pinggiran hitam ganda. Pastikan sambungan siku rapat (`p_siku = 186 * SKALA_PX_HD`, `bahu_r/l = ±0.150`).
- Pisahkan bagian bergerak menjadi beberapa bidang anak ber-pivot tepat di sendinya (`bahu`, `siku`, `leher`, `pinggul`) dengan offset kedalaman tipis (`±0,004–0,008 m`):
  - Ayunan tangan, lambaian, mengangkat barang, squash-stretch dada, *shoulder shrug*, *head lag*, *waddle*, dan lari samping (`siklus_lari_samping`) digerakkan **kontinu tiap frame** memakai kurva *easing* (`halus()`, ancang-ancang + redaman lembut).
  - *Frame swap* 1 frame **hanya** untuk kedip mata (`0,12–0,14 dtk`) atau perubahan ekspresi wajah singkat.
- Jangan menukar 1 PNG badan utuh untuk menggerakkan tangan karena hasilnya terlihat patah/melompat.

### 4. Pelengkap pemodelan, skala massal & latar 5-lapis
- **Wajib riset 2–4 foto referensi Google Images** (lewat `/browser`) untuk setiap objek, hewan, atau tanaman khas yang disebut naskah (mis. kapsul waktu, semut peluru, daun pisang hutan, kapibara, laba-laba pengembara) dan pilih foto acuan paling jelas **sebelum** menggambar sprite SVG atau memodelkan objek 3D, agar bentuk, warna, dan proporsinya tidak meleset.
- Sebelum memodelkan objek 3D kompleks (kendaraan, kipas, gerobak, bangunan), **periksa foto referensi dunia nyata** agar siluet dan proporsinya tidak kaku seperti kotak.
- **Pisahkan mesh dan titik pivot** untuk setiap bagian benda yang bergerak (setang, roda, baling-baling, pintu) sebagai objek anak terpisah supaya benda bisa bergerak mengikuti hukum fisika nyata.
- Ikuti aturan sudut kamera, **Formula Skala Massal 3-Lapis** (instancing palet uang, kerumunan warga, armada kapal sampai cakrawala), dan **Latar Belakang Hidup 5-Lapis** di [kamera/sinematografi.md](../kamera/sinematografi.md).

## Kit Aset HD v5 (`kit/blender/`)

Seluruh peningkatan kualitas v5 (Opsi 2 High-Key, botani/PBR `1024px`, sprite `2× HD`, karakter 2.5D berisi, & properti/gedung HD) sudah dipromosikan menjadi **6 modul daur ulang** di `kit/blender/` — pakai langsung untuk video baru:

| Modul | Peran utama |
|---|---|
| `kit/blender/kamera.py` | Rig kamera sinematik (`tembak`, `crane`, `orbit_aman`, `dolly_zoom`, `getar_bermotivasi`, `potong_shot`) |
| `kit/blender/alam.py` | `SistemAngin`, `terapkan_view` (`Khronos PBR Neutral` Opsi 2, nol kabut), `bahan_sprig_botani`, `bahan_kulit_kayu_hd`, `bahan_tanah_hutan_hd`, `bahan_paving_plaza_hd`, `paket_botani_opsi2`, `sebar_detail_lantai_hutan`, `buat_daun_terbang` |
| `kit/blender/buat_tekstur_botani.py` | Generator 17 tekstur PBR `1024×1024` (botani edge-bled, bark/soil FFT seamless, hazard strip) |
| `kit/blender/buat_sprite_hd.py` | Generator sprite `2× HD` (`buat_paket_hero_hd`, `buat_paket_profesor_hd`, `make_spanduk_sunburst_hd`, `make_layar_hud_hd`, CLI `--out`) |
| `kit/blender/gerak_badan.py` | Karakter 2.5D berisi (`TokohBerisi`, `bidang_berisi` tanpa `SOLIDIFY`, `napas_berisi`, `ekspresi_bicara`, `siklus_jalan_berisi`, `siklus_lari_samping`, `reaksi_berisi`, `tanam_kaki=True`) |
| `kit/blender/properti_hd.py` | Properti & arsitektur HD (`gedung_hd`, `truss_panggung_x`, `panel_generator_hd`, `pot_tanaman_terakota`, `stanchion_pembatas`, `bendera_segitiga_berangin`, `bahan_hazard_silinder`, `bahan_emisi_hd`) |
| `kit/blender/koreografi.py` | Koreografi prosedural `perbarui(t)`: *sky-drop* + efek darat, susun puzzle pohon/properti bertahap (`daftar_susun_stagger`), garis ukur 1-titik (`GarisUkurTitik`), `pop_overshoot`, & `kurva_tumbuh` ([koreografi-susun.md](koreografi-susun.md)) |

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
7. Untuk video panjang (`15–37` adegan), buat **contact sheet pre-check** + **strip gerak 4 frame (`awal`, `1/3`, `2/3`, `akhir`)** pada setiap adegan aksi fisika, arah gerak hewan, interaksi penonton, dan lantai panggung rawan *Z-fighting* + minimal 4 gambar uji `1080×1920`, periksa semuanya sebelum render penuh.
8. Pastikan seluruh bidang datar sejajar punya jarak bersih **`>= 0,02 m`** (anti *Z-fighting* lantai berkedip hitam), ruang yang dimasuki tokoh memakai **cangkang berongga `bmesh` 220°** (bukan silinder padat), dan arah gerak hewan/ikan lolos cek *forward dot product* (`rot_z = +90°` untuk gerak `+X` bila mesh menghadap `-Y`).
9. Pastikan seluruh elemen HUD/saldo (`#saldo`, `#hud`, `#h-angka`, `#h-lokasi`, `.dlt`, `.lbl`, `.kata`) masuk ke selector snapshot `rakit.mjs` agar perubahan angka dan warna status ikut terekam.
10. Jika render sempat terhenti/restart, periksa integritas decode tiap PNG yang sudah tersimpan sebelum digabung dengan `ffmpeg` (`-frames` wajib pas `durasi × fps`, `SCENE_JUMPS` sesuai pergantian adegan).

# Resep kualitas video 3D vertikal

Patokan kualitas: `explore/video/mancing-tiga-tempat-v4-1080p60.mp4` (`1080x1920`, 83 detik, Blender EEVEE + HyperFrames/ffmpeg).

## 0. Baca dulu sebelum membuat

Urutan berkas yang wajib dibaca sebelum mulai:

1. `AGENTS.md`
2. `.agents/skills/buat-video/SKILL.md`
3. `.agents/skills/buat-video/pertanyaan.md`
4. `.agents/skills/buat-video/karakter/pemancing.md`
5. `.agents/skills/buat-video/naskah/catatan-tuning.md`
6. `.agents/skills/buat-video/render/mesin.md`
7. `naskah-final/README.md` dan isi `naskah-final/001-mancing-tiga-tempat/`
8. `projects/konten/mancing-tiga-tempat/blender/adegan.py`
9. `.agents/skills/buat-video/gaya/resep-realisme-3d.md` **(wajib: 16 teknik master realisme 3D & daftar larangan anti-plastik/anti-kotak polos)**
10. `.agents/skills/buat-video/qa-otomatis.md` **(wajib: gerbang `kit/blender/gerbang.mjs` lolos untuk setiap adegan sebelum render penuh)**
11. `.agents/skills/buat-video/gaya/gambar-mengajar.md` **(wajib: papan cerita, kamera, dan latar hidup)**

Ambil 20 gambar dari video patokan `explore/video/mancing-tiga-tempat-v4-1080p60.mp4`, lihat semuanya, lalu samakan kualitas cahaya, warna, komposisi, caption, dan labelnya.

## 1. Urutan kerja dan pertanyaan wajib

Urutan: **tanya -> naskah -> suara -> tanya bagian B -> gambar uji -> render -> periksa -> serahkan**.

Berhenti dan tunggu persetujuan pemilik setelah naskah, setelah suara, dan setelah gambar uji. Jawab dengan bahasa Indonesia sederhana dan singkat. Semua fakta dan harga harus ada sumbernya.

Aturan bertanya ke pemilik (rinciannya di [pertanyaan.md](pertanyaan.md)):
- Tanyakan dua kali: **bagian A** sebelum menulis naskah, **bagian B** setelah suara final diterima.
- Jangan menanyakan hal yang sudah disebut pemilik.
- Kirim semuanya dalam satu pesan, bernomor, dengan pilihan `A/B/C` dan saranmu di urutan pertama supaya pemilik cukup menjawab misalnya `"1A 2C 3B"`.
- Kalau pemilik menjawab `"terserah"`, pakai saranmu dan catat sebagai asumsi.
- Simpan semua jawaban di `projects/konten/<id>/brief.json`.
- Setelah dijawab, tulis ulang jawabannya dalam 3–5 baris supaya pemilik bisa mengoreksi.
- Jawaban bagian A harus masuk ke naskah; jawaban bagian B harus terlihat di gambar.
- Sebelum menyerahkan naskah dan gambar uji, cocokkan satu per satu dengan `brief.json`. Sebutkan kalau ada yang belum terpenuhi.

## 2. Karakter

- Pakai kelas `Tokoh` di `blender/makhluk.py`, jangan membuat dari nol. Tokoh lain cukup ganti warna: `Tokoh(kaus, celana, topi, kulit)`.
- Badan seperti boneka, bentuk bulat (tinggi 1,75 m). Tangan bola polos tanpa jari. Kaki tanpa jari dan selalu beralas kaki.
- **Tinggi karakter konsisten**: semua tokoh dewasa dalam satu adegan wajib memakai tinggi yang tidak terlalu berbeda (sekitar 1,65–1,75 m; selisih antar tokoh dewasa maksimal ~5–10 cm, kecuali anak-anak atau kebutuhan cerita). Untuk karakter sprite 2D dalam dunia 3D, samakan skala meter-per-piksel dan ukuran kepala antar tokoh agar tidak ada yang tampak seperti anak kecil.
- Sandal jepit putih-biru untuk awal cerita, sepatu merah bersol putih setelah tokoh "naik level". Ganti hanya saat pindah adegan.
- Wajah mengikuti isi kalimat: kaget, sedih, marah, senyum, atau tertawa (pakai `mulut`, `alis`, `kedip`).
- **Gaya karakter 2.5D berisi (standar baru v5):** pakai `TokohBerisi` di `kit/blender/gerak_badan.py` (sprite 2× HD anggota tubuh berisi, outline espresso hangat `#2A1F1A`, jala bantal cembung *single-sheet* `8×8` tanpa `SOLIDIFY`, *micro fabric bump*, dan `nyala=0.045` agar cahaya 3D memahat volume badan).
- Tokoh baru harus ditunjukkan dulu sebagai gambar dan disetujui pemilik.

## 3. Cara menentukan angle

Untuk tiap kalimat, cari satu kata yang harus terlihat. Itu bintang adegannya. Pilih angle menurut tujuannya (kode dalam kurung adalah contoh fungsi di `projects/konten/mancing-tiga-tempat/blender/adegan.py`):

| Tujuan | Angle | Contoh |
|---|---|---|
| Memperkenalkan tempat | Lebar, seluruh badan dan tempatnya terlihat | `a1`, `c1` |
| Kejutan atau lucu | Sedang, benda di satu sisi dan wajah di sisi lain | `a2`, `b2` |
| Alat atau umpan | Sangat dekat, latar buram | `b1`, `d5`, `d6` |
| Hewan atau benda yang dibanggakan | Dari samping, setinggi bendanya, badan penuh | `d2`, `d8` |
| Serangan | Dari samping dulu, lalu menyerang ke arah kamera | `c2`, `e4` |
| Melempar jauh atau ada halangan di depan | Dari belakang tokoh | `d3`, `d7` |
| Membandingkan dua benda | Tepat dari depan, tokoh di tengah | `d4` |
| Ukuran besar | Orang di samping bendanya | `e5` |
| Harga | Mulai dari label harga, lalu kamera mundur | `e6` |
| Penutup | Lebar, semua hasil terlihat, ada ruang untuk pertanyaan | `f1` |

Usahakan jaraknya berganti-ganti: lebar, dekat, sedang.
Angle ditemukan dengan mencoba dan melihat, bukan menebak. Buat 2–3 gambar kecil per adegan: awal, tepat di kata kunci, dan akhir. Geser kamera kalau wajah tertutup, benda terpotong, kaki hilang, atau label menabrak.
Untuk teknik **Drone/Crane Zoom-Out, OTS/Back-View, POV HP, Leading Lines, Formula Skala Massal 3-Lapis, dan Latar Belakang Hidup 5-Lapis**, baca [kamera/sinematografi.md](kamera/sinematografi.md).

## 4. Angka kamera (tinggi tokoh 1,75 m)

Angka pastinya ada di `adegan.py`:
- **Lebar**: lensa 34–36 mm, f/3–4, jarak 6–7 m, tinggi 1,6–1,9 m. Untuk benda tinggi, jarak 9,5 m.
- **Sedang**: 36 mm, f/2, jarak 3–5 m, tinggi 1,2–1,45 m, mengarah ke dada atau wajah.
- **Sangat dekat**: 55 mm, f/1,4.
- **Dari belakang**: 31–33 mm.
- **Bawah air**: 36–38 mm, setinggi ikannya, dari 3,2 m maju sampai 1,6 m saat menyerang.
- Kamera selalu bergerak pelan: maju 5–15% dari jaraknya selama satu adegan.
- Saat ada sambaran, beri guncangan 0,02 m yang cepat hilang.
- Layar dihitung `720x1280`: label di `y` 142–340 (di atas itu tertutup bilah pencarian TikTok/Reels), caption di `y` 905–1030, wajah dan benda utama di antaranya.

## 5. Gerak

- Satu adegan satu kejadian, 1–7 detik, rata-rata 3,6 detik.
- Kejadian utama tepat di kata kuncinya. Ambil detiknya dari `waktu-kata.json`, jangan dikira-kira.
- Pindah ke adegan baru 0–0,7 detik sebelum kata kuncinya.
- Pola gerakan: ancang-ancang 0,2 detik, gerakan cepat 0,2–0,3 detik, lalu akibatnya (air muncrat, ikan lain kabur, kamera bergoyang).
- Selalu ada gerakan kecil: riak air, gelembung, kedip mata 0,12 detik, serta **angin lembut pada pepohonan, semak, sulur, rumput foreground, bendera, dan bayangan *dappled* daun** lewat `SistemAngin` di `kit/blender/alam.py`.
- Kalau naskah menyebut sifat, perlihatkan sifat itu sedang terjadi. Contoh: "ikan pemburu" harus terlihat memangsa.
- Semua gerakan dihitung dari waktu `t` saja, supaya render bisa dilanjutkan kalau terhenti.
- Untuk karakter **Hybrid 2D-in-3D / 2.5D berisi** ([gaya/hybrid-2d-3d.md](gaya/hybrid-2d-3d.md)), pisahkan lengan/tangan/kepala sebagai objek anak ber-pivot di sendi (`bahu`/`siku`/`leher`) dan putar halus tiap frame dengan kurva *easing* — jangan menukar PNG badan utuh untuk mengayunkan tangan (*frame swap* 1 frame hanya untuk kedip mata atau ganti ekspresi). Gunakan helper `kit/blender/gerak_badan.py` (`napas_berisi`, `ekspresi_bicara`, `siklus_jalan_berisi`, `siklus_lari_samping`, `reaksi_berisi`, `tanam_kaki=True`) agar torso ikut bernapas, miring, *squash-and-stretch*, bahu terangkat, dan kepala memiliki *follow-through lag*.

## 6. Cahaya, warna, dan peningkatan shader

- **EEVEE**, warna default siang/pagi **Opsi 2 — Pagi Segar High-Key (`Khronos PBR Neutral`, `look="None"`, nol kabut/mist)** — plaza terbuka `exposure=0.08`, rimba Amazon `0.20`, aerial `0.12`. **Wajib panggil `alam.terapkan_view(bpy.context.scene)` tepat setelah `dasar.siapkan(...)`** karena `dasar.siapkan(...)` selalu mereset `view_transform` ke `AgX`. (`AgX - Punchy` + kabut volumetrik khusus `mendung`/`malam`/`fajar`.) 12–20 sampel, `1080x1920`, bawaan **30 fps** (atau 60 fps kalau dipilih pemilik di `brief.json`; butuh waktu render sekitar dua kali lipat).
- **Wajib ikuti [gaya/resep-realisme-3d.md](gaya/resep-realisme-3d.md):** `kasar_var >= 0.14`, `ao >= 0.45`, langit fisik `MULTIPLE_SCATTERING`, `LightProbe (PLANE)` untuk air/genangan, *translucent backlit* pada daun tanpa garis hitam kartun, gedung berdetail jendela/lis/atap, `VolumeScatter` + Mist Pass, DOF 3-bidang (`f/2.0–2.6`), dan `ColorBalance` hangat–dingin di Compositor.
- **Siang / pagi cerah (bawaan anti-kekuningan):** gunakan `pasang_cahaya_natural()` di `kit/blender/alam.py` (matahari `#FFF9F0` 5500K netral, *ambient fill* biru sejuk `#CBE4FF`/`#D4ECFF`, bayangan biru-slate terangkat, *sun bloom* lembut, kabut biru-putih tipis — warna putih wajib tetap putih bersih). Warna amber hangat hanya untuk adegan `fajar`/`senja`.
- **Bawah air**: `kabut_air`, berkas sinar, dan gelembung. Jangan pakai kabut di World karena gambarnya jadi gelap.
- **Atur cahaya dulu sebelum merinci objek** — menghemat banyak putaran revisi.
- Warna tokoh harus kontras dengan latarnya.
- **Variasi suasana hangat–dingin** (opsional bila cocok dengan cerita): kontras cahaya praktis hangat (lampu warung/jendela/api `#FFB85C`) melawan langit senja/malam biru-ungu dingin.

### Resep kata kunci grafis eksplisit (jangan tulis samar seperti "sinematik")

Saat merancang adegan di **Blender** maupun **Three.js**, tulis efek yang diinginkan secara eksplisit per lapis. Cek statusnya terhadap `projects/konten/mancing-tiga-tempat/blender/dasar.py`:

| Efek / Kata kunci | Status di `dasar.py` | Manfaat visual & catatan |
|---|---|---|
| **Procedural noise** | Sudah ada (`ShaderNodeTexNoise`) | Memecah permukaan warna datar |
| **Bump / normal mapping** | Sudah ada (`ShaderNodeBump`, `Voronoi` sisik) | Batu, kayu, tanah, dan sisik terasa bertekstur |
| **Instance scattering** | Sudah ada (`sebar` Geometry Nodes) | Rumput/daun/lumut padat tanpa bikin scene berat |
| **Depth of field (DOF)** | Sudah ada (`Kamera` f-stop) | Memisahkan benda utama dari latar belakang |
| **Volumetric fog / god rays** | Sebagian (`kabut_air` kotak + `berkas_sinar`) | Tambah uap/kabut ketinggian/partikel halus bila perlu |
| **Ambient Occlusion (AO)** | Teruji di skrip uji `uji-colab-t4.py` | `ShaderNodeAmbientOcclusion` dicampur ke `Base Color` supaya sudut, celah, dan kaki tampak menapak |
| **Roughness variation** | Teruji di skrip uji `uji-colab-t4.py` | Alirkan `Noise → MapRange → Roughness` (contoh kering `0,85`, basah `0,2`, genangan `~0`) agar tidak seperti plastik rata |
| **Water refraction / reflection** | Sebagian (`use_raytracing` aktif) | Air `IOR 1.33`, `Transmission=1` + buih tepi atau pantulan genangan untuk adegan pinggir air/hujan |
| **Clear coat** | Tersedia lewat `**k` di `bahan()` | Standarkan untuk ikan basah, kayu perahu basah, dan logam/plastik mengilap |
| **Compositor Glare / Bloom** | Teruji di Blender 5.2.6 LTS | Pakai `sc.compositing_node_group = ng` (`CompositorNodeTree`) + `CompositorNodeGlare` lewat socket input (`Type="Fog Glow"`, `Quality="Medium"`, `Threshold=1.0`, `Strength=0.85`, `Size=0.65`) — API lama `sc.node_tree` & `gl.glare_type` tidak dipakai lagi |

### Kapan pilih Blender vs Three.js + pilihan gaya cepat

- **Blender**: alam, air, bawah air, dan diorama 3D kaya dengan cahaya & bayangan halus (kualitas tertinggi, ~42–60 menit untuk 60–83 detik di RTX 2060 SUPER 30 fps).
- **Three.js + HyperFrames**: adegan kota/malam hujan, warung, jalanan, atau infografis ringan. Kualitasnya bisa tetap kuat jika dilapisi *bump, roughness map, AO, soft shadows, planar reflection, emissive bloom, dan ACES*, dengan render jauh lebih cepat (hitungan menit).
- **Alternatif gaya cepat untuk seri pendek / eksperimen**: diorama karton (*cardboard diorama*), potongan kertas (*paper cutout*), *whiteboard explainer*, *pixel sprite 3D*, *low poly neon 3D*, *minimal counter*, atau *woodcut print*.
- **Gaya Hybrid 2D-in-3D (Blender EEVEE)**: karakter sprite 2D bergaris tepi tebal (stick-limb / chibi dewasa bertinggi seragam) hidup di dalam dunia 3D PBR kaya cahaya, bayangan, pantulan basah, dan properti mikro — akting halus lewat kedip/angguk/pose tanpa lip-sync.
- **Pelengkap pemodelan & fisika objek 3D nyata**: (1) selalu lihat **foto referensi dunia nyata** (siluet & proporsi asli) sebelum memodelkan objek kompleks seperti kendaraan, alat rumah tangga, gerobak, atau bangunan agar bentuknya tidak kotak kaku; (2) **wajib riset 2–4 foto referensi Google Images** (lewat `/browser`) untuk setiap objek, makhluk, atau tanaman khas yang disebut naskah (mis. kapsul waktu, semut peluru, daun pisang hutan, kapibara, laba-laba pengembara) dan pilih foto acuan yang paling jelas sebelum memodelkan 3D atau menggambar sprite, agar siluet, warna, dan proporsi tidak meleset; (3) **pisahkan mesh & titik pivot** tiap bagian yang bergerak (setang, roda, baling-baling, pintu, sendi) sebagai objek anak terpisah — jangan gabung jadi satu mesh statis — supaya benda bisa bergerak mengikuti hukum fisika nyata.
- **Opsi anotasi layar (untuk adegan edukasi/breakdown)**: garis penunjuk tipis (*leader line*) bertitik langsung ke bagian objek yang sedang dibahas, atau lingkaran sorot merah tipis di sekitar detail kecil.
- **Render cloud di Google Colab (teruji 26 Des 2026, Blender 5.2.6 LTS EEVEE `1080×1920`, `20 sampel`, `75 frame` / `2,5 detik`):**
  - **RTX 2060 SUPER lokal:** `58,62 detik` (`0,78 dtk/frame`).
  - **Colab Pro Tesla T4:** `260,01 detik` (`3,47 dtk/frame`, sekitar **4,4× lebih lambat** dari RTX 2060 SUPER, biaya ~`1,32 CU/jam` / ~`0,095 CU` untuk 75 frame). Kualitas visual identik.
  - **Penting di Colab Linux headless:** default `xvfb-run` dan `EGL_PLATFORM=surfaceless` diam-diam jatuh ke CPU `llvmpipe` karena `/usr/share/glvnd/egl_vendor.d/` tidak memiliki `10_nvidia.json`. Buat ICD JSON menunjuk `/usr/lib64-nvidia/libEGL_nvidia.so.0` lalu jalankan dengan `__EGL_VENDOR_LIBRARY_FILENAMES=/tmp/10_nvidia.json EGL_PLATFORM=surfaceless` agar EEVEE benar-benar memakai hardware NVIDIA OpenGL 4.6.
  - **Cocok dipakai sebagai:** worker kedua paralel untuk merender proyek/adegan terpisah sambil PC lokal tetap bekerja (bukan pengganti RTX 2060 SUPER). GPU `L4` / `A100` / `G4` belum diukur.
- **Render paralel di Gemini Web `Task` (teruji 27 Des 2026):** satu sesi `Task` sanggup merender **60 detik penuh** (`1.800 frame`, `1080×1920`, `30 fps`, Three.js WebGL di SwiftShader CPU) dalam `~47,4 menit` (`1,501 dtk/frame`, `0` error JS) bila dipecah `6 × 10 detik`, memakai `tl.seek(t, false)`, dan dibundel offline `file://`. Cocok dijalankan **bersamaan** dengan PC lokal (PC merender Blender 3D, Gemini `Task` merender Three.js/Motion 2D). Rincian teknis dan contoh prompt ada di [render/mesin.md](render/mesin.md).

## 7. Caption, label, HUD, dan suara

- Caption 1–3 kata, huruf **Fredoka** 58 px, putih bergaris tepi gelap, kata penting kuning `#FFD23F`, muncul 0,12 detik.
- Label muncul tepat saat katanya diucapkan, sedikit miring. Angka penting dibuat besar.
- **Batas lebar & posisi label di layar `720×1280`:** `.lbl.besar` maksimal **`48 px`** (teks `<= 20` karakter) dan `.lbl` normal `40 px` (`<= 24` karakter) supaya tidak pernah terpotong tepi layar. Saat ada jam/papan 3D di sepertiga atas layar dan tidak ada `.dlt`, naikkan `top` label ke **`138 px`**.
- **Zona aman Header TikTok & IG Reels (WAJIB, hasil ukur screenshot HP asli):**
  - **Area mati atas (`0–140 px` pada kanvas `720×1280`, atau `0–210 px` pada `1080×1920`, `~11%` tinggi layar, sekitar `~1,8–2,0 cm` dari tepi atas layar HP):** tertutup status bar & kotak pencarian (*search bar*) TikTok/IG Reels. **DILARANG** menaruh HUD, label, atau tulisan penting di area ini!
  - **HUD / papan penghitung hidup (mis. `#hud` / `#saldo`):** wajib mulai di **`top: 142px`** (`720×1280`, bukan `56px`!), gaya ramping (`padding: 8px 20px 9px`), dukung kelas status `.alert` merah dan `.hijau` sukses.
  - **Watermark samar saluran (`#wm`, contoh `@ztxalfa`):** letakkan di **`top: 202px`**, putih transparan `rgba(255, 255, 255, 0.36)`, `Nunito 700 18px`, `letter-spacing: 0.14em`, bayangan tipis halus.
  - **HUD bersifat opsional:** bila pemilik meminta tanpa `#hud` (contoh `survival-amazon-24jam` v5), naikkan `#wm` ke **`top: 146px`** dan `.dlt`/`.lbl` atas ke **`top: 176px`** (tetap aman di bawah area mati `0–140 px`).
  - **Delta `.dlt` & label `.lbl` atas:** mulai di **`top: 228px`** (rapi di bawah `#hud` dan watermark).
  - **Sisi kanan (`right: 0–105px`, `y = 520–1080px`):** area ikon Like/Komen/Share TikTok — hindari teks penting terlalu mepet kanan.
  - **Caption vs papan 3D bawah:** bila ada papan 3D besar di sepertiga bawah (mis. `f2`), naikkan `.kata` khusus rentang detik itu ke `top: 805px` agar tidak bertabrakan.
  - Pastikan semua selector HUD (`#hud`, `#h-angka`, `#h-lokasi`, `.dlt`, `.lbl`, `.kata`) ikut tercantum di fungsi snapshot `rakit.mjs`.
- Suara akhir `-14` sampai `-15 LUFS` dan tidak pecah.
- Daftar suara standar pemilik untuk sisi lokal maupun Gemini Web (Google TTS: `Puck` kasual-informatif, `Orus`, `Charon`) dan cara mendapatkannya ada di [suara/google-tts.md](suara/google-tts.md).
- Efek suara standar baru: ikuti **[suara/desain-sfx.md](suara/desain-sfx.md)** memakai rekaman **CC0 nyata** lewat `kit/audio/cari_sfx.py` (`Robj1925/free-sfx-library`, 7.863 file) dan mixer 4-lapis stereo + *VO sidechain ducking* di `kit/audio/mixer_sfx.py`. Tanpa musik berhak cipta.

## 8. Cara teknis

> **3D Real Setup 1 tidak memakai langkah 1–7 di bawah.** Cukup `node kit/studio.mjs new-setup1 <id> "<judul>" naskah-final/<folder>`; caption, jadwal, dan papan ceritanya langsung terisi. Lihat [PROTOKOL-SETUP-1.md](PROTOKOL-SETUP-1.md#membuat-proyek-baru).

1. `node kit/studio.mjs new konten <id> "<judul>"`
2. Salin kerangka dari proyek acuan yang sesuai gaya naskah:
   - **3D penuh alam/bawah air:** `projects/konten/mancing-tiga-tempat/`
   - **Hybrid 2D-in-3D (kota/simulasi/drama/properti lokal):** `projects/konten/habiskan-23-triliun/`
   Salin `blender/`, `buat.mjs`, `rakit.mjs`, `efek.py`, `index.html`, `styles.css`, `app.js`, `.gitignore`, `assets/fonts/`. Jangan ubah aslinya.
3. Simpan naskah dan suara final ke `naskah-final/<nomor>-<id>/` sesuai README-nya. Salin `suara-final.mp3` menjadi `assets/voiceover.mp3` di proyek.
4. Buat data waktu kata:
   ```powershell
   uv run scripts/waktu-kata.py naskah-final/<folder>/suara-final.mp3 naskah-final/<folder>/naskah.md naskah-final/<folder>/waktu-kata.json
   node scripts/data-naskah.mjs naskah-final/<folder>
   ```
5. Buat `kata.js`:
   ```powershell
   node -e "const j=JSON.parse(require('fs').readFileSync('naskah-final/<folder>/waktu-kata.json'));require('fs').writeFileSync('projects/konten/<id>/kata.js','window.KATA = '+JSON.stringify(j.kata.map(x=>({k:x.kata,a:x.mulai,z:x.selesai})))+';')"
   ```
6. Isi `jadwal.json`: `fps` (30 atau sesuai pilihan pemilik), `durasi`, dan daftar `adegan` berisi `id`, `mulai`, `frame`. Jumlah semua `frame` = `durasi x fps`. Di `blender/adegan.py`, kembalikan durasi tiap adegan sebagai **`frame / fps`** tepat (mis. `167 / 30`).
7. Ganti durasi lama di `rakit.mjs`, `efek.py`, `index.html`, dan `app.js`. Ganti semua waktu label di `app.js` dan waktu bunyi di `efek.py`.
8. Tulis tiap adegan sebagai fungsi di `blender/adegan.py`, lalu daftarkan di `ADEGAN`.
9. Gambar uji:
   ```powershell
   tools/blender/blender.exe -b --factory-startup --python-exit-code 1 -P projects/konten/<id>/blender/adegan.py -- <adegan> diam <hasil.png> 270 480 8 0.3,1.2,2.5
   ```
10. Setelah gambar uji disetujui: `node projects/konten/<id>/buat.mjs`. Jalankan di latar belakang. Kalau terhenti, jalankan lagi; yang sudah jadi tidak diulang.
11. Kalau satu adegan 3D salah, hapus `assets/video/<adegan>.mp4`, lalu jalankan `buat.mjs` lagi.
12. Kalau hanya **overlay, saldo, label, caption, atau efek suara** yang perlu diperbaiki, **jangan render ulang Blender** — cukup ubah `app.js`/`styles.css`/`efek.py` lalu jalankan `node projects/konten/<id>/rakit.mjs` (`~4 menit`, otomatis membuat versi baru tanpa menimpa render lama).

## 9. Pemeriksaan gambar (wajib, jangan dilewati)

Jangan bilang "lolos" kalau belum benar-benar melihat gambarnya.

### Tahap A — Sebelum render penuh

- Buat gambar kecil tiap adegan: awal, tepat di kata kunci, dan akhir.
- Untuk video panjang (`15–30` adegan), render 2 waktu kunci per adegan (`270×480`, `8 spp`, berurutan dalam **1 proses Blender**), gabungkan menjadi lembar kontak (*contact sheet*) memakai `ffmpeg xstack`, dan tambahkan 2 frame uji `1080×1920` pada adegan paling padat sebelum memulai render penuh.
- Untuk gerakan cepat (melempar, menyambar, mengangkat), buat 6–8 gambar berurutan di sekitar kejadiannya, karena benda sering menembus di tengah gerakan.
- Buat juga satu gambar saat mata tokoh berkedip.
- Untuk bagian yang rawan, render ukuran `1080x1920` lalu potong dan lihat dari dekat: wajah, tangan, kaki, dan sambungan antarbenda.
  ```powershell
  ffmpeg -i gambar.png -vf "crop=420:420:X:Y" potongan.png
  ```

### Daftar periksa 10 poin untuk tiap gambar

1. **Lengkap?** Tangan, kaki, alas kaki, mata, dan mulut semuanya terlihat. Kaki tidak tampak buntung.
2. **Menembus?** Kaki ke lantai, pancing ke badan atau caping, tali ke badan, ikan ke perahu, tangan ke benda.
3. **Melayang?** Kaki menapak, tangan benar-benar memegang, tali tersambung dari ujung pancing sampai kail.
4. **Wajah** terlihat saat kata kuncinya diucapkan, tidak tertutup benda.
5. **Benda utama** utuh, tidak terpotong tepi layar.
6. **Label dan caption** tidak menutupi wajah atau benda utama, dan tidak saling menumpuk. **Potret semua label sekaligus sebelum merakit:** `node rakit.mjs uji <detik tengah tiap label, dipisah koma>`, sekitar 27 detik untuk 66 gambar. Kalau wajahnya di sepertiga atas layar, turunkan label ke `y` 720 atau di bawah caption (1050), atau geser ke samping. Tiga label video gunung dan satu di pembuka video salju baru ketahuan menutupi wajah setelah videonya jadi.
7. **Wajahnya cocok** dengan kalimatnya. Tertawa tidak terlihat seperti kaget.
8. **Bentuknya langsung dikenali** orang awam. Kalau perlu dijelaskan, bentuknya salah.
9. **Pakaian dan alas kaki** sesuai urutan cerita.
10. **Gambarnya cukup terang**, terutama di bawah air.

Kalau ada satu saja yang gagal: perbaiki kodenya, buat gambar kecil adegan itu lagi, lihat lagi. Render penuh hanya kalau semuanya lolos.

### Tahap B — Setelah video jadi

- Lihat minimal dua gambar tiap adegan dari video akhirnya.
- Cari kedipan atau lompatan gambar. Detik yang muncul harus sama dengan detik pergantian adegan:
  ```powershell
  ffmpeg -i assets/video/gambar.mp4 -vf "scale=180:320,select='gt(scene,0.12)',showinfo" -an -f null -
  ```
- Cek ukuran, durasi, dan volume suara di `renders/log.txt`.
- Laporkan ke pemilik: apa yang sudah dilihat, apa yang belum.

### Cacat yang pernah terjadi, jangan terulang

- Sandal menutupi wajah, dan kantong plastik keluar layar: geser kamera.
- Jari tangan aneh: pakai bola polos.
- Kaki kecil sewarna kulit tampak buntung: pakai sandal atau sepatu.
- Titik putih mata tertinggal saat berkedip: ikut dihilangkan.
- Senar antara pemberat dan kail tidak ada: tambahkan.
- Mulut gabus seperti corong: ganti dengan rahang yang membuka.
- Mulut tertawa tampak seperti kaget: tampilkan gigi.
- Ikan terpotong karena kamera terlalu dekat: mundurkan kamera.
- Angka jarak saling menumpuk: jauhkan satu sama lain.
- Bawah air gelap: pakai kabut kotak, bukan kabut World.
- Klip disambung dari PNG lama lalu berkedip tipis: render ulang satu adegan penuh.
- Batang pancing terlihat menembus caping dari belakang (terlihat pada sampel `d3` v4): cek sudut dari belakang dengan 6–8 frame berurutan.
- Label papan paling kanan terpotong tepi layar (terlihat pada sampel `f1` v4 di `SANDAL Rp0`): beri margin aman atau mundurkan kamera.
- Adegan 3D Three.js membeku di Beat 01 saat dirender headless/Gemini Web `Task` karena memanggil `tl.seek(t, true)` (argumen kedua `suppressEvents=true` mematikan `onUpdate`/`drawFrame`): wajib pakai `tl.seek(t, false)`.
- Teks `.clip.beat` saling menumpuk atau font/skrip gagal dimuat saat render HTML mandiri di luar runner HyperFrames (seperti VM Gemini Web `Task` yang memblokir `127.0.0.1`): bundel semua aset sebagai data URI / Blob URL untuk `file://` dan atur visibilitas `.clip.beat` manual per frame.
- Tinggi antar tokoh dewasa jomplang dalam satu adegan (mis. tokoh utama 1,19 m di depan kakek 1,73 m): samakan skala meter-per-piksel dan tinggi dewasa (~1,65–1,75 m).
- Bagian bergerak pada objek 3D (setang motor, roda, baling-baling) menempel jadi satu mesh sehingga tidak bisa bergerak sesuai fisika nyata: pisahkan jadi objek anak dengan pivot masing-masing.
- Tangan karakter 2D-in-3D melompat patah saat mengangkat/menurunkan barang karena menukar 2 PNG badan utuh: pisahkan sprite lengan ber-pivot di bahu lalu putar halus tiap frame dengan kurva *easing*.
- Tokoh berlari menjauh tetapi masih menghadap kamera depan (*moonwalking*): wajib sediakan & pakai sudut **`belakang`** atau **`samping`** (*turnaround* 3 sudut).
- Naskah menyebut ratusan/ribuan/jutaan/triliunan tetapi gambar hanya menampilkan 2–3 orang atau 3 tumpukan kecil: wajib pakai *crane zoom-out* + **instancing skala massal 3-lapis** sampai cakrawala/dinding.
- Latar belakang kosong/polos (dinding krem polos atau jalan datar tanpa bangunan/properti): wajib isi 4–5 lapis kedalaman (foreground, prop lokal, tetangga/keramaian, latar jauh).
- Jumlah frame klip kurang 1 dari `jadwal.json` akibat *banker's rounding* Python (`round(5.55 * 30)`): wajib kembalikan **`N / 30`** tepat dari setiap fungsi adegan di `adegan.py`.
- Error `ValueError` pada fungsi `hx()`: kode warna hex wajib **6 digit** (`"#222222"`, jangan `"#222"`).
- `prop.hide_render` diabaikan sehingga prop muncul lebih awal atau tidak berganti: wajib set `prop_r.hide_render` / `prop_l.hide_render` **setelah** `Tokoh2D.atur(...)`.
- Teks pada prop tangan (mis. `20K`) terbalik cermin saat memakai `balik_x=True`, atau tertutup titik telapak tangan: sembunyikan prop bertulisan saat `balik_x=True` dan pasang prop di offset kedalaman `y = -0,016 m`.
- Kaki tokoh menembus bangku depan atau tubuh penjual tenggelam di balik meja gerobak (hanya wajah mengintip): beri jarak `y` bersih di depan bangku dan naikkan `z` tokoh di belakang gerobak (`+0,40–0,45 m`).
- Tiang listrik di `x=0` tampak tumbuh dari belakang kepala tokoh, atau jeruji penjara memotong tulisan papan/jam: geser tiang ke sisi kiri/kanan, dan jauhkan/hapus jeruji tengah atau naikkan jam di atas jeruji.
- Dinding stadion terlalu tebal (berbentuk donat raksasa) menutupi langit & banner: pakai *torus* ramping bertingkat + pilar vertikal dan mundurkan kamera.
- Close-up wajah tokoh 2D buram karena bukaan `f/1.8`: gunakan `f/3.4–3.6` agar wajah tajam dan properti di samping tidak terpotong tepi layar.
- Lampu bohlam terlalu dekat wajah ditambah bloom tinggi membuat wajah *overexposed*: turunkan `bloom <= 0,42` dan daya/jarak lampu praktis seimbang.
- Label overlay `.lbl.besar` `62 px` terpotong tepi layar pada teks panjang atau menutupi jam 3D di atas: batasi `.lbl.besar` ke `48 px` (`<= 20` karakter) dan naikkan `top` ke `138 px` bila tidak ada `.dlt`.
- **Lantai panggung/plaza berkedip hitam (*Z-fighting*)** akibat dua bidang datar berujung di `z` sama (mis. `RUMPUT` & `PLAZA` di `-0.55`, `SKIRT` & `DECK` di `0.00`, terlihat di `0:00–0:18` dan `2:37` `survival-amazon-24jam` v2): wajib beri jarak bersih **`>= 0,02 m` (2 cm)** di setiap pasangan bidang sejajar ([mekanik-animasi.md](gaya/mekanik-animasi.md)).
- **Ikan/piranha atau hewan berenang mundur** karena keliru tanda `rot_z` (mesh menghadap `-Y` diputar `-90°` malah menghadap `-X` saat bergerak ke `+X`): wajib verifikasi rumus $\vec{f}(\theta)=(\sin\theta,-\cos\theta,0)$ sehingga $\vec{f}\cdot\vec{v} > 0$ dan cek lewat strip 4 frame.
- **Prop langsung jadi (*miss animasi* / prop sulapan)** tanpa memperlihatkan proses fisika (memegang corong jadi tanpa melipat daun, menggoyang kayu tanpa pohon yang disandar, wajah langsung kotor tanpa menyendok & mengoles lumpur, selimut daun tidak membungkus badan, nyamuk melayang tanpa menusuk kain→kulit, kapibara sudah terlihat sebelum semak bergoyang): wajib pecah jadi 3–4 fase fisik sebab-akibat ([mekanik-animasi.md](gaya/mekanik-animasi.md)).
- **Penonton statis / sudah kaget sebelum kejadian** (tidak ada perubahan ekspresi atau reaksi tepat di detik kilat/kejutan): pakai dua set kerumunan (`cheer` → `kaget`) atau rig dinamis yang berganti tepat pada detik kejadian, plus baris *foreground crowd-POV*.
- **Papan teks 3D bertabrakan dengan `#hud` atas** (terlihat di `113s` `survival-amazon-24jam` v2 pada `BELALAI ± 4 MM!`): jangan taruh papan 3D di zona `top < 190 px` (`720×1280`) dan jangan menumpuk `.lbl` overlay di atas teks papan 3D yang sudah terbaca.
- **Akar banir pohon berupa kapsul miring terpisah seperti kaki roket/tripod** (menghalangi tokoh & tampak tidak alami): wajib pakai **loft `bmesh` cekung menyatu (*concave flared buttress*)** yang tertanam `-0.06 m` ke tanah dengan akar rambat rendah di sela siripnya.
- **Daun lipat 2 bidang datar seperti buku** (tidak tampak seperti corong 3D berongga): wajib pakai **grid `bmesh` parametrik yang menggulung halus** menjadi corong kerucut bermulut bundar dengan kerucut air naik di tengahnya.
- **Tokoh tidur berdiri tegak di balik bola-bola daun seperti ulat**: wajib rebah **telentang horizontal (`rot_y ≈ -84°`, bayangan berdiri disembunyikan)** di atas bantal daun, lalu bungkus dengan **7 lembar daun pisang lengkung `bmesh`** membentuk kepompong tidur.
- **Belalai nyamuk tertutup dinding depan blok *cutaway***: wajib pakai ***L-shaped cutaway*** (platform utuh di kiri untuk kaki nyamuk, irisan vertikal terbuka tepat di belakang bidang belalai di kanan) agar jarum terlihat utuh menembus kain biru → kulit → dermis dengan riak merah menghadap kamera.
- **Lengan kanan `Tokoh2D` mengayun keluar bingkai saat menyentuh dada/wajah atau menekan tombol**: ikuti aturan tanda `+Y` pada `mekanik-animasi.md` Aturan 7 (`bahu_r < 0, siku_r < 0` ke dalam dada; `+135°..+158°` + siku `+45°..+98°` ke wajah).
- **Kaki melayang/tenggelam 1–4 cm di plaza, dalam kapsul, atau alas ranting gubuk**: wajib kunci tepat `z = z_top_permukaan` (plaza `-0.55`, kapsul `0.362`, alas ranting `0.216 * skala`).
- **Standar wajib ulang frame demi frame (*zero-tolerance*)**: bila satu frame saja cacat (terbalik, kaki melayang/tenggelam, pohon aneh, atau proses tak terbaca), wajib perbaiki dan pra-uji ulang sebelum render penuh.
- **HUD terlalu tinggi (`top: 56px`) sehingga tertutup search bar TikTok (~`1,8–2,0 cm` atas HP)**: wajib turunkan `#hud`/`#saldo` ke **`top: 142px`** (`720×1280` / `213px` di `1080×1920`), watermark samar `@ztxalfa` di **`top: 202px`**, serta `.dlt`/`.lbl` atas di **`top: 228px`**.
- **Hook `0–5 detik` memakai 1 kamera statis monoton**: wajib pecah menjadi minimal **2–3 shot dinamis** (Dutch-tilt push-in → low-angle hero sweep → crowd-POV swoop) dengan cut setiap `1,5–2,2 detik`.
- **Kamera bergoyang tanpa alasan pada shot umum / baca layar**: bawaan semua shot harus **stabil (`getar=None`)** lewat `kit/blender/kamera.py`. Getaran hanya boleh dipakai untuk 4 momen bermotivasi (`impact`, `panic`, `dizzy`, `rumble`).
- **Sudut papan hologram / prop *foreground* mengintip saat *tight close-up*** (terlihat pada `0:12` uji kamera Babak 1 v1): sembunyikan/skalakan ke 0 papan hologram sebelum memotong ke *close-up* dalam ruangan atau wajah.
- **SFX *sine-wave* tipis terkubur di bawah narator (tanpa *ducking*)**: wajib pakai rekaman CC0 nyata lewat `kit/audio/cari_sfx.py` + arsitektur 4-lapis stereo dan *VO sidechain ducking* lewat `kit/audio/mixer_sfx.py` ([suara/desain-sfx.md](suara/desain-sfx.md)).
- **Siang/pagi tampak kekuningan-sepia**: akibat matahari `#FFD888`, `Gain` biru diturunkan (`0.92`), dan kabut peach/olive — wajib pakai `pasang_cahaya_natural()` di `kit/blender/alam.py` agar terang, segar, dan putih tetap putih.
- **Pepohonan, semak, bendera, dan bayangan daun luar ruangan membeku kaku**: wajib pisahkan pivot tajuk dari batang dan gerakkan lewat `SistemAngin` (`kit/blender/alam.py`) agar daun dan bayangan *dappled* ikut beriak lembut.
- **`dasar.siapkan(...)` diam-diam menimpa `Khronos PBR Neutral` kembali ke `AgX` (`exposure=0.22`)**: wajib panggil `alam.terapkan_view(bpy.context.scene)` tepat sesudah `dasar.siapkan(...)`.
- **Exposure rimba (`0.20`) dipakai di plaza terbuka membuat jas lab putih & panggung *blowout***: kalibrasi plaza `siang_cerah` (`exp=0.08`, `sun=6.2`, jas lab `#E5ECF2` lembut).
- **Sepatu lari samping menunjuk ke belakang (*moonwalking*) / badan tipis seperti kertas kaku**: pakai sprite 2× HD `hero_hd_kaki_samping_kanan.png` (sepatu menunjuk `+X` sesuai arah lari) + `TokohBerisi` (`kit/blender/gerak_badan.py`, anggota berisi + `tanam_kaki=True`).
- **Tanah hutan bercorak cermin (*MIRROR* seam) & daun berbentuk poligon segitiga besar**: wajib pakai tekstur `1024px` *seamless* periodik (`extension="REPEAT"`) dari `kit/blender/buat_tekstur_botani.py` dan *sprig* lengkung `paket_botani_opsi2()`.

## 10. Larangan

- Repo ini publik: jangan menyimpan transkrip orang lain, data pribadi, atau API key. Jangan membuka `opencode.json` dan `.env`.
- Jangan commit, push, mengunggah, atau menimpa video lama tanpa diminta.
- Jangan menjalankan dua Blender sekaligus. RAM komputer ini 12 GB dan pernah bluescreen saat berat.

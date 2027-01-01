# kit — komponen daur ulang

## Mau mengubah apa?

Setiap hal punya **satu tempat**. Ubah di situ, dan semua proyek baru dari `new-setup1` langsung ikut. Video yang sudah jadi punya salinannya sendiri, jadi tidak berubah.

| Mau mengubah | Ubah di | Lihat hasilnya |
|---|---|---|
| Tokoh, tempat, benda, efek | `blender/*.py` | `node kit/studio.mjs uji`, `blender/lihat_pustaka.py`, `blender/lihat_gerak.py` |
| Cahaya dan langit | `blender/cahaya.py` | `lihat_pustaka.py -- cahaya_senja ...` |
| Aturan pemeriksaan gambar | `blender/periksa_frame.py` | `blender/gerbang.mjs periksa` |
| Cara merender, memotret label, merakit, warna video | `setup1/*.mjs` | `node rakit.mjs uji 5.9` |
| Bentuk caption, label, watermark | `setup1/caption.css`, `setup1/caption.js` | `node rakit.mjs uji 5.9` |
| Bunyi | `audio/bank_bunyi.py` | `uv run suara.py` di proyek |
| Isi awal proyek baru | `template-setup1/` | `node kit/studio.mjs new-setup1 ...` |
| Halaman belajar | `pelajari.mjs` | `node kit/studio.mjs pelajari <id>` |
| Langkah kerja agen | `.agents/skills/buat-video/PROTOKOL-SETUP-1.md` | – |

Sesudah mengubah apa pun, jalankan satu perintah ini. Ia memeriksa kode kit, tautan semua panduan, pustaka, bahan belajar, dan semua proyek dalam beberapa detik:

```powershell
node kit/studio.mjs check
```

`MASALAH` harus dibetulkan, `catatan` boleh ditunda dan menyebutkan perintah perbaikannya.

Kalau yang diubah `blender/*.py`, jalankan juga uji tampilan. Ia merender 15 gambar kecil (sekitar 1 menit) dan membandingkannya dengan `acuan/`, jadi tokoh atau cahaya yang berubah tanpa sengaja langsung ketahuan:

```powershell
node kit/studio.mjs uji
```

Kalau perubahannya memang disengaja dan sudah dilihat: `node kit/studio.mjs uji simpan <nama>`.

Aturannya:

- **Jangan menyalin dari kit ke proyek.** Kalau satu video butuh yang berbeda, salin berkas itu saja ke folder proyeknya lalu ubah impornya.
- **Tambah pilihan, jangan mengubah bawaan.** Fungsi yang sudah dipakai video lama diberi parameter baru dengan bawaan yang sama seperti sebelumnya.
- **Jangan menyentuh `blender/*.py` selagi ada Blender berjalan.**

## Isinya

| Folder / file | Isi |
|---|---|
| `three/stage.js` | Renderer, scene, kamera 9:16 |
| `blender/kucing_bulu.py` | Kucing Persia putih berbulu panjang (helai sungguhan) dalam pose duduk, bulunya bergoyang tertiup angin |
| `blender/tokoh_bulat.py`, `blender/hewan_bulat.py` | 3D Real Setup 1: tokoh dan kucing 3D bergaris tepi tebal, ekspresi berubah halus, bebas diputar kamera |
| `blender/dasar.py` | **Alat dasar resmi Setup 1**: bahan, bentuk, langit, kamera, gerak, dan perulangan render. Proyek lama punya salinannya sendiri |
| `blender/bersama.py` | Satu impor untuk semua alat adegan: `from bersama import *` |
| `blender/cahaya.py` | Delapan suasana cahaya yang sudah terbukti: `suasana("senja")`, `siang()`, `pagi()`, `malam()`, `studio()`, dan lainnya |
| `blender/rumahku.py`, `jalan.py`, `kendaraan.py`, `baju.py` | Kampung: kamar dan halaman tokoh, jalan kampung, motor dan mobil, baju batik |
| `blender/salju.py` | Salju, es, embun beku, napas berasap, pohon mangga |
| `blender/malam.py`, `tempat.py`, `pesta.py`, `kerumunan.py` | Malam: lampu, kembang api, halaman, sepeda, angka raksasa, lautan rumah, penonton, drone |
| `blender/kota_siang.py`, `kota_udara.py` | Kota siang dan dapur; seluruh kota dari udara dengan huruf raksasa nama kotanya |
| `blender/hutan.py`, `pendaki.py`, `barang.py`, `gaya_jalan.py`, `tangan.py` | Gunung: hutan dan kabut, pendaki, benda bertahan hidup, sembilan gaya jalan, isyarat tangan |
| `blender/huruf/` | Roboto Bold untuk tulisan 3D (Apache License 2.0) |
| `setup1/` | **Mesin 3D Real Setup 1**: `buat.mjs` (merender), `label.mjs` (gerbang label), `rakit.mjs` (merakit), `caption.js` dan `caption.css` (caption, label, watermark), `alat.mjs` (warna dan alat bersama) |
| `template-setup1/` | Kerangka proyek 3D Real Setup 1, dipakai `node kit/studio.mjs new-setup1`. Hanya berisi yang unik milik satu video |
| `pelajari.mjs` | Menjadikan video jadi sebagai bahan belajar di `.agents/skills/buat-video/belajar/`. Dijalankan sendiri oleh `rakit.mjs` |
| `cek.mjs`, `cek_py.py` | Isi dari `node kit/studio.mjs check` |
| `uji.mjs`, `acuan/` | Uji tampilan: 15 gambar acuan untuk memastikan perubahan kit tidak merusak yang lain |
| `audio/bank_bunyi.py` | 69 bunyi siap pakai dan 8 cara memasangnya: rekaman CC0 dan bunyi buatan dari video yang sudah jadi |
| `blender/pemeran.py` | Semua pemeran 3D Real Setup 1 siap panggil: `hero()` (4 pakaian, 2 rambut), `warga()` (9 orang), `kucing()` (2 jenis). Gambarnya di `.agents/skills/buat-video/karakter/pemeran-setup-1.md` |
| `blender/busana.py`, `blender/batik/` | Warga berbusana khas Indonesia: `khas("kebaya")`, `kebaya2`, `peci`, `lurik`, `sekolah`; `hero_batik()`; kain batik dan kain panjang yang mengikuti kaki |
| `blender/kampung.py` | Enam jenis `rumah_warga`, `gapura`, `perabot_kamar`, `banner` kanal, dan `salju_ragam` |
| `blender/tidur.py` | `rebahkan(o, L)` dan `Selimut`: tokoh tidur dengan kaki berjari |
| `blender/lihat_pustaka.py`, `pustaka.mjs`, `pustaka-keterangan.json` | Membuat gambar pustaka, dan daftar otomatis semua tokoh, benda, efek, dan adegan. Panduannya di `.agents/skills/buat-video/pustaka/` |
| `blender/lembar.mjs` | Pratinjau cepat: lembar gambar di detik tertentu, gambar besar, atau hitungan cacat kasar untuk satu adegan |
| `blender/panggung.py` | Alat panggung 3D Real Setup 1: kamera per potongan dalam detik video, jalan tanpa telapak meluncur, molekul dan foton, hujan menggantung, dan gelap yang menyisakan mata |
| `blender/periksa_frame.py`, `blender/gerbang.mjs` | Memeriksa **setiap frame** (menembus, tenggelam, melayang, lepas pegangan, wajah tertutup) dan menolak render penuh sebelum lolos |
| `blender/latar_hidup.py` | Penghuni latar: burung, debu cahaya, uap, tirai, daun, pejalan; bisa melambat atau membeku lewat `waktu_dunia` |
| `aset/cari_aset.py`, `blender/aset.py`, `blender/lihat_aset.py` | Mencari, mengunduh, melihat, dan memuat aset CC0 dari Poly Haven, Grab3D, dan ambientCG |
| `audio/olah_narasi.py` | Merapikan suara narasi: gabungkan bagian, percepat sedikit, tebalkan, samakan volume, dan keraskan kata yang berbisik |
| `audio/suara_jelas.py` | Efek suara yang pasti terdengar: volume dihitung terhadap narator menurut perannya, plus pemeriksa campuran |
| `blender/kamera.py` | Rig kamera sinematik Blender Python: `tembak`, `crane` (Dolly/Jib), `orbit_aman` (±35°), `dolly_zoom` (Vertigo), 8 kurva easing `kurva`, `getar_bermotivasi` (anti-goyang umum), dan `potong_shot` |
| `blender/alam.py` | Ekosistem angin organik (`SistemAngin`), pencahayaan Opsi 2 High-Key (`Khronos PBR Neutral`, nol kabut, `terapkan_view`), & botani 3D sprig HD 1024px (`paket_botani_opsi2`, `bahan_sprig_botani` anti-bug `DITHERED`, `bahan_kulit_kayu_hd`, `bahan_tanah_hutan_hd`, `bahan_paving_plaza_hd`, `bahan_batu_hd`, `sebar_detail_lantai_hutan`, `buat_daun_terbang`) |
| `blender/buat_tekstur_botani.py` | Generator tekstur PBR `1024×1024` (edge-bled cutout botani, kulit kayu & tanah hutan seamless periodik FFT, bump, roughness genangan, & hazard strip kapsul) |
| `blender/buat_sprite_hd.py` | Generator sprite karakter 2× HD (Hero 3 sudut + Profesor), spanduk sunburst, layar HUD, & sheet QA (CLI `--out`) |
| `blender/gerak_badan.py` | Karakter 2.5D berisi (`TokohBerisi`, `bidang_berisi` single-sheet cembung tanpa `SOLIDIFY`), squash-stretch dada, waddle, shoulder shrug, head lag, & lari samping menapak (`tanam_kaki=True`) |
| `blender/properti_hd.py` | Properti & arsitektur HD 3D (`gedung_hd`, `truss_panggung_x`, `panel_generator_hd`, `pot_tanaman_terakota`, `stanchion_pembatas`, `bendera_segitiga_berangin`, `bahan_hazard_silinder`, `bahan_emisi_hd`) |
| `blender/koreografi.py` | Koreografi prosedural `perbarui(t)`: *sky-drop* + efek darat (`jatuh_dari_langit`, `buat_efek_darat`), susun puzzle/bangunan bertahap (`daftar_susun_stagger`), garis ukur 1-titik (`GarisUkurTitik` + `area_sweep`), `pop_overshoot`, & `kurva_tumbuh` |
| `blender/cek_cacat.py` | Auditor otomatis cacat frame 3D pra-render: kaki tenggelam/melayang, *clipping* batang/pintu/properti, karakter hantu di kapsul, layar ganda, *Z-fighting* lantai, framing terpotong, & mismatch `view_transform` |
| `audio/cari_sfx.py` | Pencari & pengunduh efek suara **CC0 / Public Domain** dari `Robj1925/free-sfx-library` (7.863 file 24-bit 48 kHz) dengan verifikasi SHA256 |
| `audio/mixer_sfx.py` | Mixer audio 4-lapis stereo (*VO + seamless loop ambience + foley pan + transition accent*), *sidechain ducking* otomatis di bawah VO, dan mastering `-14,0` s.d. `-15,2 LUFS` |
| `three/room.js` | Kamar: jendela (siang ke senja), jam dinding, bantal, selimut |
| `three/character.js` | Karakter duduk: badan, kepala berekspresi, rambut, kedua lengan |
| `three/phone.js` | HP dan tangan yang memegangnya; jempol, titik sentuh, dan feed satu tabel `swipes` |
| `three/rigged-hand.js` | Tangan bertulang 25 sendi: `bend` untuk pose manual, `reach` agar ujung jari mencapai titik tertentu |
| `three/hand-data.js` | Mesh tangan dari WebXR Input Profiles (MIT, Amazon) |
| `three/arm.js` | Lengan satu kulit dari pergelangan sampai lengan baju |
| `three/sdf.js` | Pembentuk permukaan mulus (selimut) |
| `three/textures.js`, `three/props.js`, `three/util.js` | Tekstur, lencana "!", matematika animasi |
| `dom/motion.js`, `dom/base.css` | Judul, caption, ketukan, konfeti, progress bar |
| `dom/phone3d.js`, `dom/phone3d.css` | HP 3D dari CSS: `ponsel`, `status`, `sapu` (kilau), `tekan` (jari mengetuk), `sorot` (sorotan yang tidak mencoret tulisan) |
| `dom/adegan.js` | Klip video ke dalam HP, rangkaian pose, kartu yang terangkat keluar layar, gembok, denyut, latar bergerak |
| `dom/dunia.js` | Dunia jalan dan maskot bermobil: `gerak`, `ngebut`, `rem`, `lambai`, `kedip` |
| `dom/layar.js` | Layar utama HP, feed video netral, dan layar pengingat (ukuran asli aplikasi) |
| `dom/truehabit.css` | Gaya bersama video TrueHabit |
| `cek-watermark.mjs` | Memeriksa watermark `@ztxalfa`: tulisan, letak, dan apakah tampil sepanjang video |
| `isi-jadwal.mjs` | Menulis tag video dan bunyi dari tabel di `buat-index.mjs` proyek |
| `rekam-layar/` | Merekam layar aplikasi asli untuk video |
| `template/` | Kerangka proyek baru |
| `vendor/`, `assets/` | three.js, GSAP, font (disalin ke proyek baru) |
| `studio.mjs` | Pelacak dan pengelola proyek |

Aturan singkat: alat ada di `kit/`, cerita (koreografi, teks, waktu) ada di proyek. Ubah komponen di `kit/`,
bukan di salinan proyek, lalu `node kit/studio.mjs sync <id>`.

Catatan: bagian mesh yang dibentuk `sdf.js` terpotong bila keluar dari kotak `min`/`max`-nya. Jika pose baru
membuat bentuknya terpotong, perbesar kotak itu.

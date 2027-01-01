# Tokoh: Laki muda (Hybrid 2D-in-3D)

![Tokoh laki muda gaya Hybrid 2D-in-3D](laki-muda.jpg)

Disetujui pemilik pada 27 Desember 2026 sebagai **pilihan karakter sesuai naskah** (alternatif dari boneka 3D di [pemancing.md](pemancing.md)). Patokan tampilannya adalah demo `explore/video/uji-hybrid-3dtk-v3-1080p30.mp4` (`1080×1920`, `30 fps`, gaya [hybrid-2d-3d.md](../gaya/hybrid-2d-3d.md)).

Pilih tokoh ini bila naskahnya cocok dengan suasana cerita kota, simulasi, drama ringan, atau edukasi sehari-hari yang kaya properti lokal. Kalau naskah cocok dengan gaya 3D penuh (seperti alam, sungai, dan laut), pakai [pemancing.md](pemancing.md) atau gaya lain yang paling pas.

## Ciri tetap

| Bagian | Ciri |
|---|---|
| Gaya | Sprite 2D bergaris tepi gelap tebal (*bold-outline*) di dalam dunia 3D PBR Blender EEVEE |
| Rambut & wajah | Laki muda: rambut pendek berjambul tegas + jambang tipis, alis lurus tebal, rahang tegas (`rx` tidak terlalu bulat), **tanpa pipi merah muda** |
| Pakaian (motif keren) | **Kemeja flanel kotak-kotak terbuka** (saku dada, kerah) di atas **kaus dalam putih ber-rib**, celana chino gelap, dan **sabuk kulit ber-gesper persegi emas**. Warga pendukung memakai variasi motif lokal (batik marun-emas + peci garis emas, tunik oranye bunga/titik + hijab krem berpin, flanel merah-hitam) |
| Tinggi & proporsi | Tinggi dewasa konsisten `~1,65–1,75 m` pada skala `0,001875 m/px` (ukuran kepala `~192–196 × 226–232 px`, sama dengan tokoh dewasa lain di satu adegan) |
| Kaki & alas kaki | Kaki *stick-limb* dewasa dengan sandal jepit di awal cerita atau sepatu merah bersol putih saat naik level. Sol wajib utuh menapak di bayangan kontak lembut |
| Mata & ekspresi | Oval gelap dengan kilap putih kecil. Saat berkedip, kilap putih ikut hilang |

## Wajib: 3 sudut pandang (*turnaround* — depan, samping, belakang)

**Dilarang membuat tokoh berlari menjauh atau menatap objek belakang sambil tetap menghadap kamera depan (*moonwalking*).** Sediakan minimal 3 sudut untuk tokoh utama:

| Sudut (`hadapan`) | Kapan dipakai | Ciri visual |
|---|---|---|
| `depan` | Berbicara, reaksi kaget/panik/senang ke penonton | Wajah lengkap ekspresif, kemeja terbuka + kaus putih + gesper emas |
| `samping` (3/4 profil) | Berjalan/berlari menyamping, melihat HP/benda di samping, dialog dua tokoh | Kepala profil menghadap kanan (balik `scale.x = -1` untuk kiri), lengan belakang & depan terpisah rapi |
| `belakang` | **Berlari keluar pintu**, shot **OTS**, atau menatap gunung uang/papan di depan | Rambut belakang bertekstur penuh + tengkuk kulit tipis + punggung kemeja kotak-kotak & tumit sepatu/sandal (tanpa mata/mulut) |

## Wajib: rigging lapis terpisah agar gerak tangan & kepala halus (*smooth*)

**Jangan menukar 1 PNG badan utuh** untuk mengayunkan tangan, melambai, menunjuk, mengangkat barang, atau berjalan — cara itu membuat tangan melompat patah dalam 1 frame.

Pisahkan sprite menjadi beberapa bidang anak ber-pivot tepat di sendinya, dengan offset kedalaman tipis (`±0,004–0,008 m`) agar tidak terjadi *Z-fighting*:

| Lapis / objek | Induk & titik pivot | Gerak yang diizinkan |
|---|---|---|
| `badan_kaki` | Induk utama (skala napas dari bawah supaya telapak kaki tidak tenggelam/melayang) | Napas vertikal halus, geser badan, atau pisahkan kaki kiri/kanan di pinggul saat berjalan |
| `kepala` | Anak dari `badan_kaki`, pivot di **leher** | Angguk, toleh, dan miring halus dengan kurva *easing* |
| `lengan_kanan` & `lengan_kiri` | Anak dari `badan_kaki`, pivot di **bahu** (tambah pivot **siku** bila perlu menekuk); prop seperti uang/gelas jadi anak dari tangan | Putar sudut kontinu tiap frame memakai kurva *easing* (`halus()`, ancang-ancang + redaman lembut) |

Tukar sprite 1 frame (*frame swap*) **hanya** untuk:
- **Kedip mata** (`0,12–0,14 dtk`), pastikan kilap putih mata ikut hilang.
- **Ganti ekspresi wajah singkat** (mis. senyum → kaget → lega).

## Standar Upgrade v5 — 2× HD & Badan 2.5D Berisi

Untuk video baru, utamakan modul daur ulang di `kit/blender/` daripada menyalin rig `1×` lama:
- **`kit/blender/buat_sprite_hd.py`** (`uv run kit/blender/buat_sprite_hd.py --out <folder>`): menghasilkan paket sprite **2× HD** Hero 3 sudut (`depan`, `samping`, `belakang`), Profesor depan, spanduk sunburst, layar HUD, dan `_qa_sprites_sheet.png`.
- **`kit/blender/gerak_badan.py`**: kelas **`TokohBerisi`** dengan skala **`SKALA_PX_HD = 0.0009375 m/px`** (setara tinggi dewasa `~1,65–1,75 m` seperti `1×`), bidang cembung `8×8` single-sheet (`bidang_berisi`, **tanpa `SOLIDIFY`** agar tidak ada pinggiran hitam ganda), sambungan siku rapat (`p_siku = 186 * SKALA_PX_HD`, `bahu_r/l = ±0.150`), dan `tanam_kaki=True`.
- Helper gerak bawaan: `napas_berisi`, `ekspresi_bicara`, `siklus_jalan_berisi`, `siklus_lari_samping`, dan `reaksi_berisi` (squash-stretch dada, *shoulder shrug*, *hip shift*, *head lag*).

## Berkas produksi lama yang tetap bisa dirujuk

Gunakan modul produksi penuh dari proyek `habiskan-23-triliun` (`explore/video/habiskan-23-triliun-full-v2-1080p30.mp4`):
- `projects/konten/habiskan-23-triliun/blender/buat_rig_sprites.mjs` — generator **70 sprite modular** PNG lewat headless Chrome (Hero 3 sudut `depan`/`samping`/`belakang`, warga bermotif `warga1..3`, `kakek`, *crowd billboard*, prop tangan `surat`/`hp`/`bakso`/`uang20k`/`kopi`/`surat_robek`, papan & jam digital lokal).
- `projects/konten/habiskan-23-triliun/blender/rig_2d.py` — kelas `Tokoh2D`, fungsi gerak (`ayun_jalan`, `ayun_bahu`, `kedip_otomatis`), `bahan_emisi_murni`, serta helper *instancing* (`buat_mesh_palet_uang`, `buat_mesh_panel_surya`, `buat_mesh_kardus_sembako`, `sebar_kerumunan`).

Aturan penting saat memanggil `Tokoh2D`:
- **Urutan `hide_render`:** selalu ubah `hero.prop_r.hide_render` / `hero.prop_l.hide_render` **setelah** `hero.atur(...)` (kalau sebelumnya, nilainya tertimpa oleh `atur()`).
- **Offset prop tangan:** prop dipasang pada `y = -0,016 m` supaya lingkaran tangan tidak menutupi tulisan di prop.
- **Tanda rotasi siku (sumbu-Y, bidang `XZ`):** saat lengan diangkat, tangan kanan (`bahu_r > 0`) memakai `siku_r` **positif** (`+40°..+68°`), tangan kiri (`bahu_l < 0`) memakai `siku_l` **negatif** (`-40°..-68°`).

## Pemeriksaan sebelum render penuh

- Pastikan tinggi kepala dan badan sejajar dengan tokoh dewasa lain di adegan yang sama.
- Pastikan tidak ada sendi terlepas, tidak ada titik ujung hitam menonjol di dada kaus, dan prop di tangan bebas dari benda depan (mis. bangku/meja).
- Periksa 6–8 frame berurutan saat tangan terangkat atau turun untuk memastikan gerakannya halus tanpa lompatan 1 frame.
- Pastikan sol putih sepatu menapak utuh di bayangan kontak sepanjang animasi.

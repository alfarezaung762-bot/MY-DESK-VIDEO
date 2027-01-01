# Indeks otomatis

Dibuat oleh `node kit/pustaka.mjs`. **Jangan diedit tangan.** Mencari satu hal: `node kit/pustaka.mjs cari kucing`. Mencari adegan untuk sebuah kalimat: `node kit/pustaka.mjs mirip "kamu terpeleset di jalan"`.
Yang sudah ada gambarnya dijelaskan di [README.md](README.md). Nama yang disalin ke beberapa proyek ditulis sekali saja.

Isi: 580 alat, benda, dan bunyi, 90 adegan, 42 aset unduhan.

## Kit: dipakai semua proyek

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `SistemAngin(benih=17)` | Penggerak angin lembut multi-frekuensi berbeda fase spasial (tanpa menggeser akar/posisi). | [alam.py:25](../../../../kit/blender/alam.py) |
| `terapkan_view(sc=None, vt=None, look=None, exp=None)` | Terapkan color management yang disimpan `pasang_cahaya_natural`. | [alam.py:142](../../../../kit/blender/alam.py) |
| `pasang_cahaya_natural(dasar_mod, mode="siang_cerah", nyala_matahari=None, matahari_visual=True)` | Preset pencahayaan Opsi 2 High-Key (Khronos PBR Neutral, nol kabut) & mode suasana lain. | [alam.py:162](../../../../kit/blender/alam.py) |
| `bahan_kulit_kayu_hd(dasar_mod, nama="bark-hd", dir_bot=None, skala_uv=(2.8, 5.2, 2.8), lumut_atas="#2F7226")` | Kulit kayu beralur dalam 1024px seamless REPEAT + bump 0.42 + AO + lumut sisi atas. | [alam.py:360](../../../../kit/blender/alam.py) |
| `bahan_tanah_hutan_hd(dasar_mod, nama="tanah-hutan-hd", dir_bot=None, skala_tile=0.22)` | Tanah hutan tropis 1024px seamless REPEAT + bump + roughness genangan cermin (NOL mirror seam!). | [alam.py:431](../../../../kit/blender/alam.py) |
| `bahan_paving_plaza_hd(dasar_mod, nama="plaza-paving-hd")` | Paving block batu interlocking @GarisPustaka dengan celah mortar gelap & micro-grain bump. | [alam.py:494](../../../../kit/blender/alam.py) |
| `bahan_batu_hd(dasar_mod, nama="batu-granit-hd")` | Batu granit bertekstur retakan Voronoi halus + lumut zamrud di sisi atas. | [alam.py:575](../../../../kit/blender/alam.py) |
| `buat_mesh_tajuk_hd(nama, mat_sprig, n_sprig=42, rad=1.85, skala_sprig=1.22, seed=11)` | Mahkota pohon 3D padat dari 42 ranting 1024px (~1.200+ helai daun tajam berurat!). | [alam.py:673](../../../../kit/blender/alam.py) |
| `buat_mesh_monstera_hd(nama, mat_mon, mat_btg, n_pelepah=8, seed=21)` | Rumpun Monstera fenestrasi 3D dengan tangkai melengkung & helai daun 1024px. | [alam.py:700](../../../../kit/blender/alam.py) |
| `buat_mesh_pakis_hd(nama, mat_pakis, n_tangkai=12, seed=31)` | Rumpun pakis 3D dari 12 pelepah melengkung (12 x 34 pasang = ~800 anak daun halus!). | [alam.py:729](../../../../kit/blender/alam.py) |
| `buat_mesh_semak_bunga_hd(nama, mat_sprig, mat_bunga_merah, mat_bunga_kuning, seed=41)` | Semak tropis padat dari 16 ranting sprig + 6 tangkai bunga Heliconia 3D merah-kuning. | [alam.py:750](../../../../kit/blender/alam.py) |
| `buat_mesh_rumput_hd(nama, mat_rumput, n_lapis=5, lebar=0.78, tinggi=0.52, seed=51)` | Rumpun rumput bintang 3D dari 5 lembar melengkung (~200 bilah rumput + bunga liar mikro!). | [alam.py:787](../../../../kit/blender/alam.py) |
| `buat_mesh_sulur_hd(nama, mat_sulur, panjang=3.6, seed=61)` | Sulur gantung ivy 3D ber-pivot tepat di z=0 atas agar mengayun seperti pendulum. | [alam.py:807](../../../../kit/blender/alam.py) |
| `sebar_detail_lantai_hutan(dasar_mod, mat_daun_gugur, jumlah_daun=200, jumlah_kerikil=60, jumlah_jamur=18, seed=77)` | Micro-partikel lantai hutan: 200 daun gugur berurat + 60 kerikil & ranting + 18 jamur hutan. | [alam.py:826](../../../../kit/blender/alam.py) |
| `buat_daun_terbang(dasar_mod, mat_daun_gugur, jumlah=14, rentang=((-3.5, 3.5), (-1.5, 6.5), (0.8, 4.2)), see…)` | Daun 3D kecil berurat melayang tertiup angin di udara (shared mesh sangat ringan). | [alam.py:877](../../../../kit/blender/alam.py) |
| `anim_daun_terbang(daftar, t)` | Gerakan melayang turun-mengayun daun tertiup angin secara murni dari waktu t. | [alam.py:905](../../../../kit/blender/alam.py) |
| `paket_botani_opsi2(dasar_mod, dir_bot=None)` | Muat paket lengkap aset botani 3D sprig 1024px Opsi 2 + kulit kayu + daun gugur. | [alam.py:921](../../../../kit/blender/alam.py) |
| `pohon_taman_berangin(dasar_mod, rig_mod, angin, lok, skala=1.0, benih=1, me_mahkota=None, me_aksen=None, mat_b…)` | Pohon taman 2-bagian: batang berkulit kayu beralur dalam + tajuk 1.000-daun bergoyang angin. | [alam.py:980](../../../../kit/blender/alam.py) |
| `semua(o)` | Semua benda di dalam sebuah Empty, termasuk anak-anaknya | [aset.py:25](../../../../kit/blender/aset.py) |
| `batas(benda)` | Kotak batas dunia dari sebuah Empty beserta isinya: (min, max). | [aset.py:29](../../../../kit/blender/aset.py) |
| `muat(aset, tinggi=None, lebar=None, putar=0.0, res="1k", buang=())` | Model sebagai Empty yang siap ditaruh. Panggilan kedua membuat kembaran ringan (mesh sama). | [aset.py:35](../../../../kit/blender/aset.py) |
| `bahan_foto(aset, ukuran=1.0, res="1k", warna=None, campur=0.0, kasar=None, normal=1.0, ao=0.7, putar…)` | Bahan dari foto permukaan nyata, menempel menurut koordinat DUNIA (tanpa UV). | [aset.py:80](../../../../kit/blender/aset.py) |
| `langit_foto(aset, kuat=1.0, putar=0.0, res="2k", latar=None)` | HDRI sebagai sumber cahaya dan pantulan. latar=(warna hex) mengganti yang terlihat kamera, cahayanya tetap. | [aset.py:137](../../../../kit/blender/aset.py) |
| `hero(pakaian="batik", nama="hero", rambut="belah", motif=None, beku=False)` | Tokoh utama. pakaian: batik (bawaan), hoodie, jaket, kaus, atau piyama. beku=True: rambut bersalju dan es kecil di telinga. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [baju.py:8](../../../../kit/blender/baju.py) |
| `warga(nama, **k)` | Warga seperti biasa, tetapi batik hanya dipakai tokoh utama supaya ia mudah dikenali. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [baju.py:15](../../../../kit/blender/baju.py) |
| `orang(nama, **k)` | Warga biasa atau warga berbusana khas (kebaya, peci, lurik, sekolah), tergantung namanya. (juga di indonesia-hujan-salju) | [baju.py:21](../../../../kit/blender/baju.py) |
| `beku_muka(o)` | Rambut berselimut salju tipis dan es kecil menggantung di telinga. (juga di indonesia-hujan-salju) | [baju.py:26](../../../../kit/blender/baju.py) |
| `tampilkan(oo, ya)` | Menampilkan atau menyembunyikan sekumpulan benda sekaligus | [barang.py:14](../../../../kit/blender/barang.py) |
| `duduk(o, A, hd=0, naik=0.0, lutut=.29, **k)` | Duduk di batu atau tumpukan daun setinggi 26 cm. lutut kecil = kaki dirapatkan ke badan. | [barang.py:18](../../../../kit/blender/barang.py) |
| `lapang(benih, bebas=(), **k)` | Hutan tanpa jalur setapak: tempat ia bermalam. | [barang.py:23](../../../../kit/blender/barang.py) |
| `HP()` | Telepon besar yang terbaca di layar HP penonton. Sumbu lokal: x kanan, y atas, z keluar dari layar. | [barang.py:29](../../../../kit/blender/barang.py) |
| `layar_mata(titik, mata)` | Matriks HP di `titik` yang layarnya tepat menghadap kamera di `mata`. | [barang.py:49](../../../../kit/blender/barang.py) |
| `Peluit()` | Peluit jingga bertali. Lokal: corong tiup ke +y, badan ke -y. | [barang.py:55](../../../../kit/blender/barang.py) |
| `CincinBunyi(saat, warna="#FFE27A", lama=1.1, besar=1.7, laju=1.6, kuat=1.8, tebal=.013)` | Cincin bunyi yang membesar sambil menjauh. saat: daftar detik keluarnya tiap cincin. | [barang.py:65](../../../../kit/blender/barang.py) |
| `pin(warna="#FF3B30")` | Penanda peta raksasa: bulatan dengan ujung lancip di bawah. Titik pusatnya di ujung lancip. | [barang.py:77](../../../../kit/blender/barang.py) |
| `Terpal(warna="#FF7A1F", n=22, nama="terpal", nyala=.07)` | Jas hujan lebar yang bentuknya ditentukan empat sudut: A, B tepi atas, C, D tepi bawah (C di bawah A). | [barang.py:83](../../../../kit/blender/barang.py) |
| `Gubuk(pohon=True, daun=True)` | Tempat berlindung: dua pohon, jas hujan miring, tali sepatu merah, dua batu, dan alas daun. Bagian terbukanya menghadap -y. | [barang.py:92](../../../../kit/blender/barang.py) |
| `tenda(p, warna, arah=0, k=1.0)` | Tenda segitiga yang menyala hangat dari dalam. | [barang.py:118](../../../../kit/blender/barang.py) |
| `padang(B=(0, 0, 0), benih=31, siang=True, bebas=2.2)` | Tempat terbuka di dekat gubuk: rumput, bunga, tepi hutan di kiri, lautan awan, dan puncak-puncak jauh ke arah +y. Kembalikan fungsi tinggi tanah. | [barang.py:124](../../../../kit/blender/barang.py) |
| `peta(jx, jauh=(), n=120, benih=8, x=(-14, 16), y=(-10, 20))` | Maket hutan dilihat dari atas dengan jalur di jx(y). jauh: titik (x, y, jari) yang harus kosong. | [barang.py:141](../../../../kit/blender/barang.py) |
| `cari_font(size, bold=True)` | Memilih font sistem untuk menggambar sprite | [buat_sprite_hd.py:32](../../../../kit/blender/buat_sprite_hd.py) |
| `catmull(pts, n=8)` | Menghaluskan titik-titik garis sprite | [buat_sprite_hd.py:58](../../../../kit/blender/buat_sprite_hd.py) |
| `fabric_noise(w, h, amp=8.0, seed=42)` | Tekstur serat kain untuk baju sprite | [buat_sprite_hd.py:72](../../../../kit/blender/buat_sprite_hd.py) |
| `clip_composite(base_img, overlay_img, mask_l)` | Kompositkan overlay RGBA terpotong bersih di dalam mask_l (anti alpha overwrite). | [buat_sprite_hd.py:81](../../../../kit/blender/buat_sprite_hd.py) |
| `shaded_skin(w, h, cx, cy, rx, ry, blush_pts=())` | Kulit bergradasi dengan rona pipi untuk sprite | [buat_sprite_hd.py:88](../../../../kit/blender/buat_sprite_hd.py) |
| `make_leg_hd(out_dir, name, shoe_mode="right", col_shoe=(224, 58, 44, 255), col_pants=(46, 54, 66, 255…)` | Kaki celana silinder berisi (88 px) + sepatu rata menapak tepat di y=796. | [buat_sprite_hd.py:138](../../../../kit/blender/buat_sprite_hd.py) |
| `make_arm_upper_hd(out_dir, name, sleeve_col=(32, 146, 162, 255), cuff_col=(22, 108, 124, 255), plaid=True, …)` | Sprite lengan atas tokoh 2D, bisa bermotif flanel | [buat_sprite_hd.py:172](../../../../kit/blender/buat_sprite_hd.py) |
| `make_arm_lower_hd(out_dir, name, inner_col=(42, 34, 30, 255), skin_col=(242, 196, 152, 255), registry=None)` | Sprite lengan bawah dan telapak tokoh 2D | [buat_sprite_hd.py:187](../../../../kit/blender/buat_sprite_hd.py) |
| `buat_paket_hero_hd(out_dir, registry=None)` | Bangun seluruh paket 2x HD Hero (depan, samping +X, belakang + semua ekspresi + kaki/lengan berisi). | [buat_sprite_hd.py:242](../../../../kit/blender/buat_sprite_hd.py) |
| `buat_varian_kotor_hd(out_dir, registry=None)` | Buat varian sprite 2x HD penuh lumpur & lecet (_kotor) langsung dari sprite bersih di out_dir. | [buat_sprite_hd.py:464](../../../../kit/blender/buat_sprite_hd.py) |
| `buat_paket_profesor_hd(out_dir, registry=None)` | Bangun seluruh paket 2x HD Profesor Gila (jas lab #E5ECF2 anti-blowout + 4 ekspresi). | [buat_sprite_hd.py:570](../../../../kit/blender/buat_sprite_hd.py) |
| `make_spanduk_sunburst_hd(out_dir, berkas, judul, subjudul, registry=None)` | Gambar spanduk acara dengan sinar matahari | [buat_sprite_hd.py:666](../../../../kit/blender/buat_sprite_hd.py) |
| `make_layar_hud_hd(out_dir, berkas, judul, pil, sub, tema="biru", registry=None)` | Gambar layar mesin bergaya HUD (judul, tombol, keterangan) | [buat_sprite_hd.py:688](../../../../kit/blender/buat_sprite_hd.py) |
| `make_qa_sheet(out_dir, registry)` | Contact sheet 5x2 untuk inspeksi visual cepat semua tekstur HD. | [buat_sprite_hd.py:706](../../../../kit/blender/buat_sprite_hd.py) |
| `main()` | Titik masuk pembuat sprite dari baris perintah | [buat_sprite_hd.py:728](../../../../kit/blender/buat_sprite_hd.py) |
| `make_sprig_kanopi(palette="emerald", out_name="sprig_kanopi.png", bump_name="sprig_kanopi_bump.png", seed=1…)` | Ranting kayu bercabang membawa 30 helai daun tropis tajam berurat untuk mahkota 1.000+ daun. | [buat_tekstur_botani.py:169](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_monstera()` | Daun Monstera tropis 1024x1024 dengan celah fenestrasi asli & tulang rusuk tajam. | [buat_tekstur_botani.py:265](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_pakis()` | Pelepah pakis tropis 1024x1024 dengan tangkai tengah & 34 pasang anak daun bergerigi halus. | [buat_tekstur_botani.py:329](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_rumput()` | 42 bilah rumput ramping melengkung + 6 bunga liar mikro (1024x1024). | [buat_tekstur_botani.py:370](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_sulur()` | Sulur gantung liana 512x1024 dengan batang kayu melilit & 26 daun ivy berbentuk hati berurat. | [buat_tekstur_botani.py:427](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_daun_gugur_atlas()` | Atlas 2x2 (1024x1024) 4 helai daun gugur realistis berurat tajam. | [buat_tekstur_botani.py:460](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_kulit_kayu()` | Kulit kayu beralur dalam 1024x1024 100% SEAMLESS (periodik) + bump + lumut & lichen tipis. | [buat_tekstur_botani.py:477](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_tanah_hutan()` | Tanah hutan tropis 1024x1024 100% SEAMLESS (periodik, NOL mirror seam!) + bump + roughness genangan. | [buat_tekstur_botani.py:513](../../../../kit/blender/buat_tekstur_botani.py) |
| `make_kapsul_hazard()` | Strip hazard kuning-hitam industri 1024x256 seamless horizontal dengan paku keling & lis baja. | [buat_tekstur_botani.py:577](../../../../kit/blender/buat_tekstur_botani.py) |
| `bahan_batik(motif, ubin=.34, lengan=None, kulit=KULIT_TERANG, nama=None)` | Kain batik dari ubin gambar; motifnya mengikuti atribut 'pola' (meter), jadi ikut meliuk bersama badan. lengan: mulai bagian ini (0-1) menjadi kulit. (juga di indonesia-hujan-salju) | [busana.py:24](../../../../kit/blender/busana.py) |
| `hero_batik(nama="hero", rambut="belah", motif="parang")` | Tokoh utama berkemeja batik lengan pendek, celana gelap, dan sandal jepit (pilihan pemilik sejak 31 Desember 2026). | [busana.py:34](../../../../kit/blender/busana.py) |
| `khas(nama, **k)` | Tokoh berbusana khas. Kata kunci lain menimpa cirinya, sama seperti warga(). | [busana.py:100](../../../../kit/blender/busana.py) |
| `bloom(kuat=.5, batas=1.0, ukuran=.55)` | Pendar di sekitar benda yang menyala, lewat compositor. Kuat paling banyak ,5. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [cahaya.py:24](../../../../kit/blender/cahaya.py) |
| `titik_lampu(p, energi, warna="#FFB45E", jari=.06)` | Satu bohlam kecil. Bayangannya hanya dihitung kalau energinya di atas 12. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [cahaya.py:36](../../../../kit/blender/cahaya.py) |
| `nyala(nama, warna, kuat)` | Bahan yang bersinar sendiri dan tetap menerima cahaya: bohlam, lampu rem, jendela. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [cahaya.py:43](../../../../kit/blender/cahaya.py) |
| `hemat_bayangan(utama=(), jauh=9.0, pusat=(0, 0, 0))` | Panggil di akhir pembuatan adegan. Hanya bulan dan lampu 'utama' yang berbayang: tiap lampu berbayang menambah (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [cahaya.py:50](../../../../kit/blender/cahaya.py) |
| `siang()` | Siang cerah di kota: langit foto berawan tipis, matahari hangat, dan cahaya isi kebiruan. Dari hentikan-waktu. | [cahaya.py:59](../../../../kit/blender/cahaya.py) |
| `pagi(atas="#7F9CBC", bawah="#D5DFEA", kuat=.72, surya=1.9, warna="#F3F6FF", miring=(50, 0, 32)…)` | Pagi bersalju: langit pucat, matahari lembut di balik awan, bayangan kebiruan. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [cahaya.py:64](../../../../kit/blender/cahaya.py) |
| `cahaya_hutan(kuat=.95, surya=3.4, warna="#FFF1D6", atas="#8FB0BE", bawah="#E6EEEC", miring=(52, 0, 28)…)` | Pagi berkabut: langit pucat, matahari hangat menembus daun. | [cahaya.py:70](../../../../kit/blender/cahaya.py) |
| `dalam_rumah()` | Pagi di dalam rumah: matahari hangat lewat jendela, dua lampu isi dari depan, satu dari belakang. Dari dapur hentikan-waktu. | [cahaya.py:75](../../../../kit/blender/cahaya.py) |
| `cahaya_senja(kuat=.62)` | Senja: ufuk jingga, atas biru ungu. Kembalikan matahari rendah. | [cahaya.py:82](../../../../kit/blender/cahaya.py) |
| `malam(kuat=1.0, bulan=.9, ufuk="#4A4C86", tengah="#152A63", atas="#050B2A", bulan_dari=(50, 0, …)` | Langit malam biru tua: gradasi dari cahaya kota di ufuk, bintang tajam di segala ukuran gambar, dan cahaya bulan. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [cahaya.py:87](../../../../kit/blender/cahaya.py) |
| `cahaya_malam(kuat=1.0, bulan=1.5)` | Malam di hutan: langit berbintang dan cahaya bulan kebiruan dari belakang. | [cahaya.py:108](../../../../kit/blender/cahaya.py) |
| `studio(lantai="#CFE4F3", atas="#8FC3EA", bawah="#C4DDF0", kuat=.85, surya=2.6)` | Latar polos untuk adegan penjelasan. (juga di indonesia-hujan-salju) | [cahaya.py:115](../../../../kit/blender/cahaya.py) |
| `cuaca(ml, q, cerah=("#3F9BE0", "#CFEAF7", 1.0, 4.4, "#FFE9C4"), dingin=("#7F9CBC", "#D5DFEA", .…)` | Langit dan matahari di antara hari cerah (q=0) dan pagi bersalju (q=1). (juga di indonesia-hujan-salju) | [cahaya.py:120](../../../../kit/blender/cahaya.py) |
| `langit_terang(kali=1.3, bawah=None, atas=None)` | Langit yang terlihat kamera lebih terang tanpa menambah cahaya di benda. bawah, atas: ganti warna cakrawala dan puncaknya. | [cahaya.py:127](../../../../kit/blender/cahaya.py) |
| `pudar_jauh(dekat=70.0, jauh=520.0, paling=.80, warna="#D5DFEA", kuat=.74, kecuali=())` | Udara berkabut tipis: makin jauh dari kamera, makin menyatu dengan warna langit. Tanpa volume, jadi tidak menambah waktu render. | [cahaya.py:135](../../../../kit/blender/cahaya.py) |
| `suasana(nama, **k)` | Pilih cahaya dengan nama suasananya. Nama yang salah menyebutkan pilihannya. | [cahaya.py:149](../../../../kit/blender/cahaya.py) |
| `mulai(benih=4)` | Membuka panggung bunyi sebuah proyek. berkas: __file__ dari suara.py. narasi: letaknya dari akar repo. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:19](../../../../kit/blender/dasar.py) |
| `hx(s)` | Warna hex menjadi warna linear Blender (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:25](../../../../kit/blender/dasar.py) |
| `halus(a, b, x)` | Peralihan halus 0 ke 1 di antara dua waktu (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:31](../../../../kit/blender/dasar.py) |
| `kunci(t, *titik)` | Nilai di antara titik kunci (detik, nilai); peralihannya halus. Nilai boleh angka atau Vector. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:36](../../../../kit/blender/dasar.py) |
| `muncul(t, awal, lama=0.32)` | Skala 0 ke 1 dengan sedikit pantulan. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:47](../../../../kit/blender/dasar.py) |
| `bahan(nama, warna="#FFFFFF", kasar=0.6, warna2=None, skala=8.0, benjol=0.0, regang=(1, 1, 1), t…)` | Bahan umum. warna2 = campuran noise; titik=True memakai warna per titik ('warna'); sisik = benjolan sisik ikan. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:71](../../../../kit/blender/dasar.py) |
| `bahan_nyala(nama, warna, kuat=1.0, alfa=1.0)` | Bahan yang bersinar sendiri, bisa tembus pandang. Input alfa diubah lewat atur_alfa(). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:114](../../../../kit/blender/dasar.py) |
| `atur_alfa(m, a)` | Mengubah tembus pandang bahan_nyala (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:130](../../../../kit/blender/dasar.py) |
| `taut(o)` | Memasukkan objek ke adegan (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:135](../../../../kit/blender/dasar.py) |
| `kosong(nama="kosong", induk=None, lok=(0, 0, 0))` | Empty untuk mengelompokkan benda (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:140](../../../../kit/blender/dasar.py) |
| `dari_bm(nama, bm, m, mw=Matrix(), mulus=True, induk=None)` | Objek dari bmesh (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:147](../../../../kit/blender/dasar.py) |
| `bola(p, r, m, s=(1, 1, 1), induk=None, seg=28)` | Bola (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:160](../../../../kit/blender/dasar.py) |
| `ke_arah(p1, p2)` | Matriks yang mengarahkan sumbu Z dari satu titik ke titik lain (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:166](../../../../kit/blender/dasar.py) |
| `kapsul(p1, p2, r1, r2, m, pipih=1.0, induk=None, seg=26)` | Kapsul berujung bulat (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:181](../../../../kit/blender/dasar.py) |
| `tabung(p1, p2, r, m, induk=None, seg=32, tumpul=0.15, r2=None)` | Tabung atau kerucut di antara dua titik (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:185](../../../../kit/blender/dasar.py) |
| `kotak(p, s, m, rot=0.0, induk=None, tumpul=0.012, sumbu="Z")` | Kotak bertepi tumpul (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:196](../../../../kit/blender/dasar.py) |
| `cincin(p, r1, r2, m, induk=None, normal=(0, 0, 1), seg=40)` | Donat tipis: r1 jari-jari besar, r2 jari-jari kawat. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:205](../../../../kit/blender/dasar.py) |
| `tali(titik, r, m, kecil=None, induk=None, tutup=False)` | Kurva berpenampang bulat. kecil = perbandingan jari-jari di ujung. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:213](../../../../kit/blender/dasar.py) |
| `atur_tali(o, titik)` | Menggeser titik-titik tali tiap frame (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:229](../../../../kit/blender/dasar.py) |
| `lengkung(titik, x)` | Kurva halus (Hermite) melewati titik (x, y). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:235](../../../../kit/blender/dasar.py) |
| `Rakit()` | Mengumpulkan potongan jala (numpy) menjadi satu benda berwarna per titik. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:246](../../../../kit/blender/dasar.py) |
| `geser_titik(o, P)` | Memperbarui semua titik mesh (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:306](../../../../kit/blender/dasar.py) |
| `tulisan(isi, p, ukuran, m, rot=(90, 0, 0), tebal=0.0, induk=None, huruf=None)` | Tulisan 3D (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:311](../../../../kit/blender/dasar.py) |
| `langit(atas="#3F9BE0", bawah="#CFEAF7", awan=(0.52, 0.66), kuat=1.0, benih=0.0)` | 3F9BE0", bawah="#CFEAF7", awan=(0.52, 0.66), kuat=1.0, benih=0.0): (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:324](../../../../kit/blender/dasar.py) |
| `matahari(energi=5.0, warna="#FFEFD6", miring=(48, -6, 38), sudut=1.6)` | FFEFD6", miring=(48, -6, 38), sudut=1.6): (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:356](../../../../kit/blender/dasar.py) |
| `lampu(p, target, energi, ukuran=2.0, warna="#FFFFFF")` | FFFFFF"): (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:364](../../../../kit/blender/dasar.py) |
| `Kamera(lensa=35, bukaan=None)` | Kamera dengan fokus dan bukaan (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:372](../../../../kit/blender/dasar.py) |
| `kabut_air(warna="#1C86A8", rapat=0.05, akhir=40, kotak_=((-24, -6, -12), (24, 34, 12)))` | Kabut di dalam kotak besar. (Kabut di World memblokir matahari, jadi tidak dipakai.) (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:389](../../../../kit/blender/dasar.py) |
| `siapkan(W, H, sampel, pantulan=True, terang=0.2)` | Setelan render EEVEE (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:405](../../../../kit/blender/dasar.py) |
| `jalankan(ADEGAN)` | blender -b --factory-startup -P adegan.py -- <nama> diam <keluaran.png> <L> <T> <sampel> <detik,detik,...> (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, survival-amazon-24jam, habiskan-23-triliun, hentikan-waktu, mancing-tiga-tempat) | [dasar.py:417](../../../../kit/blender/dasar.py) |
| `Langkah(gaya="maju", ukuran=1.0)` | Gerak kaki, badan, dan tangan untuk sembilan gaya jalan; langkahnya mengikuti jarak, jadi kaki tidak bergeser | [gaya_jalan.py:32](../../../../kit/blender/gaya_jalan.py) |
| `bahan_sprite_hd(dasar_mod, dir_spr, nama, berkas, nyala=0.045, fabric_bump=0.055, rough=0.68)` | Material sprite 2x HD bertekstur serat kain mikro + respons cahaya 3D alami. | [gerak_badan.py:22](../../../../kit/blender/gerak_badan.py) |
| `TokohBerisi()` | Karakter 2.5D berisi (2x HD sprite + bmesh cembung + squash-stretch + foot planting). | [gerak_badan.py:112](../../../../kit/blender/gerak_badan.py) |
| `napas_berisi(t, freq=0.45, amp=0.022, fase=0.0)` | Napas dada volume-preserving: tarik napas mengembang & bahu sedikit terangkat. | [gerak_badan.py:382](../../../../kit/blender/gerak_badan.py) |
| `ekspresi_bicara(t, fase=0.0, intensitas=1.0, condong_dasar=0.0)` | Gaya bicara hidup: condong badan, squash-stretch dada, bahu aktif, kepala follow-through. | [gerak_badan.py:394](../../../../kit/blender/gerak_badan.py) |
| `siklus_jalan_berisi(t, freq=2.4, amp=21.0, waddle=3.5)` | Siklus jalan 2.5D hidup dengan waddle pinggul, squash kontak, & kepala follow-through. | [gerak_badan.py:409](../../../../kit/blender/gerak_badan.py) |
| `siklus_lari_samping(t, freq=2.7, amp_kaki=26.0)` | Lari samping ke KANAN (+X) biomekanis: condong depan, siku menekuk berlawanan, kaki menapak. | [gerak_badan.py:432](../../../../kit/blender/gerak_badan.py) |
| `reaksi_berisi(t, t0, jenis="kaget")` | Anticipation, impact squash & overshoot recovery murni dari selisih waktu dt = t - t0. | [gerak_badan.py:454](../../../../kit/blender/gerak_badan.py) |
| `Kucing(nama="kucing", dasar="#F0A04B", belang="#D9772B", putih="#FFF6E8", mata="#8FC93A", tebal=…)` | Kucing bulat bergaris tepi, ringan, bisa berjalan, melompat, dan jatuh. Warna dasar, belang, dan matanya bebas | [hewan_bulat.py:35](../../../../kit/blender/hewan_bulat.py) |
| `jalur_x(y)` | Posisi tengah jalur setapak gunung pada jarak y | [hutan.py:15](../../../../kit/blender/hutan.py) |
| `tinggi_tanah(x, y)` | Tebing landai di kiri, lereng turun ke lembah di kanan. | [hutan.py:24](../../../../kit/blender/hutan.py) |
| `Tumpukan()` | Mengumpulkan segi empat berwarna dari banyak benda menjadi satu jala. | [hutan.py:30](../../../../kit/blender/hutan.py) |
| `bentuk_cemara(benih, h=9.0)` | Cemara gunung: ranting berlapis yang menjuntai berbulu halus. | [hutan.py:57](../../../../kit/blender/hutan.py) |
| `bentuk_rimbun(benih, h=6.0)` | Pohon berdaun lebar: beberapa gumpal tajuk yang rapat. | [hutan.py:66](../../../../kit/blender/hutan.py) |
| `bentuk_pakis(benih, L=.62)` | Satu rumpun pakis hutan pegunungan | [hutan.py:73](../../../../kit/blender/hutan.py) |
| `bentuk_rumput(benih, h=.22)` | Satu rumpun rumput tepi jalur gunung | [hutan.py:82](../../../../kit/blender/hutan.py) |
| `bentuk_serasah(benih, n=60, r=.5)` | Daun kering yang terserak rata di tanah. | [hutan.py:86](../../../../kit/blender/hutan.py) |
| `hutan(y0=-9.0, y1=46.0, benih=7, rapat=1.0, bebas=())` | Bangun hutan di sepanjang jalur. bebas: daftar (x, y, jari) yang harus kosong dari tumbuhan. | [hutan.py:105](../../../../kit/blender/hutan.py) |
| `Setapak(titik)` | Cabang jalur setapak melewati titik (x, y). | [hutan.py:131](../../../../kit/blender/hutan.py) |
| `semak(titik, benih=70)` | Gerombol semak rapat. titik: (x, y, tinggi). Dipakai untuk menutup jalur yang buntu. | [hutan.py:157](../../../../kit/blender/hutan.py) |
| `papan_jalur(x, y, arah=0)` | Papan penunjuk jalan kayu tua. Tulisannya sudah luntur, jadi tidak membantu siapa pun. | [hutan.py:164](../../../../kit/blender/hutan.py) |
| `TiraiKabut(letak=(5, 8, 12, 17, 23, 30, 38), alfa=.20, warna="#DDE7E6", tinggi=9.0, lebar=44.0, z0=-…)` | Lembaran kabut tegak yang membuat kedalaman: makin jauh makin pucat. Murah, tanpa volume. | [hutan.py:178](../../../../kit/blender/hutan.py) |
| `GumpalKabut(n=26, warna="#E9F0EF", benih=3)` | Gumpalan kabut besar yang bisa menyapu dan menelan benda. perbarui(v, mata, letak(i, v), alfa(i, v)). | [hutan.py:192](../../../../kit/blender/hutan.py) |
| `KabutRendah(y=(2.2, 3.5, 5.0, 7.0), n=14, pusat=(0, 0), warna="#E3EBEA", benih=8)` | Kabut tipis yang merayap setinggi lutut sejak awal adegan, supaya kabut tebal nanti terasa datang, bukan muncul tiba-tiba. | [hutan.py:206](../../../../kit/blender/hutan.py) |
| `berkas_cahaya(titik, warna="#FFF3D0", alfa=.10, panjang=9.0, benih=2)` | Sinar matahari miring yang menembus tajuk. titik: letak ujung bawahnya. | [hutan.py:219](../../../../kit/blender/hutan.py) |
| `PakisDekat(titik, benih=5)` | Beberapa rumpun pakis di dekat kamera yang bergoyang pelan. | [hutan.py:228](../../../../kit/blender/hutan.py) |
| `pangkas(g, buang)` | Buang pulau jala yang memenuhi buang(min, max), dalam satuan benda g (dasar z = 0). Untuk model yang semua bagiannya menyatu. (juga di indonesia-hujan-salju) | [jalan.py:10](../../../../kit/blender/jalan.py) |
| `baskom(warna="#D93B3B", induk=None)` | Baskom cuci plastik yang dijadikan papan luncur. (juga di indonesia-hujan-salju) | [jalan.py:27](../../../../kit/blender/jalan.py) |
| `SemburSalju(kejadian, r=(.008, .028), lama=.75, g=6.0, benih=3, nama="debu_semburan", warna=None)` | Butir salju yang terlempar sekali pada saat tertentu. kejadian: [(detik, titik, arah, kuat, banyak)]. (juga di indonesia-hujan-salju) | [jalan.py:32](../../../../kit/blender/jalan.py) |
| `jalan(es=False, tebal=.085, tiang=True, lampu_teras=False, jauh=True)` | Jalan kampung selebar 4,4 m sepanjang sumbu Y, rumah saling berhadapan. es=True: aspalnya selicin kaca. (juga di indonesia-hujan-salju) | [jalan.py:46](../../../../kit/blender/jalan.py) |
| `lari(o, p, arah, v, laju=3.0, fase=0.0, panjang=.26, tinggi=.05, **k)` | Lari di tempat p (sudah bergerak menurut waktu). Satu putaran = 4 x panjang. (juga di indonesia-hujan-salju) | [jalan.py:67](../../../../kit/blender/jalan.py) |
| `boneka(p, arah=0)` | Boneka salju bertudung caping. Kembalikan fungsi caping(tinggi, gepeng). (juga di indonesia-hujan-salju) | [jalan.py:72](../../../../kit/blender/jalan.py) |
| `kurva(u, jenis="smooth")` | Hitung 8 kurva easing dari progres u terpotong ke [0.0, 1.0]. | [kamera.py:22](../../../../kit/blender/kamera.py) |
| `getar_bermotivasi(t, jenis="none", t_mulai=0.0, amp=None, dur=None, freq=None)` | Kembalikan (Vector_offset_pos, offset_guling_deg) khusus momen bermotivasi. | [kamera.py:53](../../../../kit/blender/kamera.py) |
| `potong_shot(t, daftar_shot)` | Panggil shot aktif dari daftar [(t0, t1, fn), ...]; jatuh ke shot terakhir jika t >= t1 akhir. | [kamera.py:285](../../../../kit/blender/kamera.py) |
| `rumah_warga(jenis, p, lebar=4.6, arah=0, cat=0, varian=0, dalam=3.0)` | Satu rumah. cat: nomor warna dinding (CAT); varian: warna genteng, pot, dan toren. Kembalikan Empty-nya. | [kampung.py:136](../../../../kit/blender/kampung.py) |
| `salju_ragam(selimut, bahan_salju, tebal=.17)` | Salju tebal untuk atap yang bukan papan genteng: limas joglo, dak, seng, dan terpal. Panggil sesudah bertutup(). | [kampung.py:141](../../../../kit/blender/kampung.py) |
| `gapura(p, nama="GANG MELATI", rt="RT 03 / RW 05", lebar=4.6, arah=0)` | Gapura merah putih di mulut gang. | [kampung.py:151](../../../../kit/blender/kampung.py) |
| `banner(M, lebar=.9, gambar=None, tali_=True, bingkai=False, terang=.10)` | Banner kanal ZTX ALFA (atau gambar lain) sebagai benda di latar. M: letak tengahnya, menghadap -Y. Sengaja kecil dan tidak menyala. | [kampung.py:159](../../../../kit/blender/kampung.py) |
| `perabot_kamar(JX, DY, kasur=True, banner_=True)` | Isi kamar sederhana: sandaran ranjang, guling, nakas, jam, kalender, lemari, rak buku, foto, dan gorden. Semua bahannya berawalan 'prabot' supaya tidak tertutup salju. | [kampung.py:170](../../../../kit/blender/kampung.py) |
| `helm(o, warna="#D8322A")` | Helm setengah muka yang mengikuti kepala tokoh. (juga di indonesia-hujan-salju) | [kendaraan.py:5](../../../../kit/blender/kendaraan.py) |
| `Motor()` | Motor matic yang bisa dinaiki. M = titik tanah di bawah motor. (juga di indonesia-hujan-salju) | [kendaraan.py:11](../../../../kit/blender/kendaraan.py) |
| `mobil(rona=.5, jenuh=1.0, salju_=True, terang=1.0)` | Mobil mungil; rona menggeser warna catnya (0,5 = asli). Kembalikan (empty, daftar roda). (juga di indonesia-hujan-salju) | [kendaraan.py:26](../../../../kit/blender/kendaraan.py) |
| `putar_roda(roda, jarak)` | Memutar roda mobil sesuai jarak tempuh (juga di indonesia-hujan-salju) | [kendaraan.py:44](../../../../kit/blender/kendaraan.py) |
| `Massa(depan=12, belakang=8, kosongkan=1.05, benih=7)` | Kerumunan ringan: patung yang memantul dan bergoyang dengan irama berbeda. sorak 0 = menonton, 1 = melompat. (juga di malam-tahun-baru) | [kerumunan.py:9](../../../../kit/blender/kerumunan.py) |
| `Drone(isi="2027", n=430, pusat=(0, 34, 23), lebar=21, benih=2)` | Ratusan titik cahaya yang naik lalu menyusun angka atau tulisan pendek. (juga di malam-tahun-baru) | [kerumunan.py:51](../../../../kit/blender/kerumunan.py) |
| `anim_efek_darat(efek, t, t_impact, dur=0.78)` | Perbarui cincin kejut & kepulan debu radial sejak t_impact. | [koreografi.py:155](../../../../kit/blender/koreografi.py) |
| `perbarui_susun_stagger(daftar, t)` | Perbarui lokasi, skala, & visibilitas tanpa menyentuh rotation_euler (aman untuk SistemAngin). | [koreografi.py:256](../../../../kit/blender/koreografi.py) |
| `pop_overshoot(obj, t, t_mulai, dur=0.45, skala_akhir=(1.0, 1.0, 1.0), puncak=1.14, hide_sebelum=True)` | Animasi pop-in pegas lembut (0 -> puncak -> 1) untuk badge, label, & papan. | [koreografi.py:306](../../../../kit/blender/koreografi.py) |
| `kurva_tumbuh(curve_obj, t, t_mulai, dur, jenis="ease_out")` | Tumbuhkan objek CURVE Blender (0 -> 1) via bevel_factor_end. | [koreografi.py:330](../../../../kit/blender/koreografi.py) |
| `GarisUkurTitik()` | Garis ukur / batas arsitektural yang tumbuh presisi dari 1 titik asal per segmen arc-length. | [koreografi.py:382](../../../../kit/blender/koreografi.py) |
| `tanah_kota(x, y)` | Tinggi tanah kota: jalan 0, trotoar 0,11 m. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [kota_siang.py:11](../../../../kit/blender/kota_siang.py) |
| `ruang(beku_=False)` | Dapur pagi. Kembalikan fungsi latar(w, v). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [kota_siang.py:16](../../../../kit/blender/kota_siang.py) |
| `rumah_hero(x, y)` | Muka rumah tokoh: pintunya hijau seperti pintu dapur, dan terbuka. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [kota_siang.py:47](../../../../kit/blender/kota_siang.py) |
| `kota(jauh=True, hujan_=1500, benih=4, pohon=True)` | Jalan kota pagi hari yang ramai. Jalannya memanjang ke +Y; trotoar setinggi 0,11 m. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [kota_siang.py:61](../../../../kit/blender/kota_siang.py) |
| `patung_kota(taruh=taruh)` | Warga yang membeku di tengah kegiatannya. Kembalikan daftar (nama, mesh, matriks). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [kota_siang.py:91](../../../../kit/blender/kota_siang.py) |
| `Jala()` | Penampung segi empat berwarna. letak(...) memilih kerangka lokal; semua bentuk sesudahnya ikut kerangka itu. | [kota_udara.py:28](../../../../kit/blender/kota_udara.py) |
| `rumah(J, S, x, y, putar, w, d, lantai, jenis, dinding, genteng, rn, rinci=True, salju=True, jau…)` | Satu rumah di jala J, saljunya di jala S. Mukanya ke -Y sebelum diputar. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [kota_udara.py:83](../../../../kit/blender/kota_udara.py) |
| `ruko(J, S, x, y, putar, warna, rn, w=4.6, d=10.0, lantai=3, salju=True)` | Rumah toko berlantai tiga dengan papan nama berwarna, mukanya ke -Y sebelum diputar. | [kota_udara.py:115](../../../../kit/blender/kota_udara.py) |
| `gedung(J, x, y, w, d, h, warna, rn, salju=True)` | Gedung jauh berjendela banyak, sebagian menyala. | [kota_udara.py:125](../../../../kit/blender/kota_udara.py) |
| `pohon_gumpal(J, x, y, tinggi, rn, salju=True)` | Pohon rindang dari kejauhan: gumpalan daun bergerigi, puncaknya bersalju. | [kota_udara.py:133](../../../../kit/blender/kota_udara.py) |
| `kelapa(J, x, y, tinggi, rn, salju=True)` | Pohon kelapa: pelepahnya melengkung, dan salju menumpuk di punggung daunnya. (juga di habiskan-23-triliun, mancing-tiga-tempat) | [kota_udara.py:141](../../../../kit/blender/kota_udara.py) |
| `mobil_kecil(J, S, x, y, putar, warna, angkot=False, salju=True)` | Mobil atau angkot sederhana untuk dilihat dari atas. Depannya ke -Y. | [kota_udara.py:151](../../../../kit/blender/kota_udara.py) |
| `orang_kecil(J, x, y, rn, z=0.0, t=1.55)` | Warga kecil berkepala bulat, untuk mengisi alun-alun dari kejauhan. | [kota_udara.py:161](../../../../kit/blender/kota_udara.py) |
| `huruf_kota(isi, p, ukuran=9.4, warna="#E5382C", salju=True)` | Huruf raksasa nama kota di atas alas beton, puncaknya bersalju. Kembalikan lebar hurufnya. | [kota_udara.py:168](../../../../kit/blender/kota_udara.py) |
| `masjid(p, k=1.0, kubah="#2FA39A", salju=True)` | Masjid agung: kubah besar, empat kubah kecil, empat menara, dan deretan jendela lengkung. | [kota_udara.py:184](../../../../kit/blender/kota_udara.py) |
| `KeretaLayang(y, z=9.0, x0=-190, x1=190, gerbong=6, salju=True, warna="#E5382C")` | Jalur kereta layang melintang (searah X) dengan rangkaian kereta yang berjalan pelan. | [kota_udara.py:196](../../../../kit/blender/kota_udara.py) |
| `Bendera(p, tinggi=17.0, lebar=6.0)` | Bendera merah putih yang berkibar di tiang tinggi. | [kota_udara.py:215](../../../../kit/blender/kota_udara.py) |
| `gabung(g, nama="kota_pohon_asli")` | Satukan semua isi sebuah Empty menjadi satu jala, supaya bisa dikembarkan banyak tanpa memberatkan. Empty aslinya dihapus. | [kota_udara.py:226](../../../../kit/blender/kota_udara.py) |
| `kota_udara(nama="BEKASI", salju=True, pohon=None, benih=11, y_mulai=35.6, y_huruf=104.0, y_ujung=430…)` | Bangun seluruh kota. lebar(y): setengah lebar yang terlihat kamera di jarak y, supaya yang di luar layar tidak dibuat. | [kota_udara.py:235](../../../../kit/blender/kota_udara.py) |
| `SaljuSekitar(luas=(18, 26, 15), n=2600, besar=(.009, .024), laju=1.15, angin=(.45, .10), benih=5, deka…)` | Butir salju yang selalu mengelilingi kamera tetapi diam terhadap dunia, jadi cocok untuk kamera yang terbang jauh. | [kota_udara.py:310](../../../../kit/blender/kota_udara.py) |
| `Bulu(nama, akar, normal, alir, panjang, m, induk, g, gumpal=16, tarik=0.72, jatuh=0.55, tebal=…)` | Sekumpulan helai pada satu bagian yang kaku. akar, normal, alir (arah sisir), dan panjang sudah dalam ruang bagian itu. | [kucing_bulu.py:35](../../../../kit/blender/kucing_bulu.py) |
| `KucingBulu(nama="persia", mata="#3E9FEA", rapat=1.0, benih=3)` | Kucing Persia berbulu helai sungguhan, mata biru, pose duduk, bulunya bergoyang tertiup angin | [kucing_bulu.py:69](../../../../kit/blender/kucing_bulu.py) |
| `waktu_dunia(t, kunci_laju)` | Waktu dunia dari daftar (detik, laju): 1 normal, 0.15 gerak lambat, 0 berhenti. Laju berubah mulus. | [latar_hidup.py:21](../../../../kit/blender/latar_hidup.py) |
| `kembar(mesh, nama="kembar")` | Salinan ringan: memakai mesh yang sama, jadi ratusan pun tidak memberatkan RAM. | [latar_hidup.py:33](../../../../kit/blender/latar_hidup.py) |
| `Burung(pusat, arah, n=7, sebar=(1.6, 1.2, 0.7), ukuran=0.22, warna="#4A4F58", benih=3)` | Kawanan burung yang melintas sambil mengepak. arah = kecepatan (m/detik). | [latar_hidup.py:45](../../../../kit/blender/latar_hidup.py) |
| `Debu(kotak, n=60, r=0.0035, warna="#FFF3D6", kuat=1.6, benih=5)` | Butir debu di dalam sinar matahari. Memberi rasa udara, terutama di dalam ruangan. | [latar_hidup.py:69](../../../../kit/blender/latar_hidup.py) |
| `Asap(pusat, tinggi=0.35, lebar=0.03, n=3, alfa=0.16, warna="#FFFFFF", laju=0.8, induk=None)` | Uap kopi, asap warung, atau cerobong: pita lembut yang naik dan meliuk. | [latar_hidup.py:87](../../../../kit/blender/latar_hidup.py) |
| `Tirai(p, lebar, tinggi, m, sumbu=(1, 0, 0), kuat=0.05, lipat=5, fase=0.0)` | Tirai atau jemuran yang tertiup angin. p = pojok kiri atas, menggantung ke bawah. | [latar_hidup.py:107](../../../../kit/blender/latar_hidup.py) |
| `Daun(kotak, n=24, ukuran=0.05, warna=("#D9A13B", "#8DB04A", "#C46A35"), angin=(0.35, 0.05), be…)` | Daun atau kertas yang melayang jatuh melintasi tempat. | [latar_hidup.py:128](../../../../kit/blender/latar_hidup.py) |
| `langkah(w, laju=1.0, fase=0.0, panjang=0.2)` | Kaki dan tangan bergantian. Kembalikan (kaki_kiri, kaki_kanan, naik, ayun) untuk Tokoh.atur. | [latar_hidup.py:145](../../../../kit/blender/latar_hidup.py) |
| `turun_pinggul(kaki_kiri, kaki_kanan)` | Berapa pinggul harus turun supaya kedua telapak TokohBulat terjangkau pada langkah lebar (isi ke jongkok). | [latar_hidup.py:155](../../../../kit/blender/latar_hidup.py) |
| `Pejalan(tokoh, mulai, arah, laju=1.0, fase=0.0, **pose)` | Warga yang berjalan di latar. Kecepatan tubuh dicocokkan dengan langkah supaya telapak tidak meluncur. | [latar_hidup.py:163](../../../../kit/blender/latar_hidup.py) |
| `lampu_gantung(a, b, n=9, turun=.35, energi=5, warna=("#FFC46B",), jarak_lampu=3)` | Kabel melengkung dengan bohlam. Tiap jarak_lampu bohlam ada satu sumber cahaya sungguhan. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:12](../../../../kit/blender/malam.py) |
| `jagung(M, gosong=.12, benih=1, kulit=True)` | Tongkol jagung: butir satu per satu, sebagian kecoklatan, dengan kulit hijau yang disibak jadi pegangan. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:23](../../../../kit/blender/malam.py) |
| `panggangan(p, arah=0, n=3, gosong=.12)` | Panggangan arang rendah khas halaman rumah. Kembalikan (empty, daftar bara, lampu bara, daftar jagung). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:45](../../../../kit/blender/malam.py) |
| `kampung_jauh(y=11, n=15, benih=3, lebar=26)` | Deret rumah tetangga di kejauhan: siluet atap, jendela menyala, antena, tandon air. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:82](../../../../kit/blender/malam.py) |
| `tiang_listrik(p, ke=None)` | Tiang listrik beton dan kabelnya (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:95](../../../../kit/blender/malam.py) |
| `bahan_kilau(nama="kilau")` | Pancaran warna per titik; alfa titik menjadi tembus pandang. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:102](../../../../kit/blender/malam.py) |
| `Mekar(pusat, t0, warna=("#FF4A3D",), jari=6.0, n=150, lama=2.6, jenis="bola", benih=1, tebal=.0…)` | Bunga api di langit. warna: satu atau beberapa hex; jenis: bola, cincin, jurai (menjuntai seperti dahan), inti (dua lapis). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:112](../../../../kit/blender/malam.py) |
| `AsapLangit(tempat, warna="#6E7FA8", jari=3.0, alfa=.10, benih=2)` | Asap tipis bekas kembang api: cakram lembut yang menangkap warna ledakan. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:150](../../../../kit/blender/malam.py) |
| `AsapHalus(pusat, tinggi=1.5, n=26, jari=.19, alfa=.10, warna="#C4CEEA", laju=.22, benih=4)` | Asap tipis yang mengembang sambil naik: banyak cakram lembut menghadap kamera, tanpa tepi yang terlihat. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:166](../../../../kit/blender/malam.py) |
| `kucing_pita(nama="tetangga", rapat=1.0)` | Kucing Persia putih tetangga dengan pita merah di dahi. Kembalikan (kucing, pita). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [malam.py:183](../../../../kit/blender/malam.py) |
| `nilai(x, v)` | Titik kamera: nilai tetap atau fungsi waktu (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:23](../../../../kit/blender/panggung.py) |
| `syuting(T0, T1, S, getar=(), goyang=.006, lensa=35, isi=6.0)` | S: (mulai, lensa, bukaan, mata0, mata1, lihat0, lihat1, fokus, (guling0, guling1), cara). Waktu = detik video. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:26](../../../../kit/blender/panggung.py) |
| `cek(T0, pot, tokoh, wajah=(), sambung=(), lompat=(), boleh=(), muncul=(), abaikan=())` | Maksud adegan untuk periksa_frame.py, ditulis dalam detik video. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:46](../../../../kit/blender/panggung.py) |
| `kedip(v, *saat, lama=.11)` | Nilai kedip mata pada detik-detik yang disebut (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:52](../../../../kit/blender/panggung.py) |
| `rupa(v, *K, lama=.16)` | Ekspresi menurut waktu: (detik, nama). Peralihannya halus. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:56](../../../../kit/blender/panggung.py) |
| `berjalan(o, lok, arah, fase, laju=1.0, ayun=1.0, panjang=.2, **pose)` | Langkah kaki penuh. fase dalam putaran langkah; jarak per putaran = 4 x panjang. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:64](../../../../kit/blender/panggung.py) |
| `Jalur(*titik, p=.22, tinggi=lambda x, y: 0.0, cara=None)` | Lintasan berjalan tanpa telapak meluncur. titik: (detik, x, y[, arah saat diam]). Kaki selalu mulai dan berakhir rapat. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:71](../../../../kit/blender/panggung.py) |
| `gerak(o, J, v, kiri=None, kanan=None, ayun=1.0, miring=5, arah=0, naik=0, **k)` | Gerakkan tokoh sepanjang Jalur. kiri/kanan: titik lokal (x, y, z) terhadap tokoh, atau None untuk ayunan biasa. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:93](../../../../kit/blender/panggung.py) |
| `loncat(v, t0, t1, a, b, tinggi=.07)` | Pindah tempat dengan satu loncatan kecil: telapak tidak pernah bergeser di lantai. Kembalikan letak. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:102](../../../../kit/blender/panggung.py) |
| `tampak(g, ya)` | Tampilkan atau sembunyikan sebuah Empty beserta isinya. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:107](../../../../kit/blender/panggung.py) |
| `campur_titik(a, b, u)` | Titik di antara dua titik (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:112](../../../../kit/blender/panggung.py) |
| `Butir(n, r=.03, warna="#4FC3F0", pasang=True, nyala=0.0, tepi=1.16, nama="molekul")` | Banyak bola kecil bergaris tepi. pasang=True: molekul udara dua atom (O2). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:121](../../../../kit/blender/panggung.py) |
| `gelembung(nama="gelembung", warna="#BDEBFF")` | Bola udara tembus pandang: tengahnya bening, tepinya terlihat. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:139](../../../../kit/blender/panggung.py) |
| `Hujan(kotak_=((-3.4, -4.5, .15), (3.4, 11, 4.4)), n=1500, benih=4, r=.0105, hindar=())` | Tetes hujan yang menggantung. `sibak` menggeser tetes yang kena badan; `perbarui(w)` menjatuhkannya. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:149](../../../../kit/blender/panggung.py) |
| `payung(M, warna="#F2C14E")` | F2C14E"): (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:176](../../../../kit/blender/panggung.py) |
| `Jam(M, r=.21)` | Jam dinding dengan jarum detik yang berdetak menurut waktu dunia. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:186](../../../../kit/blender/panggung.py) |
| `bingkai(p, w, h, warna, rot=0, isi=0)` | Gambar berbingkai di dinding: bukit, matahari, atau ikan sederhana. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:199](../../../../kit/blender/panggung.py) |
| `Cipratan(putar=0, benih=5)` | Kopi cair dari metaball: lembaran melengkung yang tepinya pecah menjadi butir. putar: arah semburan (derajat). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:208](../../../../kit/blender/panggung.py) |
| `cangkir(m, isi=True)` | Cangkir berisi kopi (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [panggung.py:232](../../../../kit/blender/panggung.py) |
| `Redup(o)` | Memadamkan seluruh dunia, menyisakan mata tokoh. u: 0 terang, 1 gelap. (juga di hentikan-waktu) | [panggung.py:243](../../../../kit/blender/panggung.py) |
| `tirai_gelap(a, b, lapis=(.22, .30, .45, .985))` | Kotak gelap bertepi lembut: tempat yang tidak punya foton. (juga di hentikan-waktu) | [panggung.py:260](../../../../kit/blender/panggung.py) |
| `Lintasan(*q, aman=True)` | Kurva mulus lewat titik (detik, nilai[, laju]) untuk kamera yang terbang panjang. Isian ketiga = laju di titik itu; nol = berhenti tanpa memantul. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [panggung.py:268](../../../../kit/blender/panggung.py) |
| `arah_ke(tengok, angguk)` | Arah pandang dari derajat: tengok 0 = ke +Y, positif ke kiri; angguk positif ke atas. (juga di malam-tahun-baru) | [panggung.py:285](../../../../kit/blender/panggung.py) |
| `kucing(jenis="persia", nama=None, dengan_pita=True, rapat=1.0)` | persia: bulu tebal sungguhan, mata biru, pita merah di dahi. putih: bulat bergaris tepi, lebih ringan. | [pemeran.py:172](../../../../kit/blender/pemeran.py) |
| `pita(k, warna="#E2202C")` | Pita di dahi kucing Persia: tali melingkari kepala dan simpul kupu-kupu di atas dahi. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [pemeran.py:183](../../../../kit/blender/pemeran.py) |
| `ransel(o, warna="#2F6FD1", matras="#E8743B")` | Tas gunung di punggung, tali bahu, dan tali dada dengan gesper peluit. | [pendaki.py:25](../../../../kit/blender/pendaki.py) |
| `sepatu(o, warna="#7A4B2C", tali_=MERAH, simpul=True)` | Sepatu gunung: badan kulit, sol gelap bergerigi, kerah empuk, dan tali bersilang. | [pendaki.py:56](../../../../kit/blender/pendaki.py) |
| `kupluk(o, warna="#C8443B", lis="#F3E3C2")` | Topi rajut dengan bola di puncaknya. | [pendaki.py:78](../../../../kit/blender/pendaki.py) |
| `topi_rimba(o, warna="#A98B5B", pita="#5A3A22")` | Topi bertepi lebar untuk pendaki siang hari. | [pendaki.py:83](../../../../kit/blender/pendaki.py) |
| `penutup_leher(o, m)` | Kain tabung (buff) di leher. | [pendaki.py:88](../../../../kit/blender/pendaki.py) |
| `perlengkapan(o, botol="#5AA9DA", tudung="#C98F12")` | Botol minum, karabiner, dan tudung jaket yang menggantung di belakang leher. | [pendaki.py:101](../../../../kit/blender/pendaki.py) |
| `Tongkat(warna="#E8743B")` | Tongkat gunung yang mengikuti tangan. atur(tangan, tanah): titik genggam dan titik ujung bawah. | [pendaki.py:106](../../../../kit/blender/pendaki.py) |
| `pendaki_utama(nama="hero")` | Tokoh utama saat mendaki. Penutup lehernya batik parang, jadi masih orang yang sama. | [pendaki.py:125](../../../../kit/blender/pendaki.py) |
| `teman(i, nama=None)` | Empat teman serombongan. Warna jaketnya jauh dari kuning supaya tokoh utama selalu menonjol. | [pendaki.py:130](../../../../kit/blender/pendaki.py) |
| `bahan_kelap(nama="bohlam-angka")` | Bohlam yang menyala bergiliran: warna titik R = giliran, simpul 'waktu' diubah tiap frame. (juga di malam-tahun-baru) | [pesta.py:45](../../../../kit/blender/pesta.py) |
| `AngkaLampu(isi, pusat, em, jarak=.155)` | Angka raksasa gaya papan lampu pasar malam: bingkai emas, muka merah, bohlam berkelip. Tiap angka bisa digerakkan sendiri. (juga di malam-tahun-baru) | [pesta.py:55](../../../../kit/blender/pesta.py) |
| `kolam_cahaya(daftar, nama="kolam_cahaya")` | Genangan cahaya lembut di tanah: (x, y, z, jari, warna, kuat). Jauh lebih ringan daripada ratusan lampu sungguhan. (juga di malam-tahun-baru) | [pesta.py:90](../../../../kit/blender/pesta.py) |
| `dunia_malam(benih=6)` | Lautan rumah kecil, jalan berlampu, alun-alun dengan tugu, dan gedung kota di cakrawala. Semuanya jala gabungan supaya ringan. (juga di malam-tahun-baru) | [pesta.py:102](../../../../kit/blender/pesta.py) |
| `jalan_pesta(y0=-7.4, n=8, KL=None)` | Jalan kampung berhias dari alun-alun ke halaman tokoh: rumah berderet, lampu gantung, umbul-umbul. (juga di malam-tahun-baru) | [pesta.py:141](../../../../kit/blender/pesta.py) |
| `PercikTerbang(jalur, t0, t1, n=420, benih=9)` | Bara dan kilau yang menggantung di sepanjang lintasan. Karena kamera melesat, blur gerak mengubahnya jadi garis kecepatan. (juga di malam-tahun-baru) | [pesta.py:159](../../../../kit/blender/pesta.py) |
| `Kertas(asal, n=46, t0=2.62, benih=3, naik=False)` | Kertas warna yang tersapu angin kamera: melesat melewati tokoh, melambat, lalu jatuh berputar. (juga di malam-tahun-baru) | [pesta.py:170](../../../../kit/blender/pesta.py) |
| `pesta(daftar, benih=70)` | Banyak kembang api sekaligus, tanpa lampu. daftar: (detik, x, y, z, jari, warna, jenis, jumlah, tebal, naik). (juga di malam-tahun-baru) | [pesta.py:186](../../../../kit/blender/pesta.py) |
| `bahan_emisi_hd(dasar_mod, dir_spr, nama, berkas, kuat=0.96, transparan=False)` | Bahan gambar yang menyala sendiri, untuk layar dan spanduk | [properti_hd.py:18](../../../../kit/blender/properti_hd.py) |
| `bidang_cetak_hd(dasar_mod, dir_spr, nama, berkas, w, h, p=(0, 0, 0), rot=(0, 0, 0), nyala=0.96, transpara…)` | Bidang datar bergambar tajam, untuk poster, layar, dan papan | [properti_hd.py:44](../../../../kit/blender/properti_hd.py) |
| `silinder_uv(dasar_mod, nama, r, z0, z1, seg, mat, induk=None)` | Tabung dengan UV supaya gambarnya melingkar rapi | [properti_hd.py:64](../../../../kit/blender/properti_hd.py) |
| `bahan_hazard_silinder(dasar_mod, dir_bot, nama="hazard-hd", ulang_x=4.0)` | Garis bahaya kuning hitam yang melingkari tabung | [properti_hd.py:87](../../../../kit/blender/properti_hd.py) |
| `pot_tanaman_terakota(dasar_mod, rig_mod, lok, me_semak, skala=1.0, idx=0)` | Pot terakota berisi semak untuk plaza | [properti_hd.py:111](../../../../kit/blender/properti_hd.py) |
| `gedung_hd(dasar_mod, lok, w, d, h, lantai, warna_dinding, warna_aksen, benih=1)` | Gedung latar detail ala @GarisPustaka: dinding bertekstur, lis lantai, shutter biru, balkon besi, & atap genteng. | [properti_hd.py:123](../../../../kit/blender/properti_hd.py) |
| `truss_panggung_x(dasar_mod, x_kiri=-3.1, x_kanan=3.1, y=2.85, z_bawah=-0.55, z_atas=5.12, lampu_sorot=True)` | Struktur truss panggung baja diagonal X-brace + opsi 4 lampu sorot par-can. | [properti_hd.py:154](../../../../kit/blender/properti_hd.py) |
| `panel_generator_hd(dasar_mod, lok=(-2.25, 2.15, 0.42), target_kabel=None)` | Box generator/panel kontrol panggung dengan bezel logam, LED bar, e-stop, kenop, kisi, & kabel daya. | [properti_hd.py:190](../../../../kit/blender/properti_hd.py) |
| `stanchion_pembatas(dasar_mod, daftar_x=(-3.6, -1.8, 0.0, 1.8, 3.6), y=-2.55, z_lantai=-0.55)` | Tiang pembatas antrean dengan tali | [properti_hd.py:221](../../../../kit/blender/properti_hd.py) |
| `bendera_segitiga_berangin(dasar_mod, angin, p1, p2, jumlah=12)` | Umbul-umbul bendera segitiga yang tertiup angin | [properti_hd.py:235](../../../../kit/blender/properti_hd.py) |
| `rumahku(luar=True, kasur=True, kipas=True, plafon=True, salju_=1.0)` | Kamar tokoh, halamannya, dan kampung di sekelilingnya. (juga di indonesia-hujan-salju) | [rumahku.py:8](../../../../kit/blender/rumahku.py) |
| `bahan_salju(nama="salju", warna=PUTIH_SALJU, kasar=.62)` | Bahan salju lembut yang sedikit tembus cahaya (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:10](../../../../kit/blender/salju.py) |
| `bahan_es(nama="es", warna="#CFE8F7", alfa=.75)` | CFE8F7", alfa=.75): (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:17](../../../../kit/blender/salju.py) |
| `selimuti(jumlah=1.0, kecuali=())` | Tambahkan salju ke semua bahan: permukaan yang menghadap ke atas memutih, tepinya tidak rata. Kembalikan simpul pengatur (0 bersih, 1 penuh). (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:24](../../../../kit/blender/salju.py) |
| `selimut(o, tebal=.13, lebih=.05, benih=0, bagi=.16, nama="salju_atap")` | Lapisan salju montok di atas benda berbentuk papan (atap, pagar, meja, mobil). Tepinya membulat dan sedikit menggantung. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:49](../../../../kit/blender/salju.py) |
| `es_gantung(a, b, n=14, panjang=(.10, .34), benih=1, nama="es_gantung")` | Deret es runcing yang menggantung dari tritisan. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:58](../../../../kit/blender/salju.py) |
| `PecahEs(titik, benih=4)` | Pecahan es yang menusuk naik dari lantai, menyusul arah rambatan. titik: [(x, y, detik muncul, tinggi)]. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:65](../../../../kit/blender/salju.py) |
| `gundukan(p, jari=(.6, .5), tinggi=.18, benih=0, nama="salju_gundukan")` | Tumpukan salju kecil di tanah atau di atas benda. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:79](../../../../kit/blender/salju.py) |
| `hamparan(x0, x1, y0, y1, z=0.0, tebal=.07, benih=1, lubang=(), bagi=.30, nama="salju_tanah")` | Lapisan salju di tanah yang bergelombang lembut. lubang: [(x, y, jari)] tempat saljunya menipis (jejak, jalan yang diinjak). (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:86](../../../../kit/blender/salju.py) |
| `bertutup(awalan=("kotak",), bahan_nama="clay_roof", tebal=.15, benih=0)` | Beri selimut salju pada semua atap genteng yang sudah ada di adegan. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:94](../../../../kit/blender/salju.py) |
| `HujanSalju(kotak_=((-7, -4, 0), (7, 14, 7)), n=1300, laju=1.15, besar=(.008, .020), angin=(.35, .05)…)` | Butir salju yang turun sambil bergoyang. Satu jala gabungan; selalu mengisi kotak di sekitar kamera. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:101](../../../../kit/blender/salju.py) |
| `Napas(n=9, warna="#F4F9FF", alfa=.24, benih=1)` | Kepulan napas dingin: tiap embusan keluar dari mulut, mengembang, lalu hilang. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:115](../../../../kit/blender/salju.py) |
| `bahan_embun(nama, pusat, warna="#E8F5FF", skala=7.0)` | Kristal es bercabang yang merambat dari satu titik dunia. Kembalikan (bahan, fungsi jari-jari). (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:134](../../../../kit/blender/salju.py) |
| `ringankan(o, sisa=.14, blok=60)` | Buang sebagian besar daun pohon foto yang sangat berat (lihat catatan di pembuka malam-tahun-baru). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [salju.py:150](../../../../kit/blender/salju.py) |
| `pohon_mangga(p, tinggi=4.7, putar=30, benih=2, buah=16, salju_=True)` | Pohon mangga rimbun buatan sendiri: tajuk bulat berlapis daun panjang, buah bertangkai, dan salju di puncak tiap gumpal. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:160](../../../../kit/blender/salju.py) |
| `jejak(titik, z=.088, langkah=.34, nama="salju_jejak")` | Bekas sandal di salju sepanjang garis patah. (juga di indonesia-hujan-salju, tertinggal-di-gunung) | [salju.py:188](../../../../kit/blender/salju.py) |
| `Isyarat(nama)` | Isyarat tangan bulat: jari keluar hanya saat menunjuk, mengacung, atau menghitung | [tangan.py:28](../../../../kit/blender/tangan.py) |
| `tunjuk(P, sisi, sasaran, u=1.0, jauh=.485)` | Arahkan telunjuk ke titik dunia. jauh: jarak tangan dari bahu (paling jauh 0,50). | [tangan.py:38](../../../../kit/blender/tangan.py) |
| `taruh(a, p, putar=0, nm="benda", **k)` | Memuat aset lalu menaruhnya dengan nama (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:6](../../../../kit/blender/tempat.py) |
| `lebar_lampu(o, w)` | Mengubah warna lampu (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:12](../../../../kit/blender/tempat.py) |
| `halaman(sepeda=True, panggang=True, gosong=.12, bara=True)` | Halaman rumah malam hari. Kembalikan namespace: panggangan, jagung, lampu bara, asap. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:16](../../../../kit/blender/tempat.py) |
| `Latar(T0, T1, kotak_=((-9, 25, 9), (9, 33, 16)), jarak=.95, jari=(2.2, 3.6), benih=1, mulai_=-.…)` | Kembang api kecil di kejauhan yang muncul bergiliran selama adegan. Hanya beberapa buah yang dibuat ulang tiap kali. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:42](../../../../kit/blender/tempat.py) |
| `Semburan(n=90, umur=.16, jenis="kawat", warna=("#FFE08A", "#FFB43C", "#FFFFFF"), kuat=1.0, tebal=.…)` | Percik cahaya berumur pendek yang lahir terus-menerus. jenis: kawat (memancar ke segala arah) atau pancur (menyembur ke atas). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:59](../../../../kit/blender/tempat.py) |
| `riak_cahaya(v, benih=0)` | Kedipan cahaya api (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:84](../../../../kit/blender/tempat.py) |
| `Kawat(panjang=.30)` | Kembang api kawat yang sudah menyala di tangan: ujungnya merayap turun, lalu padam dan menyisakan kawat hangus. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:87](../../../../kit/blender/tempat.py) |
| `Pancur(p, tinggi=.80)` | Air mancur cahaya setinggi pinggang di tanah, dengan lampu yang berkedip mengikuti semburannya. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:102](../../../../kit/blender/tempat.py) |
| `Sepeda()` | Sepeda yang benar-benar dikayuh: roda, pedal, setang, dan kaki pengendara mengikuti jarak yang ditempuh. Menghadap -Y seperti tokoh. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:114](../../../../kit/blender/tempat.py) |
| `umbul(a, b, n=14, turun=.35)` | Bendera segitiga warna-warni yang melambai. Kembalikan fungsi perbarui(v). (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:149](../../../../kit/blender/tempat.py) |
| `pantul(o)` | Kilau kembang api yang terpantul di pupil: titik warna kecil yang mekar bergiliran. (juga di indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung) | [tempat.py:159](../../../../kit/blender/tempat.py) |
| `rebahkan(o, L, kulit="#F6DDC0")` | Panggil sesudah atur(). L memutar seluruh tubuh yang berdiri di titik nol; L=None mengembalikan ke posisi berdiri. | [tidur.py:15](../../../../kit/blender/tidur.py) |
| `Selimut(bahan_, x=-1.52, y0=.50, y1=1.075, alas=.55, setengah=.655)` | Selimut yang terlalu pendek, jadi kakinya menyembul. x: tengah badan; y0 sampai y1: ujung kaki sampai dada; alas: tinggi kasur. | [tidur.py:32](../../../../kit/blender/tidur.py) |
| `campur(a, b, u)` | Peralihan halus antara dua ekspresi (nama atau hasil campur sebelumnya). | [tokoh_bulat.py:34](../../../../kit/blender/tokoh_bulat.py) |
| `bahan_pola(nama, dasar, garis=None, jarak=0.05, tebal=0.3, jenis="garis", garis2=None, kasar=0.8, an…)` | Kain bermotif. Motif mengikuti atribut 'pola' (u, v dalam meter), jadi ikut meliuk bersama lengan dan kaki. | [tokoh_bulat.py:57](../../../../kit/blender/tokoh_bulat.py) |
| `garis_tepi(o, tebal=0.013)` | Garis tepi tebal: selubung sedikit lebih besar yang hanya terlihat sisi dalamnya. Tidak membuat bayangan. | [tokoh_bulat.py:153](../../../../kit/blender/tokoh_bulat.py) |
| `TokohBulat(nama="tokoh", kulit="#F6DDC0", rambut="#1E1719", gaya_rambut="acak", baju=None, celana=No…)` | Dasar semua tokoh 3D Real Setup 1: kepala besar, garis tepi tebal, ekspresi halus, tangan mengikuti titik | [tokoh_bulat.py:256](../../../../kit/blender/tokoh_bulat.py) |
| `beku(o, nama=None, buang=True)` | Jadikan tokoh pada posenya sekarang sebuah patung ringan: (mesh badan, mesh garis tepi). | [tokoh_bulat.py:753](../../../../kit/blender/tokoh_bulat.py) |
| `patung(jala, M=Matrix(), nama="patung")` | Taruh hasil beku() di dunia. Kembalikan Empty yang bisa dipindah. | [tokoh_bulat.py:800](../../../../kit/blender/tokoh_bulat.py) |

## Bunyi: kit/audio

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `e(*q, **k)` | Satu bunyi: e(detik, klip, peran, kiri-kanan -1 sampai 1, nama). geser_db mengeraskan atau memelankannya. | [bank_bunyi.py:47](../../../../kit/audio/bank_bunyi.py) |
| `jaga_kata(sisa=5.0, paling=10.0)` | Kecilkan efek dan latar hanya selama kata yang tertutup, sampai kata itu minimal `sisa` dB lebih keras di pita bicara. | [bank_bunyi.py:52](../../../../kit/audio/bank_bunyi.py) |
| `selesai(jaga=2)` | Menjaga kata narator, mencampur, mengukur, lalu menulis assets/suara.wav. jaga=0 kalau tidak ada narator. | [bank_bunyi.py:61](../../../../kit/audio/bank_bunyi.py) |
| `a(path, rate=1.0, potong=None)` | Klip dari perpustakaan CC0. Cari namanya dengan kit/audio/cari_sfx.py. | [bank_bunyi.py:68](../../../../kit/audio/bank_bunyi.py) |
| `wkt(d)` | Sumbu waktu sepanjang d detik. | [bank_bunyi.py:78](../../../../kit/audio/bank_bunyi.py) |
| `st(x)` | Mono menjadi stereo. | [bank_bunyi.py:83](../../../../kit/audio/bank_bunyi.py) |
| `bising(d, lo, hi)` | Desau acak di antara dua nada, bahan dasar angin, air, dan gesekan. | [bank_bunyi.py:93](../../../../kit/audio/bank_bunyi.py) |
| `pop(i=0)` | Gelembung pecah: mata terbelalak, label muncul, menghitung. i menaikkan nadanya. | [bank_bunyi.py:99](../../../../kit/audio/bank_bunyi.py) |
| `wus(k="s")` | Kain atau angin lewat. s pendek, c cepat, b besar untuk kamera melesat, p pindah gambar. | [bank_bunyi.py:104](../../../../kit/audio/bank_bunyi.py) |
| `gedebuk(r=1.0)` | Mendarat atau menghantam tanah. r di bawah 1 = lebih berat. | [bank_bunyi.py:109](../../../../kit/audio/bank_bunyi.py) |
| `tetes(r=1.0)` | Satu tetes air. | [bank_bunyi.py:114](../../../../kit/audio/bank_bunyi.py) |
| `burung(i)` | Kicau burung, i = 1 sampai 4. | [bank_bunyi.py:119](../../../../kit/audio/bank_bunyi.py) |
| `eong(r=1.0)` | Kucing mengeong. r di atas 1 = lebih kecil dan lucu. | [bank_bunyi.py:124](../../../../kit/audio/bank_bunyi.py) |
| `napas(d, naik)` | Tarikan (naik=True) atau embusan napas. | [bank_bunyi.py:130](../../../../kit/audio/bank_bunyi.py) |
| `teriak(d, r=1.0)` | Teriakan "aaa" buatan. r mengatur tinggi suaranya. | [bank_bunyi.py:135](../../../../kit/audio/bank_bunyi.py) |
| `dengkur(d)` | Orang atau kucing mendengkur. | [bank_bunyi.py:140](../../../../kit/audio/bank_bunyi.py) |
| `kerucuk(d=.75)` | Perut keroncongan. | [bank_bunyi.py:145](../../../../kit/audio/bank_bunyi.py) |
| `gigi(d=.6)` | Gigi gemeretuk kedinginan. | [bank_bunyi.py:150](../../../../kit/audio/bank_bunyi.py) |
| `detak_jantung()` | Satu detak jantung, dug-dug. | [bank_bunyi.py:155](../../../../kit/audio/bank_bunyi.py) |
| `seret(d=.45)` | Kaki atau sandal diseret, berhenti mendadak. | [bank_bunyi.py:160](../../../../kit/audio/bank_bunyi.py) |
| `kriuk()` | Gigitan renyah: jagung bakar, kerupuk. | [bank_bunyi.py:165](../../../../kit/audio/bank_bunyi.py) |
| `massa(d, riang=.3, benih=1, tinggi=1.0)` | Riuh orang banyak: puluhan suara vokal acak. riang 0 = bergumam, 1 = bersorak. | [bank_bunyi.py:170](../../../../kit/audio/bank_bunyi.py) |
| `hitungan(i)` | Ribuan orang meneriakkan satu suku kata bersama, misalnya hitung mundur. | [bank_bunyi.py:178](../../../../kit/audio/bank_bunyi.py) |
| `detik(nada=2100, d=.07)` | Satu detak jam dinding. | [bank_bunyi.py:186](../../../../kit/audio/bank_bunyi.py) |
| `ting(f=1760, d=1.1, k=5)` | Denting bening. f nadanya, d panjangnya. | [bank_bunyi.py:191](../../../../kit/audio/bank_bunyi.py) |
| `cetrek()` | Sakelar atau pemantik kompor. | [bank_bunyi.py:196](../../../../kit/audio/bank_bunyi.py) |
| `cekrek()` | Kamera memotret. | [bank_bunyi.py:201](../../../../kit/audio/bank_bunyi.py) |
| `logam(d=.8)` | Benda logam jatuh atau terpukul. | [bank_bunyi.py:206](../../../../kit/audio/bank_bunyi.py) |
| `derit(d=.5)` | Derit tinggi: engsel, sepeda tua, rem. | [bank_bunyi.py:211](../../../../kit/audio/bank_bunyi.py) |
| `kriet(d=.8, f0=95)` | Kayu berderit: gesekan tersendat yang nadanya merayap naik. | [bank_bunyi.py:216](../../../../kit/audio/bank_bunyi.py) |
| `tarik(d=.42, f0=240)` | Ritsleting, tali, atau kain ditarik. | [bank_bunyi.py:221](../../../../kit/audio/bank_bunyi.py) |
| `api(d)` | Nyala api kecil yang terus berdesis. | [bank_bunyi.py:226](../../../../kit/audio/bank_bunyi.py) |
| `bara(d)` | Arang membara dengan letupan kecil. | [bank_bunyi.py:231](../../../../kit/audio/bank_bunyi.py) |
| `siram(d=1.6)` | Air disiram ke bara: desis besar yang menipis. | [bank_bunyi.py:238](../../../../kit/audio/bank_bunyi.py) |
| `desis(d)` | Desis halus panjang: air mendidih, gas, hujan tipis. | [bank_bunyi.py:243](../../../../kit/audio/bank_bunyi.py) |
| `pasir(d)` | Pasir mengalir, misalnya jam pasir. | [bank_bunyi.py:248](../../../../kit/audio/bank_bunyi.py) |
| `setrum(d=.5)` | Korsleting listrik. | [bank_bunyi.py:253](../../../../kit/audio/bank_bunyi.py) |
| `mati(d=.9)` | Listrik padam: dengung yang turun lalu hilang. | [bank_bunyi.py:258](../../../../kit/audio/bank_bunyi.py) |
| `nada_telepon(k, d=.13)` | Tombol telepon ditekan. k "1" atau "5". | [bank_bunyi.py:263](../../../../kit/audio/bank_bunyi.py) |
| `putus(d=.5)` | Nada sibuk, sambungan gagal. | [bank_bunyi.py:268](../../../../kit/audio/bank_bunyi.py) |
| `terompet(f=392, d=.55)` | Terompet kertas. | [bank_bunyi.py:273](../../../../kit/audio/bank_bunyi.py) |
| `bel(d=.9)` | Bel sepeda. | [bank_bunyi.py:278](../../../../kit/audio/bank_bunyi.py) |
| `mesin(d, f=62)` | Mesin motor atau mobil menyala. f di atas 62 = lebih kencang. | [bank_bunyi.py:284](../../../../kit/audio/bank_bunyi.py) |
| `klakson(f=430, d=.35)` | Klakson. f mengatur tingginya. | [bank_bunyi.py:289](../../../../kit/audio/bank_bunyi.py) |
| `selip(d=.7)` | Ban selip di aspal licin. | [bank_bunyi.py:294](../../../../kit/audio/bank_bunyi.py) |
| `rantai(d)` | Rantai sepeda dikayuh. | [bank_bunyi.py:299](../../../../kit/audio/bank_bunyi.py) |
| `angin(d, siul=.3, benih=2)` | Angin dingin yang naik turun, dengan siulan tipis di celah. | [bank_bunyi.py:305](../../../../kit/audio/bank_bunyi.py) |
| `deru(d, benih=6)` | Deru besar: angin kencang atau air terjun. | [bank_bunyi.py:310](../../../../kit/audio/bank_bunyi.py) |
| `sungai(d, benih=4)` | Air sungai mengalir di batu. (juga di habiskan-23-triliun, mancing-tiga-tempat) | [bank_bunyi.py:315](../../../../kit/audio/bank_bunyi.py) |
| `jangkrik(d, benih=5)` | Jangkrik hutan yang rapat. | [bank_bunyi.py:320](../../../../kit/audio/bank_bunyi.py) |
| `jangkrik_kampung(d)` | Jangkrik kampung yang berselang-seling. | [bank_bunyi.py:325](../../../../kit/audio/bank_bunyi.py) |
| `daun_(d=.20, benih=0)` | Gemeresik daun. benih mengubah bunyinya. | [bank_bunyi.py:332](../../../../kit/audio/bank_bunyi.py) |
| `tanah(i=0)` | Satu langkah di tanah. i mengubah bunyinya. | [bank_bunyi.py:337](../../../../kit/audio/bank_bunyi.py) |
| `geram(d=1.1)` | Geraman rendah binatang besar. | [bank_bunyi.py:342](../../../../kit/audio/bank_bunyi.py) |
| `kepak(d=.9, laju=13)` | Burung terbang mendadak. | [bank_bunyi.py:347](../../../../kit/audio/bank_bunyi.py) |
| `gemuruh(d)` | Gemuruh rendah yang menegangkan, misalnya guntur jauh. | [bank_bunyi.py:352](../../../../kit/audio/bank_bunyi.py) |
| `derak(i=0, d=.17)` | Satu langkah di salju: butiran yang remuk. | [bank_bunyi.py:358](../../../../kit/audio/bank_bunyi.py) |
| `es_tumbuh(d=1.1, n=90, benih=5)` | Kristal es menjalar: letupan kecil bernada kaca yang makin rapat. | [bank_bunyi.py:365](../../../../kit/audio/bank_bunyi.py) |
| `retak(i=0)` | Es, kaca, atau kayu retak. i mengubah bunyinya. | [bank_bunyi.py:372](../../../../kit/audio/bank_bunyi.py) |
| `bruk(d=1.0, berat=1.0)` | Tumpukan berat ambruk: atap, salju, dahan. | [bank_bunyi.py:377](../../../../kit/audio/bank_bunyi.py) |
| `peluit(d=.30, f=2950)` | Tiupan peluit kacang yang bergetar. | [bank_bunyi.py:383](../../../../kit/audio/bank_bunyi.py) |
| `gema(x, n=3, jeda=.30, k=.42)` | Bunyi apa pun dipantulkan gunung: n gema berjarak jeda detik. | [bank_bunyi.py:388](../../../../kit/audio/bank_bunyi.py) |
| `ledak(dekat=1.0, d=2.6, i=0)` | Ledakan di langit. dekat 0 = gemuruh jauh yang redup, 1 = tepat di atas kepala dengan gemeretak. | [bank_bunyi.py:394](../../../../kit/audio/bank_bunyi.py) |
| `desis_kawat(d)` | Kembang api kawat yang menyala. | [bank_bunyi.py:404](../../../../kit/audio/bank_bunyi.py) |
| `pancuran(d)` | Kembang api air mancur. | [bank_bunyi.py:411](../../../../kit/audio/bank_bunyi.py) |
| `siulan(i, d=.78)` | Kembang api melesat naik: siulan menanjak lalu menipis sebelum ledakan. | [bank_bunyi.py:416](../../../../kit/audio/bank_bunyi.py) |
| `hentak(d=.60)` | Hentakan bas pendek: pembuka video dan kejutan. | [bank_bunyi.py:423](../../../../kit/audio/bank_bunyi.py) |
| `gemerlap(d=2.2, n=34)` | Denting acak berhamburan: indah, ajaib, lega. | [bank_bunyi.py:428](../../../../kit/audio/bank_bunyi.py) |
| `kilat(f=1)` | Kilatan cahaya atau benda berkilau. | [bank_bunyi.py:435](../../../../kit/audio/bank_bunyi.py) |
| `cincin_naik(n=5, f=784)` | Nada naik berurutan: berhasil, gratis, ketemu. | [bank_bunyi.py:440](../../../../kit/audio/bank_bunyi.py) |
| `dengung(d, f=110)` | Dengung misterius yang mengambang. | [bank_bunyi.py:445](../../../../kit/audio/bank_bunyi.py) |
| `dengung_drone(d)` | Dengung kawanan drone. | [bank_bunyi.py:450](../../../../kit/audio/bank_bunyi.py) |
| `dengung_drone_jauh(d)` | Dengung drone dari jauh. | [bank_bunyi.py:455](../../../../kit/audio/bank_bunyi.py) |
| `tukik(d=1.40)` | Kamera menukik dari langit: angin makin cepat, berputar kiri kanan. | [bank_bunyi.py:460](../../../../kit/audio/bank_bunyi.py) |
| `gelombang(d=.34)` | Satu gelombang suara merambat, untuk diagram. | [bank_bunyi.py:465](../../../../kit/audio/bank_bunyi.py) |
| `desing()` | Cahaya atau peluru melesat. | [bank_bunyi.py:470](../../../../kit/audio/bank_bunyi.py) |
| `potong(*ts)` | Wus halus 0,1 detik sebelum tiap pindah gambar: potong(12.3, 14.42). | [bank_bunyi.py:476](../../../../kit/audio/bank_bunyi.py) |
| `sampai(t, k, *r, **o)` | Seperti e(), tetapi PUNCAK bunyinya yang jatuh di detik t. Untuk wus panjang dan riser. | [bank_bunyi.py:481](../../../../kit/audio/bank_bunyi.py) |
| `kaki(t0, t1, n, jenis="batu", peran="utama")` | n langkah di batu atau kayu dari detik t0 sampai t1. | [bank_bunyi.py:486](../../../../kit/audio/bank_bunyi.py) |
| `jejak_(t0, t1, n, peran="pendukung", g_=0)` | n langkah di salju dari detik t0 sampai t1. | [bank_bunyi.py:491](../../../../kit/audio/bank_bunyi.py) |
| `langkah_(t0, t1, n, peran="utama", g_=0)` | n langkah di tanah dari detik t0 sampai t1. | [bank_bunyi.py:496](../../../../kit/audio/bank_bunyi.py) |
| `burung_(*q)` | Beberapa kicau: burung_((detik, kiri-kanan), ...). | [bank_bunyi.py:501](../../../../kit/audio/bank_bunyi.py) |
| `boom(t, dekat, peran="bintang", i=0, geser=0)` | Satu ledakan kembang api di detik t. dekat 0 sampai 1. | [bank_bunyi.py:506](../../../../kit/audio/bank_bunyi.py) |
| `tawa_kucing(t0, n=6)` | Kucing terkekeh mulai detik t0. | [bank_bunyi.py:511](../../../../kit/audio/bank_bunyi.py) |
| `load_catalog(force_refresh=False)` | Kembalikan list dict baris CATALOG.csv. | [cari_sfx.py:50](../../../../kit/audio/cari_sfx.py) |
| `download_sfx(paths, out_dir, verify_sha=True)` | Unduh daftar path relatif `sounds/...` ke `out_dir` dan verifikasi SHA256 terhadap katalog. | [cari_sfx.py:64](../../../../kit/audio/cari_sfx.py) |
| `load_stereo(path, sr=SR_DEFAULT, rate=1.0, trim=None)` | Dekode file audio apa pun (24-bit WAV, MP3, OGG, mono/stereo) lewat ffmpeg menjadi float32 (N, 2). | [mixer_sfx.py:25](../../../../kit/audio/mixer_sfx.py) |
| `pan_gains(pan)` | Constant-power stereo panning untuk pan in [-1.0 (kiri), +1.0 (kanan)]. | [mixer_sfx.py:44](../../../../kit/audio/mixer_sfx.py) |
| `place_event(buf, clip, t_start, gain_db=0.0, pan=0.0, fade_in=0.005, fade_out=0.02, sr=SR_DEFAULT)` | Tempatkan satu klip stereo ke `buf` pada `t_start` detik dengan gain dB, pan, dan fade. | [mixer_sfx.py:64](../../../../kit/audio/mixer_sfx.py) |
| `place_loop_bed(buf, clip, t0, t1, gain_db=-24.0, crossfade=0.35, edge_fade=0.55, sr=SR_DEFAULT)` | Buat loop stereo mulus (equal-power crossfade di tiap sambungan) pada rentang [t0, t1]. | [mixer_sfx.py:88](../../../../kit/audio/mixer_sfx.py) |
| `write_wav_stereo(path, arr, sr=SR_DEFAULT)` | Tulis numpy (N, 2) float32 menjadi WAV stereo 16-bit PCM dengan soft-limit aman. | [mixer_sfx.py:131](../../../../kit/audio/mixer_sfx.py) |
| `stem_rms_db(arr)` | Keras rata-rata satu lapisan suara (dB) | [mixer_sfx.py:147](../../../../kit/audio/mixer_sfx.py) |
| `measure_lufs(path)` | Ukur integrated LUFS dan true peak (dBFS) memakai ffmpeg ebur128. | [mixer_sfx.py:154](../../../../kit/audio/mixer_sfx.py) |
| `ff(*a, masuk=None)` | Menjalankan ffmpeg untuk olah_narasi.py | [olah_narasi.py:30](../../../../kit/audio/olah_narasi.py) |
| `baca(f, saring=None)` | Membaca suara menjadi deret angka | [olah_narasi.py:34](../../../../kit/audio/olah_narasi.py) |
| `rapatkan(x, faktor, biarkan, dasar=.2, ambang=-38)` | Potong bagian tengah tiap hening; sambungannya dilebur 10 ms supaya tidak berbunyi klik. | [olah_narasi.py:46](../../../../kit/audio/olah_narasi.py) |
| `lufs(f)` | Mengukur keras suara dalam LUFS | [olah_narasi.py:63](../../../../kit/audio/olah_narasi.py) |
| `keras_klip(x, jendela=0.1)` | RMS terkeras per 0,1 detik (dB), seperti didengar dari speaker HP. | [suara_jelas.py:51](../../../../kit/audio/suara_jelas.py) |
| `ekor(klip, detik)` | Ambil bagian AKHIR sebuah riser. Memotong bagian awalnya membuang puncaknya, jadi terdengar kosong. | [suara_jelas.py:61](../../../../kit/audio/suara_jelas.py) |
| `Panggung(narator, durasi)` | Panggung bunyi: volume tiap efek dihitung terhadap narator. Dibuka lewat mulai() di bank_bunyi.py | [suara_jelas.py:66](../../../../kit/audio/suara_jelas.py) |
| `lapor(vo, ef, cue)` | Mencetak efek yang tertutup narator dan bagian yang terlalu lama tanpa efek | [suara_jelas.py:131](../../../../kit/audio/suara_jelas.py) |

## Proyek indonesia-hujan-salju

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `bola_bumi(p, r)` | Bola dunia dari peta Natural Earth. Kembalikan (empty, fungsi titik(bujur, lintang, jari)). | [adegan_b.py:7](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_b.py) |
| `gunung(p, s=1.0)` | Puncak bersalju abadi di atas alas kayu. Kembalikan fungsi es(q): 1 penuh, 0 habis. | [adegan_b.py:14](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_b.py) |
| `berjaket(nama, **k)` | Warga dengan jaket parasut tipis dan sandal jepit. | [adegan_c.py:7](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| `caping(o)` | Caping bambu di kepala petani. | [adegan_f.py:7](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `bekukan(awalan, warna="#D6E9F7")` | Warna es menyapu dari +Y ke -Y pada semua bahan berawalan ini. Kembalikan pengatur letak sapuan (y dunia). | [adegan_f.py:13](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `petak(tahap="stage3", ny=13, nx=9)` | Hamparan sawah berair dengan pematang, bukit, pohon mangga, dan rumah. Kembalikan (daftar padi, pengatur goyang/rebah). | [adegan_f.py:28](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `Awan(pusat, n=16, sebar=(9, 2.4, 2.0), warna="#8494A8", benih=3)` | Gumpalan awan tebal yang bisa membelah ke kiri dan kanan. | [adegan_g.py:7](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |
| `gondrong(nama="gondrong")` | F1D5B8") (juga di malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [bersama.py:57](../../../../projects/konten/indonesia-hujan-salju/blender/bersama.py) |
| `putih()` | Kucing putih bulat bergaris tepi (penghenti waktu) (juga di malam-tahun-baru, tertinggal-di-gunung, hentikan-waktu) | [bersama.py:60](../../../../projects/konten/indonesia-hujan-salju/blender/bersama.py) |
| `baju_tema(pilihan="A", nama="hero", rambut="belah")` | Tokoh utama berbaju malam tahun baru. A: jaket biru malam bertabur emas; B: hoodie merah. Kepala dan tangan tetap; rambut hoodie bergaya remaja. (juga di malam-tahun-baru, tertinggal-di-gunung) | [malam.py:297](../../../../projects/konten/indonesia-hujan-salju/blender/malam.py) |

## Proyek malam-tahun-baru

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `gang(anak=True, pancur=True, kucing=True)` | Gang kampung memanjang ke +Y. Air mancur cahaya di (0, 9). Kucing di pagar kanan. | [adegan_b.py:5](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| `kota_jauh(y0=62, y1=130, n=420, benih=4)` | Titik lampu kota di cakrawala. | [adegan_c.py:6](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| `bom(daftar, warna="#FFFFFF")` | Kilat sinkron: daftar (detik, warna, kuat). Kembalikan fungsi nilai(v) untuk lampu. | [adegan_d.py:6](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `lepas(B)` | Melepas benda dari induknya tanpa mengubah letaknya | [adegan_d.py:11](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `jalan_kampung(panjang=60, y0=-8)` | Jalan kampung malam hari dengan rumah menyala di kiri kanan | [adegan_d.py:17](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `lapak(x, y, s, i)` | Lapak pasar malam: meja, atap terpal belang, barang warna-warni, dan bohlam. | [adegan_d.py:69](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `alun(depan=12, belakang=8, kosongkan=1.05)` | Alun-alun malam penuh warga, tugu, dan lampu gantung | [adegan_e.py:49](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `langit_pesta(T0, T1, awal=(), jarak=.42, benih=5, z=(20, 44))` | Rangkaian ledakan besar. awal: (detik, nomor BESAR); sesudahnya acak bergantian mengisi langit. | [adegan_e.py:65](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |

## Proyek tertinggal-di-gunung

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `titik_lampu_(p, e, w="#FF9A3C")` | FF9A3C"): | [adegan_e.py:41](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| `malam_gubuk()` | Gubuk jas hujan di malam hari. Kembalikan (gubuk, kabut, kabut rendah, lampu isi, lampu belakang). | [adegan_f.py:13](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| `hero_sarung(nama="sarung")` | Tokoh utama yang kepala dan lehernya dibungkus sarung kotak. | [adegan_f.py:18](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| `Lapisan(o)` | Baju hangat yang dipakai berlapis: gelang kain tebal di badan, muncul satu per satu. | [adegan_f.py:27](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| `bintang_(r=.05)` | Satu bintang pipih bersudut lima, untuk efek pusing | [adegan_f.py:40](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |

## Proyek survival-amazon-24jam

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `anim_debu(debu, t)` | Menggerakkan debu cahaya di hutan | [adegan_bersama.py:24](../../../../projects/konten/survival-amazon-24jam/blender/adegan_bersama.py) |
| `buat_kaca(nama="kaca-kapsul", warna=(0.68, 0.92, 1.0, 1.0), alfa=0.07)` | Kaca kapsul mesin waktu yang tembus pandang | [adegan_bersama.py:29](../../../../projects/konten/survival-amazon-24jam/blender/adegan_bersama.py) |
| `kapsul_waktu(lok=(0.0, 1.75, 0.0), layar_mode="siap")` | Kapsul mesin waktu BERONGGA 220° (anti Z-fighting: setiap lapisan lantai berselisih >= 1,5 cm). | [adegan_bersama.py:63](../../../../projects/konten/survival-amazon-24jam/blender/adegan_bersama.py) |
| `panggung_terbuka(crowd_mode="cheer", sepi=False, dua_crowd=False, fg_crowd=False)` | Panggung terbuka luar ruangan pagi (ZERO Z-fighting: RUMPUT top -0.58 \| PLAZA top -0.55 \| SKIRT top -0.04 \| DECK top 0.00). | [adegan_bersama.py:164](../../../../projects/konten/survival-amazon-24jam/blender/adegan_bersama.py) |
| `pohon_banir(lok, skala=1.0, benih=1, me_mahkota=None, me_sulur=None, rot_z=0.0)` | Pohon banir bmesh utuh: batang melengkung halus + sirip banir cekung menyatu ke tanah (tanpa kaki tripod!). | [adegan_bersama.py:272](../../../../projects/konten/survival-amazon-24jam/blender/adegan_bersama.py) |
| `hutan_amazon(mode="pagi", nyala_matahari=None)` | Lantai hutan Amazon PBR 5-lapis. mode: 'pagi' \| 'mendung' \| 'malam' \| 'fajar'. | [adegan_bersama.py:340](../../../../projects/konten/survival-amazon-24jam/blender/adegan_bersama.py) |
| `a1()` | Pembuka: kapsul mesin waktu jatuh dari langit ke tengah plaza, tiga bidikan | [adegan_p1.py:13](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `a2()` | Tokoh dan warga bersemangat di samping kapsul | [adegan_p1.py:95](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `a3()` | Tokoh masuk ke kapsul dan memejamkan mata | [adegan_p1.py:128](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `a4()` | Tombol ditekan dari dekat, penonton bersorak lalu kaget | [adegan_p1.py:162](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `b1()` | Pintu terbuka, ternyata terdampar di hutan Amazon | [adegan_p1.py:234](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `b1b()` | Reaksi tokoh melihat hutan di sekelilingnya | [adegan_p1.py:264](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `b2()` | Layar merah kapsul: pendinginan, tunggu 24 jam | [adegan_p1.py:281](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `b2b()` | Tokoh memerah dan kesal karena pintu terkunci | [adegan_p1.py:308](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `c1()` | Tokoh berjalan mencari jalan di hutan | [adegan_p1.py:332](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `c2()` | Kembali: diam di dekat kapsul lebih aman | [adegan_p1.py:360](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `c3()` | Hutan dari atas dengan garis ukur kuning, memperlihatkan luasnya | [adegan_p1.py:410](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `c4()` | Papan penjelasan: tidak perlu berburu, cari air dan tempat teduh | [adegan_p1.py:511](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p1.py) |
| `d1a()` | Tokoh mencari air | [adegan_p2.py:44](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `d1b()` | Sungai yang penuh bakteri dan parasit, jangan diminum | [adegan_p2.py:66](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `d2()` | Memetik daun heliconia, menggulungnya jadi corong, menampung air, lalu minum | [adegan_p2.py:102](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `d3()` | Menusuk akar pohon banir dan semut keluar | [adegan_p2.py:174](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `d4a()` | Semut peluru dari dekat sekali | [adegan_p2.py:243](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `d4b()` | Papan nyeri 24 jam di atas dahan bersama semutnya | [adegan_p2.py:271](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `d5()` | Tokoh bersandar kesakitan di batang pohon | [adegan_p2.py:296](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `e1()` | Langit mendung, tokoh melihat jam | [adegan_p2.py:319](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `e2()` | Hujan turun, api unggun dicoret | [adegan_p2.py:341](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `e3()` | Gubuk palem dibangun bertahap. Dipuji pemilik | [adegan_p2.py:367](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `e4a()` | Berteduh di dalam gubuk saat hujan | [adegan_p2.py:397](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `e4b()` | Piranha berenang maju di air | [adegan_p2.py:416](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `f1()` | Malam tiba di hutan | [adegan_p2.py:459](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `f2()` | Nyamuk terbang, mendarat, dan belalainya menembus kain sampai kulit (penampang) | [adegan_p2.py:477](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `f3()` | Tokoh berbaring dan terbungkus daun pisang | [adegan_p2.py:526](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `f4()` | Mengoleskan lumpur ke wajah lalu tidur | [adegan_p2.py:583](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p2.py) |
| `g1()` | Bangun pagi dan mengambil sepatu | [adegan_p3.py:20](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `g2a()` | Sepatu dikocok, laba-laba jatuh | [adegan_p3.py:39](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `g2b()` | Laba-laba pengembara Brasil mengangkat kaki depannya | [adegan_p3.py:74](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `h1()` | Kapsul menyala hijau, pintu terbuka | [adegan_p3.py:98](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `h2()` | Semak bergerak, ternyata kapibara | [adegan_p3.py:126](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `h3()` | Tokoh masuk kapsul, kapibara ikut menonton | [adegan_p3.py:172](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `i1()` | Kembali ke plaza yang sudah sepi | [adegan_p3.py:218](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `i2()` | Profesor mengaku itu kapsul teleportasi | [adegan_p3.py:260](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `i3()` | Penutup: pertanyaan untuk penonton | [adegan_p3.py:286](../../../../projects/konten/survival-amazon-24jam/blender/adegan_p3.py) |
| `pasang_bloom(kuat=0.55, batas=1.0, ukuran=0.6)` | Compositor Glare Fog Glow khusus API Blender 5.2+. (juga di habiskan-23-triliun) | [dasar.py:172](../../../../projects/konten/survival-amazon-24jam/blender/dasar.py) |
| `langit_fisik(elevasi_deg=16.0, putar_deg=52.0, kuat=0.10, udara=1.25, ozon=2.0, awan=(0.52, 0.76), ben…)` | Langit Rayleigh fisik (API Blender 5.2 MULTIPLE_SCATTERING) — kuat rendah (0.04–0.12) agar kontras matahari alami! | [dasar.py:479](../../../../projects/konten/survival-amazon-24jam/blender/dasar.py) |
| `probe_pantul_planar(nama, lok, skala=(12.0, 12.0, 1.0), jarak=0.45)` | Reflection Plane probe untuk pantulan cermin akurat pada genangan/air/sungai. | [dasar.py:522](../../../../projects/konten/survival-amazon-24jam/blender/dasar.py) |
| `kabut_volumetrik(warna="#C8E0B8", rapat=0.013, anisotropi=0.72, akhir=28.0, kotak_=((-14.0, -3.5, 0.05), (…)` | Volume Scatter lokal untuk god rays & kedalaman udara (tanpa menutup cahaya dunia). | [dasar.py:532](../../../../projects/konten/survival-amazon-24jam/blender/dasar.py) |
| `partikel_debu(jumlah=50, rentang=((-4, 4), (-2, 8), (0.4, 4.2)), warna="#FFF0B8", kuat=4.2, skala=0.018…)` | Partikel debu cahaya melayang (shared mesh ringan). Kembalikan list (obj, base_z, ph). | [dasar.py:599](../../../../projects/konten/survival-amazon-24jam/blender/dasar.py) |
| `bahan_sprite(nama, berkas, nyala=0.22, transparan=True)` | Bahan gambar 2D transparan (juga di habiskan-23-triliun) | [rig_2d.py:14](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `bahan_emisi_murni(nama, berkas, kuat=1.05)` | Papan/surat/layar yang warnanya tetap tajam dan tidak pudar terkena lampu warna (merah/biru). (juga di habiskan-23-triliun) | [rig_2d.py:41](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `bidang_pivot(nama, w_px, h_px, piv_x, piv_y, m, induk=None, lok=(0, 0, 0), skala_px=SKALA_PX)` | Bidang gambar yang berputar di sendinya (juga di habiskan-23-triliun) | [rig_2d.py:61](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `Tokoh2D(nama="hero", jenis="hero", alas="sepatu", prop_r=None, prop_l=None, skala=1.0, nyala=0.20…)` | Karakter 2D bold-outline dengan pivot sendi + dukungan 3 sudut (depan, samping, belakang). (juga di habiskan-23-triliun) | [rig_2d.py:85](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `ayun_jalan(t, freq=2.8, amp=26.0)` | Sudut ayunan kaki dan tangan saat berjalan (juga di habiskan-23-triliun) | [rig_2d.py:251](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `ayun_bahu(t, t0, t1, a0, a1, d_naik=0.42, d_turun=0.42, goyang=6.0, freq=2.2)` | Ayunan bahu saat diam (juga di habiskan-23-triliun) | [rig_2d.py:265](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `kedip_otomatis(t, offset=0.0, jeda=2.9)` | Kedip mata berkala (juga di habiskan-23-triliun) | [rig_2d.py:271](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_palet_uang(nx=4, ny=3, nz=12, nama="mesh-palet-uang")` | Palet tumpukan uang (juga di habiskan-23-triliun) | [rig_2d.py:277](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `taruh_inst(nama, me, lok, rot_z=0.0, skala=(1, 1, 1), induk=None)` | Menaruh kembaran mesh (juga di habiskan-23-triliun) | [rig_2d.py:307](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `sebar_uang_lantai(jumlah=70, rentang=((-3.5, 3.5), (-1.5, 4.5)), benih=42)` | Menyebar lembaran uang merah berserakan di lantai menggunakan 1 mesh ringan. (juga di habiskan-23-triliun) | [rig_2d.py:316](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_crowd(berkas, h_m=1.66, nyala=0.18)` | Mesh satu penonton untuk kerumunan (juga di habiskan-23-triliun) | [rig_2d.py:334](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `sebar_kerumunan(daftar_xy, prefiks="crowd_bakso", benih=7, nyala=0.16)` | Menyebar puluhan warga instanced bermotif warna-warni. Mengembalikan list (obj, base_z, ph). (juga di habiskan-23-triliun) | [rig_2d.py:352](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `bidang_cetak(nama, berkas, w, h, p=(0, 0, 0), rot=(0, 0, 0), nyala=0.35, transparan=False, murni=False…)` | Bidang bergambar (juga di habiskan-23-triliun) | [rig_2d.py:365](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `rumah_kampung(lok, rot_z=0.0, warna_tembok="#EADCC3", atap="#BA4B32", warung=False)` | EADCC3", atap="#BA4B32", warung=False): (juga di habiskan-23-triliun) | [rig_2d.py:372](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `tiang_kabel(p_list, z=4.8)` | Tiang dan kabel (juga di habiskan-23-triliun) | [rig_2d.py:400](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `pakis_foreground(lok, skala=1.0, benih=1)` | Pakis buram di depan kamera (juga di habiskan-23-triliun) | [rig_2d.py:411](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_panel_surya(nama="mesh-panel-surya")` | Panel surya miring biru-tua mengilap berbingkai aluminium + kaki baja untuk instancing PLTS. (juga di habiskan-23-triliun) | [rig_2d.py:423](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_kardus_sembako(nama="mesh-kardus-sembako")` | Tumpukan 2x2x3 kardus bantuan sembako lengkap pita hijau/merah & lakban cokelat. (juga di habiskan-23-triliun) | [rig_2d.py:460](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_kanopi_amazon(nama="mesh-kanopi-amazon")` | Kumpulan tajuk brokoli multi-warna (#163018, #2D5E24, #6C9A32) sesuai foto referensi aerial Amazon. | [rig_2d.py:490](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_heliconia(nama="mesh-heliconia")` | Rumpun daun pisang hutan / Heliconia lebar mengilap + braktea capit udang merah-kuning (ref Google Images #5). | [rig_2d.py:521](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `bahan_daun_3d(nama, berkas, kasar=0.42, nyala=0.02, tint=None, tembus=0.34)` | Daun PBR semi-realistis (API Blender 5.2): roughness variation + coat basah + backlit Translucent BSDF. | [rig_2d.py:566](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `bahan_tanah_serasah(nama="tanah-serasah-amz", skala_uv=0.22)` | Tekstur lantai hutan ber-Wet/Dry Puddle Mask (kering kasar 0.84, genangan basah gelap 0.04). | [rig_2d.py:645](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `gedung_modern(lok, w=5.6, d=4.4, h=16.0, lantai=5, warna_dinding="#E6DFD3", warna_aksen="#4A6B8A", beni…)` | Gedung kampus/modern berdetail nyata (BUKAN kotak polos): dinding plester, lis lantai, jendela kaca reflektif berlatar ruang dalam/lampu, kanopi, AC atap, antena. | [rig_2d.py:732](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `rumput_depan_dof(lok, skala=1.0, benih=1)` | Rumpun bilah rumput 3D tipis tanpa garis hitam untuk foreground bokeh 3-bidang. | [rig_2d.py:781](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_semak_rimba(nama="mesh-semak-rimba")` | Mesh semak hutan yang bisa dikembarkan ratusan kali | [rig_2d.py:854](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_pakis_detail(nama="mesh-pakis-detail")` | Mesh pakis berdaun rinci | [rig_2d.py:867](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_heliconia_detail(nama="mesh-heliconia-detail")` | Mesh bunga heliconia merah kuning | [rig_2d.py:878](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_mahkota_rimba(nama="mesh-mahkota-rimba")` | Mesh tajuk pohon hutan | [rig_2d.py:889](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_sulur_daun(nama="mesh-sulur-daun")` | Mesh sulur yang menggantung | [rig_2d.py:902](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_pohon_taman(nama="mesh-pohon-taman")` | Pohon taman cerah untuk latar panggung terbuka luar ruangan. | [rig_2d.py:911](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_mesh_kanopi_aerial(nama="mesh-kanopi-aerial")` | Klaster tajuk brokoli halus multi-warna bertekstur mikro untuk aerial ketinggian tinggi (120+ m). | [rig_2d.py:942](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_semut_peluru(lok=(0, 0, 0), skala=1.0, rot_z=0.0)` | Paraponera clavata: hitam-kemerahan mengilap (#1B1110-#3E1C16), kepala kotak, mandibula bergerigi, node petiole tinggi. | [rig_2d.py:989](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_piranha(lok=(0, 0, 0), skala=1.0, rot_z=0.0)` | Pygocentrus nattereri: tubuh pipih oval-rhomboid, rahang bawah bulldog + gigi segitiga putih, perut merah-oranye menyala. | [rig_2d.py:1025](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_nyamuk_amazon(lok=(0, 0, 0), skala=1.0, rot_z=0.0)` | Psorophora ciliata: toraks bungkuk bergaris emas #B89548, belalai dua-warna lurus 4mm, kaki jangkung berumbai hitam-putih. | [rig_2d.py:1075](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_labalaba_brasil(lok=(0, 0, 0), skala=1.0, rot_z=0.0)` | Phoneutria nigriventer: pose defensif mendongak, kaki depan V belang hitam-krem, chelicerae merah menyala #C83223. | [rig_2d.py:1132](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_kapibara(lok=(0, 0, 0), skala=1.0, rot_z=0.0)` | Hydrochoerus hydrochaeris: tubuh barel tanpa ekor, kepala membulat, 4 kaki ber-pivot jalan nyata & telinga goyang. | [rig_2d.py:1185](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_gubuk_daun(lok=(0, 0, 0), skala=1.0, rot_z=0.0, progres=1.0, selimut=False)` | Atap miring daun palem/pisang hutan + alas ranting panggung di atas tanah becek. | [rig_2d.py:1227](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_hujan(jumlah=95, rentang=((-4.5, 4.5), (-2.5, 7.5), (0.2, 6.2)), miring=10.0, benih=77)` | Tetes hujan garis-tipis miring yang berkilau kena rim light (ringan untuk EEVEE). | [rig_2d.py:1270](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `anim_hujan(tetes, t, z_min=0.1, z_max=6.2, kec=9.5)` | Menggerakkan tetes hujan jatuh berulang | [rig_2d.py:1293](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_daun_corong_3d(lok=(0, 0, 0), skala=1.0)` | Grid bmesh parametrik daun lebar 3D yang MENGGULUNG menjadi corong kerucut berongga nyata + air naik di dalam. | [rig_2d.py:1368](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `update_daun_corong(me_daun, air_in, u_roll, u_isi)` | u_roll: 0.0 (daun datar lebar) -> 1.0 (corong kerucut bundar tertutup); u_isi: 0.0 -> 1.0 (air naik). | [rig_2d.py:1416](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_lapis_kulit_kain(lok=(0, 0, 0), skala=1.0)` | L-SHAPED cutaway cross-section makro: | [rig_2d.py:1447](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_kepompong_daun_tidur(lok=(0, 0, 0), skala=1.0)` | Kepompong tidur horizontal dari 7 lembar daun pisang lengkung bmesh + alas daun + bantal daun untuk kepala. | [rig_2d.py:1526](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_lumpur_wajah(hero, lok_tumpuk=(-0.82, 0.72, 0.26))` | Gundukan lumpur basah di dekat bahu/kepala + gumpalan di telapak + 3 olesan lumpur natural di pipi & dahi. | [rig_2d.py:1551](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `buat_daun_rontok(jumlah=14, pusat=(0.0, 0.72, 1.15), benih=91)` | Daun hijau lepas yang beterbangan keluar saat semak bergoyang keras. | [rig_2d.py:1568](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |
| `anim_daun_rontok(daun, t, mulai=0.35)` | Menggerakkan daun rontok | [rig_2d.py:1584](../../../../projects/konten/survival-amazon-24jam/blender/rig_2d.py) |

## Proyek habiskan-23-triliun

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `sebar(alas, contoh, padat, putar=((-0.2, -0.2, 0), (0.2, 0.2, 6.28)), skala=(0.6, 1.5), syarat=…)` | Menyebar benda contoh di permukaan alas. syarat: [(sumbu 0/1/2, '>' atau '<', nilai), ...] di ruang alas. (juga di mancing-tiga-tempat) | [alam.py:6](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `bahan_acak(nama, w1, w2, kasar=0.6)` | Warna berbeda untuk tiap salinan yang disebar. (juga di mancing-tiga-tempat) | [alam.py:54](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `rumpun(m, n=11, tinggi=(0.09, 0.2), lebar=(0.005, 0.009), rebah=0.55, jari=0.05)` | Serumpun rumput (juga di mancing-tiga-tempat) | [alam.py:66](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `lahan(fungsi, x=(-15, 15), y=(-8, 26), nx=150, ny=190, m=None)` | Tanah bergelombang dari fungsi tinggi (juga di mancing-tiga-tempat) | [alam.py:82](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `bahan_tinggi(nama, w_bawah, w_atas, z0, z1, kasar=0.95)` | Warna tanah menurut ketinggian (misalnya lumpur di bawah, rumput di atas). (juga di mancing-tiga-tempat) | [alam.py:90](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `gerombol_daun()` | Gerombol daun untuk tajuk pohon (juga di mancing-tiga-tempat) | [alam.py:109](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `pohon(p, s, padat=70)` | Pohon rindang (juga di mancing-tiga-tempat) | [alam.py:119](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `pisang(p, s)` | Pohon pisang (juga di mancing-tiga-tempat) | [alam.py:132](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `batu(p, r, w=("#8C8B84", "#6B6A64"), pipih=0.7)` | 8C8B84", "#6B6A64"), pipih=0.7): (juga di mancing-tiga-tempat) | [alam.py:173](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `teratai(p, r, putar=0.0, induk=None)` | Daun teratai (juga di mancing-tiga-tempat) | [alam.py:183](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `bunga_teratai(p, s=0.12)` | Bunga teratai (juga di mancing-tiga-tempat) | [alam.py:193](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `bahan_air(nama="air", warna="#1F7F7A", riak=0.35, skala=1.6, kasar=0.06, regang=(1, 2.4, 1))` | Air dengan riak yang bisa digerakkan: atur_riak(m, t). (juga di mancing-tiga-tempat) | [alam.py:211](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `atur_riak(m, t, laju=(0.05, 0.16, 0.12))` | Menggerakkan riak air (juga di mancing-tiga-tempat) | [alam.py:219](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `permukaan(z, ukuran, m, p=(0, 0))` | Permukaan air datar (juga di mancing-tiga-tempat) | [alam.py:223](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `Ombak(x=(-13, 13), jauh=160, laju=1.35, tinggi=1.0)` | Laut di tepi pantai. y = 0 garis air, y besar = ke tengah laut. Ombak pecah di sekitar y = PECAH. (juga di mancing-tiga-tempat) | [alam.py:229](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `laut_lepas(ukuran=60, ulang=3, warna="#0E5A7C", ombak=0.9, angin=9, rinci=11)` | Laut terbuka dari Ocean modifier. Kembalikan fungsi perbarui(t). (juga di mancing-tiga-tempat) | [alam.py:285](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `dunia_air(atas="#5FC4D6", bawah="#0B4F6E", rapat=0.05, warna="#2BA0BC", kuat=1.0, sinar=5.0, akhir=…)` | 5FC4D6", bawah="#0B4F6E", rapat=0.05, warna="#2BA0BC", kuat=1.0, sinar=5.0, akhir=40): (juga di mancing-tiga-tempat) | [alam.py:304](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `bahan_dasar_laut(nama, w1, w2, kaustik=0.9)` | Pasir bawah air dengan jaring cahaya yang bergerak: atur_kaustik(m, t). (juga di mancing-tiga-tempat) | [alam.py:312](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `atur_kaustik(m, t)` | Menggerakkan pantulan cahaya di dasar laut (juga di mancing-tiga-tempat) | [alam.py:330](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `berkas_sinar(n=7, lebar=6, tinggi=9, y=(2, 9), kuat=0.11, benih=3)` | Tiang cahaya dari permukaan. (juga di mancing-tiga-tempat) | [alam.py:334](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `karang_cabang(p, s, warna, n=16)` | Karang bercabang (juga di mancing-tiga-tempat) | [alam.py:352](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `karang_otak(p, r, w1, w2)` | Karang otak (juga di mancing-tiga-tempat) | [alam.py:371](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `karang_meja(p, r, warna)` | Karang meja (juga di mancing-tiga-tempat) | [alam.py:377](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `karang_pipa(p, s, warna)` | Karang pipa (juga di mancing-tiga-tempat) | [alam.py:385](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `lamun(p, n, tinggi, warna="#3F8F57", m=None)` | Rumput air yang melambai: kembalikan perbarui(t). (juga di mancing-tiga-tempat) | [alam.py:393](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `Perahu(cadik=True)` | Perahu nelayan bercadik, haluan ke +X, panjang sekitar 6,4 m. (juga di mancing-tiga-tempat) | [alam.py:412](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `pantai(berkarang=False, palem=True, tinggi_ombak=1.0)` | Pantai menghadap laut (+Y). Garis air di y = 0. Kembalikan benda Ombak. (juga di mancing-tiga-tempat) | [alam.py:520](../../../../projects/konten/habiskan-23-triliun/blender/alam.py) |
| `ik(a, t, l1, l2, kutub)` | Letak siku atau lutut supaya ujungnya mencapai t. (juga di mancing-tiga-tempat) | [makhluk.py:6](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Tokoh(kaus="#F28A1E", celana="#2E4A6B", topi="caping", kulit="#B9794E", pelampung=False, alas="…)` | Orang manekin setinggi 1,75 m yang menghadap -Y. Tangan dan kaki diatur lewat titik tujuan. (juga di mancing-tiga-tempat) | [makhluk.py:19](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Pancing(jenis="bambu", panjang=2.0, tebal=0.0165)` | jenis 'bambu' (tali diikat di ujung) atau 'panjang' (dengan ril). (juga di mancing-tiga-tempat) | [makhluk.py:159](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Ril(skala=1.0)` | Penggulung senar. Sumbu Z sejajar batang, +Y menjauhi batang. (juga di mancing-tiga-tempat) | [makhluk.py:202](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Senar(r=0.0025, m=None, n=22)` | Senar pancing (juga di mancing-tiga-tempat) | [makhluk.py:235](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `tali_kasar()` | Bahan tali kasar (juga di mancing-tiga-tempat) | [makhluk.py:245](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `kail(ukuran=1.0, induk=None)` | Mata kail; lubang ikatannya di (0,0,0), lengkungnya ke bawah. (juga di mancing-tiga-tempat) | [makhluk.py:249](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `pemberat(ukuran=1.0, induk=None)` | Pemberat pancing (juga di mancing-tiga-tempat) | [makhluk.py:264](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Ikan(jenis, L=1.0, rinci=1.0, fase=0.0)` | Kepala menghadap +X, panjang badan L. renang(t) menekuk badannya. (juga di mancing-tiga-tempat) | [makhluk.py:302](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Cacing(r=0.0065, induk=None)` | Cacing yang menggeliat (juga di mancing-tiga-tempat) | [makhluk.py:459](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Jangkrik(ukuran=0.12, induk=None)` | Menghadap +X, panjang badan sekitar 1 satuan sebelum skala. (juga di mancing-tiga-tempat) | [makhluk.py:480](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Udang(ukuran=0.12, induk=None)` | Udang umpan (juga di mancing-tiga-tempat) | [makhluk.py:516](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Cumi(ukuran=0.3, induk=None)` | Badan memanjang di sumbu X; tentakel di arah -X. (juga di mancing-tiga-tempat) | [makhluk.py:547](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `sandal(induk=None, ukuran=1.0)` | Sandal jepit; jari-jarinya ke +Y, telapak menghadap +Z. (juga di mancing-tiga-tempat) | [makhluk.py:592](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `botol(induk=None)` | Botol plastik (juga di mancing-tiga-tempat) | [makhluk.py:617](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `kresek(induk=None)` | Kantong plastik kusut. (juga di mancing-tiga-tempat) | [makhluk.py:633](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Percik(pusat, awal, n=70, kuat=2.6, lebar=0.9, r=0.012, permukaan=None, benih=1, arah=(0, 0, 0))` | Tetes air yang meloncat dari pusat pada detik awal. (juga di mancing-tiga-tempat) | [makhluk.py:649](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Riak(p, awal, jauh=0.8, lama=1.4, n=3, warna="#EAF8FF")` | Cincin riak air yang melebar lalu hilang. (juga di mancing-tiga-tempat) | [makhluk.py:680](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `Gelembung(kotak_, n=60, r=0.012, laju=0.25, benih=2)` | Gelembung udara di dalam air (juga di mancing-tiga-tempat) | [makhluk.py:708](../../../../projects/konten/habiskan-23-triliun/blender/makhluk.py) |
| `bahan_gambar(nama, berkas, nyala=0.18, transparan=True)` | Membuat bahan gambar PNG (dengan alpha tajam) untuk sprite 2D atau spanduk. | [uji_hybrid_3dtk.py:19](../../../../projects/konten/habiskan-23-triliun/blender/uji_hybrid_3dtk.py) |
| `bidang_gambar(nama, w, h, m, p=(0, 0, 0), rot=(90, 0, 0), induk=None)` | Bidang tegak UV 0..1 menghadap -Y (pusat bawah di z=0 bila p=(0,0,0)). | [uji_hybrid_3dtk.py:44](../../../../projects/konten/habiskan-23-triliun/blender/uji_hybrid_3dtk.py) |
| `bangun_dunia()` | Dunia uji gaya hybrid 3 detik | [uji_hybrid_3dtk.py:65](../../../../projects/konten/habiskan-23-triliun/blender/uji_hybrid_3dtk.py) |
| `tokoh_utama(alas="sandal")` | Percobaan awal tokoh, tidak dipakai lagi | [uji_konsep.py:16](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |
| `tokoh_kakek()` | Percobaan awal tokoh kakek, tidak dipakai lagi | [uji_konsep.py:21](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |
| `tumpuk_uang(pusat, tinggi_bata=4, kol=2, bar=2, rot=0.0, skala=1.0, benih=1, induk=None)` | Bata bundel uang Rp100.000 (merah-pink lembut + pita kertas putih krem). | [uji_konsep.py:40](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |
| `adegan_ruang()` | Opsi A: Full Blender 3D — ruangan tumpukan uang Rp23 T. | [uji_konsep.py:61](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |
| `adegan_tokoh()` | Line-up persetujuan tokoh baru: Utama sandal, Utama sepatu merah, Kakek Angkringan. | [uji_konsep.py:150](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |
| `gerobak_angkringan()` | Gerobak kayu angkringan bertekstur serat kayu, terpal, bohlam kuning berpendar, kopi & nasi kucing. | [uji_konsep.py:189](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |
| `adegan_malam()` | Uji visual malam 23:40: kontras dingin-hangat, aspal basah refleksi, serat kayu, bohlam bloom, uap kopi. | [uji_konsep.py:258](../../../../projects/konten/habiskan-23-triliun/blender/uji_konsep.py) |

## Proyek hentikan-waktu

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `tinggi_kulkas()` | Tinggi permukaan atas kulkas, tempat kucing duduk | [adegan_a.py:13](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| `gunting_lantai(ruas=True)` | Gunting terbuka yang bersandar pada gulungan benang, tepat di bawah jalur jatuh kucing. | [adegan_a.py:18](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| `kucing_lompat(kc, w, v, z0)` | Mengintai di atas kulkas, bergoyang, lalu melompat. Mengikuti waktu dunia. | [adegan_a.py:35](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| `beku_kota(n=1500, tambah=())` | Kota lengkap dengan warga dan hujan yang membeku | [adegan_b.py:7](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| `ponsel(gambar=True)` | HP yang bisa menampilkan gambar | [adegan_c.py:123](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `dapur_beku()` | Dapur dengan kucing, cangkir, dan kopi yang masih menggantung di udara. | [adegan_c.py:130](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `kepala_dari(o)` | Fungsi letak kepala tokoh untuk fokus kamera | [adegan_d.py:10](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `KotaHidup(n=900, pelari=(.15, 9.0))` | Kota yang sama, tetapi warganya hidup. perbarui(w) memakai waktu dunia, jadi bisa dihentikan lagi. | [adegan_d.py:215](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |

## Proyek mancing-tiga-tempat

| Panggilan | Untuk apa | Letak |
|---|---|---|
| `ikan()` | Lembar uji ikan | [uji.py:13](../../../../projects/konten/mancing-tiga-tempat/blender/uji.py) |
| `tokoh()` | Lembar uji tokoh pemancing | [uji.py:26](../../../../projects/konten/mancing-tiga-tempat/blender/uji.py) |
| `umpan()` | Lembar uji umpan pancing | [uji.py:41](../../../../projects/konten/mancing-tiga-tempat/blender/uji.py) |

## Semua adegan

Gambar dan kalimat tiap adegan ada di [belajar/](../belajar/README.md).

| Adegan | Proyek | Detik | Isinya | Letak |
|---|---|---|---|---|
| `dapur1` | hentikan-waktu | 0.0–17.3 | Kucing mengintai dari atas kulkas, tokoh minum kopi, kucing melompat | [adegan_a.py:46](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| `dapur2` | hentikan-waktu | 17.3–27.3 | Waktu berhenti, kopi membeku, kamera mengitarinya | [adegan_a.py:82](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| `jalan` | hentikan-waktu | 27.3–38.1 | Seluruh kota membeku, tetes hujan jadi kaca pembesar | [adegan_b.py:14](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| `napas` | hentikan-waktu | 38.1–45.2 | Udara tidak bergerak, jadi sulit bernapas; paru-paru dari depan | [adegan_b.py:58](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| `keliling` | hentikan-waktu | 45.2–54.1 | Berlari bebas di kota beku, naik ke atas mobil, melompat | [adegan_b.py:92](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| `suara` | hentikan-waktu | 54.1–66.2 | Suara butuh udara: butiran di antara dua kepala, versi normal dan beku | [adegan_b.py:135](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| `gelap` | hentikan-waktu | 66.2–76.9 | Cahaya meredup sampai hanya tersisa dua mata | [adegan_c.py:31](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `foton` | hentikan-waktu | 76.9–83.0 | Penampang mata: foton dari matahari memantul di apel, masuk pupil, dan membentuk gambar terbalik di retina. | [adegan_c.py:80](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `zona` | hentikan-waktu | 83.0–86.4 | Kota terbagi dua: ada foton berarti terang, tidak ada foton berarti gelap. | [adegan_c.py:59](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `lapar` | hentikan-waktu | 86.4–92.0 | Lapar, garis keroncongan di perut | [adegan_c.py:137](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `kompor` | hentikan-waktu | 92.0–104.2 | Meja masak bersih: tokoh di belakang meja, kompor di depan. Normal lalu beku, dengan kamera yang sama. | [adegan_c.py:162](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| `bosan` | hentikan-waktu | 104.2–120.95 | Waktu lama berlalu, sendirian di kota beku | [adegan_d.py:13](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `cermin` | hentikan-waktu | 120.95–131.3 | Kaca toko. Bayangannya tokoh kembar yang dicerminkan, dan kota di balik kaca adalah pantulan jalannya. | [adegan_d.py:49](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `sel` | hentikan-waktu | 131.3–137.8 | Atas: jam dunia diam. Bawah: sel tubuh terus membelah lalu menua. Setelah itu jam pasir umur. | [adegan_d.py:90](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `lari` | hentikan-waktu | 137.8–140.05 | Panik berlari pulang, kamera mundur di depannya | [adegan_d.py:153](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `mohon` | hentikan-waktu | 140.05–147.35 | Memohon supaya waktu berjalan lagi | [adegan_d.py:133](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `gunting` | hentikan-waktu | 147.35–156.1 | Kucing hampir jatuh ke gunting, bantal diselipkan tepat waktu | [adegan_d.py:173](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `hidup1` | hentikan-waktu | 156.1–158.05 | Jarum jam bergerak lagi, kopi tumpah ke lantai, kucing mendarat di bantal. | [adegan_d.py:199](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `hidup2` | hentikan-waktu | 158.05–159.62 | Kota bergerak lagi | [adegan_d.py:231](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `selamat` | hentikan-waktu | 159.62–165.45 | Rambutnya kembali seperti semula, lalu memeluk kucing yang selamat. | [adegan_d.py:238](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `tutup` | hentikan-waktu | 165.45–170.9 | Tokoh menunjuk penonton, menjentikkan jari, dan dunia berhenti lagi. | [adegan_d.py:269](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| `kamar` | indonesia-hujan-salju | 0.0–6.6 | Tidur dengan kaki menyembul dan es yang tumbuh, terbangun kedinginan, lalu lari membuka jendela. | [adegan_a.py:8](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_a.py) |
| `halaman` | indonesia-hujan-salju | 6.6–12.3 | Satu terbangan: dari balik punggungnya keluar lewat jendela, melewati genteng dan mangga tetangga, lalu naik sampai satu kota Bekasi terlihat putih. | [adegan_a.py:59](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_a.py) |
| `sentuh` | indonesia-hujan-salju | 12.3–18.55 | Telunjuk mencolek salju di kusen, wajah bingung | [adegan_a.py:84](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_a.py) |
| `fakta` | indonesia-hujan-salju | 18.55–27.4 | Bola dunia, garis khatulistiwa, dan es Puncak Jaya yang mencair | [adegan_b.py:29](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_b.py) |
| `jatuh` | indonesia-hujan-salju | 27.4–32.0 | Kampung yang masih hangat, termometer raksasa jatuh dari 30 ke -3, salju menyapu semuanya. | [adegan_b.py:51](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_b.py) |
| `heboh` | indonesia-hujan-salju | 32.0–37.9 | Warga berlari ke jalan, membuat boneka salju, lalu foto bersama | [adegan_c.py:27](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| `antre` | indonesia-hujan-salju | 37.9–42.95 | Kamera menyusuri antrean panjang sampai ke gerobak, lalu mangkuk bakso yang mengepul. | [adegan_c.py:63](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| `libur` | indonesia-hujan-salju | 42.95–46.1 | Baskom cuci ditarik tetangga seperti kereta salju, lalu hero bersantai ala resor di kursi plastik. | [adegan_c.py:92](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| `ragu` | indonesia-hujan-salju | 46.1–52.0 | Hero menikmati salju, lalu satu per satu tanda bahaya muncul di belakangnya. | [adegan_c.py:114](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| `licin` | indonesia-hujan-salju | 52.0–54.4 | Hero kehilangan keseimbangan di aspal es sementara mobil berputar pelan di belakangnya. | [adegan_d.py:7](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| `ban` | indonesia-hujan-salju | 54.4–57.3 | Ban biasa berputar di tempat; ban salju berpaku menggigit es dan maju. | [adegan_d.py:18](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| `gelincir` | indonesia-hujan-salju | 57.3–59.2 | Motor selip pelan: motornya rebah, pengendaranya meluncur duduk sambil berputar. Tidak ada yang terluka. | [adegan_d.py:41](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| `macet` | indonesia-hujan-salju | 59.2–60.3 | Dua lajur mobil bersalju yang tidak bergerak, dilihat dari atas. | [adegan_d.py:57](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| `kabel` | indonesia-hujan-salju | 60.3–65.7 | Kabel listrik melengkung dibebani es, lalu lampu kampung padam bergantian sampai gelap. | [adegan_d.py:68](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| `derit` | indonesia-hujan-salju | 65.7–71.1 | Gelap, senter menyorot plafon yang retak, lalu kepingnya jatuh | [adegan_e.py:21](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_e.py) |
| `basah` | indonesia-hujan-salju | 71.1–75.1 | Dua ember sama besar di ujung pikulan bambu: salju kering di kiri, salju basah di kanan yang jauh lebih berat. | [adegan_e.py:36](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_e.py) |
| `atap` | indonesia-hujan-salju | 75.1–83.6 | Maket rumah: hujan mengalir di genteng, salju menumpuk, kuda-kuda melengkung sampai patah. | [adegan_e.py:57](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_e.py) |
| `sawah` | indonesia-hujan-salju | 83.6–91.0 | Sawah hangat di bawah matahari, lalu titik beku menyapu dari kejauhan. | [adegan_f.py:45](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `sel` | indonesia-hujan-salju | 91.0–93.2 | Di dalam daun: sel hijau montok, kristal es tumbuh, menusuk dinding sel sampai isinya keluar. | [adegan_f.py:58](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `gagal` | indonesia-hujan-salju | 93.2–96.8 | Padi rebah membeku dan mangga rontok; petani memegang kepalanya. | [adegan_f.py:78](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `dingin` | indonesia-hujan-salju | 96.8–103.55 | Hero terbungkus selimut, angin dingin masuk dari lubang angin, dan satu-satunya alat di kamar cuma kipas angin. | [adegan_f.py:91](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `arang` | indonesia-hujan-salju | 103.55–107.2 | Peringatan: kotak kaca bertanda kamar tertutup terisi gas ungu dari anglo; hero di luar menyilangkan tangan. | [adegan_f.py:115](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| `cair` | indonesia-hujan-salju | 107.2–116.5 | Awan gelap membelah, matahari muncul, genteng menetes, dan halaman berubah jadi lumpur. | [adegan_g.py:39](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |
| `jemur` | indonesia-hujan-salju | 116.5–129.0 | Satu baju baru digantung, tetangga menunjuk langit mendung, dan hero menyambar jemurannya. | [adegan_g.py:74](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |
| `tutup` | indonesia-hujan-salju | 129.0–135.0 | Hero dan warga menatap penonton; satu butir salju mendarat di hidungnya. | [adegan_g.py:103](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |
| `buka_v1` | malam-tahun-baru | 0.0–9.15 | pembuka versi pertama, diganti pembuka.py karena 5 detik awalnya terlalu tenang | [adegan_a.py:5](../../../../projects/konten/malam-tahun-baru/blender/adegan_a.py) |
| `buka` | malam-tahun-baru | 0.0–9.15 | Pembuka satu terbangan: menembus angka 2026, menukik ke kampung, mengerem di wajah, langit pecah | [pembuka.py:233](../../../../projects/konten/malam-tahun-baru/blender/pembuka.py) |
| `panggang` | malam-tahun-baru | 9.15–14.05 | Membakar jagung, bara menerangi wajah dari bawah | [adegan_a.py:22](../../../../projects/konten/malam-tahun-baru/blender/adegan_a.py) |
| `kawat` | malam-tahun-baru | 14.05–23.45 | Kembang api kawat dari dekat | [adegan_a.py:38](../../../../projects/konten/malam-tahun-baru/blender/adegan_a.py) |
| `sorak` | malam-tahun-baru | 23.45–29.0 | Lewat bahu ke keramaian ujung gang, lalu naik sepeda | [adegan_b.py:32](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| `pancur` | malam-tahun-baru | 29.0–36.85 | Air mancur cahaya dan kucing tetangga yang menonton | [adegan_b.py:50](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| `misi` | malam-tahun-baru | 36.85–40.1 | Tokoh bertekad mencari yang lebih megah | [adegan_b.py:66](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| `merah` | malam-tahun-baru | 40.1–50.5 | Kilatan merah, hitungan 1-2-3, baru terdengar BOOM | [adegan_b.py:79](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| `balkon` | malam-tahun-baru | 50.5–59.75 | Membuktikan jeda suara dari balkon | [adegan_c.py:14](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| `sebab` | malam-tahun-baru | 59.75–69.8 | Diagram cahaya cepat dan suara lambat di atas penggaris 1 km | [adegan_c.py:49](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| `peta` | malam-tahun-baru | 69.8–74.7 | Peta kota dari atas dengan titik-titik yang berjalan | [adegan_c.py:79](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| `kayuh` | malam-tahun-baru | 74.7–77.3 | Mengayuh sepeda di jalan kampung | [adegan_d.py:29](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `jembatan` | malam-tahun-baru | 77.3–80.45 | Bersepeda di jembatan, dilihat sejajar dari samping | [adegan_d.py:41](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `pasar` | malam-tahun-baru | 80.45–85.9 | Melewati pasar malam | [adegan_d.py:80](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| `tiba` | malam-tahun-baru | 85.9–92.0 | Tiba di alun-alun, kamera naik seperti derek memperlihatkan ribuan orang | [adegan_e.py:72](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `jam` | malam-tahun-baru | 92.0–96.75 | Jam tangan 23:59 dan jantung berdebar | [adegan_e.py:95](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `mundur` | malam-tahun-baru | 96.75–101.0 | Hitung mundur tiga, dua, satu yang makin dekat | [adegan_e.py:110](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `mekar` | malam-tahun-baru | 101.0–111.2 | Puncak kembang api memenuhi langit | [adegan_e.py:123](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `drone` | malam-tahun-baru | 111.2–119.6 | Ratusan drone membentuk angka 2027 | [adegan_e.py:158](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `histeris` | malam-tahun-baru | 119.6–130.35 | Bersorak, lalu teringat jagungnya | [adegan_e.py:172](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| `ngebut` | malam-tahun-baru | 130.35–132.7 | Mengayuh pulang secepatnya | [adegan_f.py:7](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| `ibu` | malam-tahun-baru | 132.7–136.1 | Ibu menunggu di rumah | [adegan_f.py:23](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| `gosong` | malam-tahun-baru | 136.1–142.6 | Jagung gosong dan kucing yang menertawakan | [adegan_f.py:37](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| `tutup` | malam-tahun-baru | 142.6–152.6 | Pesta kecil di rumah dan pertanyaan untuk penonton | [adegan_f.py:55](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| `hook` | tertinggal-di-gunung | 0.0–6.2 | Pembuka: tali sepatu raksasa, rombongan ditelan kabut, wajah kaget. | [adegan_a.py:18](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_a.py) |
| `cabang` | tertinggal-di-gunung | 6.2–13.3 | Temannya tertawa "lima menit lagi", lalu di bingkai yang sama semua lenyap dan ia sendirian di depan jalan bercabang. | [adegan_b.py:19](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_b.py) |
| `kiri` | tertinggal-di-gunung | 13.3–16.9 | Telunjuknya asal memilih kiri, jalurnya makin sempit, lalu buntu ditutup semak. | [adegan_b.py:41](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_b.py) |
| `teriak` | tertinggal-di-gunung | 16.9–21.8 | Gelombang teriakannya menembus kabut lalu bubar, dan yang menjawab cuma angin. Lalu garis biru suara sungai naik dari lembah. | [adegan_b.py:60](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_b.py) |
| `insting` | tertinggal-di-gunung | 21.8–29.0 | Kakinya turun mengikuti garis suara biru, lalu tasnya seperti menariknya balik. Potongan gunung: sungainya putus jadi air terjun. | [adegan_c.py:21](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_c.py) |
| `berhenti` | tertinggal-di-gunung | 29.0–36.9 | Mondar-mandir panik, lalu satu telapak menapak dan semuanya diam. Duduk di batu, tarik napas, telunjuk menggeleng. | [adegan_c.py:55](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_c.py) |
| `cari` | tertinggal-di-gunung | 36.9–45.3 | Peta mainan dari atas: makin jauh ia berjalan, lingkaran pencarian makin luas. Lalu ia menunggu di jalur dan pendaki lain datang. | [adegan_c.py:70](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_c.py) |
| `telepon` | tertinggal-di-gunung | 45.3–61.8 | 1-1-5 di layar telepon, garis sinyal padam satu per satu, baterai 10%, disimpan dulu, dan nanti dinyalakan di tempat terbuka. | [adegan_d.py:22](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_d.py) |
| `peluit` | tertinggal-di-gunung | 61.8–72.9 | Gesper di dada ternyata peluit. Tiga tiupan, jeda, tiga lagi, menembus hutan. | [adegan_d.py:51](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_d.py) |
| `gelap` | tertinggal-di-gunung | 72.9–82.6 | Hari menggelap. Sepasang mata ternyata kunang-kunang, sosok putih ternyata kain, dan yang berbahaya: napasnya sendiri mengembun. | [adegan_d.py:72](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_d.py) |
| `alat` | tertinggal-di-gunung | 82.6–89.9 | Bayangan tenda yang diharapkan, tenda sebenarnya dipakai temannya sambil tertawa, dan yang tersisa hanya jas hujan lebar. | [adegan_e.py:14](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| `rakit` | tertinggal-di-gunung | 89.9–100.2 | Dua pohon, tali sepatu merah lepas dari sepatunya, ujung atas terikat, ujung bawah ditarik miring melawan angin, dua batu jatuh menindih. | [adegan_e.py:45](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| `alas` | tertinggal-di-gunung | 100.2–106.1 | Potongan tanah dari samping: daun kering menumpuk, lalu diperlihatkan apa jadinya tanpa alas: panas badan tersedot tanah dingin. | [adegan_e.py:72](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| `gigil` | tertinggal-di-gunung | 106.1–118.25 | Menggigil hebat, tangan meleset dari ritsleting, lalu garis getarnya mendadak datar: tanda bahaya. | [adegan_f.py:44](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| `kacau` | tertinggal-di-gunung | 118.25–125.6 | Dunia berputar, lalu terasa panas palsu: jaket dilempar. Sekejap kemudian semuanya kembali biru dan dingin. | [adegan_f.py:61](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| `hangat` | tertinggal-di-gunung | 125.6–136.2 | Baju masuk satu per satu sampai badannya bulat, sarung membungkus kepala, lutut dipeluk, lalu bintang berputar sampai fajar. | [adegan_f.py:87](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| `terang` | tertinggal-di-gunung | 136.2–146.0 | Kabut menipis, matahari menyapu gubuk, ia berjalan ke padang di atas lautan awan, dan satu garis sinyal menyala. | [adegan_g.py:18](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |
| `balas` | tertinggal-di-gunung | 146.0–155.9 | Lokasi terkirim, tiga tiupan peluit pergi, tiga tiupan membalas dari balik pohon, temannya datang, ia melongo. | [adegan_g.py:43](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |
| `ternyata` | tertinggal-di-gunung | 155.9–166.0 | Peta: gubuknya cuma sejengkal dari jalur. Lalu kamera terbang menyusuri sungai dan menukik ke air terjun raksasa. | [adegan_g.py:70](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |
| `tutup` | tertinggal-di-gunung | 166.0–172.15 | Empat temannya saling tunjuk, lalu ia menatap penonton curiga dan menunjuk ke kolom komentar di bawah. | [adegan_g.py:107](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |

## Aset unduhan CC0 yang sudah pernah dipakai

Muat dengan `muat("sumber:nama", tinggi=meter)`. Diunduh sendiri saat pertama dipakai.

| Aset | Dipakai di |
|---|---|
| `grab3d:1960s-compact-car` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:apartment-building` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:bicycle` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:bush` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:car-tire` | indonesia-hujan-salju |
| `grab3d:chesterfield-sofa` | hentikan-waktu |
| `grab3d:fire-hydrant` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:food-truck` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:fried-chicken` | hentikan-waktu |
| `grab3d:ice-cream-cone` | hentikan-waktu |
| `grab3d:kitchen` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:mixed-use-building` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:money-bag-stack` | hentikan-waktu |
| `grab3d:motorcycle` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:ramen-bowl` | kit, hentikan-waktu, indonesia-hujan-salju |
| `grab3d:rice-crop-growth` | indonesia-hujan-salju |
| `grab3d:scooter` | kit, indonesia-hujan-salju |
| `grab3d:snowman` | kit, indonesia-hujan-salju |
| `grab3d:street-snack-cart` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `grab3d:traffic-light` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:Lantern_01` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:asphalt_02` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:brick_pavement_02` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:clay_roof_tiles_02` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:concrete_floor_02` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:dirt_floor` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:garden_nook` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:kloofendal_48d_partly_cloudy_puresky` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:modern_ceiling_lamp_01` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:painted_plaster_wall` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:planter_pot_clay` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:plastic_monobloc_chair_01` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:potted_plant_01` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:potted_plant_02` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:potted_plant_04` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:quatrefoil_jacquard_fabric` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:street_lamp_01` | kit, hentikan-waktu, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:tree_small_02` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:vintage_electric_kettle` | kit |
| `polyhaven:wood_floor` | kit |
| `polyhaven:wooden_bucket_02` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |
| `polyhaven:wooden_stool_01` | kit, indonesia-hujan-salju, malam-tahun-baru, tertinggal-di-gunung |

# Protokol 3D Real Setup 1

**Wajib dibaca sampai habis sebelum menyentuh satu baris kode pun.** Berlaku untuk semua agen. Ini satu-satunya jalur untuk video bergaya 3D Real Setup 1; berkas lain berisi rincian tiap langkah. Kalau isinya berbeda, **berkas ini yang dipakai**.

Disetujui pemilik untuk ditulis 1 Januari 2027. Isinya diambil dari cara kerja empat video: `hentikan-waktu`, `malam-tahun-baru`, `indonesia-hujan-salju`, dan `tertinggal-di-gunung`.

## Aturan induk

> **Gambar harus membuktikan kalimatnya, sebesar klaim kalimat itu.**

Contohnya: video salju bercerita tentang Bekasi yang mendadak memutih. Begitu jendela dibuka, yang terlihat hanya halaman rumah. Gambarnya bersih, lolos pemeriksaan setiap frame, dan tetap salah. Pemilik langsung merasakannya: "yang di tunjukan hanya halamannya". Tidak ada pemeriksa otomatis yang menangkap kesalahan seperti ini, jadi **matamu yang harus menangkapnya**.

## 0. Belajar dulu, 5 menit

Setiap video yang selesai otomatis menjadi bahan belajar. Jadi jangan mulai dari nol:

1. Buka [belajar/README.md](belajar/README.md), pilih video yang paling mirip, lalu baca **koreksi pemilik** di halamannya. Itu kesalahan yang tidak boleh terulang.
2. Lihat strip pembuka 0–6 detiknya.
3. Untuk tiap kalimat naskahmu, cari adegan jadi yang pesannya mirip. Hasilnya menunjuk gambar, kalimat, dan kodenya:

   ```powershell
   node kit/pustaka.mjs mirip "kamu terpeleset di jalan yang licin"
   ```

Tiru **cara menggambarkannya**, bukan adegannya. Ceritanya, susunan gambarnya, dan leluconnya harus baru.

## 1. Urutan gerbang

| # | Langkah | Caranya | Bukti selesai | Tunggu pemilik? |
|---|---|---|---|---|
| 1 | Cek idenya belum pernah dibuat, aman, dan faktanya bersumber | `projects/INDEX.md`, `docs/aman-monetisasi-youtube.md` | – | – |
| 2 | Pertanyaan A, **riset 2–3 video nyata di atas 1 juta tayangan** yang gayanya sama (tiru polanya, jangan kalimatnya), lalu naskah | [pertanyaan.md](pertanyaan.md), [naskah/katalog-naskah.md](naskah/katalog-naskah.md), [naskah-final/README.md](../../../naskah-final/README.md), lalu [naskah/pendek.md](naskah/pendek.md) atau [naskah/linimasa.md](naskah/linimasa.md) | Ringkasan pola acuannya tertulis di atas naskah, dan pemeriksa naskah lolos | **Ya**, naskahnya |
| 3 | Suara | [suara/google-tts.md](suara/google-tts.md), [suara/elevenlabs.md](suara/elevenlabs.md), [suara/colab-tts.md](suara/colab-tts.md) | Berkas suara final di `naskah-final/` | **Ya**, suaranya |
| 4 | Waktu kata, lalu buat proyeknya | `scripts/waktu-kata.py`, `scripts/data-naskah.mjs`, lalu `node kit/studio.mjs new-setup1 <id> "<judul>" naskah-final/<folder>` | Jumlah frame semua adegan = durasi × 60 | – |
| 5 | Pertanyaan B, lalu papan cerita | [Bagian 2](#2-papan-cerita), `node kit/pustaka.mjs mirip "<kalimat>"` | `brief.json`, `papan-cerita.md` | **Ya** |
| 6 | **Buka pustaka aset** sebelum membuat apa pun | [pustaka/README.md](pustaka/README.md), `node kit/pustaka.mjs cari <kata>` | – | – |
| 7 | Tokoh, baju, tempat, dan **pembuka 0–6 detik** sebagai gambar | [karakter/pemeran-setup-1.md](karakter/pemeran-setup-1.md), [kamera/hook-kamera.md](kamera/hook-kamera.md) | Gambar ke-0 dan 10–12 gambar pembuka | **Ya** |
| 8 | Semua adegan, dicoba berulang-ulang | [Bagian 4](#4-mencoba-dan-menilai-gambar), [gaya/adegan-keren.md](gaya/adegan-keren.md), [kamera/angle-setup-1.md](kamera/angle-setup-1.md) | Tidak ada lagi cacat yang bisa kamu tulis | Kirim 3–4 adegan terpenting, lalu **tunggu** |
| 9 | Gerbang setiap frame | [qa-otomatis.md](qa-otomatis.md) | `GAGAL 0` dan `dilihat.json` | – |
| 10 | Bunyi menurut kejadian | [suara/kapan-pakai-sfx.md](suara/kapan-pakai-sfx.md), banknya `kit/audio/bank_bunyi.py` | Tidak ada efek atau kata yang tertutup | – |
| 11 | Render penuh | `node buat.mjs`. PC sibuk: [Colab](render/colab.md) | Jumlah frame tiap klip pas dengan `jadwal.json` | – |
| 12 | **Lihat semua label di atas klip jadi**, baru dirakit | `buat.mjs` memotretnya sendiri. Lalu `node rakit.mjs dilihat "..."` dan `node rakit.mjs` | Tidak ada yang bertanda MENUTUPI WAJAH | – |
| 13 | Periksa MP4 akhir | [Bagian 5](#5-gerbang-teknis-urut-persis) | Semua ukurannya cocok | – |
| 14 | Kirim video, judul, deskripsi, dan saran setelan "AI use" | [docs/aman-monetisasi-youtube.md](../../../docs/aman-monetisasi-youtube.md) | – | Pemilik yang mengunggah |
| 15 | **Wariskan ke video berikutnya** | [Bagian 9](#9-wariskan-ke-video-berikutnya) | `node kit/studio.mjs check`: 0 masalah | – |

**Haram dilewati:** 2, 3, 7, 9, dan 12. Kalimat "render sekarang" dari pemilik adalah izin untuk langkah 11, bukan izin melewati 9 dan 10.

**Pemilik hanya meminta sebagian,** misalnya naskah saja? Berhenti setelah bagian itu.

**Pemilik meminta perbaikan pada video yang sudah jadi?** Tidak perlu menunggu lagi. Cari sebab umumnya, betulkan, kirim gambar uji sambil jalan, lalu hasilkan **versi baru**. Yang dirender ulang hanya adegan yang berubah.

### Membuat proyek baru

```powershell
node kit/studio.mjs new-setup1 hujan-es "Hujan Es di Jakarta" naskah-final/009-hujan-es
```

Yang langsung terisi: caption, panjang video, watermark, jadwal awal satu adegan per kalimat, dan papan cerita yang tinggal dilengkapi. **Tidak ada yang disalin dari kit.** Proyek hanya berisi yang unik milik videonya:

| Berkas | Isinya |
|---|---|
| `blender/adegan_a.py`, `adegan_b.py`, … | Adegannya |
| `app.js` | Kata kuning dan label |
| `suara.py` | Bunyi apa, di detik berapa |
| `jadwal.json`, `papan-cerita.md`, `brief.json` | Rencananya |

Mesinnya (merender, memotret label, merakit, caption, bunyi) ada di `kit/setup1/` dan `kit/audio/`. Memperbaikinya sekali langsung berlaku untuk semua proyek baru. Kalau satu video butuh mesin yang berbeda, salin berkasnya ke folder proyek itu lalu ubah impornya; jangan membengkokkan mesin bersama demi satu video.

Adegan memanggil alatnya langsung dari `kit/blender/`:

| Ceritanya di | Baris pertama `adegan_a.py` |
|---|---|
| Kampung, halaman, kamar, salju | `from jalan import *` |
| Gunung dan hutan | `from hutan import *`, benda bertahan hidup: `from barang import *` |
| Kota siang dan dapur | `from kota_siang import *` |
| Malam, pesta, kembang api | `from tempat import *`, pembuka megah: `from pesta import *`, orang banyak: `from kerumunan import *` |
| Seluruh kota dari udara | tambahkan `from kota_udara import kota_udara, pudar_jauh, langit_terang` |

Yang hanya dipakai satu video boleh ditaruh di folder `blender/` proyeknya. Jangan menyalin modul dari proyek lama.

## 2. Papan cerita

Caranya lengkap di [gaya/gambar-mengajar.md](gaya/gambar-mengajar.md).

1. **Kelompokkan kata menjadi kalimat.** Satu kalimat satu pesan. Lebih dari 4 detik dipecah menjadi beberapa bidikan 1,5–4 detik.
2. **Potong tepat di awal kata yang menunjuk gambarnya**, bukan di tengah kata.
3. **Isi delapan kolom:** id, detik, kalimat, yang harus dipahami, yang terlihat tanpa suara, kamera, bunyi bintang, yang hidup di latar.
4. **Uji setiap baris:**
   - Suaranya dimatikan. Masih mengerti?
   - Pelakunya benar? Kalimatnya "kamu", yang tampil harus tokoh utama.
   - **Skalanya benar?** "Kota", "ribuan", dan "seluruh" harus terlihat sebesar itu.
   - **Arahnya benar?** Sesudah wajahnya kaget, bidikan berikutnya menghadap ke **yang ia lihat**, bukan kembali ke dirinya.
5. **Rancang pembuka paling dulu, dan paling megah.** Enam polanya ada di [kamera/hook-kamera.md](kamera/hook-kamera.md).
6. **Tanam tandanya sejak detik 0.** Kabut, air, atau salju yang nanti jadi masalah sudah terlihat tipis di gambar pertama.
7. **Pilih 3–5 benda yang kembali** sepanjang video, dan beri satu jeda lucu sesudah bagian yang tegang.

Ukuran nyata dari video yang sudah jadi, diukur dengan `scripts/cek-tontonan.mjs`:

| Video | Panjang | Potongan | Rata-rata | Lebih dari 6 detik tanpa potongan | Nyaris diam |
|---|---|---|---|---|---|
| `hentikan-waktu` v1 | 170,9 dtk | 71 | 2,4 dtk | 2 kali | tidak ada |
| `malam-tahun-baru` v2 | 152,6 dtk | 58 | 2,6 dtk | 4 kali | tidak ada |
| `indonesia-hujan-salju` v4 | 135,0 dtk | 51 | 2,6 dtk | 3 kali | tidak ada |
| `tertinggal-di-gunung` v2 | 172,2 dtk | 63 | 2,7 dtk | 3 kali | tidak ada |

Bidikan panjang boleh, asal kameranya bergerak dan selalu ada hal baru. Yang haram itu **diam**.

## 3. Anti-malas

**Cari aset atau buat sendiri?**

| Bendanya | Caranya |
|---|---|
| Barang pabrik yang semua orang kenal: ketel, kursi plastik, sepeda, motor, pot | Cari CC0 dulu: `kit/aset/cari_aset.py`, lalu **lihat** dengan `kit/blender/lihat_aset.py`. Periksa bentuk, arah hadap, ukuran, dan jumlah titiknya. Rinciannya di [render/aset-dan-alat.md](render/aset-dan-alat.md) |
| Khas Indonesia: joglo, warung, gapura, gas melon, batik, masjid | Buat sendiri dari 2–4 foto acuan. Aset luar hampir selalu salah bentuk |
| Tokoh, hewan, dan benda yang berubah bentuk: kain, tali, salju, asap | Selalu buat sendiri |
| Jumlahnya ratusan: rumah, pohon, orang, daun | Gabungkan jadi beberapa jala (`Jala` di `kota_udara.py`, `Tumpukan` di `hutan.py`), atau kembarkan dengan `kembar()` |

**Kepadatan tiap adegan cerita:**

- Empat lapis: benda dekat lensa, tempat kejadian, latar tengah, cakrawala.
- Tiga gerakan di tiga kedalaman, satu di antaranya melintas. Alatnya `latar_hidup.py`.
- Lantai atau tanah kosong paling banyak sepertiga layar.
- Tiga sampai lima benda yang bercerita: jejak sandal di salju, jendela menyala, pagar, jemuran.
- Dua rumah bersebelahan tidak boleh sejenis atau sewarna.
- Cerita di Indonesia harus terasa Indonesia: campurkan warga berbusana khas dan rumah yang beragam dari [pustaka](pustaka/README.md#warga-berbusana-khas).

Pengecualiannya sengaja: diagram memakai latar polos, dan adegan kesepian memang dikosongkan.

**Cahaya.** Semuanya ada di `kit/blender/cahaya.py`, dengan angka dari video yang sudah jadi. Panggil satu saja per adegan, misalnya `suasana("senja")`.

![Delapan suasana cahaya](pustaka/cahaya.jpg)

`isi` = cahaya lembut yang ikut kamera supaya wajah tidak separuh gelap, diisi di `syuting(..., isi=...)`. Angka untuk hutan, senja, dan malam hutan diambil dari gambar contoh ini; di video gunung wajahnya diterangi `lampu()` biasa.

| Suasana | Fungsi | `isi` | Catatan |
|---|---|---|---|
| siang cerah | `siang()` | 6 | – |
| mendung bersalju | `pagi()` | 1,2–1,8 | Kota luas: tambah `langit_terang()` dan `pudar_jauh()` |
| hutan berkabut | `cahaya_hutan()` | 3 | Kabutnya dari `hutan.py` |
| senja | `cahaya_senja()` | 7 | Ufuk jingga, atas ungu |
| malam hutan | `cahaya_malam()` | 10 | Bulan kebiruan dari belakang. Wajah dekat: tambah satu lampu hangat lembut dari depan, misalnya senter |
| malam kampung | `malam()` | 1,7–2,6 | Selalu tambah satu lampu hangat dari depan dan satu biru dari belakang. **Hanya 1–2 lampu berbayang**, akhiri dengan `hemat_bayangan([...])`: 17 lampu = 11,5 detik per frame, 2 lampu = 4,5 detik |
| dalam rumah | `dalam_rumah()` | 6 | **Hanya untuk ruangan berdinding tertutup.** Di luar ruangan hasilnya terlalu terang dan kuning |
| diagram | `studio()` | 1,6 | Latar satu warna, butir dan panah bergaris tepi |

- Semuanya memakai `Khronos PBR Neutral`.
- Wajah separuh gelap: naikkan `isi`, jangan menaikkan matahari.
- Gambar terlalu putih: turunkan `exposure`, jangan mematikan lampu satu per satu.

## 4. Mencoba dan menilai gambar

Tulis tiap adegan sebagai `def nama(T0=..., T1=...)`, supaya membetulkan satu adegan tidak membuat laporan adegan lain basi. Contohnya di [gaya/garis-tebal-3d.md](gaya/garis-tebal-3d.md).

```powershell
node kit/blender/lembar.mjs projects/konten/<id>/blender/adegan.py <adegan> 0.2,1.0,2.5
```

1. Potret 8–12 titik waktu pada ukuran kecil (270×480): 0,05 detik sesudah tiap potongan, tengahnya, 0,05 detik sebelum potongan berikutnya, setiap kata kunci, dan gerakan tercepat.
2. **Tulis semua yang salah dulu, baru mengubah kode.** Memperbaiki satu-satu membuat cacat lain terlupa.
3. Betulkan semuanya sekaligus, lalu potret lagi.
4. Ulangi sampai daftarnya kosong. Biasanya 3–6 putaran per adegan.
5. Potret 2–3 titik dengan `--besar` (1080×1920). **Wajib** untuk wajah dekat, tangan memegang atau menunjuk, tulisan di benda, dan gambar terluas.

**Periksa dengan mata:**

- [ ] Seukuran layar HP, langsung jelas siapa sedang apa.
- [ ] Tangan: bendanya di tengah bulatan, jari hanya keluar saat menunjuk, lengan tidak menembus badan.
- [ ] Mata: tidak berkedip tepat saat harusnya kaget, kilaunya ikut hilang saat terpejam.
- [ ] Mulut: garis bibir tidak putus, gigi tidak bergerigi.
- [ ] Rambut dan kerudung: dilihat dari samping, telinga tidak menembus kain.
- [ ] Kaki: menapak saat mulai jalan dan **saat berhenti**.
- [ ] Lensa: tidak ada daun, kabel, atau orang yang menutupi layar.
- [ ] Tepi layar: tidak ada wajah atau tulisan penting yang terpotong.
- [ ] Dua bidikan berurutan: ukuran atau arahnya jelas berbeda.

**Rombak total, jangan ditambal**, kalau:

- Tanpa suara, kalimatnya tidak terbaca dari gambar.
- Sesudah dua putaran menggeser angka, masih terasa salah.
- Keluhan pemilik menyangkut **apa** yang ditunjukkan, bukan **bagaimana**.

## 5. Gerbang teknis, urut persis

```powershell
# 1. hitungan kasar, tanpa gambar
node kit/blender/lembar.mjs projects/konten/<id>/blender/adegan.py <adegan> --hitung 5
# 2. setiap frame, wajib GAGAL 0
node kit/blender/gerbang.mjs periksa projects/konten/<id>/blender/adegan.py projects/konten/<id>/renders/periksa <adegan>
# 3. buka semua lembar-lihat-*.png, lalu catat yang benar-benar terlihat
node kit/blender/gerbang.mjs dilihat projects/konten/<id>/renders/periksa <adegan> "<wajah, tangan, kaki, benda utama, latar>"
# 4. bunyi: betulkan sampai tidak ada yang tertutup
uv run projects/konten/<id>/suara.py
# 5. watermark
node kit/cek-watermark.mjs <id>
# 6. render semua adegan, aman dihentikan dan dilanjutkan. Di ujungnya semua label dipotret
node projects/konten/<id>/buat.mjs
# 7. buka semua renders/label-uji/lembar-*.jpg. Yang bertanda merah digeser di app.js, lalu potret lagi
node projects/konten/<id>/rakit.mjs label
# 8. catat yang terlihat, lalu rakit
node projects/konten/<id>/rakit.mjs dilihat "<label mana di mana, dan apa yang ada di belakangnya>"
node projects/konten/<id>/rakit.mjs
# 9. ukur videonya
node scripts/cek-tontonan.mjs explore/video/<hasil>.mp4
```

`rakit.mjs` **menolak** kalau ada label yang belum dilihat atau menutupi wajah, klip yang kurang, jumlah frame yang tidak pas, atau watermark yang salah. Label yang memang sengaja menutupi wajah diberi gaya `boleh`, misalnya `lbl("...", 1, 2, 420, "merah boleh")`. Merakit ulang hanya 7–8 menit dan versinya naik sendiri.

**Batas pemeriksa:** menembus lebih dari 1,4 cm, telapak tenggelam lebih dari 0,8 cm, pindah lebih dari 16 cm dalam satu frame, melayang lebih dari 0,4 detik, tangan kurang sampai lebih dari 1,5 cm, kamera kurang dari 5 cm dari benda, kepala kurang dari 5,5% layar selama 2,5 detik. **Jangan dilonggarkan supaya lolos.**

**MP4 akhir:** 1080×1920, 60 fps, jumlah frame = durasi × 60, `bt709`, sekitar −11,7 LUFS (pemilik meminta lebih keras, 1 Januari 2027; `rakit.mjs` menaikkannya sendiri 3 dB), puncak di bawah −1 dBFS, tanpa layar hitam, gambar beku, atau kedipan satu frame. Lalu lihat satu gambar tiap 2 detik sampai habis.

**Dengarkan sebelum menyerahkan.** Agen yang punya alat dengar wajib mendengarkan `assets/suara.wav` sampai habis dan mencatat detik yang janggal. Agen yang tidak bisa mendengar, misalnya Claude Code, wajib mengatakannya terus terang ke pemilik. Volume bisa diukur, tetapi pengucapan dan rasa bunyinya tetap dinilai pemilik.

## 6. Kebersihan repo dan antar-sesi

1. Cek `tasklist` dulu. Selama ada Blender berjalan, **jangan menyentuh `kit/blender/*.py`** dan folder `blender/` proyek itu. Laporan gerbang langsung basi, dan frame berikutnya memakai kode campuran. Kalau pemilik meminta tokohnya diubah di tengah render, hentikan dulu rendernya, betulkan, lalu ulangi gerbang (langkah 9).
2. Di PC cukup **satu Blender untuk render**, karena RAM-nya 12 GB. Tiga pratinjau kecil sekaligus pernah aman, tetapi hanya saat tidak ada render lain.
3. Ubah hanya berkas tugasmu. Jangan `stash`, `reset`, atau pindah cabang. Folder ini dipakai beberapa sesi.
4. Proyek yang sudah jadi tidak diubah, kecuali pemilik meminta. Hasil render lama tidak pernah ditimpa.
5. Sebelum mengubah adegan video jadi, simpan dulu salinan kode dan klip lamanya.
6. Semua gerak ditulis sebagai fungsi waktu: `pada(t)` menyetel segalanya untuk detik ke-t, tanpa ingatan dari frame sebelumnya. Karena itu render bisa dilanjutkan, dibagi dua, atau dipindah ke Colab.
7. Repo ini publik: tanpa transkrip orang lain, data pribadi, atau kunci. Commit dan push hanya kalau diminta.

## 7. Kegagalan yang melahirkan aturan

Tambahkan barisnya setiap kali pemilik mengoreksi sesuatu yang lolos dari pemeriksaan.

| Yang terjadi | Aturannya sekarang |
|---|---|
| Empat label menutupi wajah atau tokoh, baru ketahuan setelah dua video jadi | Langkah 12: semua label dipotret sebelum merakit |
| Jendela dibuka, yang tampil hanya halaman | Uji skala dan arah di papan cerita |
| Kaki melompat saat berhenti jalan, tidak terlihat waktu dicek selang satu frame | Gerbang resmi selalu setiap frame |
| Daun besar menutupi lensa, lolos hitungan | Semua lembar gambar wajib dibuka, bukan hanya angkanya |
| Lima detik pertama "terlalu polos" | Pembuka dirancang dan ditunjukkan paling dulu |
| Tujuh kata narator tertutup efek | Ukur per kata, bukan hanya volume keseluruhan |
| Tokoh diubah setelah semua adegan jadi, semuanya diperiksa ulang | Wajah, rambut, dan baju disetujui sekaligus di awal |
| Kabut datang mendadak di pembuka | Tandanya sudah terlihat tipis sejak detik 0 |
| Wajah yang terpotong di kiri atau kanan lolos gerbang, karena dihitung dengan layar mendatar | Gerbang sekarang menghitung dengan layar tegak |
| Kaki meluncur tepat saat berhenti jalan | `Langkah.pas()`, lihat [gerak/cara-jalan.md](gerak/cara-jalan.md#berhenti-tanpa-meluncur) |

## 8. Butuh apa, buka apa

| Kebutuhan | Berkas |
|---|---|
| Tokoh utama, warga, kucing: `hero()`, `warga()`, `kucing()` | [karakter/pemeran-setup-1.md](karakter/pemeran-setup-1.md) |
| Busana khas, pendaki, rumah, benda, kota, hutan | [pustaka/README.md](pustaka/README.md), [pustaka/tempat-dan-benda.md](pustaka/tempat-dan-benda.md) |
| Efek salju, malam, kabut, waktu berhenti | [pustaka/efek.md](pustaka/efek.md) |
| Cara jalan dan isyarat tangan | [gerak/cara-jalan.md](gerak/cara-jalan.md), [gerak/tangan-menunjuk.md](gerak/tangan-menunjuk.md) |
| Gaya gambar dan resep cahayanya | [gaya/garis-tebal-3d.md](gaya/garis-tebal-3d.md) |
| Adegan yang pesannya mirip | [gaya/adegan-keren.md](gaya/adegan-keren.md) |
| Angle siap tempel | [kamera/angle-setup-1.md](kamera/angle-setup-1.md) |
| Watermark `@ztxalfa` | [gaya/watermark.md](gaya/watermark.md) |
| Merancang tokoh baru | [pustaka/merancang-tokoh.md](pustaka/merancang-tokoh.md) |
| Render di Google Colab | [render/colab.md](render/colab.md) |
| Semua fungsi dan bunyi, tanpa kecuali | [pustaka/indeks-otomatis.md](pustaka/indeks-otomatis.md), atau `node kit/pustaka.mjs cari <kata>` |
| Video yang sudah jadi, per adegan | [belajar/README.md](belajar/README.md) |
| Mengubah kit atau mesinnya | [kit/README.md](../../../kit/README.md#mau-mengubah-apa) |

## 9. Wariskan ke video berikutnya

Ini yang membuat video ke-10 lebih mudah dan lebih bagus daripada video ke-1. `rakit.mjs` sudah menjalankan `pelajari` sendiri: gambar, kalimat, irama, dan letak kode tiap adegan masuk ke [belajar/](belajar/README.md). Yang hanya bisa dikerjakan olehmu:

1. **Tulis docstring tiap adegan**: satu kalimat tentang apa yang terlihat. Itulah yang dicari agen berikutnya.
2. **Isi `pola` dan `koreksiPemilik`** di `naskah-final/<folder>/data.json`. Koreksi ditulis sebagai kalimat pemilik dan akibatnya, bukan "sudah diperbaiki".
3. **Angkat ke kit** tokoh, benda, efek, atau bunyi yang bisa dipakai lagi. Daftarnya dicetak oleh `pelajari`. Caranya: [aturan menambah aset](pustaka/README.md#aturan-menambah-aset); untuk bunyi, tambahkan ke `kit/audio/bank_bunyi.py`.
4. **Koreksi yang berlaku umum menjadi aturan**: tambahkan barisnya di [bagian 7](#7-kegagalan-yang-melahirkan-aturan), dan kalau bisa jadikan pemeriksaan otomatis.
5. **Periksa semuanya**, lalu perbarui daftarnya:

   ```powershell
   node kit/studio.mjs pelajari <id>
   node kit/pustaka.mjs
   node kit/studio.mjs check
   node kit/studio.mjs uji          # kalau kit/blender berubah: apakah ada tampilan yang ikut berubah?
   ```

Sesudah videonya tayang dan pemilik mengirim angkanya, isi `hasil` di `data.json` lalu jalankan `pelajari` lagi. Dari situ kelihatan pembuka dan pola mana yang benar-benar ditonton.

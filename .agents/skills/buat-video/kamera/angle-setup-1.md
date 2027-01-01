# Mengatur angle di 3D Real Setup 1

Cara memilih, menulis, dan memeriksa bidikan. Semua angka di sini diambil dari dua video yang disetujui pemilik: `hentikan-waktu` ("sangat bagus") dan `malam-tahun-baru`. Contoh gambarnya ada di [adegan-keren.md](../gaya/adegan-keren.md).

## Cara berpikirnya

Untuk tiap kalimat naskah, jawab tiga hal ini dulu, baru memilih angka:

1. **Apa yang harus dipahami penonton?** Itu yang jadi fokus, bukan selalu tokohnya.
2. **Apa yang dirasakan tokohnya?** Kaget dan malu = dekat. Bangga dan bebas = rendah. Sendirian dan kecil = tinggi dan jauh.
3. **Apa bedanya dengan bidikan sebelumnya?** Ukuran atau arahnya harus berubah jelas. Kalau hampir sama, jangan dipotong.

Lalu ikuti kebiasaan ini:

- **Satu bidikan 1,5–4 detik**, rata-rata 2,5 detik. Potong tepat di awal kata penting, bukan di tengahnya.
- **Selang-seling lebar dan dekat.** Lebar untuk "di mana", dekat untuk "apa rasanya".
- **Kamera selalu bergerak sedikit**, 10–60 cm sepanjang bidikan, dan lensanya ikut berubah 1–10 mm. Ini yang membuat gambar terasa mahal. Jangan digoyang.
- **Yang bercerita ditaruh di sepertiga tengah layar.** Label di atas (mulai 178 px), caption di 905–1030 px dari tinggi 1280.
- **Wajah tokoh jangan lama menghilang.** Punggung hanya untuk memperlihatkan apa yang ia lihat, lalu segera kembali ke reaksinya. Pengecualiannya puncak cerita.

## Menulisnya

```python
S = [(detik, lensa, bukaan, kamera_awal, kamera_akhir, lihat_awal, lihat_akhir, fokus, (miring_awal, miring_akhir), "halus"), ...]
kam, potong, k = syuting(T0, T1, S, isi=2.4)
```

| Bagian | Isinya |
|---|---|
| `detik` | Detik **video**, bukan detik adegan. Bidikan berlangsung sampai baris berikutnya |
| `lensa` | Angka tetap, atau `(awal, akhir)` untuk mendekat dengan lensa |
| `bukaan` | 2–2,6 latar sangat buram; 3–4 biasa; 5–6 lebar; 8–11 semuanya tajam (diagram, kota, langit) |
| `kamera`, `lihat` | Titik `(x, y, z)` dalam meter, atau `lambda v: ...` untuk mengikuti tokoh |
| `fokus` | `lambda v: o.depan_muka()` untuk wajah. Pindah fokus: `campur_titik(benda, wajah, halus(t0, t1, v))` |
| `miring` | Derajat. Biasanya 0–4. Lebih dari 5 hanya untuk panik |
| cara | `keluar` (bawaan, cepat lalu mengerem), `halus` (gerak panjang), `lurus` (mengikuti kendaraan atau diagram), `masuk` (makin cepat ke wajah saat sadar sesuatu) |
| `isi` | Lampu isi yang ikut kamera. Siang 6, malam 1,7–2,6 |

Ukuran acuan: tokoh setinggi 1,5 m, pusat kepala 1,17 m, dan menghadap **-Y** saat `arah=0`. Jadi kamera di `y` negatif melihat wajahnya.

## Angle siap tempel

Tokoh berdiri di `(0, 0)` dan menghadap -Y. Geser angkanya sesuai letak tokohmu. Kalau tokohnya `arah=180`, balik tanda `x` dan `y`.

| Nama | Lensa, bukaan | Kamera | Lihat | Pakai saat |
|---|---|---|---|---|
| **Wajah kaget** | (44, 56), 2,6 | (0, -1,55, 1,18) → (0, -1,40, 1,17) | (0, 0, 1,16), miring 0→7 | Baru sadar sesuatu |
| **Sadar mendadak** | (34, 58), 2,4 | (,05, -2,6, 1,10) → (,02, -2,2, 1,14), `masuk` | (0, 0, 1,17), miring 0→5 | "Oh ya, jagungku!" |
| **Dada ke atas** | 42, 2,4 | (,30, -1,55, ,92) → (,18, -1,32, ,98) | (0, 0, 1,04) | Bicara, memegang benda |
| **Seluruh badan** | (24, 27), 4 | (,25, -2,9, ,48) → (,10, -2,6, ,55) | (0, 0, 1,16) | Berkacak pinggang, bangga |
| **Pahlawan dari bawah** | 22, 5 | (,25, -2,0, ,42) → (,12, -1,85, ,30) | (0, 0, 1,05), miring -5→4 | Merayakan, melompat |
| **Memutari tokoh** | (25, 23), 4 | (2,4, -2,2, ,60) → (-1,6, -2,9, ,75), `halus` | (0, 0, 1,33), miring 4→-4 | Puncak kegembiraan |
| **Dari belakang, ke langit** | 17, 5,6 | (,25, 3,15, ,62) → (,10, 3,45, ,60) | (0, -6, 4,6) → (0, -6, 5,3) | Melihat sesuatu yang raksasa. Tokoh kecil di bawah |
| **Lewat bahu** | (28, 31), 4 | 1,2 m di belakang dan 1,4 m di samping, z 1,5 | Yang ia lihat; fokus pindah dari kepala ke sana | Menemukan sesuatu |
| **Naik seperti derek** | (24, 19), 8 | (,35, 3,4, 1,55) → (0, 11,5, 9,2), `halus` | (0, -7, 1,7) → (0, -10, 3,6) | Memperlihatkan ribuan orang atau kesendirian |
| **Turun dari udara** | (20, 24), 9 | (-5,2, -10,5, 8,4) → (-1, -5,6, 2,3), `halus` | (,5, 9, 3,6) → tokoh | Memperkenalkan tempat **di tengah** video. Jangan jadi pembuka: pemilik menilainya terlalu polos |
| **Dari balik benda** | (21, 24), 3,2 | Di belakang kucing atau benda, z 2,5 | Tokoh di bawahnya, miring 3 | Pembuka yang memancing: ada yang mengintai |
| **Meja atau panggangan** | (36, 40), 3,2 | 1,0 m di samping, 1,7 m di depan, z 1,4 | Bendanya, turun 25° | Tangan bekerja, wajah masih kelihatan |
| **Jam tangan** | (40, 74), 2,4, `halus` | (,15, -1,85, 1,30) → (,06, -1,55, 1,22) | Mengikuti jamnya | Angka penting |
| **Dari lantai** | 25, 5,6 | (-,46, -2,3, ,36) → (-,42, -2,1, ,34) | (-,25, -,5, ,62) | Bahaya di depan, tokoh di belakang |
| **Hewan** | (33, 38) lalu (66, 74), 2 | 1,2 m dari kepalanya, sejajar mata | Kepala hewan | Jeda lucu. Dua bidikan: badan, lalu wajah |
| **Diagram** | 28–35, 5,6–11 | Lurus di depan, tanpa miring | Tengah diagram | Menjelaskan sebab |

Naik sepeda atau berlari, `Y(v)` adalah letak tokoh pada detik itu dan ia bergerak ke +Y:

| Nama | Lensa | Kamera | Kesan |
|---|---|---|---|
| Mengikuti dari belakang | (21, 23) | `(-1,05, Y-2,75, ,78)` → `(-,55, Y-2,55, ,95)`, lihat 4 m di depannya | Menuju tujuan |
| Mendahului dari depan | (30, 34) | `(,55, Y+2,75, 1,02)` → `(,35, Y+2,35, 1,05)` | Ekspresi sambil bergerak |
| Diam, tokoh melintas | (25, 26) | Satu titik di tepi jalan, `lihat` mengikuti tokoh | Cepat dan hidup |
| Sejajar dari samping | (24, 26) | 5–5,6 m di samping, sedikit tertinggal | Jembatan dan pemandangan |

## Urutan yang berhasil

- **Pembuka 9 detik:** satu terbangan tanpa potongan, dijelaskan di [bawah](#lima-detik-pertama).
- **Penemuan:** lewat bahu → wajah kaget → yang ia lihat, dari dekat.
- **Sebab-akibat:** kejadian → pertanyaan di wajah → diagram polos → kembali ke dunia dengan jawabannya.
- **Normal lawan akibat:** dua bidikan dengan kamera **persis sama**. Simpan angkanya di satu variabel, lalu pakai dua kali.
- **Hitung mundur:** tiap angka satu potongan, dan tiap potongan lebih dekat: lensa 24, 28, 31.
- **Puncak:** layar penuh langit 7 detik, baru reaksi wajah. Jangan memotong puncak terlalu cepat.
- **Lelucon penutup:** wajah sedih → hewan menertawakan → hewan lebih dekat lagi.

## Lima detik pertama

Cara memilih dan membuat hook, enam polanya, dan daftar periksanya ada di [hook-kamera.md](hook-kamera.md). Bagian ini merinci pola "satu terbangan".

Pembuka pertama `malam-tahun-baru` (kampung gelap dari jauh, lalu wajah diam 3 detik) ditolak pemilik: "terlalu polos, percuma jika 5 detik pertama tidak bisa menarik penonton". Penggantinya ada di `projects/konten/malam-tahun-baru/blender/pembuka.py`.

**Aturannya:**

1. **Gambar ke-0 sudah puncak.** Terang, berwarna, dan ada satu benda raksasa yang langsung terbaca. Jangan mulai dari gelap, dari diam, atau dari tokoh yang sekecil semut.
2. **Setiap detik ada kejadian baru.** Kalau satu detik bisa dihapus tanpa ada yang hilang, isi detik itu.
3. **Tokoh muncul sebelum detik ke-3** dan langsung bereaksi (kaget, menunjuk penonton), bukan berpose.
4. **Kata penting jadi benda**, bukan hanya label. "2026" menjadi angka raksasa yang ditembus kamera.
5. **Pelan → sangat cepat → berhenti mendadak.** Perubahan lajunya yang terasa seru, bukan cepat terus.

**Susunan "satu terbangan" yang dipakai:**

| Detik | Yang terjadi | Laju kamera |
|---|---|---|
| 0–1,3 | Angka raksasa di depan tiga kembang api yang sudah mekar. Satu angka lepas dan berayun | 13 → 35 m/dtk |
| 1,45 | Kamera **menembus lubang angka 0**, miring 34° | 40 m/dtk |
| 1,5–2,1 | Menukik 35° ke lautan rumah kecil | 55 m/dtk |
| 2,1–2,7 | Melesat di jalan: lampu gantung lewat di atas, warga bersorak di kiri kanan | 40 → 25 m/dtk |
| 2,9 | **Mengerem** 1,8 m di depan wajah. Tokoh tersentak, kertas warna tersapu angin | 0 |
| 3,3–4,9 | Menunjuk penonton di kata "kamu", mengangkat satu jari di kata "satu" | Hampir diam |
| 4,9–6,0 | Memutar 180° ke punggungnya | 3,5° per frame |
| 6,7 | Satu ledakan memenuhi langit tepat di kata "megah" | Diam |
| 7,7 | Potong ke wajahnya yang bersorak dari bawah | Pelan |

**Membuatnya:** `Lintasan((detik, titik), (detik, titik, laju), ...)` membuat jalur mulus. Beri `laju` nol di titik berhenti supaya tidak memantul. Arah pandang ditulis sebagai sudut selama terbang (`arah_ke(tengok, angguk)`), lalu dicampur ke wajah tokoh sebelum mengerem. Batas nyaman: putaran paling banyak **5° per frame** di 60 fps, dan teks harus terbaca minimal 1 detik.

**Jebakannya:** lampu kilat terlalu kuat membuat malam jadi siang; huruf yang ditebalkan punya duri di sudut lancip (`_huruf` memangkasnya); benda di garis terbang tampak aneh dari atas (tugu disembunyikan sampai kamera lewat); kertas warna hanya boleh lewat di sisi wajah.

## Mencoba dan memeriksa

```powershell
node kit/blender/lembar.mjs projects/konten/<id>/blender/adegan.py <adegan> 0.1,0.6,1.2,2.4,3.0
```

1. Ambil gambar di **awal, tengah, dan akhir** tiap bidikan, ditambah saat gerakan tercepat.
2. Kecilkan lembarnya. Kalau dari jauh tidak jelas siapa sedang apa, angle-nya salah.
3. Lihat dua bidikan yang berurutan bersebelahan. Kalau mirip, ubah ukurannya.
4. Buat satu gambar dengan `--besar` untuk tiap adegan, lalu periksa tangan, kaki, mata, dan tepi rambut.

## Jebakan yang sudah terjadi

| Yang terlihat | Sebabnya | Perbaikannya |
|---|---|---|
| Layar penuh satu warna selama 0,2 detik | Orang lewat menembus kamera | Taruh orang itu di belakang tokoh utama, atau pastikan jalurnya tidak melewati titik kamera |
| Tokoh terpotong di frame pertama | `lihat` mengikuti benda yang letaknya baru dihitung sesudah kamera | Sudah diatasi di `jalankan()` milik `malam-tahun-baru`. Salin versi itu |
| Kepala warga menutupi layar | Kerumunan di depan lensa | `Massa.tata(...)` menyembunyikan yang menghalangi, tetap sepanjang satu bidikan |
| Konfeti, hujan, atau asap menutupi wajah | Butir lewat di antara lensa dan kepala | Buang butir di dalam kerucut kamera-kepala dan yang kurang dari 1 m dari lensa. Contohnya di `histeris()` |
| Tangan menutupi wajah | Kamera lurus di depan benda yang diangkat | Geser kamera 30–40° ke sisi tangan yang kosong |
| Wajah separuh gelap | Hanya ada satu lampu | Naikkan `isi`, atau tambah lampu dari depan |
| Tokoh membelakangi cahaya jadi hitam | Pintu atau jendela terang di belakangnya | Lampu isi hangat di depan, ruangan di belakang diredupkan |
| Benda depan tampak raksasa | Jaraknya kurang dari 60 cm dari lensa lebar | Mundurkan, atau pakai lensa 40 ke atas |
| Fokus terlambat | Fokus menunjuk benda, bukan wajah | `o.depan_muka()`, bukan `o.MK.translation`, saat wajah lebih dekat dari 2 m |
| Diagram tidak terbaca | Latar kota di belakangnya | Latar satu warna polos |

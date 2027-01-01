# Apa Jadinya Jika Kamu Bisa Menghentikan Waktu?

Dibuat otomatis oleh `node kit/studio.mjs pelajari hentikan-waktu`. **Jangan diedit tangan:** pelajaran ditulis di [data.json](../../../../naskah-final/004-hentikan-waktu/data.json), keterangan adegan di docstring kodenya.

`hentikan-waktu` · 3D Real Setup 1 · 171 detik · 393 kata (2,26 per detik) · 21 adegan · versi 1 · menunggu penilaian pemilik

## Naskahnya

**Pembuka:** Di pagi hari yang cerah, kamu memulai hari dengan secangkir kopi. Saat kamu ingin menenggak tegukan pertama, tiba-tiba seekor kucing melompat ke arahmu.

**Penutup:** Ngomong-ngomong, kalau kamu yang ada di posisi ini, apa yang akan kamu lakukan?

**Pola yang dipakai:**

- Hook bingung pagi hari: secangkir kopi hampir tumpah ke wajah akibat kucing melompat, lalu kucing & cipratan kopi membeku di udara
- Penyadaran bertahap dengan nada bingung bersama penonton: orang diam seperti patung, gelembung udara tipis, dunia sunyi tanpa getaran udara
- Eskalasi efek fisika & keseharian: partikel foton diam membuat pandangan gelap saat berhenti, layar ponsel beku & kompor mati karena tak ada aliran oksigen/panas
- Humor kering & klimaks kesepian: tiga bulan kemudian bebas tapi sendirian ('jadi ini dunia yang dirasakan orang introvert'), pantulan kaca toko menampakkan rambut panjang & tubuh lemah karena sel tetap menua
- Happy ending callback: gagal memohon waktu jalan lagi, menyelamatkan kucing dari ujung gunting terbuka dengan menukarnya bantal, waktu kembali normal & kucing selamat

**Koreksi pemilik, jangan diulangi:**

- Hook dimulai di pagi cerah minum kopi lalu kucing melompat & air kopi hampir tumpah ke wajah
- Hapus penanda waktu kaku ('Menit pertama', 'Jam pertama', 'Hari pertama'); ganti alur mengalir penuh rasa penasaran
- Narasi harus bernada bingung bersama penonton, tidak langsung membocorkan premis di kalimat awal
- Lelucon di tengah ('jadi ini dunia yang dirasakan orang introvert') dan happy ending hangat menyelamatkan kucing
- Wajib riset minimal 2-3 video > 1 Jt views sesuai gaya naskah terpilih sebelum menulis draf baru

**Hasil tayang:** belum ada

## Iramanya

71 potongan kamera, rata-rata tiap 2,4 detik. Di 5 detik pertama: 2.4, 4.4. Lebih dari 6 detik tanpa potongan: 94.9-101.9, 135.3-146.4. Nyaris diam: tidak ada.

## Pembuka 0–6 detik

![Pembuka hentikan-waktu](hentikan-waktu-pembuka.jpg)

## Adegannya

![Adegan 1–12](hentikan-waktu-1.jpg)

![Adegan 13–21](hentikan-waktu-2.jpg)

| # | Adegan | Detik | Kalimat | Yang terlihat | Cahaya | Alat kit yang khas | Kode |
|---|---|---|---|---|---|---|---|
| 1 | `dapur1` | 0–17,3 | Di pagi hari yang cerah, kamu memulai hari dengan secangkir kopi. Saat kamu ingin menenggak tegukan pertama, tiba-tiba seekor kucing melompat ke arahmu. Saat air kopi hampir tumpah ke wajahmu, hal aneh terjadi. Kucing dan cipratan kopi itu berhenti melayang di udara. | Kucing mengintai dari atas kulkas, tokoh minum kopi, kucing melompat | langit_foto | `TokohBulat`, `Kucing`, `nilai`, `Asap`, `bingkai`, `Jam` | [adegan_a.py:46](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| 2 | `dapur2` | 17,3–27,3 | Kamu melongo kebingungan sambil berkata, kok bisa? Kamu sentuh kopi itu, tapi tak jatuh, dan kamu melihat kucing yang menabrakmu juga ikut melayang. | Waktu berhenti, kopi membeku, kamera mengitarinya | langit_foto | `TokohBulat`, `Kucing`, `nilai`, `bingkai`, `Jam`, `Asap` | [adegan_a.py:82](../../../../projects/konten/hentikan-waktu/blender/adegan_a.py) |
| 3 | `jalan` | 27,3–38,1 | Kamu bergegas keluar rumah, eh, semua orang malah diam seperti patung. Hujan pun menggantung seperti kaca. Pikiranmu berkata, waktu berhenti, tapi kenapa aku bisa bernapas? | Seluruh kota membeku, tetes hujan jadi kaca pembesar | – | `patung_kota`, `Hujan`, `TokohBulat`, `langkah`, `ke_arah`, `nilai` | [adegan_b.py:14](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| 4 | `napas` | 38,1–45,2 | Untungnya, walau waktu berhenti, ada gelembung udara tipis yang dapat kamu hirup sehingga kamu bisa bernapas. | Udara tidak bergerak, jadi sulit bernapas; paru-paru dari depan | – | `patung_kota`, `Hujan`, `TokohBulat`, `nilai`, `Asap`, `gelembung` | [adegan_b.py:58](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| 5 | `keliling` | 45,2–54,1 | Kagetmu mereda, kamu senyum sendiri dan merasa semangat menikmati keliling kota, bebas melakukan apa pun yang kamu mau. Ini keren banget! | Berlari bebas di kota beku, naik ke atas mobil, melompat | – | `patung_kota`, `Hujan`, `TokohBulat`, `langkah`, `ke_arah`, `nilai` | [adegan_b.py:92](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| 6 | `suara` | 54,1–66,2 | Tapi sebentar. Kok suaraku membisu? Aneh banget. Ternyata suara butuh getaran udara. Masalahnya, molekul udara ikut membeku, jadi dunia terasa sunyi dan senyap. | Suara butuh udara: butiran di antara dua kepala, versi normal dan beku | – | `patung_kota`, `Hujan`, `TokohBulat`, `nilai`, `Asap`, `bahan_pola` | [adegan_b.py:135](../../../../projects/konten/hentikan-waktu/blender/adegan_b.py) |
| 7 | `gelap` | 66,2–76,9 | Kamu melangkah kembali, namun di perjalanan tiba-tiba semua itu mendadak gelap gulita! Kamu kaget, kirain matamu bermasalah. Saat melangkah lagi, eh, kok terang kembali? | Cahaya meredup sampai hanya tersisa dua mata | – | `patung_kota`, `Hujan`, `TokohBulat`, `langkah`, `nilai`, `Asap` | [adegan_c.py:31](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| 8 | `foton` | 76,9–83 | Ternyata mata kita menerima partikel foton untuk melihat. Saat waktu terhenti, partikelnya ikut diam. | Penampang mata: foton dari matahari memantul di apel, masuk pupil, dan membentuk gambar terbalik di retina. | – | `ke_arah`, `nilai`, `waktu_dunia`, `gelembung`, `garis_tepi`, `Jala` | [adegan_c.py:80](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| 9 | `zona` | 83–86,4 | Makanya di bagian tertentu pandanganmu menjadi gelap. | Kota terbagi dua: ada foton berarti terang, tidak ada foton berarti gelap. | – | `patung_kota`, `Hujan`, `TokohBulat`, `langkah`, `nilai`, `Asap` | [adegan_c.py:59](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| 10 | `lapar` | 86,4–92 | Perut lapar, kamu mau pesan makan. Loh, layar ponselmu membeku dan internet mati. | Lapar, garis keroncongan di perut | – | `TokohBulat`, `ke_arah`, `nilai`, `bingkai`, `cangkir`, `Cipratan` | [adegan_c.py:137](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| 11 | `kompor` | 92–104,2 | Kamu nyalakan kompor, namun apinya tak mau hidup. Ternyata untuk menyalakan sebuah api dibutuhkan aliran oksigen dan panas yang bergerak, padahal udara ikut membeku. Jadi kamu cuma bisa makan makanan dingin. | Meja masak bersih: tokoh di belakang meja, kompor di depan. Normal lalu beku, dengan kamera yang sama. | – | `ke_arah`, `TokohBulat`, `nilai`, `kapsul`, `Jala`, `Butir` | [adegan_c.py:162](../../../../projects/konten/hentikan-waktu/blender/adegan_c.py) |
| 12 | `bosan` | 104,2–121 | Tiga bulan kemudian, rasa seru menjadi hilang. Walau kamu bebas melakukan apa pun, tak ada apa pun yang bisa dinikmati. Di tengah jutaan patung, kamu baru sadar. Kamu benar-benar sendirian. Kamu berkata dalam hati, jadi ini dunia yang dirasakan orang introvert. | Waktu lama berlalu, sendirian di kota beku | – | `patung_kota`, `Hujan`, `TokohBulat`, `ke_arah`, `nilai`, `Asap` | [adegan_d.py:13](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 13 | `cermin` | 121–131,3 | Sampai kamu lewat depan kaca toko, lalu berhenti kaku. Kamu bingung menatap bayangan itu. Siapa ini? Rambut panjang, tubuh lemah. Ternyata itu kamu sendiri! | Kaca toko. Bayangannya tokoh kembar yang dicerminkan, dan kota di balik kaca adalah pantulan jalannya. | – | `patung_kota`, `Hujan`, `TokohBulat`, `langkah`, `nilai`, `Asap` | [adegan_d.py:49](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 14 | `sel` | 131,3–137,8 | Soalnya meski dunia berhenti, sel tubuhmu tetap menua normal. Semua ini diam-diam memotong umurmu sendiri. | Atas: jam dunia diam. Bawah: sel tubuh terus membelah lalu menua. Setelah itu jam pasir umur. | – | `ke_arah`, `TokohBulat`, `nilai`, `Jam`, `kapsul`, `gelembung` | [adegan_d.py:90](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 15 | `lari` | 137,8–140,1 | Panik, kamu lari pulang, | Panik berlari pulang, kamera mundur di depannya | – | `patung_kota`, `Hujan`, `TokohBulat`, `langkah`, `nilai`, `Asap` | [adegan_d.py:153](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 16 | `mohon` | 140,1–147,4 | bingung cara memulainya lagi. Kamu geser ke samping, memejamkan mata, memohon waktu jalan lagi, namun itu sia-sia. | Memohon supaya waktu berjalan lagi | – | `TokohBulat`, `langkah`, `nilai`, `cangkir`, `Cipratan`, `turun_pinggul` | [adegan_d.py:133](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 17 | `gunting` | 147,4–156,1 | Sampai kamu melihat kucing yang sebelumnya menabrakmu ternyata hampir tertusuk oleh ujung gunting yang terbuka di lantai. Kamu pun cepat menggantinya dengan bantal. | Kucing hampir jatuh ke gunting, bantal diselipkan tepat waktu | – | `TokohBulat`, `nilai`, `cangkir`, `Cipratan`, `ruang`, `tampak` | [adegan_d.py:173](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 18 | `hidup1` | 156,1–158,1 | Seketika waktu bergerak | Jarum jam bergerak lagi, kopi tumpah ke lantai, kucing mendarat di bantal. | – | `TokohBulat`, `nilai`, `cangkir`, `Cipratan`, `ruang`, `tampak` | [adegan_d.py:199](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 19 | `hidup2` | 158,1–159,6 | kembali, kamu senang itu | Kota bergerak lagi | – | `Hujan`, `nilai`, `Asap`, `payung`, `Daun`, `Burung` | [adegan_d.py:231](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 20 | `selamat` | 159,6–165,5 | semua kembali normal, dan kucing itu selamat. Happy ending, | Rambutnya kembali seperti semula, lalu memeluk kucing yang selamat. | langit_foto | `TokohBulat`, `Kucing`, `nilai`, `bingkai`, `Jam`, `Asap` | [adegan_d.py:238](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |
| 21 | `tutup` | 165,5–170,9 | hehehe. Ngomong-ngomong, kalau kamu yang ada di posisi ini, apa yang akan kamu lakukan? | Tokoh menunjuk penonton, menjentikkan jari, dan dunia berhenti lagi. | – | `Hujan`, `TokohBulat`, `nilai`, `Asap`, `payung`, `waktu_dunia` | [adegan_d.py:269](../../../../projects/konten/hentikan-waktu/blender/adegan_d.py) |

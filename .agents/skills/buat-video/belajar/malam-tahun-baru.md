# Berburu Kembang Api Paling Megah

Dibuat otomatis oleh `node kit/studio.mjs pelajari malam-tahun-baru`. **Jangan diedit tangan:** pelajaran ditulis di [data.json](../../../../naskah-final/006-malam-tahun-baru-2027/data.json), keterangan adegan di docstring kodenya.

`malam-tahun-baru` · 3D Real Setup 1, suasana malam · 153 detik · 390 kata (2,56 per detik) · 23 adegan · versi 2 · menunggu penilaian pemilik

## Naskahnya

**Pembuka:** Malam terakhir tahun dua ribu dua enam. Kamu punya satu misi, menemukan kembang api paling megah buat menyambut tahun baru!

**Penutup:** Tulis di kolom komentar ya!

**Pola yang dipakai:**

- Hook: misi mencari kembang api paling megah di malam terakhir tahun, ditambah peringatan kecil soal jagung di panggangan
- Eskalasi: kembang api kawat, air mancur cahaya di ujung gang, kilatan di balik rumah, pesta di alun-alun, angka 2027 dari drone
- Pelajaran: suara butuh sekitar tiga detik per kilometer, jadi jeda cahaya dan suara dipakai sebagai petunjuk jarak
- Callback ganda: jagung gosong dan kucing berpita merah
- Penutup: menanyakan nonton di mana dan ditemani siapa

**Koreksi pemilik, jangan diulangi:**

- Mulai dari hal kecil sampai megah, di bawah tiga menit
- Sepeda tidak boleh muncul tiba-tiba, harus diperkenalkan dulu
- Suara robotik dan terlalu bocah ditolak
- Hitungan satu dua tiga tidak boleh berbisik
- Jangan direkam per potongan karena nadanya berubah-ubah
- Jeda antar kalimat jangan terlalu lama
- Pembuka harus semangat, setelah detik 9 santai dan tidak lebay

**Hasil tayang:** belum ada

## Iramanya

58 potongan kamera, rata-rata tiap 2,6 detik. Di 5 detik pertama: tidak ada. Lebih dari 6 detik tanpa potongan: 0.0-11.7, 77.3-85.9, 101.0-108.2, 119.6-126.6. Nyaris diam: tidak ada.

## Pembuka 0–6 detik

![Pembuka malam-tahun-baru](malam-tahun-baru-pembuka.jpg)

## Adegannya

![Adegan 1–12](malam-tahun-baru-1.jpg)

![Adegan 13–23](malam-tahun-baru-2.jpg)

| # | Adegan | Detik | Kalimat | Yang terlihat | Cahaya | Alat kit yang khas | Kode |
|---|---|---|---|---|---|---|---|
| 1 | `buka` | 0–9,2 | Malam terakhir tahun dua ribu dua enam. Kamu punya satu misi, menemukan kembang api paling megah buat menyambut tahun baru! | Pembuka satu terbangan: menembus angka 2026, menukik ke kampung, mengerem di wajah, langit pecah | malam | `panggangan`, `bahan_kilau`, `bahan_kelap`, `TokohBulat`, `ringankan`, `dunia_malam` | [pembuka.py:233](../../../../projects/konten/malam-tahun-baru/blender/pembuka.py) |
| 2 | `panggang` | 9,2–14,1 | Sebelum berangkat, kamu taruh dulu jagung di panggangan. Ingat ya, jangan ditinggal kelamaan. | Membakar jagung, bara menerangi wajah dari bawah | malam | `panggangan`, `TokohBulat`, `nilai`, `kampung_jauh`, `tiang_listrik`, `rumah` | [adegan_a.py:22](../../../../projects/konten/malam-tahun-baru/blender/adegan_a.py) |
| 3 | `kawat` | 14,1–23,5 | Kamu mulai dari yang paling kecil. Sebatang kembang api kawat di tangan. Cesss, percikannya menari sebentar, lalu mati. Kamu bengong. Kok cuma segini? | Kembang api kawat dari dekat | malam | `panggangan`, `TokohBulat`, `nilai`, `Kawat`, `kampung_jauh`, `tiang_listrik` | [adegan_a.py:38](../../../../projects/konten/malam-tahun-baru/blender/adegan_a.py) |
| 4 | `sorak` | 23,5–29 | Eh, dari ujung gang terdengar anak-anak bersorak. Kamu ambil sepeda di teras, lalu meluncur ke sana pakai sandal jepit. | Lewat bahu ke keramaian ujung gang, lalu naik sepeda | malam | `Pancur`, `TokohBulat`, `nilai`, `kampung_jauh`, `tiang_listrik`, `umbul` | [adegan_b.py:32](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| 5 | `pancur` | 29–36,9 | Ada air mancur cahaya setinggi pinggang! Seekor kucing tetangga ikut nonton dari atas pagar, matanya bulat, dan ada pita merah di dahinya. | Air mancur cahaya dan kucing tetangga yang menonton | malam | `Pancur`, `TokohBulat`, `nilai`, `kampung_jauh`, `tiang_listrik`, `umbul` | [adegan_b.py:50](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| 6 | `misi` | 36,9–40,1 | Indah sih, tapi kamu punya misi yang harus diselesaikan. | Tokoh bertekad mencari yang lebih megah | malam | `Pancur`, `TokohBulat`, `nilai`, `kampung_jauh`, `tiang_listrik`, `umbul` | [adegan_b.py:66](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| 7 | `merah` | 40,1–50,5 | Tiba-tiba langit di balik rumah menyala merah. Kamu menoleh, ada kilatan cahaya indah di sana. Satu, dua, tiga, baru terdengar boom! Lho, kok suaranya telat? | Kilatan merah, hitungan 1-2-3, baru terdengar BOOM | malam | `Pancur`, `TokohBulat`, `bahan_kilau`, `nilai`, `kampung_jauh`, `tiang_listrik` | [adegan_b.py:79](../../../../projects/konten/malam-tahun-baru/blender/adegan_b.py) |
| 8 | `balkon` | 50,5–59,8 | Kamu penasaran, lalu pulang dan naik ke balkon. Kilatan hijau muncul. Kali ini kamu hitung. Satu, dua, tiga, boom! Sama persis. | Membuktikan jeda suara dari balkon | malam | `ke_arah`, `TokohBulat`, `langkah`, `bahan_kilau`, `nilai`, `kampung_jauh` | [adegan_c.py:14](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| 9 | `sebab` | 59,8–69,8 | Ternyata cahaya dan suara berangkat berbarengan, tapi kecepatannya beda jauh. Cahaya sampai ke matamu hampir seketika. Sementara suara butuh sekitar tiga detik untuk menempuh satu kilometer. | Diagram cahaya cepat dan suara lambat di atas penggaris 1 km | malam | `TokohBulat`, `ke_arah`, `bahan_kilau`, `nilai`, `pantul`, `bloom` | [adegan_c.py:49](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| 10 | `peta` | 69,8–74,7 | Jadi, hitunganmu tadi adalah petunjuk! Kembang api itu muncul sekitar satu kilometer dari rumahmu. | Peta kota dari atas dengan titik-titik yang berjalan | malam | `ke_arah`, `bahan_kilau`, `nilai`, `peta`, `bloom`, `Mekar` | [adegan_c.py:79](../../../../projects/konten/malam-tahun-baru/blender/adegan_c.py) |
| 11 | `kayuh` | 74,7–77,3 | Kamu langsung naik sepeda lagi dan mengayuh ke arah cahaya. | Mengayuh sepeda di jalan kampung | malam | `TokohBulat`, `nilai`, `rumah`, `titik_lampu`, `bahan_pola`, `Jala` | [adegan_d.py:29](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| 12 | `jembatan` | 77,3–80,5 | Di dekat jembatan, kali ini suaranya telat hanya dua detik. | Bersepeda di jembatan, dilihat sejajar dari samping | malam | `ke_arah`, `bahan_kilau`, `TokohBulat`, `nilai`, `titik_lampu`, `bloom` | [adegan_d.py:41](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| 13 | `pasar` | 80,5–85,9 | Lewat pasar, tinggal satu detik. Makin dekat, suaranya makin cepat menyusul, dan dadamu ikut bergetar. | Melewati pasar malam | malam | `TokohBulat`, `nilai`, `langkah`, `umbul`, `rumah`, `titik_lampu` | [adegan_d.py:80](../../../../projects/konten/malam-tahun-baru/blender/adegan_d.py) |
| 14 | `tiba` | 85,9–92 | Sampai di alun-alun, kamu melongo. Ribuan orang melihat ke arah langit. Tukang bakso sampai berhenti mengaduk kuah. | Tiba di alun-alun, kamera naik seperti derek memperlihatkan ribuan orang | malam | `Massa`, `TokohBulat`, `ke_arah`, `bahan_kilau`, `nilai`, `titik_lampu` | [adegan_e.py:72](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| 15 | `jam` | 92–96,8 | Jam di tanganmu menunjukkan pukul sebelas lewat lima puluh sembilan malam. Jantungmu mulai berdebar. | Jam tangan 23:59 dan jantung berdebar | malam | `Massa`, `TokohBulat`, `ke_arah`, `nilai`, `titik_lampu`, `lampu_gantung` | [adegan_e.py:95](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| 16 | `mundur` | 96,8–101 | Semua orang menghitung bersama. Tiga, dua, satu! | Hitung mundur tiga, dua, satu yang makin dekat | malam | `Massa`, `TokohBulat`, `nilai`, `titik_lampu`, `lampu_gantung`, `bahan_pola` | [adegan_e.py:110](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| 17 | `mekar` | 101–111,2 | Langit pun langsung mekar dipenuhi warna. Merah, hijau, biru, emas, bersusun sampai menutupi bintang. Kali ini cahaya dan suaranya hampir bersamaan! | Puncak kembang api memenuhi langit | malam | `Massa`, `TokohBulat`, `bahan_kilau`, `nilai`, `titik_lampu`, `lampu_gantung` | [adegan_e.py:123](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| 18 | `drone` | 111,2–119,6 | Tapi tunggu, kejutannya belum habis. Ratusan drone naik pelan-pelan, lalu menyusun angka raksasa. Dua ribu dua tujuh! Kamu merinding. | Ratusan drone membentuk angka 2027 | malam | `Massa`, `TokohBulat`, `bahan_kilau`, `nilai`, `Drone`, `titik_lampu` | [adegan_e.py:158](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| 19 | `histeris` | 119,6–130,4 | Semua orang ikut histeris, berteriak menyambut tahun baru! Kamu senyum-senyum bangga sambil berkata, Misi selesai! Tapi, kok kayak ada yang kelupaan, ya? Oh ya, jagungku! | Bersorak, lalu teringat jagungnya | malam | `Massa`, `TokohBulat`, `bahan_kilau`, `nilai`, `jagung`, `Drone` | [adegan_e.py:172](../../../../projects/konten/malam-tahun-baru/blender/adegan_e.py) |
| 20 | `ngebut` | 130,4–132,7 | Kamu ngebut pulang, sepedamu sampai berderit. | Mengayuh pulang secepatnya | malam | `TokohBulat`, `bahan_kilau`, `nilai`, `rumah`, `titik_lampu`, `Semburan` | [adegan_f.py:7](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| 21 | `ibu` | 132,7–136,1 | Asap tipis memenuhi halaman. Untung apinya sudah dimatikan Ibu. | Ibu menunggu di rumah | malam | `panggangan`, `TokohBulat`, `bahan_kilau`, `langkah`, `nilai`, `kampung_jauh` | [adegan_f.py:23](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| 22 | `gosong` | 136,1–142,6 | Tapi jagung bakarmu gosong hitam semua, dan si kucing berpita merah muncul lagi, seperti menertawakanmu. | Jagung gosong dan kucing yang menertawakan | malam | `panggangan`, `TokohBulat`, `KucingBulu`, `bahan_kilau`, `nilai`, `kampung_jauh` | [adegan_f.py:37](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |
| 23 | `tutup` | 142,6–152,6 | Selamat menyambut tahun baru dua ribu dua tujuh! Nah, sekarang mimin mau nanya nih, kamu nonton kembang api malam ini di mana dan ditemani siapa? Tulis di kolom komentar ya! | Pesta kecil di rumah dan pertanyaan untuk penonton | malam | `panggangan`, `TokohBulat`, `KucingBulu`, `bahan_kilau`, `nilai`, `kampung_jauh` | [adegan_f.py:55](../../../../projects/konten/malam-tahun-baru/blender/adegan_f.py) |

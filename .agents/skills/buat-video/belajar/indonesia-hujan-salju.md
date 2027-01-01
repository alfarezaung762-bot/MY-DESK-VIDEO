# Indonesia Tiba-Tiba Hujan Salju

Dibuat otomatis oleh `node kit/studio.mjs pelajari indonesia-hujan-salju`. **Jangan diedit tangan:** pelajaran ditulis di [data.json](../../../../naskah-final/007-indonesia-hujan-salju/data.json), keterangan adegan di docstring kodenya.

`indonesia-hujan-salju` · 3D Real Setup 1 · 135 detik · 348 kata (2,58 per detik) · 25 adegan · versi 6 · menunggu penilaian pemilik

## Naskahnya

**Pembuka:** Kaki menggigil, napas berasap, jendela berembun. Begitu kamu buka, kamu langsung melongo.

**Penutup:** Tulis di kolom komentar.

**Pola yang dipakai:**

- Hook: tiga tanda dingin beruntun (kaki, napas, jendela), baru jawabannya dibuka: halaman bersalju di Bekasi
- Kontras fakta: negara khatulistiwa, es abadi hanya di Puncak Jaya
- Senang dulu (boneka salju, antre bakso), lalu berbalik di kalimat 'Tapi sebentar'
- Sebab-akibat sehari-hari: ban, kabel, atap, padi, ventilasi
- Lelucon penutup: jemuran yang gagal kering, lalu pertanyaan untuk komentar

**Koreksi pemilik, jangan diulangi:**

- Pembuka gayung bak mandi ditolak, diganti 'Kaki menggigil, napas berasap, jendela berembun'
- Gerobak bakso diserbu dianggap tidak masuk akal, diganti orang rela antre panjang
- Nada narator yang heboh dan berseru ditolak; Puck yang stabil diterima
- Baju tidur garis tidak dipakai lagi, hero memakai batik
- Pembuka harus benar-benar memancing penonton
- Suara video (v5) diminta "di perbesar sedikit"; dinaikkan 3 dB menjadi -11,8 LUFS di v6

**Hasil tayang:** belum ada

## Iramanya

52 potongan kamera, rata-rata tiap 2,5 detik. Di 5 detik pertama: 4.3. Lebih dari 6 detik tanpa potongan: 27.4-37.0, 47.7-54.4. Nyaris diam: tidak ada.

## Pembuka 0–6 detik

![Pembuka indonesia-hujan-salju](indonesia-hujan-salju-pembuka.jpg)

## Adegannya

![Adegan 1–12](indonesia-hujan-salju-1.jpg)

![Adegan 13–24](indonesia-hujan-salju-2.jpg)

![Adegan 25–25](indonesia-hujan-salju-3.jpg)

| # | Adegan | Detik | Kalimat | Yang terlihat | Cahaya | Alat kit yang khas | Kode |
|---|---|---|---|---|---|---|---|
| 1 | `kamar` | 0–6,6 | Kaki menggigil, napas berasap, jendela berembun. Begitu kamu buka, kamu langsung melongo. | Tidur dengan kaki menyembul dan es yang tumbuh, terbangun kedinginan, lalu lari membuka jendela. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `Selimut` | [adegan_a.py:8](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_a.py) |
| 2 | `halaman` | 6,6–12,3 | Halaman rumah, genteng tetangga, sampai pohon mangga tertutup serbuk putih dingin. | Satu terbangan: dari balik punggungnya keluar lewat jendela, melewati genteng dan mangga tetangga, lalu naik sampai satu kota Bekasi terlihat putih. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `kota_udara` | [adegan_a.py:59](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_a.py) |
| 3 | `sentuh` | 12,3–18,6 | Kamu sentuh sedikit sambil berkata, tunggu, ini salju? Kok bisa? Di Bekasi pula? | Telunjuk mencolek salju di kusen, wajah bingung | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `nilai` | [adegan_a.py:84](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_a.py) |
| 4 | `fakta` | 18,6–27,4 | Padahal negara kita tepat di garis khatulistiwa, es abadi aja cuma ada di Puncak Jaya, Papua, itu pun hampir habis mencair karena bumi makin panas! | Bola dunia, garis khatulistiwa, dan es Puncak Jaya yang mencair | studio, pagi | `TokohBulat`, `ke_arah`, `nilai`, `payung`, `loncat`, `muncul` | [adegan_b.py:29](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_b.py) |
| 5 | `jatuh` | 27,4–32 | Tapi entah kenapa, pagi ini suhu mendadak jatuh di bawah nol derajat! | Kampung yang masih hangat, termometer raksasa jatuh dari 30 ke -3, salju menyapu semuanya. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `ke_arah` | [adegan_b.py:51](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_b.py) |
| 6 | `heboh` | 32–37,9 | Warga langsung heboh keluar rumah, pakai jaket tipis dan sandal jepit! Ada yang bikin boneka salju, ada yang foto-foto, | Warga berlari ke jalan, membuat boneka salju, lalu foto bersama | pagi | `gapura`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `nilai` | [adegan_c.py:27](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| 7 | `antre` | 37,9–42,9 | bahkan banyak orang yang rela antre panjang demi seporsi kuah bakso panas! | Kamera menyusuri antrean panjang sampai ke gerobak, lalu mangkuk bakso yang mengepul. | pagi | `gapura`, `banner`, `salju_ragam`, `ke_arah`, `TokohBulat`, `bahan_kilau` | [adegan_c.py:63](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| 8 | `libur` | 42,9–46,1 | Rasanya kayak lagi liburan ke luar negeri gratis. | Baskom cuci ditarik tetangga seperti kereta salju, lalu hero bersantai ala resor di kursi plastik. | pagi | `gapura`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `ke_arah` | [adegan_c.py:92](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| 9 | `ragu` | 46,1–52 | Tapi sebentar. Walau kamu senang salju terus berjatuhan, kekacauan mulai muncul. | Hero menikmati salju, lalu satu per satu tanda bahaya muncul di belakangnya. | pagi | `gapura`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `nilai` | [adegan_c.py:114](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_c.py) |
| 10 | `licin` | 52–54,4 | Jalanan aspal berubah licin seperti kaca, | Hero kehilangan keseimbangan di aspal es sementara mobil berputar pelan di belakangnya. | pagi | `gapura`, `banner`, `salju_ragam`, `TokohBulat`, `nilai`, `bahan_es` | [adegan_d.py:7](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| 11 | `ban` | 54,4–57,3 | soalnya kendaraan di sini tak punya ban khusus salju. | Ban biasa berputar di tempat; ban salju berpaku menggigit es dan maju. | studio, pagi | `ke_arah`, `nilai`, `bahan_salju`, `SemburSalju`, `HujanSalju`, `kunci` | [adegan_d.py:18](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| 12 | `gelincir` | 57,3–59,2 | Motor mudah tergelincir, | Motor selip pelan: motornya rebah, pengendaranya meluncur duduk sambil berputar. Tidak ada yang terluka. | pagi | `gapura`, `banner`, `salju_ragam`, `TokohBulat`, `nilai`, `tiang_listrik` | [adegan_d.py:41](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| 13 | `macet` | 59,2–60,3 | jalanan macet, | Dua lajur mobil bersalju yang tidak bergerak, dilihat dari atas. | pagi | `gapura`, `banner`, `salju_ragam`, `bahan_kilau`, `tiang_listrik`, `bertutup` | [adegan_d.py:57](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| 14 | `kabel` | 60,3–65,7 | dan kabel listrik mulai berat menanggung tumpukan es. Listrik di beberapa tempat pun langsung padam. | Kabel listrik melengkung dibebani es, lalu lampu kampung padam bergantian sampai gelap. | pagi | `gapura`, `banner`, `salju_ragam`, `ke_arah`, `TokohBulat`, `bahan_kilau` | [adegan_d.py:68](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_d.py) |
| 15 | `derit` | 65,7–71,1 | Belum selesai. Kamu mendengar suara berderit keras dari atas plafon rumahmu. Kaget banget! | Gelap, senter menyorot plafon yang retak, lalu kepingnya jatuh | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `ke_arah`, `nilai` | [adegan_e.py:21](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_e.py) |
| 16 | `basah` | 71,1–75,1 | Ternyata ini salju basah, yang jauh lebih berat dan padat daripada salju kering. | Dua ember sama besar di ujung pikulan bambu: salju kering di kiri, salju basah di kanan yang jauh lebih berat. | studio, pagi | `TokohBulat`, `ke_arah`, `nilai`, `bahan_salju`, `cincin`, `SemburSalju` | [adegan_e.py:36](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_e.py) |
| 17 | `atap` | 75,1–83,6 | Masalahnya, atap rumah kita dirancang untuk mengalirkan air hujan, bukan menahan beban es. Kalau salju terus menumpuk, atap rumah bisa ambruk sewaktu-waktu. | Maket rumah: hujan mengalir di genteng, salju menumpuk, kuda-kuda melengkung sampai patah. | studio, pagi | `TokohBulat`, `nilai`, `bahan_salju`, `loncat`, `bahan_foto`, `SemburSalju` | [adegan_e.py:57](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_e.py) |
| 18 | `sawah` | 83,6–91 | Parahnya lagi, tanaman padi kita biasanya tumbuh hangat di suhu dua puluh sampai tiga puluh lima derajat. Begitu suhu jatuh ke titik beku, | Sawah hangat di bawah matahari, lalu titik beku menyapu dari kejauhan. | pagi | `TokohBulat`, `bahan_kilau`, `nilai`, `khas`, `rumah`, `bloom` | [adegan_f.py:45](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| 19 | `sel` | 91–93,2 | kristal es merusak sel tanaman. | Di dalam daun: sel hijau montok, kristal es tumbuh, menusuk dinding sel sampai isinya keluar. | pagi | `nilai`, `bloom`, `bahan_salju`, `SemburSalju`, `muncul` | [adegan_f.py:58](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| 20 | `gagal` | 93,2–96,8 | Sawah dan kebun buah tropis terancam gagal panen massal. | Padi rebah membeku dan mangga rontok; petani memegang kepalanya. | pagi | `TokohBulat`, `bahan_kilau`, `nilai`, `bertutup`, `hamparan`, `selimut` | [adegan_f.py:78](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| 21 | `dingin` | 96,8–103,5 | Sayangnya, di dalam rumah pun kamu tetap menggigil. Soalnya rumah kita banyak ventilasi dan tak punya pemanas ruangan. | Hero terbungkus selimut, angin dingin masuk dari lubang angin, dan satu-satunya alat di kamar cuma kipas angin. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `nilai` | [adegan_f.py:91](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| 22 | `arang` | 103,5–107,2 | Jadi jangan nekat bakar arang di kamar tertutup, gas beracunnya sangat berbahaya. | Peringatan: kotak kaca bertanda kamar tertutup terisi gas ungu dari anglo; hero di luar menyilangkan tangan. | studio, pagi | `TokohBulat`, `ke_arah`, `bahan_kilau`, `nilai`, `AsapHalus`, `cincin` | [adegan_f.py:115](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_f.py) |
| 23 | `cair` | 107,2–116,5 | Setelah berhari-hari menggigil, akhirnya awan gelap pecah dan matahari bersinar terik lagi. Salju pun mencair deras, menyisakan becek dan lumpur di mana-mana. | Awan gelap membelah, matahari muncul, genteng menetes, dan halaman berubah jadi lumpur. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `nilai`, `bahan_embun` | [adegan_g.py:39](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |
| 24 | `jemur` | 116,5–129 | Kamu keluar rumah dengan lega, siap menjemur baju yang tak kering-kering. Eh, baru satu baju digantung, tetanggamu berteriak menunjuk langit mendung lagi. Kamu langsung melongo, menyambar jemuran sambil bergumam, sudahlah, panas terik jauh lebih enak! | Satu baju baru digantung, tetangga menunjuk langit mendung, dan hero menyambar jemurannya. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `ke_arah`, `nilai` | [adegan_g.py:74](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |
| 25 | `tutup` | 129–135 | Ngomong-ngomong, kalau besok Indonesia beneran turun salju, hal pertama apa yang bakal kamu lakukan? Tulis di kolom komentar. | Hero dan warga menatap penonton; satu butir salju mendarat di hidungnya. | pagi | `perabot_kamar`, `banner`, `salju_ragam`, `TokohBulat`, `bahan_kilau`, `nilai` | [adegan_g.py:103](../../../../projects/konten/indonesia-hujan-salju/blender/adegan_g.py) |

# Katalog adegan yang berhasil (3D Real Setup 1)

Kumpulan adegan dari dua video yang disetujui pemilik. Cari yang pesannya mirip dengan kalimat naskahmu, buka fungsinya, lalu salin caranya. **Tiru cara membuatnya, jangan ceritanya.** Angka kameranya dijelaskan di [angle-setup-1.md](../kamera/angle-setup-1.md).

Berkas adegan: `projects/konten/hentikan-waktu/blender/adegan_*.py` dan `projects/konten/malam-tahun-baru/blender/adegan_*.py`. Jangan mengubah aslinya.

Semua gambar efek, tempat, dan benda dikumpulkan di [pustaka](../pustaka/README.md).

## Yang membuat adegan terasa keren

1. **Satu adegan, satu kejutan kecil.** Kucing menatap dari balik kulkas, tetes hujan jadi kaca pembesar, tukang bakso berhenti mengaduk.
2. **Penonton melihat sebabnya, bukan hanya mendengarnya.** Udara jadi butiran, suara jadi gelombang yang turun di penggaris.
3. **Skala berubah.** Dari jam tangan ke ribuan orang hanya dalam lima detik.
4. **Latar punya kesibukan sendiri.** Ada warga, asap, umbul-umbul, dan lampu yang bergerak walau tidak diceritakan.
5. **Cahaya ikut bercerita.** Wajah memerah saat kilatan merah, dan bara menyala dari bawah.
6. **Ada jeda lucu** tiap 20–30 detik, biasanya hewan atau wajah tokoh.

## Siang: "hentikan-waktu"

![24 bidikan hentikan-waktu](adegan-hentikan-waktu.jpg)

| No | Pesan | Yang membuatnya bekerja | Fungsi |
|---|---|---|---|
| 1 | Pagi biasa, tapi ada yang mengintai | Dibuka dari belakang kepala kucing, tokoh kecil di bawah, kamera sedikit miring | `dapur1` |
| 2–3 | Tokoh mau minum, kucing bersiap | Fokus pindah dari cangkir ke kucing di latar, lalu langsung wajah kucing | `dapur1` |
| 4–5 | Waktu berhenti saat kopi tumpah | Kopi membeku jadi patung (`Cipratan`), kamera **mengitarinya** supaya terasa 3D | `dapur1`, `dapur2` |
| 6 | Seluruh kota membeku | Kamera naik dari belakang tokoh yang berlari. Warga patung dengan kegiatan masing-masing | `jalan` |
| 7 | Tetes hujan menggantung | Satu tetes jadi lensa: tetes dan orang di baliknya dibesarkan dalam lingkaran | `jalan` |
| 8–10 | Bebas berbuat apa saja | Kamera ikut berlari, lalu dari bawah saat berdiri di atas mobil, lalu melompat | `keliling` |
| 11 | Suara butuh udara yang bergetar | **Latar polos**, dua kepala di tepi, butir udara di tengah. Versi normal dan beku memakai kamera yang sama | `suara` |
| 12, 16 | Sunyi, sendirian, lalu waktu berlalu | Kamera naik menjauh sampai tokoh jadi titik kecil | `suara`, `bosan` |
| 13 | Mata butuh cahaya | Bola mata dibelah. Foton berjalan dari matahari ke apel, lalu ke mata | `foton` |
| 14–15 | Lapar, tapi kompor tidak menyala | Garis keroncongan kecil di perut, lalu butir oksigen diam di atas kompor | `lapar`, `kompor` |
| 17–18 | "Orang itu ternyata kamu" | Lewat bahu ke cermin, dekat ke pantulan, baru wajah asli memenuhi layar | `cermin` |
| 19 | Panik berlari pulang | Kamera mundur di depan tokoh, burung dan warga tetap beku | `lari` |
| 20–21 | Bahaya: kucing akan jatuh ke gunting | Kamera di lantai, gunting raksasa di depan, titik-titik memperlihatkan arah jatuh | `gunting` |
| 22 | Menyelamatkan tepat waktu | Bantal masuk layar dari samping dengan blur gerak | `gunting` |
| 23 | Waktu berjalan lagi | Jam memenuhi layar, detiknya bergerak dengan satu bunyi "tik" | `hidup1` |
| 24 | Lega | Kucing di pangkuan, matanya menyipit senang | `selamat` |

Layar yang sepenuhnya gelap dengan dua mata menyala ada di `gelap` (70,4–74,3 dtk). Itu disengaja, bukan kesalahan render.

## Malam: "malam-tahun-baru"

![24 bidikan malam-tahun-baru](adegan-malam-tahun-baru.jpg)

| No | Pesan | Yang membuatnya bekerja | Fungsi |
|---|---|---|---|
| 1 | Malam tahun baru di kampung | Versi lama, **ditolak karena terlalu polos**. Turun pelan dari udara | `buka_v1` |
| 2 | Punya misi | Versi lama. Senyum miring sangat dekat, tetapi diam 3 detik | `buka_v1` |
| **Baru** | **Pembuka yang menahan penonton** | Satu terbangan: menembus angka 2026, menukik ke kampung, mengerem di depan wajah, lalu langit pecah. Gambarnya di [bawah](#pembuka-yang-menggantikan-bidikan-1-dan-2) | `pembuka.py`, `buka` |
| 3 | Jagung ditaruh di panggangan | Dari samping atas. Bara menerangi wajah dari bawah, tangan benar-benar memegang jagung | `panggang` |
| 4 | Kembang api kawat | Dekat sekali. Percikannya bercabang dan berubah tiap frame (`Kawat`), wajah ikut terang | `kawat` |
| 5 | Ada keramaian di ujung gang | Lewat bahu, fokus pindah dari kepala ke air mancur cahaya | `sorak` |
| 6 | Berangkat naik sepeda | Kamera ikut di samping, pedal dan kaki benar-benar berputar (`Sepeda`) | `sorak` |
| 7 | Air mancur cahaya setinggi pinggang | Bola cahaya tidak menutupi warga. Bunga api jatuh melengkung ke tanah (`Pancur`) | `pancur` |
| 8 | Kucing tetangga ikut menonton | Dua bidikan: badan, lalu wajahnya saja. Bulu tertiup angin | `pancur` |
| 9 | Kilatan merah di balik rumah | Dari bawah dan belakang. Seluruh halaman ikut memerah sekejap | `merah` |
| 10 | "Kok suaranya telat?" | Hitungan 1, 2, 3 besar di layar, baru BOOM dan wajah kaget | `merah` |
| 11 | Membuktikan dari balkon | Kamera di belakang bahu, kilatan hijau muncul di atas atap | `balkon` |
| 12 | Cahaya cepat, suara lambat | Penggaris 1 km dengan tiga tanda detik. Bola cahaya langsung sampai, gelombang turun pelan | `sebab` |
| 13 | Jaraknya bisa dihitung | Peta kota dari atas, titik-titik berjalan dari rumah ke alun-alun | `peta` |
| 14–16 | Makin dekat, jedanya makin pendek | Tiga tempat, tiga arah kamera, dan tiap BOOM lebih cepat menyusul | `kayuh`, `jembatan`, `pasar` |
| 17 | Ribuan orang | Naik seperti derek dari punggung tokoh. `Massa` membuat patung yang memantul | `tiba` |
| 18 | Semua terpaku | Tukang bakso berhenti mengaduk dan mendongak. Sendoknya diam | `tiba` |
| 19 | 23:59 | Jam tangan digital, detiknya berjalan, lalu gambar hati berdebar di dada | `jam` |
| 20 | Tiga, dua, satu | Tiap angka satu potongan yang makin dekat, dan warga ikut melompat | `mundur` |
| 21 | Langit mekar | Garis cahaya **melesat naik** 0,85 detik sebelum tiap ledakan. Warna lama jatuh saat yang baru mekar | `mekar` |
| 22 | Ratusan drone membentuk 2027 | Titik naik acak, menyusun angka putih, lalu tiap angka berubah jadi emas | `drone` |
| 23 | "Jagungku!" | Gelembung pikiran berisi jagung, lalu wajah panik dengan lensa yang makin rapat | `histeris` |
| 24 | Pesta di rumah | Kembali ke tempat pertama, semua tokoh bersama, dan pertanyaan untuk penonton | `tutup` |

### Pembuka yang menggantikan bidikan 1 dan 2

![Pembuka satu terbangan](adegan-pembuka-terbang.jpg)

Urutan dan lajunya dijelaskan di [angle-setup-1.md](../kamera/angle-setup-1.md#lima-detik-pertama). Belum dinilai pemilik saat catatan ini ditulis (31 Desember 2026).

## Cara membuat efeknya

| Efek | Alat | Kunci supaya bagus |
|---|---|---|
| Kembang api di langit | `Mekar(tempat, detik, warna, jari, jumlah, lama, jenis, naik=.85)` di `malam.py` | Pilih `bola`, `inti`, atau `jurai`. Tiap garis menghadap kamera, melambat, lalu jatuh dan memudar. Lampunya menerangi tokoh |
| Kembang api jauh bergiliran | `Latar(...)` di `tempat.py` | Jarak antar ledakan 0,5–0,7 detik dengan warna bergantian |
| Percikan dan air mancur | `Kawat`, `Pancur`, `Semburan` | Putih di tengah, emas di ujung. Jejaknya dihitung dari gerak sebenarnya |
| Asap | `AsapHalus`, `AsapLangit` | Banyak cakram lembut menghadap kamera. Jangan satu bola asap |
| Benda membeku | `Cipratan`, `Hujan`, `patung(beku(o), M)` | Ukur sudut lewat orbit kamera supaya terlihat benar-benar 3D |
| Butir udara, oksigen, foton | `Butir` di `panggung.py` | Bergaris tepi, warna satu, latar polos |
| Gelembung pikiran | `histeris()` | Gelembung di sisi kosong layar, muncul satu-satu dari kepala |
| Angka raksasa berlampu | `AngkaLampu` di `pesta.py` | Bingkai emas, muka merah, bohlam menyala bergiliran. Tiap angka bisa diayunkan sendiri |
| Kampung dan kota dari udara | `dunia_malam()` | Semua rumah digabung jadi satu jala, cahaya jalannya lingkaran lembut (`kolam_cahaya`), bukan ratusan lampu |
| Kertas warna tersapu angin | `Kertas` | Hanya di sisi kiri dan kanan wajah |
| Angka dari titik | `Drone` | Titik diambil dari huruf, lalu tiap titik punya jalur sendiri |
| Mata tertawa kucing "^ ^" | `gosong()` | Mata biasa disembunyikan, garis lengkung dimunculkan |

Kembang api hanya diperlihatkan sebagai tontonan. Jangan menampilkan cara membuat, merakit, atau menyalakannya.

## Musim dingin: alat dari "indonesia-hujan-salju"

Belum dinilai pemilik saat catatan ini ditulis (31 Desember 2026). Kodenya di `projects/konten/indonesia-hujan-salju/blender/`.

| Efek | Alat | Kunci supaya bagus |
|---|---|---|
| Semua benda bersalju | `selimuti(q, kecuali)` di `salju.py` | Permukaan yang menghadap ke atas memutih. `q` bisa dianimasikan 0 ke 1, jadi kampung berubah di depan mata |
| Salju tebal di atap dan pagar | `bertutup()`, `selimut(papan, tebal)`, `gundukan`, `hamparan` | Tepinya membulat. Tanah kerasnya 2–3 cm di bawah salju supaya kaki tidak melayang |
| Es menusuk dari lantai | `PecahEs(titik)` dan `bahan_embun` | Waktu muncul menurut jarak ke kamera, jadi esnya berlari ke arah penonton |
| Napas berasap | `Napas` | Titik mulutnya mengikuti `o.MK` |
| Pohon mangga | `pohon_mangga(p, tinggi, salju_=...)` | Daun buatan sendiri, jauh lebih ringan daripada pohon foto |
| Jalan selicin kaca | `jalan(es=True)` di `jalan.py` | Bahan licin memantulkan gedung dan tokoh |
| Sapuan beku | `bekukan(awalan)` di `adegan_f.py` | Warnanya menyapu menurut letak, bukan serentak |
| Butiran terlempar | `SemburSalju(kejadian)` | Satu jala untuk ratusan butir. Dipakai juga untuk lumpur, bunga api, dan cairan |
| Membuang bagian model yang menyatu | `pangkas(g, buang)` | Misalnya topi boneka salju diganti caping |

## Menambah adegan ke katalog ini

Setelah pemilik memuji sebuah adegan, tambahkan satu baris: pesannya, yang membuatnya bekerja, dan nama fungsinya. Kalau ia mengkritik, tulis di [catatan-tuning.md](../naskah/catatan-tuning.md).

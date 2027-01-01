# Tertinggal Rombongan di Gunung

Dibuat otomatis oleh `node kit/studio.mjs pelajari tertinggal-di-gunung`. **Jangan diedit tangan:** pelajaran ditulis di [data.json](../../../../naskah-final/008-tertinggal-di-gunung/data.json), keterangan adegan di docstring kodenya.

`tertinggal-di-gunung` · 3D Real Setup 1 · 172 detik · 471 kata (2,74 per detik) · 20 adegan · versi 3 · menunggu penilaian pemilik

## Naskahnya

**Pembuka:** Kamu berhenti sebentar, mengikat tali sepatu. Begitu menoleh, satu rombongan temanmu sudah menghilang ditelan kabut!

**Penutup:** Tulis namanya di kolom komentar.

**Pola yang dipakai:**

- Hook: berhenti mengikat tali sepatu, satu rombongan hilang ditelan kabut
- Insting yang salah (ikut sungai) dibantah dengan tindakan paling efektif: berhenti
- Tutorial bertahap: hubungi 115, peluit tiga tiupan, atap dari jas hujan dan tali sepatu, baju berlapis
- Puncak: menggigil yang tiba-tiba berhenti bisa jadi tanda bahaya
- Kejutan akhir: jalur cuma seratus langkah, sungai berujung air terjun; pertanyaan siapa teman yang paling mungkin meninggalkanmu

**Koreksi pemilik, jangan diulangi:**

- Teman yang ikut tertinggal dihapus, tokohnya sendirian
- Bagian hujan ditolak ("jangan ada ujan mulu"), diganti tutorial tempat berlindung
- Teh dari termos diganti benda yang mudah didapat: baju berlapis dan sarung
- Logika diperiksa: kenapa tidak ada tenda, dan saat pagi harus cari sinyal lalu kirim lokasi ke teman
- Yang datang menolong adalah teman, bukan tim penyelamat
- Suara video (v2) diminta "di perbesar sedikit"; dinaikkan 3 dB menjadi -11,9 LUFS di v3

**Hasil tayang:** belum ada

## Iramanya

63 potongan kamera, rata-rata tiap 2,7 detik. Di 5 detik pertama: 1.9, 3.8. Lebih dari 6 detik tanpa potongan: 48.2-54.9, 92.6-100.2, 110.9-118.3. Nyaris diam: tidak ada.

## Pembuka 0–6 detik

![Pembuka tertinggal-di-gunung](tertinggal-di-gunung-pembuka.jpg)

## Adegannya

![Adegan 1–12](tertinggal-di-gunung-1.jpg)

![Adegan 13–20](tertinggal-di-gunung-2.jpg)

| # | Adegan | Detik | Kalimat | Yang terlihat | Cahaya | Alat kit yang khas | Kode |
|---|---|---|---|---|---|---|---|
| 1 | `hook` | 0–6,2 | Kamu berhenti sebentar, mengikat tali sepatu. Begitu menoleh, satu rombongan temanmu sudah menghilang ditelan kabut! | Pembuka: tali sepatu raksasa, rombongan ditelan kabut, wajah kaget. | cahaya_hutan | `berkas_cahaya`, `jalur_x`, `GumpalKabut`, `PakisDekat`, `teman`, `hutan` | [adegan_a.py:18](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_a.py) |
| 2 | `cabang` | 6,2–13,3 | Padahal barusan temanmu bilang, tenang, kita akan sampai lima menit lagi. Tapi sekarang tinggal kamu sendirian, di depan jalan yang bercabang. | Temannya tertawa "lima menit lagi", lalu di bingkai yang sama semua lenyap dan ia sendirian di depan jalan bercabang. | – | `jalur_x`, `tunjuk`, `GumpalKabut`, `Daun`, `PakisDekat`, `teman` | [adegan_b.py:19](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_b.py) |
| 3 | `kiri` | 13,3–16,9 | Kamu asal pilih kiri. Sepuluh menit kemudian, jalannya habis. | Telunjuknya asal memilih kiri, jalurnya makin sempit, lalu buntu ditutup semak. | – | `Setapak`, `semak`, `tunjuk`, `Burung`, `Debu`, `Langkah` | [adegan_b.py:41](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_b.py) |
| 4 | `teriak` | 16,9–21,8 | Kamu berteriak, yang menjawab cuma... angin. Lalu dari bawah terdengar suara sungai. | Gelombang teriakannya menembus kabut lalu bubar, dan yang menjawab cuma angin. Lalu garis biru suara sungai naik dari lembah. | cahaya_hutan | `tinggi_tanah`, `GumpalKabut`, `Daun`, `PakisDekat`, `hutan`, `KabutRendah` | [adegan_b.py:60](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_b.py) |
| 5 | `insting` | 21,8–29 | Instingmu bilang, turun aja, ikuti airnya! Tapi tahan dulu. Sungai di gunung bisa berujung di jurang atau air terjun. | Kakinya turun mengikuti garis suara biru, lalu tasnya seperti menariknya balik. Potongan gunung: sungainya putus jadi air terjun. | cahaya_hutan | `tinggi_tanah`, `bentuk_cemara`, `PakisDekat`, `Tumpukan`, `hutan`, `Debu` | [adegan_c.py:21](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_c.py) |
| 6 | `berhenti` | 29–36,9 | Justru tindakan paling efektif adalah yang paling susah dilakukan, yaitu berhenti. Duduk, tarik napas, dan jangan asal jalan. | Mondar-mandir panik, lalu satu telapak menapak dan semuanya diam. Duduk di batu, tarik napas, telunjuk menggeleng. | cahaya_hutan | `Daun`, `Isyarat`, `PakisDekat`, `Tumpukan`, `hutan`, `Debu` | [adegan_c.py:55](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_c.py) |
| 7 | `cari` | 36,9–45,3 | Soalnya makin jauh kamu berjalan, makin luas hutan yang harus disisir tim penyelamat. Dan kalau bisa, tetap berada di jalur pendaki, agar mudah ditemukan pendaki lain. | Peta mainan dari atas: makin jauh ia berjalan, lingkaran pencarian makin luas. Lalu ia menunggu di jalur dan pendaki lain datang. | – | `ke_arah`, `bloom`, `Setapak`, `bentuk_rimbun`, `bentuk_cemara`, `teman` | [adegan_c.py:70](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_c.py) |
| 8 | `telepon` | 45,3–61,8 | Sekarang, buat dirimu gampang ditemukan. Kamu ambil telepon, ketik satu satu lima, nomor darurat Basarnas. Sayangnya, sinyal di gunung suka menghilang dan kamu melihat baterai tersisa sepuluh persen. Jadi simpan dulu, dan baru aktifkan saat kamu berada di tempat yang tidak terhalang pohon. | 1-1-5 di layar telepon, garis sinyal padam satu per satu, baterai 10%, disimpan dulu, dan nanti dinyalakan di tempat terbuka. | cahaya_hutan | `pin`, `HP`, `layar_mata`, `padang`, `Isyarat`, `PakisDekat` | [adegan_d.py:22](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_d.py) |
| 9 | `peluit` | 61,8–72,9 | Tapi kamu ingat, di tali dada tas gunung sering ada peluit kecil. Kamu cek, dan ternyata benar ada! Kamu tiup tiga kali, berhenti sebentar, lalu tiup lagi tiga kali. Itu tanda minta tolong. | Gesper di dada ternyata peluit. Tiga tiupan, jeda, tiga lagi, menembus hutan. | cahaya_hutan | `Peluit`, `CincinBunyi`, `Burung`, `duduk`, `KabutRendah`, `Debu` | [adegan_d.py:51](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_d.py) |
| 10 | `gelap` | 72,9–82,6 | Kamu menunggu, tapi belum ada yang datang, dan hari mulai gelap. Di gunung, yang paling berbahaya itu bukan harimau, bukan juga penunggu gunung, tapi dingin. | Hari menggelap. Sepasang mata ternyata kunang-kunang, sosok putih ternyata kain, dan yang berbahaya: napasnya sendiri mengembun. | cahaya_hutan | `bahan_kilau`, `semak`, `Terpal`, `duduk`, `KabutRendah`, `TiraiKabut` | [adegan_d.py:72](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_d.py) |
| 11 | `alat` | 82,6–89,9 | Jadi sebelum malam, kamu harus punya tempat berlindung. Kabar buruknya, semua tenda dibawa temanmu. Yang tersisa di tas hanya jas hujan yang lebar. | Bayangan tenda yang diharapkan, tenda sebenarnya dipakai temannya sambil tertawa, dan yang tersisa hanya jas hujan lebar. | cahaya_senja | `ke_arah`, `tenda`, `titik_lampu`, `Isyarat`, `bentuk_cemara`, `Terpal` | [adegan_e.py:14](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| 12 | `rakit` | 89,9–100,2 | Kamu cari dua pohon yang berdekatan, lepas kedua tali sepatumu, lalu ikat dua ujung jas hujan ke pohon itu. Dua ujung lainnya tarik miring ke tanah, ke arah datangnya angin, lalu tindih pakai batu. | Dua pohon, tali sepatu merah lepas dari sepatunya, ujung atas terikat, ujung bawah ditarik miring melawan angin, dua batu jatuh menindih. | cahaya_senja | `Gubuk`, `KabutRendah`, `cincin`, `Langkah`, `TiraiKabut`, `Lintasan` | [adegan_e.py:45](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| 13 | `alas` | 100,2–106,1 | Setelah itu, tumpuk daun kering yang tebal buat alas, karena tanah dingin bisa menyerap panas badanmu lebih cepat. | Potongan tanah dari samping: daun kering menumpuk, lalu diperlihatkan apa jadinya tanpa alas: panas badan tersedot tanah dingin. | cahaya_senja | `ke_arah`, `bentuk_serasah`, `Tumpukan`, `hutan`, `taruh`, `TiraiKabut` | [adegan_e.py:72](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_e.py) |
| 14 | `gigil` | 106,1–118,3 | Tengah malam, badanmu menggigil hebat, sampai mau menutup ritsleting jaket saja susah. Hati-hati, ini tanda awal hipotermia. Dan kalau menggigilnya tiba-tiba berhenti padahal kamu masih kedinginan, itu bisa jadi tanda bahaya. | Menggigil hebat, tangan meleset dari ritsleting, lalu garis getarnya mendadak datar: tanda bahaya. | cahaya_malam | `bahan_kilau`, `Gubuk`, `duduk`, `KabutRendah`, `TiraiKabut`, `Napas` | [adegan_f.py:44](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| 15 | `kacau` | 118,3–125,6 | Soalnya pikiran bisa kacau saat seseorang sendirian dan kedinginan, bahkan ada yang merasa gerah lalu membuka jaketnya sendiri. Ngeri, kan? | Dunia berputar, lalu terasa panas palsu: jaket dilempar. Sekejap kemudian semuanya kembali biru dan dingin. | cahaya_malam | `bahan_kilau`, `hero_batik`, `Gubuk`, `Terpal`, `duduk`, `KabutRendah` | [adegan_f.py:61](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| 16 | `hangat` | 125,6–136,2 | Jadi kamu pakai semua baju yang ada di tas, berlapis-lapis. Tutup kepala dan leher pakai sarung, lalu peluk lutut hingga rapat. Malam itu, kamu cukup hemat energi sampai pagi datang. | Baju masuk satu per satu sampai badannya bulat, sarung membungkus kepala, lutut dipeluk, lalu bintang berputar sampai fajar. | cahaya_malam | `bahan_batik`, `bahan_kilau`, `Gubuk`, `bahan_pola`, `bentuk_cemara`, `Jala` | [adegan_f.py:87](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_f.py) |
| 17 | `terang` | 136,2–146 | Begitu terang, kabut mulai hilang, dan kamu sudah bisa melihat sekitar. Kamu jalan pelan ke tempat terbuka di dekat situ, lalu menyalakan telepon. Muncul satu garis sinyal! | Kabut menipis, matahari menyapu gubuk, ia berjalan ke padang di atas lautan awan, dan satu garis sinyal menyala. | cahaya_hutan | `bahan_batik`, `Gubuk`, `berkas_cahaya`, `HP`, `layar_mata`, `bahan_pola` | [adegan_g.py:18](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |
| 18 | `balas` | 146–155,9 | Kamu cepat-cepat mengirim lokasi ke temanmu, sambil terus meniup peluit, berharap ada yang mendengar. Dan dari balik pohon, ada yang membalas! Temanmu datang, dan kamu langsung melongo. | Lokasi terkirim, tiga tiupan peluit pergi, tiga tiupan membalas dari balik pohon, temannya datang, ia melongo. | – | `pin`, `Peluit`, `CincinBunyi`, `HP`, `bentuk_rimbun`, `layar_mata` | [adegan_g.py:43](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |
| 19 | `ternyata` | 155,9–166 | Ternyata jalur pendakian cuma seratus langkah dari tempatmu bermalam. Sedangkan sungai yang kemarin mau kamu ikuti, ujungnya adalah air terjun curam yang sangat tinggi. | Peta: gubuknya cuma sejengkal dari jalur. Lalu kamera terbang menyusuri sungai dan menukik ke air terjun raksasa. | – | `ke_arah`, `bentuk_pakis`, `peta`, `bloom`, `bentuk_rimbun`, `GumpalKabut` | [adegan_g.py:70](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |
| 20 | `tutup` | 166–172,2 | Ngomong-ngomong, kalau naik gunung, siapa temanmu yang paling mungkin meninggalkanmu begini? Tulis namanya di kolom komentar. | Empat temannya saling tunjuk, lalu ia menatap penonton curiga dan menunjuk ke kolom komentar di bawah. | – | `tunjuk`, `Isyarat`, `Burung`, `teman`, `pendaki_utama` | [adegan_g.py:107](../../../../projects/konten/tertinggal-di-gunung/blender/adegan_g.py) |

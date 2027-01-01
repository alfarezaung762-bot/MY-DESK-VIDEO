# Gambar yang Mengajar, Kamera yang Enak, Latar yang Hidup

Ditulis dari kritik pemilik pada 30 Desember 2026: gambar kurang menjelaskan naskah, kamera kurang memanjakan mata, dan sekitar tokoh terlalu sepi.

## 1. Papan cerita dulu, baru kode

**Aturan induk: gambar harus membuktikan kalimatnya, sebesar klaim kalimat itu.**

Sebelum menulis satu baris Blender, isi tabel ini untuk **setiap kalimat**, lalu tunjukkan ke pemilik:

| Detik | Kalimat | Yang harus dipahami penonton | Yang terlihat, tanpa suara pun paham | Kamera | Bunyi bintang | Yang hidup di latar |
|---|---|---|---|---|---|---|
| 46,1 | "Ternyata suara butuh getaran udara" | Suara merambat lewat udara | Tokoh berteriak; cincin getaran keluar dari mulut, menabrak butir udara yang membeku, lalu berhenti | Samping, maju pelan mengikuti cincin | Teriakan teredam lalu hening | Butir udara menggantung |

Lima pertanyaan yang harus lolos:

1. **Matikan suaranya.** Apakah penonton masih mengerti kalimat itu dari gambarnya?
2. **Pelakunya benar?** Kalau kalimatnya "kamu memejamkan mata", yang tampil harus mata tokoh yang terpejam. Di `survival-amazon` v6 detik 14 yang tampil malah profesor tersenyum.
3. **Tulisan tidak mengulang gambar.** Label dan papan 3D dengan kata yang sama di waktu yang sama cukup satu. Di v6, "MITOS PIRANHA" tampil dua kali sekaligus.
4. **Skalanya benar?** "Satu kota", "ribuan", dan "seluruh Indonesia" harus terlihat sebesar itu. Di `indonesia-hujan-salju` v4, naskahnya tentang Bekasi yang memutih, tetapi yang tampil hanya halaman rumah. Gambarnya bersih dan lolos semua pemeriksaan, tetap saja salah.
5. **Arahnya benar?** Sesudah wajahnya kaget, bidikan berikutnya menghadap ke **yang ia lihat**. Kamera yang berbalik ke rumahnya sendiri membuat penonton tidak pernah melihat jawabannya.

## 2. Pilih cara menjelaskan

| Naskah menjelaskan | Cara memperlihatkannya |
|---|---|
| Sebab yang tidak terlihat (udara, cahaya, kuman) | Beri wujud: butir, garis, atau warna yang bergerak lalu berhenti |
| Isi di dalam benda | Potong penampang, atau jadikan bendanya tembus pandang |
| Perbandingan | Dua keadaan berdampingan dengan kamera yang sama |
| Jumlah atau jarak | Benda yang dikenal sebagai pembanding, lalu kamera mundur |
| Urutan proses | 3–4 tahap di tempat yang sama, bukan loncat ke hasil |
| Perubahan waktu | Benda yang sama berubah: tanaman, debu, rambut |

## 3. Kamera

- **Ukuran wajah.** Saat tokoh bereaksi, tinggi kepalanya 20–40% layar. Di v6 malam hari seluruh badan tokoh hanya sekitar 18%, wajahnya tidak terbaca.
- **Tiap potongan punya alasan:** memperlihatkan hal baru, reaksi, atau akibat. Kalau tidak ada yang baru, jangan pindah.
- **Tiga lapis:** benda buram dekat lensa, tokoh, latar. Gerakan kecil ke samping membuat ketiganya bergeser berbeda, dan itulah yang terasa sinematik.
- **Berangkat dan sampai.** Gerakan mulai dari gambar yang bagus dan berakhir di gambar yang bagus. Akhiri pada benda yang dibicarakan.
- **Lantai kosong** paling banyak sepertiga layar.
- **Tiga detik pertama** memperlihatkan inti ceritanya. Di v6, hutan Amazon baru muncul di detik 20.
- Cek dengan `node scripts/cek-tontonan.mjs <video>`: pindah gambar rata-rata tiap 2,5–4 detik, dan tidak ada yang lewat 6 detik tanpa alasan.

## 4. Latar yang hidup

Pakai `kit/blender/latar_hidup.py`. Setiap tempat minimal punya **tiga gerakan di tiga kedalaman**, dan satu di antaranya melintas:

| Tempat | Dekat | Tengah | Jauh |
|---|---|---|---|
| Dapur | Uap kopi, debu cahaya | Tirai, jarum jam, tanaman | Burung lewat di jendela |
| Jalan | Daun jatuh | Pejalan, pedagang, asap gerobak | Burung, awan, jemuran |
| Hutan | Serangga, daun dekat lensa | Semak bergoyang, hewan kecil | Burung, kabut |

- Warga punya kegiatan sendiri: menyapu, menawar, mengobrol. Jangan berdiri menghadap kamera.
- Beri tiga sampai lima barang yang menceritakan pemiliknya: koran terlipat, sandal di pintu, cucian.
- Gerakkan latar dengan waktu dunia `w`. Untuk waktu berhenti atau gerak lambat cukup ubah `waktu_dunia()`.
- Kalau ceritanya memang sepi, kosongkan dengan sengaja, dan buat bunyinya ikut sepi.

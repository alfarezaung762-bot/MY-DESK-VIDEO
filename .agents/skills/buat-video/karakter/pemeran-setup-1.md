# Katalog pemeran 3D Real Setup 1

Semua tokoh yang sudah jadi, siap dipanggil dari `kit/blender/pemeran.py`. **Pakai yang ada dulu** sebelum membuat tokoh baru. Tokoh baru harus ditunjukkan sebagai gambar dan disetujui pemilik.

```python
from pemeran import hero, warga, kucing
from tokoh_bulat import beku, patung

o = hero("hoodie", tulisan="2027")            # tokoh utama
ibu = warga("ibu"); w = warga("kantor-2")     # akhiran sesudah "-" membuat salinan bernama lain
c = kucing("persia")
m = beku(warga("gadis")); patung(m, T((2, 5, 0)) @ R(170, "Z"))   # patung ringan untuk kerumunan
```

## Tokoh utama

![Tokoh utama dalam berbagai pakaian](pemeran-hero.jpg)

| Panggilan | Kapan dipakai |
|---|---|
| `hero("hoodie", tulisan="2027", warna="#D2322F")` | Bawaan untuk cerita di luar rumah. Warna dan tulisannya bebas |
| `hero("jaket")` | Acara malam, pesta |
| `hero("kaus", warna="#2F7FD1")` | Siang hari, santai |
| `hero_batik()` dari `kit/blender/busana.py` | **Batik parang lengan pendek, celana gelap, sandal jepit.** Pilihan pemilik sejak 31 Desember 2026, termasuk untuk adegan di rumah. Motif lain: `motif="kawung"`. Jangan pakai motif awan merah karena mirip jubah tokoh anime |
| `hero("piyama")` | Baju tidur garis. **Jangan dipakai lagi** untuk video baru, pemilik memintanya diganti batik |
| `rambut="belah"` (bawaan) atau `"koma"` | Belah tengah, atau belah samping dengan poni |
| `warga("gondrong")` | Tokoh utama setelah waktu lama berlalu |

Kepala, badan, dan tangannya selalu sama. Yang boleh berganti hanya pakaian, rambut, dan alas kaki.

## Wajah ala stikman

![Delapan ekspresi](ekspresi-stikman.jpg)

Urutan gambar: `datar`, `senyum`, `tawa`, `kaget`, lalu `ngeri`, `bingung`, `kesal`, `sedih`. Ada juga `nikmat` (mata terpejam).

Pemilik memilih wajah ini pada 30 Desember 2026: tatapan sederhana, **tanpa ekspresi anak-anak**.

- Tenang: garis kelopak datar dengan setengah lingkaran hitam, dan senyum miring sebelah.
- Kaget dan panik: mata bulat putih bertitik kecil.
- Alis: garis tebal lurus. Kemiringannya yang menentukan emosi.
- Tidak ada kilau mata dan tidak ada pipi merah. Jangan menambahkannya lagi.

`wajah="kartun"` memanggil wajah lama bermata besar. Hanya untuk melanjutkan video lama.

## Tangan bulat, jari hanya saat perlu

Pilihan pemilik (30 Desember 2026): bulatan polos warna kulit, **1,3 kali lebar lengan**, tanpa jempol. Jari keluar dari bulatan hanya saat menunjuk atau menghitung, lalu masuk lagi.

| `genggam=` | Bentuk | Pakai saat |
|---|---|---|
| 0 sampai 1 (bawaan) | Bulatan polos | Berdiri, bersorak, memegang benda |
| 2 | Telunjuk keluar | Menunjuk langit, menegur |
| 2, 3, 4 | Satu, dua, tiga jari | Menghitung. Naikkan tepat di kata "dua" dan "tiga" |

Satu angka untuk kedua tangan, atau `(kiri, kanan)`. Jarinya tumbuh halus kalau nilainya dinaikkan pelan: `1 + halus(t0, t0 + .12, v)`.

- **Batasi jarinya.** Di luar menunjuk dan menghitung, biarkan bulat.
- Benda yang dipegang dilewatkan ke tengah bulatan, jadi selalu terlihat tergenggam.
- Jari hanya terbaca kalau lengan bawahnya tegak: taruh tangan di sekitar `(-0,42, -0,15, 1,06)` dari kaki tokoh.
- Telunjuk sengaja keluar dari sisi jempol. **Jangan memindahkannya ke tengah**: satu jari tegak di tengah bisa disalahartikan sebagai isyarat kasar.

Pilihan lain yang tersimpan: `pemeran.TANGAN = "jari"` (telapak dengan tiga jari dan jempol) dan `"sarung"` (sama, bersarung putih). Pemilik menilai yang berjari kurang pas saat memegang benda.

## Warga

![Delapan warga dari depan, samping, dan belakang](pemeran-warga.jpg)

| Nama | Ciri | Cocok untuk |
|---|---|---|
| `kantor` | Kemeja putih, celana abu | Pekerja, guru, pegawai |
| `pelari` | Kaus jingga, sepatu biru | Pemuda, olahragawan |
| `gadis` | Rambut dikuncir, baju toska | Teman, pembeli |
| `ibu` | Kerudung merah muda | Ibu tokoh utama |
| `ibu2` | Kerudung biru | Tetangga, pembeli |
| `kakek` | Rambut putih, batik | Orang tua, tetua |
| `pedagang` | Topi merah, kaus belang hijau | Tukang bakso, penjual |
| `anak` | Topi biru, tinggi 78% | Anak-anak |

Ciri apa pun bisa ditimpa: `warga("ibu", kain="#7BB661")`, `warga("kantor-2", kulit="#DDAE82")`. Ini cara termudah membuat orang baru yang tetap senada.

## Warga berbusana khas Indonesia

![Enam tokoh berbusana khas](../pustaka/busana-khas.jpg)

`khas("kebaya")`, `khas("kebaya2")`, `khas("peci")`, `khas("lurik")`, dan `khas("sekolah")` dari `kit/blender/busana.py`. Diminta pemilik 31 Desember 2026 supaya suasananya terasa di Indonesia. Penjelasannya di [pustaka](../pustaka/README.md#warga-berbusana-khas), cara merancang yang baru di [merancang-tokoh.md](../pustaka/merancang-tokoh.md).

## Kucing

![Dua kucing](pemeran-kucing.jpg)

| Panggilan | Ciri |
|---|---|
| `kucing("persia")` | Bulu putih tebal sungguhan, mata **biru**, pita merah. Untuk bidikan dekat. Pose duduk |
| `kucing("putih")` | Bulat bergaris tepi, ringan, bisa berjalan dan melompat |

Kucing menghadap +X, sedangkan orang menghadap -Y. Titik nol `persia` ada di lantai, tetapi titik nol `putih` ada di dadanya: taruh 0,195 m di atas lantai, kalau tidak badannya tenggelam.

## Memperbarui gambar katalog

Setelah mengubah `pemeran.py`, buat ulang gambarnya dan periksa semua sisi:

```powershell
$env:BARIS="2"; $env:SUDUT="-40"; tools/blender/blender.exe -b --factory-startup -P projects/konten/malam-tahun-baru/blender/lihat_malam.py -- pemeran explore/umum/pemeran.png 1600 540 20
```

`BARIS` 1 tokoh utama, 2 warga, 3 kucing. `SUDUT` memutar semuanya. Ganti `pemeran` menjadi `ekspresi` untuk melihat delapan wajahnya.

Mengubah berkas di `kit/blender/` membuat laporan pemeriksaan semua proyek jadi basi. **Jangan mengubahnya saat ada render berjalan.**

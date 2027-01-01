# Tempat dan benda

## Rumah warga

![Enam jenis rumah, cerah dan bersalju](rumah-warga.jpg)

Permintaan pemilik: "perabotan dan rumah warga kurang banyak variant".

```python
from kampung import rumah_warga, gapura, banner, perabot_kamar, salju_ragam
rumah_warga("joglo", (-5.2, 6.4, 0), lebar=4.5, arah=90, cat=2, varian=1)
```

| Jenis | Ciri |
|---|---|
| `kampung` | Teras dua tiang, genteng merah, dua kursi plastik |
| `joglo` | Dinding papan jati, empat soko berumpak, atap tumpang, pintu ganda |
| `tingkat` | Dua lantai, balkon besi, batu alam, dak, toren, AC |
| `warung` | Toko kelontong: rak barang, renteng saset, stoples, terpal merah putih, gas melon, galon. Tulisannya bisa diganti |
| `hijau` | Genteng hijau atau biru, gewel di teras, keramik dinding, teralis, parabola |
| `gedek` | Anyaman bambu di atas bata, amben, sangkar burung, kurungan ayam, kentongan |

- Rumah menghadap **-Y** sebelum diputar. Di kiri jalan `arah=90`, di kanan `arah=-90`.
- `cat` memilih warna dinding (8 pilihan), `varian` warna genteng, pot, dan toren.
- **Jangan menaruh dua jenis yang sama bersebelahan.**
- Jendelanya memakai bahan `jendela-malam`, jadi adegan listrik padam bisa mematikan semuanya sekaligus.
- Bersalju: `bertutup()` untuk genteng, lalu `salju_ragam(selimut, bahan_salju())` untuk joglo, dak, seng, dan terpal.

## Jalan, gapura, dan kamar

![Kamar dari tiga sisi dan jalan kampung siang hari](kamar-dan-jalan.jpg)

| Tempat | Panggilan | Catatan |
|---|---|---|
| Jalan kampung | `jalan(es=False, tebal=.085)` di `jalan.py` | 12 rumah, pagar warna-warni, tiang listrik, gapura. `tebal=0` = tanpa salju |
| Kamar, halaman, dan kampungnya | `rumahku()` di `rumahku.py` | Jendela bisa dibuka: `h.buka(0..1)` |
| Isi kamar | `perabot_kamar(JX, DY, kasur=True)` | Ranjang, guling, nakas, lampu, jam, kalender, gorden, rak buku, foto, lemari bercermin |
| Dapur | `ruang()` di `kota_siang.py` | Kulkas, meja, jam dinding |
| Kota siang | `kota()` di `kota_siang.py` | Gedung, pohon, warga beku |
| Halaman dan gang malam | `halaman()`, `gang()` di `malam-tahun-baru` | Lampu gantung, umbul-umbul |
| Alun-alun malam | `alun()` di `malam-tahun-baru/adegan_e.py` | Tugu dan ribuan orang |
| Studio polos | `studio(warna)` di `jalan.py` | Untuk adegan penjelasan |
| Sawah | `petak()` di `adegan_f.py` | Padi yang bisa membeku |
| Sungai, pantai, laut, bawah air | `mancing-tiga-tempat/blender/alam.py` | Gaya 1 |
| Hutan hujan | `survival-amazon-24jam/blender/` | 3D Real Setup 2 |

## Kota dari udara

![Dari jendela kamar sampai seluruh kota Bekasi bersalju](kota-udara.jpg)

Dipakai kalau kalimatnya menyebut **kota, daerah, atau "semua orang"**. Dibuat 1 Januari 2027 karena pemilik menilai pembukaan jendela di video salju "yang ditunjukkan hanya halamannya".

```python
from kota_udara import kota_udara, langit_terang, pudar_jauh, gabung, SaljuSekitar
K = kota_udara("BEKASI", salju=True, pohon=gabung(pohon_mangga((0, 0, 0), 5.0)))   # panggil sesudah selimuti()
langit_terang(1.42, "#F7EADB", "#7FA9D8")       # langit lebih terang di kamera, cahaya di benda tetap
pudar_jauh(70, 560, .76, "#F7EADB", 1.0)        # paling akhir; warnanya samakan dengan cakrawala
K.perbarui(v)                                   # kereta berjalan, bendera berkibar, warga melompat kecil
```

![Kota cerah dan kota bersalju](kota-udara-cerah.jpg)

Kota cerah tanpa salju, siap dipakai cerita apa pun. Nama kotanya bebas:

```python
from cahaya import siang
siang(); K = kota_udara("SURABAYA", salju=False, pohon=gabung(pohon_mangga((0, 0, 0), 5.0, 0, 8, 8, False))); pudar_jauh(90, 620, .62, "#DCEBF8", 1.0)
```

| Hal | Ketentuan |
|---|---|
| Isinya | 839 rumah, 48 gedung, ruko, alun-alun, masjid agung, kereta layang, kelapa, mobil, 78 warga. Hanya 92 objek, dibangun dalam 2 detik |
| Ganti kota | `kota_udara("BANDUNG")`. `benih` lain = susunan rumah lain. `salju=False` = kota cerah, contohnya di atas |
| Letak | Kamera datang dari -Y. Rumah mulai di y = 35, hurufnya di (0, 104) |
| Bidikan terbaik | Kamera `(,2, 27, 29)` → lihat `(0, 106, 6)`, lensa 21,5. Huruf di tengah layar, genteng putih di separuh bawah |
| Terlalu dekat | Jangan kurang dari 8 m dari rumahnya; detailnya dibuat untuk dilihat dari atas. Untuk dekat pakai `rumah_warga()` |
| Butir salju | `SaljuSekitar` mengikuti kamera yang terbang jauh. `HujanSalju` hanya mengisi satu kotak tetap |
| Kamera menempel benda | `clip_start` dinaikkan ke ,35 sesudah keluar ruangan, supaya permukaan jauh tidak berkedip |

Setiap rumah di gang yang sama berbeda warna, dan genteng paling tepi sengaja tidak tertutup salju. Tanpa dua hal itu, kotanya terlihat seperti kotak putih.

## Hutan pegunungan

![Jalur setapak berkabut, dari setinggi mata dan serendah tanah](hutan.jpg)

```python
from hutan import *
hutan(bebas=((0, 0, 1.2),))                 # (x, y, jari-jari) yang harus kosong dari tumbuhan
cahaya_hutan()                              # pagi berkabut
TK = TiraiKabut((9.5, 13, 17.5, 23, 30, 38), .17)      # kabut berlapis; panggil TK.perbarui(v) tiap frame
```

| Alat | Isinya | Catatan |
|---|---|---|
| `hutan(y0, y1, benih, rapat, bebas)` | Jalur setapak, cemara gunung, pohon rimbun, pakis, rumput, akar, batu, daun kering | Memanjang ke arah +y. `benih` lain = hutan lain. Semua daun menjadi satu jala, jadi ringan |
| `jalur_x(y)`, `tinggi_tanah(x, y)` | Letak tengah jalur dan tinggi tanah | Wajib dipakai untuk menaruh tokoh supaya tidak melayang |
| `cahaya_hutan(kuat, surya, warna, atas, bawah, miring, terang)` | Langit pucat dan matahari hangat | Ubah angkanya untuk siang, senja, atau malam |
| `TiraiKabut(jarak, alfa)` | Lembaran kabut tegak; makin jauh makin pucat | Memberi kedalaman tanpa asap volume yang berat |
| `GumpalKabut(n, warna)` | Gumpalan yang bisa menyapu dan **menelan orang** | `alfa` paling tinggi 0,30. Di atas itu seluruh hutan jadi putih polos |
| `KabutRendah(y, n)` | Kabut tipis setinggi lutut yang merayap | Pakai **sejak detik 0** kalau nanti ada kabut tebal. `kuat` .5 tipis, 1 terlihat, 2 menutup kaki |
| `berkas_cahaya(titik)` | Sinar matahari miring dari sela daun | Paling banyak tiga per bidikan |
| `Setapak(titik)` | Cabang jalur melewati titik (x, y): `.bebas()`, `.gelar()`, `.titik(m)`, `.arah(m)` | Panggil `.bebas()` sebelum `hutan()`, dan `.gelar()` sesudahnya |
| `semak(titik)` | Gerombol semak rapat | Menutup jalur yang buntu |
| `papan_jalur(x, y, arah)` | Papan penunjuk kayu tua tanpa tulisan | Untuk jalan bercabang |
| `PakisDekat(...)` | Pakis bergoyang di depan lensa | Taruh di tepi gambar supaya latar tidak mati |

Kamera paling bagus 1,3–1,5 m menghadap sepanjang jalur, atau 0,3 m dari tanah. **Dari atas tajuknya menutupi semua**, jadi untuk peta pakai adegan maket tersendiri.

## Bertahan hidup di gunung

Semua ada di `kit/blender/barang.py`, dan pemakaiannya di `projects/konten/tertinggal-di-gunung/blender/adegan_d.py` sampai `adegan_g.py`.

| Benda atau tempat | Panggilan | Catatan |
|---|---|---|
| Telepon yang layarnya terbaca | `h = HP(); h.atur(M, layar, digit=, bar=)` | Layar: `telepon` (1-1-5), `batre` (10%), `sinyal`, `kirim`, `mati`. `layar_mata(titik, mata)` membuat layarnya menghadap kamera |
| Peluit bertali | `Peluit().atur(M, pangkal, k)` | Taruh corongnya di mulut |
| Jas hujan atau kain apa pun | `Terpal(warna).atur(A, B, C, D)` | Bentuknya dari empat sudut. Dipakai juga untuk sarung dan jaket yang dilempar |
| Tempat berlindung | `Gubuk().atur(v, atas, bawah, batu)` | Tiap tahap merakitnya bisa dianimasikan 0 sampai 1 |
| Tenda menyala | `tenda(p, warna, arah)` | Untuk perkemahan malam |
| Penanda lokasi | `pin(warna)` | Muncul di atas kepala atau terbang dari telepon |
| Duduk di batu | `duduk(o, A, hd, lutut=.29)` | `lutut=.24` = memeluk lutut |
| Baju berlapis | `Lapisan(o).atur(1, 1, 1, 0)` di `adegan_f.py` | Empat gelang kain yang muncul satu per satu |
| Sarung di kepala | `hero_sarung()` di `adegan_f.py` | Kotak-kotak merah |
| Padang di atas lautan awan | `tz = padang()` | Mengembalikan fungsi tinggi tanah |
| Peta mainan dari atas | `peta(jx, jauh)` | Untuk menjelaskan jarak dan jalur |
| Air terjun raksasa | `ternyata()` di `adegan_g.py` | Kamera menyusuri sungai lalu menukik |
| Suasana senja, malam | `cahaya_senja()`, `cahaya_malam()` | Senja jingga dan ungu, malam berbintang |

## Banner kanal

`banner(M, lebar=.62, bingkai=True)` memasang gambar ZTX ALFA (`kit/assets/banner/ztx-alfa.jpg`) sebagai benda di latar. Aturan pemilik: **"jangan terlalu mencolok"**. Jadi lebarnya 0,4–0,7 m, tidak menyala, paling banyak satu per tempat, dan tidak bersebelahan dengan wajah tokoh.

## Benda

![Kendaraan, gerobak, pohon, dan benda kecil](benda.jpg)

| Benda | Panggilan | Letak |
|---|---|---|
| Sepeda (pedalnya bisa dikayuh) | `Sepeda()`, `.naiki(o, ...)`, `.parkir(p, arah)` | `tempat.py` |
| Motor bebek | `Motor()` atau `muat("grab3d:scooter")` | `kendaraan.py` |
| Mobil warna-warni | `mobil(rona=0..1)`, `putar_roda` | `kendaraan.py` |
| Ban biasa dan ban salju | `ban()` | `adegan_d.py` |
| Gerobak bakso | `muat("grab3d:street-snack-cart")` + papan dan panci di `antre()` | `adegan_c.py` |
| Mangkuk bakso mengepul | `antre()` | `adegan_c.py` |
| Pohon mangga | `pohon_mangga(p, tinggi, salju_=)` | `salju.py` |
| Baskom seluncur | `baskom()`, dipakai di `libur()` | `jalan.py` |
| Boneka salju bercaping | `boneka(p)` | `jalan.py` |
| Panggangan dan jagung | `panggangan(p)`, `jagung(M)` | `malam.py` |
| Payung | `payung(M, warna)` | `panggung.py` |
| Termometer raksasa | `jatuh()` | `adegan_b.py` |
| Bola dunia dan gunung maket | `bola_bumi(p, r)`, `gunung(p)` | `adegan_b.py` |
| Pikulan dua ember | `basah()` | `adegan_e.py` |
| Maket rumah yang ambruk | `atap()` | `adegan_e.py` |
| Jemuran yang berkibar | `_baju(...)` | `adegan_g.py` |
| Senter, plafon retak | `derit()` | `adegan_e.py` |
| Jam dinding, cangkir, bingkai | `Jam`, `cangkir`, `bingkai` | `panggung.py` |
| Jam tangan digital | `jam()` | `malam-tahun-baru/adegan_e.py` |

Yang tidak menyebut proyek ada di `kit/blender/`.

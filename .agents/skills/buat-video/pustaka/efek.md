# Efek

Cara membuat dan kunci mutunya ada di [adegan-keren.md](../gaya/adegan-keren.md#cara-membuat-efeknya). Di sini gambarnya, supaya cepat ditemukan.

## Malam dan kembang api

![18 gambar malam tahun baru](efek-malam.jpg)

| Yang terlihat | Alat | Letak |
|---|---|---|
| Kembang api bola, inti, cincin, jurai | `Mekar(pusat, detik, warna, jari, n, lama, jenis, naik=.85)` | `malam.py` |
| Kembang api jauh yang bergiliran | `Latar(T0, T1)` | `tempat.py` |
| Percikan kawat, air mancur cahaya | `Kawat`, `Pancur`, `Semburan` | `tempat.py` |
| Angka raksasa berbohlam yang bisa ditembus kamera | `AngkaLampu("2026", ...)` | `pesta.py` |
| Drone menyusun angka atau tulisan | `Drone("2027")` | `kerumunan.py` |
| Kampung dan kota dari udara | `dunia_malam()`, `jalan_pesta()` | `pesta.py` |
| Kertas warna tersapu angin | `Kertas` | `pesta.py` |
| Lampu gantung, umbul-umbul | `lampu_gantung`, `umbul` | `malam.py`, `tempat.py` |
| Asap | `AsapHalus`, `AsapLangit` | `malam.py` |
| Ribuan penonton | `Massa`, `beku` + `patung` | `kerumunan.py` |
| Cahaya cepat, suara lambat | `sebab()` | `malam-tahun-baru/adegan_c.py` |

Kembang api hanya sebagai tontonan. Jangan memperlihatkan cara membuat atau menyalakannya.

## Salju dan es

![18 gambar musim dingin](efek-salju.jpg)

| Yang terlihat | Alat | Letak |
|---|---|---|
| Butir salju jatuh | `HujanSalju(kotak, n, angin=)` | `salju.py` |
| Butir salju di sekitar kamera yang terbang jauh | `SaljuSekitar(luas, n, besar)` | `kota_udara.py` |
| Udara makin jauh makin pucat, tanpa kabut volume | `pudar_jauh(dekat, jauh, paling, warna, kuat)` | `kota_udara.py` |
| Jejak sandal di salju | `jejak([(x, y), ...])` | `salju.py` |
| Semua benda memutih, bisa bertahap | `selimuti(q, kecuali)` | `salju.py` |
| Salju tebal di atap, pagar, tanah | `bertutup`, `selimut`, `hamparan`, `gundukan`, `salju_ragam` | `salju.py`, `kampung.py` |
| Es menusuk ke atas | `PecahEs([(x, y, detik, tinggi)])` | `salju.py` |
| Embun beku merambat di kaca, lantai, kasur | `bahan_embun(nama, pusat)` | `salju.py` |
| Es menggantung | `es_gantung(a, b, n)` | `salju.py` |
| Napas berasap | `Napas` | `salju.py` |
| Butir terlempar: salju, lumpur, bunga api | `SemburSalju(kejadian, warna=)` | `jalan.py` |
| Rambut bersalju, telinga berselimut es | `beku_muka(o)` | `baju.py` |
| Tanaman membeku tersapu | `bekukan(awalan)` | `adegan_f.py` |
| Sel tanaman tertusuk kristal | `sel()` | `adegan_f.py` |
| Langit cerah berubah mendung | `cuaca(ml, q)`, `Awan` | `cahaya.py`, `adegan_g.py` |
| Lumpur dan genangan memantul | `_lumpur(h)` | `adegan_g.py` |
| Kabel berat, listrik padam, tinggal mata menyala | `kabel()` | `adegan_d.py` |

## Waktu berhenti dan sains

![18 gambar hentikan waktu](efek-waktu.jpg)

| Yang terlihat | Alat | Letak |
|---|---|---|
| Kopi membeku di udara | `Cipratan` | `panggung.py` |
| Hujan menggantung, bisa disibak | `Hujan` | `panggung.py` |
| Kota dan warga membeku | `beku(o)`, `patung(m, M)`, `patung_kota` | `tokoh_bulat.py`, `kota_siang.py` |
| Semua melambat bersama | `waktu_dunia` | `latar_hidup.py` |
| Butir udara, oksigen, foton | `Butir` | `panggung.py` |
| Gelap total yang menyisakan mata | `Redup`, `tirai_gelap` | `hentikan-waktu/adegan_c.py` |
| Mata dibelah, cahaya masuk | `foton()` | `hentikan-waktu/adegan_c.py` |
| Pantulan cermin | `cermin()` | `hentikan-waktu/adegan_d.py` |
| Garis arah jatuh | `gunting()` | `hentikan-waktu/adegan_d.py` |

Penghuni latar yang bergerak (burung, daun, debu, tirai, pejalan) ada di `kit/blender/latar_hidup.py`.

## Gunung dan malam

Dari `tertinggal-di-gunung`.

| Efek | Panggilan | Pesannya |
|---|---|---|
| Kabut tipis lalu menelan orang | `KabutRendah` + `GumpalKabut` di `hook()` | Hilang dalam sekejap |
| Cincin bunyi | `CincinBunyi(saat, warna)` | Teriakan, peluit, dan balasannya. Kuning = keluar, biru = datang |
| Garis suara sungai | `teriak()` | Bunyi dari tempat yang tidak terlihat |
| Lingkaran pencarian | `cari()` | Makin jauh berjalan, makin luas yang harus disisir |
| Potongan tanah dengan panah panas | `alas()` | Panas badan tersedot tanah |
| Garis getar yang mendadak datar | `gigil()` | Berhenti menggigil justru bahaya |
| Bintang pusing, dunia miring | `kacau()` | Pikiran kacau |
| Panas palsu lalu kembali biru | `kacau()` | Perasaan yang menipu |
| Bintang berputar sampai fajar | `hangat()` | Malam yang panjang dalam tiga detik |
| Bingkai sama, orangnya lenyap | `cabang()` | Barusan ramai, sekarang sendirian |
| Mata menyala ternyata kunang-kunang | `gelap()` | Ketakutan yang salah alamat |

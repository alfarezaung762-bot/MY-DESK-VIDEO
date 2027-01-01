# 3D Real Setup 1: Tokoh Bulat Bergaris Tebal di Dunia Realistis

Arah gaya yang diminta pemilik pada 30 Desember 2026, dari lima video acuan. **Jadikan pilihan pertama untuk video baru.** Rancangan tokoh kita buatan sendiri; jangan meniru tokoh, logo, atau adegan milik kanal acuan.

| Acuan | Yang dipelajari |
|---|---|
| [Asal Mula](https://www.youtube.com/watch?v=ZOtaeBSK1qc), 177 detik | Kepala bulat benar-benar 3D, tanah dan awan realistis, bayangan matahari jelas |
| [Asni Ati](https://www.youtube.com/watch?v=9InxG_RSsEc), 81 detik | Penampang tanah berisi akar untuk menjelaskan sebab; latar berlapis sampai gunung |
| [Garis Pustaka 1](https://www.youtube.com/watch?v=K2hFXwU0gLY), 70 detik | Satu lokasi yang sangat detail, wajah besar di layar, reaksi antar tokoh |
| [Garis Pustaka 2](https://www.youtube.com/watch?v=Bku3qdizh7c), 64 detik | Dibuka dan ditutup dari udara, layar peta sebagai bukti |
| [Segment Zero](https://www.youtube.com/watch?v=t62JpTmUGNs), 62 detik | Benda tembus pandang untuk memperlihatkan isinya, grafik kecil yang ikut bergerak |

## Kenapa terlihat jernih

1. **Tokoh sederhana, dunia kaya.** Warna tokoh polos dan bergaris tepi hitam, latarnya bertekstur foto. Mata langsung tahu harus melihat ke mana.
2. **Kepala besar**, sekitar 38% tinggi badan, jadi ekspresi terbaca di layar HP.
3. **Satu matahari yang tegas** ditambah cahaya isi yang cukup. Sisi gelap wajah tetap terlihat.
4. **Latar penuh sampai jauh**: benda dekat lensa, tempat kejadian, latar tengah, dan cakrawala.
5. **Benda aslinya dikenali**, karena dibuat dari model atau foto nyata, bukan kotak.

## Membuatnya

```python
from tokoh_bulat import TokohBulat, bahan_pola, campur   # kit/blender, untuk membuat tokoh baru
from aset import muat, bahan_foto, langit_foto
from latar_hidup import Burung, Debu, Asap, Tirai, Daun, Pejalan, waktu_dunia

from pemeran import hero, warga, kucing                # tokoh jadi, wajah ala stikman

o = hero("hoodie")
o.atur((0, 0, 0), arah=10, wajah=campur("senyum", "kaget", halus(9.7, 9.9, t)), lirik=(0.4, 0), kanan=(-0.2, -0.4, 0.9))
```

- Ekspresi: `datar senyum tawa nikmat kaget bingung kesal sedih ngeri`. Pakai `campur()` supaya peralihannya halus, 0,12–0,25 detik.
- Tokoh yang sudah jadi dan gambarnya: [pemeran-setup-1.md](../karakter/pemeran-setup-1.md). Kalau butuh orang baru, timpa ciri `warga()`, atau pakai `TokohBulat(...)` dengan `kulit`, `rambut`, `gaya_rambut`, `baju` (`garis`, `kotak`, `titik`), `celana`, `alas`.
- Tinggi tokoh sekitar 1,5 m dan lengannya pendek. Meja dapur 0,85 m, cangkir dibuat besar (garis tengah 13 cm).
- Garis tepi hanya untuk tokoh, hewan, dan benda yang dipegang. Latar tidak diberi garis tepi.
- Cahaya dalam ruangan yang sudah dicoba: `langit_foto(kuat=0.85)`, matahari 5,2 `#FFE2B4` lewat bingkai jendela, dua lampu isi besar (95 dan 44), `terang = 0.42`.

Proyek acuan: `projects/konten/hentikan-waktu/` (siang) dan `projects/konten/malam-tahun-baru/` (malam). Proyek baru dibuat dengan `node kit/studio.mjs new-setup1`, bukan dengan menyalin. Contoh adegannya ada di [adegan-keren.md](adegan-keren.md), dan angle-nya di [angle-setup-1.md](../kamera/angle-setup-1.md).

## Resep yang sudah terbukti di "hentikan-waktu"

`syuting`, `Jalur`, `gerak`, `loncat`, `Butir`, `Hujan`, `Redup`, dan kawan-kawannya ada di `kit/blender/panggung.py` (`from panggung import *`).

| Kebutuhan | Caranya |
|---|---|
| Kota | Gedung `grab3d:` (cafe-building, flower-shop, corner-shop, konbini-shop-front, mixed-use-building, apartment-building, noodle-shop-front) berjajar di kiri dan kanan jalan, tutup kedua ujung jalan dengan gedung tinggi. Aspal dan trotoar pakai `bahan_foto`. Pohonnya `grab3d:bush` setinggi 2,5–2,9 m |
| Langit cerah | `langit_foto("polyhaven:kloofendal_48d_partly_cloudy_puresky", .85, 200, "2k")` |
| Wajah tidak separuh gelap | Lampu isi yang ikut kamera, tenaganya sebanding jarak kuadrat (`syuting(isi=6)`) |
| Blur gerak | Sudah ada di `jalankan()` milik proyek itu: `perbarui()` dipanggil ulang di sekitar tiap frame, dan waktunya dijepit supaya blur tidak menyeberang potongan. Rana 0,42 |
| Jalan dan lari | `Jalur(...)` + `gerak(...)`: telapak diam terhadap tanah, pinggul turun sendiri pada langkah lebar, berputar dengan lompatan kecil |
| Mundur atau geser sedikit | `loncat(...)`, jangan menggeser badan pelan-pelan |
| Menjelaskan sebab | Butir berwarna bergaris tepi (`Butir`) di depan **latar polos**. Latar kota di belakang diagram membuatnya tidak terbaca |
| Normal lawan akibat | Dua potongan dengan kamera yang persis sama; hanya sebabnya yang berubah |
| Cermin atau kaca | Tokoh kembar yang dicerminkan di balik bingkai, bukan pantulan sungguhan |
| Gelap | Padamkan semua lampu dan beri nyala pada bahan `putih-mata` |

Jebakan yang sudah ditemui: tetes hujan di depan hidung tampak seperti ingus, tetes di dekat lensa jadi raksasa, kucing putih tampak abu-abu di tempat teduh (beri `nyala`), dan benda yang dipegang menutupi wajah kalau kamera lurus di depan.

## Resep malam hari (dari "malam-tahun-baru")

Alatnya ada di `kit/blender/`: `cahaya.py` (langit malam), `malam.py` (lampu, kembang api, panggangan), `tempat.py` (halaman, percikan, sepeda), `pesta.py` (angka raksasa, lautan rumah), dan `kerumunan.py` (penonton, drone).

| Kebutuhan | Caranya |
|---|---|
| Langit | `malam()`: gradasi biru tua buatan sendiri dengan tiga lapis bintang. HDRI malam jadi abu-abu dan bintangnya buram |
| Waktu render | **Lampu berbayang adalah biaya terbesar**: 17 lampu berbayang = 11,5 detik per frame, 2 lampu = 4,5 detik. Panggil `hemat_bayangan([lampu_utama])` di akhir tiap adegan |
| Bayangan hilang | Pesan "Shadow buffer full" berarti jatahnya habis: `eevee.shadow_pool_size = "2048"` |
| Wajah tetap terbaca | Lampu isi kamera `isi` 1,7-2,6, ditambah satu lampu hangat dari depan dan satu biru dari belakang |
| Warna menyala jadi putih atau pink | Kecilkan kekuatan pancaran. Merah 3,6, warna lain 6-9 |
| Kembang api | `Mekar(...)`: garis cahaya yang selalu menghadap kamera. `Latar(...)` untuk yang jauh dan bergiliran. Hanya tontonan; jangan memperlihatkan cara membuat atau menyalakannya |
| Kerumunan | `Massa`: patung yang memantul. `tata()` menyembunyikan warga yang menghalangi kamera, tetap sepanjang satu potongan |
| Pantulan di air | Benda kembar yang dicerminkan di bawah permukaan setengah tembus. Dasarnya harus jauh di bawah |
| Kucing dari dekat | `kit/blender/kucing_bulu.py`. Bulu tanpa bayangan (`visible_shadow = False`), kalau tidak bulu putih jadi abu-abu |
| Lengan polos | `o.lentur = .94`, supaya garis tepi tidak muncul sebagai bintik hitam di siku |

## Kata grafis yang harus dipakai, bukan "buat realistis"

Rangkuman enam video tips dari pemilik: [bajaj](https://www.instagram.com/reel/DhejU7rpoJt/), [hutan 12 istilah](https://www.instagram.com/reel/DhcMJ8itjJC/), [rumah gadang](https://www.instagram.com/reels/DhXZaWiuFbo/), [warung](https://www.instagram.com/reels/DhZ31TjNtj8/), [7 teknik](https://www.instagram.com/reel/DhVpJ4YObnr/), [motor dari foto](https://www.tiktok.com/@much.ayat/video/7723634507840032001). Videonya memakai Three.js; kolom kanan adalah padanannya di Blender kita.

| Istilah | Gunanya | Di sini |
|---|---|---|
| Foto acuan dulu | Bentuk tidak ngawur | Cari foto atau aset asli sebelum memodelkan |
| Bagian dipisah | Roda berputar, setang belok, pintu terbuka | Tiap bagian bergerak punya objek dan titik putar sendiri |
| PBR textures, normal/bump | Bata, kayu, dan kain terasa nyata | `bahan_foto()` |
| Displacement | Tebing dan tanah punya bentuk, bukan gambar | `Rakit` atau modifier Displace dengan peta tinggi |
| Roughness map | Yang basah mengilap, yang kering kusam | `bahan_foto(kasar=...)` |
| Ambient occlusion | Celah gelap, benda tidak mengambang | Sudah aktif lewat raytracing; tambah `ao=0.7` di tekstur |
| Soft shadow | Tajam dekat benda, lembut di ujung | `matahari(sudut=1.2)` |
| Planar reflection | Lantai basah memantulkan | Raytracing, bahan `Coat Weight` 0.5, kasar 0.15 |
| Subsurface scattering | Daun dan kain tembus cahaya | `Subsurface Weight` atau `Transmission` pada daun |
| Fresnel rim | Tepi benda menyala, lepas dari latar | Lampu dari belakang benda |
| Alpha masking | Daun berbentuk daun, bukan kotak | Aset tanaman Poly Haven |
| Instancing | Ribuan daun atau orang tanpa berat | `kembar(mesh)` di `latar_hidup.py` |
| Flow map, particle | Air mengalir, uap, percikan | `Asap`, `Debu`, metaball untuk cairan |
| Volumetric light, distance fog | Cahaya terlihat di udara, ada kedalaman | `kabut_air()` berbentuk kotak, jangan kabut World |
| Emissive bloom | Lampu menyebar | Compositor Glare, kuat paling banyak 0,4 |
| Tone mapping | Terang tidak pecah | `Khronos PBR Neutral` |

Cara menilai: matikan satu istilah, render, bandingkan. Kalau tidak ada bedanya, istilah itu belum benar-benar bekerja.

## Belum dibuat

- Kacamata, peci, dan rok panjang untuk warga.
- Gerak bibir yang mengikuti kata. Mulut sekarang hanya mengikuti emosi.

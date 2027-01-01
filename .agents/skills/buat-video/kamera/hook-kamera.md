# Cara mendapatkan hook kamera

Hook kamera = gerakan kamera di 0–6 detik pertama yang membuat penonton bertanya "ini apa?" lalu langsung mendapat sebagian jawabannya. Pemilik: "percuma jika 5 detik pertama tidak bisa menarik penonton."

Panduan ini berisi langkahnya, enam pola yang sudah pernah dibuat lengkap dengan angkanya, dan pemeriksaannya. Angle untuk adegan lain ada di [angle-setup-1.md](angle-setup-1.md).

## Langkahnya

1. **Tulis satu pertanyaan** yang harus muncul di kepala penonton pada detik ke-0. Contoh: "kenapa kasurnya penuh es?"
2. **Cari potongan gambar paling aneh** dari cerita itu, bukan awal ceritanya. Kaki di antara es lebih aneh daripada rumah dari jauh.
3. **Pilih satu pola** di bawah yang cocok dengan kalimat pertamanya.
4. **Cocokkan dengan kata.** Buka `waktu-kata.json`, lalu tulis tabel per setengah detik: kata, yang terlihat, letak kamera. Setiap kata benda harus terlihat saat diucapkan.
5. **Atur lajunya:** pelan → sangat cepat → mengerem mendadak di wajah. Perubahan lajunya yang terasa seru.
6. **Buat gambar ke-0 dulu**, perlihatkan ke pemilik, baru kerjakan sisanya.
7. **Periksa** dengan daftar di bagian akhir.

## Enam pola

![Lima pembuka yang sudah tayang](hook-lima-video.jpg)

Dari atas: malam-tahun-baru, hentikan-waktu, survival-amazon-24jam, habiskan-23-triliun, mancing-tiga-tempat.

| Pola | Pertanyaan yang muncul | Cocok untuk kalimat | Contoh |
|---|---|---|---|
| **1. Bagian tubuh dulu, wajah belakangan** | "Dia kenapa?" | "Kaki menggigil, napas berasap" | `kamar`, indonesia-hujan-salju |
| **2. Satu terbangan menembus benda** | "Ini di mana?" | Hari besar, tempat megah, angka penting | `buka`, malam-tahun-baru |
| **3. Dari balik pengintai** | "Siapa yang mengintai?" | Pagi biasa yang sebentar lagi kacau | `dapur1`, hentikan-waktu |
| **4. Benda raksasa jatuh dari langit** | "Benda apa itu?" | Memperkenalkan alat atau mesin | `a1`, survival-amazon-24jam |
| **5. Mundur sampai jumlahnya terlihat** | "Sebanyak apa?" | Uang, orang, atau barang yang sangat banyak | `a1`, habiskan-23-triliun |
| **6. Menunggu lalu dikejutkan** | "Dapat apa?" | Harapan yang ternyata zonk | adegan sandal, mancing-tiga-tempat |

### Pola 1: bagian tubuh dulu, wajah belakangan

![Kaki, wajah tidur, kaget, lalu jendela](hook-bangun-tidur.jpg)

Permintaan pemilik 31 Desember 2026: "hooknya kalau bisa orang itu dalam keadaan tidur, baru buka jendela". Versi ini belum dinilai pemilik saat ditulis.

| Detik | Kata | Yang terlihat | Kamera → lihat | Lensa |
|---|---|---|---|---|
| 0 | Kaki | Telapak kaki menyembul dari selimut, es menusuk di kasur | (-1,30, -1,02, ,98) → (-1,52, ,46, ,78), miring -6 | 27 |
| 1,05 | menggigil | Mendekat pelan, es merambat ke kaki | (-1,36, -,72, 1,04) → (-1,52, ,52, ,80) | 31 |
| 1,62 | napas | **Melesat** di atas selimut, 1,3 m dalam 0,57 detik | (-1,30, ,42, 1,78) → (-1,52, 1,34, ,92), miring 5 | 25 |
| 2,0 | berasap | Mengerem tepat di atas wajah tidur | (-1,36, ,62, 1,70), laju 0 | 27 |
| 2,12 | – | **Mata terbelalak** | Mendekat 14 cm saja | 27→32 |
| 2,76 | jendela | Potong. Ia lari ke jendela, terlihat dari belakang | (,62, -,75, 1,30) → (-,22, 1,05, 1,18) | 22 |
| 3,4 | berembun | Tangannya menyentuh kaca beku | (-,50, ,25, 1,26) → (,38, 1,7, 1,30) | 27 |
| 4,24 | Begitu kamu buka | Potong ke **luar**, jendela terbuka, wajahnya kaget. Pemandangannya ditahan | (1,05, 5,0, 1,10) → (,46, 3,45, 1,24) | 27→36 |
| 6,6 | Halaman rumah | Baru pemandangannya: kamera terbang keluar | lanjut ke `halaman` | 35→21 |

Kuncinya **menahan jawaban**: reaksi wajah dulu (4,24), yang dilihatnya belakangan (6,6). Ranjangnya di `(-1,52, 0,75)`, kepala ke arah +Y. Alatnya `rebahkan` dan `Selimut` di `kit/blender/tidur.py`.

### Pola 2: satu terbangan menembus benda

Tabel detik dan lajunya ada di [angle-setup-1.md](angle-setup-1.md#lima-detik-pertama). Intinya: benda raksasa di gambar ke-0, kamera menembus lubangnya (40 m/dtk), menukik, lalu mengerem 1,8 m di depan wajah.

### Pola 3: dari balik pengintai

Kamera `(-1,74, 1,69, 2,54)` → `(-1,70, 1,65, 2,44)`, lihat `(-,42, ,40, ,66)`, lensa 21→24, bukaan 3,2, miring 3. Kepala kucing mengisi sepertiga bawah layar, tokoh kecil di atasnya. Potong ke wajah tokoh paling lambat di detik 2,5.

### Pola 4: benda raksasa jatuh dari langit

Kapsul jatuh di detik 0,6–1,1 dengan debu dan cahaya di lantai, lalu tiga bidikan: mendorong rendah `(-1,72, -3,15, 1,08)` → `(-1,42, -2,55, 1,38)`, memutar naik `(1,55, -2,25, ,78)` → `(-,95, -3,65, 1,92)` dengan miring 4,5→0, lalu masuk dari kerumunan `(-2,10, -6,35, 1,78)` → `(,82, -3,55, 1,52)`. Efeknya di [koreografi-susun.md](../gaya/koreografi-susun.md).

### Pola 5: mundur sampai jumlahnya terlihat

Satu tarikan mundur 0–4,2 detik: `(,35, -3,55, 1,48)` → `(-,45, -5,85, 2,55)`, lihat `(0, 1,25, 1,22)` → `(0, 4,65, 1,75)`, lensa 32. Tokoh mengecil, tumpukan di kiri kanannya bertambah tiap kata. Label angka muncul di detik 0,5.

### Pola 6: menunggu lalu dikejutkan

Kamera hampir diam 4,4 detik, lalu mendekat cepat saat tali ditarik dan sandal muncul dari air. Hanya cocok kalau kalimatnya lucu. **Paling lemah untuk menahan penonton**, jadi tambahkan kejadian kecil sebelum detik ke-2.

### Bukan pembuka, tetapi satu keluarga: dari punggung ke seluruh kota

![Dari jendela kamar sampai seluruh kota](../pustaka/kota-udara.jpg)

Untuk kalimat "begitu kamu buka jendela, ternyata semuanya...". Urutannya: **wajah kaget dari luar → punggungnya → yang ia lihat → skala sebenarnya**. Contohnya `halaman()` di `indonesia-hujan-salju`, detik 6,6–12,3, tanpa satu potongan pun.

| Detik | Kata | Yang terlihat | Kamera → lihat | Lensa |
|---|---|---|---|---|
| 6,6 | Halaman rumah | Punggungnya, dua tangan di kusen, tetangga melongo di luar | (,66, -1,30, 1,52) → (,20, 6,0, 1,05) | 25 |
| 7,42 | rumah | **Menembus jendela** di samping kepalanya, 12 m/dtk | (,84, 2,35, 1,50) → (,4, 11, 2,0) | 18,5 |
| 8,2 | genteng | Naik di atas atap bersalju, 16 m/dtk | (1,1, 11,8, 7,3) → (-,2, 25, 3,6) | 19 |
| 9,3 | pohon mangga | **Melambat**, lewat tepat di samping mangga bersalju | (,3, 20,0, 9,6) → (-1,1, 39, 3,7) | 20 |
| 10,4 | tertutup | Naik cepat; huruf kota muncul dari balik rumah | (0, 23,6, 15) → (-,3, 66, 3) | 20 |
| 12,3 | putih dingin | Mengerem di ketinggian 29 m, seluruh kota terlihat | (,2, 27,2, 29,4) → (0, 106, 6) | 21,5 |

Kuncinya dua kali melambat: di benda yang disebut naskah, dan di pemandangan terakhir. Putarannya paling cepat 0,9° per frame.

## Kode kerangka

```python
from panggung import Lintasan                    # jalur mulus lewat titik-titik; aman=False = lebih mengalir, bisa sedikit melewati titik
ma = Lintasan((0, (x, y, z)), (1.05, (...)), (1.62, (...)), (2.0, (...), (0, 0, 0)))   # isian ketiga = laju; nol = berhenti tanpa memantul
li = Lintasan((0, (...)), ...); ls = Lintasan((0, 27), (1.05, 31), (1.62, 25)); gl = Lintasan((0, -6), (1.05, 0))
k = Kamera(27, 3)
def pada(t):
    v = round(t + T0, 5)
    k.o.data.lens, k.o.data.dof.aperture_fstop = ls(v), 3.4
    k.lihat(ma(v), li(v), fokus, gl(v))           # fokus pindah dari benda ke o.depan_muka() saat kamera melesat
```

## Pemeriksaan sebelum dianggap jadi

Buat lembar 12 gambar: `0, 0.4, 0.9, 1.3, 1.6, 2.0, 2.3, 2.8, 3.1, 3.6, 4.5, 6.0`.

- [ ] Gambar ke-0 langsung aneh atau megah, **tanpa** membaca tulisan apa pun.
- [ ] Tiap gambar berbeda jelas dari sebelumnya. Dua yang mirip berarti ada setengah detik yang kosong.
- [ ] Wajah terlihat besar paling lambat di detik ke-2,5.
- [ ] Ada satu perubahan ekspresi yang tajam (tidur → kaget, tenang → panik).
- [ ] Label tidak menutupi mata. Tempat dan suhu/angka penting muncul sebelum detik 0,3.
- [ ] Efek suara jatuh tepat di kejadiannya: es, wus kamera, sentakan mata.
- [ ] Kamera berputar paling banyak 5° per frame di 60 fps.

## Jebakan yang sudah terjadi

| Yang terlihat | Perbaikannya |
|---|---|
| Mata berkedip tepat saat harusnya kaget | Jangan taruh `kedip` 0,5 detik sesudah ekspresi berubah |
| Celana menembus telapak kaki saat dilihat dari bawah | `rebahkan` menggeser telapak 3 cm |
| Telapak kaki polos seperti lonjong | Jari kaki, dibuat otomatis oleh `rebahkan` |
| Dinding di belakang kepala kosong | `perabot_kamar`: jam, kalender, sandaran ranjang |
| Napas menutupi mata | Titik napas di mulut, arahnya menjauh dari kamera |
| Pembuka diam lebih dari 1 detik | Ditolak pemilik di `malam-tahun-baru` v1: "terlalu polos" |
| Siku melebar ke luar selimut | `siku=(.45, .35, -1)`, siku ke arah pinggul |

## Tanamkan tandanya sejak detik 0

Kejadian besar di pembuka tidak boleh muncul tiba-tiba. **Perlihatkan versi tipisnya sejak gambar pertama**, lalu tebalkan pelan-pelan sampai puncaknya. Koreksi pemilik 31 Desember 2026: kabut yang menelan rombongan "seharusnya ada tipis tips" sejak awal.

| Puncaknya | Tandanya sejak detik 0 |
|---|---|
| Kabut menelan orang | Kabut setinggi lutut merayap di sela kaki (`KabutRendah(...).perbarui(v, mata, 1.15 → 1.8 → 2.7)`) |
| Banjir | Genangan kecil di dekat sandal, riaknya bergerak |
| Gempa | Air di gelas bergetar |
| Salju atau hujan lebat | Beberapa butir melintas di depan lensa |
| Listrik padam | Lampu berkedip sekali |

Tandanya jangan menutupi benda utama. Penonton cukup merasakannya.

## Menambah pola baru

Sesudah sebuah video tayang, tambahkan barisnya di tabel, strip 10 gambarnya, angka kameranya, dan penilaian pemilik. Pola yang ditolak tetap ditulis, dengan alasannya.

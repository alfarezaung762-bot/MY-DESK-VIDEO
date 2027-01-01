# Kapan memakai efek suara (3D Real Setup 1)

Daftar kejadian → bunyi → keras-pelannya → kapan jatuhnya. Diambil dari tiga video yang sudah jadi. Cara mencari dan mencampurnya ada di [desain-sfx.md](desain-sfx.md). Pemilik pernah berulang kali mengatakan efek suaranya kurang, jadi **mulai dari banyak, lalu kurangi yang menutupi narator**.

## Urutan kerja

1. Buka papan cerita. Untuk tiap adegan, tandai: **apa yang bergerak, apa yang muncul, apa yang berhenti, dan kapan gambar berpindah**.
2. Setiap tanda dapat satu baris bunyi dari tabel di bawah.
3. Pilih **satu bintang** per kejadian. Yang lain mengalah jadi `utama` atau `pendukung`.
4. Pasang latar tempat dari awal sampai akhir adegan, supaya tidak pernah kosong.
5. Cari bunyinya di bank dengan `node kit/pustaka.mjs cari <kata>`, tulis di `suara.py` proyek, lalu jalankan. Ia menyebutkan efek yang tertutup dan bagian yang lebih dari 4 detik tanpa efek. Betulkan sampai bersih.
6. Dengarkan sekali di speaker HP.

Takaran yang dipakai `indonesia-hujan-salju`: 135 detik, 387 efek. Pada baris kodenya, yang ditulis `utama` sekitar dua kali jumlah `bintang`, dan `halus` hanya sedikit.

## Pasti pakai

| Kejadian di layar | Bunyi | Peran | Jatuhnya |
|---|---|---|---|
| **Detik ke-0** | Hentakan pembuka yang cocok dengan gambarnya | bintang | Tepat 0,00. Jangan mulai dari hening |
| Kaki menapak | Langkah sesuai alasnya: tanah, salju, lumpur, kayu, batu | utama kalau berjalan itu intinya, selain itu pendukung | Tiap telapak menyentuh tanah, kiri kanan bergantian `pan ±.12`, nada diacak ±5% |
| Tokoh melompat, lalu mendarat | Pegas atau wus, lalu gedebuk | utama | Gedebuk tepat saat menapak |
| Mata terbelalak, kaget | Pop | utama. Bintang kalau itu puncak adegannya | Bersamaan dengan ekspresinya, bukan sesudahnya |
| Tangan menunjuk atau jari keluar | Wus kecil, atau pop kalau menghitung | utama | Saat jarinya mulai keluar |
| Menghitung satu, dua, tiga | Pop yang nadanya naik | utama | Tepat di tiap angka |
| Benda jatuh atau menghantam | Gedebuk, bruk, atau logam sesuai bahannya | bintang | Di frame sentuhannya |
| Benda pecah, patah, retak | Retak, lalu bruk 0,05–0,3 detik kemudian | bintang | Retak sedikit mendahului jatuhnya |
| Pintu, jendela, ritsleting, tas, HP | Bunyi bendanya sendiri | utama | Mulai saat bergerak |
| Label atau angka penting muncul | Pop, denting, atau cap | pendukung | Saat ukurannya membesar |
| Kata "tapi", "ternyata", "eh" | Nada turun atau hentakan pendek | bintang | Di awal katanya |
| Bahaya terungkap | Hentakan nada tengah, bukan hanya bas | bintang | Saat bahayanya terlihat |
| Napas berasap, menggigil | Embusan napas, gigi gemeretuk | utama | Mengikuti gerak mulut |
| Kamera melesat atau berputar cepat | Wus panjang | utama | **Puncaknya** di titik tercepat, pakai `sampai(...)` |

## Pakai kalau perlu

| Kejadian | Bunyi | Aturan |
|---|---|---|
| Pindah gambar | Wus halus 0,10 detik sebelum potongan (`potong(...)`) | Jangan keras. Potongan antara dua wajah yang sedang bicara boleh tanpa bunyi |
| Menuju kejutan | Riser 0,6–1,2 detik | Paling banyak sekali tiap 20 detik. Ambil ujungnya dengan `ekor()` |
| Kegembiraan, benda indah | Gemerlap | Peran halus sampai pendukung |
| Orang banyak | `massa(d, riang)`: 0 bergumam, 1 bersorak | Latar `tempat`, naikkan sesaat waktu bersorak |
| Hewan | Suaranya sendiri | Sekali, di jeda kalimat |

## Jangan pakai

- **Di atas kata penting.** Kalau dua-duanya harus ada, geser bunyinya ke jeda atau biarkan `jaga_kata()` mengecilkannya (sudah dijalankan oleh `selesai()`).
- **Musik atau lagu orang lain.** Shorts di atas 60 detik dengan lagu berklaim bisa diblokir.
- **Bunyi yang tidak ada bendanya di layar**, kecuali latar tempat dan kejutan yang memang belum terlihat.
- **Bunyi yang sama persis berturut-turut.** Ubah nadanya, atau pakai rekaman lain.
- **Dua bintang bersamaan.** Yang terdengar malah tidak ada.

## Sengaja hening

Hening adalah efek paling kuat kalau jarang dipakai. Matikan latarnya mendadak 0,3–1 detik saat:

- waktu berhenti atau listrik padam
- tokoh sadar ia sendirian
- tepat sebelum puncak paling keras

Contohnya "mati" di detik 65,06 `indonesia-hujan-salju`: semua bunyi putus, lalu hanya pop kedipan mata.

## Latar menurut tempat

| Tempat | Latar | Penghuni yang lewat |
|---|---|---|
| Kamar | Angin di celah, kipas, jam | Tetangga, motor jauh |
| Jalan kampung | Obrolan jauh, burung | Pedagang, sepeda, ayam |
| Hutan gunung siang | Angin di daun, serangga | Burung, ranting, tetes embun |
| Hutan gunung malam | Jangkrik, angin rendah | Burung hantu, dahan berderit |
| Dekat sungai | Air mengalir, makin keras saat mendekat | – |
| Malam pesta | Orang ramai | Letusan jauh |
| Diagram, latar polos | `sunyi` | Hanya bunyi benda yang dijelaskan |

## Menulisnya

```python
e(2.14, pop(4), "bintang", 0, "mata terbelalak")                 # detik, klip, peran, kiri-kanan, nama
sampai(1.62, wus("b"), "utama", 0, "kamera melayang")            # puncak bunyinya jatuh di detik 1,62
p.latar(0, 4.24, angin(5, .5), "tempat", "angin di celah jendela")
potong(12.3, 14.42, 17.38)                                       # wus halus di tiap pindah gambar
```

Semua bunyi siap pakai ada di [kit/audio/bank_bunyi.py](../../../../kit/audio/bank_bunyi.py), lengkap dengan keterangannya: tokoh, rumah, kendaraan, alam, salju, gunung, pesta, dan penegas. Daftarnya juga ada di [indeks-otomatis.md](../pustaka/indeks-otomatis.md#bunyi-kitaudio). Contoh pemakaian paling lengkap: `projects/konten/indonesia-hujan-salju/suara.py`.

## Menambah bunyi baru

Bunyi yang bisa dipakai lagi ditulis di `kit/audio/bank_bunyi.py`, bukan di proyeknya: satu fungsi, satu kalimat keterangan, lalu `node kit/pustaka.mjs`. Sesudah sebuah video selesai, tambahkan juga kejadian yang belum ada di tabel atas. Tulis juga koreksi pemilik, misalnya "terlalu pelan" atau "mengganggu", beserta videonya.

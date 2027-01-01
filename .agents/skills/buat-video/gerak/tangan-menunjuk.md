# Tangan menunjuk dan menghitung (3D Real Setup 1)

Tangan bawaannya **bulatan polos**. Jari hanya keluar saat menunjuk, mengacung, menghitung, atau mencolek, lalu masuk lagi. Ini pilihan pemilik: tangan berjari penuh "saat memegang selalu kurang pas". Kodenya `kit/blender/tangan.py`.

![Sembilan isyarat dari santai sampai penuh, dan uji menunjuk benda](tangan-menunjuk.jpg)

Tiap baris satu isyarat: santai → tangan bergerak → jari mulai keluar → hampir penuh → penuh. Baris terakhir menguji `tunjuk()`: telunjuknya mengikuti bola merah di lima tempat.

## Memakainya

```python
from tangan import Isyarat, tunjuk
S = Isyarat("tunjuk_depan")
P = T(letak) @ R(arah, "Z")                                   # badan tokoh
u = halus(3.40, 3.70, v) * (1 - halus(4.60, 4.85, v))         # naik, tahan, turun
o.atur(letak, arah, wajah="senyum", **S.pose(P, u))
o.atur(letak, arah, **tunjuk(P, "kanan", titik_benda, u))     # menunjuk benda mana pun
```

## Isyarat yang tersedia

| Nama | Jari | Pakai saat |
|---|---|---|
| `tunjuk_depan` | Telunjuk lurus ke depan badan | Kata "kamu", menunjuk lawan bicara. Badan diputar 40° dari kamera supaya jarinya terlihat |
| `tunjuk_atas` | Telunjuk ke langit | Langit, ide, "tunggu dulu" |
| `tunjuk_samping` | Telunjuk ke samping | Benda di sebelahnya, papan, label |
| `tunjuk_bawah` | Telunjuk ke tanah | Jejak, kaki, benda jatuh |
| `tunjuk_diri` | Telunjuk ke dada | "Aku?", merasa bersalah |
| `tunjuk_dua_arah` | Dua telunjuk berlawanan | Bingung memilih, jalan bercabang |
| `acung_satu`, `acung_dua`, `acung_tiga` | Satu sampai tiga jari | Hitungan. Naik tepat di angkanya |

## Cara kerjanya

- `genggam=` di `o.atur` menentukan jarinya: sampai `1` bulatan polos, `2` telunjuk, `3` dua jari, `4` tiga jari. Bisa satu nilai atau `(kiri, kanan)`.
- Jarinya **tumbuh** dari bulatan. Nilai di antaranya, misalnya 1,5, berarti jari yang baru setengah keluar.
- **Jari selalu searah lengan bawah.** Untuk mengubah arah tunjuk, pindahkan letak tangannya, bukan memutar telapaknya. Fungsi `tunjuk()` menghitungnya sendiri.
- Bahu ada di `(±0,15, 0, 0,80)`, dan tangan paling jauh 0,50 m dari situ.

## Urutan geraknya

| Bagian | Lama | Yang terjadi |
|---|---|---|
| Ancang-ancang | 0,08 dtk | Tangan turun atau mundur sedikit |
| Bergerak | 0,20–0,30 dtk | Tangan menuju tempatnya, masih bulat |
| Jari keluar | 0,10–0,12 dtk | Sesudah tangan 60% sampai. **Jangan dari awal** |
| Tahan | Minimal 0,5 dtk | Penonton perlu waktu melihat arahnya |
| Jari masuk, lalu turun | 0,20 dtk | Jari masuk dulu, baru tangan turun |

Mata dan kepala melihat ke arah yang ditunjuk 0,1 detik **sebelum** jarinya sampai. Pasangkan dengan wus kecil atau pop tepat saat jarinya keluar.

## Supaya terbaca di layar HP

- Beri jarak antara jari dan wajah. Jari di depan pipi tidak terlihat.
- Kamera 20–40° dari samping. Menunjuk lurus ke lensa hanya terlihat sebagai bulatan, jadi geser sedikit.
- Telunjuk sengaja keluar dari sisi jempol. **Jangan pindahkan ke tengah**: satu jari tegak di tengah bisa disalahartikan sebagai isyarat kasar.
- Latar di belakang jari harus lebih gelap atau lebih terang daripada kulitnya.

## Jangan

- Mengeluarkan jari saat memegang benda, melambai, bersorak, atau berjalan.
- Menunjuk terus sepanjang adegan. Satu kali per kalimat sudah cukup.
- Menghitung lebih dari tiga. Pakai label angka.

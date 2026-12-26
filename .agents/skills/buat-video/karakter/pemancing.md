# Tokoh: Pemancing bercaping

![Pemancing dengan sandal jepit dan dengan sepatu](pemancing.jpg)

Disetujui pemilik pada 26 Desember 2026. Tokohnya boleh dipakai lagi; ceritanya harus baru.

## Ciri tetap

| Bagian | Ciri |
|---|---|
| Badan | Seperti boneka, bentuk bulat, tinggi 1,75 m |
| Topi | Caping anyaman |
| Kaus dan celana | Kaus oranye `#F28A1E`, celana biru selutut `#2E4A6B` |
| Kulit | `#B9794E` |
| Mata | Oval hitam dengan titik cahaya. Saat berkedip, titik cahayanya ikut hilang |
| Tangan | Bola polos, tanpa jari |
| Kaki | Telapak bulat tanpa jari, ujungnya sedikit membuka keluar, selalu beralas kaki |

Jari tangan dan jari kaki tidak dibuat, karena terlihat aneh menurut pemilik.

## Sandal atau sepatu

Pemilik suka dua-duanya, jadi dipakai bergantian mengikuti cerita.

| Alas kaki | Kapan dipakai |
|---|---|
| Sandal jepit putih dengan tali biru | Awal cerita, alat masih sederhana, suasana santai |
| Sepatu merah bersol putih | Setelah tokoh "naik level": alat lebih bagus, tempat lebih jauh |

- Ganti alas kaki hanya saat pindah adegan, bersamaan dengan perubahan di cerita.
- Warnanya harus beda dari kulit dan tanah. Telapak kecil sewarna kulit terlihat seperti kaki buntung dari depan.
- Tokoh lain di adegan yang sama boleh memakai yang berbeda.

## Memakainya di Blender

```python
o = Tokoh(alas="sandal")   # atau alas="sepatu"
o.atur((0, 0, 0), arah=16, mulut="tawa", alis=.4)
```

- `mulut`: `senyum`, `datar`, `sedih`, `o`, `tawa`. `alis`: -1 marah sampai 1 kaget. `kedip`: 1 berarti mata tertutup.
- Tokoh lain cukup ganti warna: `Tokoh(kaus, celana, topi, kulit)`. `topi` diisi warna untuk topi pet, atau `"caping"`.
- Kodenya ada di `projects/konten/mancing-tiga-tempat/blender/makhluk.py`. Salin ke proyek baru, jangan ubah aslinya.

## Sebelum render penuh

Lihat gambar kecil tiap adegan dan pastikan: kaki terlihat dan menapak, wajah tidak tertutup benda, serta mata terlihat wajar saat berkedip.

# Merancang tokoh baru

Untuk 3D Real Setup 1. Semua tokoh memakai badan yang sama (`TokohBulat`), jadi tokoh baru dibuat dari **siluet kepala + baju + satu ciri khas**, bukan dari badan baru.

## Ukuran tetap

| Bagian | Ukuran | Catatan |
|---|---|---|
| Tinggi | 1,5 m, anak 78% | Tokoh dewasa sama tinggi |
| Kepala | 0,55 × 0,52 × 0,58 m, pusatnya di 1,17 m | Lebih dari sepertiga tinggi tubuh. Inilah gayanya |
| Badan | Pinggang 0,47 m, leher 0,89 m | `q` di fungsi tempel: 0 pinggang, 1 leher |
| Garis tepi | 12,5 mm, hitam | Dibuat otomatis oleh `Jala(..., tepi=)` |
| Tangan | Bulatan 1,3 kali lebar lengan | Jari hanya saat menunjuk |
| Wajah | Ala stikman | Sudah "100% setuju". Jangan diubah |

## Urutan merancang

1. **Tentukan siluetnya.** Dari jauh, tokoh dikenali dari bentuk kepala: sanggul, kerudung, peci, blangkon, topi, caping, helm. Dua tokoh dalam satu adegan tidak boleh bersiluet sama.
2. **Pilih dua warna utama** yang belum dipakai tokoh lain di adegan itu, dan jauh dari cokelat batik tokoh utama.
3. **Pilih motif:** `bahan_pola` untuk garis, kotak, titik; `bahan_batik` untuk batik. Motif mengikuti lekuk badan.
4. **Tambahkan satu ciri kecil** yang kelihatan dari dekat: anting, dasi, bordir, tusuk konde.
5. **Buat lembar empat sisi** (depan, samping, belakang, berlari), lalu kecilkan sampai seukuran layar HP. Kalau tidak terbaca, bentuknya terlalu rumit.
6. **Tunjukkan ke pemilik dan tunggu.**

## Alat untuk tiap bagian

| Bagian | Alat | Contoh |
|---|---|---|
| Baju, celana, kulit, rambut | `_tokoh(nama, "stikman", baju=, celana=, kulit=, gaya_rambut=)` | Semua |
| Rambut | `belah`, `koma`, `pendek`, `kuncir`, `gondrong`, `topi`, `jilbab` | `pemeran.py` |
| Tempelan di dada: kerah, dasi, kancing, ritsleting, selendang | `o._tempel_dada(nama, titik, bahan, angkat)` | Dasi SD, kebaya |
| Benda di kepala: peci, blangkon, sanggul | `_tempel_kepala(o, nama, titik, bahan)` | `_peci`, `_blangkon`, `_sanggul` |
| Kain sampai mata kaki: jarik, sarung, rok | `_kain(o, bahan, mekar=)` | Kebaya, peci, lurik |
| Lengan pendek atau bermanset | `_ganti(o, "lengan", _manset(...))` | Anak SD, hoodie |
| Sandal jepit | `_sandal_jepit(o, warna)` | Hampir semua |
| Tulisan di baju | `_angka(o, isi, q, ukuran, bahan)` | Hoodie 2027 |
| Caping, helm | `caping(o)`, `helm(o, warna)` | Petani, pengendara motor |
| Jenggot | `jenggot=True` | Tokoh setelah lama membeku |

```python
o = _tokoh("satpam", "stikman", gaya_rambut="topi", kain="#1E2A44", baju=bahan("satpam", "#F4F6FA", .8), celana=bahan("celana-satpam", "#1E2A44", .8), alas="#15151A")
o._tempel_dada("tk_satpam_lencana", [(.07, .72), (.12, .72), (.12, .62), (.07, .62)], EMAS(), .012)
_sandal_jepit(o); o.lentur = .94; o.atur()
```

Taruh tokoh khas Indonesia yang baru di `ciri` dan `KHAS` dalam `kit/blender/busana.py`.

## Yang pernah ditolak pemilik

| Ditolak | Alasannya | Jadinya |
|---|---|---|
| Baju tidur garis | "jangan pakai baju tidur motif itu" | Batik parang |
| Motif awan merah | Mirip jubah tokoh anime | Parang atau kawung |
| Bola tangan gelap kecil | "seperti buntung dan mengerikan" | Bulatan warna kulit yang lebih besar |
| Tangan berjari penuh | "saat memegang selalu kurang pas" | Jari hanya saat menunjuk |
| Ekspresi anak-anak, mata besar, pipi merah | "jangan ada ekspresi anak-anak" | Wajah stikman |
| Semua warga berbaju biasa | "agar terlihat suasana seperti di Indonesia" | Warga berbusana khas |

## Cacat yang sering muncul

| Yang terlihat | Sebab dan perbaikan |
|---|---|
| Celana menyembul di pinggang kain | `o.pinggul` disembunyikan oleh `_kain` |
| Lutut atau betis keluar dari kain saat berlari | Jangan membungkus kaki dengan elips. `_kain` memakai selubung cembung kedua kaki di tiap ketinggian. Hitungan otomatis **tidak** menangkap cacat ini, jadi lihat lembar gambarnya |
| Bintik hitam di siku | `o.lentur = .94` untuk lengan polos |
| Peci terlalu tinggi | Tingginya 20 cm di atas dahi, bukan mengikuti puncak rambut |

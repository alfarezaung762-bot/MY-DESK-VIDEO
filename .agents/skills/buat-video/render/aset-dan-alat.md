# Aset 3D dan Alat dari Luar

Jangan memodelkan dari nol benda yang sudah ada aset bebasnya. Yang dibuat sendiri: tokoh, hewan utama, dan benda khas cerita.

## Mencari dan mengunduh

```powershell
uv run python kit/aset/cari_aset.py cari kettle
uv run python kit/aset/cari_aset.py cari "wood floor" --jenis tekstur
uv run python kit/aset/cari_aset.py ambil polyhaven:wall_clock grab3d:refrigerator
tools\blender\blender.exe -b --factory-startup -P kit/blender/lihat_aset.py -- explore/foto/lihat.png grab3d:cat polyhaven:wall_clock
```

1. Cari dengan **kata Inggris**. Coba dua atau tiga kata lain sebelum menyerah.
2. **Lihat dulu bentuknya** dengan `lihat_aset.py`: pantas dengan gayanya? muka menghadap ke depan?
3. Muat dengan `muat("sumber:nama", tinggi=meter)`. Dasarnya otomatis di z = 0.
4. Cek tinggi permukaan asetnya. Lantai aset dapur ternyata 20 cm di atas dasarnya, sehingga kaki tokoh tenggelam. `periksa_frame.py` menangkapnya.
5. Kalau tidak ada, buat sendiri memakai 2–4 foto acuan.

Hasil unduhan ada di `explore/cache/aset/` dan **tidak masuk Git**. Lisensinya dicatat di `kredit.json`.

## Sumber yang sudah dicoba (30 Desember 2026)

| Sumber | Isi | Lisensi | Catatan |
|---|---|---|---|
| [Poly Haven](https://polyhaven.com) | 522 model, tekstur, langit HDRI | CC0 | Paling realistis. API-nya meminta tulisan "Powered by Poly Haven", jadi cantumkan di deskripsi |
| [Grab3D](https://grab3d.com) | 3.835 model, banyak yang bergaya kartun | CC0 | Sebagian dibuat dengan bantuan AI; periksa bentuknya |
| [ambientCG](https://ambientcg.com) | Tekstur foto | CC0 | Lewat `--jenis tekstur` |

Sumber lain, buka sendiri dan **baca lisensi tiap berkas**: [BlenderKit](https://www.blenderkit.com) (banyak yang *royalty free*: boleh dipakai di video, jangan disebar di repo), [Quaternius](https://quaternius.com) dan [Kenney](https://kenney.nl) (CC0, unduh paket zip), [Poly Pizza](https://poly.pizza) (butuh kunci API, sebagian wajib menyebut pembuat), [gobkit](https://gobkit.com/api/free). Jangan memakai aset tanpa lisensi jelas, model tokoh film atau gim, atau hasil *rip*.

## Repo GitHub yang berguna

| Repo | Lisensi | Ambil apanya |
|---|---|---|
| [agmmnn/awesome-blender](https://github.com/agmmnn/awesome-blender) | CC0 | Daftar add-on, aset, tutorial. Mulai dari sini kalau butuh sesuatu yang belum ada |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | MIT | Skill Blender dengan skrip: garis tepi dan toon, jalan, pencahayaan, pemeriksaan aset |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | MIT | 94 skill pendek: rig, cahaya, gaya kartun, daftar periksa |
| [Prithvi-Web/cinematic-city-blender](https://github.com/Prithvi-Web/cinematic-city-blender) | MIT | Cara menilai gambar pada ukuran asli, dipotong per petak |
| [pawtelstudio/cue-to-move-3d](https://github.com/pawtelstudio/cue-to-move-3d) | cek dulu | Gagasan memeriksa genggaman tangan per frame |
| [shivachandraeramalla/blender-contact-check](https://github.com/shivachandraeramalla/blender-contact-check) | tidak ada | Baca saja, jangan disalin |
| [ChrisJohnson89/blender-foot-contact](https://github.com/ChrisJohnson89/blender-foot-contact) | GPL-3.0 | Add-on kaki meluncur dan menembus lantai |

Belum ada yang dipasang. `periksa_frame.py` ditulis sendiri; gagasannya sejalan dengan tiga repo terakhir, kodenya tidak disalin. Sebelum memasang skill atau add-on dari luar, baca isinya dan minta izin pemilik.

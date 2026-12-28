# Catatan tuning naskah

Panduan naskah diperbaiki sedikit demi sedikit. Setiap koreksi pemilik menambah satu baris di sini, lalu aturannya ditulis di [pendek.md](pendek.md).

| Tanggal | Naskah | Versi | Koreksi pemilik | Aturan yang lahir | Hasil setelah tayang |
|---|---|---|---|---|---|
| 26 Des 2026 | Mancing, dari sandal sampai tuna | 1 ke 2 | Kurang mendidik, pembuka lemah, "kodok karet" tidak dikenal, minta ikan yang menunjukkan nilai pasar | 1–6 | - |
| 26 Des 2026 | Mancing, dari sandal sampai tuna | 2 ke 3 | Pemilik menulis kerangkanya sendiri, minta puncak yang lebih ekstrem, dan semua pernyataan harus benar | 7–12 | - |
| 26 Des 2026 | Mancing, dari sandal sampai tuna | 3 ke 4 (final) | Durasi boleh sampai 2 menit asal jelas dan padat; tiap penggantian umpan dijelaskan gunanya; penutup menanyakan pengalaman penonton | 13–15 dan batas durasi | Belum tayang |
| 27 Des 2026 | Habiskan Rp23 Triliun dalam 30 Hari *(dikerjakan di Gemini Web)* | 1 ke 4 (final) | (1) Versi ringkas AI ditolak karena kurang dramatis sampai klimaks; (2) Dilarang menyinggung daerah negatif / menyebut nama proyek sensitif (samarkan jadi *"satu kabupaten"*, seragamkan *"berstandar internasional"*); (3) Jeda visual tanpa suara saat saldo turun drastis; (4) Klimaks kontras makro→mikro (`Rp23 T` → sisa `Rp20.000` jam `23:40` di angkringan kakek); (5) Reaksi manusiawi pendek (*"kamu kaget"*, *"Wow, gila bener"*, *"tapi tunggu dulu"*); (6) Gabung label sama di akhir daftar agar tidak kaku (*"satu rumah sakit dan sembilan sekolah berstandar internasional"*); (7) Selipkan 1 pertanyaan reflektif sosial sebelum ajakan komentar | **16–20** (dimasukkan ke `pendek.md` atas permintaan pemilik) | Belum tayang (selesai render penuh lokal v2, 177 dtk, Hybrid 2D-in-3D) |
| 28 Des 2026 | Terdampar 24 Jam di Hutan Amazon | 1 ke 3 | (1) Pembuka diperkaya aksi menegangkan (*"tiba-tiba pintu kapsul tertutup"*); (2) Tolak alasan teknis muter-muter & satuan abstrak (*"kelembapan 80% keringat susah menguap"*, *"curah hujan dua meter setahun"*), ganti sebab-akibat langsung yang mudah dibayangkan; (3) Tindakan alat seadanya wajib spesifik & kebayang bentuknya (*"lipat jadi corong"*, *"atap miring daun palem atau daun pisang hutan yang lebar"*) | **21–22** (dimasukkan ke `pendek.md` atas permintaan pemilik) | Belum tayang (tahap penyusunan naskah) |

## Setelah video tayang

Minta pemilik mengirim angka ini dari YouTube Studio, lalu isi kolom terakhir:

1. Tayangan setelah 24 jam dan 7 hari
2. Persen yang menonton dibanding yang menggeser
3. Rata-rata lama ditonton
4. Detik saat penonton paling banyak pergi, lalu cocokkan dengan kalimat di detik itu

Satu video belum cukup untuk mengubah aturan. Ubah kalau pola yang sama terlihat di sedikitnya tiga video, atau kalau pemilik memintanya.

## Selera gambar pemilik

- 26 Desember 2026: tangan tokoh dibuat bulat polos tanpa jari, karena jari sulit dibuat rapi dan terlihat aneh.
- 26 Desember 2026: suara pemilik dinaikkan sedikit volumenya sebelum dipakai.
- 26 Desember 2026: kuota Claude pemilik terbatas. Kumpulkan perbaikan, uji dengan gambar kecil, dan biarkan render panjang berjalan sendiri lewat satu skrip.
- 26 Desember 2026: kaki harus terlihat jelas dan beralas kaki. Sandal jepit dan sepatu dipakai dua-duanya; aturannya di `karakter/pemancing.md`.
- 26 Desember 2026: kalau naskah menyebut sifat hewan, perlihatkan sifat itu sedang terjadi. Di kata "ikan gabus" dan "pemburu", gabusnya harus terlihat menyambar ikan kecil, bukan hanya berenang.
- 27 Desember 2026: menyukai gaya **Hybrid 2D-in-3D** ([gaya/hybrid-2d-3d.md](../gaya/hybrid-2d-3d.md)) dan tokoh **laki muda** ([karakter/laki-muda.md](../karakter/laki-muda.md)) sebagai **opsi tergantung naskah** (tidak wajib untuk semua video). Syarat tetap: tinggi antar tokoh dewasa seragam, gerakan tangan & kepala wajib *smooth* (pisahkan sprite per sendi ber-pivot di bahu/leher, jangan tukar PNG badan utuh), objek 3D mengacu foto referensi nyata, dan bagian bergerak benda dipisah pivot-nya supaya sesuai fisika nyata.
- 27 Desember 2026 (evaluasi Bagian 1 v1 & studi 5 Shorts referensi): wajib punya **3 sudut karakter** (*depan, samping, belakang* agar tidak lari menjauh sambil hadap depan), **pakaian bermotif & berlapis** (flanel kotak-kotak terbuka atas kaus putih + gesper emas, batik, tunik hijab, surjan), **skala massal nyata** lewat *crane zoom-out* + *instancing* saat naskah menyebut banyak/ribuan/jutaan/triliunan, dan **latar belakang hidup 5-lapis** agar tidak pernah kosong. Rincian di [kamera/sinematografi.md](../kamera/sinematografi.md).
- 28 Desember 2026: hasil penuh `habiskan-23-triliun-full-v2-1080p30.mp4` (`177 dtk`, `28` adegan, `-14,8 LUFS`) resmi menjadi patokan produksi penuh gaya **Hybrid 2D-in-3D** di samping demo 3 detik `uji-hybrid-3dtk-v3-1080p30.mp4`. Pelajaran teknis (rotasi siku, `prop.hide_render` setelah `atur()`, `N / FPS` eksak, batas lebar label `.lbl.besar` `48 px`, dan revisi cepat lewat `rakit.mjs`) sudah dirangkum ke [gaya/hybrid-2d-3d.md](../gaya/hybrid-2d-3d.md) dan [resep-kualitas.md](../resep-kualitas.md).
- 28 Desember 2026 (persiapan `survival-amazon-24jam`): (1) **wajib cari 2–4 foto referensi Google Images** untuk setiap objek/hewan/tanaman khas (mis. semut peluru, kapsul waktu, daun pisang hutan, kapibara, laba-laba pengembara) dan pilih foto yang paling pas sebelum membuat animasi agar tidak salah bentuk; (2) untuk menggambarkan wilayah super luas seperti **hutan Amazon**, gunakan shot **aerial top-down dengan animasi garis ukur skala** (*motion scale measure*: garis ukur laser, panah batas, angka luas bersumber, dan titik lokasi tokoh) agar luasnya langsung terasa.
- 28 Desember 2026 (evaluasi kualitas 3D & riset 7 Instagram Reels + 3 Shorts `@sketsa3d` / `@Morphexel`): pemilik menilai kualitas proyek baru turun karena gedung berupa kotak polos, daun bergaris kartun hitam, serta `kasar_var`/AO/DOF/atmosfer belum aktif konsisten. Lahirlah dokumen wajib [gaya/resep-realisme-3d.md](../gaya/resep-realisme-3d.md) (12 teknik master realisme 3D API Blender 5.2 EEVEE: *roughness/puddle maps*, dual AO, langit `MULTIPLE_SCATTERING`, `LightProbe PLANE`, *translucent backlit foliage* tanpa garis hitam, *slope moss splatting*, `VolumeScatter` + Mist Pass, DOF 3-bidang, gedung modern berjendela/lis/atap, `AgX - Punchy` + `ColorBalance`, dan partikel debu cahaya).

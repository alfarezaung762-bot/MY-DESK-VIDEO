# Naskah final

Kumpulan naskah yang sudah disetujui pemilik, disimpan **utuh tanpa dipotong**, lengkap dengan suara dan datanya. Skill berisi aturan menulis; folder ini berisi contoh nyatanya. Dari sini pola yang berhasil bisa dilihat.

## Isi tiap subfolder

Nama folder: `<nomor urut>-<id video>`, misalnya `001-mancing-tiga-tempat`.

| Berkas | Isi |
|---|---|
| `naskah.md` | Naskah final kata demi kata di dalam blok `text` |
| `suara-asli.mp3` | Suara dari pemilik, tidak diubah |
| `suara-final.mp3` | Suara yang dipakai di video, volumenya sudah disesuaikan |
| `waktu-kata.json` | Detik mulai dan selesai tiap kata |
| `data.json` | Pola naskah, koreksi pemilik, dan hasil setelah tayang. Isinya tampil di [halaman belajar](../.agents/skills/buat-video/belajar/README.md) tiap video |

Berkas `.mp3` hanya ada di komputer pemilik, tidak masuk Git.

## Sebelum menulis naskah baru

1. Baca `data.json` semua video, lalu baca utuh `naskah.md` yang hasilnya paling baik. Kalau `hasil` masih kosong, baca yang terbaru.
2. Perhatikan kalimat pembuka, urutan bagian, jumlah kata per detik, dan `koreksiPemilik`. Jangan ulangi kesalahan yang sudah dikoreksi.
3. Tiru polanya, bukan kalimatnya. Naskah baru harus punya isi sendiri.
4. Satu video belum bisa disebut pola. Ubah aturan skill hanya kalau hal yang sama terlihat di sedikitnya tiga video, atau kalau pemilik memintanya.

## Menambah video baru

Lakukan setelah pemilik berkata naskah dan suaranya sudah final.

1. Buat subfolder dengan nomor berikutnya.
2. Tempel naskah pemilik apa adanya ke `naskah.md`, di dalam blok `text`. Jangan dirapikan atau diringkas.
3. Salin suaranya menjadi `suara-asli.mp3`, lalu buat `suara-final.mp3`. Caranya ada di [elevenlabs.md](../.agents/skills/buat-video/suara/elevenlabs.md).
4. Dari akar repo, jalankan:

   ```
   uv run scripts/waktu-kata.py naskah-final/<folder>/suara-final.mp3 naskah-final/<folder>/naskah.md naskah-final/<folder>/waktu-kata.json
   node scripts/data-naskah.mjs naskah-final/<folder>
   ```

5. Isi `judul`, `tanggal`, `suara`, `video`, `pola`, dan `koreksiPemilik` di `data.json`.
6. Setelah video tayang, isi `hasil` dari YouTube Studio. Biarkan `null` kalau angkanya belum ada; jangan menebak.

## Aturan

- Naskah yang sudah tersimpan tidak diubah lagi. Versi baru berarti subfolder baru.
- Hanya naskah milik sendiri. Repo ini publik, jadi transkrip video orang lain tidak boleh disimpan di sini.

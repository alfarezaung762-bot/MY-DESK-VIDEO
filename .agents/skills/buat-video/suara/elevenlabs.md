# Suara ElevenLabs

Pemilik yang membuat suaranya. Tugas agen: menyiapkan teks, lalu memeriksa berkasnya.

## Setelan yang sudah dipakai

Suara **Veda Sky**, Stability 0.50, Similarity 0.75, Speed 1.0, keluaran MP3.

| Video lama | Kata | Durasi | Kata per detik |
|---|---|---|---|
| Promo TrueHabit (7 jeda) | 120 | 60,8 detik | 1,97 |
| Tutorial TrueHabit | 216 | 96,9 detik | 2,23 |
| Tutorial izin | 270 | 126,2 detik | 2,14 |

Patokannya **2,1**. Tiap `[short pause]` memperlambat, jadi pakai paling banyak 2–3 per menit.

## Menyiapkan teks

- Kirim satu blok utuh yang bisa langsung disalin.
- Tag seperti `[happy]`, `[curious]`, dan `[short pause]` hanya untuk model v3 ke atas. Model lama akan membacanya keras-keras, jadi sediakan juga versi tanpa tag.
- Jeda lucu cukup dengan titik-titik (`...`) atau kalimat satu kata.
- Ganti kata yang bisa salah dibaca suara AI: "btw" jadi "ngomong-ngomong", "reel" jadi "ril", angka jadi huruf. Ejaan aslinya boleh muncul di layar.

## Setelah berkas diterima

1. Salin ke `projects/<kategori>/<id>/assets/voiceover.mp3`.
2. Cek durasinya: `ffprobe -v error -show_entries format=duration -of csv=p=0 <berkas>`.
3. Kalau lebih dari target, sarankan Speed 1.05 atau pangkas naskahnya. Jangan mempercepat diam-diam.
4. Waktu animasi mengikuti suara, bukan sebaliknya.

5. Sesuaikan volumenya ke sekitar -14 sampai -15 LUFS, lalu ukur lagi:

   ```
   ffmpeg -i suara-asli.mp3 -af "volume=4dB,alimiter=limit=0.87:level=disabled" -ar 48000 -b:a 192k suara-final.mp3
   ffmpeg -hide_banner -i suara-final.mp3 -af ebur128=peak=true -f null -
   ```

6. Waktu tiap kata untuk caption: `uv run scripts/waktu-kata.py <suara> <naskah.md> <keluaran.json>`. Perintah `hyperframes transcribe` tidak jalan di komputer ini.

Suara "Juan - Young, Fun, Influencer" terukur 2,6 kata per detik, jadi 60 detik muat sekitar 155 kata.

Aturan lisensinya ada di `docs/aman-monetisasi-youtube.md`: audio dari paket gratis tidak boleh dipakai untuk video berpenghasilan.

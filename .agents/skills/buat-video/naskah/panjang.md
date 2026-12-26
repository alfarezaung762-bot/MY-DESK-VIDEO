# Naskah panjang (8–14 menit)

Disarikan dari tiga video panjang Indonesia yang ramai pada Desember 2026. Sampelnya sedikit, jadi anggap sebagai titik awal.
Aturan menulis di [pendek.md](pendek.md) tetap berlaku. Berkas ini hanya memuat bedanya.

## Format

- Mendatar **16:9**. Video tegak sampai 3 menit dihitung Shorts, dan jam tontonnya dari feed Shorts tidak dihitung untuk monetisasi.
- 8 menit sekitar 1.000 kata, 10 menit sekitar 1.260 kata, pada 2,1 kata per detik.
- Durasi mengikuti isi. Jangan dipanjang-panjangkan.

## Kerangka

| Bagian | Isi |
|---|---|
| 0:00–0:20 | Adegan atau perbandingan dengan satu angka, lalu penonton diminta menebak |
| 0:20–0:50 | Jawaban setengahnya, dan janji satu hal yang baru dibuka di akhir |
| 0:50–2:00 | Dasar yang perlu dipahami, dengan satu perumpamaan |
| 2:00–6:00 | Tiga bagian yang jelas. Tiap bagian: cara kerja, kelebihan, kekurangan |
| Tengah | Satu penyegar: kuis mitos atau fakta, atau pertanyaan yang membalik dugaan |
| Menjelang akhir | Buka hal yang dijanjikan di awal |
| Penutup | Jawab semua pertanyaan, beri saran yang bisa langsung dicek di rumah, lalu tanya pengalaman penonton |

## Tambahan khusus

1. Tepati semua janji di menit pertama.
2. Sebut asal angkanya di dalam kalimat, misalnya "peneliti di Semarang mencatat".
3. Ganti tempat atau cara menjelaskan paling lama tiap 60 detik.
4. Tandai 2–3 bagian yang bisa berdiri sendiri. Bagian itu dipotong menjadi Shorts.

## Periksa

```powershell
node .agents/skills/buat-video/naskah/cek.mjs explore/umum/naskah-<id>.md --detik 600
```

# Pertanyaan sebelum membuat video

## Cara bertanya

- Tanyakan dua kali: **bagian A** sebelum menulis naskah, **bagian B** setelah suara final diterima.
- Baca permintaannya dulu. **Yang sudah disebut pemilik jangan ditanyakan lagi.**
- Kirim semuanya dalam satu pesan, bernomor, dengan pilihan `A/B/C` dan saranmu di urutan pertama, supaya pemilik cukup menjawab misalnya `"1A 2C 3B"`.
- Kalau jawabannya "terserah", pakai kolom **Bawaan** (atau saranmu) dan catat di `asumsi`.
- Untuk pilihan tampilan, tunjukkan gambar. Kalau belum ada, buat dulu satu gambar uji.

## A. Sebelum naskah

| # | Tanyakan | Gunanya | Bawaan |
|---|---|---|---|
| 1 | Topik dan satu pelajaran utamanya apa? | Satu video, satu ide yang jelas | Harus dijawab |
| 2 | Untuk siapa videonya (target penonton)? | Menentukan bahasa, contoh, dan istilah yang dipakai | Penonton umum Indonesia di YouTube Shorts |
| 3 | Tujuannya apa: uji coba, mengejar jam tonton, atau mengenalkan produk? | Menentukan format dan penutup | Uji coba |
| 4 | Durasinya berapa (pendek atau panjang)? | Pendek: 9:16, sekitar 60–90 detik dan boleh sampai 2 menit kalau isinya padat. Panjang: 16:9, 8–14 menit. Video tegak sampai 3 menit tetap dihitung Shorts | Pendek, 60–90 detik |
| 5 | Nadanya lucu, serius, atau tegang? | Menentukan kosakata dan lelucon | Lucu, tetapi mendidik |
| 6 | Yang wajib ada dan yang tidak boleh ada? | Menjaga hal penting pemilik tetap masuk dan menghindari yang dilarang | Tidak ada |
| 7 | Harga atau angka apa yang mau disebut (harus bersumber)? | Menentukan isi kejutan angka di naskah | Ada harga/angka bersumber yang mengejutkan di tiap tingkat |
| 8 | Contoh kalimat pembuka yang disukai pemilik? | Kata-kata pembuka pemilik dipertahankan | Menunggu pemilik atau disarankan agen |
| 9 | Suaranya pakai apa: Google TTS (`Puck` kasual-informatif, `Orus`, atau `Charon` — lihat [suara/google-tts.md](suara/google-tts.md)), ElevenLabs, atau Colab TTS open-source (lihat [suara/colab-tts.md](suara/colab-tts.md))? | Menentukan jumlah kata, biaya, dan konsistensi suara di sisi lokal & Gemini Web | Google TTS (`Puck` kasual-informatif, `Orus`, atau `Charon` — gratis) |

## B. Sebelum video

Ajukan setelah naskah disetujui dan suara final diterima.

| # | Tanyakan | Gunanya | Bawaan |
|---|---|---|---|
| 1 | Mesinnya Blender, three.js, atau motion 2D? | Lihat perbandingannya di [render/mesin.md](render/mesin.md) | Blender untuk adegan luar ruangan |
| 2 | Tokohnya: pemancing yang sudah ada, atau tokoh baru? | Tokoh baru harus ditunjukkan sebagai gambar dan disetujui dulu | Pemancing bercaping yang sudah disetujui |
| 3 | Pakaian dan alas kakinya, dan kapan berganti? | Alas kaki dan pakaian mengikuti cerita (sandal jepit awal, sepatu saat naik level) | Kaus oranye `#F28A1E`, celana biru `#2E4A6B`, sandal lalu sepatu saat pindah adegan |
| 4 | Tempat dan waktunya (siang atau malam)? | Tiap tempat menambah pekerjaan | Mengikuti naskah, siang cerah |
| 5 | Bagian mana yang harus paling seru, dan apa yang terjadi di gambarnya? | Menentukan puncak visual dan gerak paling detail | Puncak cerita dengan gerakan cepat dan efek lengkap |
| 6 | 30 fps atau 60 fps? (60 fps butuh waktu render sekitar dua kali lipat) | Menentukan beban render dan kelancaran gerak | 30 fps |
| 7 | Gaya gambarnya? | 3D cerah, kartun 2D, atau orang lidi | 3D cerah |
| 8 | Captionnya seperti apa? | Harus terbaca di HP | 1–3 kata, Fredoka 58 px, sepertiga bawah, tanpa kotak |
| 9 | Efek suara apa yang diinginkan (dan musik jika ada)? | Lisensinya harus jelas | Efek suara buatan sendiri lewat `efek.py`, tanpa musik berhak cipta |
| 10 | Tulisan sampulnya? | Menentukan orang berhenti atau menggeser | 2–3 kata dari kejutan di naskah |

## Setelah dijawab

- Tulis ulang jawabannya dalam 3–5 baris supaya pemilik bisa mengoreksi.
- Jawaban bagian A harus masuk ke naskah, jawaban bagian B harus terlihat di gambar.
- Sebelum menyerahkan naskah dan gambar uji, cocokkan satu per satu dengan `brief.json`. Sebutkan kalau ada yang belum terpenuhi.

## C. Simpan jawabannya

Tulis ke `projects/<kategori>/<id>/brief.json`. Agen lain cukup membaca berkas ini, tanpa bertanya ulang.

```json
{
  "id": "mancing-tiga-tempat",
  "ide": "Beda tempat mancing, beda ikan dan umpannya",
  "tujuan": "uji-coba",
  "format": { "rasio": "9:16", "detik": 60 },
  "nada": "lucu",
  "wajib": ["sungai", "rawa", "pinggir pantai", "pancingan bambu", "pelet"],
  "dilarang": [],
  "suara": { "sumber": "ElevenLabs", "nama": "Veda Sky", "kataPerDetik": 2.1, "berkas": null },
  "mesin": null,
  "tokoh": [{ "nama": null, "ciri": null, "peran": "utama" }],
  "tempat": ["sungai", "rawa", "pantai"],
  "waktu": "siang cerah",
  "gaya": "3D cerah",
  "caption": "1-3 kata, sepertiga bawah",
  "musik": null,
  "teksDepan": "DAPAT SANDAL?!",
  "asumsi": ["Contoh isian; nilai null berarti belum dijawab pemilik"]
}
```

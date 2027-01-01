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
| 9 | Suaranya pakai apa: Google TTS (`Puck` kasual-informatif, `Orus`, atau `Charon` — lihat [suara/google-tts.md](suara/google-tts.md)), ElevenLabs, atau Colab TTS open-source (lihat [suara/colab-tts.md](suara/colab-tts.md))? | Menentukan jumlah kata, biaya, dan konsistensi suara di sisi lokal & Gemini Web | Google TTS `Orus` dengan resep yang sudah disetujui pemilik ([bagian 6](suara/google-tts.md)) — gratis |
| 10 | Gaya naskahnya? (lihat [naskah/katalog-naskah.md](naskah/katalog-naskah.md)) | `A` (**Gaya 1 — bawaan**): Simulasi / Tantangan "Kamu..." ([pendek.md](naskah/pendek.md)). `B` (**Gaya 2**): Simulasi Linimasa "Apa Jadinya Jika..." ([linimasa.md](naskah/linimasa.md)). `C`: Lainnya / tambah gaya baru ke `katalog-naskah.md` | `A` (Gaya 1) untuk *survival*/tantangan bertingkat; `B` (Gaya 2) untuk skenario *"what-if"* berurutan waktu |

## B. Sebelum video

Ajukan setelah naskah disetujui dan suara final diterima.

| # | Tanyakan | Gunanya | Bawaan |
|---|---|---|---|
| 1 | Mesinnya Blender, three.js, atau motion 2D? | Lihat perbandingannya di [render/mesin.md](render/mesin.md) | Blender untuk adegan luar ruangan |
| 1b | Dirender di mana: **PC**, **Colab**, atau **dibagi dua**? (khusus Blender, [render/colab.md](render/colab.md)) | Gambarnya sama persis, yang berbeda hanya waktu dan jatah. PC: gratis, tetapi komputernya sibuk berjam-jam. Colab: PC bebas, memakai sekitar 4 unit per menit video dari jatah 200 unit per bulan. Dibagi dua: paling cepat | PC kalau menganggur; Colab kalau PC sedang merender yang lain |
| 2 | Tokohnya: pemancing yang sudah ada, atau tokoh baru? | Tokoh baru harus ditunjukkan sebagai gambar dan disetujui dulu | Remaja 3D Real Setup 1 berwajah stikman yang sudah disetujui ([pemeran-setup-1.md](karakter/pemeran-setup-1.md)) |
| 3 | Pakaian dan alas kakinya, dan kapan berganti? | Alas kaki dan pakaian mengikuti cerita (sandal jepit awal, sepatu saat naik level) | Setup 1: `hoodie`, `jaket`, `kaus`, atau `piyama` mengikuti cerita. Gaya 1: kaus oranye `#F28A1E`, celana biru `#2E4A6B`, sandal lalu sepatu |
| 4 | Tempat dan waktunya (siang atau malam)? | Tiap tempat menambah pekerjaan | Mengikuti naskah, siang cerah |
| 5 | Bagian mana yang harus paling seru, dan apa yang terjadi di gambarnya? | Menentukan puncak visual dan gerak paling detail | Puncak cerita dengan gerakan cepat dan efek lengkap |
| 6 | 30 fps atau 60 fps? + Mode performa komputer/VGA apa? (kualitas visual **selalu 100%**, hanya mengatur jeda pendinginan & beban kerja) | `A` (saran — **Standar ~80% performa**): aman untuk render panjang, suhu lebih adem (`--mode=standar`). `B` (**Irit ~50% performa**): paling adem sambil kerja lain (`--mode=irit` / `--santai`). `C` (**Performa Penuh 100%**): paling cepat tanpa jeda (`--mode=penuh`) | 30 fps, Mode Standar (~80% performa, kualitas visual 100%) |
| 7 | Gaya visualnya? (lihat [gaya/katalog-gaya.md](gaya/katalog-gaya.md)) | `A` (**3D Real Setup 1 — saran**): Tokoh Bulat Bergaris Tebal di Dunia Realistis ([garis-tebal-3d.md](gaya/garis-tebal-3d.md)). `D` (**Gaya 1**): 3D Cerah Kartun Penuh (patokan `mancing-tiga-tempat`). `B` (**3D Real Setup 2**, gaya video mesin waktu): Hybrid 2D-in-3D Realisme PBR (patokan `habiskan-23-triliun` & `survival-amazon-24jam`). `C`: Lainnya / tambah gaya baru ke `katalog-gaya.md` | `A` (3D Real Setup 1), kecuali pemilik meminta gaya lama |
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
  "gayaNaskah": "Gaya 1 - Simulasi Kamu",
  "caption": "1-3 kata, sepertiga bawah",
  "musik": null,
  "teksDepan": "DAPAT SANDAL?!",
  "asumsi": ["Contoh isian; nilai null berarti belum dijawab pemilik"]
}
```

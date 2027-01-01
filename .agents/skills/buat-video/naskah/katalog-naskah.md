# Katalog Gaya Naskah (Modular & Terus Bertambah)

Daftar resmi pilihan **gaya naskah** untuk pertanyaan Bagian A `#10` ([pertanyaan.md](../pertanyaan.md)). Agen mana pun (Claude Code, Antigravity, Codex, OpenCode, Gemini Web) dapat langsung memilih gaya berdasarkan ide pemilik, **atau menambahkan Gaya Naskah baru** tanpa mengubah gaya yang sudah ada.

> **Prinsip utama:** Semua aturan dasar menulis dan 22 aturan selera pemilik di [pendek.md](pendek.md) tetap berlaku di setiap gaya. Berkas masing-masing gaya hanya memuat perbedaan kerangka, ritme, dan penanda visualnya.

## Gerbang wajib sebelum menulis naskah (Riset Referensi > 1 Jt Views)

Setiap kali pemilik meminta naskah baru:

1. **Cari minimal 2–3 video nyata dengan views di atas 1 juta (`> 1 Jt`)** yang memakai **gaya naskah yang dipilih** (lewat pencarian web atau browser jika perlu).
2. **Amati polanya saja:** kalimat pembuka (*hook* 3–5 detik), cara eskalasi/transisi antar babak, ritme durasi, dan bentuk penutup/CTA.
3. **Catat ringkasan pola** (kanal/topik, kisaran views, dan pola struktur) di bagian atas berkas `explore/umum/naskah-<id>.md` **sebelum** blok naskah suara.
4. **Dilarang menyalin kalimat atau menyimpan transkrip orang lain** karena repo ini publik — tiru alurnya, bukan kata-katanya.

| # | Nama Gaya | Pola Cerita | Patokan Naskah | Cocok untuk | Panduan Utama |
|---|---|---|---|---|---|
| **Gaya Naskah 1** | **Simulasi / Tantangan "Kamu..."** (*bawaan*) | Penonton jadi pelaku utama ("kamu"), dilempar ke tantangan di 6 detik pertama, melewati 3–5 rintangan sebab-akibat dengan solusi konkret, puncak ekstrem/kontras, lalu pertanyaan komentar | `naskah-final/001-mancing-tiga-tempat/`, `naskah-final/002-habiskan-23-triliun/`, `naskah-final/003-survival-amazon-24jam/` | *Survival*, tantangan uang, eksperimen/petualangan bertingkat, video pendek 60–160 detik maupun panjang 16:9 | [pendek.md](pendek.md), [panjang.md](panjang.md) |
| **Gaya Naskah 2** | **Simulasi Linimasa "Apa Jadinya Jika..."** (*Timeline Escalation*) | Satu premis fiktif/ekstrem lalu melompat bertahap di garis waktu (Menit/Jam 1 → Hari 1–3 → Minggu 1–2 → Bulan 1–6 → Tahun 1), dengan dampak sebab-akibat berantai dari keseharian "kamu" hingga skala dunia | *(belum ada arsip final — siap dipakai untuk proyek baru)* | Skenario *"apa jadinya jika..."*, simulasi krisis/alam/teknologi, eskalasi jangka panjang yang kaya perubahan visual | [linimasa.md](linimasa.md) |

---

## Ringkasan Perbedaan Gaya 1 vs Gaya 2

- **Gaya Naskah 1 (Simulasi / Tantangan "Kamu..."):** berpusat pada **pilihan dan aksi tokoh** di tiap rintangan — berhasil sebentar, muncul masalah dari pilihan sebelumnya, lalu jalan keluar praktis (*"ambil daun lebar, lipat jadi corong"*).
- **Gaya Naskah 2 (Simulasi Linimasa "Apa Jadinya Jika..."):** berpusat pada **eskalasi waktu dari satu premis tunggal** — setiap lompatan waktu menunjukkan akibat berantai yang makin besar di sekitar "kamu" sekaligus skala kota/dunia, ditutup *callback* ke detail awal.

---

## Cara Menambah Gaya Naskah Baru (Gaya 3, Gaya 4, ...)

Setiap kali pemilik menyetujui gaya naskah baru, agen cukup melakukan 3 langkah kecil agar rapi dan bisa dipakai semua agen:

1. Buat 1 file panduan khusus di folder ini: `.agents/skills/buat-video/naskah/<nama-gaya>.md` (isi: target durasi, kerangka waktu/bagian, aturan khusus, tips unggahan, dan perintah pemeriksa `cek.mjs`).
2. Tambahkan 1 baris baru di tabel atas (**Gaya Naskah 3**, **Gaya Naskah 4**, dst.) beserta contoh subfolder `naskah-final/` bila sudah ada.
3. Tambahkan 1 opsi huruf berikutnya di **Bagian A `#10`** pada [pertanyaan.md](../pertanyaan.md).

Jangan menimpa atau menghapus gaya lama — biarkan katalog ini terus bertambah seiring jumlah format yang terbukti berhasil.

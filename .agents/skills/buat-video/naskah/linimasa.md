# Gaya Naskah 2 — Simulasi Linimasa "Apa Jadinya Jika..." (*Timeline Escalation*)

Gaya ini cocok untuk skenario *"what-if"* yang memperlihatkan dampak berantai dari satu perubahan tunggal seiring berjalannya waktu (dari menit pertama sampai satu tahun atau lebih).

Aturan dasar menulis dan 22 aturan selera pemilik di [pendek.md](pendek.md) **tetap berlaku**. Berkas ini hanya memuat kerangka, aturan khusus, dan catatan unggahan untuk gaya linimasa.

> **Wajib sebelum menulis:** lakukan gerbang riset minimal **2–3 video nyata `> 1 Jt views`** bergaya linimasa/*"what-if"* dan catat ringkasan polanya di bagian atas berkas naskah (lihat [katalog-naskah.md](katalog-naskah.md)).

## Target durasi

- Rentang: **60–110 detik** (ideal **75–98 detik** untuk TikTok/Reels/Shorts agar ritme tetap kencang dan tingkat selesai menonton tinggi).
- Boleh memanjang sampai **160 detik** hanya bila setiap lompatan waktu membawa dampak baru yang padat dan terlihat jelas di gambar.
- Di atas 60 detik, jangan memakai musik berhak cipta.

## Kerangka 6 bagian

| Detik (patokan ~90 dtk) | Tahap | Isi |
|---|---|---|
| 0–5 | **Premis** | Langsung lempar skenario *"apa jadinya jika..."* dan satu detail kecil di sekitar "kamu" yang akan muncul lagi di akhir |
| 5–16 | **Menit / Jam Pertama** | Dampak langsung di ruangan/keseharian "kamu" (benda sehari-hari yang langsung berubah atau berhenti bekerja) |
| 16–32 | **Hari 1–3** | Infrastruktur harian mulai terganggu/kolaps (air, sinyal, makanan dingin, lalu lintas) — lahir langsung dari efek jam pertama |
| 32–52 | **Minggu 1–2** | Adaptasi manusia dan efek sistemik skala kota/lingkungan (kebiasaan baru, persediaan menipis, alat seadanya) |
| 52–74 | **Bulan 1–6** | Perubahan lanskap, alam, atau ekosistem dalam skala luas (tampilkan kontras udara/kota/hutan) |
| 74–90 | **Tahun 1 / Akhir Periode** | Puncak paling ekstrem, munculkan kembali detail awal (*callback* makro → mikro), lalu tutup dengan 1 pertanyaan pengalaman/pilihan ke kolom komentar |

## 6 aturan wajib gaya linimasa

1. **Penanda waktu (*timestamp stamp*) jelas di narasi dan layar.** Sebut waktu secara tegas (*"Jam pertama"*, *"Hari ketiga"*, *"Bulan keenam"*, *"Tahun pertama"*). Di video, tampilkan label waktu di bawah *safe-zone* header TikTok/IG agar tidak tertutup bilah pencarian.
   - *Varian **Alur Mengalir Tanpa Stempel Waktu Kaku** (pilihan favorit pemilik pada `004-hentikan-waktu` & `indonesia-hujan-salju`):* tetap mengikuti urutan eskalasi sebab-akibat berantai dari awal seru → masalah fisika/infrastruktur → klimaks, **tanpa** label *"Menit pertama / Hari pertama"*, memakai **nada bingung (*Discovery POV*)** dan ditutup **kejadian lucu atau *happy ending* hangat**.
2. **Sebab-akibat berantai.** Dampak di tiap tahap harus lahir dari tahap sebelumnya, bukan daftar fakta acak yang ditempelkan. Kalau tahap A mematikan sesuatu, tahap B menjelaskan apa yang rusak gara-gara hal itu.
3. **Selang-seling skala dunia (makro) dan keseharian "kamu" (mikro).** Setelah memperlihatkan satu kota atau ekosistem berubah, segera kembali ke reaksi atau benda kecil di tangan "kamu" supaya penonton tetap merasa terlibat.
4. **Tiap lompatan waktu punya perubahan visual, cahaya, dan SFX transisi.** Ubah pencahayaan, kepadatan properti, atau kondisi alam di setiap babak baru (sinkron dengan [sinematografi.md](../kamera/sinematografi.md), [koreografi-susun.md](../gaya/koreografi-susun.md), dan efek *tick/whoosh/ambience* di [desain-sfx.md](../suara/desain-sfx.md)).
5. **Premis boleh fiktif, dampak wajib bersumber.** Skenario *"what-if"* boleh imajinatif, tetapi akibat fisika, biologi, dan infrastrukturnya tetap diperiksa sumbernya di bagian pemeriksaan kebenaran. Pakai kata *"bisa"*, *"mungkin"*, atau *"diperkirakan"* untuk skenario yang tidak pasti, dan jangan menyinggung instansi atau daerah sensitif secara negatif.
6. **Catatan unggahan TikTok / Shorts.**
   - Pakai **maksimal 5 hashtag** yang relevan (hindari tag sampah seperti `#viral`, `#virall`, `#xyzbca`, dan jangan pakai `#shorts` di TikTok):
     - Tanpa `#fyp`: `#animasi #3danimation #fiksi #<topik1> #<topik2>`
     - Dengan `#fyp`: `#fyp #3danimation #fiksi #<topik1> #<topik2>`
   - Tulis caption 1–2 kalimat alami dengan kata kunci pencarian (SEO) + pertanyaan pancingan komentar di akhir.
   - Bila ada unsur fiktif ekstrem, sisipkan keterangan singkat *"simulasi fiktif"* di deskripsi/caption agar jelas bagi penonton.

## Periksa

Pakai pemeriksa yang sama dengan naskah pendek, dengan target sekitar 90 detik:

```powershell
node .agents/skills/buat-video/naskah/cek.mjs explore/umum/naskah-<id>.md --detik 90 --maks 120
```

Pastikan juga secara manual:
- Apakah setiap lompatan waktu benar-benar terasa akibatnya dari tahap sebelumnya?
- Apakah detail kecil yang ditanam di 5 detik pertama muncul lagi di bagian akhir?
- Apakah setiap angka dan dampak teknis sudah dicek sumbernya dan ditulis dengan huruf di blok `text`?

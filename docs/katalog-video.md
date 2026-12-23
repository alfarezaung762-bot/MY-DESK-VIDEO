# Katalog: apa saja yang bisa dibuat

Diperbarui 23 Desember 2026. Tanyakan ke agen dengan menyebut **nama** di tabel, misalnya:

> "Buat video konten 30 detik gaya `vox-explainer` tentang kenapa kita sulit berhenti scroll."

Tanda: ✅ sudah pernah dibuat di repo ini · 🧪 skill terpasang, **belum diuji** di sini · ➕ butuh tambahan.

## ✅ Terbukti (ada proyek contohnya)

| Jenis video | Contoh proyek (`projects/…`) |
|---|---|
| Promo aplikasi: adegan 3D berkarakter + tampilan aplikasi asli | `promo/truehabit-promo` |
| Tutorial fitur aplikasi dengan studio 3D | `tutorial/truehabit-tutorial` |
| Panduan langkah demi langkah dari screenshot (zoom + sorotan) | `tutorial/truehabit-instal-penguji` |
| Edukasi motion 2D | `konten/tol-motion` |
| Edukasi gaya clay | `konten/tol-clay` |
| Edukasi 3D WebGL (kendaraan, jalan, kamera) | `konten/tol-webgl` |

## Alat sendiri di `kit/` (dipakai proyek baru)

Kamar tidur dengan waktu yang berjalan (siang → senja, jam dinding), karakter duduk dengan ekspresi
(senyum, fokus, kaget, cemberut, kedip), tangan memegang HP dengan jempol menggeser feed, tangan ke dahi,
judul, caption, ketukan, konfeti, progress bar.

Cocok untuk cerita kebiasaan: bangun kesiangan, lupa tugas, begadang main HP, mulai fokus.

```powershell
node kit/studio.mjs new konten tips-fokus "Tips fokus 30 detik"
```

## 🧪 Animasi gaya tertentu (skill terpasang)

| Nama skill | Hasil |
|---|---|
| `zach-d-films` | Explainer "bagaimana jika" 3D kartun, 9:16, gerak lambat saat momen penting |
| `vox-explainer` / `vox` | Dokumenter pendek gaya kolase kertas (30–60 dtk) / satu shot |
| `kurzgesagt` | Explainer vektor datar bertema luar angkasa |
| `stick-figure` | Explainer orang lidi, 9:16, 30–45 dtk (suara opsional ElevenLabs) |
| `roblox`, `minecraft`, `low-poly`, `ps2`, `sims` | Adegan bergaya game (jangan pakai nama, logo, atau karakter game aslinya) |
| `dan-koe`, `minimalistic-graphics` | Garis hitam putih minimalis |
| `graph`, `animated-chart` | Grafik bergerak untuk angka atau perbandingan |
| `map-route` | Peta 3D dengan rute |
| `breakdown` | HP "dibongkar" per lapisan (exploded view) |
| `title-sequence-3d` | Pembuka judul sinematik 8–15 dtk |
| `milestone-reveal` | Klip perayaan pencapaian 12 dtk |
| `anthropic` | Animasi tenang bergaya film |

## 🧪 Promosi produk

| Nama skill | Hasil |
|---|---|
| `launch-video` | Video peluncuran 30–45 dtk |
| `apple-launch-film` | Gaya film peluncuran Apple |
| `motion-effects` | 16 efek motion premium dengan warna merek sendiri |
| `newsletter-promo`, `loop-cover` | Klip promo 12–20 dtk / GIF sampul berulang |
| `slideshow` | Slide animasi untuk presentasi |
| `remotion-best-practices` | Video berbasis React dengan mesin Remotion |

## 🧪 Mengolah bahan yang sudah ada

| Kebutuhan | Alat |
|---|---|
| Caption otomatis per kata dari narasi (termasuk Indonesia) | `hyperframes transcribe` |
| Video horizontal/kotak → Reels/Shorts | `reel-export` |
| Meniru struktur video referensi menjadi proyek yang bisa diedit | `reverse-any-video` |
| Caption dan efek pada video orang berbicara | `hyperframes auto` |
| Hapus latar belakang | `hyperframes remove-background` |
| Cari musik / efek suara (cek lisensi tiap aset) | `media-use` |
| Bawa desain Figma ke video | `figma` |

## 452 blok siap pasang (registry HyperFrames)

213 blok dan 239 komponen: transisi, tipografi, caption, overlay, latar, shader, kamera, mock UI.

```powershell
runtimes\hyperframes\node_modules\.bin\hyperframes catalog caption
```

Pasang ke proyek dengan `hyperframes add <nama>` dari dalam folder proyek.

## ➕ Butuh tambahan

| Kebutuhan | Keadaan |
|---|---|
| Narasi suara Indonesia | Dipakai: ElevenLabs. Untuk monetisasi pastikan paketnya mengizinkan komersial. |
| TTS gratis lokal | `hyperframes tts` tidak punya suara Indonesia. Suara Piper `id_ID` dilaporkan **non-komersial**, jangan dipakai untuk video berpenghasilan sebelum lisensinya dicek. |
| Karakter 3D lebih realistis (bertulang, jari lengkap) | [Quaternius](https://quaternius.com/packs/universalbasecharacters.html) dan pustaka animasinya, lisensi CC0. **Belum dipasang**; perlu pekerjaan integrasi. |
| Video buatan AI generatif (footage) | Belum ada di framework ini. |

## Catatan untuk monetisasi

YouTube menolak konten massal, berulang, atau bertemplat. Pakai ulang **alatnya** (kit, skill, blok),
tetapi setiap video perlu ide, naskah, dan akhir yang berbeda.

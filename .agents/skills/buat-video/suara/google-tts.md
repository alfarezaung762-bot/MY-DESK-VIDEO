# Suara Google TTS (Puck, Orus, Charon)

Daftar suara standar pilihan pemilik sebagai pengganti gratis ElevenLabs. Panduan ini ditulis supaya **agen lokal (PC/Antigravity) dan Gemini Web (`Chat` / `Task`) memakai standar suara yang sama** saat memproduksi video secara paralel.

## 1. Daftar suara standar pilihan pemilik

| Suara | Karakter | Tempo perkiraan | Cocok untuk | Contoh lokal *(tidak masuk Git)* |
|---|---|---|---|---|
| **`Puck` (`id-ID`, kasual-informatif)** — **utama** | Muda, lincah, ceria, natural, sedikit jenaka | `~2,1–2,5 kata/dtk` | Hook & Shorts edukasi/cerita cepat | `explore/umum/audisi-suara/01_aistudio_Puck.mp3` |
| **`Orus`** | Ekspresif, kasual (`"dapet"`), ramah dengan kekehan ringan | `~1,9–2,3 kata/dtk` | Cerita ringan, santai, atau komedi tipis | `explore/umum/audisi-suara/07_aistudio_Orus.mp3` |
| **`Charon`** | Tegas, hangat, agak berat tapi tetap lincah & jenaka | `~2,0–2,3 kata/dtk` | Fakta, edukasi, atau penjelasan santai | `explore/umum/audisi-suara/09_aistudio_Charon.mp3` |

> **Acuan pilihan pemilik untuk suara utama:**
> `TTS Google (Puck, id-ID — bergaya kasual-informatif seperti contoh audionya)`

Contoh berkas MP3 di folder `explore/` sengaja tidak masuk Git (repo publik). Agen di Gemini Web tidak perlu membuka berkas contoh lokal tersebut — cukup pakai nama voice dan arahan gaya di bawah ini.

## 2. Alur kerja untuk dua sisi (PC lokal & Gemini Web)

### A. Sisi PC Lokal (Antigravity / agen lokal)

1. Siapkan naskah final yang bersih untuk TTS:
   - Ganti singkatan/kata yang rawan salah baca (`btw` → `ngomong-ngomong`, `reel` → `ril`, angka → huruf). Ejaan asli tetap boleh muncul di caption layar.
   - Siapkan blok `Style instructions` sesuai kebutuhan adegan.
2. Buat audionya gratis di **Google AI Studio Speech Generation** (`https://aistudio.google.com/generate-speech`):
   1. Pilih model **`Gemini 3.8 Flash TTS`** (atau model Flash TTS terbaru yang aktif) dan mode **`Single-speaker audio`**.
   2. Pilih voice **`Puck`**, **`Orus`**, atau **`Charon`** di panel kanan.
   3. Tempel `Style instructions` (contoh siap salin di bawah).
   4. Tempel naskah final, klik **Run**, dengarkan hasilnya, lalu unduh.
   5. Untuk naskah panjang (lebih dari 1–2 menit), pecah per 4–6 kalimat agar intonasi tetap konsisten, lalu gabungkan lewat `ffmpeg`.
3. Alternatif: pemilik juga dapat membuat audio lewat **Gemini Web** (meminta gaya `TTS Google (Puck, id-ID — bergaya kasual-informatif seperti contoh audionya)`), lalu menaruh berkasnya di PC lokal untuk dirapikan.

### B. Sisi Gemini Web (`Chat` / `Task` paralel)

1. Saat membuat video secara paralel di Gemini Web, **pakai standar suara pemilik ini**: bawaan **`Puck` (`id-ID`, kasual-informatif)**, atau **`Orus`** / **`Charon`** sesuai `brief.json`. Jangan memakai suara sintetis/robotik generik lain.
2. Jika sesi Gemini Web mendukung pembuatan audio TTS langsung:
   - Gunakan arahan: **`TTS Google (Puck, id-ID — bergaya kasual-informatif seperti contoh audionya)`** (ganti ke `Orus` atau `Charon` bila diminta).
   - Pola teruji (27 Des 2026): buat kalimat TTS terpisah **per beat** (mis. `b1` s.d. `b9`), letakkan tepat pada timestamp pergantian adegan, campur dengan SFX hingga loudness sekitar **`-14,2 LUFS`** dan true peak **`-1,4 dBFS`** (AAC `48 kHz` stereo), lalu remux ke video jadi dengan `ffmpeg -c:v copy` tanpa render ulang video.
3. Jika VM `Task` sedang terisolasi tanpa akses internet/TTS langsung:
   - Minta pemilik mengunggah `voiceover.mp3` (yang dibuat lewat chat Gemini Web atau Google AI Studio), **atau** render video + SFX sintetis sementara dulu lalu lakukan remux dengan `voiceover.mp3` final di PC lokal (`ffmpeg -c:v copy`, lihat [../render/mesin.md](../render/mesin.md)).

## 3. Contoh `Style instructions` siap salin

**Kasual-informatif (bawaan Shorts — `Puck`):**
```text
Read in natural, fluent Indonesian (id-ID) with a casual, informative young-creator style suitable for YouTube Shorts. Friendly, crisp, lively pace, clear articulation, subtle curiosity and warmth, natural conversational phrasing without foreign accent or overly dramatic announcer voice.
```

**Lebih tenang / edukasi rapi (`Orus` atau `Charon`):**
```text
Read in natural, fluent Indonesian (id-ID) with a warm, clear, relaxed storytelling style. Steady conversational pace, crisp pronunciation, engaging and easy to follow without sounding robotic or rushed.
```

## 4. Standar pasca-unduh (wajib di sisi lokal maupun web)

1. Normalisasi ke `-14` sampai `-15 LUFS`, `48 kHz`, mono, `192 kbps` MP3:

   ```powershell
   ffmpeg -i suara-mentah.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 1 -b:a 192k projects/<kategori>/<id>/assets/voiceover.mp3
   ```

2. Arsipkan salinan final ke `naskah-final/<nomor>-<id>/suara-final.mp3`.
3. Cek durasi (`ffprobe`) dan loudness (`ebur128`), lalu buat waktu kata dengan `uv run scripts/waktu-kata.py` (langkah lengkapnya ada di [elevenlabs.md](elevenlabs.md#setelah-berkas-diterima)).

## 5. Catatan privasi, biaya, dan monetisasi

- Playground Google AI Studio gratis dipakai langsung, tetapi pada tier gratis input/output dapat ditinjau atau dipakai Google untuk peningkatan layanan. Untuk privasi penuh, akses API, `Voice Design`, atau `Remix`, diperlukan *Paid Tier billing*.
- Ikuti aturan pengungkapan konten sintetis YouTube di `docs/aman-monetisasi-youtube.md`.
- Alternatif suara *open-source* `Apache-2.0` (jika ingin benar-benar *self-hosted*/clone suara sendiri) ada di [colab-tts.md](colab-tts.md).

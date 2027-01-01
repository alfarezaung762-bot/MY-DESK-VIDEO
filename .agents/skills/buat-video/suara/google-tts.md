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
      - *Catatan praktis (`004-hentikan-waktu`, 30 Des 2026):* bila gabungan beberapa bagian `Puck` sedikit melewati batas 3 menit (`180 dtk`, misalnya `184,65 dtk` karena jeda ekspresi), simpan gabungan asli 1,0× sebagai `suara-asli.mp3`, lalu percepat halus dengan `atempo=1.06` pada `suara-final.mp3` (menjadi `~174 dtk` / di bawah 3 menit).
      - *Musik latar (BGM) gratis di web UI:* Google AI Studio juga menyediakan pembuat musik instrumental gratis lewat **`Music / Lyria 4`** (`https://aistudio.google.com/generate-speech` → menu **Music**, atau `new_music?model=lyria-4`) lengkap dengan tombol Download (`mp3`, `48 kHz`, stereo, `192 kbps`). Gunakan prompt instrumental (*"no vocals, no lyrics"*). **Penting:** sesuai `docs/aman-monetisasi-youtube.md`, musik buatan AI wajib menyalakan setelan **"AI use"** di YouTube Studio, dan periksa ketentuan lisensi tier gratis sebelum monetisasi.
3. Alternatif: pemilik juga dapat membuat audio lewat **Gemini Web** (meminta gaya `TTS Google (Puck, id-ID — bergaya kasual-informatif seperti contoh audionya)`), lalu menaruh berkasnya di PC lokal untuk dirapikan.

### B. Sisi Gemini Web (`Chat` / `Task` paralel)

1. Saat membuat video secara paralel di Gemini Web, **pakai standar suara pemilik ini**: bawaan **`Puck` (`id-ID`, kasual-informatif)**, atau **`Orus`** / **`Charon`** sesuai `brief.json`. Jangan memakai suara sintetis/robotik generik lain.
2. Jika sesi Gemini Web mendukung pembuatan audio TTS langsung:
   - Gunakan arahan: **`TTS Google (Puck, id-ID — bergaya kasual-informatif seperti contoh audionya)`** (ganti ke `Orus` atau `Charon` bila diminta).
   - Pola teruji (27 Des 2026): buat kalimat TTS terpisah **per beat** (mis. `b1` s.d. `b9`), letakkan tepat pada timestamp pergantian adegan, campur dengan SFX hingga loudness sekitar **`-14,2 LUFS`** dan true peak **`-1,4 dBFS`** (AAC `48 kHz` stereo), lalu remux ke video jadi dengan `ffmpeg -c:v copy` tanpa render ulang video.
3. Jika VM `Task` sedang terisolasi tanpa akses internet/TTS langsung:
   - Minta pemilik mengunggah `voiceover.mp3` (yang dibuat lewat chat Gemini Web atau Google AI Studio), **atau** render video + SFX sintetis sementara dulu lalu lakukan remux dengan `voiceover.mp3` final di PC lokal (`ffmpeg -c:v copy`, lihat [../render/mesin.md](../render/mesin.md)).

## 3. Contoh `Style instructions` siap salin

> Arahan panjang di bawah ini untuk model lama. Untuk Gemini 3.8, pakai resep pendek di [bagian 6](#6-resep-orus-yang-disetujui-pemilik-30-des-2026--pakai-ini-dulu).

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

## 6. Resep Orus yang disetujui pemilik (30 Des 2026) — pakai ini dulu

Dipilih pemilik setelah membandingkan Charon, Orus, dan suara VoxCPM2. Dipakai untuk naskah malam tahun baru, 390 kata menjadi 152 detik. Contoh lokal: `naskah-final/006-malam-tahun-baru-2027/suara-final.mp3`.

**Setelan di Google AI Studio** (`generate-speech?model=gemini-3.8-flash-tts` > Create new dialog):

- Model `Gemini 3.8 Flash TTS`, suara **`Orus`**, tanpa API key.
- Kolom **Style** untuk isi video. Ini pilihan akhir pemilik, meniru gaya santai dua Shorts acuannya:

```text
casual Indonesian narrator chatting with a friend, relaxed and natural, quick steady flow with few pauses, light humor, not dramatic
```

- Gaya lama `warm, excited friend telling a story, quick natural pace, big animated voice` lebih ekspresif, tetapi untuk isi yang panjang pemilik merasa lambat dan lebay.


**Cara menulis teksnya:**

1. **Tempel seluruh naskah dalam satu blok dan rekam satu kali jalan** (390 kata selesai dalam sekitar satu menit). Pernah dipecah menjadi 9 rekaman: nada tiap bagian berbeda 163–190 Hz, dan pemilik menyebut hasilnya "bergema sekali". Versi satu kali rekam langsung disebut "wow ini baru bagus".
2. **Jangan tempel tag ElevenLabs.** Di 3.8 teks dibaca apa adanya, dan `[excited]` milik model lama. Jeda memakai `<short pause>`; tag lain `<sigh>`, `<breath>`.
3. **Hitungan ditulis `Satu! Dua! Tiga!`**, bukan `Satu... dua... tiga...`. Titik-titik membuat Orus berbisik, 8–12 dB lebih pelan dari kata lain.
4. Titik-titik juga membuat tempo lambat. Pakai koma, dan tidak perlu `<short pause>`; pergantian paragraf sudah memberi jeda.
5. Kata puncak ditulis huruf besar: `BOOM!`, `JAGUNGKU!`.
6. **Jangan menulis `loud`, `energetic`, atau `strong projection` di Style.** Nada Orus melonjak dari sekitar 160 ke 210 Hz dan terdengar seperti bocah. `low pitch` membuatnya terlalu lambat.

**Pembuka (hook) direkam terpisah**, karena di rekaman penuh Orus langsung menurun setelah tiga kata. Contoh semangat dari pemilik: nada tinggi sejak kata pertama, tetap tinggi sampai janji utamanya, lalu turun santai di kalimat peringatan. Style yang disetujui pemilik:

```text
thrilled friend sharing amazing news, starts with a burst of excitement, wide pitch swings, then a playful teasing warning
```

- Pakai hanya **kalimat-kalimat pertama sampai janji utamanya** (sekitar 9 detik). Lebih dari itu pemilik menyebutnya "terlalu lambat dan lebay".
- Rekam dua paragraf pertama supaya nadanya wajar, lalu potong. Tulis kata pemikatnya dengan huruf besar: `MALAM TERAKHIR ... SATU misi: ... PALING MEGAH`.
- Buat 2–3 rekaman dan biarkan pemilik memilih.
- Sambung di akhir kalimat. Hanya pembuka yang boleh terpisah; sisanya tetap satu kali rekam.

**Rapatkan jedanya, jangan percepat bicaranya**, lewat [kit/audio/olah_narasi.py](../../../../kit/audio/olah_narasi.py). Rekaman mentah Orus menyimpan hening terlalu panjang di antara kalimat (39 dari 176 detik).

```powershell
uv run --python 3.12 kit/audio/olah_narasi.py suara-penuh.mp3 pembuka.wav isi.wav --tempo 1 --polos --rapat 0.05 --jeda 0.25 --lufs -14 --imbang 1:-1.7 --biarkan 2:40.9-42.7
```

- `--imbang 1:-1.7` menurunkan volume pembuka supaya setara dengan isinya.
- `--rapat 0.05` memendekkan hening antar kalimat. Makin kecil makin rapat.
- `--biarkan` melindungi jeda yang memang bagian cerita, misalnya hitungan "satu, dua, tiga". Angka depan adalah urutan berkasnya.
- `--polos` menjaga warna suara asli. Penebal suara tidak dipakai kalau rekamannya sudah disukai.
- Satu kata yang masih pelan dinaikkan dengan `--angkat <berkas ke->:<mulai>-<selesai>:<dB>`, misalnya `--angkat 2:41.20-41.72:7`.

**Sasaran ukuran** (diambil dari suara Juan yang disukai pemilik): 2,3–2,6 kata per detik, volume sekitar -14 LUFS, nada tengah 135–175 Hz. Isi yang santai: sekitar 140 Hz dan 4 suku kata per detik.

**Periksa sebelum dikirim:** semua kata sesuai naskah (`scripts/waktu-kata.py`), angka tahun terucap benar, hitungan tidak berbisik, total di bawah 180 detik.

Sumber aturan tag dan Style: [panduan pindah ke 3.8](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide) dan [panduan suara](https://ai.google.dev/gemini-api/docs/interactions/speech-generation). Google juga menyebut arahan yang berlebihan membuat suara berubah-ubah.
- **31 Des 2026, naskah salju:** delapan percobaan pembuka Orus ditolak semua ("tidak ada satupun yang cocok", minta lebih cepat dan jangan bergema). Semuanya direkam sebagai empat blok dengan dua pembicara dan banyak HURUF BESAR. Dugaan, belum terbukti: cara itu membuat kata terpotong-potong. Contoh yang disukai direkam satu blok, satu pembicara, gaya santai.
- **Jatah gratisnya harian per model.** Hari itu habis setelah sekitar enam rekaman, ditambah rekaman hari sebelumnya. Hemat: satu gaya satu rekaman, jangan membuat banyak suara sekaligus.
- **Gaya Orus yang langsung disukai (31 Des 2026, "ini bagus"):** satu blok, satu pembicara, tanpa huruf besar. Naik-turun nadanya 15,5 semiton, sama dengan suara Juan ElevenLabs yang disukai pemilik (15,4).

  ```text
  young playful Indonesian male content creator telling a friend a crazy story, quick and lively, wide natural pitch swings, very few pauses, first line fast and surprised
  ```

- Di rekaman panjang nadanya melandai (15 menjadi 9 semiton), jadi rekam paragraf pertama terpisah lalu sambung di jeda paragraf. Pakai akun Google AI Pro (pemilik yang menggantinya). Voice Design dan pustaka 2.000 suara meminta kunci API berbayar, jangan diaktifkan tanpa izin.
- **Puck bergaya ngobrol Jakarta (31 Des 2026):** dipilih pemilik dari tujuh contoh untuk naskah salju. Nadanya tetap hidup sampai akhir (11-12,5 semiton di semua bagian), sedangkan Orus melandai. Tulis naskahnya dengan titik, bukan tanda seru. Jedanya panjang, jadi rapikan dengan `olah_narasi.py --tempo 1.03 --rapat 0.5 --polos`.

  ```text
  native Jakarta storyteller talking to a close friend, everyday conversational Indonesian melody, amused and a little baffled, natural stress only on the surprising words, sentences end with a falling tone, steady quick flow, never shouting, not an announcer
  ```

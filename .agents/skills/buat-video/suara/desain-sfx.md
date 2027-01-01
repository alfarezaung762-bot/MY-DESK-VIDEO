# Desain Suara & Efek Suara (SFX) Berretensi Tinggi

**Bunyi apa untuk kejadian apa:** [kapan-pakai-sfx.md](kapan-pakai-sfx.md). Berkas ini menjelaskan cara mencari dan mencampurnya.

Panduan standar untuk memberi **nyawa audio** pada setiap video Shorts maupun panjang — memakai rekaman efek suara **CC0 nyata** (bukan *sine-wave* tipis buatan sendiri) dengan **arsitektur 4-lapis stereo** dan **VO sidechain ducking**.

## 1. Katalog Repositori GitHub Efek Suara (CC0) & Skill Agen AI

### A. Bank efek suara CC0 / bebas pakai
| Repositori | Isi & lisensi | Status di repo ini |
|---|---|---|
| [Robj1925/free-sfx-library](https://github.com/Robj1925/free-sfx-library) | **7.863 file** audio nyata (foley, whoosh, impact, riser, UI, sci-fi, alam, langkah kaki) — **CC0 1.0 / Public Domain / Unlicense** | **Terintegrasi** lewat `kit/audio/cari_sfx.py` (cache di `explore/cache/free-sfx/`) |
| [rudqlsdla/foleykit](https://github.com/rudqlsdla/foleykit) | Ratusan SFX CC0 berbasis parameter/kode (foley, mesin, logam, sci-fi, alam) | Referensi pelengkap |
| [Calinou/kenney-interface-sounds](https://github.com/Calinou/kenney-interface-sounds) | 100 SFX antarmuka Kenney WAV (CC0) | Referensi UI |
| [Calinou/kenney-ui-audio](https://github.com/Calinou/kenney-ui-audio) | Klik, sakelar, tombol UI Kenney WAV (CC0) | Referensi UI |
| [TMHSDigital/Free-Game-Dev-Assets](https://github.com/TMHSDigital/Free-Game-Dev-Assets) | Indeks paket CC0 (termasuk *Kenney Impact Sounds*, 130 pukulan/foley) | Indeks pencarian |
| [premierecopilot/sound-effects-library](https://github.com/premierecopilot/sound-effects-library) | Kumpulan MP3 SFX berkategori untuk editor video | Referensi tambahan |

### B. Skill agen AI untuk desain suara
- [Clipwing/skills](https://github.com/Clipwing/skills) (*Real SFX*) — penempatan SFX rekaman nyata tepat di frame aksi sambil melindungi narator.
- [whaleyxbt/claude-motion](https://github.com/whaleyxbt/claude-motion) (*Sound Design Skill*) — *cue sheet* terikat timeline JSON, *gain/panning*, dan target mastering `-14 LUFS`.
- [owoevan-dev/sfx-skill](https://github.com/owoevan-dev/sfx-skill) — pelapisan variasi suara & penyetaraan level.
- [sunithvs/video-agent-skill](https://github.com/sunithvs/video-agent-skill) — sinkronisasi SFX UI untuk Shorts/Reels.
- Skill lokal proyek HyperFrames: [hyperframes-sfx/SKILL.md](../../hyperframes-sfx/SKILL.md) (manifest lokal `assets/approved/sfx/`).

## 2. Arsitektur Audio 4-Lapis Retensi Tinggi

Jangan pernah menumpuk satu trek mono berisi bunyi *beep/sine-wave* tipis di `-30 dB`. Susun menjadi **4 lapis terpisah**:

| Lapis | Peran | Level awal (sebelum ducking) | Aturan |
|---|---|---|---|
| **1. Voice-Over (VO)** | Narator utama | `0 dB` (tengah / *center*) | Sumber pemicu *sidechain*; pasang *high-pass* `75 Hz` |
| **2. Ambience Bed** | Udara/suasana lokasi (plaza, rimba pagi, hujan, angin atas) | `-24` s.d. `-17 dB` stereo | Wajib *equal-power crossfade loop* (anti-klik); otomatis merunduk saat VO bicara dan naik tipis saat jeda |
| **3. Action Foley & Diegetic** | Aksi nyata di layar (pintu kaca, klik tombol, langkah kaki, burung, kunci berat, alarm) | `-12` s.d. `-5 dB` stereo | **Stereo pan** mengikuti posisi benda (`-0,5..+0,5`); beri variasi *pitch/rate* `±4–6%` untuk bunyi berulang |
| **4. Retention Transitions & Accents** | *Whoosh, swish, riser, reverse-whoosh, sub-drop, vinyl rewind, pop* | `-12` s.d. `-6 dB` stereo | Mendarat **`2–4 frame` (`0,08–0,15 dtk`) SEBELUM cut** agar pergantian shot terasa "mengunci" |

## 3. Aturan Emas Anti-Bising & Anti-Kering

1. **Utamakan rekaman CC0 nyata** lewat `kit/audio/cari_sfx.py`; jangan pakai *sine-wave* mentah bila rekaman asli tersedia.
2. **Jangan menaruh *whoosh* identik di setiap cut:** gunakan hanya saat ganti skala besar, *crane reveal*, *whip-pan*, atau pindah lokasi. Biarkan cut dialog/reaksi tetap bersih.
3. **Wajib VO Sidechain Ducking** lewat `kit/audio/mixer_sfx.py`: ambience merunduk lebih dalam (`~-7 dB` / *ratio* tinggi) saat narator bicara, sementara SFX aksi hanya merunduk ringan (`~-3,5 dB`) supaya tetap hidup dan punchy tanpa menelan kata-kata narator.
4. **Target broadcast akhir:** **`-14,0` s.d. `-15,2 LUFS`**, True Peak **`<= -1,0 dBFS`**.
5. **Catat provenance & *cue sheet*:** simpan daftar waktu cue, nama file, durasi, sumber, lisensi (`CC0 1.0`), dan 12 karakter pertama SHA256 di folder proyek (`cue-sheet-*.md`).
6. **Wajib dengarkan langsung hasil audio** (`read_file` dengan `AudioOptions`) sebelum menyerahkan video ke pemilik. Cek kejernihan narator, ketepatan onset efek, dan tidak ada *clipping*/klik.

## 3b. Supaya efeknya benar-benar terdengar

Di `survival-amazon` v6 ada 196 efek, tetapi **79 di antaranya lebih dari 14 dB di bawah narator**, jadi nyaris bisu. Penyebabnya: `gain_db` dihitung dari volume asli berkas, padahal tiap berkas CC0 kerasnya berbeda jauh. Riser juga dipotong dari awal, sehingga puncaknya terbuang.

Pakai `kit/audio/suara_jelas.py`. Volume dinyatakan **terhadap narator** menurut peran:

| Peran | Terhadap narator | Untuk |
|---|---|---|
| `bintang` | 0 dB | Bunyi yang sedang diceritakan. **Satu per kejadian** |
| `utama` | -5 dB | Aksi yang terlihat: langkah, ambil, geser |
| `pendukung` | -9 dB | Whoosh, pop, penegas potongan |
| `halus` | -13 dB | Tekstur kecil |
| latar `ramai` / `tempat` / `sunyi` | -15 / -19 / -25 dB | Hujan atau pasar / suasana biasa / sengaja sepi |

- Setiap benda yang bergerak di layar punya bunyi. Tulis bunyinya sejak papan cerita.
- Beri ruang: letakkan bunyi bintang di jeda antar kalimat, atau minta jeda 0,4–0,8 detik di naskahnya.
- Hening juga bunyi. Matikan latar mendadak saat waktu berhenti, listrik padam, atau tokoh terkejut.
- Hentakan butuh bagian nada tengah, karena speaker HP tidak membunyikan nada di bawah sekitar 180 Hz.
- Periksa campuran lama: `uv run kit/audio/suara_jelas.py cek <narator> <efek.wav> <cue-sheet.md>`. Sasarannya tertutup di bawah 10% dan tidak ada 4 detik tanpa efek.

## 4. Cara Pakai Singkat

### Cari & unduh SFX CC0 lewat CLI
```powershell
uv run python kit/audio/cari_sfx.py search whoosh fast --wav-only --max 1.5 -n 10
uv run python kit/audio/cari_sfx.py search footstep grass --wav-only -n 8
uv run python kit/audio/cari_sfx.py get 1 3 --out explore/umum/<proyek>/sfx_cc0
```

### Campur 4 lapis di Python (`uv run`)
```python
from cari_sfx import download_sfx
from mixer_sfx import load_stereo, place_event, place_loop_bed, write_wav_stereo, master_with_vo
```
Lihat contoh produksi lengkap di `explore/umum/uji-kamera-b1/sfx_v3.py`.

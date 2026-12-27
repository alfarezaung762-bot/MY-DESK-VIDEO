# Suara open-source di Google Colab T4

Alternatif suara Bahasa Indonesia berlisensi **Apache-2.0** (aman untuk produksi & monetisasi YouTube) tanpa memakai ruang disk lokal (`0 GB` bobot model di PC) dan tanpa biaya langganan TTS bulanan.

Notebook siap pakai: [tools/colab/tts-indonesia.ipynb](../../../../tools/colab/tts-indonesia.ipynb).

## Kapan memilih jalur ini

- Pemilik ingin suara Bahasa Indonesia **tanpa langganan ElevenLabs**, atau ingin **clone suaranya sendiri** dari rekaman `.wav` bersih 5–15 detik.
- Naskah berdurasi panjang (**2 menit sampai 10 menit+**) — notebook otomatis memecah naskah per kalimat (*chunking*), menggabungkannya dengan jeda alami, lalu menormalisasi ke sekitar `-14 LUFS` (48 kHz mono, 192 kbps).
- Membutuhkan GPU Google Colab T4 standar (tanpa *RAM besar*).

## Hasil uji nyata di Colab Pro Tesla T4 (27 Des 2026)

Naskah uji: 6 kalimat Bahasa Indonesia (dipecah menjadi 7 chunk), diukur langsung di `Tesla T4 15 GB` (`~1,32 CU/jam`):

| Model | Lisensi | Waktu muat | Proses / durasi audio | RTF | Estimasi 2 menit | Catatan hasil dengar |
|---|---|---|---|---|---|---|
| `grandhigh/Chatterbox-TTS-Indonesian` | Apache-2.0 | `57,6 dtk` | `48,61 dtk` / `35,23 dtk` (`-15,1 LUFS`) | **`1,38`** | **`~2 mnt 46 dtk`** | **Jernih, bersih, stabil antar-chunk.** Sedikit aksen asing ringan pada singkatan/kata serapan (mis. `ber-AC`). Mendukung zero-shot clone (`CLONE_WAV`). |
| `alkhrzmy/qwen3-tts-0.6b-indonesian` | Apache-2.0 | `15,7 dtk` | `99,96 dtk` / `27,02 dtk` (`-16,7 LUFS`) | `3,70` *(dengan `CUDA_LAUNCH_BLOCKING=1`)* | `~7 mnt 24 dtk` *(kemungkinan lebih cepat tanpa mode debug)* | **Tempo & logat Indonesia lebih luwes/alami** (`ber-AC` terdengar natural). Namun audio terasa agak mendem/terkompresi, dan terdengar sedikit bunyi *pop*/jeda kasar di beberapa batas chunk. |

**Ringkasan pilihan cepat:**
- Butuh suara bersih, stabil, atau mau **clone suara sendiri**: pilih **`chatterbox`** (`grandhigh/Chatterbox-TTS-Indonesian`).
- Butuh tempo cepat & logat percakapan Indonesia paling kental (bila siap cek batas chunk): coba **`qwen3`** (`alkhrzmy/qwen3-tts-0.6b-indonesian`).

## Catatan teknis penting di Colab T4

- **Chatterbox (`chatterbox-tts==0.1.1`)**: wajib pakai **Python 3.11** (`uv venv --python 3.11 /tmp/venv_cb`) karena Python 3.13 Colab gagal membangun `numpy==1.26.0`, wajib **`setuptools<81`** (`pkg_resources` dibutuhkan `librosa`), dan **jangan** mem-pin `transformers==4.44.2` karena paket sudah mem-pin `transformers==4.46.3`. Wajib timpa `model.t3` dengan `t3_cfg.safetensors` dari `grandhigh/Chatterbox-TTS-Indonesian`.
- **Qwen3-TTS (`alkhrzmy/qwen3-tts-0.6b-indonesian`)**: di Tesla T4 (Turing), **`dtype=torch.float16` memicu `CUDA_ERROR_ASSERT`** — wajib pakai **`dtype=torch.float32`**. Parameter `language="Indonesian"` tidak tersedia di `qwen-tts`; wajib pakai **`language="auto"`**.
- Kedua model diisolasi di virtualenv terpisah (`/tmp/venv_cb` dan `/tmp/venv_qwen`) memakai `uv` agar versi `transformers` tidak saling bentrok.

## Aturan pemakaian & lisensi

- **Hanya clone suaramu sendiri** (atau suara dengan izin tertulis pemiliknya) pada `CLONE_WAV`. **Dilarang** memakai audio ElevenLabs atau layanan komersial lain sebagai bahan kloning.
- Setelah selesai mengunduh `.mp3`, **putuskan dan hapus runtime Colab** agar tidak terus memakai Compute Units.
- Setelah file suara diterima dari pemilik, lanjutkan langkah standar: simpan ke `projects/<kategori>/<id>/assets/voiceover.mp3`, cek durasi/LUFS, lalu jalankan `uv run scripts/waktu-kata.py` (lihat [elevenlabs.md](elevenlabs.md#setelah-berkas-diterima)).

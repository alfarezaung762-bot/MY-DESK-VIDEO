# Render 3D Real Setup 1 di Google Colab

Colab menjadi **komputer render kedua**: Blender yang sama, kode yang sama, gambar yang sama. PC tetap bebas dipakai. Teruji 31 Desember 2026 dengan proyek `tertinggal-di-gunung`: gambar uji, pemeriksaan tiap frame, dan satu adegan penuh.

## Kapan dipakai

| Keadaan | Render di mana |
|---|---|
| PC sedang merender video lain | **Colab** |
| Menguji gambar diam selagi PC sibuk | **Colab**, sekitar 1 menit untuk 15 gambar |
| Video panjang dan ingin cepat | **Dibagi dua**: tiap mesin mengerjakan adegan yang berbeda |
| Hanya membetulkan satu adegan | PC |

## Batasnya

- **Tidak tanpa batas.** Google AI Pro memberi 200 unit komputasi per bulan, dan unit itu tidak menumpuk selamanya. Satu sesi paling lama sekitar 12 jam.
- **Unit terus terpakai selama tersambung**, walau tidak ada yang berjalan. Selesai kerja: *Runtime → Putuskan dan hapus runtime*.
- Isi `/content` hilang saat runtime dihapus. Unduh hasilnya dulu.
- Jangan memakai akun lain untuk menambah jatah.

## Kecepatan yang terukur

Adegan hutan berkabut dengan lima pendaki, 1080×1920, 24 sampel, diukur 31 Desember 2026:

| GPU | Per frame | 60 detik (60 fps) | Unit per jam | Unit untuk 60 detik |
|---|---|---|---|---|
| **T4** | 2,3–2,8 detik; 3,0 kalau dihitung dengan penyatuan video | sekitar 3 jam | 1,32 | sekitar 4 |
| **T4 + "RAM besar"** (8 inti), 5 proses | **1,0–1,2 detik** gabungan | sekitar 1,2 jam | 2,17 | sekitar 2,6 |
| L4, G4, A100 | belum terukur | – | – | – |

**Untuk render penuh, pilih T4 dengan "RAM besar", lalu jalankan beberapa proses.** Per jam lebih mahal, tetapi totalnya lebih cepat dan lebih hemat unit. Adegan yang sama, diukur 60–75 detik:

| Proses sekaligus | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Detik per frame, gabungan | 2,43 | 1,77 | 1,42 | 1,20 | 1,03 |

- Bukti nyata: adegan pembuka 6,2 detik (372 frame) selesai dalam 18,7 menit sampai menjadi mp4.
- Sebagai pembanding, adegan salju di RTX 2060 SUPER memakan sekitar 4 detik per frame. **Isi adegannya berbeda**, jadi jangan disimpulkan T4 lebih cepat. Di uji 26 Desember dengan adegan yang sama dan ringan, T4 4,4 kali lebih lambat.
- Adegan ramai lebih banyak ditahan CPU daripada GPU. Itu sebabnya selisihnya mengecil di adegan berat, dan proses tambahan menolong selama inti CPU-nya cukup.
- **L4 tidak selalu tersedia.** Kalau habis, Colab diam-diam memberi T4. Lihat tulisan di pojok kanan bawah sebelum mengukur atau menjanjikan waktu.
- Mengganti GPU menghapus sesi lama. Kalau muncul "Terlalu banyak sesi", tutup hanya sesi yang kamu buat sendiri.

## Caranya

1. **Bungkus kodenya** di PC. Tulis juga aset foto yang dipakai adegannya:

   ```powershell
   uv run --no-project python tools/colab/paket.py projects/konten/<id> polyhaven/dirt_floor
   ```

2. Buka [render-setup1.ipynb](../../../../tools/colab/render-setup1.ipynb) di Colab, lalu pilih runtime GPU.
3. Jalankan sel 1 (pasang Blender, sekitar 40 detik).
4. Unggah `renders/paket.zip` ke `/content`, isi `PROYEK`, jalankan sel 2.
5. Sel 3 untuk **gambar uji**. Lihat hasilnya sebelum melanjutkan.
6. Sel 4 untuk **adegan penuh**. Simpan mp4-nya ke `assets/video/<id>.mp4` di proyek, lalu `buat.mjs` di PC otomatis melewati adegan yang sudah jadi.

Kode berubah? Bungkus lagi, unggah lagi, lalu jalankan `buka()`.

**Video penuh** memakai tiga sel berikutnya: sel 5 memeriksa setiap frame semua adegan, sel 6 memulai render penuh, sel 7 memantau lalu membungkus semua klip menjadi satu zip. Sel 5–7 disusun dari sel yang dipakai untuk `tertinggal-di-gunung`, tetapi versi notebooknya sendiri baru diuji dengan tiruan di PC.

Sel 6 menjalankan [penuh.py](../../../../tools/colab/penuh.py). Ia berjalan terpisah dari sel, melanjutkan sendiri kalau Blender mati, dan menolak klip yang jumlah framenya tidak pas:

```python
shutil.copytree(R, '/content/render')   # salinan beku, supaya buka() tidak mengganggu render
subprocess.Popen(['nohup', 'python', '/content/render/tools/colab/penuh.py', PROYEK, '5'], env={**ENV, 'REPO': '/content/render'}, start_new_session=True)
```

**Ukuran nyata (1 Januari 2027):** 20 adegan `tertinggal-di-gunung`, 10.329 frame 1080×1920, selesai dalam 2 jam 56 menit di T4 RAM besar (sekitar 1 detik per frame, kira-kira 6,5 unit). Semua klip dibungkus satu zip 394 MB, dicocokkan md5-nya, lalu runtime dihapus.

Kemajuannya di `/content/hasil/penuh.txt`. Tab Colab harus tetap terbuka dan PC jangan tidur; kalau runtime terputus, isi `/content` hilang.

## Untuk agen yang mengendalikan Colab lewat browser

- Isi sel lewat `monaco.editor.getModels()` dengan bahasa `notebook-python`; mengetik langsung sering merusak indentasi.
- Unggah tanpa jendela pilih berkas: masukkan berkas ke elemen `<input type=file>` buatan sendiri, lalu `await colab.global.notebook.uploadFileToKernel('/content', berkas)`.
- `files.download()` **tertahan selama sel lain masih berjalan**. Jangan mengantrekan sel lain sesudahnya; kalau terlanjur, tunggu selesai lalu unduh ulang.
- Chrome di PC pemilik **bertanya dulu tempat menyimpan** untuk tiap unduhan. Setelah beberapa kali, unduhan bisa ditahan dan tidak masuk sama sekali. Jangan diakali: pasang hasilnya di halaman notebook (`HTML('<video controls src="data:video/mp4;base64,...">')`), lalu minta pemilik menekan unduh di pemutarnya.
- Bungkus semua hasil menjadi **satu** zip di akhir, supaya jendela simpan hanya muncul sekali.
- Kalau belum dijawab, unduhannya masuk ke folder Downloads sebagai berkas `.tmp` bernama acak yang isinya zip. **Periksa isinya sebelum menghapus**: Word juga menyimpan berkas `.tmp` di sana.
- Pemilik harus sudah masuk ke akun Google-nya sendiri. Jangan menyentuh kata sandi atau pembayaran.

## Masalah yang pernah terjadi

| Yang terjadi | Sebab dan perbaikan |
|---|---|
| Satu gambar perlu puluhan detik | Blender jatuh ke CPU (`llvmpipe`). Berkas `/tmp/10_nvidia.json` dan dua variabel `EGL` di sel 1 dan 2 wajib ada |
| Lembar pertama 4 menit, berikutnya di bawah 1 menit | Bahan sedang disusun untuk pertama kali. Wajar, sekali per sesi |
| Dua Blender sekaligus tidak lebih cepat | Terjadi di T4 biasa yang hanya punya 2 inti CPU. Pakai runtime "RAM besar" (8 inti) |
| Kaki melompat saat tokoh berhenti jalan, padahal pemeriksaan selang satu bersih | Baru ketahuan di langkah 1. Pakai `berhenti=` di `Langkah.atur` (`gaya_jalan.py`) |
| Gerbang di PC menolak laporan dari Colab | Belum disambungkan. Pemeriksaan resmi tetap `gerbang.mjs` di PC |

# Pemeriksaan Frame (wajib, semua agen)

Render penuh **tidak boleh** dimulai sebelum gerbang ini lolos. Alasannya nyata: kaki menembus lantai, tangan lepas dari benda, senar putus, dan wajah tertutup pernah lolos karena hanya beberapa gambar yang dilihat.

## Langkahnya

```powershell
node kit/blender/gerbang.mjs periksa projects/konten/<id>/blender/adegan.py projects/konten/<id>/renders/periksa a1 a2 b1
```

1. **Setiap frame** dihitung oleh `kit/blender/periksa_frame.py`, lalu tiap cacat dipotret ke `lembar-bukti-*.png`.
2. Betulkan kodenya, jalankan lagi, sampai `GAGAL 0`. Jangan melonggarkan batas atau menambah `boleh` hanya supaya lolos.
3. **Buka dan lihat** semua `lembar-lihat-*.png`: awal, tengah, akhir tiap potongan, dan saat gerakan tercepat. Hitungan tidak bisa menilai apakah bentuknya aneh, ekspresinya cocok, atau gambarnya menjelaskan kalimatnya.
4. Catat apa yang kamu lihat:
   ```powershell
   node kit/blender/gerbang.mjs dilihat projects/konten/<id>/renders/periksa a1 "Wajah kaget terlihat, dua tangan memegang cangkir, telapak menapak, kucing utuh di layar."
   ```
5. Proyek dari `new-setup1` sudah memanggil gerbang ini sendiri. Untuk proyek lain, di `buat.mjs` sebelum merender:
   ```js
   import { pastikan } from "../../../kit/blender/gerbang.mjs";
   pastikan("blender/adegan.py", "renders/periksa", adegan.map((a) => a.id));
   ```
   Kode berubah sedikit saja, laporannya basi dan harus diperiksa ulang. Kalau tiap adegan ditulis sebagai `def nama(T0=..., T1=...)`, hanya adegan yang berubah yang basi.

## Gerbang kedua: label

Gerbang ini juga mencatat letak wajah di layar (`wajah.json`). Sesudah semua klip jadi, `buat.mjs` memotret setiap label di atas klipnya dan mencocokkannya dengan letak wajah itu. Lembarnya ada di `renders/label-uji/`.

```powershell
node rakit.mjs label              # potret label yang belum dilihat; yang menutupi wajah bertanda merah
node rakit.mjs dilihat "<label mana di mana, dan apa yang ada di belakangnya>"
node rakit.mjs                    # menolak selama ada label yang belum dilihat atau menutupi wajah
```

Label yang digeser, diganti waktunya, atau klipnya dirender ulang harus dilihat lagi. Yang tidak berubah tidak diulang.

## Yang ditangkap

| Kode | Artinya | Perbaikan umum |
|---|---|---|
| `TEMBUS` | Badan, tangan, atau kaki masuk ke benda, ke badan sendiri, atau ke tokoh lain | Geser tujuan tangan, siku, atau bendanya |
| `TENGGELAM` / `MELAYANG` | Telapak di bawah lantai, atau kedua kaki lama di udara | Samakan z dengan permukaan yang sebenarnya |
| `MELUNCUR` | Telapak menapak tapi bergeser | Cocokkan langkah dengan kecepatan jalan (`langkah()`) |
| `TAK_SAMPAI` | Tujuan tangan di luar jangkauan, jadi benda tampak melayang | Dekatkan badan atau bendanya |
| `LEPAS` | Yang seharusnya dipegang atau tersambung ternyata berjarak: tangan-cangkir, senar-kail | Ikat posisinya ke titik yang sama |
| `LOMPAT` | Pindah mendadak di tengah potongan | Haluskan, atau pindahkan ke pergantian kamera |
| `MUNCUL` | Benda besar muncul atau hilang mendadak | Beri proses muncul |
| `WAJAH` | Wajah tertutup atau keluar layar saat harus terlihat | Geser kamera atau bendanya |
| `KAMERA` / `KECIL` | Kamera masuk benda; tokoh terlalu kecil | Ubah letak atau lensa |
| `BERKEDIP` | Dua permukaan sama tinggi | Beri jarak minimal 3 mm |

## Yang hanya ketahuan kalau dilihat

Semua ini lolos hitungan, tetapi tampak salah. Cari satu per satu di `lembar-lihat-*.png`:

- [ ] Ada frame yang tertutup satu warna karena orang atau benda lewat di depan lensa.
- [ ] Frame pertama dan frame sesudah potongan salah bidik.
- [ ] Konfeti, hujan, asap, atau rambut menutupi mata dan mulut.
- [ ] Mata berkedip, tetapi kilau atau pantulannya masih tertinggal.
- [ ] Garis bibir putus atau gigi bergerigi. Lihat dengan `--besar`.
- [ ] Telinga, rambut, atau tudung menembus kain. Lihat dari samping.
- [ ] Mata hewan menyipit jadi celah aneh.
- [ ] Benda yang dipegang berada di tengah tangan, dan jari yang menunjuk terbaca sebagai telunjuk.
- [ ] Label menutupi watermark atau wajah, atau keluar layar.
- [ ] Watermark `@ztxalfa` tidak ada, salah letak, atau hilang di tengah video (`node kit/cek-watermark.mjs <id>`).
- [ ] Dua bidikan berurutan hampir sama.
- [ ] Ekspresinya cocok dengan kalimat yang sedang diucapkan.

## Adegan wajib menjelaskan maksudnya

Pemeriksa hanya tahu mana yang harus terpegang atau terlihat kalau diberi tahu. Tulis di akhir tiap fungsi adegan:

```python
pada.periksa = dict(tokoh=[o], potong=[2.3, 4.4],
    sambung=[("tangan-cangkir", lambda: o.tangan[-1].matrix_world.translation, lambda: cangkir.matrix_world @ V((0, 0, .06)), 3.0, 9.5, .10)],
    wajah=[(4.4, 7.1, o)], boleh=[("tangan", "cangkir")], lompat=[(8.0, 9.0)])
```

Setiap benda yang dipegang, diikat, atau digantung **wajib** punya baris `sambung`. Setiap reaksi tokoh **wajib** punya baris `wajah`.

## Batasnya

- Pemeriksa ini mengenali `TokohBulat` (3D Real Setup 1). Untuk tokoh Gaya 1 dan 3D Real Setup 2 pakai `cek_cacat.py` di bawah, dan lihat strip gambarnya lebih rapat.
- Sudah diuji: adegan bersih 90 frame lolos tanpa salah tuduh, dan sembilan cacat yang disengaja semuanya tertangkap.
- Hewan, ketepatan cerita, dan kejanggalan bentuk tetap harus dinilai dengan melihat.

---

## Untuk 3D Real Setup 2: QA Otomatis Anti-Cacat Frame 3D (`kit/blender/cek_cacat.py`)

Pemeriksaan **wajib sebelum render penuh** agar tidak ada frame rusak yang lolos (kaki tenggelam/melayang, kaki menembus akar/batang/pintu, karakter hantu saat kapsul jatuh/menghilang, layar kapsul ganda *Z-fighting*, lantai berkedip hitam, atau tokoh/papan terpotong tepi layar).

Dipadukan dengan pemeriksaan visual langsung (*contact sheet* & strip gerak 4 frame) di [resep-kualitas.md](resep-kualitas.md) dan [mekanik-animasi.md](gaya/mekanik-animasi.md).

---

## 6 Pemeriksaan Otomatis di `kit/blender/cek_cacat.py`

| Kode Temuan | Level | Apa yang Dideteksi | Cara Perbaikan Umum |
|---|---|---|---|
| **`PENETRATE_FLOOR`** | `FAIL` | Telapak kaki (`*_akar.z`) tenggelam `> 3,5 cm` di bawah lantai/dek/plaza/alas gubuk | Kunci `z` karakter tepat ke permukaan: plaza `-0.55`, dek `0.00`, dalam kapsul `0.362`, tanah `0.00`, alas gubuk `(0.18 + 0.036) * skala` |
| **`FLOAT_FLOOR`** | `WARN` | Telapak kaki melayang `> 22 cm` di atas lantai/platform (bukan di lantai kapsul) | Periksa `tanam_kaki=True`, `pinggul_dz`, dan ketinggian `z` saat keluar pintu atau melompat |
| **`GHOST_INSIDE_POD`** | `FAIL` | Karakter terlihat di area kapsul saat kapsul **masih tersembunyi atau melayang di udara** (mis. *sky-drop* `i1`) | Sembunyikan `hero.akar` beserta `children_recursive` sampai kapsul mendarat & pintu siap dibuka |
| **`FOOT_CLIP_OBJECT` / `CLIP_OBJECT`** | `FAIL` | Kaki atau badan karakter menembus pintu kaca, akar/batang pohon banir, generator, pot, atau tiang | Geser karakter/rintangan agar punya jarak bersih (mis. Profesor `x=-1.46` di samping pintu terbuka `-1.08`, Hero di `d3` bersih dari akar banir) |
| **`GHOST_SCREEN`** | `FAIL` | `> 1` layar kapsul (`ly-siap-hd`, `ly-merah-hd`, `ly-hijau-hd`) aktif bersamaan | Selalu set ulang `hide_render = True` pada layar non-aktif tepat setelah `jatuh_dari_langit(..., rekursif=True)` |
| **`ZFIGHT_FLOOR`** | `FAIL` | Dua bidang lantai datar sejajar punya selisih tinggi `< 1,4 cm` | Beri jarak bersih minimal **`>= 2 cm`** (mis. `RUMPUT -0.58` vs `PLAZA -0.55`) |
| **`CHAR_CROPPED_EDGE` / `SIGN_CROPPED_OR_HEADER`** | `WARN` | Karakter utama atau papan teks 3D (`sp-*`, `lbl-*`) terpotong tepi kiri/kanan atau terlalu tinggi (`v > 0.89`) | Geser target kamera / mundurkan lensa sedikit agar tokoh & papan aman di bawah search bar TikTok/IG |
| **`VIEW_TRANSFORM_MISMATCH`** | `FAIL` | `view_transform` scene tidak cocok dengan `sc["alam_vt"]` | Panggil `alam.terapkan_view(bpy.context.scene)` **tepat setelah** `dasar.siapkan(...)` |

---

## Cara Menjalankan Audit

```python
import sys
sys.path.insert(0, "kit/blender")
import dasar, alam
from cek_cacat import audit_daftar

audit_daftar(
    ADEGAN_FULL_V6,
    out_json="explore/umum/survival-amazon-v6/qa_v6/audit.json",
    modul_dasar=dasar,
    modul_alam=alam,
)
```

Jalankan lewat Blender headless tanpa perlu merender PNG (hanya beberapa detik untuk 37 adegan):
```powershell
tools\blender\blender.exe -b --factory-startup --python-exit-code 1 -P <skrip_audit.py>
```

---

## Aturan Gerbang Wajib (*Zero-Tolerance Gate*)

1. Audit seluruh adegan → wajib **`FAIL = 0`** pada `audit.json`.
2. Tinjau setiap **`WARN`** (abaikan hanya bila memang disengaja, misalnya *close-up* karakter berjalan keluar bingkai di awal/akhir shot atau karakter sedang melompat).
3. Setelah memperbaiki adegan mana pun, **jalankan ulang audit** dan **render ulang frame/strip QA khusus adegan yang diperbaiki**, lalu periksa gambarnya secara visual (`read_file`) sebelum menjalankan render penuh.
4. Untuk adegan berbaring (`f3`/`f4`, `rot_y ≈ -84°`), pemeriksaan otomatis melewati *grounding* kaki tegak — tetap wajib periksa **visual strip 4 frame** (posisi tangan, bantal, selimut kepompong, dan olesan lumpur wajah `y=-0.048..-0.054`).

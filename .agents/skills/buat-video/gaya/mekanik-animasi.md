# Mekanik Animasi Fisika, Anti Z-Fighting & Pra-Uji Gerak

Panduan **modular dan mudah di-upgrade** agar setiap adegan benar-benar **memperlihatkan proses nyata** (bukan sekadar grafis bagus atau prop langsung jadi). Wajib dibaca bersama [resep-realisme-3d.md](resep-realisme-3d.md), [hybrid-2d-3d.md](hybrid-2d-3d.md), dan [koreografi-susun.md](koreografi-susun.md) (untuk *sky-drop* pembuka, susun puzzle pohon/properti bertahap, & garis ukur 1-titik) oleh agen mana pun sebelum menganimasikan adegan.

---

## Prinsip Kualitas Utama (Jangan Singkat demi Cepat)

- **Kualitas selalu di atas kecepatan render.** Waktu render panjang (4 jam sampai seharian) tidak masalah selama setiap detail fisik, reaksi tokoh, dan proses adegan tersaji mulus tanpa *miss animasi*.
- **Aturan Wajib Ulang Frame demi Frame (*Zero-Tolerance*):** bila ada **satu saja** frame yang tidak sesuai — arah hadap terbalik, kaki melayang atau tenggelam di lantai/dahan, pohon/properti tampak aneh atau kaku, atau proses fisika tidak terbaca jelas — **wajib diperbaiki dan diulang pra-ujinya frame demi frame** sampai 100% pas sebelum render penuh. Dilarang meloloskan cacat visual sekecil apa pun.
- Untuk menjaga suhu PC/VGA tetap aman tanpa menurunkan sampel, resolusi, atau efek 3D, gunakan 3 mode performa pada `buat.mjs`: **`--mode=standar`** (~80% performa, bawaan/saran), **`--mode=irit`** / `--santai` (~50%), atau **`--mode=penuh`** (100%) — lihat [render/mesin.md](../render/mesin.md).

---

## Aturan 1 — Tampilkan Proses Fisika (*Show the Process*, Dilarang Prop Sulapan)

Setiap kata kerja penting di naskah wajib dipecah menjadi **3–4 fase fisik sebab-akibat** — jangan langsung menampilkan benda yang sudah jadi:

| Kata kerja / situasi di naskah | Salah (prop sulapan) | Benar (proses bertahap 3–4 fase) |
|---|---|---|
| **Memetik & melipat daun jadi corong** | Tokoh langsung memegang corong daun jadi, atau sekadar menekuk 2 bidang datar seperti buku | (1) Jangkau rumpun daun lebar nyata (Heliconia/pisang hutan) → (2) Petik daun datar 3D ber-mesh *grid* → (3) **Gulung parametrik `bmesh` 3D** menjadi **corong kerucut berongga nyata** (mulut bundar miring ke kamera agar lubang dalamnya terlihat!) → (4) Tadah hujan, kerucut air bening naik di dalam mulut corong, lalu angkat untuk diminum |
| **Cek pangkal pohon & bersandar** | Tokoh menggoyang ranting di ruang kosong tanpa pohon, atau pohon banir dibuat dari kapsul miring seperti kaki roket/tripod | (1) Jalan mendekati **pohon banir `bmesh` utuh** (*concave flared buttress* yang menyatu mulus ke batang, masuk `-0.06 m` ke tanah) → (2) Berhenti & menunduk → (3) Tusukkan ujung ranting tepat ke celah akar (debu mengepul + semut keluar) → (4) Setelah aman, **punggung benar-benar miring bersandar** (`condong=+12°..+14°` sesuai sisi batang) di sisi batang yang bersih tanpa tertutup akar |
| **Nyamuk menembus baju** | Nyamuk diam melayang atau belalai tertutup dinding depan blok *cutaway* | (1) Nyamuk **terbang jelas masuk bingkai** & mendarat di bidang kain utuh sebelah kiri (*L-shaped cutaway*) → (2) Sayap mereda, kepala menunduk → (3) Belalai 4 mm turun **tepat di muka irisan *cutaway* vertikal terbuka** sehingga terlihat nyata menembus pita kain biru → epidermis → dermis → (4) Riak merah & titik sengat berdenyut pada muka *cutaway* menghadap kamera |
| **Memakai selimut daun & tidur seperti kepompong** | Tokoh berdiri kaku di balik tumpukan bola-bola daun hijau seperti ulat | (1) Tokoh **merebahkan diri telentang mendatar** di atas alas ranting & bantal daun (`rot_y ≈ -84°`, sembunyikan bayangan berdiri) → (2) **7 lembar daun pisang lengkung `bmesh`** terlipat satu per satu dari kaki → paha → perut → dada → dagu membentuk **kepompong tidur horizontal** → (3) Wajah mengintip nyaman, nyamuk memantul gagal menggigit, lalu mata terpejam tidur pulas |
| **Mengoles lumpur di kulit** | Wajah sudah kotor sejak awal adegan | (1) Wajah masih bersih, gundukan lumpur basah terlihat di samping → (2) Tangan menyendok lumpur (gumpalan menempel di telapak) → (3) Tangan menyapu pipi kiri → pipi kanan → dahi; bercak lumpur muncul bertahap tepat saat telapak melintas |
| **Mengocok sepatu & laba-laba** | Sepatu dikocok, laba-laba muncul di adegan berbeda tanpa hubungan | (1) Sepatu dibalik & dikocok keras (debu/remah berjatuhan) → (2) Laba-laba 3D jatuh keluar dari mulut sepatu ke tanah, tokoh melompat kaget → (3) *Macro* laba-laba bangkit dari pose rendah ke **pose defensif kaki depan V terangkat** |
| **Hewan muncul dari semak** | Hewan sudah kelihatan setengah badan di depan semak tipis | (1) Hewan tersembunyi **100%** di balik minimal 3 lapis semak rapat → (2) Semak bergoyang kuat + daun lepas beterbangan → (3) Semak terbuka sedikit, hewan berjalan keluar dengan **siklus langkah 4 kaki bergantian** + telinga/ekor bergerak |

*(Pola referensi paling mulus yang disukai pemilik: perakitan atap gubuk bertahap pada `1:33–1:38` `survival-amazon-24jam` — gunakan ritme stagger `muncul()` yang sama untuk semua proses merakit/menutupi!)*

---

## Aturan 2 — Verifikasi Arah Hadap & Gerak (*Forward Dot Product*)

Kesalahan klasik: ikan berenang mundur atau hewan meluncur menghadap samping.

- Jika sebuah mesh dibangun menghadap **`-Y`** (standar proyek ini), maka setelah rotasi sumbu Z sebesar $\theta$ derajat (`rot_z`), vektor hadap depannya adalah:
  $$\vec{f}(\theta) = (\sin\theta,\; -\cos\theta,\; 0)$$
- Jadi untuk bergerak dengan vektor kecepatan $\vec{v}$:
  - Bergerak ke **`+X`** (kiri → kanan layar): wajib **`rot_z = +90°`** (bukan `-90°`!)
  - Bergerak ke **`-X`** (kanan → kiri layar): wajib **`rot_z = -90°`** (bukan `+90°`!)
  - Bergerak ke **`-Y`** (menuju kamera): **`rot_z = 0°`**
  - Bergerak ke **`+Y`** (menjauh dari kamera): **`rot_z = 180°`**
- **Wajib verifikasi matematis:** pastikan $\vec{f}(\text{rot}_z) \cdot \vec{v} > 0$ sebelum render!
- Untuk hewan berkaki 4/6/8 (semut, laba-laba, kapibara), selalu pisahkan **pivot tiap kaki** dan animasikan langkah bergantian (*tripod gait* untuk serangga, *diagonal gait* untuk mamalia) — dilarang menggeser satu objek kaku tanpa gerakan kaki.

---

## Aturan 3 — Anti Z-Fighting & Objek Berongga `bmesh`

### A. Jarak Bersih Lapisan Sejajar (Anti Lantai Berkedip Hitam)
EEVEE akan mengalami **kedipan hitam/rusak (*Z-fighting*)** jika dua permukaan bidang datar bertumpuk di ketinggian `z` yang sama atau selisih `< 0,005 m`. **Wajib beri jarak bersih `>= 0,02 m` (2 cm):**

| Pasangan Lapisan | Salah (Z sama / rapat) | Benar (jarak bersih `>= 2 cm`) |
|---|---|---|
| Rumput luar vs plaza panggung | Sama-sama berujung di `-0.55` | `RUMPUT` atas `-0.58`, `PLAZA` atas `-0.55` (`Δ = 3 cm`) |
| Badan panggung (`SKIRT`) vs lantai (`DECK`) | `SKIRT` & `DECK` sama-sama di `0.00` | `SKIRT` atas `-0.04`, `DECK` atas `0.00` (`Δ = 4 cm`) |
| Dasar kapsul vs lantai dalam kapsul | `0.34` vs `0.34` | Dasar atas `0.34`, lantai dalam `0.358`, cincin LED `0.362` |
| Tanah hutan vs sungai dangkal | `0.00` vs `0.015` | Tanah atas `0.00`, sungai atas `0.07` (`Δ = 7 cm`) |
| Lantai vs bayangan kontak `Tokoh2D` | `0.004` | `0.012` (`Δ = 1,2 cm` tanpa memicu shadow bias) |

### B. Objek Berongga `bmesh` (Kapsul, Ruangan, Kendaraan)
- Benda yang dimasuki tokoh **dilarang** memakai silinder/kotak padat di tengah. Buat **cangkang lengkung berongga `220°`** lewat `bmesh` (`r_in=0.64, r_out=0.78`, terbuka `140°` ke `-Y`), lengkap dinding dalam, rusuk LED, konsol samping, dan lantai ring bercahaya.
- Kubah/atap atas wajib pipih di atas bingkai pintu agar tidak menjorok turun menutupi kepala tokoh atau bagian bawah layar UI.
- Kaca bening: `alfa=0.07`, `Roughness=0.02`, `Specular IOR Level=0.18`, `visible_shadow=False`.
- Saat menyembunyikan/menampilkan kembali `parent` (mis. kapsul menghilang saat teleportasi), **selalu set ulang `hide_render` pada layar non-aktif dan panggil `if hilang:` setelah `hero.atur(...)`** agar layar tidak *z-fight* dan tokoh tidak muncul kembali secara hantu.

---

## Aturan 4 — Interaksi Penonton & Variasi Kamera

- **Penonton hidup & bereaksi tepat di detik kejadian:** gunakan 2 set *crowd* (`cheer` dan `kaget`) atau rig dinamis sehingga penonton **tetap ceria/melambai sebelum kejadian**, lalu **berubah kaget + mundur/lompat tepat pada frame kilat/kejutan** (bukan sudah kaget sejak awal adegan!).
- **Kedalaman *crowd-POV*:** pada adegan panggung/acara, tambahkan baris penonton *foreground* di sisi kiri/kanan dekat lensa agar penonton merasa hadir di lokasi.
- **Ganti sudut kamera di setiap potong adegan:** selingi *crowd-POV*, *close-up insert* tangan menekan tombol, *lateral tracking*, *OTS back-view*, *cutaway macro*, *low-angle*, dan *aerial top-down*. Jangan biarkan 3 adegan berurutan memakai jarak dan sudut yang sama.

---

## Aturan 5 — 4 Preset Cahaya Teruji & Zona Aman Papan 3D vs HUD

| Suasana (`mode`) | Langit (`MULTIPLE_SCATTERING` / gradien) | Matahari / Bulan | Lampu Isi (`fill`) | Catatan Penting |
|---|---|---|---|---|
| **`pagi`** | `MULTIPLE_SCATTERING`, `kuat=0.18`, `elev=18°` | `12.0`, `#FFD888`, `rx=56°, rz=68°` | `165`, `#D8F2CE` | Segar, jelas, *god rays* emas lembut |
| **`mendung`** | `MULTIPLE_SCATTERING`, `kuat=0.065`, `elev=11°` | `4.2`, `#A9C4DB`, `rx=58°, rz=68°` | `85`, `#8FAEC4` | Biru kelabu sejuk menjelang hujan deras |
| **`malam`** | Gradien `#153263→#2E5490`, **`kuat=1.35`** | **`6.2`**, `#A8C8FF`, `rx=54°, rz=62°` | **`185`**, `#7EB0F5` | Wajib terang sinematik + **lampu praktis hangat** di gubuk/tenda |
| **`fajar`** | `MULTIPLE_SCATTERING`, `kuat=0.14`, `elev=8°` | `10.6`, `#FFB870`, `rx=70°, rz=56°` | `120`, `#C4DDF0` | Sinar keemasan rendah miring hangat |

- **Zona aman papan 3D vs HUD:** pada layar `720×1280`, `#hud` mulai di `top: 142px` (area `0–140 px` tertutup bilah pencarian). Jangan menaruh papan teks 3D di area paling atas layar (`top < 190 px`), dan jangan menumpuk `.lbl` overlay di atas teks papan 3D yang sudah terbaca.

---

## Aturan 6 — Pra-Uji Gerak Multi-Frame (Wajib Sebelum Render Penuh)

Satu gambar diam per adegan **tidak cukup** untuk menangkap kedipan lantai, arah berenang mundur, atau prop sulapan.

Sebelum menjalankan `buat.mjs`:
1. Jalankan audit matematis otomatis **`kit/blender/cek_cacat.py`** ([qa-otomatis.md](../qa-otomatis.md)) pada seluruh adegan sampai **`FAIL = 0`** (bebas kaki tenggelam/melayang, *clipping* akar/pintu, karakter hantu di kapsul, layar ganda, & *Z-fighting* lantai).
2. Render **strip 4 frame berurutan (`awal`, `1/3`, `2/3`, `akhir`)** (`270×480 @ 8 spp`, digabung horizontal `4×1`) untuk **setiap** adegan aksi fisika, interaksi penonton, gerak hewan, dan adegan lantai rawan Z-fighting.
3. Render minimal **4 gambar uji `1080×1920 @ 16 spp`** pada adegan paling kompleks/baru.
4. Periksa **semua** strip & gambar lewat pembacaan visual langsung (`read_file`) — pastikan:
   - Lantai bersih tanpa kedipan hitam antar-frame;
   - Arah gerak hewan/ikan maju (`dot > 0`);
   - Proses fisika terlihat jelas dari fase 1 sampai fase akhir;
   - Tidak ada papan 3D/HUD bertumpuk atau bagian tubuh terpotong.
5. Perbaiki yang gagal dan ulangi pra-uji hanya pada adegan tersebut sebelum render penuh.

---

## Aturan 7 — Kinematika `Tokoh2D` & Kaki Menapak Presisi

- **Arah putar lengan `Tokoh2D` pada sumbu `+Y`:**
  - `bahu_r` berada di `x = -0.162` (kiri layar): sudut **`bahu_r > 0`** mengayun lengan **keluar ke `-X` (kiri layar)**; sudut **`bahu_r < 0, siku_r < 0`** melipat lengan **ke dalam melewati dada**; untuk **menyentuh wajah sendiri** (baik berdiri maupun berbaring), pakai **`bahu_r ≈ +135°..+158°, siku_r ≈ +45°..+98°`** (cerminkan tanda negatif untuk `bahu_l, siku_l`).
  - Saat *close-up insert* tangan memegang properti (mis. remote), pastikan arah putar bahu/siku tidak melempar lengan keluar tepi bingkai dan posisikan kamera tepat ke titik dunia properti.
- **Kunci Ketinggian Kaki Menapak (`z_tokoh = z_top_permukaan` tepat):**
  - Plaza panggung (`panggung_terbuka`): **`z = -0.55`** (bukan `-0.54`).
  - Dek atas panggung: **`z = 0.00`**.
  - Lantai dalam kapsul (`kapsul_waktu`): **`z = 0.362`** (bukan `0.36`).
  - Alas ranting gubuk (`buat_gubuk_daun(skala)`): **`z = (0.18 + 0.036) * skala`** (mis. `0.242` untuk `skala=1.12`, `0.238` untuk `skala=1.10`, `0.233` untuk `skala=1.08`).
  - Permukaan tanah hutan / akar dahan melengkung: tanah **`z = 0.00`**; serangga di atas dahan **`z_pos + r_dahan(u) - 0.024 * skala`** supaya keenam ujung kaki menempel tepat di kulit kayu.

---

## Cara Meng-upgrade Panduan Ini

Saat menemukan teknik atau perbaikan fisika baru (mis. kain bergoyang angin, percikan air dari kaki, *ik-chain* tangan, kendaraan beroda melengkung), tambahkan sebagai baris baru di tabel **Aturan 1** atau subbagian baru bernomor di bawah **Aturan 6** beserta contoh potongan angka/kodenya yang sudah teruji di render nyata.

# Sinematografi, Skala Massal & Latar Hidup 5-Lapis

Rangkuman teknik kamera dan kepadatan visual dari studi 5 referensi YouTube Shorts Indonesia berjuta tayangan (`DUNBAR`, `Sketsa 3D`, `Garis Pustaka`, `Morphexel`). **Untuk 3D Real Setup 1, mulai dari [angle-setup-1.md](angle-setup-1.md)** (angka siap tempel dan jebakannya). Berkas ini teori umumnya. Pakai bersama [resep-kualitas.md](../resep-kualitas.md) dan [hybrid-2d-3d.md](../gaya/hybrid-2d-3d.md).

## 1. Enam teknik kamera sinematik (jangan statis hadap depan terus)

| Teknik | Kapan dipakai | Cara teknis di Blender EEVEE |
|---|---|---|
| **Drone / Crane Dive-In & Zoom-Out** | Membuka lokasi besar, atau membuktikan angka besar (*"seluruh warga"*, *"ribuan orang"*, *"puluhan kapal"*) | Mulai medium pada tokoh/objek utama lalu tarik kamera mundur & naik (`z + 1,5–4 m`) agar kerumunan/armada/gudang terbuka luas |
| **Over-the-Shoulder (OTS) & Back-View** | Dialog, menatap papan/pengumuman, lari keluar pintu, atau menatap benda raksasa | Taruh tokoh di *foreground* tampak **belakang** (`hadapan="belakang"`), bukaan `f/1.4–2.0` bila ingin bahu depan blur membingkai subjek tajam |
| **POV Close-Up Insert** | Membaca surat, layar berita HP, atau dokumen penting | Sorot langsung layar/kertas dengan latar buram bersih (*shallow DOF*), teks besar tajam, emisi seimbang agar tidak pudar kena lampu warna |
| **Low-Angle Diagonal Leading Line** | Mesin berat, jalan panjang, pagar, atau menara besar | Kamera agak rendah miring mengikuti garis trotoar/pagar/jalan menuju titik lenyap; tambah garis cahaya/laser oranye bila perlu penunjuk batas |
| **Bird's-Eye / Cross-Section** | Kepadatan lokasi atau lapisan tersembunyi | Sudut atas `~60°` melihat ke bawah untuk menunjukkan kepadatan tanpa harus menjelaskan lewat kata |
| **Aerial Top-Down + Garis Ukur Skala (*Motion Scale Measure*)** | Menunjukkan luas ekstrem suatu wilayah (mis. hutan Amazon, gurun, lautan) | Kamera tegak dari atas (*top-down*) menyapu hamparan raksasa + sungai berkelok sambil menganimasikan **garis ukur laser bercahaya, panah batas, angka luas perkiraan bersumber (mis. `~5,5–6 JUTA KM²`), dan titik lokasi kecil tokoh** |

## 2. Formula Skala Massal 3-Lapis ("Formula Jutaan")

Setiap kali naskah menyebut **puluhan, ratusan, ribuan, jutaan, atau triliunan** (uang, warga, kapal, rumah, paket sembako), **dilarang** hanya menampilkan 2–3 objek atau 3 tumpukan kecil:

1. **Lapis depan (*hero anchor*):** 1 unit sangat detail di dekat kamera (mis. 1 palet uang lengkap pita + lembaran berserakan, 1 gerobak bakso + uap, 1 kapal pesiar detail).
2. **Lapis tengah (*scale bridges*):** 5–15 objek sedang + beberapa tokoh pembanding skala (tinggi dewasa seragam).
3. **Lapis jauh (*horizon array*):** kisi **instanced** (*shared mesh*) puluhan sampai ratusan objek berjajar dalam kolom perspektif memanjang sampai cakrawala atau lorong ruangan.

## 3. Aturan Latar Belakang Hidup 5-Lapis (anti-ruang kosong)

Jangan pernah meninggalkan dinding polos atau jalan datar kosong di belakang tokoh. Isi minimal 4–5 lapis kedalaman:

1. **Foreground framing:** pakis/daun tepi bawah, lembaran uang berserakan, ujung meja/mangkuk, tiang/rambu (boleh sedikit blur).
2. **Hero action midground:** tokoh utama ber-rig halus + bayangan kontak/arah matahari tajam.
3. **Secondary living action:** warga mengintip di pagar bambu, antrean di belakang, mobil beroda berputar melintas, burung camar/debu cahaya melayang.
4. **Local micro-props:** warung *rencengan* saset gantung, kanopi biru, spanduk lokal, pagar bambu, kabel listrik melengkung, genangan memantulkan langit.
5. **Deep horizon context:** deretan rumah/ruko beratap terakota, pepohonan, bukit/pulau karst, pilar/kuda-kuda gudang, awan & cahaya senja/pagi.

## 4. Tips performa *instancing* di Blender EEVEE

- Buat **1 mesh bersama (*shared mesh*)** untuk objek berulang: palet tumpukan uang, kapal pesiar jauh, dan papan sprite kerumunan (*crowd billboard* utuh 1 bidang per variasi pakaian).
- Duplikasi memakai `bpy.data.objects.new(nama, mesh_bersama)` (bukan `bmesh` baru) agar memori ringan di RAM 12 GB dan kecepatan render tetap sekitar `~1,2–1,8 dtk/frame` pada `1080×1920`, `16 spp`.
- Untuk efek visual penegas (seperti garis batas perbaikan jalan atau laser ukur), gunakan balok tipis bermaterial *Emission* oranye/kuning hangat yang berpadu dengan *Compositor Fog Glow*.

## 5. Ritme Cut Viral & Hook 0–5 Detik Pertama (Pelajaran Bedah Shorts 2M–9,1M Views)

Jangan biarkan `0–5 detik` pembuka hanya memakai satu sudut kamera lebar yang statis/lambat. Untuk 3D Real Setup 1, contoh terbarunya ada di [angle-setup-1.md](angle-setup-1.md#lima-detik-pertama):

- **Ritme wajib:** target **1 cut setiap `1,5–2,2 detik`** pada adegan pembuka & penjelasan padat (`15–18 shot` per 30 detik, `30–38 shot` per 60–75 detik).
- **Pola Hook 3-Shot Teruji (`0–5,6 detik`):**
  1. **Shot 1 (`0,0–1,55 dtk`) — *Extreme Low-Angle Dutch-Tilt Push-In*:** sudut miring `guling ±5–7°`, **stabil tanpa guncangan (`getar=None`, `ease="ease_out"`)**, mendekat tajam ke tokoh/kejutan utama.
  2. **Shot 2 (`1,55–3,25 dtk`) — *Low-Angle Hero Orbit / Crane Sweep*:** menyapu naik atau mengorbit benda bintang (kapsul waktu, alat, bangunan) lengkap efek cahaya aktif (mis. cincin pemindai cyan).
  3. **Shot 3 (`3,25–5,60 dtk`) — *Dynamic Crowd-POV Swoop*:** bergerak dari kerumunan menuju tokoh yang merespons/mengangkat tangan.
- **Kamus shot cepat:** *Extreme Low-Angle Push-In, Insert Prop Close-Up, Reaction Close-Up (instant face-swap), Dutch-Tilt Hero Shot, Bird's-Eye Orbit, Macro Ground Skim, Side 3/4 Tracking Dolly, 160° Hero Orbit, Crane Finale*.
- **Layar bersih hook (`0–3 dtk`):** hindari menumpuk badge/label besar di atas selama *close-up* pembuka; tampilkan label judul baru setelah memasuki *establishing* / Shot 3, dan biarkan properti diegetik 3D bercerita.

## 6. Rujukan Three.js Sinematik & Katalog Aset 3D CC0 (Produksi Paralel)

Untuk proyek Three.js/WebGL paralel (atau pencarian aset 3D Blender agar tidak menebak bentuk dari kotak mentah):

- **5 kunci kualitas Three.js:** (1) `ACESFilmicToneMapping` + `PMREMGenerator` environment + `PCFSoftShadowMap`; (2) PBR bertekstur (`map` + `roughnessMap` + `bumpMap` + `clearcoat` untuk permukaan basah); (3) atmosfer `FogExp2` + Fresnel volumetric light cone (`AdditiveBlending`); (4) pohon bercabang & model `.glb` nyata; (5) karakter 3D toon dengan *Inverted-Hull Outline* (`THREE.BackSide`).
- **Katalog aset CC0/terbuka terverifikasi:** Poly Haven Public API (HDRI & PBR), ambientCG API v3, `PandhuWibowo/asia-3d-assets` (properti lokal Indonesia), Quaternius, Kenney 3D, `dgreenheck/ez-tree` (pohon prosedural `.glb`), dan `baditaflorin/threejs-water-free` (shader laut).

## 7. Aturan Emas Anti-Goyang Sembarangan (Wajib — Koreksi Pemilik)

Kamera **TIDAK BOLEH** digoyang-goyang terus seperti efek murahan. Bawaan semua shot adalah **stabil (`getar=None` / `jenis="none"`)**:

- **Dilarang bergoyang** pada adegan umum/netral: pembuka/hook biasa, berjalan santai atau lari tracking biasa, dialog normal, penjelasan fakta, transisi aerial/peta, dan **saat penonton harus membaca teks/layar penting**. Gunakan *Dolly*, *Crane*, *Steadicam Tracking*, atau *Locked-Off* tripod yang mulus.
- **Hanya diizinkan** lewat `getar_bermotivasi()` untuk **4 kondisi fisik/emosi spesifik**:

| `jenis` | Kapan boleh dipakai | Karakter & batas |
|---|---|---|
| `"impact"` | Ledakan teleportasi, pintu dibanting, berhenti mendadak, benturan | Sentakan pendek meluruh cepat (`dur = 0,25–0,55 dtk`, `amp ≈ 0,022–0,034 m`), otomatis kembali `0` setelah `dur` |
| `"panic"` | Tokoh benar-benar panik ekstrem menekan tombol / terancam | Gemetar halus terkendali (`amp ≈ 0,0085 m`, *roll* `±0,75°`, *ramp-in/out* halus) |
| `"dizzy"` | Kepala pusing, linglung, hampir pingsan, efek beracun | Oleng lambat (`freq ≈ 2,6`, *roll* pelan `±3,8°`) |
| `"rumble"` | Getaran mesin berat, gempa, kendaraan raksasa melintas | Dominan sumbu Z frekuensi rendah (`amp ≈ 0,014 m`, *roll* minimal `±0,4°`) |

- **Aturan teknis *Aim/Track* (`shrimbly/blockout`):** jangan menumpuk *rotational shake* mentah di atas kamera ber-constraint *Track-To/Aim* karena constraint akan menimpanya tiap frame. Selalu masukkan guncangan rotasi ke parameter `guling` **sebelum** `kam.lihat(...)` (sudah ditangani otomatis di `kit/blender/kamera.py`).

## 8. Hukum Dramaturgi, 8 Kurva Ease & Katalog 22 Gerakan Kamera (Sari 4 Repo GitHub)

Disarikan dari `waylow/add_camera_rigs`, `AustinZ21/cinematic-skills`, `smixs/visual-skills`, `shrimbly/blockout`, dan kamus `sirioberati/...`:

### A. Dramaturgi dulu, kamera belakangan (`smixs/visual-skills`)
- **Walter Murch *Rule of Six*:** urutan prioritas cut — **Emosi (51%)** > **Cerita (23%)** > **Ritme (10%)** > **Eye-Trace (7%)** > **Bidang 2D / garis 180° (5%)** > **Ruang 3D (4%)**.
- **Tes fungsional sebelum menggerakkan kamera:** tanya *"Apa yang berubah?"* (kuasa, emosi, atau informasi baru). Kalau tidak ada yang berubah, kunci kamera (*locked-off*).
- **Tangga montase:** *Hook → Tekanan → Retak → Hentakan → Dampak*.

### B. 8 Kurva Ease (`shrimbly/blockout`)

| `ease` | Karakter gerak | Kapan dipakai |
|---|---|---|
| `linear` | Kecepatan konstan | Tracking jalan menyamping, aerial scan rata |
| `smooth` | Halus awal–akhir (`smoothstep`) | Perpindahan lembut netral |
| `ease_in` | Mulai pelan, makin cepat | Membangun ketegangan menuju benturan |
| `ease_out` | Cepat lalu mengerem halus | Push-in reaksi, reveal, insert layar |
| `ease_in_out` | Berbobot di awal & akhir | Crane/jib sweep, orbit hero, pullback tenang |
| `snap` | Sentakan cepat lalu berhenti tegas | Whip pan, crash punch-in |
| `anticipate` | Tarik balik tipis sebelum melesat | Ancang-ancang aksi komedi / kejutan |
| `overshoot` | Lewat sedikit lalu kembali mantap | Pop reveal benda heroik |

### C. Katalog 22 Gerakan Kamera Terstruktur (`AustinZ21/cinematic-skills` + `waylow/add_camera_rigs`)

| # | Gerakan | Fungsi `kit/blender/kamera.py` | Aman 2D (`±35°`)? | Goyang? |
|---|---|---|---|---|
| 1 | Locked-Off Static | `tembak` (`mata0 == mata1`) | Ya | Tidak |
| 2 | Slow Dolly Push-In | `tembak` (`ease="ease_out"`) | Ya | Tidak |
| 3 | Dolly Pull-Back / Reveal | `tembak` (`ease="ease_in_out"`) | Ya | Tidak |
| 4 | Crash Zoom / Snap Punch-In | `tembak` (`ease="snap"`, lens naik) | Ya | Hanya bila hentakan |
| 5 | Hitchcock Dolly-Zoom (Vertigo) | `dolly_zoom` | Ya | Tidak |
| 6 | Steadicam Side Tracking | `tembak` (`ease="linear"`) | Ya | Tidak |
| 7 | Lead / Follow Tracking | `tembak` (`ease="linear"`) | Ya | Tidak |
| 8 | Over-the-Shoulder (OTS) | `tembak` + tokoh `hadapan="belakang"` | Ya | Tidak |
| 9 | Shot–Reverse-Shot | `potong_shot` + `tembak` | Ya | Tidak |
| 10 | Insert Prop / Screen Close-Up | `tembak` (`fstop=3.4–3.8`) | Ya | **Tidak pernah** |
| 11 | Reaction Close-Up | `tembak` (`ease="ease_out"`) | Ya | Tidak (kecuali `panic`) |
| 12 | Whip Pan | `tembak` (`ease="snap"`) | Ya | Tidak |
| 13 | Low-Angle Hero Push | `tembak` / `crane` (`elev < 0°`) | Ya | Tidak |
| 14 | High-Angle Diminish | `crane` (`elev > 25°`) | Ya | Tidak |
| 15 | Dutch-Tilt Tension | `tembak` (`guling ±4–7°`) | Ya | Tidak |
| 16 | Physical Crane / Jib Rise | `crane` (`elev` naik) | Ya | Tidak |
| 17 | Crane Dive-In | `crane` (`elev` & `panjang` turun) | Ya | Tidak |
| 18 | Safe 2D Hero Orbit | `orbit_aman(..., batas_2d=True)` | Ya (`±35°`) | Tidak |
| 19 | Full 3D Orbit | `orbit_aman(..., batas_2d=False)` | Gaya 1 / objek 3D | Tidak |
| 20 | Ground-Skim Low Sweep | `tembak` (`z = 0,45–0,75 m`) | Ya | Tidak |
| 21 | Aerial Top-Down Scale Measure | `tembak` / `crane` vertikal + laser ukur | Ya | Tidak |
| 22 | Motivated Shudder | `getar_bermotivasi` (`impact`/`panic`/`dizzy`/`rumble`) | Ya | Ya (terkontrol) |

## 9. Pemakaian `kit/blender/kamera.py` & Daftar Periksa Sutradara

Pakai modul bersama agar semua agen tidak menulis ulang helper kamera dari nol:

```python
import os, sys
sys.path.insert(0, os.path.join(ROOT, "kit", "blender"))
from kamera import tembak, crane, orbit_aman, dolly_zoom, getar_bermotivasi, potong_shot
```

### Daftar periksa sutradara sebelum render penuh
1. **Nol goyang tanpa alasan:** pastikan tidak ada `getar` pada shot umum, dialog biasa, tracking jalan, atau pembacaan layar/teks.
2. **Batas `±35°` untuk sprite 2D:** pastikan `orbit_aman(..., batas_2d=True)` aktif dan tidak ada karakter pipih terpotong dari samping ekstrem.
3. **Skala & angle berubah di tiap cut:** jangan memotong dua shot berurutan dengan ukuran dan sudut hampir identik (*jump cut* canggung).
4. **Teks & wajah aman di close-up:** sembunyikan sementara papan hologram atau prop *foreground* yang sudutnya bisa mengintip di pojok frame saat *tight close-up*.
5. **Ritme cut sesuai emosi:** `1,5–2,2 dtk/cut` pada hook dan aksi padat; `2,5–3,5 dtk/cut` pada *reveal* tenang atau teks informatif.
6. **Lolos pra-uji lembar kontak:** periksa 1 frame kunci per shot baru sebelum menjalankan render video penuh.

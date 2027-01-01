# Koreografi Susun Puzzle, Garis Ukur 1-Titik & Sky-Drop (`kit/blender/koreografi.py`)

Panduan standar **motion graphics 3D** agar pembukaan video, pemaparan peta/luas, dan kemunculan lingkungan terasa hidup, terukur, dan memanjakan mata — bukan properti/garis yang langsung muncul statis (*fix*).

---

## Referensi Video & Repo GitHub Terverifikasi

### Studi Frame-by-Frame YouTube Shorts
| Channel / Video | Teknik Kunci yang Disarikan |
|---|---|
| **`@KalauBolehTau`** (`https://www.youtube.com/shorts/f5WF9J6-cdI`, mulai `0:04`) | • **Domino Z-pop-up dari bawah tanah** (~`0,35–0,45 s` stagger, ~`0,45–0,50 s` naik mulus tanpa clutter)<br>• **Lag properti sekunder** (`+3–4 frame` / ~`0,12 s`: skylight & pot muncul tepat setelah bodi utama terkunci)<br>• **Garis ukur CAD dari 1 titik ujung** (`|<--->|`, memanjang kiri → kanan)<br>• **Sapuan bidang transparan** (`bottom → top`) memicu badge **overshoot spring** (`0% → 110% → 100%`) |
| **`@ManusiaArsitek` / ArMan** (`https://www.youtube.com/shorts/q_3N7ylR6UE`) | • **Sky-drop cascade** (4 ruko & atap terjun dari langit ~`0,25–0,30 s` stagger + motion stretch vertikal + **kepulan debu pendaratan**)<br>• **Susun bertingkat ala Lego** (lantai 1 → lantai 2 → atap)<br>• **Garis batas menyala kuning** tumbuh berurutan + pill ukuran (`20 m`, `100 m`, `4 m`)<br>• Bukti ruang 1-per-1 (ruang dimatikan bertahap / rolling shutter menutup) |

### Repo GitHub Terverifikasi
| Repo | Pola yang Disarikan |
|---|---|
| [mrachinskiy/commotion](https://github.com/mrachinskiy/commotion) | Pengurutan spasial (jarak dari titik asal, sumbu, acak) & *stagger offset* lintas koleksi objek |
| [8bit-euclid/Anima](https://github.com/8bit-euclid/Anima) | Modul `stagger.py` & animasi *write-on* kurva (`bevel_factor_end`) di Blender Python |
| [al1brn/geonodes](https://github.com/al1brn/geonodes) | Pola *procedural assembly* gelombang *pop-in* + *spring bounce* berbasis jarak/indeks |
| [JacquesLucke/animation_nodes](https://github.com/JacquesLucke/animation_nodes) | Pola *delay / falloff / overshoot* untuk koreografi objek massal |

---

## 3 Aturan Wajib Koreografi

### 1. Garis ukur 1-titik (`GarisUkurTitik`) — dilarang garis muncul *fix*
Setiap kali memaparkan luas, jarak, atau batas peta (mis. `HUTAN AMAZON ±5,5–6 JUTA KM²`):
- **Mulai dari 1 titik asal** (`titik_asal` + cincin berdenyut `cincin_asal` + `tick_awal`).
- Tumbuhkan kurva **per segmen** memakai `bevel_factor_end` (`0 → 1`) dengan `ujung_dot` terang mengikuti ujung garis tepat berdasarkan panjang busur *Euclidean* tiap segmen (`L_i / L_total`).
- Tutup dengan **`tick_akhir`** yang *snap* sedikit *overshoot* saat `u >= 0.95`.
- Opsional: nyalakan **`area_sweep`** transparan lembut di belakang garis setelah tikungan pertama, lalu munculkan badge angka dengan **`pop_overshoot`** tepat di **bawah zona aman header atas** (turunkan minimal 18% dari tepi atas untuk search bar TikTok/IG).

```python
garis_ukur = GarisUkurTitik(
    dasar, "ukur-amz",
    [(-5.5, 4.0, 0.0), (5.5, 4.0, 0.0), (5.5, -8.8, 0.0)],
    tebal=0.17, warna="#FFD23F", kuat=7.2, panjang_tick=1.50,
    induk=hud_grp,
    area_sweep={"x0": -5.5, "x1": 5.5, "y0": 4.0, "y1": -8.8, "z": -0.06, "warna": "#FFE066", "alfa": 0.15, "u_mulai": 0.46},
)
# Di dalam perbarui(t):
garis_ukur.perbarui(t, t_mulai=1.85, dur=2.65, jenis_kurva="ease_in_out")
pop_overshoot(lbl_ukur, t, t_mulai=4.30, dur=0.48, puncak=1.14)
```

### 2. Susun puzzle / bangunan bertahap (`daftar_susun_stagger`)
- Pada *aerial map*, diorama panggung, atau hutan/kota yang sedang dijelaskan, **jangan menampilkan semua pohon & properti sekaligus sejak frame 0**.
- Urutkan kemunculannya dengan `mode_urut`: `"jarak"` (menyebar dari pin/kapsul), `"depan_belakang"`, `"kiri_kanan"`, atau `"acak"`.
- Pilih `gaya`:
  - `"pop_puzzle"` — skala *overshoot* `0 → 1,12 → 1,0` + sedikit naik (cocok untuk kanopi hutan/peta aerial).
  - `"tumbuh_bawah"` — naik lurus dari bawah lantai seperti `@KalauBolehTau` (cocok untuk properti panggung/bangunan).
  - `"jatuh_langit"` — turun bertahap dari atas + pantul lembut (cocok untuk blok/atap).
- **`perbarui_susun_stagger` tidak menyentuh `rotation_euler`**, sehingga aman dikombinasikan dengan ayunan angin `SistemAngin`.

### 3. Hero prop *sky-drop* (`jatuh_dari_langit` + `buat_efek_darat`)
Untuk objek ikonik pembuka (kapsul waktu, gedung utama, mesin):
- Turunkan dari langit (`tinggi_awal ≈ 10 m`) dengan *volume-preserving vertical stretch* (`sz = 1 + 0.16 * uf^1.4`).
- Tepat di `t_impact = t_mulai + 0.72 * dur`: *squash-bounce* teredam + **`buat_efek_darat` / `anim_efek_darat`** (cincin kejut + kepulan debu radial) + getaran kamera **`getar={"jenis": "impact", "t_mulai": t_impact}`**.
- Lanjutkan dengan *reveal* mekanis (mis. pintu kaca kapsul bergeser membuka interior bercahaya).
- **Wajib** sinkronkan SFX CC0: *prop pop* lembut → *whoosh* turun → *boom/slam* tepat di `t_impact` → *glass slide / power up* saat pintu membuka.

---

## Jebakan Wajib yang Harus Dijaga

1. **Layar non-aktif setelah `rekursif=True`:** `jatuh_dari_langit(..., rekursif=True)` menyalakan kembali semua anak termasuk layar tersembunyi. Selalu set ulang `l_merah.hide_render = True; l_hijau.hide_render = True` tepat sesudahnya.
2. **Anti Z-fighting efek darat:** `buat_efek_darat` ditaruh pada `z + 0.028 m` agar cincin & debu tidak berkedip dengan dek/lantai.
3. **Posisi badge & header:** selalu jaga papan teks/label (`lbl_ukur`) bebas dari area search bar TikTok/IG (atas ~18%).
4. **Stateless `perbarui(t)`:** semua fungsi di `koreografi.py` aman dipanggil acak untuk frame mana pun (rendah risiko saat *resume* render).

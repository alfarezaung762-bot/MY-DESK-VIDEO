# Resep Master Realisme 3D (Blender 5.2 EEVEE)

Rangkuman permanen **12 Teknik Realisme 3D** hasil riset 7 Instagram Reels (`DhcMJ8itjJC`, `DhabsRUuDQk`, `DhXZaWiuFbo`, `DhZ31TjNtj8`, `DhZN-hiuJhn`, `DhVpJ4YObnr`, `DhejU7rpoJt`) dan 3 referensi YouTube Shorts Indonesia (`@sketsa3d` `CCgGaeRED0U`, `Q79TuhHQMHk`, dan `@Morphexel` `pAvQS6Tkvsg`).

> **Prinsip utama:** Jangan pernah menulis instruksi samar seperti *"buat yang realistis / sinematik"*. Terapkan langsung 12 teknik di bawah ini di kode (`dasar.py`, `rig_2d.py`, `adegan.py`) pada **setiap** video baru supaya kualitas tidak pernah turun ke tampilan kotak/plastik datar.

---

## 12 Teknik Master Realisme 3D (API Blender 5.2 EEVEE Teruji)

| # | Teknik | Manfaat Visual | Implementasi Kode (`bpy` Blender 5.2 EEVEE) |
|---|---|---|---|
| **1** | **Macro + Micro Relief** | Menghilangkan dinding/batu/tanah rata | Geometri nyata (*bevel*, *displace*, `bmesh`, lis lantai, atap) + `ShaderNodeTexNoise` (`Detail=7–10`) → `ShaderNodeBump` (`Strength=0.14–0.36`). **Dilarang** membuat gedung dari kotak polos! |
| **2** | **Roughness Variation & Wet/Dry Puddle Map** | Membedakan permukaan kering berpasir vs basah mengilap | Default `bahan()` wajib **`kasar_var >= 0.14`**. Untuk lantai basah/hujan: masker `Noise → ColorRamp` mengatur `Roughness` (`0.84` kering → `0.04` genangan), menggelapkan *albedo* area basah (`×0.42`), dan meratakan bump di area genangan (`×(1 - puddle_mask)`). |
| **3** | **Dual Ambient Occlusion (AO)** | Celah, sudut, dan telapak kaki tampak menapak kuat | Default `bahan()` wajib **`ao >= 0.45`** (`ShaderNodeAmbientOcclusion` `distance=0.35–0.8`, `samples=8–16` dikalikan ke `Base Color`) + `eevee.use_raytracing = True`. |
| **4** | **Soft Grounded Shadows** | Bayangan tajam di dekat kaki, lembut saat menjauh | `SUN.angle = 1.4–2.4°`, `eevee.use_shadows = True`, `eevee.shadow_resolution_scale = 1.0`. **Rumus sudut matahari Blender (`SUN` default `-Z`):** siang terang-natural memakai `rx = 50–54°`, `warna = "#FFF9F0"` (putih netral tipis hangat — **bukan** `#FFD888` amber!). Sudut rendah `rx = 65–70°` khusus *golden hour* (`fajar`/`senja`). **Pasangkan ambient langit biru sejuk (`#CBE4FF`/`#D4ECFF`)** agar bayangan terangkat bersih, bukan hitam pekat atau cokelat kusam. |
| **5** | **Sky Gradient High-Key (Siang) / Rayleigh Fisik (Dramatis)** | Langit cerah bersih tanpa warna keruh | Untuk pagi/siang normal pakai **Opsi 2 High-Key** (`langit("#62B2F5", "#EDF7FF", kuat=1.35)` / plaza `kuat=1.12`). Untuk adegan `mendung`/`malam`/`fajar` gunakan `ShaderNodeTexSky` `sky_type = "MULTIPLE_SCATTERING"`, `sun_disc = False` (`kuat 0.06–0.14`, jangan pakai `'NISHITA'`/`dust_density`). |
| **6** | **Planar Reflections** | Genangan hujan, sungai, dan danau memantulkan dunia nyata | Pasang `bpy.data.lightprobes.new(nama, "PLANE")` sejajar tinggi permukaan air/genangan (`influence_distance = 0.4–1.0`) + `use_raytracing = True`. |
| **7** | **Backlit Translucent Daun Anti-Bug (`DITHERED`)** | Daun bercahaya alami & bayangan renda tajam | **WAJIB:** set `Principled.Alpha = 1.0`, campur `Principled + BsdfTranslucent` (`Fac=0.22–0.26`) di `MixShader 1`, lalu potong dengan `BsdfTransparent` lewat `Math(GREATER_THAN, tex.Alpha, 0.45)` di `MixShader 2` + `surface_render_method = "DITHERED"`. **Dilarang** mencampur `Principled(Alpha=tex.Alpha)` langsung ke `BsdfTranslucent`! |
| **8** | **Slope / Height Texture Splatting** | Lumut otomatis menempel di sisi atas batu, akar, dan kayu | `ShaderNodeNewGeometry.Normal` → `SeparateXYZ.Z` → `ColorRamp (0.58–0.84)` mencampur warna lumut/basah pada permukaan menghadap ke atas. |
| **9** | **Depth Tanpa Kabut (Siang) / Volumetric Mist (Dramatis)** | Kejernihan maksimal pada siang hari & *god rays* khusus mendung/malam | Pada adegan pagi/siang normal **Opsi 2**: **NOL kabut volumetrik & NOL mist** agar kontras dan warna benar-benar *crisp* (`@GarisPustaka`). `VolumeScatter` + Mist Pass hanya untuk `mendung`, `malam`, dan `fajar`. |
| **10** | **3-Plane Cinematic Depth of Field (DOF)** | Rasa kamera film nyata memisahkan tokoh dari latar | Letakkan rumput/daun *foreground* buram dekat tepi bawah lensa → tokoh tajam di tengah → gedung/pohon belakang *bokeh* lembut (`bukaan = f/2.0–2.6`). |
| **11** | **Fresnel Rim & Architectural Depth** | Siluet tegas & bangunan tampak hidup | `ShaderNodeLayerWeight` (`Blend=0.22`) untuk kilau tepi halus. Setiap gedung latar wajib punya: dinding bertekstur, lis beton tiap lantai, **jendela kaca reflektif berlatar ruang dalam** (sebagian hangat menyala), atap berparapet, unit AC/antena, dan kanopi teras. |
| **12** | **Color Management Opsi 2 High-Key (`Khronos PBR Neutral`)** | Warna bersih tajam, putih tetap putih murni, nol kuning/keruh | **Bawaan siang/pagi:** `view_transform = "Khronos PBR Neutral"`, `look = "None"`, **nol ColorBalance tint**, `Glare Fog Glow` tipis (`Strength=0.15–0.18`, `Threshold=1.28–1.32`). **Exposure terkalibrasi per tempat:** Plaza terbuka **`0.08`** (`sun=6.2` agar jas lab/deck tidak *blowout*), Rimba Amazon **`0.20`** (`sun=7.4`, `#FFFDF8` + fill `#CFE8FF`), Aerial **`0.12`** (`sun=6.6`). **WAJIB panggil `alam.terapkan_view(sc)` SETELAH `dasar.siapkan(...)`!** (`AgX - Punchy` khusus `mendung`/`malam`/`fajar`.) |
| **13** | **Pencahayaan Siang Terang-Natural Anti-Kekuningan** | Warna segar memanjakan mata (`@GarisPustaka` `lYV_hsvi6oU` + Opsi 2) | Pakai `kit/blender/alam.py` → `pasang_cahaya_natural(dasar, "siang_cerah" / "rimba_pagi" / "aerial_cerah")`: matahari putih murni `#FFFDF8`, fill langit biru muda `#CFE8FF`/`#CBE6FF`, nol kabut, dan piringan matahari lembut (*sun orb bloom* ringan di plaza). |
| **14** | **Ekosistem Angin & Bayangan *Dappled* Bergerak Real-Time** | Pohon, semak, sulur, rumput, bendera & bayangan renda daun hidup | Pakai `kit/blender/alam.py` → `SistemAngin`: kunci batang pohon tetap kokoh di tanah (`pohon_taman_berangin`), goyangkan tajuk/semak/sulur/bendera berbeda fase spasial `(x, y)` agar bayangan *dappled* ikut beriak sinkron. |
| **15** | **Botani 3D Sprig HD 1024px & Micro-Detail Lingkungan** | Tajuk 1.000+ daun tajam, tanah bebas *mirror seam*, properti setara HD (`@GarisPustaka` `7avIpLJf8mQ`) | Jalankan `kit/blender/buat_tekstur_botani.py` (alpha *edge-color bleed* 6 iterasi + tekstur kulit kayu & tanah **seamless periodik FFT**) lalu muat lewat `paket_botani_opsi2()` (`sprig_kanopi` pada lembar 3D lengkung `bmesh`, Monstera fenestrasi, pakis 34 pasang, Heliconia 3D, sulur ivy, 200 daun gugur + 60 kerikil/ranting + 18 jamur + daun terbang). Untuk plaza: `bahan_paving_plaza_hd` (`TexBrick` mortar), pot terakota, X-truss baja, kabel daya, dan gedung ber-jendela shutter. |
| **16** | **Karakter 2.5D Berisi & Full-Body Acting** | Karakter tidak tipis seperti kertas & gerak badan hidup | Pakai `kit/blender/gerak_badan.py` (`TokohBerisi` + `bidang_berisi` jala cembung `8×8` **tanpa `SOLIDIFY`**, outline espresso `#2A1F1A`, sprite 2× HD anggota tubuh lebih berisi + micro fabric bump, `nyala=0.045`). Gerakkan seluruh tubuh: `napas_berisi`, `ekspresi_bicara`, `siklus_jalan_berisi`, `siklus_lari_samping` (sepatu menghadap arah lari!), `reaksi_berisi`, dan `tanam_kaki=True`. |

---

## Pelajaran Visual Explainer dari 4 Referensi YouTube Shorts

- **`@SketchZAM` (`TITMArQAeBY`):** siang hari *crisp* bersih, papan penghitung diegetik 3D di dalam dunia (`TARGET 360`), dan potongan *X-ray* struktur internal yang langsung terbaca dalam `<1 detik`.
- **`@faktakeseharian` (`48Ci35NWLL0`):** analogi objek sehari-hari (gelas + mangkuk) berpadu *3D holographic wireframe* & panah gaya gravitasi di langit.
- **`@pantesbegitu` (`wOihM1MssJU`):** *side-elevation cross-section cutaway* untuk fisika bawah tanah, deformasi mesh langsung (tembok buncit), dan pita aliran air 3D.
- **`@GarisPustaka` (`lYV_hsvi6oU`):** **resep emas cahaya 5500K terang-bersih** (putih tetap putih, bayangan biru-slate sejuk, *sun bloom* lembut, pantulan lantai) + **pohon bertiup angin lembut berbeda fase** yang menggerakkan **bayangan *dappled* daun secara real-time**.

---

## Catatan Tambahan dari 3 YouTube Shorts (`@sketsa3d` & `@Morphexel`)
- **Kontras warna tokoh vs alam:** karakter 2D tetap bergaris tepi hitam tebal (*bold-outline*) supaya langsung terbaca, sedangkan **alam, daun, tanah, batu, dan bangunan 3D memakai material PBR tanpa garis tepi kartun tebal**.
- **Gobo bayangan daun:** tutupi bagian atas adegan hutan/taman dengan kartu daun `DITHERED` agar matahari menciptakan bayangan berbintik alami di lantai dan baju tokoh (bukan kerucut transparan *sunbeam* palsu!).
- **Peralihan adegan & skala:** untuk bangunan/kota gunakan *instancing* + variasi warna (`Object Info > Random`), dan untuk kabel/listrik gunakan kurva `tali()` menggantung alami.

---

## Daftar Larangan Mutlak (Anti-Plastik / Anti-Datar)
1. **Dilarang** membuat gedung/ruko/rumah latar dari satu kotak polos satu warna tanpa jendela, lis lantai, dan atap.
2. **Dilarang** meninggalkan material pada `Roughness` datar tanpa `kasar_var` atau tanpa `ao`.
3. **Dilarang** menggambar tekstur daun, rumput, pakis, atau serasah tanah 3D dengan garis tepi hitam kartun (`stroke`).
4. **Dilarang** memasang dua kerucut transparan kaku sebagai *god rays* palsu — gunakan `VolumeScatter` + `use_volumetric_shadows=True` atau bayangan gobo daun asli.
5. **Dilarang** memasang lampu isi depan terlalu terang yang menghapus arah matahari dan bayangan dingin.
6. **Dilarang** memakai `bukaan >= f/4.5` terus-menerus pada adegan *outdoor* bila latar bangunan/hutan justru butuh kedalaman *bokeh* 3-bidang.
7. **Dilarang** memakai `'NISHITA'`, `dust_density`, atau `gl.glare_type` lama — selalu pakai API **Blender 5.2** di tabel atas.
8. **Dilarang** memberi tint kekuningan/sepia pada adegan pagi/siang normal (mis. matahari `#FFD888` + `Gain` biru turun ke `0.92` + kabut peach/olive) — gunakan `pasang_cahaya_natural` (`#FFF9F0`, bayangan biru-slate sejuk, putih tetap putih).
9. **Dilarang** membiarkan pepohonan, semak, sulur, rumput, atau bendera luar ruangan membeku kaku — wajib hidupkan dengan `SistemAngin` di `kit/blender/alam.py` (pangkal batang terkunci, tajuk & bayangan *dappled* bergerak real-time).
10. **Dilarang** memakai poligon daun *origami* besar kaku (~50 cm) maupun kartu daun resolusi rendah tanpa *edge-color bleed* — wajib pakai tekstur HD `1024px` (`buat_tekstur_botani.py` → `paket_botani_opsi2()`).
11. **Dilarang** mencampur `Principled(Alpha=tex.Alpha)` langsung dengan `BsdfTranslucent` (menimbulkan kotak transparan/bug EEVEE) — wajib potong `BsdfTransparent` lewat `MixShader 2` + `DITHERED`.
12. **Dilarang** memasang modifier `SOLIDIFY` pada sprite karakter transparan (`BLENDED`) — gunakan `bidang_berisi` *single-sheet* `8×8` dari `kit/blender/gerak_badan.py`, dan jangan pernah lupa memanggil `alam.terapkan_view(sc)` **setelah** `dasar.siapkan(...)`.
13. **Dilarang** memakai `extension="MIRROR"` untuk tanah hutan/paving (menimbulkan pola simetris kaleidoskop palsu) — gunakan tekstur periodik *seamless* dengan `extension="REPEAT"`.

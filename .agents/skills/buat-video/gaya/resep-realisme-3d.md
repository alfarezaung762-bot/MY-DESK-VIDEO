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
| **4** | **Soft Grounded Shadows** | Bayangan tajam di dekat kaki, lembut saat menjauh | `SUN.angle = 1.4–2.4°`, `eevee.use_shadows = True`, `eevee.shadow_resolution_scale = 1.0`. **Rumus sudut matahari Blender (`SUN` default `-Z`):** matahari pagi/sore rendah (`20–24°` di atas cakrawala) memakai **`rx = 65–70°`**, bukan `20–25°`! Arahkan `rz` miring dari belakang-samping kanopi (`~125–135°`) untuk memicu *forward-scattering god rays* (`Anisotropy=0.76–0.80`) dan kilau *backlit* daun *Translucent*. **Hindari** lampu isi depan terang yang menghapus kontras bayangan. |
| **5** | **Physical Rayleigh Sky & IBL** | Pantulan langit alami di kaca, logam, dan air | `ShaderNodeTexSky` dengan **`sky_type = "MULTIPLE_SCATTERING"`**, `sun_disc = False`, `air_density = 1.25–1.35`, `ozone_density = 1.9–2.2`. **PENTING (Radiansi Fisik Blender 5.2):** radiansi `MULTIPLE_SCATTERING` sekitar `10–20×` lebih terang dari langit gradien biasa, sehingga **`kuat` wajib disesuaikan: `0.08–0.12` (luar ruangan terbuka), `0.14–0.18` (pagi cerah di bawah kanopi rapat agar tidak jadi gelap malam), `0.04–0.07` (suasana senja/dramatis gelap)** agar langit tidak pucat putih dan rasio matahari : langit tetap kuat (`~6:1`). *(Jangan pakai `'NISHITA'` atau `dust_density` karena enum sudah berubah di Blender 5.2.)* |
| **6** | **Planar Reflections** | Genangan hujan, sungai, dan danau memantulkan dunia nyata | Pasang `bpy.data.lightprobes.new(nama, "PLANE")` sejajar tinggi permukaan air/genangan (`influence_distance = 0.4–1.0`) + `use_raytracing = True`. |
| **7** | **Backlit Subsurface / Translucency Daun & Kain** | Daun & terpal bersinar hangat saat ditembus matahari | Campur `Principled BSDF` + `ShaderNodeBsdfTranslucent` (`Fac=0.30–0.42`) lewat `MixShader`, lalu potong dengan alpha tegas (`> 0.45`) + `surface_render_method = "DITHERED"`. **Dilarang** memakai garis tepi hitam kartun pada tekstur daun/tanah 3D! |
| **8** | **Slope / Height Texture Splatting** | Lumut otomatis menempel di sisi atas batu, akar, dan kayu | `ShaderNodeNewGeometry.Normal` → `SeparateXYZ.Z` → `ColorRamp (0.58–0.84)` mencampur warna lumut/basah pada permukaan menghadap ke atas. |
| **9** | **Volumetric Light & Atmospheric Mist Depth** | Berkas sinar di udara (*god rays*) & pemisah latar jauh | `ShaderNodeVolumeScatter` (`Anisotropy = 0.68–0.75`, `Density = 0.008–0.018`, `eevee.use_volumetric_shadows = True`, `volumetric_tile_size = "4"`) + **Mist Pass** (`view_layer.use_pass_mist = True`, aktifkan *sebelum* membuat `CompositorNodeRLayers`) dicampur ke warna kabut langit/hutan di Compositor. |
| **10** | **3-Plane Cinematic Depth of Field (DOF)** | Rasa kamera film nyata memisahkan tokoh dari latar | Letakkan rumput/daun *foreground* buram dekat tepi bawah lensa → tokoh tajam di tengah → gedung/pohon belakang *bokeh* lembut (`bukaan = f/2.0–2.6`). |
| **11** | **Fresnel Rim & Architectural Depth** | Siluet tegas & bangunan tampak hidup | `ShaderNodeLayerWeight` (`Blend=0.22`) untuk kilau tepi halus. Setiap gedung latar wajib punya: dinding bertekstur, lis beton tiap lantai, **jendela kaca reflektif berlatar ruang dalam** (sebagian hangat menyala), atap berparapet, unit AC/antena, dan kanopi teras. |
| **12** | **Emissive Bloom + Filmic `AgX - Punchy` & Color Grading** | Sorot tidak pecah putih, suasana hangat–dingin menyatu | `view_transform = "AgX"`, `look = "AgX - Punchy"`, Compositor `CompositorNodeGlare` (`Type="Fog Glow"`, `Strength=0.28–0.38`, `Threshold=1.08`), dan `CompositorNodeColorBalance` API Blender 5.2 lewat **indeks socket RGBA**: `inputs[4]` Lift (biru sejuk `(0.96,0.98,1.03,1)`), `inputs[6]` Gamma, `inputs[8]` Gain (emas hangat `(1.06,1.01,0.94,1)`). Tambahkan partikel debu cahaya melayang untuk kehidupan udara. |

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

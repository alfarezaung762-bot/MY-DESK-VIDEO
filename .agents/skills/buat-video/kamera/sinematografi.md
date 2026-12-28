# Sinematografi, Skala Massal & Latar Hidup 5-Lapis

Rangkuman teknik kamera dan kepadatan visual dari studi 5 referensi YouTube Shorts Indonesia berjuta tayangan (`DUNBAR`, `Sketsa 3D`, `Garis Pustaka`, `Morphexel`). Pakai bersama [resep-kualitas.md](../resep-kualitas.md) dan [hybrid-2d-3d.md](../gaya/hybrid-2d-3d.md).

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

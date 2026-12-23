# kit — komponen daur ulang

| Folder / file | Isi |
|---|---|
| `three/stage.js` | Renderer, scene, kamera 9:16 |
| `three/room.js` | Kamar: jendela (siang ke senja), jam dinding, bantal, selimut |
| `three/character.js` | Karakter duduk: badan, kepala berekspresi, rambut, kedua lengan |
| `three/phone.js` | HP dan tangan yang memegangnya; jempol, titik sentuh, dan feed satu tabel `swipes` |
| `three/rigged-hand.js` | Tangan bertulang 25 sendi: `bend` untuk pose manual, `reach` agar ujung jari mencapai titik tertentu |
| `three/hand-data.js` | Mesh tangan dari WebXR Input Profiles (MIT, Amazon) |
| `three/arm.js` | Lengan satu kulit dari pergelangan sampai lengan baju |
| `three/sdf.js` | Pembentuk permukaan mulus (selimut) |
| `three/textures.js`, `three/props.js`, `three/util.js` | Tekstur, lencana "!", matematika animasi |
| `dom/motion.js`, `dom/base.css` | Judul, caption, ketukan, konfeti, progress bar |
| `template/` | Kerangka proyek baru |
| `vendor/`, `assets/` | three.js, GSAP, font (disalin ke proyek baru) |
| `studio.mjs` | Pelacak dan pengelola proyek |

Aturan singkat: alat ada di `kit/`, cerita (koreografi, teks, waktu) ada di proyek. Ubah komponen di `kit/`,
bukan di salinan proyek, lalu `node kit/studio.mjs sync <id>`.

Catatan: bagian mesh yang dibentuk `sdf.js` terpotong bila keluar dari kotak `min`/`max`-nya. Jika pose baru
membuat bentuknya terpotong, perbesar kotak itu.

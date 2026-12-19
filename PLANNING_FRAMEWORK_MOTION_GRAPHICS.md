# Planning Framework Motion Graphics Lokal

## Framework di dalam satu folder `explore`: HyperFrames + Remotion + Skill Lab + Recipe Library

**Tanggal riset awal:** 16 Desember 2026  
**Validasi versi/upstream dan refresh views:** 17 Desember 2026  
**Perbandingan skill kartun yang dilampirkan dengan sumber GitHub:** 19 Desember 2026  
**Refresh katalog style-skill spesifik (README/SKILL/LICENSE upstream):** 19 Desember 2026  
**Pemeriksaan opsi layanan AI/MCP eksternal:** 19 Desember 2026  
**Lokasi target:** `C:\Users\ALFA\Downloads\explore`  
**Status dokumen:** planning dan katalog hasil riset. Belum ada repository pihak ketiga yang di-clone, diinstall, atau dirender sebagai bagian dari pembuatan dokumen ini. Tidak ada MCP/connector, akun AI, atau API key yang dikonfigurasi. Bagian "latest" berlaku untuk snapshot yang tercatat di bawah, bukan jaminan semua repository dalam katalog sudah diaudit ulang hari ini.

Dokumen ini adalah *init planning* untuk membangun satu workspace yang berisi:

1. engine **HyperFrames**,
2. engine **Remotion**,
3. skill-skill animasi yang dapat dicoba **satu per satu**,
4. puluhan konsep motion graphics/recipe,
5. pipeline audio Bahasa Indonesia,
6. sistem audit lisensi dan keamanan skill,
7. database referensi video viral, terutama dari Indonesia.

---

## 0. Keputusan yang dikunci

Tiga fondasi utama yang dipilih pengguna adalah:

| Fondasi | Peran utama dalam framework | Alasan dipilih |
|---|---|---|
| **HyperFrames — HeyGen** | Engine production utama untuk motion graphics berbasis HTML/CSS/GSAP/SVG/Canvas/Three.js | Open-source Apache-2.0, dapat dirender lokal ke MP4, mendukung audio, CLI + agent skills, dan dokumentasinya mencakup OpenCode serta Windows native |
| **idea-to-motion** | Skill “prompt menjadi video lengkap” di atas HyperFrames: scene, transisi, musik prosedural, SFX, caption, dan voice-over | Paling praktis untuk pemula; musik/SFX lokal dan dapat dipakai dari OpenCode melalui skills CLI |
| **Showtime** | Studio/video skill yang lebih lengkap: motion graphics, footage editing, narasi, musik, caption, sound design, dan QA | Mendukung OpenCode; cakupannya lebih luas daripada idea-to-motion, tetapi instalasi dan kompleksitasnya lebih besar |

Ketiganya **tidak digabung menjadi satu codebase mentah**. Rencana yang benar adalah:

- HyperFrames dipakai sebagai engine.
- idea-to-motion dan Showtime dipakai sebagai skill/workflow di atas engine masing-masing.
- Remotion dibangun sebagai engine kedua yang terisolasi.
- Recipe/katalog konsep dibuat dalam format bersama agar suatu ide dapat diadaptasi ke HyperFrames atau Remotion.
- Skill pihak ketiga ditempatkan di **skill lab / quarantine** dan hanya dipromosikan setelah lulus audit plus smoke test.

### 0.2 Prioritas pengguna: banyak skill produksi yang spesifik

Kebutuhan utama pengguna adalah **puluhan skill/video workflow yang berbeda dan dapat dipilih satu per satu**, seperti contoh `cartoon-audio-short` yang dilampirkan—bukan sekadar satu skill umum berisi banyak efek.

Framework harus membedakan tiga lapisan:

1. **Skill produksi** — workflow dan identitas video tertentu. Contoh: stickman cerita sejarah, kartun bean-head di dunia 3D, explainer kolase, serial horor animasi, kinetic typography, video produk, atau chart story.
2. **Engine/render backend** — alat yang menjalankan visual dan menghasilkan video: HyperFrames, Remotion, atau renderer khusus seperti Three.js/Playwright/FFmpeg.
3. **Recipe/component** — efek atau shot yang dipakai oleh satu atau beberapa skill, misalnya title reveal, map route, chart, camera push-in, atau SFX.

**Puluhan skill ≠ puluhan renderer.** Banyak skill dapat berbagi engine yang sama, tetapi masing-masing tetap memiliki `SKILL.md`, aturan/visual bible, intake, format storyboard, alur audio, QA, contoh, dan batas lisensi sendiri. Recipe library 60 item melengkapi skill; recipe bukan pengganti skill utuh.

Setiap skill card nantinya harus menunjukkan: `style/type`, input yang diminta, apakah perlu naskah/voice-over, bagaimana timestamp didapat, aspect ratio/durasi, engine, kebutuhan API/network, lisensi, status Windows/OpenCode, output, dan hasil smoke test.

Prinsip penting:

> **Satu folder workspace, banyak engine terisolasi. Jangan menyatukan `node_modules`, lockfile, atau runtime yang berbeda hanya karena berada dalam satu folder induk.**

**Lapisan AI eksternal bersifat opsional.** Chat/agent (Claude, Gemini, OpenCode, Copilot) dan MCP boleh dipakai untuk brainstorming, naskah, storyboard, atau coding, tetapi bukan dependency runtime. Render dan QA tetap lokal; detail ada di 10.4.

### 0.1 Snapshot versi upstream terakhir divalidasi (17 Desember 2026)

**Cakupan validasi ulang:** versi/status release untuk tiga fondasi dan Remotion, README terkini, daftar skills resmi yang terlihat, link/metadata YouTube untuk 32 sampel di Bagian 13, serta beberapa klaim yang ditemukan memiliki perubahan. Ini **bukan** rekrawl penuh seluruh entri/referensi GitHub dalam katalog, dan bukan eksekusi install/render. Katalog kandidat yang tidak ditandai khusus di tabel berikut tetap berstatus snapshot riset awal dan perlu diperiksa ulang pada hari akan di-clone.

| Proyek | Versi/status terbaru yang ditemukan | Dampak untuk planning |
|---|---|---|
| HyperFrames | **v0.10.46**, release 15 Desember 2026; `Node.js >=22.19` tercantum di README dan tag rilis | Node PC `v24.18.0` memenuhi syarat utama. Pin v0.10.46 untuk smoke test; jangan pakai `@latest` tanpa catatan versi |
| Remotion | **npm dist-tag `latest`: v4.0.550**, terbit 14 Desember 2026. GitHub tagged release terakhir yang ditemukan: **v4.0.549**, 7 Desember 2026. Catatan 4.0.549 menyebut perubahan lisensi v5 mendatang; tidak ditemukan release 5.0 pada pemeriksaan ini | Untuk install npm gunakan 4.0.550 dan simpan LICENSE yang dipaketkan; commit/release notes publik terakhir yang bisa dibaca bernomor 4.0.549. Jangan menerapkan syarat v5 sebelum v5 benar-benar rilis |
| Remotion Agent Skills | README resmi saat validasi mencantumkan 14 skills, termasuk `/remotion-elements` dan `/remotion-multimedia` | Nama skill diperiksa dari README; jumlah dan ketersediaan dapat berubah terpisah dari rilis engine |
| Showtime | **v0.4.6** masih merupakan latest GitHub release yang ditemukan, bertanggal 16 Oktober 2026 | README main mencantumkan fitur 0.4.6; review changelog/commit main sebelum memilih source dibanding tag release |
| idea-to-motion | README main saat validasi masih memuat Node 22+, 14 styles, 16 genres, dan daftar bahasa Kokoro yang tidak mencakup Bahasa Indonesia | Klaim Bahasa Indonesia tidak berubah: siapkan adapter TTS atau rekaman sendiri |
| HyperFrames Community Skills | README main masih mencantumkan 8 skills dan memperingatkan audit manual | Tetap masukkan ke quarantine; jangan treat sebagai curated set |

**Perubahan HyperFrames yang relevan di v0.10.46:** perbaikan kestabilan render besar (batas konkuren ffprobe), pelepasan video decoder off-screen, fallback copy frame saat hard-link tidak tersedia, serta progress report upload. Dokumentasi/readme current juga menonjolkan `frame.md` sebagai cara menerjemahkan design system merek menjadi aturan komposisi video. Ini menambah alasan memakai desain token bersama di recipe framework.

**Perubahan Remotion yang terlihat di v4.0.549:** tambahan `repeatingLinearGradient()` pada effects, perubahan audio context mode pada Player, dan pembaruan lisensi/terms yang menyebut v5.0. Untuk workspace, pin Remotion 4.0.549 sampai ada keputusan eksplisit menguji versi berikutnya.

Sumber release/paket: [HyperFrames releases](https://github.com/heygen-com/hyperframes/releases), [HyperFrames v0.10.46](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.46), [Remotion GitHub releases](https://github.com/remotion-dev/remotion/releases), [Remotion v4.0.549 release notes](https://github.com/remotion-dev/remotion/releases/tag/v4.0.549), [npm Remotion 4.0.550](https://www.npmjs.com/package/remotion/v/4.0.550), [Showtime releases](https://github.com/FavioVazquez/showtime/releases), [HyperFrames live pricing](https://hyperframes.studio/pricing), dan README upstream yang ditautkan pada tiap proyek. Ini adalah **pemeriksaan latest yang dapat ditemukan pada tanggal validasi**, bukan jaminan bahwa tidak ada release yang terbit sesudah pemeriksaan.

---

## 1. Cara membaca status verifikasi

Dokumen ini membedakan empat tingkat bukti agar tidak menyesatkan.

| Kode | Arti |
|---|---|
| **D — Dokumentasi terverifikasi** | README, dokumentasi, manifest, atau file LICENSE dari sumber primer sudah dibaca/diperiksa saat riset |
| **K — Klaim upstream** | Fitur atau dukungan platform disebutkan oleh pengelola repo, tetapi belum diuji di PC ini |
| **U — Kandidat uji** | Layak dicoba satu per satu setelah audit lisensi/keamanan |
| **R — Render terverifikasi lokal** | Sudah benar-benar diinstall, dirender, diperiksa frame/audio-nya, dan lulus smoke test di PC ini |

**Pada saat dokumen ini ditulis, tidak ada kandidat yang berstatus R.**  
Status **D** bukan bukti bahwa repo pasti berhasil di Windows/OpenCode. Status tersebut hanya berarti klaim utamanya mempunyai sumber primer.

Jumlah stars, label “SAFE” dari katalog, thumbnail YouTube, atau klaim “viral” tidak diperlakukan sebagai audit keamanan atau bukti kompatibilitas.

---

## 2. Kondisi PC saat diperiksa

Pemeriksaan awal dilakukan pada 16 Desember 2026 dan toolchain dicek ulang pada 17 Desember 2026; tidak ada paket atau repository yang diinstall.

| Komponen | Hasil pemeriksaan | Implikasi |
|---|---|---|
| OS/shell | Windows, PowerShell | Workflow harus memakai perintah/path Windows, bukan mengasumsikan `bash`, `ln -s`, atau `setup.sh` |
| Node.js | **v24.18.0** di `C:\Program Files\nodejs\node.exe` | Memenuhi kebutuhan HyperFrames Node 22.19+ dan sebagian besar proyek Node modern |
| npm | **11.16.0** | `npx` tersedia melalui `npx.ps1` |
| Git | **2.55.0.windows.3** | Clone, sparse checkout, submodule, dan pin commit dapat dilakukan |
| Chrome | Ada di `C:\Program Files\Google\Chrome\Application\chrome.exe` | Headless Chrome dapat disediakan secara lokal; renderer tetap harus mendeteksinya |
| Microsoft Edge | Ada di `C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe` | Alternatif browser Chromium |
| FFmpeg/FFprobe | **Belum ditemukan di PATH** | Wajib ditambahkan sebelum HyperFrames, Showtime, Remotion, Whisper, dan QA media dapat berjalan penuh |
| `uv` | **Belum tersedia** | Perlu ditambahkan untuk sebagian workflow Python/TTS/Whisper/Manim |
| Python | Hanya ditemukan launcher `C:\Users\ALFA\AppData\Local\Microsoft\WindowsApps\python.exe` | Instalasi Python yang sebenarnya harus diverifikasi ulang sebelum memilih TTS/Manim/Whisper Python |
| CPU | AMD Ryzen 3 3100, 4 core / 8 thread | Render 1080p60 dan 3D berat akan lambat; gunakan preview 720p terlebih dahulu |
| RAM | Sekitar **12 GB** | Jangan menjalankan banyak renderer/model besar sekaligus |
| GPU | **NVIDIA GeForce RTX 2060 SUPER, 8 GB VRAM**, driver 610.74 | Memadai untuk banyak workflow lokal, tetapi model TTS 2B dapat sangat ketat di VRAM |

### Target performa awal yang realistis

- Smoke test: **720p, 24/30 fps, 5–15 detik**.
- Preview interaktif: resolusi lebih rendah atau draft render.
- Target final pengguna (19 Des 2026): **1080p / 60 fps**; scene 3D berat diukur dulu dan boleh fallback 1080p30 agar durasi render tetap masuk akal di PC ini.
- 3D, motion blur, shader berat, dan banyak layer: diuji setelah pipeline dasar stabil.

---

## 3. Tiga fondasi yang dikunci

### 3.1 HyperFrames — HeyGen

- **Repository:** https://github.com/heygen-com/hyperframes
- **Jenis:** engine, CLI, browser editor/preview, player, registry/catalog, dan agent skills dalam satu monorepo.
- **Lisensi engine:** Apache-2.0.
- **Output:** MP4/WebM/MOV/GIF/PNG/HLS melalui jalur lokal yang sesuai.
- **Requirements pengguna CLI:** Node.js 22.19+, Chrome/Chromium, FFmpeg, dan FFprobe.
- **OpenCode:** standalone skills didokumentasikan untuk OpenCode.
- **Windows:** workflow resmi `windows-render.yml` menguji render native Windows tanpa mengharuskan Docker/WSL.

#### Cara kerja

```text
index.html + compositions/*.html
        │
        ├── HTML/CSS/JavaScript/media
        ├── data-start / data-duration / data-track-index
        └── paused seekable timeline (GSAP atau adapter lain)
                         │
                         ▼
        Compiler + HyperFrames runtime
                         │
                         ▼
        Headless Chrome: seek ke frame tertentu → capture frame
                         │
                         ▼
        FFmpeg: encode video + mix/mux audio → MP4
```

Poin teknis yang penting:

- Ini **bukan screen recording real-time**.
- Setiap frame adalah fungsi waktu yang dapat di-seek.
- Animasi tidak boleh bergantung pada `Date.now()`, wall-clock bebas, random tanpa seed, atau fetch acak di tengah frame.
- Root composition memakai atribut seperti `data-composition-id`, `data-width`, dan `data-height`.
- Elemen bertimed memakai `data-start` dan `data-duration`.
- `data-track-index` adalah lane editor; urutan visual tetap memakai CSS `z-index`.
- Nested composition dapat dipakai melalui `data-composition-src`.
- GSAP timeline umumnya dibuat `paused: true` lalu didaftarkan ke `window.__timelines`.
- Adapter lain yang didukung dapat mencakup CSS, Anime.js, Lottie, Three.js, WAAPI, dan adapter kustom.

#### Model audio HyperFrames

- `<audio>` dan `<video>` ditempatkan dengan `data-start`/`data-duration`.
- Video yang audionya ingin ikut harus memakai `data-has-audio="true"` dan tidak dimute.
- Trim sumber media memakai `data-media-start`.
- Volume, fade, playback rate, dan loop mempunyai atribut khusus.
- Producer mencampur audio melalui FFmpeg.
- MP4 umumnya memakai AAC; WebM memakai Opus; GIF tidak membawa audio.

Perbedaan penting:

> **HyperFrames dapat mencampur file audio lokal. Itu berbeda dari membuat voice/music memakai model AI hosted.**

#### CLI lokal vs Studio hosted

| Jalur | Akun | Render lokal | Catatan biaya |
|---|---|---|---|
| CLI + OpenCode/skills | Tidak wajib untuk proyek lokal dasar | Dapat dirender di komputer sendiri | Biaya model agent terpisah; tidak ada per-render fee HyperFrames lokal |
| `npx hyperframes preview` | Tidak wajib untuk dasar | Browser editor untuk proyek lokal yang sama | Jangan disamakan dengan full hosted Studio |
| Studio desktop | Meminta sign-in HeyGen | Riset upstream menyebut local exports unlimited pada semua plan | Cloud exports dan model generatif mengikuti plan/credits |
| Studio web / hosted connector | Sign-in hosted | Bukan jalur lokal yang setara dengan CLI | Tunduk pada plan, credits, dan layanan hosted |

Pricing saya cek ulang pada 17 Desember 2026: halaman pricing live menyebut Free memberi **5.000 credits untuk mulai**, **3 AI video clips/bulan**, local exports unlimited, tanpa cloud exports; Pro **US$25/bulan**, 25.000 credits/bulan, local+cloud exports unlimited dan feature/model tambahan. README GitHub HyperFrames masih menyebut akun web baru mendapat **hingga 20.000 credits satu kali**. Ini adalah konflik antara dua sumber resmi; jangan janjikan angka kredit tertentu atau hard-code nilai. Periksa halaman pricing dan `npx hyperframes usage --json` saat penggunaan. Local CLI rendering tetap dibedakan dari kredit AI/hosted generation.

#### Skills resmi di dalam repo HyperFrames

Skill berikut berada di repo yang sama dan bukan repo terpisah.

**Core set:**

| Skill | Fungsi |
|---|---|
| `/hyperframes` | Router/kontrak utama: format, alur produksi, motion, look, captions, film, dan storyboard |
| `/hyperframes-cli` | Scaffold, check, snapshot, preview, timeline/history, render lokal/cloud |
| `/hyperframes-registry` | Mencari dan memasang Catalog blocks/components sebagai source yang dapat diedit |
| `/media-use` | Media/audio: music, SFX, image, logo, voice, avatar, transcript, cutout, grade, dan mixing |
| `/reverse-any-video` | Merekonstruksi video menjadi proyek editable dan membandingkan frame/audio. Berdasarkan riset upstream, fitur servernya termasuk jalur **Pro** |
| `/style-sampling` | Lima gaya: Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime. Berdasarkan riset upstream, aksesnya **Pro + sign-in** |

**On-demand:**

| Skill | Fungsi/catatan |
|---|---|
| `/figma` | Mengimpor aset/token/component/storyboard dari Figma; membutuhkan token/connector |
| `/slideshow` | Deck/presenter interaktif. Outputnya deck navigabel, **bukan MP4** |
| `/remotion-to-hyperframes` | Memporting Remotion/Motion Canvas/Lottie/Three.js/canvas dan render tool lain ke HyperFrames |
| `/agent-wrapped` | Film personal dari histori agent; sensitif privasi dan tidak termasuk bundle default |

Enam skill internal repo yang dikecualikan secara default pada snapshot riset adalah `captions-overlay`, `changelog-video`, `cut-the-curve`, `motion-doctrine`, `oversized-cursor`, dan `seam-craft`. Skill lama yang ditemukan di blog seperti `/hyperframes-core` atau `/hyperframes-animation` tidak boleh diasumsikan masih ada pada versi current; fungsinya dapat berada di bawah `/hyperframes` dan references-nya.

#### Catalog/registry HyperFrames

Pada snapshot registry yang diperiksa terdapat:

- 210 blocks,
- 238 components,
- 8 examples,
- total 456 registry entries.

Perbedaannya:

- **Block:** sub-composition/scene.
- **Component:** markup/effect/snippet yang dipasang ke composition.
- **Example:** proyek scaffold/contoh.

Contoh perintah yang direncanakan setelah CLI terpasang:

```powershell
npx hyperframes add flash-through-white
npx hyperframes add instagram-follow
npx hyperframes add data-chart
```

Risiko lisensi Catalog:

- Lisensi Apache-2.0 repo utama tidak otomatis melisensikan semua aset pihak ketiga.
- Kredit upstream mencatat hal-hal seperti GSAP Standard License, Three.js, font, map attribution, dan texture yang asal-usulnya harus diaudit per item.
- GSAP memakai lisensi “no charge” GreenSock, bukan lisensi open-source OSI standar. Untuk distribusi tertentu, ketentuan GSAP harus dibaca ulang.

#### Community skills resmi HyperFrames

Repository: https://github.com/heygen-com/hyperframes-community-skills  
Lisensi root: Apache-2.0. Status: community-maintained, **bukan curated distribution**.

| Skill | Kegunaan | Catatan Windows/risiko |
|---|---|---|
| `camera-3d-captions` | Caption 3D mengelilingi talking head | Mem-pin HyperFrames lama; model segmentasi dan font harus diaudit |
| `day-in-my-life` | Film tinta dari histori Claude Code | Sumber datanya bukan OpenCode; memakai `setup.sh` |
| `duo` | Dua layar HTML dalam plate ponsel untuk comparison/meme | `@latest` mutable; aset foto/glyph pihak ketiga |
| `p5-paint-animation` | Handwriting/paint-on/living painting deterministik | Setup POSIX; render dilaporkan berat untuk durasi pendek tertentu |
| `prod-by-claude` | Video musik dari Strudel, token menyala mengikuti note | Ketergantungan Strudel AGPL harus diperhitungkan |
| `session-story` | Film sesi agent dengan paper plane dan musik buatan | Data histori Claude/Codex; privasi dan setup Windows perlu adaptasi |
| `vox-explainer` | Explainer collage 60–90 detik | Relevan; provider TTS/API harus disetujui sebelum dipakai |
| `x-posting-license` | Kartu ID animasi untuk profil X | Resep GPU macOS; tidak cocok sebagai baseline Windows |

Peringatan upstream sendiri: community skill dapat menjalankan perintah, membaca file, memanggil network, atau membelanjakan uang. Semua harus diaudit sebelum dipakai.

#### Template dan source komunitas terdekat

| Kandidat | Isi | Keputusan awal |
|---|---|---|
| [`heygen-com/hyperframes-launches`](https://github.com/heygen-com/hyperframes-launches) | Template composition resmi: promo, typography, VFX, liquid/refraction, chart, storyboard | **U — kandidat uji**. Apache hanya untuk original source/docs; media, font, logo, dan brand asset memiliki lisensi sendiri. Membutuhkan Git LFS untuk beberapa media besar |
| [`krisyangdev/motionboard`](https://github.com/krisyangdev/motionboard) | 120 shot recipes HTML+GSAP untuk HyperFrames: match cut, logo reveal, kinetic type, liquid glass, glitch, VHS, whiteboard, transition, dan ending | **Sangat relevan**. MIT. Mendukung OpenCode secara eksplisit. Windows belum terbukti lokal dan pin CLI global harus diuji |
| [`nutllwhy/hyperframes-motion-library`](https://github.com/nutllwhy/hyperframes-motion-library) | 27 template informasional parametrik, 4 style, output MP4/WebM/MOV | **U — uji porting**. MIT, tetapi mem-pin HyperFrames `0.6.115` yang jauh lebih lama; script `spawnSync("npx")` perlu penyesuaian Windows |
| [`nateherkai/herk-edit-kit`](https://github.com/nateherkai/herk-edit-kit) | Editing talking-head, 15/14 skills menurut sumber yang berbeda, dua scene template, dan 406 draft motion cards | **U terbatas**. Dokumentasi menyebut render Windows, tetapi banyak cards masih draft dan versi HyperFrames yang terverifikasi lebih lama |

---

### 3.2 idea-to-motion

- **Repository:** https://github.com/georgesmomo/idea-to-motion
- **Lisensi:** MIT.
- **Mesin:** HyperFrames + GSAP + Three.js.
- **Agent:** Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, dan agent lain yang mendukung Agent Skills.
- **Requirements yang tercatat:** Node.js 22+. Pada penggunaan pertama, toolchain lokal, HyperFrames, FFmpeg statis, GSAP, icon set, headless Chrome, dan voice model dapat diunduh.
- **Bahasa voice-over Kokoro yang tercatat di README:** Inggris, Prancis, Spanyol, Italia, Portugis, Jepang, Mandarin, dan Hindi.

**Catatan penting: Kokoro pada daftar upstream tersebut tidak mencakup Bahasa Indonesia.**  
Jadi idea-to-motion sangat praktis untuk visual, musik prosedural, SFX, dan voice-over bahasa yang didukung, tetapi audio Bahasa Indonesia memerlukan adapter TTS terpisah atau voice-over rekaman pengguna.

Kemampuan yang tercatat:

- 14 style dengan karakter gerak masing-masing.
- 16 genre video.
- Kinetic typography, chart, diagram, device mockup, confetti, camera move, dan transisi sinematik.
- 3D prosedural dengan Three.js: judul/logo extruded, planet, galaxy, particles, camera orbit/dolly/dive, bloom.
- Musik prosedural 8 mood yang ditulis mengikuti panjang dan beat potongan.
- SFX tersintesis untuk whoosh, pop, impact, tick, typing, dan shimmer.
- Caption/karaoke dan penyesuaian visual mengikuti kata voice-over.
- Quality loop dengan still frames dan critic.

Peran terbaiknya dalam framework:

1. jalur cepat dari satu prompt menjadi draft video;
2. sumber style/motion kit yang dapat dipelajari;
3. baseline pembanding untuk skill lain.

---

### 3.3 Showtime

- **Repository:** https://github.com/FavioVazquez/showtime
- **Lisensi:** MIT.
- **/agent:** Claude Code, Codex, Cursor, Devin, OpenCode, dan agent lain yang mendukung Agent Skills.
- **OpenCode:** README upstream secara eksplisit mencantumkan OpenCode sebagai host yang tested, dengan `showtime install --agent opencode`.
- **Prasyarat tercatat:** `uv` dan Node.js 24 atau 22 LTS. Pemasangan pertama dapat mengunduh sekitar 0,5–0,75 GB dan memakai sekitar 1,4–1,8 GB di folder data Showtime, tergantung sistem.

Kemampuan yang tercatat:

- Motion graphics berbasis HTML/CSS/Canvas yang seekable.
- Voice-over lokal, musik, sound design, captions.
- Editing footage berdasarkan transcript.
- Manim untuk scene matematika.
- Export MP4 dan HTML video.
- QA otomatis.
- Mode quick/studio dan quality/lean notation dari upstream.

Catatan Windows:

- README upstream mencantumkan Windows x64/Windows 11 on Arm sebagai platform yang tested pada badge, tetapi juga menandai “Windows 10/11 desktop” sebagai *still to run* pada badge lain.
- Karena itu dukungan Windows dianggap **K — klaim upstream**, bukan bukti lokal. Smoke test native Windows wajib menjadi gerbang pertama.

Peran terbaiknya:

- studio alternatif yang lebih lengkap daripada idea-to-motion;
- terutama relevan untuk footage editing dan explainer berbasis transcript;
- dapat menjadi skill produksi utama kedua setelah jalur HyperFrames polos terverifikasi.

---

## 4. Remotion sebagai engine kedua

- **Repository utama:** https://github.com/remotion-dev/remotion
- **Model:** React + TypeScript. Setiap frame adalah fungsi dari nomor frame melalui `useCurrentFrame()`, `spring()`, dan `interpolate()`.
- **Render:** headless Chrome/Puppeteer dan FFmpeg/compositor.
- **Kelebihan:** Studio, Player, ekosistem package besar, captions, audio/video utilities, Three.js, Lottie, transisi, Lambda/cloud rendering.
- **Kekurangan untuk agent umum:** membutuhkan proyek React/bundler dan lebih banyak boilerplate dibandingkan HTML polos.

### 4.1 Lisensi Remotion — jangan disalahartikan sebagai MIT/Apache

Remotion adalah **source-available dengan Remotion License**, bukan lisensi open-source standar untuk seluruh repo.

Berdasarkan `LICENSE.md` utama:

- individu dapat memakai secara gratis, termasuk komersial;
- organisasi nonprofit/not-for-profit dapat memakai secara gratis;
- organisasi for-profit dengan **maksimal 3 karyawan** dapat memakai Free License;
- entitas for-profit yang lebih besar memerlukan **Company License**;
- evaluasi yang belum komersial dapat masuk skema free sesuai ketentuan;
- tidak boleh menyalin/memodifikasi Remotion untuk dijual/disewakan/dilisensikan kembali sebagai derivatif turunan Remotion.

Sebagian package tambahan dapat berlisensi MIT—misalnya dokumentasi `@remotion/install-whisper-cpp` mencantumkan MIT—tetapi status itu **harus diperiksa per package dan per versi**. Jangan memakai label satu repo untuk seluruh ekosistem.

Framework ini harus menyimpan keputusan lisensi Remotion berdasarkan status pengguna akhir pada saat komersialisasi. Jika hanya digunakan personal/individu, jalur Free License mungkin berlaku; keputusan final tetap mengikuti teks LICENSE versi yang benar-benar dipasang.

### 4.2 Skills resmi Remotion

- **Repository skills:** https://github.com/remotion-dev/skills
- Pada saat riset, root repository skills tersebut **tidak ditemukan memiliki file LICENSE standar**. Karena itu status redistribusi/modifikasi skill resmi harus diaudit secara terpisah dari lisensi engine Remotion.
- README resmi menyebutkan skills berguna untuk Claude Code, Codex, Grok Build, Kimi Code, dan **OpenCode**.

Skill yang tercatat:

| Skill | Fungsi |
|---|---|
| `/remotion-best-practices` | Router/indeks utama |
| `/remotion-create` | Membuat proyek/composition |
| `/remotion-markup` | Markup, animasi, layout, typography, media, efek, audio, font, timing |
| `/remotion-studio` | Menjalankan Studio/preview |
| `/remotion-render` | Render video/still dan export OpenTimelineIO |
| `/remotion-maps` | Peta, rute, marker, Mapbox/MapLibre/GeoJSON, flyover 3D |
| `/remotion-elements` | Menemukan/memakai Elements |
| `/remotion-captions` | Caption/subtitle dan transkripsi |
| `/remotion-saas` | Arsitektur produk berbasis Remotion |
| `/remotion-interactivity` | Membuat elemen dapat dipilih/diubah di Studio |
| `/remotion-docs` | Mencari dokumentasi/API resmi |
| `/remotion-license` | Informasi lisensi, FAQ, MCP lisensi |
| `/remotion-upgrade` | Upgrade Remotion/package/skills |
| `/remotion-multimedia` | Metadata multimedia dengan Mediabunny |

Rencana pemasangan resmi yang tercatat:

```powershell
# Di dalam proyek Remotion:
npx remotion skills add

# Jika Remotion belum terpasang:
npx skills add remotion-dev/skills
```

Perintah tersebut **belum dijalankan** dalam tahap planning ini.

### 4.3 Package Remotion yang relevan

| Package | Fungsi dalam framework |
|---|---|
| `remotion` | Core API, Composition, Sequence, useCurrentFrame, interpolate, spring |
| `@remotion/cli` | Membuat dan merender proyek |
| `@remotion/studio` | Editor/preview |
| `@remotion/player` | Player tertanam untuk web app |
| `@remotion/renderer` | Render programatik |
| `@remotion/bundler` | Bundling proyek |
| `@remotion/media` | Media elements modern |
| `@remotion/media-utils` | Metadata, waveform, dan utilitas audio/video |
| `@remotion/media-parser` | Parsing metadata media; status deprecated perlu diperiksa per versi |
| `@remotion/captions` | Tipe Caption, parsing/serialisasi SRT/VTT, TikTok-style pages |
| `@remotion/install-whisper-cpp` | Menginstall Whisper.cpp, mengunduh model, transcribe, dan conversi ke Caption |
| `@remotion/openai-whisper` | Mengubah respons Whisper API menjadi Caption |
| `@remotion/whisper-webgpu` | Whisper berbasis WebGPU untuk jalur browser tertentu |
| `@remotion/transitions` | Transisi antar-scene |
| `@remotion/lottie` | Memutar animasi Lottie |
| `@remotion/three` | Integrasi Three.js/React Three Fiber |
| `@remotion/motion-blur` | Motion blur berbasis frame |
| `@remotion/noise` | Noise prosedural |
| `@remotion/effects` | Pixelate, dissolve, blinds, dan efek lain |
| `@remotion/shapes` | Shape SVG untuk video |
| `@remotion/paths` | Path/evolve/draw-on |
| `@remotion/layout-utils` | Membantu pengukuran teks/layout |
| `@remotion/rounded-text-box` | Text box dengan sudut membulat |
| `@remotion/rough-notation` | Underline/notasi sketchy |
| `@remotion/fonts`, `@remotion/google-fonts` | Pemuatan font |
| `@remotion/gif` | Komponen GIF |
| `@remotion/sfx` | Sound effects bawaan/terkait |
| `@remotion/animated-emoji` | Emoji animasi |
| `@remotion/luts` | Color grading dengan LUT |
| `@remotion/video-matting` | Foreground/background matte |
| `@remotion/rive` | Runtime Rive |
| `@remotion/skia` | Grafik Skia |
| `@remotion/mac-cursors` | Cursor macOS untuk demo UI |
| `@remotion/lambda`, `@remotion/cloudrun`, `@remotion/vercel` | Distributed/cloud rendering; opsional dan berbayar sesuai platform |
| `@remotion/zod-types` | Skema props dengan Zod |
| `@remotion/animation-utils` | Util animasi |
| `@remotion/web-renderer` | Jalur render web tertentu |

Daftar package berubah antarversi. Saat implementasi, gunakan **satu versi Remotion yang dipin** dan jangan mencampur package dari versi berbeda.

### 4.4 Template resmi Remotion

| Template | Kegunaan | Catatan |
|---|---|---|
| `template-helloworld` | Smoke test/render/video pertama | Lisensi perusahaan tetap berlaku untuk Remotion yang dipakai |
| `template-blank` | Dasar minimum proyek baru | Cocok untuk lab recipe |
| `template-tiktok` | Caption gaya TikTok dengan Whisper.cpp | Model `medium.en` yang disebut template lama berukuran besar; bahasa dan model harus diganti untuk Indonesia |
| `template-three` | React Three Fiber/3D | Konten template disebut MIT, tetapi Remotion-nya tetap mengikuti Remotion License |
| `template-overlay` | Overlay/transparansi | Relevan untuk lower thirds |
| `template-element-library` | Library elemen yang dapat dipakai ulang | Relevan untuk katalog komponen |
| `template-next-app-tailwind` | Integrasi Next.js/Tailwind | Hanya jika targetnya web app |
| `template-react-router` | Integrasi routing | Opsional |
| `template-electron` | Desktop app | Opsional |
| `template-render-server` | Render server | Opsional jika nanti membuat service lokal |

### 4.5 Skill/template komunitas Remotion yang layak masuk backlog uji

| Kandidat | Spesialisasi | Status/lisensi awal |
|---|---|---|
| [`Vincentwei1021/video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) | Shot recipe cards, preview, dan template film produk sinematik | Apache-2.0 untuk kode/docs; audio/template asset memiliki ketentuan sendiri. Dibangun untuk Claude Code/Codex; macOS yang paling jelas, Linux dengan catatan |
| [`Vincentwei1021/video-talkcraft`](https://github.com/Vincentwei1021/video-talkcraft) | Voice-over explainer dengan word-level sync, 109 motion recipe cards, anti-slideshow camera | **PolyForm Noncommercial 1.0.0**; jangan dipakai untuk tujuan komersial tanpa izin |
| [`OrenFang/orencut`](https://github.com/OrenFang/orencut) | 33 komponen Remotion yang dapat diedit: thumbnail wall, chapter title, counter/progress, file focus, checklist, quote, voting | MIT terverifikasi dari file LICENSE |
| [`haidrrrry/claude-remotion-skill`](https://github.com/haidrrrry/claude-remotion-skill) | Motion rules, copy-paste components, captions, sound design, loop render-inspect-fix | MIT terverifikasi dari file LICENSE |
| [`phamthanhnghia/remotion-agent-skills`](https://github.com/phamthanhnghia/remotion-agent-skills) | Suite skills Remotion yang dimodelkan dari arsitektur HyperFrames | README terverifikasi, tetapi **file LICENSE tidak ditemukan** saat riset; audit wajib |
| [`Liamrjohnston/remotion-motion-graphics-skill`](https://github.com/Liamrjohnston/remotion-motion-graphics-skill) | Kinetic text, diagram, dan camera moves sebagai Remotion clips | MIT menurut katalog; audit ulang saat clone |
| [`digitalsamba/claude-code-video-toolkit`](https://github.com/digitalsamba/claude-code-video-toolkit) | Workspace skills/commands/templates Remotion dengan model terbuka | MIT menurut katalog; URL canonical terverifikasi dari indeks |
| [`jhartquist/claude-remotion-kickstart`](https://github.com/jhartquist/claude-remotion-kickstart) | Starter kit, komponen siap pakai, dan transcript-timed captions | MIT menurut katalog |
| [`runesleo/claude-video-kit`](https://github.com/runesleo/claude-video-kit) | Brief/JSON script menjadi explainer vertikal bernarasi dengan review | MIT menurut katalog |
| [`hi-nikola/hand-drawn-explainer-video-nikola`](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola) | Hand-drawn explainer, stroke-by-stroke atau HTML/SVG/GSAP | Apache-2.0 menurut katalog |

---

## 5. Engine dan library pendukung lain

Engine ini bukan fondasi awal. Mereka dicatat sebagai opsi spesialis agar framework tidak mengunci diri pada dua engine saja.

| Nama | URL | Lisensi yang terverifikasi/catatan | Kapan dipakai |
|---|---|---|---|
| **Motion Canvas** | https://github.com/motion-canvas/motion-canvas | MIT | Animasi vektor/tutorial yang sinkron dengan voice-over; generator TypeScript dan editor real-time. Repository inti tidak seaktif ekosistem Remotion/HyperFrames, jadi status maintenance harus dicek ulang |
| **Revideo** | https://github.com/midrender/revideo | MIT | Scene TypeScript, headless render API, `<Video>`/`<Audio>`, frame-accurate sync. README mencatat telemetry PostHog yang dapat dimatikan dengan `DISABLE_TELEMETRY=true` |
| **vawe** | https://github.com/vawe-hq/vawe | Apache-2.0 | HTML/CSS/WAAPI/SVG/canvas/Three.js menjadi MP4 deterministik; alternatif benchmark kecil terhadap HyperFrames |
| **Manim Community** | https://github.com/ManimCommunity/manim | MIT | Matematika, diagram teknis, dan abstraksi presisi. Membutuhkan Python/LaTeX/FFmpeg sesuai scene |
| **FFmpeg/FFprobe** | https://github.com/FFmpeg/FFmpeg | Umumnya LGPL-2.1+; komponen opsional GPL dan library eksternal dapat mengubah ketentuan binary | Encode, decode, mux, filter, loudnorm, blackdetect, thumbnail, dan QA |
| **Puppeteer** | https://github.com/puppeteer/puppeteer | Apache-2.0 | Capture frame headless Chrome |
| **Playwright** | https://github.com/microsoft/playwright | Apache-2.0 | Capture, screenshot, recording web app, dan QA browser |
| **OpenTimelineIO** | https://github.com/PixarAnimationStudios/OpenTimelineIO | Apache-2.0 | Interchange timeline antar-tool jika nanti diperlukan |
| **OpenCV** | https://github.com/opencv/opencv | Apache-2.0 | Analisis shot, motion, tracking, dan computer vision |
| **MoviePy** | https://github.com/Zulko/moviepy | Lisensi tidak berhasil dipastikan dari file root saat riset | Alternatif editing Python; verifikasi ulang sebelum adopsi |
| **auto-editor** | https://github.com/WyattBlue/auto-editor | Public-domain/Unlicense-style menurut LICENSE yang diperiksa | Memotong silence berdasarkan loudness |
| **GSAP** | https://github.com/greensock/GSAP | GreenSock Standard “no charge” license; bukan MIT/Apache | Timeline utama HyperFrames dan banyak template HTML |
| **Motion** | https://github.com/motiondivision/motion | MIT | Animasi React/JavaScript/Vue untuk web dan eksperimen |
| **Three.js** | https://github.com/mrdoob/three.js | MIT | 3D di HyperFrames/Remotion/canvas |
| **React Three Fiber** | https://github.com/pmndrs/react-three-fiber | MIT | Three.js di Remotion |
| **Drei** | https://github.com/pmndrs/drei | MIT | Helper/components Three.js |
| **React Postprocessing** | https://github.com/pmndrs/react-postprocessing | MIT | Bloom, vignette, DOF, dan efek post 3D |
| **React Three Rapier** | https://github.com/pmndrs/react-three-rapier | MIT | Fisika untuk scene 3D tertentu |
| **Anime.js** | https://github.com/juliangarnier/anime | MIT | Adapter animasi HyperFrames/DOM/SVG |
| **PixiJS** | https://github.com/pixijs/pixijs | MIT | Canvas/WebGL 2D performa tinggi |
| **p5.js** | https://github.com/processing/p5.js | LGPL-2.1 | Creative coding, hand-drawn, generative art |
| **Rough.js** | https://github.com/rough-stuff/rough | MIT | Garis/sketsa hand-drawn |
| **Fabric.js** | https://github.com/fabricjs/fabric.js | MIT | Canvas editor/object manipulation |
| **Two.js** | https://github.com/jonobr1/two.js | MIT | SVG/canvas/WebGL 2D |
| **Paper.js** | https://github.com/paper/paper.js | File LICENSE root tidak ditemukan pada pemeriksaan ini; audit ulang | Vector graphics/animation |
| **lottie-web** | https://github.com/airbnb/lottie-web | MIT | Memutar Lottie |
| **dotLottie web** | https://github.com/LottieFiles/dotlottie-web | MIT untuk player; file animasi mengikuti pemiliknya | Memutar `.lottie` |
| **Rive WASM** | https://github.com/rive-app/rive-wasm | MIT untuk runtime yang diperiksa; editor/service Rive memiliki ketentuan sendiri | State-machine animation |
| **D3.js** | https://github.com/d3/d3 | Lisensi BSD-3-Clause; teks LICENSE yang terbaca adalah bentuk BSD modern | Data visualization |
| **Apache ECharts** | https://github.com/apache/echarts | Apache-2.0 | Chart interaktif/data video |
| **MapLibre GL JS** | https://github.com/maplibre/maplibre-gl-js | BSD-3-Clause | Peta dan map animation; data tile/attribution harus dipatuhi |

### Skill pendukung lintas-engine

| Kandidat | Fungsi | Status |
|---|---|---|
| [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills) | Official GSAP agent skills | MIT terverifikasi; mendukung banyak agent termasuk pola OpenCode-compatible |
| [`LottieFiles/motion-design-skill`](https://github.com/LottieFiles/motion-design-skill) | Prinsip motion design untuk Lottie/dotLottie | MIT; render file dapat memerlukan Creator MCP/hosted service, jadi pisahkan skill prinsip dari renderer hosted |
| [`diffusionstudio/lottie`](https://github.com/diffusionstudio/lottie) | Player workspace dan generasi Lottie dari prompt | Katalog mencantumkan MIT; LICENSE root yang diperiksa tidak terdeteksi otomatis sebagai MIT oleh parser riset, audit ulang wajib |
| [`nolangz/pixel2motion`](https://github.com/nolangz/pixel2motion) | Raster logo → SVG bersih → animated logo HTML/GIF/video preview | MIT terverifikasi; Python, Pillow, NumPy, Chrome, Playwright |
| [`alexgreensh/anidoodle`](https://github.com/alexgreensh/anidoodle) | Hand-drawn illustration/drawing film deterministik dalam banyak style + musik | Apache-2.0 terverifikasi dari LICENSE |
| [`JohnHeibel/ClaudeAnimationBase`](https://github.com/JohnHeibel/ClaudeAnimationBase) | Starter kit karakter hand-painted p5.js + p5.brush | MIT terverifikasi |
| [`JDhruv14/line-art-animation`](https://github.com/JDhruv14/line-art-animation) | Plugin/library SVG line-art: figur tinta berjalan/ bereaksi, scene day/night | MIT menurut README; Node 22.18+ |

---

## 6. Katalog skill/template HyperFrames pilihan

Bagian ini mengumpulkan kandidat yang mempunyai spesialisasi jelas. “Katalog” di sini bukan bukti bahwa skill tersebut kompatibel dengan HyperFrames 0.10.x current; setiap kandidat tetap harus melewati smoke test dengan versi yang dipin.

| Skill/repo | Spesialisasi | Engine | Status awal dan catatan |
|---|---|---|---|
| [`krisyangdev/motionboard`](https://github.com/krisyangdev/motionboard) | 120 launch-film shot recipes | HyperFrames | MIT; eksplisit mendukung OpenCode. Kandidat paket recipe terpenting setelah Catalog resmi |
| [`iart-ai/motion-skills`](https://github.com/iart-ai/motion-skills) | 56+ skills dalam 19 packs: kinetic type, data, explainer, TikTok, WebGL, Manim, lower thirds, B-roll | Remotion/Manim/canvas/web sesuai pack | MIT. Jangan install semua pack sekaligus; pilih pack per kebutuhan. Sebagian pack memakai API ElevenLabs/fal |
| [`sirioberati/YouTube-AI-Motion-Graphics`](https://github.com/sirioberati/YouTube-AI-Motion-Graphics) | 74 HTML explainer boards: chart, Venn, timeline, heatmap, loop, odometer, magnifier | HTML/Chrome/FFmpeg | MIT. Nilai utamanya adalah katalog board yang dapat dipelajari/diporting |
| [`bangtutorial/bang-motion`](https://github.com/bangtutorial/bang-motion) | Opener, promo, product demo, kinetic typography, explainer sebagai satu `index.html` | HTML/GSAP | MIT; browser/internet untuk CDN, Node+Puppeteer+FFmpeg untuk export |
| [`Sunwood-ai-labs/hyperframes-motion-reel-skill`](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) | Showreel beat-synced 120 BPM/60 fps | HyperFrames | Konsep beat-lock menarik, tetapi riset upstream menemukan referensi skill lama yang tidak ada pada published set current; perlakukan sebagai sumber teknik, bukan plug-and-play |
| [`2boysfromtown/hyperframes-motion`](https://github.com/2boysfromtown/hyperframes-motion) | Template After Effects-style dan kinetic typography | HTML+GSAP | Tidak ada renderer bawaan dan belum diuji ulang pada HyperFrames current menurut README |
| [`drewharvey/claude-html-animation-skill`](https://github.com/drewharvey/claude-html-animation-skill) | Satu HTML file self-contained + export MP4 | HTML/CSS/JS | MIT. Instruksi upstream berorientasi macOS/Linux/WSL; adaptasi PowerShell diperlukan |
| [`bestagentkits/motion-video-skill`](https://github.com/bestagentkits/motion-video-skill) | Beat-synced motion graphics, reveal mengikuti kata, karaoke captions, SFX, soundtrack | HyperFrames | MIT, tetapi requirements README mencakup multix CLI dengan Gemini/ElevenLabs untuk jalur voice/music/SFX tertentu; jangan diklaim sepenuhnya offline |
| [`unclejobs-ai/motion-video-skill`](https://github.com/unclejobs-ai/motion-video-skill) | Workflow 15–90 detik, reference analysis OpenCV, timeline editor, dua engine | Remotion/HyperFrames | MIT untuk skill; Remotion dapat memerlukan Company License. Membutuhkan Node 24+, Python 3, Bash/WSL dan provider voice tertentu |
| [`mattypark/Motion-graphics-skill`](https://github.com/mattypark/Motion-graphics-skill) | Director lengkap: brief, VO script, storyboard, word timing, sound design, loudness | Canvas/SVG/Three.js/GSAP | Membutuhkan Node, FFmpeg/FFprobe, Playwright; Faster Whisper/rembg/demucs opsional; ElevenLabs/Firecrawl/Freesound/Pexels/LottieFiles opsional |
| [`Barty-Bart/motion-graphics`](https://github.com/Barty-Bart/motion-graphics) | Talking-head B-roll, object separation, explainer hype/default/engaging, sound effects | HyperFrames/Remotion sesuai skill | MIT; font Geist OFL, ikon Lucide ISC, SFX CC0 menurut README |
| [`georgesmomo/tech-to-motion`](https://github.com/georgesmomo/tech-to-motion) | Docker Compose/Terraform/Kubernetes/CI menjadi explainer diagram | HyperFrames | MIT; Node 22+ dan Chrome. Tidak ada voice-over/stock/AI image menurut desainnya |
| [`4waiz/kanban-motion`](https://github.com/4waiz/kanban-motion) | Launch video dengan local TTS, word-level sync, music, SFX, mastered mix | Kanban renderer/HyperFrames-compatible workflow | MIT untuk kode/docs; SFX CC0; nama/logo/examples tetap milik pemiliknya. Kokoro tidak otomatis berarti Bahasa Indonesia |
| [`vincentsch/explainroo`](https://github.com/vincentsch/explainroo) | Explainer voice/timing/render lokal | Canvas/renderer lokal | MIT terverifikasi dari LICENSE. Membutuhkan Node 20.11+, FFmpeg, Chrome; unduhan model sekitar ratusan MB |
| [`feitangyuan/onetake`](https://github.com/feitangyuan/onetake) | Film satu take yang berkesinambungan, bukan rangkaian slide | HyperFrames/code animation | **PolyForm Noncommercial 1.0.0**; hanya untuk riset teknik/personal nonkomersial tanpa izin tambahan |
| [`echris6/motion-video-kit`](https://github.com/echris6/motion-video-kit) | Commercial premium: AI footage + code motion + Three.js selektif + critic loop | HyperFrames terutama | MIT untuk teks/script/template repo; footage generator dan lisensi aset tetap terpisah |
| [`leodavincs/kalem`](https://github.com/leodavincs/kalem) | Memilih engine per scene: Paper.js, PixiJS, HyperFrames, Three.js, dan lain-lain | Multi-engine | Kandidat arsitektur router; audit dokumentasi dan runtime masing-masing |
| [`smwbev/framewright`](https://github.com/smwbev/framewright) | Satu HTML file, frame adalah fungsi `(frame, seed, width)` | HTML/headless Chrome/FFmpeg | MIT menurut katalog |
| [`doublesq97-ui/su-card-to-video`](https://github.com/doublesq97-ui/su-card-to-video) | Card HTML/CSS/audio menjadi video 16:9 | HyperFrames | Template minimal yang berguna untuk smoke test |
| [`alchaincyf/huashu-art-motion`](https://github.com/alchaincyf/huashu-art-motion) | 35+ style seni, explainer grammar, painting yang bergerak | Python/Playwright/HTML | MIT untuk kode/docs dengan pengecualian font, stroke data, karakter demo, dan aset tertentu. Windows disebut, tetapi tetap smoke test |
| [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design) | Design HTML yang dapat dianimasikan/direkam | HTML/CSS/JS | MIT untuk skill menurut README current; ada aset demo PolyForm Shield yang tidak boleh diperlakukan sebagai MIT umum. Kemampuan 3D/physics kompleks di luar batasnya |
| [`alchaincyf/huashu-motion`](https://github.com/alchaincyf/huashu-motion) | “Claude Motion-like” launch film: HTML, storyboard, ABC score, instrument samples/synth, editor browser, point-at-frame edit | Renderer/custom CLI + Chrome + FFmpeg | MIT untuk kode/docs dengan pengecualian karakter/demo. README menyebut pengujian terutama macOS; model DeepSeek disebut dapat dipakai, tetapi kualitas bergantung model. Jadikan kandidat Windows, bukan fondasi pertama |
| [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) | Studio + MCP + skills + reference-to-template berbasis HyperFrames | HyperFrames 0.9.7 yang dipin | Apache-2.0 root. Bukan fork GitHub resmi HeyGen, melainkan downstream/integrasi dengan UI turunan. Jalur lokal source/npm pada riset terbaru dilabeli legacy dan default agent connection adalah Cloud MCP. Kompleks; adopsi hanya jika Studio/reference workflow benar-benar dibutuhkan |
| [`OpenMontageInc/OpenMontage`](https://github.com/OpenMontageInc/OpenMontage) | Sistem produksi video agentic multi-pipeline | Remotion/HyperFrames/Blender/FFmpeg | Repository kini berada di org `OpenMontageInc`; sejumlah internal links/discussion masih memakai owner lama `calesthio`. README terkini menyatakan AGPL-3.0. Requirement Node yang dicantumkan ialah 22.23.4+, 24.22.1+, atau 26.12.1+; Node PC yang tercatat (24.18.0) belum memenuhi minimum terbaru pada jalur 24.x. Belum ada klaim dukungan OpenCode eksplisit; jangan dipilih sebelum upgrade Node dan audit AGPL/provider. |
| [`Orkas-AI/Orkas-VideoStudio`](https://github.com/Orkas-AI/Orkas-VideoStudio) | AI video editor untuk coding agent: footage, motion graphics, narration, captions, checked MP4 | HyperFrames 0.7.60 yang dipin + FFmpeg lokal | MIT. Membutuhkan Node ≥22 dan FFmpeg/FFprobe. Generasi gambar/video/speech bersifat opt-in dengan provider pengguna |
| [`kaomei/stickman-video-director`](https://github.com/kaomei/stickman-video-director) | Stickman faceless YouTube/Shorts/TikTok, banyak style, voiceover/captions/SFX | Code Engine Python/Canvas + opsi Model Engine | MIT terverifikasi. README multibahasa; dukungan Bahasa Indonesia pada UI/voice harus diuji, bukan diasumsikan |

### 6.1 Katalog skill iart yang direncanakan masuk lab secara selektif

Repository utama sudah memuat 10 core skills dan mengindeks 19 pack. Pack yang relevan:

1. `tiktok-video-skills`
2. `text-message-video-skills`
3. `youtube-video-skills`
4. `ecommerce-video-skills`
5. `ad-video-skills`
6. `data-animation-skills`
7. `explainer-video-skills`
8. `map-animation-skills`
9. `web-animation-skills`
10. `motion-design-skills`
11. `kinetic-typography-skills`
12. `freelance-motion-skills`
13. `webgl-animation-skills`
14. `manim-skills`
15. `generative-illustration-skills`
16. `javascript-animation-skills`
17. `lower-thirds-skills`
18. `b-roll-skills`
19. `talking-head-skills`

Core skills di repo utama yang tercatat:

- `explainer-video`
- `repo-launch-video`
- `chart-animation`
- `animated-infographic`
- `talking-head-b-roll`
- `remotion-video`
- `javascript-animation`
- `lower-thirds`
- `motion-art-direction`
- `animation-principles`

Keputusan lab: **jangan install 56 skill sekaligus**. Instalasi massal membuat trigger bertabrakan, sulit diaudit, dan hasil tidak dapat dibandingkan. Pilih maksimal 1–2 pack untuk satu smoke test.

### 6.2 Contoh prioritas skill spesifik: `cartoon-audio-short`

Lampiran pengguna memiliki frontmatter `name: cartoon-audio-short`. Penelusuran menemukan repository yang paling sesuai: [`Saurav2575/cartoon-audio-short`](https://github.com/Saurav2575/cartoon-audio-short). Isinya lebih dekat ke **skill produksi kartun tertentu yang lengkap**, bukan sekadar effect pack.

| Aspek | Yang ditentukan skill |
|---|---|
| Gaya visual | Bean-head/toon-card 2D di dunia 3D berwarna, outline tinta, tekstur painted, DOF, kamera bergerak |
| Alur | 10 ide → pilih cerita → naskah → voice-over final → shot plan → render → contact sheet/QA → MP4 |
| Rasio/durasi | Vertikal 9:16, 1080×1920, 30 fps; default 20–30 s, 45–60 s diizinkan dalam lampiran |
| Sync | Voice-over tidak diubah; word/phrase timing dibuat dari script+audio, visual reaction menempel pada kata |
| Audio | Musik/SFX sintetis, target mix berdasarkan voice level, loudness normalisasi dan limiter |
| Engine di repo yang cocok | Custom Three.js/WebGL + headless Chromium/Playwright + FFmpeg — **bukan HyperFrames atau Remotion sebagai renderer utamanya** |
| Kebutuhan yang disebut upstream | Node 20+ pada README; `setup.sh` yang diperiksa meminta Node 22.6+ untuk type stripping, Python + NumPy/Pillow, Playwright Chromium, FFmpeg |
| OpenCode/Windows | README menyebut Google Antigravity, Claude Code, Cursor/custom LLM; **OpenCode dan PowerShell tidak dinyatakan sebagai jalur yang sudah diuji**. `setup.sh` adalah Bash |
| Lisensi | README repo mengklaim MIT, tetapi root `LICENSE` tidak ditemukan saat pengecekan. Perlakukan klaim lisensi sebagai perlu konfirmasi/arsipkan README dan minta LICENSE jelas sebelum redistribusi atau penggunaan komersial |

**Temuan terhadap lampiran ini:** folder `C:\Users\ALFA\Downloads\Tempat skill\video\skill untuk buat video lucu` yang tersedia hanya berisi `SKILL.md`; subfolder `kit/` **tidak ikut dilampirkan**. Sementara README GitHub menyatakan `kit/` berisi engine, tools, vendor, dan worked example. Jadi SKILL.md yang ada sekarang memberi instruksi, tetapi belum runnable sebagai paket lokal.

**Perbedaan versi yang perlu disadari:** SKILL.md lampiran mengatakan tidak ada caption kecuali diminta dan Stage 3 meminta English. SKILL.md pada repo GitHub yang diperiksa mengharuskan kinetic captions dan tidak menyatakan aturan persis sama. Sebelum mengadopsi, pilih satu versi sebagai source of truth; untuk penggunaan Indonesia, ubah dan uji bahasa naskah, ASR/alignment, font, ejaan, serta caption—jangan gabungkan dua versi secara otomatis.

#### Dibandingkan dengan skill yang sudah ada

| Skill | Mirip di bagian | Beda utama |
|---|---|---|
| **BBU Stickman Lite** (lampiran sebelumnya) | Audio menjadi acuan, cerita karakter, SFX sinkron, video vertikal | Stickman 2D Canvas, 3 layer background, maks. 6 scene/20 s/720×1280; jauh lebih sederhana dan langsung direkam lewat browser |
| **`cartoon-audio-short`** ini | Character story, voice-over lock, audio/sfx, konten vertikal | Custom renderer 3D WebGL yang jauh lebih sinematik, detail props/camera/lighting dan render frame-by-frame |
| [`mromidev/claude-animated-shorts`](https://github.com/mromidev/claude-animated-shorts) | Gaya 2D character di dunia painted 3D, bean-head, ink, DOF, camera glide, synthetic sound | Repo lengkapnya menggunakan **Three.js di dalam Remotion**, target 55–70 s, menyediakan template/reference tersendiri; bukan file skill yang sama. README menyebut MIT untuk code/docs tetapi reference frames hanya untuk style study |
| **idea-to-motion** | Prompt→story/script/voice/style→MP4, musik/SFX/captions, QA | Skill general purpose dengan 14 styles dan 16 genres, bukan hanya gaya bean-head 3D; Kokoro yang didokumentasikan tidak mencakup Bahasa Indonesia |

#### Keputusan awal untuk skill ini

1. Masukkan ke katalog sebagai `cartoon-audio-short / bean-head 3D narrated story` dengan status **candidate — kit belum tersedia di lampiran**.
2. Sebelum testing, unduh repo canonical ke `skills/lab/inbox/`, pin commit, audit setup/scripts/vendor; jangan langsung masuk `approved/`.
3. Pilih apakah engine-nya tetap custom Three.js renderer, atau buat adapter/port HyperFrames/Remotion. Versi custom yang ada tidak boleh diberi label “HyperFrames skill” tanpa port yang benar-benar dibuat dan diuji.
4. Ganti instruksi macOS/Linux seperti `find / ...` dan `bash setup.sh` dengan langkah Windows/OpenCode yang aman; atau gunakan Git Bash/WSL dengan sadar.
5. Uji satu video pendek terlebih dahulu. Repo upstream menyebut SwiftShader CPU bisa memakan sekitar 3–10 detik per frame; pada 1080×1920/30 fps, render penuh bisa lama. Catat performa pada Ryzen 3 3100/12 GB RAM sebelum memilih durasi 60 s sebagai preset default.
6. Buat profil Bahasa Indonesia terpisah: script natural, timing manual/ASR yang diperiksa, font yang mendukung aksara, dan caption opsional/mandatory sesuai versi skill yang dipilih.

**Kesimpulan:** ya, ini jenis skill spesifik yang menjadi prioritas framework. Ia bukan duplikat dari HyperFrames/Remotion dan bukan sekadar recipe. Ia adalah satu workflow/style beserta renderer custom; kita perlu memutuskan apakah mempertahankan backend custom atau memporting tampilannya ke engine bersama.

### 6.3 Cara menghitung katalog — jangan menjumlahkan angka yang berbeda jenis

Angka katalog yang ditemukan merujuk pada artefak berbeda. Hitung **skill produksi** hanya jika ada unit yang benar-benar bisa dipilih sebagai workflow/style dengan instruksi tersendiri; jangan menyamakan satu skill router, satu contoh render, satu shot card, dan satu komponen.

| Sumber dan angka yang dipublikasikan | Yang sebenarnya dihitung | Kategori yang benar | Implikasi untuk katalog kita |
|---|---|---|---|
| HyperFrames Catalog: **456** pada snapshot riset (210 blocks, 238 components, 8 examples) | Block, komponen, contoh composition | Registry assets, bukan skill | Berguna untuk merakit scene; tidak dihitung sebagai 456 gaya/workflow |
| Motionboard: **120** | Shot/transition recipes HTML+GSAP | Shot recipe | Satu recipe dapat dipakai oleh beberapa skill; bukan 120 skill lengkap |
| iArt `motion-skills`: **56+** entri yang diiklankan di 19 packs; README juga mencantumkan 10 core skills terpisah | Skill folder lintas pack/engine, sesuai indeks upstream | Kumpulan skill dan subskill | Angka paling dekat dengan hitungan skill, tetapi jangan otomatis menjumlahkan 56+ dan 10 tanpa memeriksa overlap; perlu deduplikasi dan audit per pack |
| `claude-animation-skills`: **15** nama style/slash skills di README saat diperiksa | Style entries, dengan paket quick skills dan beberapa workflow explainer yang lebih lengkap | Campuran skill/style workflow | Sebagian share kit/engine; 15 tidak berarti 15 renderer atau 15 render lokal lulus |
| `motion-design-skills`: **5** | Lima `SKILL.md` spesifik, masing-masing menunjukkan satu style yang sama-sama dibuat dari brief uji | Skill produksi style-spesifik | Hitungan bersih untuk batch bake-off HyperFrames: toy 3D, kinetic type, hand-drawn cartoon, system diagram, data story |
| `carl-motion`: **29** | 29 kartu style/prompt dengan contoh; source scene disertakan untuk **20** style | Katalog style + prompt/scene templates + satu skill router | Jangan catat 29 sebagai 29 skill mandiri. 20 memiliki source engine yang disediakan repo, bukan berarti seluruh pipeline produksi sudah teruji di mesin kita |
| `pulupulu-motion`: **57** | 57 art-direction recipes di dalam satu skill komprehensif | Satu skill/router dengan banyak style recipes | Hitung sebagai satu workflow produksi ditambah 57 recipe gaya, bukan 57 skill |
| `motion-tools-and-skills`: banyak folder skill, tiap folder dijelaskan sebagai paket `SKILL.md` + references/scripts/templates dan LICENSE | Agregasi banyak upstream skill dengan lisensi/engine beragam | Koleksi skill lengkap (per folder), bukan satu skill | Gunakan sebagai indeks dan audit satu folder/source pada satu waktu; jangan clone/install keseluruhan koleksi secara otomatis |

**Aturan angka untuk UI:** tampilkan terpisah, misalnya `[N] skill produksi terdaftar · [M] style pack · 57 recipe gaya · 120 shot recipe · 456 komponen/blocks`—jangan gabungkan menjadi satu hitungan “skill”. Angka “terdaftar”, “punya source kit”, “Windows/OpenCode diperiksa”, “smoke-pass”, dan “approved” juga harus berupa kolom/status berbeda. Pada dokumen ini belum ada satu pun kandidat baru di bawah yang berstatus render-verified.

### 6.4 Katalog kandidat style-specific yang diperiksa 19 Desember 2026

Pemeriksaan ini membaca README/SKILL dan LICENSE upstream yang relevan; repository tidak di-clone, dipasang, atau dirender. “Kit tersedia” berarti struktur dan artefak disebut/ditautkan oleh sumber, bukan bukti bahwa dependency vendor atau semua aset runtime telah tersimpan. Semua entri di bawah berstatus **U — kandidat uji**, bukan approved.

| Kandidat | Kategori dan gaya yang benar-benar ditawarkan | Engine / bentuk kit | Lisensi yang terlihat | Windows / OpenCode | Penilaian awal |
|---|---|---|---|---|---|
| [`PHANTOMTONYT/motion-design-skills`](https://github.com/PHANTOMTONYT/motion-design-skills) | **5 skill style mandiri:** 3D toy character, kinetic typography, hand-drawn cartoon, system diagram, data-story charts | HyperFrames + GSAP/SVG; setiap style punya `SKILL.md` dengan starter code, aturan visual, beat/read sheet, QA dan contoh video. Bukan renderer terpisah | MIT; root LICENSE terbaca. Asset external seperti font Google perlu dicatat per proyek | README mensyaratkan Node 22+, FFmpeg, HyperFrames; tidak menyatakan Windows atau OpenCode telah diuji. Skill dapat dibaca/dicoba manual, tetapi lokal belum diuji | **Prioritas bake-off awal** karena 5 output/style jelas, satu engine bersama, dan scope yang mudah dibandingkan. Mulai dari hand-drawn atau system-diagram sebelum 3D toy |
| [`artemnovitckii/claude-animation-skills`](https://github.com/artemnovitckii/claude-animation-skills) | **15 nama style**: PS2, Sims, Roblox, Anthropic-style launch film, Vox collage, low-poly, Minecraft, Zach D. Films-style 3D, Kurzgesagt-style vector, Dan Koe-style line art, stick-figure, map-route, breakdown, graph, minimalistic graphics | Quick styles memakai HyperFrames + GSAP/Three.js dan `build.py`; `/stick-figure` serta `/zach-3d-films` memiliki engine/workflow explainer sendiri. README menyebut `skills/<name>/SKILL.md`, `kit/`, engines, voice/timing tools, templates dan worked examples. Sebagian model/voice diunduh saat setup, bukan bundled | MIT; root LICENSE terbaca. README menyatakan tidak berafiliasi dengan nama/brand yang dirujuk; tetap gunakan desain/aset original | README: kebutuhan umum macOS/Linux; satu `/zach-d-films` memiliki setup PowerShell dan `/stick-figure`/Zach pernah dijalankan via Git Bash; style lain mostly hanya macOS/Linux. OpenCode tidak diklaim; instalasi resminya menargetkan Claude Code/plugin | **Kandidat bernilai tinggi untuk style variety**, tetapi jangan jalankan `install.sh` dulu. Pilih satu skill, pin commit, baca script, dan uji port/PowerShell di sandbox |
| [`Cele-san/vox-style-animation`](https://github.com/Cele-san/vox-style-animation) | **Satu editorial paper-collage style pack**: cream paper, halftone, ink typography, highlighter, annotation, paper slap-in; juga metode membuat pack gaya sendiri | HyperFrames; paket punya `SKILL.md`, references, CSS tokens, starter composition yang dapat dirender, scripts pembuat aset, dan worked example. Ini pack style di atas HyperFrames, bukan renderer sendiri | MIT; root LICENSE terbaca. Aset/font pihak ketiga tetap perlu metadata masing-masing | Tidak ada klaim test Windows/OpenCode yang eksplisit. README memberi install via `npx skills`; starter berbasis HTML/HyperFrames dan dapat dicoba manual setelah engine lolos | **Prioritas untuk `T19` editorial collage**, tetapi “mirip Vox” harus berarti belajar bahasa visual, bukan memakai logo/footage/identitas Vox |
| [`Alucard0x1/pulupulu-motion`](https://github.com/Alucard0x1/pulupulu-motion) | **Satu workflow produksi lengkap** dengan 57 art-direction recipes; juga explainer, data stories, launch films, type-led films, narration, dan point-to-edit revisions | Skill punya `SKILL.md`, references, scripts, QA gates, TTS tools; membutuhkan CLI renderer terpisah `huashu-motion`/`om`, Chrome, FFmpeg, Python. Supports DeepSeek TTS berbayar sebagai opsi; local voice tersedia menurut README. Bukan HyperFrames/Remotion skill | MIT; README menunjuk LICENSE. Third-party notices menyebut pengecualian aset/karakter tertentu; renderer adalah proyek terpisah dengan lisensinya sendiri | README memberi instruksi PowerShell untuk prasyarat Windows dan generic “anything else” untuk agent yang bisa membaca file/menjalankan command; OpenCode tidak disebut sebagai jalur diuji. Dukungan shell/render tetap perlu smoke test lokal | **Kandidat untuk evaluasi workflow lengkap dan Bahasa Indonesia**, bukan untuk menambah 57 skill. Audit biaya/API, renderer, dan pengecualian aset sebelum uji |
| [`LearnPrompt/carl-motion`](https://github.com/LearnPrompt/carl-motion) | **29 style cards** (contoh, prompt, failure notes); **20** menyediakan source code scene render yang disertakan; satu skill mengarahkan pemilihan style dan menjalankan resolver/gates | Campuran Python/OpenCV/Pillow, Blender, Node/Canvas/Chrome; setiap scene engine source-included punya render contract dan doctor. Lima style lain hanya link/source prompt upstream menurut README | MIT untuk kode/prompt/render buatan repo; beberapa preview berasal dari pihak ketiga CC BY 4.0; material upstream memiliki lisensi berbeda dan perlu ikuti halaman style | README menargetkan Claude Code/Codex/“other coding agents” dan `npx skills`; tidak ada bukti Windows/OpenCode smoke test. Requirement beragam per scene (Python, OpenCV, Blender, Node) | **Gunakan sebagai galeri/style research dan pilih source-included styles saja**. Jangan masukkan semua 29 sebagai skill teruji atau menganggap semua demo boleh didistribusikan |
| [`VisualxIntelligence/motion-tools-and-skills`](https://github.com/VisualxIntelligence/motion-tools-and-skills) | Koleksi lintas jenis; README menyebut tiap folder `skills/` sebagai skill lengkap dengan `SKILL.md`, references, scripts/templates, NOTES, dan upstream license | Beragam: HyperFrames, Remotion, HTML/GSAP, p5.js, Three.js, Blender dan lainnya. Setiap skill mempunyai requirements dan sumber tersendiri | **Tidak ada satu lisensi koleksi**; salinan mempertahankan upstream LICENSE masing-masing. Audit sumber per folder wajib | README memberi prosedur copy folder Windows untuk host Claude, namun mencatat scaffold `new_project.sh` memerlukan WSL atau penyalinan manual. Tidak ditemukan klaim bahwa semua skill diuji di OpenCode | **Sumber penemuan dan shortlist**, bukan paket instalasi. Ambil hanya folder yang memenuhi kebutuhan style dan lulus audit; jumlah folder koleksi tidak dipakai sebagai angka skill framework yang approved |

#### Urutan seleksi dan rencana uji

1. **Batch HyperFrames konsisten:** uji lima skill `motion-design-skills` satu per satu dengan brief standar S1/S2, Node+FFmpeg lokal, tanpa instalasi global. Catat visual, runtime, akses network, lisensi dan kemudahan revisi.
2. **Tambah dua style pack bernilai tinggi:** `vox-style-animation` untuk editorial collage dan satu skill spesifik dari `claude-animation-skills` (misalnya `map-route` atau `stick-figure`); port/adapt setup Windows terlebih dahulu bila diperlukan.
3. **Evaluasi workflow lengkap terpisah:** uji `pulupulu-motion` hanya setelah renderer `huashu-motion` dan status API/biaya disetujui; bandingkan kemampuan Indonesia, alignment, edit bertimestamp, dan QA dengan jalur HyperFrames.
4. **Jadikan `carl-motion` serta `motion-tools-and-skills` sumber discovery:** pilih style yang ada source dan dependency-nya cocok. Jangan mengimpor preview/artifact berlisensi pihak ketiga secara otomatis.
5. Untuk setiap kandidat, rekam: `source_url`, `pinned_commit`, kategori artefak, style spesifik, engine/version, LICENSE/NOTICE, status aset, Windows/OpenCode aktual, API/network/cost, apakah full kit tersedia, smoke prompt, output, dan keputusan.

**Belum disetujui:** seluruh kandidat di tabel. Daftar README/release/license dapat berubah; ulangi pemeriksaan saat akan mengambil source. Tujuan katalog ialah menyaring kandidat menjadi daftar **skill yang dapat dipilih**, bukan mengklaim bahwa semua angka upstream sudah terpasang atau lulus uji.

---

## 7. Skill lampiran: BBU Stickman Lite

File lampiran pengguna adalah `SKILL.md` untuk **`bbu-stickman-lite`**.

### 7.1 Isi spesifikasinya

Skill tersebut mendefinisikan pipeline 4 tahap:

1. Menu judul cerita dan pilihan bahasa narasi.
2. Naskah 15–20 detik, sekitar 40–50 kata Indonesia atau 45–55 kata Inggris.
3. Pembuatan motion graphic otomatis setelah voice-over diunggah.
4. Preview player 9:16 lalu Record & Export MP4.

Batasan Lite:

- maksimal 20 detik;
- 720 × 1280;
- maksimal 6 scene;
- maksimal 3 lapis latar;
- watermark kecil “BBU Lite”;
- 1 gaya karakter.

Standar visualnya cukup rinci:

- stickman rig bersendi, bukan gambar statis yang digeser;
- satu aksi utama per scene;
- idle motion berupa napas dan kedip;
- latar minimal 3 lapis parallax;
- lokasi harus terbaca dalam 1 detik;
- teks besar berada di safe area;
- transisi sinkron dengan audio.

Standar teknisnya:

- `voiceEl.currentTime` sebagai master clock;
- `requestAnimationFrame` untuk render preview;
- larangan `setTimeout`/`setInterval` sebagai timing animasi;
- Web Audio graph tunggal: narasi, musik, dan SFX ke master gain, limiter, speaker, serta `MediaStreamDestination`;
- SFX dari filtered noise dengan envelope;
- headroom narasi sekitar −3 dB, SFX −16 dB, musik −22 dB;
- ducking musik saat narasi;
- recording memakai `canvas.captureStream(30)` dan audio graph yang sama;
- MP4 bila browser mendukung, jika tidak WebM lalu konversi.

### 7.2 Status dalam framework

Skill lampiran ini **bukan repository runnable yang lengkap**. Isinya adalah spesifikasi/instruksi dan potongan kode penting, bukan aplikasi player/export yang dapat langsung dijalankan.

Karena itu posisinya direncanakan sebagai:

```text
skills/production/bbu-stickman-lite-frame/
├── SPEC.md                    ← salinan/adaptasi spesifikasi lampiran
├── prompts/                   ← test prompts Tahap 1 dan 2
├── web/                       ← player Canvas yang dibangun dari spesifikasi
│   ├── index.html
│   ├── app.js
│   └── styles.css
├── scenes/
│   ├── rig-stickman.js
│   ├── backgrounds.js
│   └── sfx.js
├── evals/
└── README.md
```

Adaptasi yang diperlukan sebelum menjadi bagian framework:

1. Pisahkan **workflow percakapan** dari **aplikasi web**. OpenCode tidak harus meniru seluruh menu chat jika player lokal sudah dibangun.
2. Tambahkan mode deterministic export melalui HyperFrames/Remotion agar hasil tidak bergantung pada perekaman real-time browser.
3. Export timing scene dan word timing ke JSON bersama.
4. Tanpa watermark (keputusan pengguna 19 Des 2026): label “BBU Lite” pada spesifikasi lampiran tidak dipakai pada build custom.
5. Tambahkan test audio Bahasa Indonesia dan caption positioning untuk safe area TikTok/Shorts/Reels.
6. Jangan menghapus batas “visual storytelling” BBU: tidak ada gore, ujaran kebencian, atau penggambaran tidak hormat terhadap tokoh nyata.

Recipe turunan dari skill ini masuk kategori **character explainer 15–20 detik** pada katalog 60 konsep di Bagian 12.

---

## 8. Pipeline audio dan voice-over Bahasa Indonesia

Bagian ini krusial karena banyak skill komunitas yang ditulis untuk Inggris. Judul skill yang menyebut “voice-over” tidak otomatis berarti mendukung Bahasa Indonesia dengan baik.

### 8.1 Strategi berlapis

| Tier | Metode | Status | Kapan dipakai |
|---|---|---|---|
| Tier 0 | Voice-over rekaman pengguna + ASR word timestamps | Jalur paling aman untuk kualitas dan hak suara | Video final Bahasa Indonesia tahap awal |
| Tier 1 | Piper lokal, suara `id_ID` bila lisensinya lulus audit | Ringan dan offline | Prototipe narasi Indonesia cepat |
| Tier 2 | VoxCPM2 lokal | Kualitas multilingual lebih tinggi, tetapi berat | Eksperimen lanjutan setelah hardware/Python terverifikasi |
| Tier 3 | Edge TTS online | Suara Indonesia tersedia, tetapi merupakan layanan online tidak resmi untuk jalur UI Edge | **Disetujui pengguna untuk prototipe (19 Des 2026)**; tandai “online” di UI dan jangan jadikan ketergantungan final sebelum jalur lokal lulus |
| Tier opsional | ElevenLabs/Gemini/Fish Audio/MiniMax/dsb. | Berbayar atau memerlukan API key | Hanya bila pengguna menyetujui biaya/provider |

### 8.2 Kandidat TTS

| Kandidat | URL | Dukungan Indonesia | Lisensi/catatan |
|---|---|---|---|
| **VoxCPM2** | https://github.com/OpenBMB/VoxCPM | README resmi mencantumkan Indonesian di antara 30 bahasa | Apache-2.0 untuk kode dan weights menurut README/LICENSE. Model 2B; dokumentasi menyebut sekitar 8 GB VRAM. Requirements Python ≥3.10 dan <3.13, PyTorch ≥2.5, CUDA ≥12. Ada opsi timestamp stable-ts. Risiko stabilitas teks panjang disebut komunitas; chunking per kalimat harus menjadi default |
| **Piper + suara `id_ID-news_tts-medium`** | https://github.com/OHF-Voice/piper1-gpl dan https://github.com/rhasspy/piper-voices | Model suara Indonesia ditemukan pada katalog suara | Engine lama/current lineage harus dibedakan. **Lisensi dataset suara Indonesia belum dianggap beres**: riset menemukan perdebatan bahwa model card/data card tidak konsisten. Audit dataset, model card, dan file `.onnx.json` sebelum dipakai komersial |
| **Kokoro** | https://github.com/hexgrad/kokoro | Daftar upstream yang diperiksa tidak mencakup Indonesia | Apache-2.0 untuk model/library terkait. Cocok untuk Inggris dan beberapa bahasa lain, bukan solusi narasi Indonesia |
| **Edge TTS** | https://github.com/rany2/edge-tts | Memuat voice `id-ID-ArdiNeural`, `id-ID-GadisNeural`, dan varian regional lain menurut katalog voice | Online, bukan model lokal. Status ketentuan penggunaan layanan harus ditinjau; jangan sebut “offline” |
| **Coqui XTTS v2** | https://huggingface.co/coqui/XTTS-v2 | 17 bahasa resmi; Indonesia **tidak** termasuk | Bobot CPML/nonkomersial. Jangan adopsi untuk kebutuhan ini |
| **Wikidepia Indonesian TTS** | https://github.com/Wikidepia/indonesian-tts | Model Indonesia berbasis Coqui lama | README menyatakan **do not use for commercial purposes** dan data mencakup sampel Azure TTS. Arsip riset saja |
| **Qwen3-TTS** | https://github.com/QwenLM/Qwen3-TTS | Daftar resmi 10 bahasa tidak mencakup Indonesia | Ada fine-tune komunitas Indonesia di Hugging Face, tetapi asal-usul data, lisensi, dan kualitasnya harus diaudit terpisah |
| **CosyVoice** | https://github.com/FunAudioLLM/CosyVoice | Tokenizer/langkah riset tidak cukup untuk mengklaim dukungan generasi Indonesia yang stabil | Jangan masuk tier awal hanya karena tokenizer mengenal token `id` |
| **F5-TTS** | https://github.com/SWivid/F5-TTS | Model base resmi bukan solusi Indonesia siap pakai | Ada fine-tune komunitas, tetapi lisensi beberapa checkpoint/base dibatasi nonkomersial. Audit per checkpoint |
| **MOSS-TTS** | https://github.com/OpenMOSS/MOSS-TTS | Daftar 31 bahasa yang diperiksa memuat Malay `ms`, bukan Indonesian `id` | Jangan menyamakan Malay dengan Bahasa Indonesia |

### 8.3 Word-level alignment/caption

| Kandidat | URL | Lisensi/status | Fungsi |
|---|---|---|---|
| **whisper.cpp** | https://github.com/ggml-org/whisper.cpp | MIT | ASR lokal/CPU/GPU, word timestamps eksperimental dengan `--max-len 1`, VAD, Windows support |
| **faster-whisper** | https://github.com/SYSTRAN/faster-whisper | MIT | Word timestamps, VAD, batching, CPU int8/GPU; Python 3.9+ |
| **WhisperX** | https://github.com/m-bain/whisperX | Audit LICENSE saat adopsi | Word-level timestamps akurat dan diarization |
| **stable-ts** | https://github.com/jianfch/stable-ts | MIT menurut README; development paused indefinitely | Timestamp stabil, alignment teks yang sudah diketahui, regrouping, SRT/VTT/ASS |
| **Silero VAD** | https://github.com/snakers4/silero-vad | Audit saat adopsi | Deteksi speech/silence untuk segmentasi |

Format bersama yang direncanakan:

```json
{
  "language": "id",
  "duration_sec": 18.42,
  "segments": [
    {
      "id": "s01",
      "start_sec": 0.00,
      "end_sec": 3.10,
      "text": "Hook satu kalimat.",
      "words": [
        { "word": "Hook", "start_sec": 0.08, "end_sec": 0.31 },
        { "word": "satu", "start_sec": 0.33, "end_sec": 0.55 }
      ],
      "visual_cue": "pop-title",
      "sfx_cue": "whoosh-soft"
    }
  ]
}
```

Pipeline audio final harus memeriksa:

- durasi audio vs durasi video;
- tidak ada silence panjang yang tidak disengaja;
- loudness terukur dengan FFmpeg `loudnorm` atau analyzer yang dipilih;
- tidak ada clipping;
- musik turun saat voice-over;
- SFX tidak menutupi kata penting;
- teks tidak keluar dari safe area 9:16.

### 8.4 Musik dan SFX prosedural

Kandidat pendukung:

| Kandidat | URL | Lisensi | Peran |
|---|---|---|---|
| Tone.js | https://github.com/Tonejs/Tone.js | MIT | Transport, synth, efek, scheduling Web Audio |
| Meyda | https://github.com/meyda/meyda | MIT | Ekstraksi fitur audio untuk visual yang bereaksi pada musik |
| librosa | https://github.com/librosa/librosa | ISC | Beat/onset/energy analysis offline |
| Web Audio API bawaan browser | — | Platform browser | SFX BBU-style, ducking, limiter, recording graph |

Musik dari katalog skill, Freesound, atau library proyek tidak otomatis bebas komersial. Setiap track disimpan dengan metadata sumber, lisensi, tanggal akses, dan kredit yang diperlukan.

---

## 9. Keamanan skill, lisensi, dan supply chain

Skill adalah instruksi/code yang dapat menjalankan shell commands. Karena itu seluruh skill pihak ketiga harus melewati quarantine.

### 9.1 Tools pendukung

| Tool | URL | Lisensi | Peran |
|---|---|---|---|
| NVIDIA SkillSpector | https://github.com/NVIDIA/SkillSpector | Apache-2.0 | Static scan skill/MCP: prompt injection, exfiltration, supply chain, dangerous code, MCP risks. Mendukung output JSON/Markdown/SARIF dan integrasi OpenCode menurut upstream |
| OSV-Scanner | https://github.com/google/osv-scanner | Apache-2.0 | Memeriksa CVE pada dependencies |
| skills CLI | https://github.com/vercel-labs/skills | MIT | Menginstall/list skill lintas agent secara terkendali |
| Agent Skills spec | https://github.com/agentskills/agentskills | Apache-2.0 | Standar `SKILL.md` yang dipakai banyak repo |

SkillSpector membutuhkan Python modern; upstream merekomendasikan Python 3.12/3.13 untuk wheel yang tersedia. Jangan memakai LLM analyzer berbayar sebelum static scan dan review manual selesai.

### 9.2 Gerbang sebelum skill boleh dijalankan

Setiap kandidat wajib mempunyai kartu berikut:

```yaml
id: motionboard
source_url: https://github.com/krisyangdev/motionboard
pinned_commit: TODO-DIISI-SAAT-CLONE
engine: hyperframes
license_expression: MIT
license_files_reviewed: [LICENSE, NOTICE]
network_required: [jika ada]
credentials_required: [jika ada]
paid_services_possible: true_or_false
install_command_reviewed: "..."
scripts_reviewed: [...]
status: quarantine | audited | smoke-pass | approved | rejected
test_brief: projects/_smoke/briefs/...
render_output: ...
qa_report: ...
reviewer_notes: ...
```

Aturan lab:

1. Clone ke `skills/lab/inbox/`, jangan langsung ke profil global.
2. Baca `SKILL.md`, `README`, semua script, `package.json`, hooks, dan setup commands.
3. Periksa LICENSE, NOTICE, THIRD_PARTY, dan lisensi aset secara terpisah.
4. Jalankan static security scan tanpa LLM terlebih dahulu bila tool tersedia.
5. Jalankan di folder proyek contoh yang terisolasi, bukan di root workspace.
6. Jangan menjalankan `curl | bash`, installer global `postinstall` yang tidak terbaca, atau command yang meminta token tanpa persetujuan eksplisit.
7. Simpan commit hash hasil clone. Update dilakukan dengan meninjau diff commit baru, bukan auto-pull diam-diam.
8. Skill approved dipin per proyek. Perubahan upstream tidak otomatis masuk.
9. Pisahkan kredensial API ke environment variabel; jangan menulis key ke `.md`, JSON proyek, atau git.
10. Aset merek/logo/font/musik/foto/video disave dengan atribusi dan lisensinya masing-masing.

---

## 10. Struktur folder project yang direncanakan

Rancangan ini memakai monorepo untuk UI, worker, dan package bersama; setiap renderer tetap menjadi runtime mandiri agar versi/dependency tidak saling mengganggu.

```text
MY-DESK-VIDEO/
├── README.md
├── PLANNING_FRAMEWORK_MOTION_GRAPHICS.md
├── package.json                    # scripts root, tidak menampung dependency renderer
├── pnpm-workspace.yaml              # hanya apps/* dan packages/*
├── pnpm-lock.yaml                   # dependency control plane/shared packages
├── turbo.json                       # task graph/cache untuk lint, test, build
├── tsconfig.base.json
├── .node-version                    # pin Node LTS yang kompatibel saat implementasi
├── .gitignore
├── .env.example                     # nama variabel saja, tanpa secret
├── renovate.json                    # usulan update dependency melalui PR
│
├── apps/
│   ├── motion-desk/                 # Next.js stable + React + TypeScript; UI/control plane
│   └── local-worker/                 # Node.js TypeScript API lokal; allowlist operasi render/inspect/cancel
│
├── packages/                        # reusable packages dalam workspace pnpm
│   ├── contracts/                    # schema/types brief, project, timeline, selection manifest
│   ├── catalog-resolver/             # baca manifests, pilih kombinasi dan cek compatibility
│   ├── project-core/                 # create/open/save/import/export project
│   └── media-qa/                     # wrapper ffprobe, contact sheet dan laporan QA
│
├── runtimes/                         # DI LUAR pnpm workspace; isolasi package + lockfile sendiri
│   ├── hyperframes/                  # project template/compositions dan HyperFrames CLI pinned
│   ├── remotion/                     # project template/compositions dan Remotion pinned
│   └── threejs-playwright-ffmpeg/    # runtime umum berbasis Three.js; bukan skill atau style tertentu
│
├── skills/
│   ├── router/motion-router/         # satu entry point untuk membaca brief dan memilih paket
│   ├── production/                   # workflow produksi yang benar-benar merupakan agent skills
│   │   └── cartoon-audio-short/
│   ├── style-packs/                  # visual bible; tidak otomatis dianggap skills
│   │   └── bean-head-in-painted-3d-world/
│   │       └── adapters/threejs/     # scene/visual mapping khusus gaya ke engine Three.js
│   ├── character-systems/            # rig/pose/ekspresi/asset original atau berlisensi
│   ├── engine-guides/                # instruksi agent untuk memakai backend tertentu
│   ├── audio-profiles/               # kebijakan/config bahasa, VO, caption, alignment, mix
│   └── lab/
│       ├── candidates.yaml           # pointer/metadata kandidat; bukan source aktif
│       └── inbox/                    # payload clone lokal, default gitignored
│
├── recipes/
│   ├── schemas/                      # brief/timing/storyboard/recipe/edit-request
│   ├── scenes/                       # shot-level recipe reusable lintas project
│   ├── components/                   # komponen visual reusable
│   └── adapters/                     # implementasi recipe per engine
│
├── catalog/
│   ├── schemas/                      # schema untuk skill/style/engine/asset manifests
│   ├── compatibility.yaml            # kombinasi yang diizinkan/statusnya
│   └── generated/                    # index untuk UI; hasil build, bukan source of truth
│
├── project-templates/                # starter project, bukan output pengguna
├── assets/
│   ├── approved/                     # hanya aset yang lisensi/atribusi jelas
│   └── licenses/                     # attribution dan metadata sumber tiap aset
├── scripts/                          # doctor, install checks, update/audit helpers
├── tools/
│   ├── bin/                           # optional portable FFmpeg/FFprobe
│   ├── audio-align/
│   ├── tts-id/
│   ├── contact-sheet/
│   └── skill-audit/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── smoke/
│   └── fixtures/
├── docs/
│   ├── ADRs/
│   ├── setup-windows.md
│   ├── rendering-policy.md
│   ├── audio-policy-id.md
│   ├── security-policy.md
│   └── style-intake.md
├── .github/workflows/                # CI, dependency/security checks
└── local-data/                       # gitignored; DB index, caches, logs, model metadata

Lokasi data project pengguna dikonfigurasi terpisah, contoh:
%LOCALAPPDATA%\\MY-DESK-VIDEO\\projects\\<project-id>\\
├── project.json                      # formatVersion, pilihan skill/style/engine dan versions
├── brief.json
├── selection.yaml                    # pilihan yang dikonfirmasi pengguna
├── script.md
├── timing.json
├── storyboard.json
├── edit-requests.json
├── media/                            # file milik pengguna, lokal kecuali diminta lain
├── src/                              # source composition yang editable
├── renders/                          # preview/final, tidak otomatis masuk Git
└── reports/                          # ffprobe, visual/audio QA, asset/license manifest
```

### 10.1 Aturan folder dan pembaruan

- `apps/motion-desk` menangani UI saja; `apps/local-worker` adalah satu-satunya jalur untuk operasi renderer yang di-allowlist. Worker listen pada `127.0.0.1`, memvalidasi path proyek, dan tidak menerima shell command bebas.
- **LLM API bukan dependency runtime wajib.** Motion Desk harus bisa membuat, membuka, mengedit, dan merender project dari pilihan/template/brief terstruktur secara lokal. Agent coding seperti Antigravity dipakai saat development untuk mengubah file repo; agent itu bukan bagian wajib dari aplikasi setelah dibangun. Fitur generasi narasi/ide berbasis model menjadi adapter opsional, nonaktif secara default, dan hanya berjalan setelah provider/biaya/network disetujui (detail di 10.4).
- `config/` menyimpan policy non-secret seperti `ai-policy.example.yaml`; `packages/ai-adapters` hanya dibuat bila adapter AI disetujui. Jangan menaruh token di kedua lokasi itu.
- Monorepo `pnpm` + Turborepo dipakai untuk UI dan package bersama. `runtimes/*` sengaja tidak masuk workspace dan masing-masing memiliki `package.json` serta lockfile sendiri; worker memanggil runtime sebagai proses terpisah.
- Gunakan rilis **stable**, bukan canary/preview, kecuali ada keputusan khusus. Pin versi tepat Node/package manager/dependency di file version dan lockfile. Pilih versi Node LTS yang memenuhi syarat semua engine yang benar-benar dipakai; jangan hard-code label `latest` ke setup.
- Dependency update diajukan sebagai PR (misalnya Renovate), lalu melewati lint, unit/integration, smoke render Windows dan QA. Versi engine tidak naik otomatis hanya karena ada versi baru.
- Registry memakai manifest versioned dan schema (`formatVersion`); update schema menggunakan migrasi/compatibility check. ID stabil tidak berubah hanya karena nama tampilan atau alias berubah.
- `skills/lab/inbox` dan source kandidat tidak menjadi target router produksi. Simpan pointer/commit di Git; clone mentah dan hasil render kandidat diabaikan `.gitignore` kecuali ada alasan/lisensi untuk menyimpannya.
- Project pengguna, media privat, credential, model besar, cache, database lokal, logs dan renders berada di lokasi data yang dikonfigurasi dan tidak masuk Git secara default.
- `assets/approved` hanya memuat aset yang izin/atribusi dan sumbernya tercatat di `assets/licenses`.
- CI menjalankan typecheck/lint/tests untuk workspace dan sekurangnya smoke check pada Windows. Runtime renderer diuji terpisah agar kegagalan satu engine tidak menghalangi update UI/engine lain.
- Reference video adalah bahan studi; jangan menyalin footage, musik, karakter, logo, voice, atau aset tanpa hak yang sesuai.

### 10.2 Pemisahan katalog agar satu skill tidak menjadi “folder campur aduk”

Folder yang dapat dipilih agent harus dibedakan menurut **tanggung jawab**, bukan sekadar nama gaya:

```text
skills/
├── router/motion-router/           # entry point agent; membaca brief lalu memilih komponen
├── production/                     # workflow video; status approval dicatat di manifest
├── style-packs/                    # visual bible/config/tokens
├── character-systems/              # rig, pose, ekspresi dan konsistensi karakter
├── engine-guides/                  # instruksi agent, bukan runtime renderer
├── audio-profiles/                 # aturan/config VO, bahasa, alignment, captions dan mix
├── lab/
│   ├── candidates.yaml             # metadata/pointer source kandidat
│   ├── inbox/                      # clone mentah lokal; gitignored secara default
│   └── reports/                    # scan, audit dan smoke test
└── registry/                       # indeks/version pins dibangun dari manifest paket

recipes/
├── schemas/                        # brief, timing, storyboard, revision request
├── scenes/                         # shot patterns reusable lintas project
├── components/                     # komponen visual reusable
└── adapters/                       # implementasi recipe per engine
```

Contoh isi tiap unit, agar peran dan perubahan dapat dilacak sendiri-sendiri:

```text
skills/production/cartoon-audio-short/
├── SKILL.md                         # langkah kerja agent dan kapan workflow dipilih
├── skill.yaml                       # ID, triggers, inputs/outputs, dependencies, status
├── references/                      # alur produksi, shot planning, QA
└── evals/                            # brief uji dan scorecard

skills/style-packs/bean-head-in-painted-3d-world/
├── STYLE.md                          # visual bible: bentuk, warna, tekstur, kamera, do/don't
├── style.yaml                        # aliases, compatible engine, ratios/duration, status
├── tokens/                           # warna, type, ukuran dan preset visual
├── examples/                         # contoh original yang haknya jelas
└── adapters/threejs/                 # scene/visual mapping khusus untuk runtime Three.js

skills/character-systems/bean-head-character-rig/
├── CHARACTER.md                      # anatomi stylized, pose, ekspresi, konsistensi
├── rig/                              # source karakter original
└── tests/                            # pose sheet dan pemeriksaan silhouette

runtimes/threejs-playwright-ffmpeg/
├── README.md                         # setup/requirements Windows dan kontrak waktu
├── package.json + lockfile           # dependency hanya untuk engine ini
└── adapter/                          # renderer adapter, tidak ditanam dalam style pack

recipes/scenes/character-hook/
├── recipe.yaml                       # input, timing, capability, engine adapters, QA
├── hyperframes/                      # hanya jika implementasi HyperFrames tersedia
└── threejs-playwright-ffmpeg/        # recipe adapter untuk runtime Three.js
```

Path contoh menunjukkan **bentuk yang direncanakan**, bukan file yang sudah dibuat atau diambil dari repo upstream. Source pihak ketiga tetap masuk `inbox/` dulu; versi hasil port/adaptasi disimpan terpisah dan atribusi/lisensinya ikut dicatat.

**Penting: daftar folder di atas adalah kategori artefak, bukan daftar “skill”.** Dalam pemakaian sehari-hari, `production skill` adalah skill utama yang dipilih/dipanggil agent untuk menjalankan workflow video. Style pack dapat berupa referensi/config/aset, bukan skill terpisah; character system biasanya source dan aturan rig; engine adalah program/runtime renderer; recipe adalah data/komponen/shot; audio profile adalah konfigurasi/policy. Beberapa kategori boleh memiliki `SKILL.md` pembantu (misalnya engine skill), tetapi itu tetap tidak membuat engine, recipe, dan audio profile semuanya menjadi production skills.

Production skill boleh mereferensikan style, character system, engine, audio profile, dan recipes; tetapi tidak menggandakan seluruh isi ke satu folder. Style pack menjelaskan rupa/gerak, bukan mengklaim sebagai workflow runnable bila tidak memiliki pipeline. Recipe adalah building block, bukan skill yang dipanggil langsung untuk membuat video lengkap. `approved/` hanya berisi kombinasi/source yang telah lulus gerbang; yang belum lulus tetap di inbox/audited.

### 10.3 Menambahkan gaya baru dari internet atau GitHub

**Target UX:** menambahkan style yang kompatibel seharusnya lebih sering berarti menambah satu paket gaya + satu entri registry, bukan membuat ulang Motion Desk atau menyalin seluruh renderer. Seberapa mudahnya bergantung pada isi yang ditemukan:

| Yang ditemukan | Tindakan yang diperlukan | Apakah perlu production skill baru? |
|---|---|---|
| Style guide/prompt/visual bible tanpa source render | Tulis ulang/normalisasi aturan menjadi `STYLE.md` dan `style.yaml`, definisikan palette, typography, texture, bentuk, motion grammar, do/don't dan contoh brief | **Tidak**, jika workflow produksi yang ada sudah cocok |
| Style pack dengan tokens, templates, atau komponen | Audit file/aset, catat lisensi, adaptasi token/template ke engine yang sesuai, buat satu smoke composition | Biasanya **tidak**; style pack dan adapter/recipe dapat cukup |
| Repo dengan `SKILL.md` workflow lengkap | Klasifikasikan apa yang dikerjakan skill; audit lisensi/dependency/scripts/platform; masukkan ke inbox dan uji workflow terpisah | **Mungkin**—hanya jika alur produksi memang berbeda, bukan hanya tampilannya |
| Repo membawa engine/renderer sendiri | Audit runtime, dependency, format input/output, OS, lisensi dan biaya; implementasikan adapter ke kontrak proyek bila akan dipakai dari Motion Desk | Tidak otomatis; engine ialah backend terpisah |
| Hanya ada gambar/video referensi | Buat style brief original dari ciri visual umum yang relevan; jangan menyalin footage, karakter, logo, atau materi berhak cipta tanpa izin | Tidak, kecuali workflow-nya juga baru |

**Prosedur intake standar:**

1. Pengguna memberi URL GitHub, nama style, atau reference image/video, lalu menjelaskan output yang diinginkan.
2. Catat URL canonical, tanggal/commit, maintainer, file `LICENSE`/`NOTICE`, dan kategori artefak. Repo publik atau “gratis diunduh” **tidak otomatis** memberi izin menyalin, mengubah, redistribusi, atau penggunaan komersial.
3. Simpan kandidat di `inbox/`; jangan langsung jadikan pilihan aktif atau menjalankan `setup`/installer. Baca `SKILL.md`, scripts, manifest, dependency, network/API, serta asal-usul aset/font/audio/model.
4. Tentukan apakah yang dibutuhkan hanya style pack atau ada workflow, character system, recipe, dan/atau engine baru. Pilih kategori paling kecil yang cukup; jangan membuat production skill baru hanya demi satu palet atau tekstur.
5. Buat paket first-party/adaptasi dengan ID stabil, alias yang mudah dicari, lisensi/atribusi, kompatibilitas engine, constraints, dan satu brief uji. Bila lisensi sumber tidak ada/tidak jelas, jangan salin file atau aset; minta izin atau buat implementasi baru dari deskripsi/ciri umum yang boleh digunakan.
6. Uji satu scene/short preview dengan engine yang dipin; inspeksi contact sheet, keterbacaan, determinisme, audio bila relevan, safe area dan waktu render. Pastikan style tidak memerlukan layanan berbayar/network tanpa persetujuan.
7. Setelah lulus, update registry/compatibility map dan tampilkan di UI. Status bergerak `candidate → audited → prototype → verified/approved`; kegagalan tetap tercatat, bukan disembunyikan.

Paket style minimum yang direncanakan:

```text
style-packs/<style-id>/
├── STYLE.md                # visual bible: bentuk, warna, type, texture, gerak, do/don't
├── style.yaml              # ID, aliases, engine compatibility, status, source/license
├── tokens/                 # palette/type/spacing/material presets bila memang diperlukan
├── examples/               # contoh original atau aset yang izinnya jelas
└── evals/                  # brief uji, expected traits, contact sheet dan scorecard
```

Untuk sekadar mendaftarkan style berbasis teks, paket minimum dapat sangat kecil. Jika membutuhkan model/rig baru, aset visual, plugin, renderer khusus, atau port lintas engine, pekerjaan bertambah dan harus dicatat sebagai komponen terpisah. Style baru **tidak otomatis** kompatibel dengan semua production skills atau engine.

### 10.4 Lapisan orkestrasi AI eksternal (opsional)

Framework ini **local-first**. Layanan AI eksternal dipakai sebagai lapisan berpikir dan kolaborasi, bukan sebagai mesin render. Render video, audio mixing, dan QA tetap dijalankan oleh worker lokal dan renderer yang sudah dipin. Tidak ada panggilan LLM/MCP di jalur render, dan aplikasi harus tetap bisa dipakai tanpa akun, API key, atau koneksi internet.

**Tiga peran yang harus dipisahkan:**

| Peran | Contoh | Kapan berjalan | Masuk runtime aplikasi? | Data keluar? |
|---|---|---|---|---|
| Development/orchestration agent | OpenCode, Claude Code/Desktop, Gemini/Antigravity, GitHub Copilot | Saat membangun, mengaudit, atau mengubah repo | Tidak | Ya, sesuai sesi chat/agent |
| Optional app adapter | LLM API untuk ide/naskah/storyboard, TTS online, AI footage | Hanya per proyek setelah diaktifkan | Ya, sebagai adapter yang default-nya `off` | Ya, hanya setelah consent |
| MCP/connector | Claude custom connector, Gemini connected app, OpenCode MCP, Higgsfield MCP | Saat sesi agent berlangsung | Tidak | Ya, ke server MCP |

**MCP bukan API runtime aplikasi.** MCP menghubungkan agent ke tool/data; Motion Desk tidak boleh bergantung pada MCP server yang kebetulan aktif di Claude, Gemini, atau OpenCode. Kalau aplikasi membutuhkan kemampuan baru (misalnya TTS atau generate image), implementasikan adapter biasa dengan config dan izin eksplisit, bukan mengandalkan MCP.

#### Layanan yang relevan dan batasnya

| Layanan | Bentuk | Cocok untuk | Auth/biaya | Batas/privasi | Status di framework |
|---|---|---|---|---|---|
| **Claude** (web/desktop/Code) | Chat/agent + custom connector MCP remote atau desktop extension | Brainstorm hook, kritik storyboard, review kode, riset | Akun Claude; custom connector tersedia di Free (1 connector), Pro/Max/Ultra, Team/Enterprise; biaya sesuai plan atau API | Custom connector dianggap **unverified**; dapat membaca, mengubah, atau menghapus data; data dikirim ke Anthropic dan server MCP | Opsional untuk development; bukan dependency |
| **Gemini app** | Chat + Connected Apps berbasis MCP | Brainstorm, Google Docs/Sheets, analisis repo | Akun Google; fitur dan plan bervariasi | Custom MCP saat ini dibatasi **US, English, personal Google Account, 18+, History on** menurut halaman bantuan 19 Dec 2026; Google tidak mengontrol server MCP pihak ketiga | Jangan diasumsikan tersedia di Indonesia; cek ulang; bukan dependency |
| **GitHub Student Pack / Copilot** | Copilot Student, GitHub Pro, Codespaces | Coding, PR, review, environment pengembangan | Verifikasi student; gratis sesuai terms | Kode dikirim ke GitHub/Copilot sesuai setting; bukan layanan render | Akselerator development; tidak masuk runtime |
| **OpenCode** | Coding agent harness + MCP local/remote | Implementasi repo, audit, otomasi, eksperimen | Config `mcp.servers`; OAuth atau API key per server | Tool MCP dapat membaca/menulis; secret sebaiknya lewat env; permission dapat dibatasi | Dipakai sekarang untuk development; bukan runtime aplikasi |
| **Higgsfield MCP** | Hosted MCP untuk generate image/video dengan model pihak ketiga | AI B-roll/footage, concept art, eksperimen visual | OAuth (hosted); kredit berbayar | Cloud; output tunduk pada lisensi/provider; tidak deterministik | Kandidat adapter AI footage; `off` secara default; belum disetujui |
| **Local LLM** (Ollama/LM Studio) | Model lokal via HTTP | Klasifikasi, ringkasan, ide sederhana | Gratis dan offline | Kualitas terbatas; GPU 8 GB membatasi model | Opsional; tidak wajib |

Catatan: daftar ini adalah **opsi yang boleh dipertimbangkan**, bukan paket yang akan dipasang. Tidak ada layanan yang dikonfigurasi atau diinstal oleh dokumen ini.

Connector bawaan Gemini (Workspace, GitHub, YouTube Music, dan sebagainya) dan custom MCP adalah dua jalur berbeda; ketersediaan connector bawaan juga bervariasi menurut region/plan. Jangan menyimpulkan dari tampilan menu bahwa custom MCP sudah aktif.

Higgsfield MCP juga memasarkan bundle workflow seperti motion design, paper collage, stickman, dan editorial motion graphics. Itu adalah **layanan cloud berbayar**, bukan skill lokal; jangan dicampur dengan `skills/production` atau dianggap sebagai pengganti renderer lokal.

#### Alur data yang diizinkan

```text
Brief pengguna
  -> (opsional) AI chat/MCP/API: usulan ide, naskah, storyboard
  -> validasi schema + review manusia
  -> project.json / script.md / storyboard.json
  -> local-worker (allowlist operasi)
  -> HyperFrames / Remotion / Three.js
  -> QA lokal -> final
```

Aturan alur:

- **Output AI adalah draft, bukan perintah.** Agent boleh mengusulkan naskah, storyboard, patch, atau daftar aset; agent tidak boleh langsung menjalankan render, menghapus file, mengunggah video, atau mengubah setting sistem.
- **Validasi schema sebelum dipakai.** Semua output terstruktur diperiksa di `packages/contracts`. Jika tidak valid, tolak dan minta perbaikan; jangan diam-diam "memperbaiki" makna.
- **Human approval sebelum render dan publish.** Pengguna melihat naskah, scene, timing, dan perkiraan biaya sebelum render atau upload.
- **Fallback tanpa AI harus lengkap.** Form, template, dan edit manual harus bisa menghasilkan video utuh. AI hanya mempercepat, bukan syarat.
- **Catat provenance bila AI dipakai.** Simpan provider, model, prompt hash, tanggal, dan parameter penting di `reports/ai-provenance.json` atau `project.json`; ini membantu reproduksibilitas dan audit lisensi.
- **Media privat default-nya tidak dikirim, tetapi boleh diaktifkan per proyek.** Naskah publik boleh; footage, voice, wajah, audio mentah, dan aset klien hanya boleh keluar jika Anda menilai itu membantu kualitas video dan memberi persetujuan per proyek. **Rahasia tidak pernah dikirim.**

#### Kebijakan data, secret, dan biaya

Klasifikasi data minimum:

```text
public        : ide, judul, naskah umum yang boleh dilihat publik
internal      : brief, storyboard, catatan proyek
private-media : footage, voice, wajah, audio mentah, aset klien
personal      : nama, kontak, lokasi, data pribadi non-secret (tetap lokal)
secret        : password, API key, token, private key (tidak pernah dikirim)
```

Default pengiriman eksternal: **`public` saja**. `internal` boleh setelah preview payload. `private-media` boleh diaktifkan **per proyek** jika Anda menilai itu membantu kualitas video; tanpa persetujuan, tetap tidak dikirim. `personal` dan `secret` tidak dikirim ke AI.

**Consent flow:**

1. Tampilkan provider, model, data yang akan dikirim, dan estimasi biaya.
2. Pengguna menyetujui per proyek; jangan memakai "always allow" untuk data sensitif.
3. Simpan catatan consent, waktu, dan cakupan data.
4. Sediakan tombol revoke/delete untuk koneksi dan data yang tersimpan.

**Secret:**

- `.env` lokal dan gitignored; `.env.example` hanya berisi nama variabel.
- OAuth token sebaiknya di OS keychain; API key di environment, bukan di `project.json`.
- Jangan menaruh secret di `opencode.json`, config MCP, log, screenshot, atau chat dengan agent eksternal.
- Gunakan kredensial terpisah untuk development dan produksi; least privilege; rotasi dan revoke bila tidak dipakai.
- Config MCP memakai referensi environment seperti `{env:NAME}`, bukan nilai secret literal.

**Biaya:**

- **LLM runtime = 0.** AI untuk development/brainstorming memakai langganan Gemini Pro dan agent Antigravity secara manual; tidak perlu API LLM lain.
- Biaya hanya muncul jika Anda memakai layanan opsional berbayar seperti AI footage (Higgsfield/Veo/etc.) atau TTS online. Layanan itu tidak aktif secara default.
- Untuk layanan berbayar, tampilkan estimasi sebelum panggilan dan pasang hard cap per proyek dan per hari.
- Tidak ada panggilan background tanpa aksi pengguna.
- Cache hasil yang aman; sediakan mode "manual paste" tanpa biaya API.
- Free tier/student plan bukan jaminan produksi; terms dan kuota dapat berubah.

#### Aturan MCP/connector

- Hanya server yang masuk **allowlist**; pin versi/commit; review source, lisensi, dan maintainer; utamakan server resmi.
- Perlakukan MCP server sebagai **kode yang berjalan dengan hak akses**: bisa membaca file, memanggil API, mengubah data, atau menghapus sesuatu.
- Least privilege: scope OAuth minimum, akun terpisah, tanpa secret produksi, disable server yang tidak dipakai.
- Review daftar tool dan deskripsinya; blokir tool write/delete sampai benar-benar dibutuhkan.
- Prompt injection bisa datang dari halaman web, repo, dokumen, atau output tool. Jangan pernah auto-approve tindakan destruktif; konfirmasi tindakan yang mengubah data.
- **Claude:** custom connector bisa berupa URL MCP remote atau desktop extension lokal. Connector custom adalah layanan unverified; Claude dapat membaca/mengubah/menghapus data di layanan itu. Matikan connector saat tidak dipakai dan blokir tool yang tidak perlu.
- **Gemini:** custom connected app ditambahkan lewat URL MCP. Google menyatakan tidak mengontrol/memonitor/mengamankan server pihak ketiga; write action memerlukan konfirmasi manual tetapi tetap bisa salah. Cek ketersediaan region/plan sebelum diandalkan.
- **OpenCode:** server didefinisikan di `mcp.servers` (local atau remote), OAuth default untuk remote, dan permission dapat men-deny tool tertentu. Gunakan `opencode mcp list` untuk melihat status; secret lewat `{env:NAME}`.
- **Server lokal vs remote:** MCP lokal (stdio) cocok untuk OpenCode atau desktop extension. Untuk Claude/Gemini remote, server harus dapat diakses publik via HTTPS atau memakai tunnel; jangan membuka port lokal ke internet tanpa autentikasi.
- **Higgsfield dan layanan AI footage lain:** anggap sebagai adapter berbayar dan cloud. Jangan masukkan ke core; aktifkan per proyek; catat lisensi output dan biaya.
- Jangan commit config MCP yang berisi token. Jika memakai config global, sadari bahwa server itu tersedia untuk semua proyek di mesin tersebut.

**Gerbang sebelum MCP/connector diaktifkan:**

1. Sumber resmi, maintainer, dan versi/commit jelas.
2. License, terms, dan privacy policy sudah dibaca.
3. Daftar tool sudah direview; tool write/delete diblokir secara default.
4. Scope OAuth minimum, akun terpisah, tanpa secret produksi.
5. Uji di proyek terisolasi; log panggilan; sediakan kill switch.
6. Budget/credit alert sudah dipasang.

#### MCP untuk project ini: "remote control" lokal (kandidat)

MCP tidak sama dengan API LLM. API LLM dipanggil oleh aplikasi kita untuk mendapatkan output model. MCP adalah protokol yang memberi agent (Claude/OpenCode) akses ke tool dan data kita.

```text
LLM API:   Aplikasi kita -> model -> teks/gambar kembali ke aplikasi
MCP:       Agent (Claude/OpenCode) -> MCP server kita -> local-worker -> renderer
           (model tetap otak agent; MCP server tidak memanggil LLM)
```

Jika kita membuat `motion-desk-mcp`, Claude/OpenCode dapat **mengorkestrasi** pembuatan video: membaca skill/style, membuat project, menulis naskah/storyboard, meminta render preview, membaca laporan QA, memperbaiki source, lalu meminta final render. Renderer tetap HyperFrames/Remotion/FFmpeg lokal. Claude tidak merender video sendiri.

**Tool minimum yang aman (rencana):**

| Tool | Fungsi | Guardrail |
|---|---|---|
| `list_capabilities` | Daftar skill/style/engine/recipe yang tersedia | Read-only |
| `read_skill` | Baca SKILL.md/style/recipe yang dipilih | Read-only; tidak mengeksekusi script |
| `create_project` | Buat project dari brief terstruktur | Path di root project; schema divalidasi |
| `get_project` | Baca status, naskah, storyboard, edit request | Read-only |
| `write_script` / `write_storyboard` | Simpan draft dari agent | Schema; versi; tidak menimpa tanpa backup |
| `write_scene_source` | Tulis/ubah source scene di `project/src/` | Path dan ekstensi divalidasi; backup; tidak boleh keluar project |
| `render_preview` | Mulai render preview async | Queue; timeout; max durasi |
| `get_job_status` | Cek status job | Read-only |
| `get_render_report` | ffprobe/contact sheet/QA | Read-only; path lokal |
| `add_edit_request` | Catat perubahan pada timestamp | Scope scene/objek |
| `render_final` | Render final | Butuh konfirmasi pengguna; tidak auto-upload |

**Yang tidak diekspos:** shell bebas, path di luar root project, secrets, upload/publish otomatis, install package, atau akses jaringan bebas. Tool berbayar (AI footage/TTS online) hanya lewat adapter terpisah dengan consent + budget.

**Koneksi:**

- **Claude Desktop:** desktop extension lokal (MCPB) atau remote connector via tunnel; untuk local-first, desktop extension lebih cocok.
- **Claude Code / OpenCode:** MCP lokal via stdio; paling sederhana untuk development.
- **Claude web/HP:** custom connector remote membutuhkan server HTTPS publik; bukan pilihan pertama untuk file lokal.
- **Gemini app:** custom MCP saat ini belum tersedia untuk Indonesia; jangan diandalkan.
- **Antigravity/agent lain:** hanya bisa jika agent tersebut mendukung MCP.

**Batas:**

- Claude Free tetap terkena limit pemakaian; cocok untuk video pendek/eksperimen, bukan beban produksi berat.
- Render bisa lama; gunakan job async, bukan tool call yang menunggu sampai selesai.
- MCP tidak membuat model lebih pintar; kualitas tetap bergantung skill/style dan review.
- MCP ini adalah tool development/orchestration, bukan tombol connect di dalam Motion Desk dan bukan dependency runtime aplikasi.

Status: **kandidat, belum dibuat**. Rekomendasi: bangun setelah pipeline render lokal terbukti, mulai dari tool read-only + `render_preview`.

#### Contoh config rencana (belum dibuat)

```yaml
# config/ai-policy.example.yaml - rencana, bukan file aktif
version: 1
mode: offline-first
llm_runtime: none          # AI development: Gemini Pro + Antigravity manual
external_ai:
  require_preview: true
  allowed_data: [public]
  internal: after_preview
  private_media: per_project_opt_in
  personal: local_only
  secrets: never
  paid_services:
    higgsfield:
      enabled: false
      purpose: ai_footage
      budget_usd_per_project: 0
mcp:
  enabled: false
  scope: development_only
  servers: []   # allowlist; pin versi/commit
```

#### Matriks keputusan tugas

| Tugas | Jalur yang disarankan | Alasan |
|---|---|---|
| Ide/hook | Chat Claude/Gemini manual | Cepat, tidak perlu integrasi |
| Naskah | Chat manual atau adapter LLM opsional | Review manusia tetap wajib |
| Storyboard | Adapter LLM + schema, fallback manual | Output terstruktur dan tervalidasi |
| Perubahan kode | OpenCode/Claude Code + PR | Dev-time, bukan runtime |
| Audit lisensi/keamanan | Coding agent + tools statis | Keputusan akhir manusia |
| TTS | Lokal dulu; Edge TTS prototype online | Privasi dan biaya |
| AI footage | Higgsfield/Veo/etc. per proyek | Biaya, lisensi, dan cloud |
| Render/QA | Local worker | Determinisme dan local-first |

#### Rekomendasi tahap awal

- **Fase 0-2:** jangan integrasikan LLM API atau MCP ke aplikasi. Gunakan **Gemini Pro + Antigravity** secara manual untuk brainstorming/naskah, lalu copy-paste hasilnya ke Motion Desk.
- **Fase 4-6:** setelah pipeline render stabil, pertimbangkan `packages/ai-adapters` hanya jika benar-benar perlu; tetap `off` secara default.
- **AI footage dan TTS online** adalah adapter terpisah; jangan dicampur dengan core render.
- Tujuannya agar kegagalan provider, region, kuota, atau kredit tidak pernah memblokir produksi video.

Pertanyaan yang belum diputuskan dan risiko spesifik ada di **17.5**.

---

## 11. Kontrak bersama antar-engine

Tujuan framework adalah membuat satu ide dapat berpindah dari HyperFrames ke Remotion tanpa menulis ulang seluruh naskah dan timing.

### 11.1 Alur data

```text
brief.md/json
      │
      ▼
script.md
      │
      ├── voice-over/user recording
      ├── TTS Indonesia (opsional)
      └── music/SFX plan
      │
      ▼
timing.json  ← segment, word, beat, SFX cues
      │
      ▼
storyboard.json
      │
      ├── adapter HyperFrames → HTML composition
      └── adapter Remotion → TSX composition
      │
      ▼
still/contact-sheet QA → render → MP4
      │
      ▼
ffprobe + loudnorm + blackdetect + frame review
```

### 11.2 Schema minimal

**Brief**

- project id dan judul;
- bahasa;
- target platform;
- aspect ratio: `9:16`, `1:1`, `16:9`;
- durasi target;
- audiens;
- satu pesan utama;
- fakta dan sumber;
- CTA;
- style pack;
- engine pilihan;
- model TTS/ASR jika dipakai.

**Timing**

- segmen per kalimat;
- kata per segmen;
- beat musik bila ada;
- event visual;
- event SFX;
- safe area;
- sumber timing: manual, TTS metadata, Whisper, atau interpolasi.

**Storyboard**

- urutan scene;
- narasi yang terdengar pada scene;
- visual utama;
- teks layar;
- kamera;
- transisi masuk/keluar;
- aset yang digunakan;
- alasan visual untuk tiap kalimat.

**Recipe**

```yaml
id: T02-kinetic-hook-15s
title: Kinetic hook 15 detik
status: concept | candidate | prototype | verified | deprecated
engines: [hyperframes, remotion]
aspect_ratios: ["9:16", "16:9"]
duration_range_sec: [8, 20]
inputs: [text, voice_words]
audio_modes: [vo, music, vo_music]
dependencies: []
source_repos: []
source_commit: ""
license: ""
asset_licenses: []
test_prompt: ""
preview_frames: ""
qa_status: ""
```

### 11.3 Pemetaan konsep HyperFrames ↔ Remotion

| Konsep bersama | HyperFrames | Remotion |
|---|---|---|
| Sumber waktu | paused timeline yang di-seek | `useCurrentFrame()` |
| Durasi klip | `data-start`, `data-duration` | `<Sequence from durationInFrames>` |
| Animasi keluar/masuk | GSAP timeline/adapter | `spring()` + `interpolate()` |
| Komponen reusable | composition/block/component HTML | React component |
| Media | `<audio>`, `<video>`, `staticFile`/path lokal sesuai kontrak CLI | `<Audio>`, `<Video>`, `staticFile()` |
| Caption | DOM/CSS + timing data | `@remotion/captions` + komponen caption |
| 3D | Three.js di halaman | `@remotion/three` + React Three Fiber |
| Lottie | adapter/player yang seekable | `@remotion/lottie` |
| Render | HyperFrames CLI/Producer | Remotion CLI/renderer |
| Preview | HyperFrames preview/Studio | Remotion Studio/Player |

### 11.4 Kontrak input dan pemilihan skill

#### Input yang diminta dari pengguna

Diagram di bagian ini adalah **alur pemilihan dan pemuatan bahan produksi**, bukan berarti semua kotak adalah skill atau harus menjadi tombol/skill tersendiri. Production skill adalah workflow utama; router memuat style pack, character system, engine/runtime, recipes, dan audio profile yang dibutuhkan. Sebagian dapat menyertakan instruksi berbentuk skill, tetapi statusnya tetap dibedakan di registry.

Motion Desk tidak meminta pengguna memahami nama repository atau engine. Form membuat **video brief** yang dapat disimpan ke `brief.json`:

| Input | Wajib atau default | Contoh / aturan |
|---|---|---|
| Ide/topik atau naskah | **Wajib salah satu** | “Kenapa cicak bisa menempel di dinding?” atau naskah yang sudah jadi |
| Tujuan dan audiens | Minta bila tidak jelas; boleh default | edukasi, hiburan, promosi; anak/remaja/umum |
| Platform/rasio | Default yang bisa diganti | Shorts/TikTok 9:16; YouTube 16:9 |
| Durasi | Default yang bisa diganti | Jika ada audio final, durasi mengikuti file audio; jangan paksa VO ke durasi bulat |
| Gaya visual | Pilihan pengguna atau `Auto` | Pilih nama seperti `cartoon-head`; jika disebut bebas, agent tunjukkan kandidat terdekat sebelum membuat source |
| Audio | Wajib diputuskan, bukan wajib diunggah | upload VO, rekam sendiri, TTS lokal, provider online berbayar, musik/SFX saja, atau tanpa audio |
| Bahasa | Default Bahasa Indonesia; dapat diganti | Bahasa narasi, teks layar, caption dicatat terpisah bila perlu |
| Aset/referensi | Opsional | file lokal atau URL/reference visual; hak dan akses network diperiksa sebelum dipakai |
| Batasan | Default aman | tanpa watermark; jangan unggah ke cloud; jangan pakai aset berlisensi tak jelas; API berbayar hanya dengan persetujuan |
| Permintaan revisi | Opsional; tersedia setelah preview | timestamp, target, instruksi, dan bagian yang harus tetap terkunci |

Jika input penting belum ada, agent bertanya **hanya pertanyaan yang memengaruhi produksi**. `Auto` boleh memberi rekomendasi, tetapi tidak boleh mengganti style eksplisit pengguna secara diam-diam.

#### Urutan keputusan agent

Agent/router melakukan seleksi deterministik dalam urutan ini:

1. **Kenali intent/output**: misalnya narrated short, data story, product launch, lyric video, atau footage edit.
2. **Pilih production skill** berdasarkan alur kerja yang dibutuhkan—bukan berdasarkan warna/look. Skill menentukan pertanyaan, tahapan, artefak, dan QA.
3. **Pilih style pack** dari pilihan eksplisit pengguna atau preferensi yang disepakati. Style menentukan visual bible, palette, typography, texture, bentuk karakter dan motion grammar.
4. **Cocokkan engine** berdasarkan kebutuhan style, format, media, hardware, sistem operasi dan lisensi. Jika tidak ada adapter kompatibel, jangan mengarang kompatibilitas; nyatakan `needs adapter`/`needs port`.
5. **Pilih recipes/components** yang mendukung tiap beat, misalnya hook, pose, transition, caption, map atau chart. Ini bahan penyusun, bukan workflow pengganti.
6. **Pilih audio profile** berdasarkan bahasa dan audio mode; VO final menjadi master clock jika pengguna mengunggah narasi.
7. Buat selection manifest untuk dikonfirmasi sebelum render: ID/versi skill, style, engine, recipes, aset/dependencies, kebutuhan jaringan/biaya, serta status test.

Urutan prioritas keputusan: **pilihan eksplisit pengguna → constraint brief → kompatibilitas yang sudah diuji → rekomendasi Auto**. Kandidat yang belum approved dapat ditampilkan sebagai “belum diuji”, tetapi tidak dijalankan otomatis.

#### Contoh pemisahan untuk permintaan “cartoon-head”

Untuk permintaan “buat short Bahasa Indonesia dengan gaya cartoon-head, karakter kepala besar di dunia 3D, sinkron VO”, router memilih entri terpisah seperti berikut:

| Lapisan | ID/contoh pilihan | Tanggung jawab |
|---|---|---|
| Production skill | `cartoon-audio-short` | Mengelola ide → naskah → VO final → shot plan → alignment → render → contact sheet/QA → delivery |
| Style pack | `bean-head-in-painted-3d-world` (alias yang dikenali: `cartoon-head`, `bean-head 3D`) | Menentukan proporsi kepala, outline/tekstur, warna, bentuk ekspresi, dunia painted 3D, pencahayaan, DOF, gerak kamera dan larangan gaya |
| Character system | `bean-head-character-rig` | Struktur karakter/pose/ekspresi yang dapat dipakai ulang; aset karakter harus original atau berlisensi |
| Engine | `threejs-playwright-ffmpeg` untuk versi sumber yang ada; adapter HyperFrames/Remotion hanya jika benar-benar diimplementasikan dan diuji | Menggambar scene deterministik, menangkap frame, encode/mux; versi sumber yang ditemukan **bukan otomatis skill HyperFrames/Remotion** |
| Audio profile | `voiceover-locked-id` | VO Bahasa Indonesia sebagai master clock, transkripsi/alignment yang ditinjau, caption sesuai keputusan produk, ducking dan QA mix |
| Recipes | `character-hook`, `reaction-pose`, `prop-reveal`, `camera-push-in`, `end-card` | Shot/komponen terpilih untuk beat tertentu; masing-masing dapat punya adapter engine |

**Klarifikasi tentang upstream:** `cartoon-audio-short` memang didistribusikan sebagai **agent skill**, karena memiliki `SKILL.md` yang mengarahkan workflow. Repo itu juga membawa `kit/` berisi kode/runtime render khusus. Saat masuk ke framework, statusnya sebagai skill tidak hilang: skill-nya tetap di `skills/production/cartoon-audio-short`; runtime hanya dipisah ke `runtimes/threejs-playwright-ffmpeg/` bila pemisahan itu aman dan membuat dependency lebih mudah dirawat. Pada tahap audit, simpan source upstream tetap utuh di lab dahulu—jangan memecah kit sebelum mengetahui keterkaitan file, lisensi, dan cara menjalankannya.

Artinya, “cartoon-head” **bukan satu folder yang menampung workflow, renderer, audio, dan semua efek**. Pengguna memilihnya sebagai gaya; agent memasangkannya dengan workflow serta backend yang kompatibel. Jika pengguna hanya menyebut “cartoon”, router menawarkan pilihan yang sungguh berbeda—misalnya 2D hand-drawn, 3D toy, atau bean-head di dunia 3D—bukan menganggapnya sama.

Selection manifest contoh:

```yaml
project_id: cicak-short-id
brief: brief.json
selection:
  production_skill: cartoon-audio-short
  style_pack: bean-head-in-painted-3d-world
  character_system: bean-head-character-rig
  engine: threejs-playwright-ffmpeg
  audio_profile: voiceover-locked-id
  recipes: [character-hook, reaction-pose, prop-reveal, end-card]
status:
  production_skill: candidate
  style_pack: candidate
  engine: needs-smoke-test
  audio_profile: needs-id-alignment-test
user_confirmation_required: true
```

Nama ID di atas adalah **rancangan katalog**, bukan klaim bahwa paket-paket tersebut sudah dibangun, tersedia lokal, atau lulus uji. Sebelum mengadopsi upstream `cartoon-audio-short`, tetap selesaikan kekurangan kit, lisensi dan konflik aturan caption/bahasa yang dijelaskan pada Bagian 6.2.

### 11.5 Rancangan UI pengguna — “Motion Desk” (nama kerja)

Tujuan UI: pengguna dapat membuat video dengan memilih **format/tema, suara, dan recipe**, lalu agent menangani storyboard serta source code. Jangan meminta pengguna membuka banyak folder atau memahami struktur React/HTML hanya untuk mencoba satu gaya.

**Prinsip rancangan:**

- **Local-first:** dashboard berjalan di komputer dan memakai file proyek lokal; jangan mengirim footage/voice ke layanan cloud tanpa pilihan yang jelas.
- **Engine sebagai pilihan transparan:** tombol `Auto (recommended)`, `HyperFrames`, atau `Remotion`. Auto memilih engine berdasarkan recipe, bukan mengubah engine diam-diam.
- **Skill dipanggil sesuai proyek:** jangan memasang/aktifkan semua skill sekaligus; pilih skill dari katalog yang sudah lolos audit atau beri tanda `belum diuji`.
- **Voice-first bila ada narasi:** audio final menjadi master timeline; scene dan caption menyesuaikan suara.
- **Revisi terlokalisasi:** pengguna menunjuk waktu/scene/elemen yang ingin diubah, bukan meminta agent menebak bagian mana.
- **Sumber proyek tetap editable:** UI memperlihatkan dan menyimpan brief, timing, storyboard, media, source composition, serta render.

#### Durasi: apakah satu menit bisa?

**Bisa. HyperFrames dan Remotion tidak menetapkan batas umum 20 detik untuk render lokal.** Durasi ditentukan oleh composition dan file audio; batas praktis datang dari waktu render, ukuran file, jumlah scene/aset, RAM/GPU, serta layanan cloud bila digunakan. Video satu menit adalah target yang wajar untuk tahap awal.

Batas durasi milik **skill/recipe**, bukan engine, harus dicatat masing-masing:

- `bbu-stickman-lite`: maksimal **20 detik**, 6 scene, 720×1280 — ini batas spesifikasi Lite lampiran.
- `idea-to-motion`: menerima contoh hingga sekitar 60 detik dan memiliki struktur genre yang bervariasi; tidak dianggap sebagai hard cap engine.
- `showtime`: README memuat contoh explainer lebih dari satu menit; durasi tetap mengikuti runtime, tool, dan model yang dipakai.
- Skill komunitas lain dapat menetapkan rentang 15–90 detik, durasi pendek, atau bentuk lain. Periksa `SKILL.md` tiap skill.

Untuk video narasi 60 detik, script dapat dirancang sekitar **110–140 kata sebagai titik awal** (bergantung tempo, jeda, dan istilah). Durasi final tidak ditetapkan dari hitungan kata: gunakan panjang audio voice-over final, lalu alignment dan storyboard mengikuti audio tersebut.

#### Keputusan UI: memakai Next.js untuk Motion Desk

**Rekomendasi: Next.js dipakai untuk UI/control plane Motion Desk, bukan untuk merender video.** Dengan struktur ini:

```text
Next.js Motion Desk (dashboard, wizard, recipe gallery, timeline, review)
        │ localhost API dengan perintah yang di-allowlist
        ▼
Node local orchestrator/worker
        ├── panggil HyperFrames CLI untuk proyek HTML/GSAP
        ├── panggil Remotion CLI untuk proyek React
        ├── panggil FFmpeg/FFprobe untuk audio, mux, dan QA
        └── simpan source, timeline, report, dan hasil ke project folder
```

Batas tanggung jawab:

- Next.js menangani layar UI, form, timeline, timecode, project metadata, serta komunikasi dengan local worker.
- HyperFrames dan Remotion tetap menjadi renderer terpisah. Next.js tidak menggantikan engine dan tidak menentukan frame output.
- Worker hanya menerima operasi yang diizinkan—misalnya `preview`, `render`, `inspect`, `cancel`—dengan path proyek yang divalidasi. Jangan membuat API yang dapat menjalankan shell command bebas.
- UI hanya listen pada `127.0.0.1` secara default; jangan membuka local render service ke jaringan.
- Vite + React dapat menjadi alternatif lebih ringan untuk prototipe UI satu layar, tetapi rekomendasi planning untuk workspace multi-proyek dan banyak engine adalah Next.js + worker lokal terisolasi.

#### Layar A — Dashboard

```text
┌──────────────────────────────────────────────────────────┐
│ MOTION DESK             [Periksa PC] [Buka Proyek]        │
├──────────────────────────────────────────────────────────┤
│  + Buat Video     Template / Recipe      Skill Lab        │
│                                                          │
│  Proyek terakhir:                                        │
│  [Stickman 20s] [Kok Bisa-style explainer] [Promo produk] │
│                                                          │
│  Status sistem: Node ✓  Chrome ✓  FFmpeg ✗  Python ?      │
└──────────────────────────────────────────────────────────┘
```

Tombol `Periksa PC` menampilkan checklist kebutuhan setiap engine dan tidak menginstal sesuatu tanpa persetujuan.

#### Layar B — Wizard input

Urutan yang disarankan:

1. **Tema/tujuan:** prompt bebas, URL/repo/dokumen, atau pilih recipe.
2. **Format:** platform dan rasio (`9:16`, `16:9`, `1:1`), durasi target, resolusi/fps.
3. **Cerita/naskah:** buat dengan agent, tempel naskah, atau beri voice-over yang sudah ada.
4. **Suara:** `Unggah rekaman`, `Generate dengan ElevenLabs`, `TTS lokal`, atau `Tanpa narasi`. ElevenLabs/API diberi label **online/berpotensi berbayar**; TTS lokal diberi label bahasa, ukuran model, dan status lisensi.
5. **Tema visual:** kartu gambar/preview untuk pilihan seperti stickman, explainer ilustrasi, collage, kinetic typography, data/chart, 3D technical, atau serial cerita.
6. **Engine dan skill:** Auto/HyperFrames/Remotion; tampilkan recipe dan skill yang dipilih, lisensi, dependency, akses network, dan kemungkinan biaya.
7. **Konfirmasi biaya dan aset:** daftar model, provider, kredit, file yang akan dipakai, dan jaringan yang akan diakses sebelum tindakan berbayar/unggah.

Jika pengguna sudah mengunggah audio final, UI tidak meminta durasi narasi manual; durasi dibaca dari file dan naskah dapat ditranskripsi atau dicocokkan dengan naskah yang ditempel.

#### Layar C — Review naskah, alignment, dan storyboard

Sebelum render, tampilkan:

- naskah dengan timestamp kalimat/kata;
- daftar scene bernomor;
- thumbnail/keyframe tiap scene;
- kata/kalimat narasi yang menjadi pemicu scene;
- teks layar, SFX, dan musik;
- status fakta/sumber jika video edukasi;
- peringatan jika kalimat tidak punya visual yang relevan atau voiceover terlalu panjang.

Pengguna dapat mengedit script, durasi scene, teks layar, dan urutan scene sebelum melakukan render pertama. Bila audio berubah, tandai alignment/storyboard yang terdampak dan hitung ulang sebelum preview.

#### Layar D — Studio preview dan timeline

```text
┌─────────────────────┬──────────────────────────┐
│ Scene / Storyboard  │       VIDEO PREVIEW      │
│ 01 Hook             │                          │
│ 02 Penjelasan       │      [frame aktif]       │
│ 03 Contoh           │                          │
│ 04 Penutup          │ [play] [pause] [render]  │
├─────────────────────┴──────────────────────────┤
│ 00:00:06.400  ───────────●────────── 00:00:20  │
│ VO       [kalimat 1 ][kalimat 2 ][kalimat 3]    │
│ Captions [kata-kata ][kata-kata ][kata-kata ]   │
│ Scenes   [scene 01  ][scene 02  ][scene 03  ]    │
│ Music    [───────────────────────────────]      │
│ SFX       • whoosh       • pop     • impact      │
├─────────────────────────────────────────────────┤
│ Pada 00:00:06.400: [tulis perubahan...] [Terapkan]│
└─────────────────────────────────────────────────┘
```

Track minimum: **VO**, **captions**, **scene/visual**, **music**, **SFX**, dan **overlay/text**. Pengguna dapat scrub, klik scene, atau mengetik waktu dalam format `HH:MM:SS.mmm`.

#### Mengubah sesuatu pada detik tertentu

Contoh instruksi:

> “Pada `00:00:06.400`, ganti kilatan putih menjadi lingkaran energi yang membesar. Jangan ubah voice-over, caption, atau scene lain.”

Alur aplikasi:

1. Seek preview ke `00:00:06.400` dan tunjukkan frame aktif, scene ID, caption/kata yang sedang terdengar, serta audio waveform di sekitar waktu tersebut.
2. Pengguna memilih scope: **frame saat ini**, **objek**, **scene**, atau **seluruh video**. Default-nya scene aktif/objek yang dipilih, bukan seluruh video.
3. Catatan disimpan sebagai edit request terstruktur, misalnya `time_sec`, `scene_id`, `target_id`, `instruction`, `keep_locked`, dan `status`.
4. Agent membaca gambar/frame dan source pada scene terkait, lalu mengubah hanya file/komponen yang perlu.
5. Preview dirender ulang, pengguna membandingkan sebelum/sesudah, kemudian menyetujui final render.
6. Timeline, source, dan catatan versi tetap disimpan agar perubahan dapat di-undo atau ditinjau.

Waktu disimpan dalam **detik/milidetik sebagai waktu sumber**. Engine kemudian memetakan ke frame terdekat: `frame = round(time_sec × fps)`. Pada 30 fps, satu frame ≈33,3 ms. UI sebaiknya menampilkan frame/time terpilih dan nilai snap; audio tidak boleh digeser hanya karena rounding frame.

**Perilaku saat audio berubah:** jika teks/narasi direvisi atau file VO diganti, alignment kata dapat berubah. UI harus memberi tanda `Alignment perlu diperbarui`, lalu menghitung timestamp ulang dan meminta preview ulang. Jika hanya visual yang berubah, VO dan alignment tetap terkunci.

**Batas render yang jujur:** agent dapat mengubah hanya scene/komponen sasaran, sehingga aset/pekerjaan lain tidak dibuat ulang. Namun engine mungkin tetap perlu merender ulang MP4 penuh untuk menjamin output final yang konsisten; jangan menjanjikan render parsial sebelum kemampuan itu diuji.

#### Layar E — Output dan QA

Tombol ekspor menghasilkan, sesuai pilihan:

- MP4 final;
- source project HyperFrames atau Remotion;
- `script.md`, `timing.json`, dan `storyboard.json`;
- SRT/VTT captions;
- poster/thumbnail dan contact sheet;
- QA report: durasi, codec, resolusi, fps, black frames, audio loudness/clipping, caption/safe-area checks;
- manifest aset dan kredit/lisensi.

Tampilkan status jelas: `Draft`, `Butuh review`, `Siap render`, `Render gagal`, atau `QA lulus`. QA otomatis tidak menggantikan pemeriksaan visual/dengar oleh pengguna.

#### File proyek yang mendukung UI

```text
%LOCALAPPDATA%/MY-DESK-VIDEO/projects/<project-id>/
├── project.json          # engine, format, fps, recipe, skill versions
├── brief.md
├── script.md
├── timing.json           # waktu kata/kalimat, beat, cue SFX
├── storyboard.json       # scene dan keterkaitan visual-narasi
├── edit-requests.json    # catatan perubahan bertimestamp + status
├── media/                # VO, musik, SFX, image, footage lokal
├── src/                  # source HyperFrames atau Remotion
├── renders/              # draft, final, stills
└── reports/              # ffprobe, loudness, visual QA, license manifest
```

#### Tahap membangun UI

- **UI v1:** Dashboard + wizard + recipe cards + pemilih engine/skill + sistem cek dependencies + tombol buka HyperFrames Preview/Remotion Studio. Ini yang paling cepat dan tidak mengganti editor upstream.
- **UI v2:** Preview terpadu, scene list, timecode, waveform VO/captions, timestamp comments, dan before/after review. Simpan edit requests dalam format bersama.
- **UI v3:** Timeline lintas-engine yang benar-benar bisa drag/trim/keyframe dan partial scene preview. Mulai hanya setelah adapter HyperFrames serta Remotion terbukti sama-sama dapat memetakan kontrak waktu bersama.

**Keputusan UX:** jangan membangun ulang penuh HyperFrames Studio dan Remotion Studio pada tahap pertama. Buat Motion Desk sebagai control plane/katalog; gunakan Studio masing-masing sebagai editor/render preview sampai fitur timestamp-comment dan project adapter stabil.

---

## 12. Katalog 60 konsep recipe

Status semua konsep berikut saat ini **concept**, kecuali yang dinyatakan candidate karena berasal dari repo yang sudah ditemukan. Konsep akan berubah menjadi `prototype` setelah dibuat dan `verified` setelah lulus smoke/render test.

### 12.1 Hook, judul, dan identitas — T01–T06

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T01 | Hook title 5 detik: satu pertanyaan besar + jawaban visual | HyperFrames/Remotion | teks |
| T02 | Logo reveal geometris dengan mask dan impact | HyperFrames/Remotion | logo SVG |
| T03 | Product name slam: kata dibaca lalu menjadi objek | HyperFrames | teks, brand token |
| T04 | Chapter card sinematik: nomor bab + judul | Remotion/HyperFrames | teks |
| T05 | Social proof card: angka, bintang, kutipan singkat | HyperFrames | data |
| T06 | Lower third creator/podcast | HyperFrames/Remotion | nama, peran, foto/video |

### 12.2 Kinetic typography dan captions — T07–T14

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T07 | Kinetic quote per kata mengikuti beat | HyperFrames | teks + BPM |
| T08 | Karaoke caption satu kata aktif | Remotion/HyperFrames | timing.json |
| T09 | Word-by-word highlight pada footage | HyperFrames/Remotion | video + transcript |
| T10 | Typewriter/cursor/terminal typing | HyperFrames/Remotion | teks |
| T11 | Masked line reveals dan staggered title | HyperFrames/Remotion | teks |
| T12 | Countdown/percentage/odometer | HyperFrames/Remotion | angka |
| T13 | Scramble/glitch title transition | HyperFrames/Remotion | teks |
| T14 | Lyric/music-video typography sinkron lirik | HyperFrames | lirik + musik |

### 12.3 Explainer dan narasi — T15–T24

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T15 | Kok Bisa-inspired: pertanyaan sehari-hari → visual literal per kalimat | HyperFrames | naskah + timing |
| T16 | “Apa jadinya jika…?” alternate history dengan peta/timeline | HyperFrames | naskah + peta |
| T17 | Stickman Lite 15–20 detik berbasis BBU | Canvas/HyperFrames | voice-over + naskah |
| T18 | Hand-drawn whiteboard/stroke-on | HyperFrames/p5/Rough.js | SVG path/naskah |
| T19 | Paper collage editorial ala Vox | HyperFrames | foto/ilustrasi berlisensi |
| T20 | Diagram mekanisme langkah demi langkah | HyperFrames/Remotion | diagram/SVG |
| T21 | Timeline sejarah panjang yang dipercepat | HyperFrames/Remotion | event/data |
| T22 | Comparison split-screen: sebelum/sesudah | HyperFrames/Remotion | dua visual |
| T23 | Mystery question chain: bab ditutup dengan pertanyaan baru | HyperFrames | naskah bersegmen |
| T24 | Talking-head B-roll tepat pada kata kunci | HyperFrames/Remotion | video + transcript |

### 12.4 Data, chart, dan peta — T25–T32

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T25 | Animated bar chart race | HyperFrames/Remotion | CSV |
| T26 | Counter/stat card infografis | HyperFrames/Remotion | angka + sumber |
| T27 | Line chart yang digambar mengikuti narasi | HyperFrames | data |
| T28 | Donut/progress ring | HyperFrames/Remotion | nilai |
| T29 | Heatmap/matrix/Venn | HyperFrames | data |
| T30 | Map route dengan kamera mengikuti perjalanan | Remotion/HyperFrames | GeoJSON/rute |
| T31 | Population/growth scale comparison | HyperFrames | data |
| T32 | Dashboard KPI yang berubah per beat | HyperFrames/Remotion | JSON data |

### 12.5 Produk, UI, dan launch — T33–T39

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T33 | Website URL → launch video 20–30 detik | HyperFrames | URL/screenshot |
| T34 | App UI walkthrough dengan cursor dan zoom | HyperFrames/Remotion | recording/screenshot |
| T35 | Feature trio: tiga fitur, tiga shot | HyperFrames | fitur + UI |
| T36 | Changelog/release video dari Markdown/git | HyperFrames | release notes |
| T37 | Before/after UI atau bug fix | HyperFrames/Remotion | dua state |
| T38 | Organic liquid-glass product reveal | HyperFrames/Three.js | produk/logo |
| T39 | End card CTA + QR/social actions | HyperFrames/Remotion | brand asset |

### 12.6 Karakter, cerita, dan gaya khusus — T40–T47

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T40 | Stickman horor/misteri 20 detik | Canvas/HyperFrames | voice-over |
| T41 | Stickman history/survival dengan prop era | Canvas/HyperFrames | naskah |
| T42 | Line-art figure bereaksi terhadap pointer/narasi | SVG/TS | komponen karakter |
| T43 | Cut-paper character journey | HyperFrames | layer gambar legal |
| T44 | Retro 8-bit/pixel promo | Canvas/Remotion | sprite yang dibuat/dilisensikan |
| T45 | Clay/stop-motion style dari shape prosedural | HyperFrames | shape/SVG |
| T46 | Doodle science textbook | HyperFrames/p5 | ilustrasi kode |
| T47 | Multi-character dialogue subtitle | HyperFrames/Remotion | dialog + timing |

### 12.7 3D, shader, dan teknis — T48–T53

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T48 | Technical exploded view: objek dibedah lapis demi lapis | Three.js di HyperFrames/Remotion | model/primitive prosedural |
| T49 | Camera push-in dari jauh ke detail mikro | Three.js | scene 3D |
| T50 | Isometric mechanism/diagram hidup | HyperFrames/Three.js | diagram |
| T51 | Particle/galaxy/orbit background | Three.js/WebGL | seed dan parameter |
| T52 | Shader transition: flash, wipe, glitch, liquid | HyperFrames/Remotion | transisi |
| T53 | Manim math proof/diagram presisi | Manim | rumus dan langkah matematika |

### 12.8 Format sosial dan remix — T54–T60

| ID | Recipe | Engine utama | Input |
|---|---|---|---|
| T54 | 15 detik vertical fact: hook-fakta-twist | HyperFrames | naskah pendek |
| T55 | 30 detik faceless explainer | HyperFrames/Remotion | naskah + VO |
| T56 | Podcast audiogram dengan speaker label dan waveform | HyperFrames | audio/video podcast |
| T57 | Comment-to-video: pertanyaan penonton menjadi hook | HyperFrames/Remotion | komentar + jawaban |
| T58 | Text-message/chat story animation | HyperFrames | chat script |
| T59 | Reference-video teardown → storyboard editable | HyperFrames | video referensi milik sendiri/berizin |
| T60 | Batch variants: satu template, banyak judul/data | HyperFrames/Remotion | template + dataset |

---

## 13. Referensi video viral terverifikasi ≥1 juta views

### 13.1 Metode dan batasan

- Views diperiksa ulang langsung dari metadata halaman video YouTube pada **17 Desember 2026**.
- Angka views akan terus berubah; angka di bawah adalah snapshot 17 Desember dan bukan angka permanen.
- Kriteria masuk: **views ≥ 1.000.000**, dapat diidentifikasi sebagai channel Indonesia atau kreator Indonesia untuk tabel Indonesia, dan gaya visualnya relevan dengan motion graphics/explainer/animasi yang dapat dipelajari.
- Daftar ini adalah **sampel referensi terverifikasi**, bukan chart resmi “semua video Indonesia”.
- Video anak, musik, film panjang, dan game animation dimasukkan hanya bila pola visual/urutan ceritanya memberikan pelajaran yang relevan untuk framework.
- Referensi hanya untuk mempelajari teknik, pacing, struktur, dan bahasa visual. Jangan menyalin footage, musik, suara, karakter, logo, atau thumbnail.

### 13.2 Indonesia — 18 sampel terverifikasi ≥1 juta views

| Judul | Channel | Tanggal terbit | Views saat diperiksa | Durasi | Pola yang dapat dipelajari | Link |
|---|---|---:|---:|---:|---|---|
| Apakah Ada Ujung Alam Semesta? | Kok Bisa? | 3 Sep 2019 | **16.462.894** | 10:03 | Pertanyaan kosmik sederhana, skala visual yang membesar bertahap, narasi bertumpuk, rasa heran | https://www.youtube.com/watch?v=QK01ROEqJ1A |
| Pak Camat Jualan Tomat — Petualangan Umi, Hisyam & Gembul Belanja di Pasar | The Dovi Family | 17 Jan 2026 | **21.589.968** | 3:15 | Cerita 3D pendek yang sangat sederhana, karakter mudah dikenali, humor situasi, dialog jelas; bukti format anak/naratif tetap kuat | https://www.youtube.com/watch?v=8gvN7wYlLA8 |
| Apa Jadinya Jika Kita Cuma Makan Mi Instan? | Kok Bisa? | 25 Jun 2022 | **7.393.335** | 4:10 | “Apa jadinya jika” pada kebiasaan sehari-hari; visual tubuh/proses dibuat literal dan mudah diikuti | https://www.youtube.com/watch?v=mfjRsAbs6Ms |
| Fisika KEJAM di Balik Tsunami! | JAES Company Indonesian | 26 Jun 2025 | **6.813.834** | 12:26 | Explainer teknis Indonesia modern; visualisasi gelombang dan mekanisme dibuat sebagai sistem yang bergerak | https://www.youtube.com/watch?v=ZvFdBY4Swl0 |
| 200.000+ Tahun Perjalanan Manusia, dalam 13 Menit | Kok Bisa? | 29 Des 2023 | **6.613.696** | 13:30 | Timeline raksasa dipadatkan; zoom waktu, tonggak sejarah, dan progres visual konstan | https://www.youtube.com/watch?v=Nu16eO1Qu88 |
| Apa Jadinya Jika Indonesia Tidak Pernah Dijajah? | Kok Bisa? | 17 Aug 2018 | **6.180.094** | 3:02 | Sejarah Indonesia dengan pertanyaan kontrafaktual; peta, tokoh, dan sebab-akibat dibuat cepat | https://www.youtube.com/watch?v=HHCYODQ9Unw |
| Satu Kesalahan Terbesar dalam Belajar | Kok Bisa? | 9 Jun 2019 | **5.406.625** | 12:29 | Masalah universal yang dialami penonton, struktur bab, visual yang terus berganti sebelum perhatian turun | https://www.youtube.com/watch?v=1T2gaG5vPk8 |
| EPIC MATH BATTLE: SABDA PS VS MURID SENDIRI! | Zenius | 10 Aug 2019 | **1.532.980** | 23:55 | Kompetisi/game frame untuk pelajaran; cocok dipelajari untuk pacing dan retensi, bukan untuk disalin asetnya | https://www.youtube.com/watch?v=DTTYL4HPfxE |
| Belajar #MulaiDariManaAja Bersama Zenius | Zenius | 30 Jun 2021 | **1.445.656** | 1:55 | Brand message pendek dengan tipografi dan semangat; referensi untuk bumper/CTA | https://www.youtube.com/watch?v=lYwk5hXjp1E |
| Warga Senang Koh Wat Bagi-bagi Bingkisan — Keluarga Somat | MentariTV Indonesia | 10 Apr 2024 | **3.118.779** | 5:48 | Cerita karakter 3D keluarga, konflik kecil, dialog, dan resolusi hangat | https://www.youtube.com/watch?v=GmOQ1EOnW6Y |
| Ini Yang Terjadi Jika PKI Berkuasa | PinterPolitik TV | 19 Mar 2021 | **2.547.208** | 13:24 | Infografik sejarah-politik, arsip, peta, dan narasi investigatif | https://www.youtube.com/watch?v=zwXtUSRlMd0 |
| Operasi Intelijen di Balik Lengsernya Gus Dur | PinterPolitik TV | 20 Dec 2021 | **1.274.061** | 8:54 | Struktur dokumenter: kronologi, dokumen/visual pendukung, dan ketegangan bertahap | https://www.youtube.com/watch?v=W96faxTawqE |
| Mengapa Masakan Indonesia Enak-enak? | Kok Bisa? | 19 Oct 2016 | **1.920.500** | 4:04 | Topik budaya yang dekat dengan penonton; visual makanan dan proses dibuat menggugah | https://www.youtube.com/watch?v=jA_BTgU4C0o |
| DUA DUNIA: Tumb4l Malam Satu Rogo (Full Movie) | Ubur-ubur Tidur | 22 Jul 2024 | **2.092.264** | 1:35:11 | Narasi horor panjang; pelajaran utamanya adalah retensi cerita dan pengembangan konflik, bukan recipe pendek | https://www.youtube.com/watch?v=ZI4m3P_R0SY |
| Pesawat ke Jakarta — Wus Wus Wus! | The Dovi Family (Indonesia) | 13 Aug 2026 | **47.224.271** | 3:31 | Animasi lagu/cerita 3D anak dengan views sangat tinggi; karakter keluarga, set-piece perjalanan, pengulangan musik, dan pesan sosial. Pakai sebagai benchmark cerita/retensi, bukan target code-only langsung | https://www.youtube.com/watch?v=YkKBHGUp1Gc |
| 13 DETIK PART 6 | Dhot Design (Indonesia) | 27 Nov 2026 | **13.581.092** | 10:13 | Serial animasi sekolah stylized dengan episode berantai/cliffhanger; laju serialisasi tampak sangat kuat pada pasar lokal | https://www.youtube.com/watch?v=S2LJD-pAhoE |
| Karyawan Baru Kakak Gue: Dinosaurus (Bagian 1/3) | Kacaurus (Indonesia) | 15 Nov 2026 | **1.409.027** | 1:40 | Serial animasi 2D pendek dari kreator baru: POV orang pertama, premis absurd yang spesifik, pembuka konkret, dan cliffhanger ke bagian berikut | https://www.youtube.com/watch?v=429WBU79dpI |
| Misteri Dokter Arya — Sosok Misterius Penyelamat Nyawa | Rizky Riplay (Indonesia) | 12 Dec 2026 | **3.154.528** | 18:15 | Kartun cerita horor/misteri panjang: judul karakter + teka-teki, narasi episodik, visual reusable; adaptasi harus menghindari gore dan memastikan sumber cerita/hak aman | https://www.youtube.com/watch?v=pVsfomoJJg8 |

### 13.3 Global sebagai pembanding gaya

| Judul | Channel | Tanggal terbit | Views saat diperiksa | Durasi | Pola utama | Link |
|---|---|---:|---:|---:|---|---|
| WW2 — OverSimplified (Part 1) | OverSimplified | 15 Mar 2018 | **106.312.362** | 13:45 | Karakter sejarah sederhana, peta yang bergerak, humor kering, sebab-akibat cepat | https://www.youtube.com/watch?v=_uk_6vfqwTA |
| Can you solve the prisoner hat riddle? | TED-Ed | 5 Oct 2015 | **37.542.997** | 4:34 | Puzzle menjadi cerita; visual berfungsi sebagai papan logika yang hidup | https://www.youtube.com/watch?v=N5vJSNXPEwA |
| Hacker — Animator vs. Animation 12 | Alan Becker | 13 Sep 2025 | **34.330.647** | 16:23 | Stickman meta-animation; karakter berinteraksi dengan antarmuka dan animator | https://www.youtube.com/watch?v=kXtvcYDR1us |
| The Israel-Palestine conflict: a brief, simple history | Vox | 20 Jan 2016 | **27.950.244** | 10:19 | Collage editorial, peta, arsip, zoom, dan narasi yang padat | https://www.youtube.com/watch?v=iRYZjOuUnlU |
| Nikola Tesla — Limitless Energy & the Pyramids of Egypt | After Skool | 15 Oct 2019 | **10.582.148** | 29:14 | Whiteboard/hand-drawn sebagai progres berpikir visual | https://www.youtube.com/watch?v=Ft1waA3p2_w |
| This AI Company Has No Shame | Kurzgesagt – In a Nutshell | 3 Dec 2026 | **10.978.181** | 6:26 | Vector explainer premium: metafora visual, skala, dan transisi mulus | https://www.youtube.com/watch?v=_Jm620Z6wyo |
| Something Is Very Wrong Inside Neptune | Kurzgesagt – In a Nutshell | 1 Dec 2026 | **8.248.443** | 14:00 | Misteri sains dengan visual objek tunggal yang dibedah dan diperbesar | https://www.youtube.com/watch?v=or7HNFrK3Lg |
| The Most Terrifying Virus on Earth | Kurzgesagt – In a Nutshell | 15 Dec 2026 | **6.278.415** | 15:59 | Tren sangat baru per Desember 2026; hook bahaya + mekanisme biologis visual | https://www.youtube.com/watch?v=h_eoe--f5Jk |
| How do microSD Cards Store 2 TB in such a TINY space? | Branch Education | 21 Aug 2026 | **1.797.838** | 6:07 | 3D cutaway, zoom dari produk ke struktur mikro, label presisi | https://www.youtube.com/watch?v=9kM3mnxrMMM |
| How the Grumman F-14 Tomcat Works | Animagraffs | 21 Aug 2026 | **1.846.070** | 46:00 | Bedah teknis panjang berbasis 3D; referensi untuk exploded view dan pacing bab teknis | https://www.youtube.com/watch?v=n9-5G4bS0X4 |
| The 10-Second Time Machine | Zack D. Films | 18 Jul 2026 | **8.308.913** | 6:08 | Narasi 3D yang sangat visual; aspirasional. Bukan bukti bahwa gaya ini dapat direproduksi murah hanya dengan kode | https://www.youtube.com/watch?v=7rd6HWqvaHQ |
| Typography Tutorial — 10 rules to help you rule type | The Futur | 5 Nov 2016 | **2.179.559** | 3:34 | Tipografi menjadi aktor: teks mendemonstrasikan aturan yang sedang dibahas | https://www.youtube.com/watch?v=QrNi9FmdlxY |
| Don't Watch An Anime Called Boku — Typography | dondonini | 21 Nov 2011 | **6.484.632** | 1:51 | Kinetic typography lirik; contoh historis kuat, tetapi hak audio harus diperhatikan dan tidak untuk disalin | https://www.youtube.com/watch?v=0T6go6EOuG4 |
| Saian — Feleğin Çemberine 40 Kurşun: Kinetik Tipografi | Egemen SOYLU | 3 Oct 2011 | **5.251.994** | 3:12 | Kinetic typography musik; pelajaran pada ritme kata dan komposisi teks | https://www.youtube.com/watch?v=zhvnwTmcQMI |

### 13.4 Sintesis pola viral

Pola yang berulang lintas channel Indonesia dan global:

1. **Pertanyaan dibaca dalam 1–3 detik.**  
   Judul dan frame awal harus langsung menyatakan masalah, bukan logo atau intro panjang.

2. **Satu kalimat narasi = satu perubahan visual utama.**  
   Visual literal yang berubah mengikuti kata membuat video terasa “bergerak” meskipun tidak memakai efek mahal.

3. **Objek tunggal yang menjadi benang merah.**  
   Bulan, peta, garis waktu, karakter, gelombang, chip, atau huruf besar dibawa dari awal sampai akhir.

4. **Skala dibuat terasa.**  
   Timeline 200.000 tahun, zoom dari produk ke nano, dan counter angka besar memberi rasa “wow” tanpa selalu membutuhkan 3D fotorealistik.

5. **Bab kecil dengan pertanyaan susulan.**  
   Setiap 20–45 detik ada jawaban parsial lalu pertanyaan baru. Ini pola retensi penting untuk explainer menengah/panjang.

6. **Teks layar bukan subtitle penuh.**  
   Kata kunci, angka, nama, dan label mekanisme tampil lebih besar daripada caption biasa.

7. **Suara adalah editor.**  
   Pergantian scene, pop teks, dan kamera mengikuti penekanan kata. Musik menjadi latar, bukan penutup narasi.

8. **Stickman yang viral bukan stickman diam.**  
   Karakternya memiliki aksi, prop, ekspresi, dan tujuan. BBU Lite sudah menangkap pola ini; perbedaan utamanya adalah konsistensi rig dan background berlapis.

9. **Format pendek tetap butuh cerita.**  
   Contoh Dovi Family menunjukkan cerita sederhana yang jelas dapat mengalahkan dekorasi teknis yang rumit.

10. **Di Indonesia, animasi serial panjang juga sedang memperoleh views sangat besar.**  
    Sampel terbaru Dhot Design menunjukkan cerita sekolah yang episodik dan cliffhanger; Rizky Riplay memakai narasi horor/misteri; Kacaurus memakai POV orang pertama dan premis absurd; Dovi Family menggabungkan karakter keluarga, musik, perjalanan, dan pesan sosial. Implikasi untuk framework: sediakan template serial, character bible, episode recap/cliffhanger, bukan hanya explainer satu kali. Ini adalah performa animasi produksi penuh, bukan bukti bahwa HTML sederhana bisa meniru kualitas produksinya.

11. **Gaya Zack D. Films adalah benchmark aspirasi, bukan target smoke test pertama.**  
    Produksi 3D-nya melibatkan tim dan proses yang jauh di luar kemampuan satu skill HTML generik. Framework dapat meniru prinsipnya: satu objek, kamera sinematik, mekanisme yang terlihat, dan narasi hemat.

### 13.5 Pemetaan referensi ke recipe

| Referensi | Recipe turunan yang disarankan |
|---|---|
| Kok Bisa? — alam semesta, mi instan, belajar | `T15`, `T16`, `T21`, `T23` |
| JAES Company — tsunami | `T20`, `T48`, `T49` |
| PinterPolitik | `T16`, `T19`, `T21`, `T30` |
| Zenius | `T12`, `T26`, `T55` |
| Dovi Family/Keluarga Somat | `T40–T47`, `T47` untuk dialogue, `T54` untuk micro-story; pakai karakter/aset original |
| Dhot Design | `T47`, `T54`, `T58`; belajar serialisasi, recurring character, dan cliffhanger, bukan menyalin model/karakternya |
| Kacaurus | `T40`, `T47`, `T54`, `T58`; POV orang pertama, satu premis absurd, penutup menuju episode selanjutnya |
| Rizky Riplay | `T23`, `T40`, `T47`; horror/mystery beat dan visual reusable dengan batas gore yang ketat |
| Kurzgesagt | `T15`, `T49`, `T51`, `T52` |
| Branch Education/Animagraffs | `T48–T50` |
| Vox | `T19`, `T24`, `T30` |
| TED-Ed | `T20`, `T23` |
| After Skool | `T18` |
| OverSimplified | `T16`, `T21`, `T42` |
| Alan Becker | `T40`, `T42`, `T44` hanya sebagai inspirasi meta-animation |
| The Futur/kinetic typography examples | `T01`, `T03`, `T07`, `T08`, `T11`, `T14` |
| Zack D. Films | `T48`, `T49` sebagai target gaya jangka panjang, bukan kewajiban wave pertama |

---

## 14. Rencana implementasi bertahap

### Fase 0 — Bekukan fondasi dan siapkan lingkungan

Tujuan: PC dapat menjalankan doctor/check tanpa mengunduh semua skill.

Tugas:

- [ ] Tambahkan FFmpeg/FFprobe ke PATH atau folder `tools/bin`.
- [ ] Verifikasi versi FFmpeg, codec H.264/AAC, dan filter `loudnorm`, `blackdetect`, `drawtext` bila diperlukan.
- [ ] Verifikasi Python yang sebenarnya dan pasang `uv`.
- [ ] Pin versi Node.js yang dipakai pada dokumentasi lingkungan.
- [ ] Buat `.gitignore` untuk `node_modules`, cache, `.env`, model, dan output besar.
- [ ] Buat `README.md` indeks workspace dan `docs` policies.

Exit criteria:

- `node --version`, `git --version`, `ffmpeg -version`, dan `ffprobe -version` terdokumentasi.
- Tidak ada kredensial di repo.
- Frame QA tool dapat membaca file MP4 contoh.

### Fase 1 — Smoke test dua engine

Tujuan: membuktikan jalur render paling kecil di PC ini.

**HyperFrames smoke test**

1. Buat proyek di `%LOCALAPPDATA%/MY-DESK-VIDEO/projects/2026-12-smoke-hyperframes-5s`.
2. Satu composition 5 detik, 1280×720 atau 1080×1920, teks bergerak, satu audio lokal.
3. Jalankan check/lint, preview bila perlu, snapshot still, lalu render MP4 lokal.
4. Periksa dengan `ffprobe`: durasi, stream, codec, resolusi, fps.
5. Ekstrak frame awal/tengah/akhir dan loudness.

**Remotion smoke test**

1. Buat proyek template kosong di `runtimes/remotion`.
2. Satu composition 5 detik dengan teks, bentuk, dan audio.
3. Render still dan MP4.
4. Bandingkan waktu render, ukuran output, dan kualitas frame dengan HyperFrames.

Exit criteria:

- Kedua engine menghasilkan MP4 yang dapat diputar.
- Perbedaan lisensi dan workflow dicatat di ADR.
- Tidak ada skill komunitas yang dipasang sebelum smoke test engine berhasil.

### Fase 2 — Skill lab dan pemasangan terkendali

Tujuan: menguji skill satu per satu dengan brief yang sama.

Urutan kandidat uji awal (semua tetap harus melewati audit dan persetujuan sebelum instalasi):

1. HyperFrames official core skills dan satu render smoke HyperFrames.
2. `PHANTOMTONYT/motion-design-skills`: pilih 1–2 dari lima `SKILL.md` untuk bake-off style dengan engine sama.
3. idea-to-motion, lalu Showtime sebagai workflow produksi lebih luas.
4. Motionboard sebagai sumber shot recipes, bukan dihitung sebagai skill-style baru.
5. `Cele-san/vox-style-animation` untuk editorial collage; setelah itu pilih satu style dari `claude-animation-skills` dengan setup yang dapat diadaptasi ke Windows.
6. Satu pack iArt yang paling relevan, misalnya `kinetic-typography-skills` atau `javascript-animation-skills`.
7. Satu kandidat Remotion: official Remotion skills atau `claude-remotion-skill`.
8. BBU Stickman Lite sebagai spesifikasi custom.
9. `pulupulu-motion` hanya sebagai evaluasi workflow terpisah setelah renderer, biaya/API, dan syarat aset diperiksa. `carl-motion` dan `motion-tools-and-skills` tetap sumber discovery sampai satu folder spesifik dipilih.

Untuk setiap skill:

- clone dangkal/sparse ke inbox;
- simpan pinned commit;
- baca instruksi dan scripts;
- audit LICENSE/NOTICE;
- jalankan security scan bila memungkinkan;
- install hanya ke proyek contoh;
- gunakan brief smoke yang sama;
- hasilkan still/contact sheet;
- simpan scorecard.

Exit criteria:

- `skills.lock.yaml` selalu mutakhir dan berisi commit, lisensi, status, dan hasil test.
- Tidak ada skill yang langsung terpasang global tanpa audit.
- Skill yang gagal tetap tercatat dengan alasan, bukan dihapus diam-diam.

### Fase 3 — Pipeline audio Bahasa Indonesia

Tujuan: memilih jalur voice-over yang benar-benar bekerja di PC ini.

Tugas:

1. Mulai dengan voice-over rekaman pengguna atau file contoh berlisensi jelas.
2. Jalankan faster-whisper atau whisper.cpp untuk word timestamps.
3. Ubah output menjadi `timing.json` shared.
4. Uji caption/karaoke di 9:16.
5. Uji Piper Indonesia hanya setelah lisensi suara lulus audit.
6. Uji VoxCPM2 secara terpisah dengan teks pendek dan pengukuran VRAM/RAM/waktu.
7. Uji Edge TTS hanya sebagai prototipe online bila pengguna menyetujuinya.

Exit criteria:

- Satu MP4 9:16 dengan narasi Indonesia dan caption yang mengikuti kata.
- Report loudness dan durasi tersedia.
- Tidak ada klaim “offline” untuk jalur online.

### Fase 4 — Wave 1: 12 recipe prototipe

Prioritas recipe awal:

- `T01` hook title;
- `T02` logo reveal;
- `T06` lower third;
- `T07` kinetic quote;
- `T08` karaoke caption;
- `T11` masked line reveal;
- `T15` Kok Bisa-inspired explainer;
- `T17` BBU stickman;
- `T18` hand-drawn stroke-on;
- `T25` bar chart race;
- `T33` website-to-launch;
- `T54` vertical fact 15 detik.

Exit criteria per recipe:

- preview/still dapat dibaca;
- render MP4 lulus ffprobe;
- audio tidak clipping;
- teks tidak terpotong di safe area;
- metadata recipe lengkap.

### Fase 5 — Wave 2: 30 recipe dan skill bake-off

- Porting recipe prioritas antara HyperFrames dan Remotion.
- Uji iart packs secara selektif.
- Uji Motionboard recipes.
- Uji OrenCut components di Remotion.
- Uji Video Shotcraft hanya pada template yang lisensinya jelas.
- Tambahkan data chart, peta, UI walkthrough, dan B-roll talking-head.

Exit criteria:

- Matriks engine berdasarkan waktu render, kualitas, kemudahan revisi, dan lisensi.
- Recipe duplikat digabung atau salah satu ditandai deprecated.

### Fase 6 — Wave 3: katalog 60 recipe dan custom router skill

- Lengkapi 60 recipe sampai status `verified` untuk subset yang benar-benar lulus.
- Buat skill custom OpenCode: `motion-router`.
- Router memilih:
  1. engine,
  2. style pack,
  3. recipe,
  4. jalur audio,
  5. kandidat skill,
  berdasarkan brief dan keterbatasan lisensi/hardware.
- Buat halaman indeks katalog dengan thumbnail/contact sheet.
- Tambahkan perintah smoke satu klik per engine bila memungkinkan.

Exit criteria:

- Pengguna/agent dapat memilih recipe dari katalog tanpa membaca seluruh repo eksternal.
- Setiap recipe verified memiliki contoh output, lisensi aset, dan prompt uji.
- Skill yang belum lulus tetap berada di backlog, bukan dipromosikan karena popularitas.

---

## 15. Matriks uji skill satu per satu

Setiap skill harus menerima brief standar berikut sebelum dibandingkan.

### 15.1 Brief standar

| Test | Brief | Tujuan |
|---|---|---|
| S1 | Video 5 detik 16:9: judul “Halo Motion” masuk dengan easing bagus, lalu keluar bersih | Apakah skill memahami render contract dan menghasilkan MP4 dasar |
| S2 | Video 15 detik 9:16: satu fakta sejarah Indonesia, voice-over file lokal, 3 scene, caption per kata | Apakah timing audio dan safe area bekerja |
| S3 | Video 30 detik 16:9: data penjualan 2019–2026 menjadi bar chart dengan sumber | Apakah angka akurat dan terbaca |
| S4 | Video 20 detik produk fiktif: hook, tiga fitur, CTA | Apakah hierarki visual dan pacing cukup |
| S5 | Talking-head 20 detik: B-roll muncul tepat pada kata kunci | Apakah transcript timing benar |

### 15.2 Metrik scorecard

| Area | Bukti wajib |
|---|---|
| Instalasi | Perintah yang dijalankan, waktu, error, commit yang dipakai |
| Keamanan | File script yang dibaca, scan result, network calls, credential requirement |
| Render | MP4, durasi, codec/resolusi/fps dari ffprobe |
| Visual | Contact sheet awal/tengah/akhir; teks terbaca; tidak ada elemen terpotong |
| Audio | Stream ada bila diminta, loudness, clipping, alignment kata ± toleransi yang disepakati |
| Revisi | Waktu dan jumlah file yang harus diubah untuk mengganti teks/warna |
| Lisensi | License repo, package, font, musik, gambar, dan aset |
| Windows/OpenCode | OS dan agent aktual yang diuji |
| Biaya | API key, credits, subscription, atau biaya per render |
| Kesimpulan | `approved`, `approved with limits`, `needs port`, `rejected`, atau `defer` |

Contoh format issue yang harus dicatat:

```markdown
### EVAL-2026-001 — Motionboard S1
- Commit:
- Engine/version:
- Perintah:
- Hasil render:
- Contact sheet:
- Masalah:
- Lisensi:
- Keputusan:
```

---

## 16. Indexes penemuan lanjutan

Dua repository berikut sangat berguna sebagai indeks, tetapi tidak boleh diperlakukan sebagai bukti keamanan atau keberhasilan lokal.

| Indeks | URL | Isi/catatan |
|---|---|---|
| Awesome Claude Video Skills | https://github.com/zhuyansen/awesome-claude-video-skills | Katalog sangat besar; pada README yang diperiksa memuat ratusan repo dan hasil pengujian E2E ringkas. Label stars/security adalah sinyal kurasi, bukan audit final |
| Awesome Agent Video Skills | https://github.com/clonn/awesome-agent-video-skills | 184 repo pada snapshot katalog, dibagi ke frameworks, promos, explainers, editing, shorts, avatars, stories, motion graphics, scripts, dan music videos |
| Awesome Motion Design Agent Skills | https://github.com/frankxai/awesome-motion-design-agent-skills | Kurasi GSAP, Motion, Remotion, Lottie, Rive, HyperFrames, dan QA; mempunyai daftar skill internal dan katalog pihak ketiga |
| iArt Motion Skills | https://github.com/iart-ai/motion-skills | 56+ skills/19 packs; gunakan sebagai sumber pack yang dapat diuji selektif |

Candidate discovery tambahan yang muncul dari indeks dan layak masuk backlog setelah audit:

- `bangtutorial/bang-motion`
- `Vincentwei1021/video-shotcraft`
- `Vincentwei1021/video-talkcraft`
- `diffusionstudio/lottie`
- `Alisa0808/vox-director`
- `gnipbao/story-to-handdrawn-video`
- `JohnHeibel/ClaudeAnimationBase`
- `lemomo-ai/lemo-opuscar`
- `hi-nikola/hand-drawn-explainer-video-nikola`
- `digitalsamba/claude-code-video-toolkit` — workspace Remotion skills/templates
- `vibe-motion/skills`
- `blixvip/easyedit`
- `geekjourneyx/hyperframes-motion-director`
- `tugrawork-creator/saas-motion-kit`
- `kurbaitaev/ghost-editor`
- `bestagentkits/motion-video-skill`
- `unclejobs-ai/motion-video-skill`
- `pyang5166/gbro-collage-broll`
- `MegaTroll222/VOX-COLLAGE-BROLL`
- `Anil-matcha/vox-ai-motion-graphics-generator` — vox/paper-collage candidate; LICENSE harus diaudit karena katalog mencantumkannya tanpa lisensi yang jelas.
- `iart-ai/data-animation-skills`
- `iart-ai/explainer-video-skills`
- `iart-ai/tiktok-video-skills`
- `iart-ai/ad-video-skills`
- `iart-ai/motion-design-skills`
- `acelera-agency/html-animation`
- `smwbev/framewright`
- `doublesq97-ui/su-card-to-video`
- `gloweaseco-leo/hyperdirector`
- `runesleo/claude-video-kit` — brief/JSON menjadi explainer vertikal bernarasi.
- `louisedesadeleer/cut-video`
- `Kappaemme-git/codex-video-short-maker-skill`
- `AgriciDaniel/claude-gif`
- `toufuim/personal-ip-brand-intro-skill`
- `fernandokaraka/remotion-motion-graphics-skill`
- `resemble-ai/remotion-resemble-skill` — hanya jika provider TTS yang sama disetujui
- `jhartquist/claude-remotion-kickstart`
- `wshuyi/remotion-video-skill`
- `ssrajadh/paperview`
- `coding-ax/docvideoer`
- `Mng-dev-ai/explainer-video`
- `pjecuacion/script-to-video-skill` — script/TTS/timing menjadi composition HyperFrames.
- `centraltowerlabs/diagram-tour`
- `iart-ai/text-message-video-skills`

Daftar discovery tidak menggantikan audit. Bila URL canonical belum dipastikan, kandidat dicatat sebagai “perlu ditemukan ulang dari indeks”.

---

## 17. Risiko, batas, dan keputusan yang masih terbuka

### 17.1 Risiko teknis

| Risiko | Mitigasi |
|---|---|
| HyperFrames masih 0.x dan berubah cepat | Pin versi CLI dan skills dari release yang sama; jangan memakai `@latest` untuk render final |
| Composition memakai CDN/font eksternal | Vendor aset untuk render offline dan reproduksi |
| Skill komunitas memakai HyperFrames lama | Uji snapshot lama tidak cukup; render dengan versi yang dipin framework |
| Remotion package versi berbeda | Satu versi dan satu lockfile per proyek |
| Three.js/WebGL berat di CPU 4 core | Preview 720p, kurangi pixel ratio, batasi particle dan shadow |
| RAM 12 GB penuh oleh browser/model/TTS | Jalankan satu proses berat dalam satu waktu; tutup aplikasi lain saat render panjang |
| FFmpeg belum ada | Fase 0 wajib sebelum smoke test |
| Python launcher belum tentu runtime yang valid | Verifikasi Python/`uv` secara terpisah |

### 17.2 Risiko lisensi

| Risiko | Mitigasi |
|---|---|
| Remotion Company License | Catat status pengguna dan versi LICENSE yang dipasang; pisahkan proyek komersial perusahaan >3 karyawan dari jalur personal |
| GSAP Standard License | Baca ketentuan GreenSock dan jangan menyebut GSAP sebagai Apache/MIT |
| HyperFrames Catalog assets | Audit item per item; simpan kredit |
| Template/media bermerek | Ganti aset bermerek; jangan redistribusi screenshot/logo/footage pihak ketiga |
| Skill tanpa LICENSE | Perlakukan sebagai all-rights-reserved sampai izin jelas ditemukan |
| PolyForm Noncommercial | Hanya untuk riset/personal nonkomersial |
| AGPL/OpenMontage | Evaluasi kewajiban distribusi sebelum integrasi |
| p5.js LGPL | Patuhi LGPL dan simpan notice bila didistribusikan |
| Musik/font/icon/emoji | Metadata per aset dan atribusi |

Kalimat ini bukan nasihat hukum. Untuk penggunaan komersial/didistribusikan, teks LICENSE aktual pada versi yang dipakai harus dibaca penuh.

### 17.3 Risiko audio Bahasa Indonesia

- Kokoro tidak menyelesaikan kebutuhan Indonesia.
- Piper `id_ID` ringan, tetapi lisensi data suara harus dibuktikan.
- VoxCPM2 mendukung Indonesia secara resmi, tetapi model 2B dan 8 GB VRAM dapat menjadi masalah pada RTX 2060 SUPER 8 GB.
- Edge TTS memiliki suara Indonesia yang baik untuk prototipe, tetapi online dan status layanannya tidak setara lisensi model lokal.
- Whisper untuk Bahasa Indonesia harus selalu diuji pada suara target; word timestamp dapat meleset pada nama, angka, dan singkatan.

### 17.4 Keputusan pengguna — dikonfirmasi 19 Desember 2026

| # | Keputusan | Pilihan pengguna | Implikasi untuk framework |
|---|---|---|---|
| 1 | Format utama | **9:16 (Shorts/TikTok) sebagai default; 16:9 tetap tersedia sebagai opsi** | Wizard default 9:16; recipe/style tetap mencantumkan rasio yang didukung masing-masing |
| 2 | Bahasa narasi utama | **Bahasa Indonesia sebagai default; bahasa lain sebagai opsi** (logika sama dengan poin 1) | Audio profile default Indonesia; alignment/caption diuji untuk Indonesia terlebih dahulu |
| 3 | Voice-over awal | **Hybrid/fleksibel**: rekaman pengguna, TTS lokal, atau online sesuai persetujuan | Tier 0–3 tetap berlaku; VO final menjadi master clock bila ada; provider online selalu ditandai biaya/network |
| 4 | Edge TTS untuk prototipe | **Boleh dipakai**; dipilih karena paling siap saat ini, dengan status online dan batas prototipe | UI menandai jalur ini “online”; jangan menjadi ketergantungan final sebelum jalur lokal lulus |
| 5 | Skala penggunaan | **Personal di YouTube/TikTok milik sendiri; kadang promosi app milik sendiri** → individu, bukan organisasi besar | Remotion Free License (individu, boleh komersial) berlaku selama status tetap individu/≤3 orang; evaluasi ulang bila status berubah |
| 6 | Footage AI/video generator | **Belum diputuskan.** Default framework: **code-drawn** | Adapter AI footage tetap opsional, off by default; aktif hanya setelah provider/biaya/privasi/lisensi output disetujui |
| 7 | Watermark | **Tanpa watermark apa pun**, termasuk label “BBU Lite” | “BBU Lite” adalah watermark kecil di spesifikasi stickman lampiran; build custom tidak memakainya; batas Lite (720p, 20 detik) tidak mengikat build custom |
| 8 | Resolusi/fps target | **1080p / 60 fps jika memungkinkan** | 1080p60 untuk scene ringan/2D; 3D berat diukur dulu dan boleh fallback 1080p30; smoke test tetap 720p |

Catatan poin 6 (footage AI): yang dimaksud adalah memakai layanan text-to-video/image generator eksternal (misalnya Veo/Sora/Runway/Kling/Seedance via API) untuk membuat klip, bukan menggambar semua visual dengan kode. Konsekuensinya: butuh API key dan biaya, mengirim prompt/aset ke cloud, hasil output punya ketentuan lisensi/platform masing-masing, dan tidak sepenuhnya deterministik/reproducible seperti code-drawn. Karena framework ini local-first, default-nya code-drawn; dukungan AI footage dibuat sebagai adapter opsional yang hanya aktif per proyek setelah pengguna menyetujui provider, biaya, dan ketentuan lisensinya.

Keputusan ini belum menghalangi Fase 0-1 karena keduanya adalah pemeriksaan lingkungan dan smoke test teknis.

### 17.5 Risiko dan pertanyaan terbuka: layanan AI eksternal

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Data privat terkirim | Footage/voice/wajah bocor atau dipakai untuk training | Default offline; `private-media` hanya per proyek jika membantu kualitas; `personal` dan `secret` tidak dikirim; preview payload; pilih provider yang jelas |
| Biaya tak terkendali | Tagihan layanan opsional (AI footage/TTS) membengkak | LLM runtime = 0; cap hanya untuk layanan berbayar; estimasi sebelum call; cache; mode manual |
| Vendor lock-in | Fitur berhenti saat provider berubah | Adapter tipis; output standar; fallback manual |
| Perubahan terms/harga | Student plan atau connector hilang | Catat tanggal; jangan jadikan dependency; review ulang |
| MCP supply chain | Server membaca/menghapus data atau prompt injection | Allowlist; pin versi; review; least privilege; sandbox; blokir write |
| Region/feature gate | Gemini custom MCP tidak tersedia di Indonesia | Jangan andalkan; cek availability; gunakan chat manual |
| Output tidak deterministik | Render tidak bisa direproduksi | Simpan prompt/model/seed; anggap aset eksternal; QA |
| Lisensi output AI | Tidak boleh dipakai komersial atau perlu atribusi | Baca terms; catat lisensi; jangan distribusi tanpa izin |
| Kualitas/konsistensi | Naskah/visual tidak sesuai brand | Human review; style pack; validator schema |

**Keputusan pengguna (19 Desember 2026):**

- **Akun/AI development:** Claude **Free** (bukan Pro), Gemini **Pro** (jarang dipakai), GitHub Student **Pro gratis**. AI utama untuk development/brainstorming: **Gemini Pro + Antigravity**; tidak perlu API LLM lain.
- **Data:** naskah/ide boleh; **media privat boleh per proyek** jika membantu kualitas video; **personal dan rahasia tidak pernah dikirim**.
- **Budget:** LLM runtime **0** karena memakai langganan Gemini/Antigravity. Budget hanya untuk layanan opsional berbayar seperti AI footage atau TTS online.
- **AI footage:** boleh dipakai jika membantu, tetapi tetap **opsional dan off by default**. Default hanya untuk gaya sinematik/realistis/product; kartun/stickman/explainer tetap code-drawn.
- **MCP:** rekomendasi development/orchestration saja dulu (agent memakai MCP untuk membantu membuat video); belum perlu tombol "connect" di Motion Desk.
- **Lisensi:** belum ada lisensi first-party; semua hak dilindungi sampai diputuskan.

**Pertanyaan yang masih terbuka:**

1. Media privat yang diizinkan: wajah/voice sendiri saja, atau juga aset klien?
2. Gaya mana selain sinematik/realistis/product yang boleh memakai AI footage?
3. Apakah nanti perlu tombol connect di Motion Desk? Rekomendasi: tidak dulu.

---

## 18. Checklist mulai implementasi

### Fase 0

- [ ] Pasang/temukan FFmpeg dan FFprobe.
- [ ] Verifikasi Python dan pasang `uv`.
- [ ] Catat versi seluruh tool di `docs/environment.md`.
- [ ] Buat `.gitignore`.
- [ ] Buat struktur monorepo sesuai Bagian 10 (`apps/`, `packages/`, `runtimes/`, `skills/`, `recipes/`, `catalog/`).
- [ ] Tentukan kebijakan AI: `offline-only` (default) atau adapter opsional; catat di `docs/ai-policy.md`.
- [ ] Pastikan smoke test Fase 1 tidak membutuhkan API key, akun LLM, atau MCP.

### Fase 1

- [ ] Buat smoke project HyperFrames 5 detik.
- [ ] Render still + MP4 lokal HyperFrames.
- [ ] Buat smoke project Remotion 5 detik.
- [ ] Render still + MP4 lokal Remotion.
- [ ] Simpan comparison report.

### Fase 2

- [ ] Clone kandidat ke inbox dengan shallow/sparse bila memungkinkan.
- [ ] Isi skill-card untuk HyperFrames core, idea-to-motion, Showtime, Motionboard.
- [ ] Jalankan static audit.
- [ ] Uji S1 untuk masing-masing skill.
- [ ] Tandai status secara jujur.

### Fase 3

- [ ] Pilih satu audio Indonesia contoh yang haknya jelas.
- [ ] Hasilkan word timestamps.
- [ ] Buat `timing.json`.
- [ ] Buat caption 9:16.
- [ ] Ukur loudness dan periksa clipping.

### Fase 4

- [ ] Implementasikan 12 recipe wave 1.
- [ ] Buat contact sheet untuk setiap recipe.
- [ ] Tandai recipe `prototype` atau `verified` berdasarkan bukti.

---

## Appendix A. Ringkasan pilihan akhir

```text
Engine production utama     : HyperFrames (HTML/GSAP)
Skill prompt-to-video       : idea-to-motion
Studio/video workflow besar : Showtime
Engine kedua                : Remotion (React)
Recipe pack prioritas       : HyperFrames Catalog + Motionboard + iart packs terpilih
Explainer boards            : YouTube-AI-Motion-Graphics (sumber porting)
Remotion components         : OrenCut + official Remotion packages
Stickman Indonesia          : BBU Stickman Lite + Stickman Video Director sebagai pembanding
Audio Indonesia awal        : rekaman pengguna + faster-whisper/whisper.cpp
TTS Indonesia lokal lanjut  : audit Piper; uji VoxCPM2 bila hardware memadai
Security gate               : SkillSpector + review manual + pinned commits
QA                          : ffprobe + frame contact sheet + loudnorm/blackdetect
Lapisan AI eksternal        : opsional; chat/MCP/API di luar jalur render
```

## Appendix B. Sumber primer utama

- HyperFrames: https://github.com/heygen-com/hyperframes
- Skill contoh pengguna `cartoon-audio-short`: https://github.com/Saurav2575/cartoon-audio-short (README mengklaim MIT; root LICENSE tidak ditemukan pada pemeriksaan 19 Dec 2026; kit harus diambil bersama repo)
- Skill gaya sejenis `claude-animated-shorts`: https://github.com/mromidev/claude-animated-shorts (Three.js + Remotion; README menyebut MIT untuk code/docs dan membatasi penggunaan reference frames)
- HyperFrames community skills: https://github.com/heygen-com/hyperframes-community-skills
- HyperFrames launches: https://github.com/heygen-com/hyperframes-launches
- Remotion: https://github.com/remotion-dev/remotion
- Remotion skills: https://github.com/remotion-dev/skills
- Remotion license: https://github.com/remotion-dev/remotion/blob/main/LICENSE.md
- idea-to-motion: https://github.com/georgesmomo/idea-to-motion
- Showtime: https://github.com/FavioVazquez/showtime
- Motionboard: https://github.com/krisyangdev/motionboard
- iArt motion skills: https://github.com/iart-ai/motion-skills
- YouTube AI Motion Graphics: https://github.com/sirioberati/YouTube-AI-Motion-Graphics
- OrenCut: https://github.com/OrenFang/orencut
- Video Shotcraft: https://github.com/Vincentwei1021/video-shotcraft
- Video Talkcraft: https://github.com/Vincentwei1021/video-talkcraft
- Lemo Opuscar: https://github.com/lemomo-ai/lemo-opuscar
- OpenMotion: https://github.com/nexu-io/openmotion
- OpenMontage: https://github.com/OpenMontageInc/OpenMontage
- Orkas VideoStudio: https://github.com/Orkas-AI/Orkas-VideoStudio
- Motion Canvas: https://github.com/motion-canvas/motion-canvas
- Revideo: https://github.com/midrender/revideo
- vawe: https://github.com/vawe-hq/vawe
- Manim Community: https://github.com/ManimCommunity/manim
- FFmpeg: https://github.com/FFmpeg/FFmpeg
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- stable-ts: https://github.com/jianfch/stable-ts
- Piper current: https://github.com/OHF-Voice/piper1-gpl
- Kokoro: https://github.com/hexgrad/kokoro
- Edge TTS: https://github.com/rany2/edge-tts
- VoxCPM: https://github.com/OpenBMB/VoxCPM
- SkillSpector: https://github.com/NVIDIA/SkillSpector
- OSV-Scanner: https://github.com/google/osv-scanner
- skills CLI: https://github.com/vercel-labs/skills
- GSAP skills: https://github.com/greensock/gsap-skills
- LottieFiles motion design skill: https://github.com/LottieFiles/motion-design-skill
- Claude custom connectors: https://claude.com/docs/connectors/custom/remote-mcp
- Gemini custom apps/connected apps: https://support.google.com/gemini/answer/17209137
- OpenCode MCP servers: https://opencode.ai/docs/mcp-servers
- GitHub Student Developer Pack: https://education.github.com/pack
- Higgsfield MCP: https://higgsfield.ai/mcp
- Model Context Protocol: https://modelcontextprotocol.io/

## Appendix C. Catatan penutup planning

Dokumen ini sengaja lebih besar dari daftar link biasa karena masalah utamanya bukan “menemukan repo”, melainkan **memilih, mengaudit, menguji, dan mengubah repo menjadi aset produksi yang dapat dipakai ulang oleh agent**.

Urutan kerja yang benar adalah:

```text
lingkungan → smoke engine → audit skill → smoke skill → pipeline audio ID
→ 12 recipe → 30 recipe → 60 recipe → custom router
```

Jangan membalik urutan ini dengan menginstall puluhan skill global terlebih dahulu. Skill yang belum diuji tidak boleh dianggap sebagai fondasi framework, meskipun repository-nya populer atau videonya viral.

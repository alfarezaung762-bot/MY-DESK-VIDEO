# Pustaka aset 3D Real Setup 1

Pintu masuk untuk semua tokoh, tempat, benda, efek, dan gerakan kamera yang sudah pernah dibuat. **Lihat di sini dulu sebelum membuat yang baru**, dan tambahkan yang baru ke sini setelah selesai. Permintaan pemilik 31 Desember 2026: "agar kita memiliki aset yang terus berkembang di setup ini".

## Mau membuat apa?

| Kebutuhan | Lihat | Kodenya |
|---|---|---|
| Tokoh utama, warga biasa, ekspresi, tangan | [pemeran-setup-1.md](../karakter/pemeran-setup-1.md) | `kit/blender/pemeran.py` |
| Warga berkebaya, berpeci, berblangkon, anak SD | [di bawah](#warga-berbusana-khas) | `kit/blender/busana.py` |
| Pendaki gunung: jaket, ransel, sepatu bertali, kupluk, tongkat | [di bawah](#pendaki-gunung) | `pendaki.py` |
| **Cara berjalan:** maju, mundur, menyamping, menanjak, lari | [cara-jalan.md](../gerak/cara-jalan.md) | `gaya_jalan.py` |
| **Tangan menunjuk dan menghitung** | [tangan-menunjuk.md](../gerak/tangan-menunjuk.md) | `tangan.py` |
| Hutan pegunungan dan kabut | [tempat-dan-benda.md](tempat-dan-benda.md#hutan-pegunungan) | `hutan.py` |
| **Merancang tokoh baru dari nol** | [merancang-tokoh.md](merancang-tokoh.md) | `kit/blender/tokoh_bulat.py` |
| Kucing penghenti waktu, kucing Persia berpita | [di bawah](#hewan) | `kit/blender/hewan_bulat.py`, `kucing_bulu.py` |
| Rumah, gapura, jalan kampung, kamar, perabot | [tempat-dan-benda.md](tempat-dan-benda.md) | `kit/blender/kampung.py` |
| **Satu kota dari udara:** perumahan, masjid, kereta layang, huruf raksasa nama kota | [tempat-dan-benda.md](tempat-dan-benda.md#kota-dari-udara) | `kit/blender/kota_udara.py` |
| Kendaraan, gerobak, payung, benda lain | [tempat-dan-benda.md](tempat-dan-benda.md#benda) | `kendaraan.py`, `panggung.py`, `tempat.py` |
| **Cahaya dan langit:** siang, mendung, senja, malam, dalam rumah, diagram | [PROTOKOL-SETUP-1.md](../PROTOKOL-SETUP-1.md#3-anti-malas) | `cahaya.py` |
| Kembang api, air mancur cahaya, drone, asap | [efek.md](efek.md#malam-dan-kembang-api) | `malam.py`, `tempat.py`, `pesta.py`, `kerumunan.py` |
| Salju, es, embun beku, napas berasap, lumpur | [efek.md](efek.md#salju-dan-es) | `salju.py`, `jalan.py` |
| Waktu berhenti, butir udara, foton, kopi beku | [efek.md](efek.md#waktu-berhenti-dan-sains) | `panggung.py`, `hentikan-waktu` |
| **Hook kamera 0–6 detik** | [hook-kamera.md](../kamera/hook-kamera.md) | – |
| Angle untuk tiap kalimat | [angle-setup-1.md](../kamera/angle-setup-1.md) | `syuting()` di `panggung.py` |
| Adegan yang pesannya mirip | `node kit/pustaka.mjs mirip "<kalimat>"`, [belajar/](../belajar/README.md), [adegan-keren.md](../gaya/adegan-keren.md) | – |
| Bunyi | [kapan-pakai-sfx.md](../suara/kapan-pakai-sfx.md) | `kit/audio/bank_bunyi.py` |
| Tidur, selimut, kaki telanjang | [hook-kamera.md](../kamera/hook-kamera.md#pola-1-bagian-tubuh-dulu-wajah-belakangan) | `kit/blender/tidur.py` |
| Semua fungsi, tanpa kecuali | [indeks-otomatis.md](indeks-otomatis.md) | – |

Mencari satu kata di seluruh repo, termasuk bunyi dan kalimat naskah: `node kit/pustaka.mjs cari payung`.

## Warga berbusana khas

![Enam tokoh dari depan, belakang, samping, dan berlari](busana-khas.jpg)

```python
from busana import khas, hero_batik
o = hero_batik()                 # tokoh utama
w = khas("kebaya"); w.atur(...)  # dipakai persis seperti warga()
b = khas("peci-2", kulit="#DDAE82")   # salinan dengan ciri lain
```

| Panggilan | Ciri | Cocok untuk |
|---|---|---|
| `khas("kebaya")` | Sanggul dengan tusuk konde dan melati, kebaya merah muda berbrokat, selendang, jarik parang | Ibu di pasar, acara, tetangga |
| `khas("kebaya2")` | Kerudung krem, kebaya hijau, jarik kawung | **Tetangga utama** di video salju |
| `khas("peci")` | Peci hitam, baju koko berbordir, sarung kotak | Bapak RT, pulang dari masjid |
| `khas("lurik")` | Blangkon, baju lurik, jarik kawung | Pakde, sesepuh |
| `khas("sekolah")` | Topi dan celana merah, kemeja putih, dasi. Tinggi 78% | Anak SD |

Kainnya mengikuti kaki saat berjalan dan berlari. Kain batiknya dari `kit/blender/batik/` (parang, kawung, mega mendung). **Jangan pakai mega mendung merah**, mirip jubah tokoh anime.

## Pendaki gunung

![Lima pendaki dari depan, belakang, dan samping](pendaki.jpg)

```python
from pendaki import pendaki_utama, teman, Tongkat
o = pendaki_utama()                 # tokoh utama, jaket kuning, penutup leher batik parang
W = [teman(i) for i in range(4)]    # rombongan
g = Tongkat(); g.atur(titik_tangan, titik_tanah)
```

| Panggilan | Ciri | Cocok untuk |
|---|---|---|
| `pendaki_utama()` | Jaket kuning berpundak jingga, tas biru, tali sepatu merah, peluit jingga di tali dada, penutup leher batik | Tokoh utama. Kuning terbaca di hutan hijau, di kabut, dan di malam gelap |
| `teman(0)` | Jaket merah, kupluk merah marun, tas hijau | Pemimpin rombongan |
| `teman(1)` | Kerudung krem, jaket hijau toska, tas ungu | Teman yang kalem |
| `teman(2)` | Jaket ungu, kupluk biru, tas jingga | Teman yang memakai tongkat |
| `teman(3)` | Topi rimba, rambut kuncir, jaket merah muda | Teman yang ceria |

Bagiannya bisa dipasang ke tokoh lain: `ransel(o, warna, matras)`, `sepatu(o, warna, tali)`, `kupluk(o)`, `topi_rimba(o)`, `penutup_leher(o, bahan)`, `perlengkapan(o)` untuk botol, karabiner, dan tudung jaket.

- **Warna jaket teman sengaja jauh dari kuning.** Jangan memberi jaket kuning atau jingga ke orang lain di adegan yang sama.
- **Peluit di tali dada itu benda cerita**, bukan hiasan. Tunjukkan dekat di awal, lalu dipakai di puncaknya.
- Tas menutupi punggung, jadi dari belakang orang dikenali dari **warna tas dan topinya**.

## Hewan

![Kucing Persia dan kucing putih](../karakter/pemeran-kucing.jpg)

| Panggilan | Ciri | Pernah dipakai |
|---|---|---|
| `kucing("putih")` | Putih, bergaris tepi, mata biru. Bisa mengintai, melompat, membeku di udara, dipeluk | Kucing di `hentikan-waktu`: `dapur1`, `gunting`, `selamat` |
| `kucing("persia")` | Bulu helai sungguhan, pita merah, mata biru | Kucing tetangga di `malam-tahun-baru`: `pancur`, `gosong` |
| `Kucing(nama, dasar, belang, putih, mata)` | Warna bebas, untuk kucing baru | – |

Pose melompatnya ada di `kucing_lompat()` (`hentikan-waktu/adegan_a.py`), mata tertawa "^ ^" di `gosong()`. Ikan, udang, cumi, dan jangkrik ada di `mancing-tiga-tempat/blender/makhluk.py`; semut peluru, nyamuk, laba-laba, piranha, dan kapibara di `survival-amazon-24jam/blender/` (gaya lain, jangan dicampur tokohnya).

## Aturan menambah aset

Setiap kali sebuah video selesai, kerjakan ini sebelum menutup pekerjaan:

1. **Pindahkan yang bisa dipakai lagi ke `kit/blender/`.** Yang hanya cocok untuk satu cerita biarkan di proyeknya.
2. **Beri docstring satu kalimat** di tiap fungsi: apa bentuknya dan kapan dipakai.
3. **Tambahkan ke gambar pustaka:** isi `kit/blender/lihat_pustaka.py`, render ulang jenisnya, lalu lihat hasilnya.
4. **Tambahkan barisnya** di berkas pustaka yang sesuai, lengkap dengan nama panggilan dan penilaian pemilik.
5. **Jalankan `node kit/pustaka.mjs`.** Ia menyebutkan fungsi yang belum punya keterangan. Isi sampai kosong.
6. **Jalankan `node kit/studio.mjs check`**, harus 0 masalah.
7. Tokoh baru harus **ditunjukkan sebagai gambar dan disetujui pemilik** sebelum dianimasikan.

```powershell
tools/blender/blender.exe -b --factory-startup -P kit/blender/lihat_pustaka.py -- khas diam explore/umum/khas.png 2400 900 16 0.5,1.4,2.5,3.5
```

Jenisnya: `khas`, `rumah`, `rumah_salju`, `kamar`, `jalan`, `benda`, `banner`, dan `cahaya_<suasana>`. Pakai detik berakhiran `.5` supaya tidak kena blur gerak.

Gerak, tangan, pendaki, dan hutan punya lembarnya sendiri: `kit/blender/lihat_gerak.py`, dengan jenis `jalan_<gaya>`, `tangan_<isyarat>`, `pendaki`, `hutan`, dan `tunjuk_benda`.

**Jangan mengubah `kit/blender/*.py` selagi ada render berjalan.** `lihat_pustaka.py` boleh diubah kapan saja.

# Cara berjalan (3D Real Setup 1)

Sembilan gaya jalan siap pakai untuk `TokohBulat`: maju, mundur, menyamping kiri dan kanan, menanjak, menurun, mengendap, lelah, dan lari. Kodenya `kit/blender/gaya_jalan.py`. Permintaan pemilik 31 Desember 2026: supaya agen lain "bisa meniru cara jalan tuh seperti apa".

![Delapan fase tiap gaya jalan](cara-jalan.jpg)

Tiap baris adalah satu putaran penuh, dua langkah, dibaca dari kiri ke kanan. Garis lantainya berjarak 20 cm: perhatikan telapak yang menempel tidak pernah bergeser dari garisnya.

## Memakainya

```python
from gaya_jalan import Langkah
J = Langkah("mundur")                                  # satu objek per tokoh dan gaya
def pada(t):
    v = round(t + T0, 5); jarak = 0.5 * (v - 3.0)      # meter yang sudah ditempuh
    p = V((0, 2, 0)) + J.arah(180) * jarak             # letak tokoh
    J.atur(o, p, 180, jarak, wajah="ngeri")            # kaki, badan, tangan
```

- **Pose dihitung dari jarak, bukan waktu.** Itu sebabnya telapaknya tidak pernah meluncur, dan tokoh yang berhenti ikut berhenti melangkah.
- `arah` = ke mana ia **menghadap**. Mundur dan menyamping bergerak ke arah lain tanpa memutar badan.
- Tangan bisa dipakai untuk hal lain: isi `kanan=` atau `kiri=` dengan titik dunia, misalnya memegang tongkat.
- Mempercepat atau memperlambat cukup lewat `jarak`. Pakai `halus()` supaya mulai dan berhenti tidak mendadak.

## Memilih gaya

| Gaya | Jarak satu putaran | Cirinya | Pakai saat | Laju wajar |
|---|---|---|---|---|
| `maju` | 0,62 m | Tangan berayun berlawanan dengan kaki, condong 4° | Jalan biasa | 0,9–1,3 m/dtk |
| `mundur` | 0,34 m | Badan ke belakang, kepala menengok lewat bahu, tangan siaga | Takut, menjauh dari bahaya | 0,3–0,6 |
| `samping_kiri`, `samping_kanan` | 0,32 m | Kaki membuka lalu merapat, **tidak pernah bersilang**, tangan melebar | Jalur sempit, tebing, mengintip | 0,3–0,5 |
| `menanjak` | 0,42 m | Lutut diangkat tinggi, condong 17°, pandangan ke atas | Naik gunung, tangga | 0,4–0,7 |
| `menurun` | 0,36 m | Badan menahan ke belakang, pandangan ke kaki | Turun lereng | 0,4–0,7 |
| `mengendap` | 0,37 m | Berjinjit, lutut tinggi, tangan di depan dada | Diam-diam, lucu | 0,2–0,4 |
| `lelah` | 0,29 m | Kaki diseret, kepala menunduk, tangan menggantung | Capek, sedih, kedinginan | 0,2–0,4 |
| `lari` | 1,24 m | Ada saat kedua kaki di udara, tangan menekuk | Panik, gembira | 2,5–3,5 |

## Supaya terlihat hidup

1. **Berangkat dan berhenti pelan.** Setengah detik pertama dan terakhir memakai `halus()`. Jarak berhentinya dibulatkan dengan `J.pas()`, lihat [di bawah](#berhenti-tanpa-meluncur).
2. **Kepala mendahului badan.** Tokoh menengok dulu ke arah tujuan, 0,15 detik kemudian kakinya baru melangkah.
3. **Belok sambil melangkah**, paling banyak 40° per langkah. Berputar di tempat memakai `loncat()`.
4. **Permukaan tidak rata:** tambahkan tinggi tanah ke `p.z`, misalnya `tinggi_tanah(x, y)` di hutan.
5. **Rombongan:** beri tiap orang `fase` berbeda (`J.atur(..., fase=.23 * i)`), kalau tidak mereka berbaris seperti tentara.
6. **Bunyi langkah** jatuh saat telapak menyentuh tanah, yaitu setiap setengah putaran. Lihat [kapan-pakai-sfx.md](../suara/kapan-pakai-sfx.md).

## Berhenti tanpa meluncur

```python
L = J.pas(1.5)                                     # jarak terdekat yang kakinya pas untuk berhenti
jarak = L * halus(mulai, akhir, v)
J.atur(o, p, arah, jarak, berhenti=halus(akhir - .15, akhir + .05, v))
```

`pas()` memilih jarak yang membuat satu telapak tepat di bawah badan dan telapak lain sedang lewat, jadi kakinya tinggal turun. Diukur pada gaya `maju`: geseran telapak turun dari 1,18 cm menjadi 0,04 cm per frame. Tokoh yang lebih kecil: `J.pas(1.5, o.skala)`. Contoh jadinya ada di adegan `contoh` dari `new-setup1`.

## Kesalahan yang harus dihindari

| Yang terlihat | Perbaikannya |
|---|---|
| Kaki meluncur seperti di es | Jangan mengisi `jarak` dengan waktu. Hitung dari letak yang benar-benar ditempuh |
| Mundur terlihat seperti maju yang diputar balik | Pakai gaya `mundur`: langkahnya lebih pendek dan badannya condong lain |
| Kaki meluncur tepat saat berhenti | Jaraknya belum dibulatkan: `L = J.pas(jarak)` |
| Kaki melompat saat mulai atau berhenti jalan | Isi `berhenti` di `J.atur`: 1 → 0 saat berangkat, 0 → 1 saat berhenti, baru ganti ke `o.atur`. Tangan ikut lewat `tangan_ke=(kiri, kanan)` |
| Langkahnya bergetar karena terlalu cepat | Di atas 1,6 m per detik pakai `lari`, jangan `maju` |
| Kaki bersilang saat menyamping | Jangan memakai `maju` yang diputar 90° |
| Lutut menembus kain jarik | `_kain` sudah mengikuti kaki; jangan memakai `lari` untuk tokoh berkain kalau terlihat dekat |
| Tokoh melayang di turunan | Tinggi tanah belum ditambahkan |

## Menambah gaya baru

Tambahkan satu baris di `GAYA` (`gerak`, `L`, `h`, `napak`, `condong`, `ayun`, `pantul`), render lembar delapan fasenya, lalu tambahkan ke gambar dan tabel di atas.

"""Gambar uji konsep habiskan-23-triliun (3 render Blender 5.2 EEVEE 1080x1920):
1. ruang  -> Opsi A (Full Blender 3D: ruangan tumpukan uang Rp23 T + tokoh utama sandal + surat + papan Rp23 T)
2. tokoh  -> Persetujuan tokoh baru (Utama sandal, Utama sepatu merah, Kakek Angkringan)
3. malam  -> Angkringan hangat pukul 23:40 (aspal basah refleksi, serat kayu, bohlam bloom, uap kopi, kedua tokoh)

Pakai:
  tools\\blender\\blender.exe -b --factory-startup -P projects\\konten\\habiskan-23-triliun\\blender\\uji_konsep.py -- <ruang|tokoh|malam> <hasil.png> <W> <H> <sampel>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dasar
from dasar import *
from makhluk import Tokoh


def tokoh_utama(alas="sandal"):
    # Anak muda kota: kaus teal kontras dengan uang merah Rp100k, celana krem-abu gelap, tanpa caping
    return Tokoh(kaus="#1A9AA6", celana="#2E3540", topi=None, kulit="#C58B61", alas=alas)


def tokoh_kakek():
    # Kakek angkringan: kemeja cokelat hangat, sarung/celana gelap, kulit lebih hangat, peci hitam + kumis putih
    k = Tokoh(kaus="#7A5033", celana="#252B33", topi=None, kulit="#B87E56", alas="sandal")
    kep = k.kepala
    # Ganti rambut hitam jadi uban tipis + peci hitam bulat
    PECI = bahan("peci-hitam", "#17181B", 0.78, "#26282E", 35, 0.14, ao=0.5)
    UBAN = bahan("uban-kakek", "#DCD9D0", 0.85, "#B8B4AA", 28, 0.12, ao=0.4)
    # Peci di puncak kepala
    tabung((0, 0.0, 0.225), (0, 0.0, 0.315), 0.138, PECI, kep, 36, 0.08, r2=0.132)
    # Uban samping kiri-kanan (pelipis)
    for x in (-1, 1):
        bola((0.128 * x, 0.02, 0.175), 0.036, UBAN, (0.55, 1.15, 0.85), kep, 16)
        # Kumis putih tipis di atas bibir
        kapsul((0.008 * x, -0.152, 0.106), (0.044 * x, -0.143, 0.098), 0.011, 0.007, UBAN, 0.75, kep, 12)
        # Ubah warna alis ke putih keabuan agar serasi
        k.alis[(0 if x == -1 else 1)].data.materials[0] = UBAN
    return k


def tumpuk_uang(pusat, tinggi_bata=4, kol=2, bar=2, rot=0.0, skala=1.0, benih=1, induk=None):
    """Bata bundel uang Rp100.000 (merah-pink lembut + pita kertas putih krem)."""
    g = kosong("tumpuk-uang", induk, pusat)
    g.rotation_euler = (0, 0, math.radians(rot))
    g.scale = (skala,) * 3
    UANG = bahan("uang-100k", "#D95D6E", 0.72, "#B94456", 26, 0.14, regang=(1, 1, 8), ao=0.55, ao_jarak=0.35, kasar_var=0.12)
    PITA = bahan("pita-uang", "#F2ECE0", 0.82, "#DDD4C2", 20, 0.06, ao=0.4)
    rng = random.Random(benih)
    w, d, h = 0.28, 0.14, 0.062
    for z in range(tinggi_bata):
        for i in range(kol):
            for j in range(bar):
                gx = (i - (kol - 1) / 2) * (w + 0.012) + rng.uniform(-0.008, 0.008)
                gy = (j - (bar - 1) / 2) * (d + 0.012) + rng.uniform(-0.008, 0.008)
                gz = (z + 0.5) * h
                rz = rng.uniform(-4.5, 4.5)
                b = kotak((gx, gy, gz), (w, d, h - 0.002), UANG, rot=rz, induk=g, tumpul=0.005)
                kotak((0, 0, 0), (0.048, d + 0.004, h + 0.001), PITA, rot=0, induk=b, tumpul=0.003)
    return g


def adegan_ruang():
    """Opsi A: Full Blender 3D — ruangan tumpukan uang Rp23 T."""
    mulai(11)
    dasar._BAHAN.clear()
    langit("#1B3B5F", "#7BA8CE", awan=None, kuat=0.35)
    # Ruangan beton + lantai kayu hangat bertekstur AO & roughness variation
    LANTAI = bahan("lantai-kayu", "#8B623D", 0.58, "#5F3F24", 14, 0.22, regang=(1.2, 12.0, 1.0), ao=0.55, ao_jarak=0.5, kasar_var=0.18)
    DINDING = bahan("dinding-beton", "#D8D2C6", 0.82, "#B7AFA2", 5.5, 0.18, regang=(1, 1, 1.6), ao=0.6, ao_jarak=0.75, kasar_var=0.12)
    LIST = bahan("list-kayu", "#4F3722", 0.65, "#362516", 12, 0.18, ao=0.55)
    BESI = bahan("besi-brankas", "#2B323C", 0.34, "#404954", 14, 0.15, Metallic=0.88, ao=0.5, kasar_var=0.1)

    kotak((0, 1.0, -0.05), (9.0, 9.0, 0.1), LANTAI, tumpul=0)
    kotak((0, 3.6, 2.4), (9.0, 0.25, 5.0), DINDING, tumpul=0)
    kotak((-3.2, 0.0, 2.4), (0.25, 9.0, 5.0), DINDING, tumpul=0)
    kotak((3.2, 0.0, 2.4), (0.25, 9.0, 5.0), DINDING, tumpul=0)
    kotak((0, 3.44, 0.12), (8.5, 0.06, 0.24), LIST, tumpul=0.01)

    # Jendela tinggi di kiri membawa berkas sinar pagi hangat
    KUSEN = bahan("kusen", "#3D2B1D", 0.65, ao=0.5)
    CAHAYA_J = bahan_nyala("cahaya-jendela", "#FFF2D6", 6.5)
    kotak((-3.06, 1.4, 2.15), (0.06, 2.2, 2.5), CAHAYA_J, tumpul=0)
    for y in (0.3, 1.4, 2.5):
        kotak((-3.02, y, 2.15), (0.12, 0.09, 2.65), KUSEN, tumpul=0.01)
    for z in (0.9, 2.15, 3.4):
        kotak((-3.02, 1.4, z), (0.12, 2.35, 0.09), KUSEN, tumpul=0.01)

    # Pintu brankas / papan besar Rp23 T di dinding belakang
    kotak((0.0, 3.4, 2.35), (2.4, 0.12, 0.9), BESI, tumpul=0.03)
    EMAS = bahan_nyala("teks-emas", "#FFD23F", 2.8)
    tulisan("Rp23 T", (0.0, 3.31, 2.45), 0.42, EMAS, (90, 0, 0), 0.025)
    tulisan("30 HARI ATAU PENJARA", (0.0, 3.31, 2.09), 0.13, bahan_nyala("teks-putih", "#FFF8EC", 1.8), (90, 0, 0), 0.01)

    # Gunung tumpukan uang Rp100k mengelilingi tokoh (tidak menutupi wajah & kaki!)
    # Turunkan tinggi tumpukan kanan depan sedikit supaya teks "Rp23 T" tidak tersenggol
    posisi_uang = [
        ((-1.55, 1.65, 0), 15, 2, 2, 14, 1.15, 1),
        ((-1.15, 2.25, 0), 21, 2, 2, -8, 1.25, 2),
        ((-1.95, 0.85, 0), 10, 2, 2, 22, 1.1, 3),
        ((1.35, 1.55, 0), 17, 2, 2, -16, 1.18, 4),
        ((1.15, 2.35, 0), 20, 2, 2, 10, 1.24, 5),
        ((1.85, 0.72, 0), 11, 2, 2, -26, 1.1, 6),
        ((-0.48, 2.35, 0), 17, 2, 2, 5, 1.16, 7),
        ((0.46, 2.45, 0), 18, 2, 2, -6, 1.16, 8),
        ((-0.82, 0.45, 0), 4, 2, 1, 28, 1.05, 9),
        ((0.88, 0.32, 0), 5, 2, 1, -18, 1.05, 10),
    ]
    for p, tb, k, b, rt, sk, bn in posisi_uang:
        tumpuk_uang(p, tb, k, b, rt, sk, bn)

    # Meja kayu kecil + sepucuk surat merah/krem di sisi kanan depan tokoh
    MEJA = bahan("meja-kayu", "#6B4728", 0.52, "#462E19", 18, 0.22, regang=(1, 6, 1), ao=0.5, kasar_var=0.14)
    KERTAS = bahan("kertas-surat", "#F7F0DF", 0.78, "#EAE0C9", 12, 0.08, ao=0.35)
    SEGEL = bahan("segel-merah", "#C92C2C", 0.38, Coat_Weight=0.6)
    kotak((0.55, 0.72, 0.62), (0.58, 0.40, 0.04), MEJA, rot=-12, tumpul=0.008)
    for dx in (-0.22, 0.22):
        for dy in (-0.14, 0.14):
            kotak((0.55 + dx * 0.9, 0.72 + dy * 0.9, 0.30), (0.045, 0.045, 0.60), MEJA, tumpul=0.006)
    srt = kotak((0.53, 0.68, 0.655), (0.28, 0.19, 0.012), KERTAS, rot=-20, tumpul=0.003)
    bola((0.0, 0.0, 0.012), 0.025, SEGEL, (1, 1, 0.45), srt, 16)

    # Tokoh utama kaget (atur badan dulu agar t.titik memakai posisi terbaru!)
    t = tokoh_utama(alas="sandal")
    t.atur(lok=(-0.22, 0.95, 0.0), arah=18, miring=5, kepala=(-4, 10, -3), mulut="o", alis=0.95)
    t.atur(
        lok=(-0.22, 0.95, 0.0),
        arah=18,
        miring=5,
        kepala=(-4, 10, -3),
        kiri=t.titik((0.29, -0.22, 1.32)),   # tangan kiri terangkat kaget dekat bahu
        kanan=t.titik((-0.30, -0.24, 0.98)), # tangan kanan menunjuk ke arah surat
        mulut="o",
        alis=0.95,
    )

    # Pencahayaan hangat dari jendela kiri + rim dingin lembut dari kanan
    lampu((-2.85, 1.25, 2.2), (0.1, 1.1, 0.9), 420, 2.2, "#FFE3B3")
    lampu((1.9, -0.6, 2.6), (-0.1, 1.0, 1.1), 115, 2.8, "#BBD8FF")
    lampu((0.0, -2.2, 2.0), (0.0, 0.9, 1.1), 130, 3.0, "#FFF6E6")
    matahari(2.8, "#FFF1DA", (58, 0, -52), 2.5)

    # Berkas kabut cahaya tipis dari jendela (bukan kabut World!)
    kabut_air("#FFE7BE", rapat=0.018, akhir=14, kotak_=((-3.1, -0.5, 0.0), (0.6, 2.8, 3.3)))
    pasang_bloom(kuat=0.45, batas=1.0, ukuran=0.55)

    kam = Kamera(lensa=34, bukaan=3.6)
    kam.lihat((0.08, -3.95, 1.55), (0.0, 1.15, 1.22), fokus=(-0.12, 0.95, 1.25))
    bpy.context.scene["terang"] = 0.25


def adegan_tokoh():
    """Line-up persetujuan tokoh baru: Utama sandal, Utama sepatu merah, Kakek Angkringan."""
    mulai(12)
    dasar._BAHAN.clear()
    langit("#5EB1EC", "#DFF0FA", awan=(0.54, 0.72), kuat=0.85)
    LANTAI = bahan("lantai-studio", "#E8E2D7", 0.72, "#D5CEC0", 6, 0.1, ao=0.55, ao_jarak=0.45, kasar_var=0.08)
    DINDING = bahan("dinding-studio", "#CBD6E2", 0.85, "#B6C4D3", 3, 0.06, ao=0.35)
    PLINTH = bahan("plinth", "#F7F3EA", 0.55, "#EAE3D4", 10, 0.08, ao=0.55)
    TEKS = bahan("teks-gelap", "#1C2430", 0.5)

    kotak((0, 0.8, -0.05), (10, 8, 0.1), LANTAI, tumpul=0)
    kotak((0, 3.6, 2.5), (12, 0.2, 6), DINDING, tumpul=0)
    for x, label in ((-0.96, "AWAL\n(SANDAL)"), (0.0, "NAIK LEVEL\n(SEPATU)"), (0.96, "KAKEK\nANGKRINGAN")):
        tabung((x, 0.0, 0.0), (x, 0.0, 0.08), 0.32, PLINTH, seg=36, tumpul=0.06)
        tulisan(label, (x, -0.58, 0.06), 0.088, TEKS, (58, 0, 0), 0.004)

    u1 = tokoh_utama(alas="sandal")
    u1.atur(lok=(-0.96, 0.0, 0.08), arah=10, kepala=(0, -6, 0), mulut="senyum", alis=0.15)
    u1.atur(lok=(-0.96, 0.0, 0.08), arah=10, kepala=(0, -6, 0), kiri=u1.titik((0.24, -0.14, 0.88)), kanan=u1.titik((-0.24, -0.12, 0.84)), mulut="senyum", alis=0.15)

    u2 = tokoh_utama(alas="sepatu")
    u2.atur(lok=(0.0, 0.0, 0.08), arah=0, kepala=(-2, 0, 2), mulut="tawa", alis=0.4)
    u2.atur(lok=(0.0, 0.0, 0.08), arah=0, kepala=(-2, 0, 2), kiri=u2.titik((0.25, -0.18, 1.04)), kanan=u2.titik((-0.25, -0.14, 0.84)), mulut="tawa", alis=0.4)

    kk = tokoh_kakek()
    kk.atur(lok=(0.96, 0.0, 0.08), arah=-10, kepala=(2, 6, 0), mulut="senyum", alis=0.2)
    kk.atur(lok=(0.96, 0.0, 0.08), arah=-10, kepala=(2, 6, 0), kiri=kk.titik((0.24, -0.16, 0.90)), kanan=kk.titik((-0.24, -0.16, 0.90)), mulut="senyum", alis=0.2)

    # Label atas tiap kepala (pas di dalam frame vertikal 1080x1920!)
    tulisan("TOKOH UTAMA", (-0.48, 0.0, 2.14), 0.14, TEKS, (90, 0, 0), 0.01)
    tulisan("TOKOH BARU", (0.96, 0.0, 2.14), 0.13, bahan("teks-cokelat", "#6E4224", 0.5), (90, 0, 0), 0.01)

    matahari(4.2, "#FFF2DC", (50, -4, 34), 2.4)
    lampu((0.0, -3.2, 2.0), (0.0, 0.0, 1.0), 140, 3.2, "#E8F2FF")
    kam = Kamera(lensa=29, bukaan=5.0)
    kam.lihat((0.0, -6.95, 1.28), (0.0, 0.0, 0.96), fokus=(0.0, 0.0, 1.05))
    bpy.context.scene["terang"] = 0.2


def gerobak_angkringan():
    """Gerobak kayu angkringan bertekstur serat kayu, terpal, bohlam kuning berpendar, kopi & nasi kucing."""
    g = kosong("angkringan")
    KAYU_TUA = bahan("kayu-angkringan", "#7B4F2B", 0.72, "#4B2D17", 18, 0.34, regang=(1.4, 14.0, 1.4), ao=0.65, ao_jarak=0.45, kasar_var=0.2)
    KAYU_MEJA = bahan("kayu-meja-a", "#9E6D43", 0.60, "#6E4828", 16, 0.26, regang=(12.0, 1.4, 1.4), ao=0.55, ao_jarak=0.35, kasar_var=0.18)
    TERPAL = bahan("terpal-biru", "#23538A", 0.78, "#183B63", 8, 0.18, regang=(2, 1, 2), ao=0.5, kasar_var=0.12)
    BESI = bahan("besi-hitam", "#22262B", 0.42, "#353B42", 18, 0.2, Metallic=0.82, ao=0.5)
    KERTAS = bahan("kertas-bungkus", "#E7D5B0", 0.85, "#CFC09E", 14, 0.1, ao=0.4)
    KERAMIK = bahan("gelas-kopi", "#F2EFE8", 0.22, Coat_Weight=0.7)
    KOPI = bahan("kopi-hitam", "#24150E", 0.08, Coat_Weight=1.0)
    BOHLAM = bahan_nyala("bohlam-hangat", "#FFB955", 18.0)

    # Badan gerobak + kaki + roda
    kotak((0, 0.0, 0.72), (1.75, 0.76, 0.56), KAYU_TUA, induk=g, tumpul=0.015)
    kotak((0, 0.0, 1.02), (1.88, 0.88, 0.05), KAYU_MEJA, induk=g, tumpul=0.012)
    for sx in (-0.80, 0.80):
        for sy in (-0.30, 0.30):
            kotak((sx, sy, 0.22), (0.075, 0.075, 0.44), KAYU_TUA, induk=g, tumpul=0.008)
    # Roda kanan-kiri belakang
    for sy in (-0.43, 0.43):
        cincin((0.35, sy, 0.28), 0.26, 0.028, BESI, g, (0, 1, 0), 32)
        for a in range(0, 180, 30):
            kotak((0.35, sy, 0.28), (0.50, 0.022, 0.022), BESI, rot=a, induk=g, tumpul=0.004, sumbu="Y")
    # 4 tiang atap + atap miring
    for sx in (-0.84, 0.84):
        for sy in (-0.38, 0.38):
            h = 1.15 if sy < 0 else 0.98
            kotak((sx, sy, 1.04 + h / 2), (0.055, 0.055, h), KAYU_TUA, induk=g, tumpul=0.006)
    atap = kotak((0, 0.02, 2.13), (2.25, 1.48, 0.05), TERPAL, induk=g, tumpul=0.015)
    atap.rotation_euler = (math.radians(-11), 0, 0)

    # Etalase geser ke kanan belakang dengan rangka kayu terbuka (kakek & wajahnya terlihat jelas!)
    KACA = bahan("kaca-etalase", "#DDEEF8", 0.08, Transmission_Weight=0.82, IOR=1.25, ao=0.0)
    kotak((0.52, 0.10, 1.22), (0.58, 0.36, 0.32), KACA, induk=g, tumpul=0.005)
    for sx in (0.24, 0.80):
        for sy in (-0.07, 0.27):
            kotak((sx, sy, 1.22), (0.032, 0.032, 0.34), KAYU_TUA, induk=g, tumpul=0.004)
    kotak((0.52, 0.10, 1.38), (0.60, 0.38, 0.032), KAYU_TUA, induk=g, tumpul=0.004)
    # Tumpukan nasi kucing & gorengan di depan tengah meja (x = -0.1..0.3)
    NAMPAN = bahan("nampan", "#8B939B", 0.32, Metallic=0.85)
    tabung((0.20, -0.14, 1.05), (0.20, -0.14, 1.08), 0.19, NAMPAN, g, 28, 0.1)
    GORENG = bahan("gorengan", "#C97D2E", 0.82, "#8F5019", 22, 0.35)
    for dx, dy in ((-0.07, 0.02), (0.02, 0.05), (0.07, -0.04), (-0.03, -0.06)):
        kotak((0.20 + dx, -0.14 + dy, 1.105), (0.08, 0.06, 0.03), GORENG, rot=dx * 220, induk=g, tumpul=0.012)
    # Bungkusan nasi kucing di dalam/samping etalase
    for i in range(4):
        kotak((0.46 + (i % 2) * 0.16, 0.02 + (i // 2) * 0.12, 1.095), (0.12, 0.085, 0.06), KERTAS, rot=(i - 1.5) * 10, induk=g, tumpul=0.016)

    # Teko kopi besi & 2 gelas kopi panas di depan
    tabung((-0.52, -0.22, 1.05), (-0.52, -0.22, 1.28), 0.09, BESI, g, 24, 0.1, r2=0.075)
    for gx in (-0.12, 0.08):
        tabung((gx, -0.26, 1.05), (gx, -0.26, 1.155), 0.038, KERAMIK, g, 24, 0.1, r2=0.044)
        tabung((gx, -0.26, 1.148), (gx, -0.26, 1.156), 0.037, KOPI, g, 20, 0)

    # Bohlam gantung oranye hangat berpendar
    tali([(0.0, -0.18, 2.15), (0.0, -0.18, 1.88)], 0.005, BESI, induk=g)
    bola((0.0, -0.18, 1.83), 0.058, BOHLAM, induk=g, seg=20)
    # Bangku kayu panjang di depan gerobak
    kotak((-0.05, -0.92, 0.44), (1.75, 0.34, 0.055), KAYU_MEJA, induk=g, tumpul=0.01)
    for bx in (-0.72, 0.62):
        kotak((bx, -0.92, 0.21), (0.08, 0.28, 0.42), KAYU_TUA, induk=g, tumpul=0.008)

    # Papan kain spanduk sederhana "ANGKRINGAN" (agak terang hangat agar terbaca jelas!)
    SPANDUK = bahan_nyala("spanduk-a", "#F5DFB6", 0.52)
    kotak((0, -0.45, 2.01), (1.55, 0.025, 0.25), SPANDUK, induk=g, tumpul=0.004)
    tulisan("ANGKRINGAN", (0, -0.47, 2.01), 0.16, bahan_nyala("merah-ang", "#C62F28", 0.85), (90, 0, 0), 0.008, g)
    return g


def adegan_malam():
    """Uji visual malam 23:40: kontras dingin-hangat, aspal basah refleksi, serat kayu, bohlam bloom, uap kopi."""
    mulai(13)
    dasar._BAHAN.clear()
    langit("#0C1830", "#1E355A", awan=(0.56, 0.82), kuat=0.32)

    # Aspal basah dengan variasi roughness rendah agar pantulan hangat angkringan muncul!
    ASPAL = bahan("aspal-basah", "#1F242B", 0.32, "#12161B", 9.0, 0.28, ao=0.55, ao_jarak=0.6, kasar_var=0.28, Coat_Weight=0.45)
    TROTOAR = bahan("trotoar", "#626973", 0.72, "#464C54", 12, 0.26, ao=0.6, kasar_var=0.16)
    TEMBOK = bahan("tembok-malam", "#3B424E", 0.85, "#262C35", 6, 0.24, ao=0.65, ao_jarak=0.7)
    kotak((0, 0.0, -0.05), (24, 24, 0.1), ASPAL, tumpul=0)
    kotak((0, 1.5, 0.04), (18, 3.6, 0.16), TROTOAR, tumpul=0.02)
    kotak((-0.8, 3.6, 1.8), (18, 0.3, 3.6), TEMBOK, tumpul=0)

    # Pohon bercabang sederhana di sisi kanan belakang (tidak bulat bola polos!)
    BATANG = bahan("batang-malam", "#4A3422", 0.85, "#2E1E12", 14, 0.36, regang=(1, 1, 6), ao=0.6)
    DAUN = bahan("daun-malam", "#234C32", 0.78, "#163320", 14, 0.22, ao=0.55)
    for p1, p2, r1, r2 in (
        ((2.2, 2.3, 0.1), (2.05, 2.15, 2.35), 0.16, 0.10),
        ((2.05, 2.15, 2.0), (1.35, 1.9, 2.95), 0.09, 0.04),
        ((2.05, 2.15, 2.2), (2.65, 2.0, 3.1), 0.08, 0.04),
        ((2.05, 2.15, 2.2), (1.95, 2.65, 3.15), 0.07, 0.035),
    ):
        kapsul(p1, p2, r1, r2, BATANG, 1, None, 16)
    for px, py, pz, r in ((1.35, 1.9, 3.05, 0.55), (1.85, 2.0, 3.25, 0.68), (2.55, 2.05, 3.15, 0.58), (2.05, 2.5, 3.2, 0.52), (1.55, 2.25, 2.85, 0.45)):
        bola((px, py, pz), r, DAUN, (1.15, 1.0, 0.75), seg=16)

    # Tiang lampu jalan biru dingin di kiri belakang
    TIANG = bahan("tiang-malam", "#2B3038", 0.45, Metallic=0.8)
    tabung((-2.25, 1.35, 0.1), (-2.25, 1.35, 3.8), 0.055, TIANG, seg=18, tumpul=0)
    kapsul((-2.25, 1.35, 3.78), (-1.75, 1.0, 3.88), 0.04, 0.03, TIANG, 1, None, 12)
    bola((-1.72, 0.98, 3.83), 0.08, bahan_nyala("lampu-jalan", "#9FD0FF", 11.0), seg=14)

    # Gerobak angkringan tepat di atas trotoar (z = 0.12)
    g = gerobak_angkringan()
    g.location = (0.0, 1.15, 0.12)

    # Uap kopi sangat halus transparan (tidak seperti bulatan padat!)
    UAP = bahan_nyala("uap-kopi", "#FFEED6", 0.45, 0.045)
    for gx in (-0.12, 0.08):
        for i in range(6):
            bola((gx + 0.024 * math.sin(i * 1.3), 1.15 - 0.26, 1.30 + i * 0.052), 0.016 + i * 0.013, UAP, (1.15, 0.8, 1.75), seg=12)

    # Kakek di belakang gerobak, tersenyum hangat (panggil atur 2x agar tangan pakai pose terbaru!)
    kk = tokoh_kakek()
    kk.atur(lok=(-0.30, 1.78, 0.12), arah=18, kepala=(4, -10, 0), mulut="senyum", alis=0.25)
    kk.atur(lok=(-0.30, 1.78, 0.12), arah=18, kepala=(4, -10, 0),
            kiri=kk.titik((0.20, -0.24, 1.04)), kanan=kk.titik((-0.20, -0.24, 1.04)),
            mulut="senyum", alis=0.25)

    # Tokoh utama duduk di sisi kanan bangku menghadap 3/4 ke kakek & kamera, memegang uang hijau Rp20.000
    # arah=-62 menghadap kiri-depan (-0.88, -0.47) sehingga wajah tersenyum & uang Rp20.000 terlihat jelas!
    u = tokoh_utama(alas="sepatu")
    u.atur(lok=(0.50, 0.06, 0.12), arah=-62, jongkok=0.16, miring=3, kepala=(-2, 16, 0), mulut="senyum", alis=0.22)
    tangan_kiri = u.titik((0.22, -0.30, 1.06))
    tangan_kanan = u.titik((-0.22, -0.26, 0.94))
    u.atur(lok=(0.50, 0.06, 0.12), arah=-62, jongkok=0.16, miring=3, kepala=(-2, 16, 0),
           kiri=tangan_kiri, kanan=tangan_kanan,
           mulut="senyum", alis=0.22)
    # Selembar uang Rp20.000 hijau lembut di tangan kiri tokoh utama
    RP20 = bahan("uang-20k", "#36A86E", 0.62, "#248051", 18, 0.08, ao=0.3)
    kotak(tangan_kiri + V((-0.02, -0.02, 0.045)), (0.14, 0.01, 0.075), RP20, rot=24, tumpul=0.002)

    # Papan jam digital "23:40" jelas terlihat di sisi kiri gerobak (masuk frame!)
    kotak((-0.56, 0.66, 1.82), (0.38, 0.04, 0.165), bahan("panel-jam", "#151A22", 0.35), rot=12, tumpul=0.012)
    tulisan("23:40", (-0.555, 0.632, 1.82), 0.105, bahan_nyala("jam-angka", "#FF6B5A", 3.6), (90, 0, 12), 0.006)

    # Kontras cahaya hangat angkringan vs dingin biru malam
    lampu((0.0, 0.97, 1.92), (0.0, 1.0, 0.6), 310, 0.65, "#FFB352")
    lampu((-0.25, -0.6, 1.22), (0.42, 0.15, 1.15), 55, 1.4, "#FFD69C")
    lampu((-1.72, 0.98, 3.72), (-0.4, 0.8, 0.1), 220, 0.9, "#7FB6FF")  # lampu jalan biru dingin
    matahari(0.55, "#5D87C2", (52, 0, -38), 6.0)                       # cahaya bulan lembut

    # Kabut cahaya hangat tipis di area angkringan (volumetric lokal)
    kabut_air("#FFB968", rapat=0.011, akhir=12, kotak_=((-1.5, -0.4, 0.15), (1.5, 2.3, 2.3)))
    pasang_bloom(kuat=0.58, batas=0.95, ukuran=0.62)

    kam = Kamera(lensa=33, bukaan=3.0)
    kam.lihat((-0.78, -3.75, 1.28), (0.02, 1.12, 1.18), fokus=(0.15, 0.85, 1.15))
    bpy.context.scene["terang"] = 0.36


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    mode, keluar, W, H, sampel = a[0], os.path.abspath(a[1]), int(a[2]), int(a[3]), int(a[4])
    {"ruang": adegan_ruang, "tokoh": adegan_tokoh, "malam": adegan_malam}[mode]()
    siapkan(W, H, sampel, pantulan=True)
    sc = bpy.context.scene
    sc.render.filepath = keluar
    t0 = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"OK {mode} -> {keluar} ({W}x{H}, {sampel} spp) dalam {time.time()-t0:.1f} dtk", flush=True)

"""Bagian 1 v2 — Habiskan Rp23 Triliun dalam 30 Hari (0.00 - 65.10 dtk, 1.953 frame @ 30 fps)
Upgrade besar dari studi 5 YouTube Shorts referensi:
- Turnaround 3 sudut Hero (depan, samping, belakang) — bebas moonwalking saat lari keluar & OTS!
- Pakaian bermotif keren (flanel kotak-kotak terbuka + kaus putih + gesper emas; batik, hijab tunik, flanel merah)
- Skala massal 3-lapis (gudang 24+ palet uang 360°, 55+ warga bakso, 42 kapal pesiar Raja Ampat, 36+ warga dek kapal)
- Latar belakang hidup 5-lapis (warung rencengan, rumah terakota, pagar bambu, tetangga mengintip, kabel, pakis)
- Sinematografi kaya (crane zoom-out, OTS back-view, POV surat murni tanpa pudar, diagonal leading-line laser oranye)
"""
import os, sys, math, random
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import dasar
from dasar import *
import rig_2d
from rig_2d import (
    Tokoh2D, ayun_jalan, ayun_bahu, kedip_otomatis,
    buat_mesh_palet_uang, taruh_inst, sebar_uang_lantai,
    sebar_kerumunan, bidang_cetak, rumah_kampung, tiang_kabel, pakis_foreground,
    buat_mesh_panel_surya, buat_mesh_kardus_sembako,
)


def _gudang_uang(pintu_engsel=False, koridor_lebar=False):
    """Gudang vault raksasa 360° penuh 24+ palet uang instanced + pilar + jendela berkas cahaya + uang berserakan."""
    dasar._BAHAN.clear()
    langit("#4C9EE0", "#E8F4FC", awan=(0.50, 0.78), kuat=0.85)
    LANTAI = bahan("lantai-vault", "#6B5642", 0.44, "#4A3A2B", 10, 0.16, ao=0.62, kasar_var=0.20, Coat_Weight=0.28)
    TEMBOK = bahan("tembok-vault", "#C9BFA9", 0.86, "#A69B84", 5.5, 0.22, ao=0.70, ao_jarak=0.85)
    BAJA = bahan("baja-gudang", "#2A313C", 0.45, Metallic=0.82, ao=0.55)
    JENDELA = bahan_nyala("jendela-vault", "#FFF5DC", 6.2)

    kotak((0, 4.0, -0.05), (22, 24, 0.1), LANTAI, tumpul=0)
    kotak((0, 12.5, 4.2), (22, 0.35, 8.6), TEMBOK, tumpul=0)
    kotak((-7.5, 4.0, 4.2), (0.35, 22, 8.6), TEMBOK, tumpul=0)
    kotak((7.5, 4.0, 4.2), (0.35, 22, 8.6), TEMBOK, tumpul=0)
    kotak((0, 4.0, 8.4), (22, 24, 0.25), BAJA, tumpul=0)
    # Kuda-kuda baja & pilar beton
    for py in (1.5, 5.5, 9.5):
        kotak((0, py, 7.6), (15.0, 0.22, 0.35), BAJA, tumpul=0)
        for px in (-6.8, 6.8):
            kotak((px, py, 4.2), (0.52, 0.52, 8.4), BAJA, tumpul=0)
    # Jendela tinggi kiri memancarkan sinar pagi
    for jy in (2.0, 6.0):
        kotak((-7.28, jy, 4.4), (0.08, 2.2, 2.6), JENDELA, tumpul=0)

    # 24+ palet tumpukan uang INSTANCED membentuk lorong tak berujung!
    me_p = buat_mesh_palet_uang(4, 3, 14)
    k = 0
    for iy, y in enumerate((1.8, 3.3, 5.1, 6.9, 8.7, 10.6)):
        x_kiri = (-5.2, -3.2) if iy < 2 else (-5.2, -3.2, -1.4)
        for x in x_kiri:
            if not (koridor_lebar and iy == 0 and x > -2.5):
                taruh_inst(f"pl_k{k}", me_p, (x, y, 0.0), (k % 3 - 1) * 2.5, (1, 1, 0.9 + (iy % 3) * 0.22))
                k += 1
        x_kanan = (3.4, 5.3) if koridor_lebar else (2.1, 3.9, 5.7)
        for x in x_kanan:
            taruh_inst(f"pl_r{k}", me_p, (x, y, 0.0), (k % 3 - 1) * -2.5, (1, 1, 0.85 + ((iy + 1) % 3) * 0.26))
            k += 1
    # Menara uang belakang tengah
    for bx in (-2.0, 0.0, 2.0):
        taruh_inst(f"pl_b{bx}", me_p, (bx, 11.1, 0.0), 0, (1.15, 1.15, 1.45))

    # Lembaran uang merah berserakan di lantai (foreground detail!)
    sebar_uang_lantai(75, ((-3.2, 3.2), (-1.8, 5.2)), benih=23)

    engsel = None
    if pintu_engsel:
        KUSEN = bahan("kusen-vault", "#49311D", 0.6, ao=0.5)
        kotak((1.85, 6.2, 1.38), (1.42, 0.22, 2.82), KUSEN, tumpul=0.01)
        RUANG_LUAR = bahan_nyala("cahaya-luar", "#E4F4FF", 5.8)
        kotak((1.85, 6.32, 1.38), (1.20, 0.06, 2.60), RUANG_LUAR, tumpul=0)
        engsel = kosong("engsel-pintu", None, (2.44, 6.14, 0.0))
        PINTU = bahan("pintu-vault", "#6B4323", 0.55, "#472A13", 12, 0.22, ao=0.55)
        kotak((-0.59, 0.0, 1.30), (1.18, 0.08, 2.58), PINTU, induk=engsel, tumpul=0.012)
        bola((-1.00, -0.07, 1.18), 0.055, bahan("gagang-emas", "#DFB346", 0.22, Metallic=0.92), induk=engsel, seg=14)

    lampu((-5.8, 2.5, 4.4), (0.5, 2.2, 0.8), 1450, 2.8, "#FFE6BA")
    lampu((0.8, -3.2, 2.8), (0.0, 1.5, 1.2), 280, 3.2, "#EFF6FF")
    lampu((0.0, 5.5, 6.8), (0.0, 5.0, 1.2), 520, 4.2, "#FFF2D8")
    kabut_air("#FFE7BE", rapat=0.008, akhir=18, kotak_=((-7.0, -2.0, 0.2), (7.0, 12.0, 7.2)))
    pasang_bloom(kuat=0.44, batas=1.05, ukuran=0.55)
    return engsel


def _debu_udara(jumlah=22, rentang=((-3.5, 3.5), (-0.5, 6.5), (0.6, 4.5)), warna="#FFE9A8"):
    md = bahan_nyala("debu-ruang", warna, 3.2, 0.55)
    rng = random.Random(11)
    pts = []
    for _ in range(jumlah):
        p0 = V((rng.uniform(*rentang[0]), rng.uniform(*rentang[1]), rng.uniform(*rentang[2])))
        pts.append((bola(p0, rng.uniform(0.008, 0.016), md, seg=8), p0, rng.uniform(0, 6.28), rng.uniform(0.6, 1.4)))
    return pts


def _gerak_debu(pts, t):
    for o, p0, ph, sp in pts:
        o.location = p0 + V((0.1 * math.sin(t * sp + ph), 0.07 * math.cos(t * 0.8 * sp + ph), 0.18 * ((t * 0.1 * sp + ph) % 1.0)))


def _bangun_pohon(p, skala=1.0, benih=1):
    rng = random.Random(benih)
    BT = bahan("batang-pohon", "#5A3B22", 0.85, "#3A2413", 12, 0.35, regang=(1, 1, 6), ao=0.6)
    DN = bahan("daun-pohon", "#2D6B3E", 0.78, "#1F4F2D", 10, 0.22, ao=0.5)
    g = kosong("pohon", None, p)
    g.scale = (skala, skala, skala)
    kapsul((0, 0, 0), (0.04, 0, 1.9), 0.18, 0.11, BT, induk=g, seg=12)
    kapsul((0.02, 0, 1.4), (-0.55, 0.1, 2.35), 0.09, 0.04, BT, induk=g, seg=10)
    kapsul((0.03, 0, 1.55), (0.58, -0.05, 2.45), 0.09, 0.04, BT, induk=g, seg=10)
    for px, py, pz, r in ((0, 0, 2.65, 0.78), (-0.58, 0.08, 2.42, 0.58), (0.60, -0.05, 2.52, 0.62), (0.08, 0.38, 2.35, 0.52)):
        bola((px + rng.uniform(-0.08, 0.08), py, pz), r, DN, (1.15, 0.95, 0.78), induk=g, seg=14)
    return g


# ---------------------------------------------------------------- a1 (0.00 - 4.00s): Gudang Uang Rp23 T 360°
def a1():
    _gudang_uang(False, False)
    hero = Tokoh2D("hero", "hero", alas="sandal", nyala=0.22)
    debu = _debu_udara(22)
    kam = Kamera(lensa=32, bukaan=3.4)

    def perbarui(t):
        _gerak_debu(debu, t)
        bangun = halus(0.15, 0.95, t)
        bahu_r = ayun_bahu(t, 0.5, 3.85, 16, 134, 0.45, 0.5, 5.0, 1.3)
        bahu_l = ayun_bahu(t, 0.58, 3.85, -16, -134, 0.45, 0.5, 5.0, 1.3)
        hero.atur(
            lok=(0.0, 0.85, 0.0), arah=0, hadapan="depan",
            ekspresi="mikir" if t < 0.72 else "kaget", kedip=kedip_otomatis(t, 0.3),
            bahu_r=bahu_r, siku_r=18 + 22 * bangun,
            bahu_l=bahu_l, siku_l=-18 - 22 * bangun,
            kaki_r=4 * bangun, kaki_l=-4 * bangun,
            kepala=kunci(t, (0, 6), (1.0, -8), (2.2, 8), (3.4, 0)),
            napas=0.015 * math.sin(t * 2.4),
        )
        # Crane-down + zoom-out membuka seluruh lorong gudang uang Rp23 T!
        u = halus(0.0, 4.0, t)
        mata = V((0.35, -3.55, 1.48)).lerp(V((-0.45, -5.85, 2.55)), u)
        target = V((0.0, 1.25, 1.22)).lerp(V((0.0, 4.65, 1.75)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.85, 1.25))

    return perbarui, 120 / 30


# ---------------------------------------------------------------- a2 (4.00 - 9.65s): Surat Peringatan (murni tajam!) & Jeruji Penjara
def a2():
    _gudang_uang(False, False)
    hero = Tokoh2D("hero", "hero", alas="sandal", prop_r=("surat", 1.0), nyala=0.22)
    # murni=True -> Shader Emission murni supaya teks merah Rp23 TRILIUN TIDAK PERNAH pudar kena lampu merah penjara!
    surat = bidang_cetak("surat-zoom", "surat_zoom.png", 0.78, 1.04, p=(-0.44, 0.28, 1.38), rot=(0, 0, -4), nyala=0.92, murni=True)
    BESI = bahan("jeruji-besi", "#1A1F26", 0.35, Metallic=0.90, ao=0.5)
    jeruji = kosong("jeruji-grup", None, (0.0, 2.55, 4.8))
    for x in (-1.6, -1.06, -0.53, 0.0, 0.53, 1.06, 1.6):
        tabung((x, 0, -1.8), (x, 0, 1.8), 0.044, BESI, jeruji, 12, 0)
    for z in (-1.2, 0.0, 1.2):
        kotak((0, 0, z), (3.5, 0.08, 0.08), BESI, induk=jeruji, tumpul=0)
    lamp_merah = lampu((0.0, -1.2, 2.5), (0.0, 1.5, 1.2), 0.0, 2.2, "#FF3D2E")
    kam = Kamera(lensa=34, bukaan=2.8)

    def perbarui(t):
        bahu_r = ayun_bahu(t, 0.15, 5.5, 18, 118, 0.55, 0.4, 5.0, 1.8)
        siku_r = kunci(t, (0.0, 12), (0.75, 42), (4.6, 52), (5.65, 48))
        bahu_l = ayun_bahu(t, 0.25, 5.5, -14, -122, 0.55, 0.4, 4.5, 1.6)
        siku_l = kunci(t, (0.0, -12), (0.85, -48), (4.6, -62), (5.65, -58))
        panik = t > 2.2
        goyang = 0.020 * math.sin(t * 28.0) * math.exp(-max(0, t - 4.75) * 4.5) if t > 4.75 else 0.0
        hero.atur(
            lok=(0.56, 0.55, 0.0), arah=-8, hadapan="depan",
            ekspresi="panik" if panik else "kaget", kedip=kedip_otomatis(t, 1.1),
            bahu_r=bahu_r, siku_r=siku_r, bahu_l=bahu_l, siku_l=siku_l,
            kepala=4 * math.sin(t * 4.5) if panik else -3, napas=0.014 * math.sin(t * 3.0),
            rot_prop_r=6 * math.sin(t * 2.5),
        )
        u_sr = halus(0.08, 0.55, t)
        surat.scale = (u_sr, u_sr, u_sr)
        surat.location = (-0.44 - 0.06 * halus(2.2, 4.5, t), 0.28, 1.38 + 0.02 * math.sin(t * 2.0))
        uj = halus(4.35, 4.82, t)
        jeruji.location = (0.0, 2.55, 5.2 - 3.65 * uj)
        lamp_merah.data.energy = 260 * uj
        u = halus(0.0, 5.65, t)
        mata = V((-0.18, -3.48, 1.44)).lerp(V((0.0, -4.65, 1.46)), u) + V((goyang, 0, goyang * 0.7))
        target = V((-0.10, 0.35, 1.38)).lerp(V((0.0, 0.95, 1.28)), u)
        kam.lihat(mata, target, fokus=(0.15, 0.45, 1.32))

    return perbarui, 170 / 30


# ---------------------------------------------------------------- a3 (9.65 - 15.45s): Celengan X & BERBALIK BADAN LARI KELUAR!
def a3():
    engsel = _gudang_uang(pintu_engsel=True, koridor_lebar=True)
    hero = Tokoh2D("hero", "hero", alas="sandal", prop_r="surat", nyala=0.22)
    cb = kosong("celengan", None, (-0.56, 0.75, 1.32))
    PINK = bahan("celengan-pink", "#F28BA8", 0.30, Coat_Weight=0.88, ao=0.4)
    MERAH_X = bahan_nyala("silang-merah", "#E5382C", 2.2)
    bola((0, 0, 0), 0.33, PINK, (1.26, 0.90, 0.94), induk=cb, seg=24)
    tabung((0.34, 0, -0.02), (0.48, 0, -0.02), 0.13, PINK, cb, 20, 0.15)
    for sx in (-0.20, 0.20):
        for sy in (-0.17, 0.17):
            tabung((sx, sy, -0.20), (sx, sy, -0.42), 0.06, PINK, cb, 14, 0.1)
    xg = kosong("x-merah", cb, (0, -0.44, 0.0))
    kotak((0, 0, 0), (0.80, 0.06, 0.12), MERAH_X, rot=45, induk=xg, tumpul=0.01, sumbu="Y")
    kotak((0, 0, 0), (0.80, 0.06, 0.12), MERAH_X, rot=-45, induk=xg, tumpul=0.01, sumbu="Y")
    kam = Kamera(lensa=34, bukaan=3.4)

    def perbarui(t):
        buka = halus(2.95, 3.65, t)
        engsel.rotation_euler = (0, 0, math.radians(-105 * buka))
        cb.rotation_euler = (0, 0, math.radians(22 * math.sin(t * 2.1)))
        sc_x = 1.0 + 0.10 * math.sin(t * 7.5) if t < 3.15 else max(0.001, 1.0 - halus(3.15, 3.6, t))
        xg.scale = (sc_x, sc_x, sc_x)
        cb.location = (-0.56, 0.75, 1.32 + 0.05 * math.sin(t * 2.5))

        if t < 3.05:
            # 0..3.05s: hadap depan menolak celengan
            hero.atur(
                lok=(0.52, 0.55, 0.0), arah=-6, hadapan="depan",
                ekspresi="panik" if t > 1.8 else "mikir", kedip=kedip_otomatis(t, 0.5),
                bahu_r=ayun_bahu(t, 0.1, 3.0, 22, 108, 0.4, 0.35, 12.0, 2.2), siku_r=32,
                bahu_l=-18, siku_l=-18, kepala=10 * math.sin(t * 4.2), napas=0.014 * math.sin(t * 2.8),
            )
        elif t < 3.70:
            # 3.05..3.70s: BERBALIK BADAN 3/4 samping kanan menuju pintu!
            u_l = halus(3.05, 5.65, t)
            g = ayun_jalan(t - 3.05, freq=3.6, amp=30.0)
            hero.atur(lok=(0.52 + 1.35 * u_l, 0.55 + 5.1 * u_l, 0.0), arah=-8, hadapan="samping", ekspresi="panik", **g)
        else:
            # 3.70..5.80s: BERLARI MENJAUH TAMPAK BELAKANG (rambut belakang + punggung kemeja flanel!)
            u_l = halus(3.05, 5.65, t)
            g = ayun_jalan(t - 3.05, freq=3.6, amp=30.0)
            hero.atur(lok=(0.52 + 1.35 * u_l, 0.55 + 5.1 * u_l, 0.0), arah=0, hadapan="belakang", **g)

        u = halus(0.0, 5.8, t)
        mata = V((-0.18, -4.85, 1.48)).lerp(V((0.75, -1.65, 1.62)), u)
        target = V((0.0, 0.85, 1.24)).lerp(V((1.65, 5.25, 1.30)), u)
        kam.lihat(mata, target, fokus=(0.8, 1.2, 1.25))

    return perbarui, 174 / 30


# ---------------------------------------------------------------- b1 (15.45 - 23.65s): Bakso Gratis — ZOOM-OUT 55+ WARGA!
def b1():
    dasar._BAHAN.clear()
    langit("#2D8AD8", "#CFE9FA", awan=(0.48, 0.78), kuat=1.06)
    LANTAI = bahan("paving-alun", "#A69E92", 0.72, "#877F74", 12, 0.22, ao=0.55)
    RUMPUT = bahan("rumput-alun", "#4B9446", 0.88, "#367231", 14, 0.25, ao=0.5)
    kotak((0, 4.0, -0.05), (42, 42, 0.1), LANTAI, tumpul=0)
    kotak((0, 14.5, -0.03), (42, 12, 0.12), RUMPUT, tumpul=0)
    # Latar 5-lapis: rumah/warung kampung, tiang listrik + kabel, pohon, bendera umbul-umbul!
    for rx, rw, at in ((-8.2, "#EADCC3", "#BA4B32"), (-3.0, "#F2E4C9", "#9C422B"), (3.2, "#DFE6EC", "#B54A30"), (8.5, "#EADCC3", "#8E3A25")):
        rumah_kampung((rx, 11.8, 0.0), 0, rw, at, warung=(rx == 3.2))
    for px in (-6.8, -1.2, 5.8, 9.2):
        _bangun_pohon((px, 9.5, 0.0), 1.2, int(px + 20))
    tiang_kabel([(-8.0, 8.2), (0.0, 8.2), (8.0, 8.2)], z=5.0)
    # Umbul-umbul merah-putih di atas alun-alun
    MR = bahan("bend-m", "#E5382C", 0.65); PT = bahan("bend-p", "#FFFFFF", 0.65)
    tali([(-5.5, 2.8, 3.8), (0.0, 2.8, 3.45), (5.5, 2.8, 3.8)], 0.015, bahan("tali-b", "#222222", 0.8))
    for i in range(11):
        bx = -5.0 + i * 1.0
        bz = 3.45 + 0.35 * (bx / 5.5) ** 2
        kotak((bx, 2.8, bz - 0.14), (0.28, 0.02, 0.24), MR if i % 2 == 0 else PT, tumpul=0)

    # 5 Gerobak bakso berderet
    KAYU = bahan("kayu-bakso", "#8C582D", 0.65, "#59351A", 16, 0.28, ao=0.6)
    KAYU_T = bahan("kayu-atas", "#B8814C", 0.54, ao=0.5)
    BESI = bahan("besi-bakso", "#262B33", 0.30, Metallic=0.88)
    KACA = bahan("kaca-bakso", "#E5F3FC", 0.05, Alpha=0.14, Coat_Weight=1.0, ao=0.0)
    KACA.surface_render_method = "BLENDED"
    TERPAL = bahan("terpal-merah", "#C9342B", 0.72, "#9B231C", 8, 0.16, ao=0.5)
    for gx, gy in ((-4.8, 3.8), (-2.4, 3.8), (0.0, 3.8), (2.4, 3.8), (4.8, 3.8)):
        g = kosong("gerobak-bakso", None, (gx, gy, 0.0))
        kotak((0, 0, 0.72), (1.72, 0.78, 0.56), KAYU, induk=g, tumpul=0.012)
        kotak((0, 0, 1.02), (1.84, 0.88, 0.05), KAYU_T, induk=g, tumpul=0.01)
        for sx in (-0.78, 0.78):
            for sy in (-0.30, 0.30):
                kotak((sx, sy, 0.22), (0.07, 0.07, 0.44), KAYU, induk=g, tumpul=0.006)
        cincin((0.35, -0.44, 0.27), 0.26, 0.026, BESI, g, (0, 1, 0), 22)
        for sx in (-0.82, 0.82):
            for sy in (-0.36, 0.36):
                kotak((sx, sy, 1.56), (0.05, 0.05, 1.08), KAYU, induk=g, tumpul=0.005)
        at = kotak((0, 0.02, 2.12), (2.1, 1.25, 0.06), TERPAL, induk=g, tumpul=0.01)
        at.rotation_euler = (math.radians(-8), 0, 0)
        tabung((-0.38, -0.05, 1.05), (-0.38, -0.05, 1.40), 0.21, bahan("dandang", "#BFC8D1", 0.22, Metallic=0.92), g, 20, 0.08)
        kotak((0.40, 0.05, 1.25), (0.62, 0.38, 0.38), KACA, induk=g, tumpul=0.004)
    bidang_cetak("papan-bakso", "papan_bakso.png", 2.9, 0.68, p=(0.0, 3.12, 2.38), nyala=0.22)

    # Tokoh utama + 2 warga bermotif keren (jarak aman, tidak bertabrakan mangkuk!)
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("bakso", 1.1), nyala=0.16)
    w1 = Tokoh2D("w1", "warga1", prop_l=("bakso", 0.95), skala=1.02, nyala=0.16)
    w2 = Tokoh2D("w2", "warga2", prop_r=("bakso", 0.95), skala=0.98, nyala=0.16)

    # 56+ WARGA INSTANCED memenuhi seluruh alun-alun (SKALA MASSAL 3-LAPIS!)
    rng = random.Random(290)
    crowd_xy = []
    for row_y in (1.4, 2.35, 5.15, 6.25, 7.35):
        n_row = 12 if row_y > 4 else 10
        for i in range(n_row):
            x = -6.0 + (12.0 / (n_row - 1)) * i + rng.uniform(-0.22, 0.22)
            if row_y < 3.0 and abs(x) < 1.85:
                continue  # beri ruang bersih untuk Hero, w1, w2
            crowd_xy.append((x, row_y + rng.uniform(-0.18, 0.18), 0.0, rng.uniform(-12, 12)))
    crowd = sebar_kerumunan(crowd_xy, "crowd_bakso", benih=12, nyala=0.15)
    # Foreground pakis pojok bawah
    pakis_foreground((-2.45, -1.55, 0.0), 1.15, 1)
    pakis_foreground((2.55, -1.65, 0.0), 1.10, 2)

    matahari(5.0, "#FFF1DA", (48, -8, 36), 1.6)
    lampu((0.0, -4.0, 3.2), (0.0, 2.0, 1.2), 260, 4.0, "#FFF9F0")
    pasang_bloom(kuat=0.22, batas=1.25, ukuran=0.45)
    kam = Kamera(lensa=32, bukaan=4.0)

    def perbarui(t):
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.04 * abs(math.sin(t * 2.8 + ph))
        hero.atur(
            lok=(-0.62, 0.45, 0.0), arah=-6, ekspresi="senang", kedip=kedip_otomatis(t, 0.2),
            bahu_r=ayun_bahu(t, 0.2, 8.0, 20, 122, 0.5, 0.45, 6.0, 1.4), siku_r=26,
            bahu_l=-22 - 12 * math.sin(t * 2.2), siku_l=-24,
            kepala=5 * math.sin(t * 1.8), napas=0.014 * math.sin(t * 2.4),
        )
        w1.atur(lok=(0.55, 0.65, 0.0), arah=8, kedip=kedip_otomatis(t, 0.9),
                bahu_l=ayun_bahu(t, 0.2, 8.0, -20, -118, 0.5, 0.4, 8.0, 1.8), siku_l=-24,
                bahu_r=18, siku_r=16, napas=0.012 * math.sin(t * 2.2 + 0.7))
        w2.atur(lok=(1.95, 0.95, 0.0), arah=12, kedip=kedip_otomatis(t, 1.5),
                bahu_r=ayun_bahu(t, 0.3, 8.0, 22, 114, 0.5, 0.4, 8.0, 1.7), siku_r=24,
                bahu_l=-16, siku_l=-16, napas=0.012 * math.sin(t * 2.1 + 1.4))
        # Babak 1 (0..3.1s): medium akrab. Babak 2 (3.1..8.2s): CRANE ZOOM-OUT menyingkap 55+ warga & 5 gerobak!
        uz = halus(2.9, 7.6, t)
        mata = V((-0.05, -5.65, 1.72)).lerp(V((0.0, -10.4, 4.95)), uz)
        target = V((0.10, 1.25, 1.30)).lerp(V((0.0, 4.15, 1.35)), uz)
        kam.lihat(mata, target, fokus=(0.0, 0.8, 1.28))

    return perbarui, 246 / 30


# ---------------------------------------------------------------- b2 (23.65 - 30.25s): Rp5,8 T Hilang, Back-View OTS Menatap Gunung Sisa!
def b2():
    _gudang_uang(False, False)
    me_kurang = buat_mesh_palet_uang(4, 2, 11, "me-kurang-b2")
    potong_uang = taruh_inst("uang-kurang-b2", me_kurang, (0.65, 1.45, 0.0))
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=32, bukaan=3.4)

    def perbarui(t):
        u_turun = halus(0.35, 2.55, t)
        potong_uang.scale = (1.0, 1.0, max(0.001, 1.0 - u_turun))
        # 0..3.2s: depan senang->kaget. 3.2..6.6s: BERBALIK BELAKANG (OTS!) menatap lorong uang raksasa!
        is_ots = t > 3.25
        bahu_r = ayun_bahu(t, 2.6, 6.4, 16, 138, 0.5, 0.45, 5.0, 1.5)
        hero.atur(
            lok=(-0.38, 0.25, 0.0), arah=-8 if not is_ots else 0,
            hadapan="belakang" if is_ots else "depan",
            ekspresi="senang" if t < 2.2 else "kaget", kedip=kedip_otomatis(t, 0.6),
            bahu_r=bahu_r, siku_r=14 + 54 * halus(2.6, 3.3, t),
            bahu_l=-16, siku_l=-14, kepala=6 * math.sin(t * 1.4), napas=0.014 * math.sin(t * 2.4),
        )
        u = halus(2.8, 6.6, t)
        mata = V((-0.05, -4.75, 1.48)).lerp(V((-0.65, -2.55, 2.15)), u)
        target = V((0.12, 1.05, 1.24)).lerp(V((0.0, 6.85, 2.25)), u)
        kam.lihat(mata, target, fokus=(-0.2, 0.4, 1.25))

    return perbarui, 198 / 30


# ---------------------------------------------------------------- c1 (30.25 - 37.45s): Kampung Hidup + Tetangga Mengintip + Berita HP!
def c1():
    dasar._BAHAN.clear()
    langit("#3C92D8", "#D2EBF8", awan=(0.50, 0.80), kuat=1.0)
    ASPAL = bahan("aspal-rusak", "#383F48", 0.72, "#232830", 8.0, 0.45, ao=0.65, kasar_var=0.22)
    TANAH = bahan("tanah-pinggir", "#7C6449", 0.88, "#5A4632", 10, 0.35, ao=0.6)
    GENANG = bahan("genangan", "#5F84A8", 0.06, Coat_Weight=1.0, Metallic=0.15)
    BAMBU = bahan("pagar-bambu", "#C89C4E", 0.78, "#946F2D", 14, 0.28, ao=0.5)
    kotak((0, 3.0, -0.05), (34, 7.6, 0.1), ASPAL, tumpul=0)
    kotak((0, -2.6, -0.04), (34, 4.2, 0.12), TANAH, tumpul=0)
    kotak((0, 9.6, -0.03), (34, 6.8, 0.12), TANAH, tumpul=0)
    for gx, gy, sx, sy in ((-1.8, 2.2, 1.4, 0.85), (1.3, 3.1, 1.8, 0.95), (3.6, 2.3, 1.2, 0.75)):
        bola((gx, gy, 0.008), 0.5, GENANG, (sx, sy, 0.015), seg=18)

    # Latar kampung hidup 5-lapis: rumah, Warung Bu Tini + rencengan, pagar bambu, tetangga mengintip, kabel, pakis!
    rumah_kampung((-4.2, 8.6, 0.0), 0, "#EADCC3", "#BA4B32", warung=True)
    rumah_kampung((2.8, 8.8, 0.0), 0, "#F2E5CE", "#9E3E26", warung=False)
    for bx in range(-7, 8):
        if bx != 0:
            tabung((bx * 0.65, 6.4, 0.0), (bx * 0.65, 6.4, 1.15), 0.055, BAMBU, seg=8, tumpul=0)
    kotak((0, 6.4, 0.85), (10.0, 0.05, 0.08), BAMBU, tumpul=0)
    # Tetangga mengintip di balik pagar bambu!
    intip = Tokoh2D("intip", "warga3", skala=0.98, nyala=0.18)
    tiang_kabel([(-6.5, 6.0), (0.0, 6.0), (6.5, 6.0)], z=4.8)
    pakis_foreground((-1.75, -1.35, 0.0), 1.05, 5)
    pakis_foreground((1.95, -1.45, 0.0), 1.05, 6)

    # Mobil beroda berputar melintas bergoyang
    mobil = kosong("mobil-rusak", None, (-6.0, 3.5, 0.0))
    BODI = bahan("mobil-bodi", "#326CA8", 0.28, Coat_Weight=0.88, ao=0.45)
    BAN = bahan("ban-hitam", "#1E2226", 0.75, ao=0.5)
    VELG = bahan("velg", "#C8CFD6", 0.22, Metallic=0.9)
    kotak((0, 0, 0.62), (2.4, 1.35, 0.52), BODI, induk=mobil, tumpul=0.06)
    kotak((-0.15, 0, 1.12), (1.35, 1.22, 0.52), BODI, induk=mobil, tumpul=0.08)
    roda = []
    for rx in (-0.75, 0.75):
        for ry in (-0.68, 0.68):
            rg = kosong("roda-m", mobil, (rx, ry, 0.30))
            tabung((0, -0.11, 0), (0, 0.11, 0), 0.30, BAN, rg, 22, 0.05)
            tabung((0, -0.12, 0), (0, 0.12, 0), 0.16, VELG, rg, 16, 0.04)
            roda.append(rg)

    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("hp", 1.1), nyala=0.18)
    layar_hp = bidang_cetak("berita-hp", "berita_hp.png", 0.70, 1.16, p=(-0.46, 0.14, 1.38), rot=(0, 0, -4), nyala=0.92, murni=True)

    matahari(5.0, "#FFF1DA", (48, -6, 36), 1.6)
    lampu((0, -3.2, 2.5), (0, 1.5, 1.2), 200, 3.0, "#FFFFFF")
    pasang_bloom(kuat=0.22, batas=1.25, ukuran=0.45)
    kam = Kamera(lensa=34, bukaan=2.6)

    def perbarui(t):
        u_m = (t % 6.0) / 6.0
        xm = -7.5 + 15.0 * u_m
        mobil.location = (xm, 3.5, 0.045 * math.sin(xm * 2.8))
        mobil.rotation_euler = (0, math.radians(2.2 * math.cos(xm * 2.8)), 0)
        for rg in roda:
            rg.rotation_euler = (0, xm / 0.30, 0)
        intip.atur(lok=(-0.95, 6.85, -0.15 + 0.08 * math.sin(t * 1.4)), arah=0, kedip=kedip_otomatis(t, 1.4), bahu_r=22, bahu_l=-22)
        hero.atur(
            lok=(0.56, 0.35, 0.0), arah=-8, hadapan="samping" if t < 1.9 else "depan", balik_x=(t < 1.9),
            ekspresi="mikir" if t < 4.5 else "kaget", kedip=kedip_otomatis(t, 0.4),
            bahu_r=ayun_bahu(t, 0.4, 7.0, 16, 118, 0.5, 0.4, 4.0, 1.3), siku_r=38,
            bahu_l=-16, siku_l=-14, kepala=4 * math.sin(t * 1.6) - 4, napas=0.014 * math.sin(t * 2.3),
        )
        u_hp = halus(1.9, 2.55, t) * (1.0 - halus(6.8, 7.18, t))
        layar_hp.scale = (max(0.001, u_hp), max(0.001, u_hp), max(0.001, u_hp))
        layar_hp.location = (-0.46, 0.14, 1.38 + 0.02 * math.sin(t * 1.8))

        u = halus(0.0, 7.2, t)
        mata = V((0.0, -4.75, 1.50)).lerp(V((-0.14, -4.35, 1.44)), u)
        target = V((0.05, 1.35, 1.26)).lerp(V((0.0, 1.05, 1.30)), u)
        kam.lihat(mata, target, fokus=(0.05, 0.35, 1.32))

    return perbarui, 216 / 30


# ---------------------------------------------------------------- c2 (37.45 - 43.00s): Diagonal Leading-Line + LASER ORANYE Garis Pustaka!
def c2():
    dasar._BAHAN.clear()
    langit("#3A92DC", "#CFEAF8", awan=(0.50, 0.80), kuat=1.0)
    RUSAK = bahan("aspal-r2", "#504D48", 0.82, "#35332F", 9.0, 0.42, ao=0.6)
    MULUS = bahan("aspal-mulus", "#232830", 0.28, "#181C22", 14.0, 0.06, ao=0.45, Coat_Weight=0.55)
    MARKA = bahan("marka-putih", "#F2EFE9", 0.55, ao=0.25)
    TANAH = bahan("tanah-c2", "#6A824E", 0.88, "#4D6438", 12, 0.25, ao=0.5)
    kotak((0, 3.0, -0.05), (34, 8.0, 0.1), RUSAK, tumpul=0)
    kotak((0, -2.5, -0.04), (34, 4.0, 0.12), TANAH, tumpul=0)
    kotak((0, 9.8, -0.03), (34, 6.8, 0.12), TANAH, tumpul=0)
    aspal_baru = kotak((-6.0, 3.0, -0.035), (1.0, 7.6, 0.09), MULUS, tumpul=0)
    marka_list = [kotak((x, 3.0, 0.015), (1.2, 0.16, 0.01), MARKA, tumpul=0) for x in range(-10, 10, 3)]

    # Kampung hidup di belakang jalan + garis LASER ORANYE menyala menyapu batas jalan baru!
    rumah_kampung((-4.0, 8.8, 0.0), 0, "#EADCC3", "#BA4B32", warung=False)
    rumah_kampung((2.8, 9.0, 0.0), 0, "#E4E8EE", "#9E3E26", warung=True)
    for px in (-6.5, -0.5, 6.2):
        _bangun_pohon((px, 7.4, 0.0), 1.15, int(px + 30))
    tiang_kabel([(-6.5, 6.8), (0.0, 6.8), (6.5, 6.8)], z=4.9)
    LASER = bahan_nyala("laser-oranye", "#FF6E1F", 10.5)
    laser = kotak((0.0, 3.0, 0.05), (0.14, 7.8, 0.12), LASER, tumpul=0.01)

    mg = kosong("mesin-gilas", None, (-4.5, 3.0, 0.0))
    KUNING = bahan("kuning-alat", "#F2BA26", 0.30, Coat_Weight=0.82, ao=0.48)
    GELAP = bahan("gelap-alat", "#23282E", 0.42, Metallic=0.82)
    tabung_drum = kosong("drum-depan", mg, (1.35, 0.0, 0.62))
    tabung((0, -0.95, 0), (0, 0.95, 0), 0.62, bahan("baja-drum", "#8D96A0", 0.22, Metallic=0.94), tabung_drum, 28, 0.04)
    roda_b = []
    for ry in (-0.82, 0.82):
        rb = kosong("roda-belakang", mg, (-0.95, ry, 0.56))
        tabung((0, -0.18, 0), (0, 0.18, 0), 0.56, bahan("ban-mg", "#1D2024", 0.78), rb, 24, 0.05)
        tabung((0, -0.20, 0), (0, 0.20, 0), 0.26, KUNING, rb, 16, 0.04)
        roda_b.append(rb)
    kotak((-0.15, 0, 1.15), (2.2, 1.35, 0.85), KUNING, induk=mg, tumpul=0.04)
    kotak((-0.55, 0, 1.98), (1.15, 1.15, 0.88), GELAP, induk=mg, tumpul=0.03)
    kotak((-0.55, 0, 2.48), (1.35, 1.35, 0.10), KUNING, induk=mg, tumpul=0.02)
    kotak((0.95, 0, 0.78), (0.95, 2.02, 0.18), KUNING, induk=mg, tumpul=0.02)

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.18)
    matahari(5.0, "#FFF1DA", (48, -8, 38), 1.6)
    lampu((0, -3.5, 2.6), (0, 1.5, 1.2), 200, 3.0, "#FFFFFF")
    pasang_bloom(kuat=0.45, batas=1.0, ukuran=0.55)
    kam = Kamera(lensa=32, bukaan=3.6)

    def perbarui(t):
        u = halus(0.0, 5.56, t)
        xm = -3.8 + 6.4 * u
        mg.location = (xm, 3.0, 0.0)
        tabung_drum.rotation_euler = (0, xm / 0.62, 0)
        for rb in roda_b:
            rb.rotation_euler = (0, xm / 0.56, 0)
        laser.location = (xm + 1.42, 3.0, 0.06)
        panjang = max(0.5, xm + 9.5)
        aspal_baru.location = (-9.5 + panjang / 2.0, 3.0, -0.035)
        aspal_baru.scale = (panjang, 1.0, 1.0)
        for o in marka_list:
            o.hide_render = (o.location[0] > xm - 0.5)

        hero.atur(
            lok=(-0.62, -0.25, 0.0), arah=8, hadapan="depan", ekspresi="senang", kedip=kedip_otomatis(t, 0.7),
            bahu_r=22, siku_r=16, bahu_l=ayun_bahu(t, 0.4, 5.3, -18, -138, 0.5, 0.45, 9.0, 1.8), siku_l=-24,
            napas=0.014 * math.sin(t * 2.5),
        )
        # Low-angle diagonal leading line keeping Hero + steamroller + village BOTH comfortably inside frame!
        mata = V((-2.2, -6.9, 1.45)).lerp(V((-1.2, -7.2, 1.55)), u)
        target = V((0.0, 2.25, 1.25)).lerp(V((0.45, 2.35, 1.32)), u)
        kam.lihat(mata, target, fokus=(0.0, 1.0, 1.25))

    return perbarui, 167 / 30


# ---------------------------------------------------------------- c3 (43.00 - 49.45s): 96 km Selesai, Rp191 M Cuma Secuil
def c3():
    dasar._BAHAN.clear()
    langit("#368ED8", "#D0EBF8", awan=(0.50, 0.78), kuat=1.0)
    MULUS = bahan("aspal-c3", "#232830", 0.30, "#171B21", 14, 0.06, ao=0.45, Coat_Weight=0.45)
    MARKA = bahan("marka-c3", "#F2EFE9", 0.55, ao=0.25)
    TANAH = bahan("tanah-c3", "#648249", 0.88, "#4A6235", 12, 0.25, ao=0.5)
    kotak((0, 3.0, -0.05), (34, 8.0, 0.1), MULUS, tumpul=0)
    for x in range(-10, 12, 3):
        kotak((x, 3.0, 0.008), (1.3, 0.16, 0.01), MARKA, tumpul=0)
    kotak((0, -2.5, -0.04), (34, 4.0, 0.12), TANAH, tumpul=0)
    kotak((0, 9.8, -0.03), (34, 6.8, 0.12), TANAH, tumpul=0)
    rumah_kampung((-4.2, 8.8, 0.0), 0, "#EADCC3", "#BA4B32", warung=False)
    tiang_kabel([(-6.5, 6.8), (0.0, 6.8), (6.5, 6.8)], z=4.9)
    tabung((-0.82, 2.05, 0.0), (-0.82, 2.05, 2.15), 0.05, bahan("tiang-r", "#5B6470", 0.4, Metallic=0.85), seg=12)
    bidang_cetak("rambu-c3", "rambu_jalan.png", 1.22, 0.61, p=(-0.82, 1.98, 2.28), nyala=0.92, murni=True)
    # Tumpukan uang sisa besar di kanan belakang
    me_g = buat_mesh_palet_uang(4, 3, 18, "me-g-c3")
    for ix, iy, scz in ((1.6, 2.8, 1.0), (3.4, 3.1, 1.25), (2.5, 4.6, 1.45), (4.2, 4.8, 1.5)):
        taruh_inst(f"cg_{ix}", me_g, (ix, iy, 0.0), 0, (1, 1, scz))
    secuil = taruh_inst("secuil-c3", buat_mesh_palet_uang(2, 1, 3, "me-sec-c3"), (0.55, 1.45, 0.0))

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.18)
    matahari(5.0, "#FFF1DA", (48, -8, 38), 1.6)
    lampu((0, -3.5, 2.6), (0, 1.5, 1.2), 200, 3.0, "#FFFFFF")
    pasang_bloom(kuat=0.22, batas=1.25, ukuran=0.45)
    kam = Kamera(lensa=34, bukaan=3.4)

    def perbarui(t):
        u_s = halus(0.6, 2.3, t)
        secuil.scale = (1.0, 1.0, max(0.001, 1.0 - u_s))
        hero.atur(
            lok=(-0.38, 0.35, 0.0), arah=-6, hadapan="samping" if t < 2.2 else "depan",
            ekspresi="mikir" if t < 3.4 else "panik", kedip=kedip_otomatis(t, 1.0),
            bahu_r=18, siku_r=14, bahu_l=ayun_bahu(t, 0.5, 6.0, -18, -92, 0.5, 0.6, 4.0, 1.2), siku_l=-20,
            kepala=8 * math.sin(t * 3.0) if t > 3.6 else -4, napas=0.014 * math.sin(t * 2.2),
        )
        u = halus(0.0, 6.43, t)
        mata = V((-0.15, -5.25, 1.52)).lerp(V((0.05, -6.55, 1.72)), u)
        target = V((0.10, 1.55, 1.32)).lerp(V((0.45, 2.65, 1.78)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.8, 1.25))

    return perbarui, 193 / 30


# ---------------------------------------------------------------- d1 (49.45 - 55.60s): 42 KAPAL PESIAR RAJA AMPAT (FORMULA JUTAAN!)
def d1():
    dasar._BAHAN.clear()
    langit("#1D84D6", "#C8ECF9", awan=(0.48, 0.78), kuat=1.08)
    AIR = bahan("laut-ra", "#0F8BA8", 0.07, "#096278", 5.5, 0.14, Coat_Weight=1.0, ao=0.0)
    KARST = bahan("karst-hijau", "#2D703A", 0.84, "#1C4D26", 8.0, 0.35, ao=0.58)
    BATU = bahan("karst-batu", "#7A7468", 0.85, "#5A554C", 9.0, 0.38, ao=0.55)
    kotak((0, 28, -0.15), (140, 140, 0.3), AIR, tumpul=0)
    for px, py, r, h in ((-14, 30, 4.5, 6.2), (-3, 44, 6.5, 8.8), (11, 36, 5.2, 7.4), (22, 48, 6.8, 9.2), (-24, 42, 5.8, 7.8)):
        tabung((px, py, 0.0), (px, py, h * 0.45), r * 0.82, BATU, seg=18, tumpul=0.1, r2=r)
        bola((px, py, h * 0.58), r * 1.05, KARST, (1.15, 0.92, h / (r * 1.85)), seg=16)

    # Shared mesh 1 kapal pesiar mewah -> duplikasi 42 KAPAL sampai cakrawala!
    PUTIH = bahan("kapal-putih", "#F2F4F7", 0.24, Coat_Weight=0.82, ao=0.4)
    KACA_K = bahan("kapal-kaca", "#16304A", 0.08, Coat_Weight=1.0, Metallic=0.4)
    BIRU_L = bahan("kapal-biru", "#1B5EA8", 0.32, Coat_Weight=0.75)
    rk = Rakit()
    def kbox(cx, cy, cz, sx, sy, sz, col, bm):
        hx_, hy_, hz_ = sx/2, sy/2, sz/2
        pts = [(cx-hx_,cy-hy_,cz-hz_),(cx+hx_,cy-hy_,cz-hz_),(cx+hx_,cy+hy_,cz-hz_),(cx-hx_,cy+hy_,cz-hz_),
               (cx-hx_,cy-hy_,cz+hz_),(cx+hx_,cy-hy_,cz+hz_),(cx+hx_,cy+hy_,cz+hz_),(cx-hx_,cy+hy_,cz+hz_)]
        rk.tambah(pts, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], col, bm)
    kbox(0, 0, 0.52, 5.2, 1.72, 1.04, hx("#F4F6F9"), 0)
    kbox(0, -0.88, 0.28, 5.0, 0.06, 0.26, hx("#1B5EA8"), 2)
    kbox(0.2, 0, 1.32, 3.6, 1.44, 0.58, hx("#F4F6F9"), 0)
    kbox(0.2, -0.74, 1.36, 3.1, 0.05, 0.20, hx("#16304A"), 1)
    kbox(0.4, 0, 1.84, 2.2, 1.12, 0.46, hx("#F4F6F9"), 0)
    kbox(-0.9, 0, 2.25, 0.42, 0.42, 0.55, hx("#1B5EA8"), 2)
    o_tmp, _ = rk.jadi("me_kapal_tmp", [PUTIH, KACA_K, BIRU_L], mulus=False)
    me_kapal = o_tmp.data
    bpy.data.objects.remove(o_tmp, do_unlink=True)

    kapal_list = [(taruh_inst("kp_hero", me_kapal, (0.0, 5.5, 0.0)), 0.0, 5.5)]
    rng = random.Random(100)
    for row_i, ry in enumerate((11.5, 17.0, 23.0, 29.5, 36.5)):
        n_k = 7 + row_i
        for j in range(n_k):
            kx = -20.0 + (40.0 / (n_k - 1)) * j + rng.uniform(-1.0, 1.0)
            sc = max(0.48, 0.85 - row_i * 0.08)
            kapal_list.append((taruh_inst(f"kp_{row_i}_{j}", me_kapal, (kx, ry + rng.uniform(-1.2, 1.2), 0.0), rng.uniform(-12, 12), (sc, sc, sc)), kx, ry))

    hero = Tokoh2D("hero", "hero", alas="sepatu", skala=0.95, nyala=0.18)
    matahari(5.2, "#FFF2DA", (46, -10, 42), 1.6)
    lampu((0, -4.0, 3.0), (0, 5.0, 1.2), 200, 4.0, "#FFFFFF")
    pasang_bloom(kuat=0.22, batas=1.25, ukuran=0.45)
    kam = Kamera(lensa=32, bukaan=4.4)

    def perbarui(t):
        for i, (kp, kx, ky) in enumerate(kapal_list):
            kp.location[2] = 0.06 * math.sin(t * 1.4 + i)
            kp.rotation_euler[0] = math.radians(1.0 * math.sin(t * 1.2 + i))
        hero.atur(
            lok=(0.85, 4.55, 1.08 + 0.06 * math.sin(t * 1.4)), arah=0, ekspresi="senang",
            kedip=kedip_otomatis(t, 0.4),
            bahu_r=ayun_bahu(t, 0.3, 5.8, 22, 146, 0.45, 0.45, 12.0, 2.0), siku_r=18,
            bahu_l=ayun_bahu(t, 0.4, 5.8, -22, -138, 0.45, 0.45, 10.0, 1.8), siku_l=-18,
            napas=0.012 * math.sin(t * 2.2),
        )
        # Drone crane tinggi menyapu seluruh 42+ armada kapal sampai cakrawala!
        u = halus(0.0, 6.16, t)
        mata = V((-2.2, -9.8, 5.45)).lerp(V((-0.6, -5.8, 2.75)), u)
        target = V((0.0, 14.5, 1.45)).lerp(V((0.4, 6.8, 1.65)), u)
        kam.lihat(mata, target, fokus=(0.6, 5.0, 1.6))

    return perbarui, 185 / 30


# ---------------------------------------------------------------- d2 (55.60 - 61.60s): DEK BERTINGKAT PENUH 36+ WARGA!
def d2():
    dasar._BAHAN.clear()
    langit("#2188D8", "#CBEBF8", awan=(0.48, 0.78), kuat=1.06)
    DEK = bahan("dek-kayu", "#A67346", 0.48, "#784F2A", 14, 0.22, regang=(1.4, 14, 1.4), ao=0.55)
    BESI = bahan("pagar-putih", "#F2F4F7", 0.28, Coat_Weight=0.8)
    AIR = bahan("laut-d2", "#118DA8", 0.08, Coat_Weight=1.0, ao=0.0)
    KARST = bahan("karst-d2", "#2D703A", 0.84, "#1C4E27", 8.0, 0.35, ao=0.55)
    PELAMPUNG = bahan("pelampung", "#E5382C", 0.35, Coat_Weight=0.7)

    # Dek 2 tingkat! (dek bawah diperpanjang ke depan agar penuh saat crane zoom-out!)
    kotak((0, 0.2, -0.05), (18.0, 9.0, 0.1), DEK, tumpul=0)
    kotak((0, 4.4, 2.25), (16.0, 3.2, 0.12), BESI, tumpul=0)
    kotak((0, 22.0, -0.65), (90, 38, 0.2), AIR, tumpul=0)
    for px, py, r, h in ((-7.5, 22, 4.0, 5.6), (0.8, 28, 5.2, 7.2), (8.4, 24, 4.4, 6.0)):
        bola((px, py, h * 0.45), r, KARST, (1.15, 0.9, h / (r * 1.9)), seg=16)
    kotak((0, 3.55, 1.02), (16.0, 0.07, 0.07), BESI, tumpul=0.01)
    for px in range(-6, 7, 2):
        kotak((px, 3.55, 0.50), (0.06, 0.06, 1.02), BESI, tumpul=0)
    cincin((-1.6, 3.46, 0.62), 0.24, 0.075, PELAMPUNG, None, (0, 1, 0), 22)
    cincin((2.4, 3.46, 0.62), 0.24, 0.075, PELAMPUNG, None, (0, 1, 0), 22)

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.18)
    w1 = Tokoh2D("w1", "warga1", skala=1.02, nyala=0.18)
    w2 = Tokoh2D("w2", "warga2", skala=0.98, nyala=0.18)

    # 36+ warga instanced di dek bawah & dek atas!
    rng = random.Random(3000)
    cr_xy = []
    for i in range(18):
        x = -6.2 + (12.4 / 17) * i + rng.uniform(-0.15, 0.15)
        if abs(x) < 1.85:
            continue
        cr_xy.append((x, rng.uniform(1.65, 2.75), 0.0, rng.uniform(-10, 10)))
    for i in range(18):
        x = -6.2 + (12.4 / 17) * i + rng.uniform(-0.15, 0.15)
        cr_xy.append((x, 3.85 + rng.uniform(-0.15, 0.15), 2.30, rng.uniform(-10, 10)))
    crowd = sebar_kerumunan(cr_xy, "crowd_cheer", benih=33, nyala=0.16)

    matahari(5.0, "#FFF2DA", (46, -10, 40), 1.6)
    lampu((0, -3.5, 2.6), (0, 1.0, 1.2), 200, 3.5, "#FFFFFF")
    pasang_bloom(kuat=0.22, batas=1.25, ukuran=0.45)
    kam = Kamera(lensa=32, bukaan=3.8)

    def perbarui(t):
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.05 * abs(math.sin(t * 3.0 + ph))
        hero.atur(lok=(-0.65, 0.35, 0.0), arah=-4, ekspresi="senang", kedip=kedip_otomatis(t, 0.3),
                  bahu_r=ayun_bahu(t, 0.2, 5.8, 22, 146, 0.45, 0.45, 10.0, 2.0), siku_r=16,
                  bahu_l=ayun_bahu(t, 0.2, 5.8, -22, -146, 0.45, 0.45, 10.0, 2.0), siku_l=-16,
                  napas=0.014 * math.sin(t * 2.5))
        w1.atur(lok=(0.45, 0.55, 0.0), arah=4, kedip=kedip_otomatis(t, 0.8),
                bahu_r=ayun_bahu(t, 0.15, 5.8, 20, 138, 0.45, 0.45, 11.0, 1.9), siku_r=18,
                bahu_l=ayun_bahu(t, 0.15, 5.8, -20, -138, 0.45, 0.45, 11.0, 1.9), siku_l=-18)
        w2.atur(lok=(1.45, 0.78, 0.0), arah=8, kedip=kedip_otomatis(t, 1.5),
                bahu_r=ayun_bahu(t, 0.2, 5.8, 20, 134, 0.45, 0.45, 10.0, 2.1), siku_r=18,
                bahu_l=ayun_bahu(t, 0.2, 5.8, -20, -134, 0.45, 0.45, 10.0, 2.1), siku_l=-18)
        # Mulai akrab -> CRANE ZOOM-OUT menyingkap 36+ penumpang bersorak di 2 dek kapal!
        u = halus(1.2, 5.6, t)
        mata = V((0.0, -5.65, 1.62)).lerp(V((0.0, -9.85, 3.85)), u)
        target = V((0.0, 1.25, 1.32)).lerp(V((0.0, 2.85, 1.95)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.8, 1.28))

    return perbarui, 180 / 30


# ---------------------------------------------------------------- d3 (61.60 - 65.10s): BACK-VIEW OTS MENATAP PEGUNUNGAN UANG SENJA!
def d3():
    dasar._BAHAN.clear()
    langit("#16284A", "#E88B4E", awan=(0.48, 0.78), kuat=0.95)
    TANAH = bahan("tanah-senja", "#3A363A", 0.62, "#242124", 10, 0.20, ao=0.65, kasar_var=0.18)
    kotak((0, 8.0, -0.05), (60, 60, 0.1), TANAH, tumpul=0)
    # 24+ menara palet uang piramida raksasa + uang berserakan!
    me_m = buat_mesh_palet_uang(4, 3, 24, "me-gunung-sisa")
    for iy, y in enumerate((3.8, 5.8, 8.0, 10.5)):
        n = 5 + iy
        for j in range(n):
            x = -(n - 1) * 1.1 + j * 2.2
            scz = 0.9 + (1.0 - abs(x) / 9.0) * (0.8 + iy * 0.25)
            taruh_inst(f"gs_{iy}_{j}", me_m, (x, y, 0.0), (j % 3 - 1) * 3, (1.1, 1.1, scz))
    sebar_uang_lantai(80, ((-4.0, 4.0), (-1.5, 3.8)), benih=99)

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    matahari(3.6, "#FFC68A", (62, 0, -28), 2.5)
    lampu((0.0, -2.8, 2.4), (0.0, 0.6, 1.2), 260, 2.5, "#FFDAB5")
    lampu((0.0, 4.0, 8.5), (0.0, 5.0, 2.5), 680, 5.0, "#7AA8E8")
    pasang_bloom(kuat=0.45, batas=1.02, ukuran=0.58)
    kam = Kamera(lensa=32, bukaan=3.8)

    def perbarui(t):
        # BACK-VIEW dramatis: Hero memegang kepala panik menatap pegunungan uang Rp16,59 T!
        bahu_r = ayun_bahu(t, 0.2, 3.45, 20, 134, 0.45, 0.4, 4.0, 2.4)
        bahu_l = ayun_bahu(t, 0.2, 3.45, -20, -134, 0.45, 0.4, 4.0, 2.4)
        hero.atur(
            lok=(0.0, 0.35, 0.0), arah=0, hadapan="belakang",
            bahu_r=bahu_r, siku_r=kunci(t, (0.0, 14), (0.65, 62), (3.45, 68)),
            bahu_l=bahu_l, siku_l=kunci(t, (0.0, -14), (0.65, -62), (3.45, -68)),
            kepala=6 * math.sin(t * 5.0), napas=0.016 * math.sin(t * 3.0),
        )
        u = halus(0.0, 3.47, t)
        mata = V((0.0, -3.35, 1.44)).lerp(V((0.0, -6.95, 2.75)), u)
        target = V((0.0, 1.85, 1.38)).lerp(V((0.0, 6.25, 3.15)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.4, 1.28))

    return perbarui, 104 / 30


# ==============================================================================
# BAGIAN 2 & 3 (e1..j2, 65.10 - 177.00 dtk, 3.357 frame @ 30 fps)
# ==============================================================================

def _rumah_desa_lampu(lok, rot_z=0.0, menyala=False, skala=1.0):
    """Rumah desa pelosok ringkas dengan panel jendela yang dapat menyala serentak."""
    g = kosong("rmh-desa", None, lok)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    g.scale = (skala, skala, skala)
    TW = bahan("tm-desa", "#6B6156", 0.88, "#4D453D", 6.0, 0.18, ao=0.55)
    AT = bahan("at-desa", "#783E2B", 0.78, "#54291B", 10.0, 0.28, ao=0.5)
    MJ = bahan_nyala(f"jend-desa-{id(g)}", "#FFD575", 4.8 if menyala else 0.0)
    kotak((0, 0, 1.05), (2.7, 2.1, 2.1), TW, induk=g, tumpul=0.015)
    a1 = kotak((0, -0.64, 2.25), (3.1, 1.55, 0.12), AT, induk=g, tumpul=0.01)
    a1.rotation_euler = (math.radians(-24), 0, 0)
    a2 = kotak((0, 0.64, 2.25), (3.1, 1.55, 0.12), AT, induk=g, tumpul=0.01)
    a2.rotation_euler = (math.radians(24), 0, 0)
    kotak((-0.55, -1.07, 1.15), (0.62, 0.06, 0.56), MJ, induk=g, tumpul=0)
    kotak((0.55, -1.07, 1.15), (0.62, 0.06, 0.56), MJ, induk=g, tumpul=0)
    return MJ


def _bintang_langit(jumlah=65, y_range=(18, 42), z_range=(6, 26), x_range=(-24, 24), benih=77):
    rng = random.Random(benih)
    MB = bahan_nyala("bintang-malam", "#FFF6DC", 3.8)
    for i in range(jumlah):
        bx = rng.uniform(*x_range)
        by = rng.uniform(*y_range)
        bz = rng.uniform(*z_range)
        bola((bx, by, bz), rng.uniform(0.05, 0.13), MB, seg=6)


def _angkringan_set(jam_mode="2340", etalase=True):
    """Gerobak angkringan kayu hangat, lampu bohlam bloom, etalase kaca Alpha 0.14, ceret, kopi, roda jari-jari, bangku panjang."""
    ASPAL = bahan("aspal-basah-angk", "#151921", 0.22, "#0E1117", 12, 0.06, Coat_Weight=0.88, ao=0.45)
    TROTOAR = bahan("trotoar-angk", "#5E626A", 0.62, "#464A52", 9.0, 0.16, ao=0.55)
    KAYU = bahan("kayu-angk", "#8B582C", 0.66, "#5C3618", 12.0, 0.24, ao=0.55)
    KAYU_T = bahan("kayu-tua-angk", "#633B1B", 0.72, "#42250F", 10.0, 0.26, ao=0.58)
    BESI = bahan("besi-angk", "#252930", 0.40, Metallic=0.85)
    CERET = bahan("ceret-hitam", "#171A1F", 0.26, Metallic=0.72, Coat_Weight=0.7)
    KERAMIK = bahan("gelas-keramik", "#F4EFE6", 0.25, Coat_Weight=0.75)
    KOPI_IS = bahan("isi-kopi", "#331D11", 0.18, Coat_Weight=0.9)
    GORENG = bahan("gorengan-angk", "#C97A2E", 0.78, "#945418", 10, 0.25)
    NASI_K = bahan("nasi-kucing", "#E8DEC5", 0.75, ao=0.4)
    TERPAL = bahan("terpal-biru", "#1B4A73", 0.72, "#133352", 8.0, 0.20, ao=0.5)
    BOHLAM = bahan_nyala("bohlam-angk", "#FFE5A8", 16.0)

    kotak((0, 0.0, -0.06), (48, 36, 0.12), ASPAL, tumpul=0)
    kotak((0, 2.2, 0.06), (26, 4.4, 0.12), TROTOAR, tumpul=0.015)

    g = kosong("angkringan-gerobak", None, (0.0, 1.35, 0.12))
    # Badan gerobak kayu papan
    kotak((0, 0, 0.62), (2.72, 0.88, 0.90), KAYU, induk=g, tumpul=0.015)
    for zi in (0.35, 0.56, 0.77, 0.96):
        kotak((0, -0.45, zi), (2.74, 0.04, 0.03), KAYU_T, induk=g, tumpul=0)
    # Meja atas
    kotak((0, 0, 1.10), (2.94, 1.06, 0.08), KAYU_T, induk=g, tumpul=0.012)
    # Kaki & roda jari-jari kanan
    for sx in (-1.18, 1.18):
        for sy in (-0.34, 0.34):
            kotak((sx, sy, 0.16), (0.10, 0.10, 0.32), KAYU_T, induk=g, tumpul=0)
    cincin((0.68, -0.46, 0.42), 0.38, 0.045, BESI, g, (0, 1, 0), 22)
    for i in range(8):
        ang = math.radians(i * 22.5)
        tabung((0.68 - 0.36 * math.cos(ang), -0.46, 0.42 - 0.36 * math.sin(ang)),
               (0.68 + 0.36 * math.cos(ang), -0.46, 0.42 + 0.36 * math.sin(ang)), 0.016, KAYU_T, g, 8, 0)

    # Tiang atap, kanopi terpal, spanduk ANGKRINGAN tajam
    for sx in (-1.32, 1.32):
        for sy in (-0.42, 0.42):
            kotak((sx, sy, 1.78), (0.08, 0.08, 1.32), KAYU_T, induk=g, tumpul=0.008)
    atap = kotak((0, 0.05, 2.50), (3.30, 1.70, 0.08), TERPAL, induk=g, tumpul=0.01)
    atap.rotation_euler = (math.radians(-10), 0, 0)
    bidang_cetak("sp-angkringan", "angkringan_spanduk.png", 2.90, 0.68, p=(0, -0.50, 2.28), nyala=0.96, murni=True, induk=g)

    # Bohlam gantung + titik sinar
    tabung((0.0, -0.10, 2.40), (0.0, -0.10, 2.02), 0.012, BESI, g, 8, 0)
    bola((0.0, -0.10, 1.96), 0.095, BOHLAM, induk=g, seg=14)

    # Etalase kaca (Alpha=0.14 BLENDED — bebas noise transmisi EEVEE!)
    if etalase:
        KACA = bpy.data.materials.new("kaca-etalase")
        nt = dasar._pohon(KACA)
        bs = nt.nodes.get("Principled BSDF")
        bs.inputs["Base Color"].default_value = (0.85, 0.92, 0.98, 1.0)
        bs.inputs["Alpha"].default_value = 0.14
        bs.inputs["Roughness"].default_value = 0.06
        KACA.surface_render_method = "BLENDED"
        kotak((0.68, -0.06, 1.40), (0.98, 0.46, 0.52), KACA, induk=g, tumpul=0)
        for ex in (0.19, 1.17):
            for ey in (-0.29, 0.17):
                kotak((ex, ey, 1.40), (0.03, 0.03, 0.54), KAYU_T, induk=g, tumpul=0)
        kotak((0.68, -0.06, 1.66), (1.02, 0.50, 0.03), KAYU_T, induk=g, tumpul=0)
        # Nasi kucing & gorengan di dalam etalase
        for ix, gx in enumerate((0.40, 0.62, 0.84)):
            kotak((gx, -0.06, 1.20), (0.18, 0.22, 0.09), NASI_K, induk=g, tumpul=0.01)
            kotak((gx, -0.06, 1.30), (0.15, 0.16, 0.06), GORENG, induk=g, tumpul=0.01)

    # Ceret hitam khas & 2 gelas kopi hangat + uap
    tabung((-0.88, -0.10, 1.14), (-0.88, -0.10, 1.46), 0.12, CERET, g, 16, 0.02, r2=0.085)
    for cx in (-0.18, 0.04):
        tabung((cx, -0.22, 1.14), (cx, -0.22, 1.30), 0.055, KERAMIK, g, 14, 0.01, r2=0.062)
        tabung((cx, -0.22, 1.26), (cx, -0.22, 1.305), 0.048, KOPI_IS, g, 12, 0)
    uap_pts = []
    MUAP = bahan_nyala("uap-kopi", "#FFF6E5", 0.55, 0.14)
    for i in range(6):
        uap_pts.append((bola((-0.18 + (i % 2) * 0.22, -0.22, 1.36 + i * 0.06), 0.026, MUAP, seg=10), i))

    # Bangku kayu panjang di depan gerobak
    kotak((0, -0.84, 0.44), (3.10, 0.36, 0.07), KAYU, induk=g, tumpul=0.012)
    for bx in (-1.28, 0.0, 1.28):
        kotak((bx, -0.84, 0.21), (0.09, 0.30, 0.42), KAYU_T, induk=g, tumpul=0)

    # Jam digital pada sudut kiri gerobak (di atas-kiri agar peci Kakek tidak tersentuh!)
    j_on = bidang_cetak("jam-on", "jam_2340_on.png", 0.66, 0.25, p=(-0.96, -0.50, 1.92), nyala=1.35, murni=True, induk=g)
    j_off = bidang_cetak("jam-off", "jam_2340_off.png", 0.66, 0.25, p=(-0.96, -0.50, 1.92), nyala=1.35, murni=True, induk=g)
    j_00 = bidang_cetak("jam-00", "jam_0000.png", 0.66, 0.25, p=(-0.96, -0.50, 1.92), nyala=1.45, murni=True, induk=g)
    j_off.hide_render = True
    j_00.hide_render = (jam_mode != "0000")
    j_on.hide_render = (jam_mode == "0000")

    return g, j_on, j_off, j_00, uap_pts


# ---------------------------------------------------------------- e1 (65.10 - 71.20s): Lembah Desa Gelap Tanpa Listrik (OTS)
def e1():
    dasar._BAHAN.clear()
    langit("#081124", "#1A2E52", awan=(0.55, 0.85), kuat=0.72)
    _bintang_langit(70, (22, 46), (7, 26))
    BUKIT = bahan("bukit-gelap", "#1F2B26", 0.90, "#141D1A", 8.0, 0.32, ao=0.6)
    kotak((0, 16.0, -0.45), (72, 56, 0.9), BUKIT, tumpul=0)
    # Lereng depan tempat Hero berdiri
    kotak((0, -0.4, -0.10), (14, 5.2, 0.55), BUKIT, tumpul=0.05)

    rng = random.Random(201)
    for ry in (6.5, 11.0, 16.0, 21.5):
        n_r = 7
        for j in range(n_r):
            rx = -13.5 + (27.0 / (n_r - 1)) * j + rng.uniform(-0.8, 0.8)
            _rumah_desa_lampu((rx, ry + rng.uniform(-0.9, 0.9), 0.0), rng.uniform(-16, 16), menyala=False, skala=rng.uniform(0.85, 1.05))
    for px in (-6.5, 6.2, -10.5, 10.2):
        _bangun_pohon((px, 4.5, 0.0), 1.35, int(abs(px) + 5))

    # Titik lampu minyak redup berkedip
    ML = bahan_nyala("pelita-kecil", "#FF9F45", 5.5)
    pelita = [bola((rx, ry, 0.85), 0.08, ML, seg=8) for rx, ry in ((-4.2, 8.0), (0.2, 9.8), (2.4, 12.2), (-2.0, 15.2), (6.0, 17.5))]

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.26)
    matahari(2.8, "#9AC0FA", (42, -20, -25), 2.8)
    lampu((0.0, -2.5, 2.8), (0.0, 0.8, 1.2), 260, 2.8, "#FFD7A8")
    lampu((0.0, 6.0, 8.5), (0.0, 13.0, 1.0), 420, 6.0, "#7AA8F0")
    pasang_bloom(kuat=0.45, batas=1.02, ukuran=0.52)
    kam = Kamera(lensa=31, bukaan=3.8)

    def perbarui(t):
        for i, pl in enumerate(pelita):
            s = 0.85 + 0.30 * math.sin(t * 7.5 + i * 2.1)
            pl.scale = (s, s, s)
        hero.atur(
            lok=(-0.42, 0.55, 0.18), arah=0, hadapan="belakang",
            bahu_r=18, siku_r=18, bahu_l=-18, siku_l=-18,
            kepala=8 * math.sin(t * 1.1), napas=0.015 * math.sin(t * 2.2),
        )
        u = halus(0.0, 6.10, t)
        mata = V((-0.65, -3.55, 2.05)).lerp(V((-0.25, -5.25, 3.35)), u)
        target = V((0.0, 8.5, 1.35)).lerp(V((0.0, 12.5, 1.45)), u)
        kam.lihat(mata, target, fokus=(0.0, 6.5, 1.2))

    return perbarui, 183 / 30


# ---------------------------------------------------------------- e2 (71.20 - 76.70s): 28 Panel Surya PLTS + Gelombang Listrik!
def e2():
    dasar._BAHAN.clear()
    langit("#0F1D3A", "#36507A", awan=(0.50, 0.82), kuat=0.82)
    _bintang_langit(50, (24, 46), (8, 25))
    TANAH = bahan("tanah-plts", "#2C422E", 0.88, "#1D2E1E", 10.0, 0.25, ao=0.55)
    kotak((0, 10.0, -0.05), (56, 48, 0.1), TANAH, tumpul=0)

    # 28 panel surya instanced
    me_ps = buat_mesh_panel_surya()
    panels = []
    for ir, py in enumerate((3.8, 6.6, 9.6, 12.6)):
        for j in range(7):
            px = -7.8 + j * 2.6
            panels.append(taruh_inst(f"ps_{ir}_{j}", me_ps, (px, py, 0.0), 0, (0.95, 0.95, 0.95)))

    # 6 rumah desa di belakang + tiang & kabel listrik
    rumah_mats = []
    for i, rx in enumerate((-7.5, -4.5, -1.5, 1.5, 4.5, 7.5)):
        rumah_mats.append(_rumah_desa_lampu((rx, 16.5, 0.0), 0, menyala=False, skala=1.05))
    tiang_kabel([(-6.8, 14.4), (-2.2, 14.4), (2.2, 14.4), (6.8, 14.4)], z=4.6)

    # Saklar besar PLTS di depan Hero
    TIANG_S = bahan("tiang-saklar", "#363E4A", 0.45, Metallic=0.82)
    kotak((0.68, 0.95, 0.65), (0.58, 0.36, 1.30), TIANG_S, tumpul=0.02)
    TOMBOL = bahan_nyala("tombol-plts", "#FF3D2E", 5.5)
    bola((0.68, 0.74, 1.02), 0.11, TOMBOL, (1, 0.55, 1), seg=14)
    # Bola gelombang energi neon oranye-kuning menyusur kabel!
    WAVE = bahan_nyala("gelombang-energi", "#FFB930", 14.0)
    bola_wave = bola((-6.8, 14.4, 4.4), 0.28, WAVE, seg=14)

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    matahari(2.0, "#9DC0F8", (42, -16, -24), 2.4)
    lampu((0.0, -2.8, 2.8), (0.0, 2.0, 1.2), 280, 3.0, "#FFE2B2")
    lamp_desa = lampu((0.0, 14.0, 6.5), (0.0, 16.5, 1.5), 0.0, 5.0, "#FFD47A")
    pasang_bloom(kuat=0.52, batas=0.95, ukuran=0.58)
    kam = Kamera(lensa=32, bukaan=3.8)

    def perbarui(t):
        tekan = t >= 1.85
        tb_n = TOMBOL.node_tree.nodes.get("Principled BSDF")
        em_n = TOMBOL.node_tree.nodes.get("Emission")
        if em_n:
            em_n.inputs["Color"].default_value = (*hx("#2BE37A" if tekan else "#FF3D2E"), 1.0)
        elif tb_n:
            tb_n.inputs["Emission Color"].default_value = (*hx("#2BE37A" if tekan else "#FF3D2E"), 1.0)

        # Gelombang energi oranye menyusur kabel ke rumah-rumah!
        if tekan:
            uw = halus(1.85, 4.65, t)
            bola_wave.hide_render = False
            bola_wave.location = (-6.8 + 13.6 * uw, 14.4, 4.35 - 0.35 * math.sin(uw * math.pi))
            for idx, mj in enumerate(rumah_mats):
                nyala_ok = uw >= (idx / 6.0)
                en = mj.node_tree.nodes.get("Emission")
                if en:
                    en.inputs["Strength"].default_value = 7.2 if nyala_ok else 0.0
            lamp_desa.data.energy = 850.0 * uw
        else:
            bola_wave.hide_render = True
            lamp_desa.data.energy = 0.0

        hero.atur(
            lok=(-0.38, 0.85, 0.0), arah=10, hadapan="depan",
            ekspresi="senang" if tekan else "mikir", kedip=kedip_otomatis(t, 0.6),
            bahu_r=ayun_bahu(t, 1.3, 2.3, 18, 92, 0.35, 0.35, 4.0, 2.0), siku_r=28,
            bahu_l=ayun_bahu(t, 2.0, 5.2, -18, -138, 0.45, 0.45, 10.0, 2.0), siku_l=-20,
            napas=0.015 * math.sin(t * 2.4),
        )
        u = halus(0.0, 5.50, t)
        mata = V((-0.35, -4.65, 1.85)).lerp(V((0.15, -7.85, 4.25)), u)
        target = V((0.25, 2.8, 1.35)).lerp(V((0.0, 12.2, 1.75)), u)
        kam.lihat(mata, target, fokus=(0.0, 3.0, 1.2))

    return perbarui, 165 / 30


# ---------------------------------------------------------------- e3 (76.70 - 81.60s): Desa Terang Benderang & Warga Bersorak!
def e3():
    dasar._BAHAN.clear()
    langit("#122447", "#3D5E8C", awan=(0.48, 0.78), kuat=0.88)
    _bintang_langit(55, (20, 42), (7, 25))
    TANAH = bahan("tanah-e3", "#3D5935", 0.85, "#283E22", 12, 0.25, ao=0.52)
    JALAN = bahan("jalan-e3", "#393E47", 0.56, "#282C33", 10, 0.14, ao=0.45)
    kotak((0, 8.0, -0.05), (48, 42, 0.1), TANAH, tumpul=0)
    kotak((0, 2.0, -0.03), (42, 5.2, 0.08), JALAN, tumpul=0)

    # Rumah-rumah terang dengan jendela emas menyala
    for rx, rw in ((-8.2, "#EADCC3"), (-3.0, "#F2E4C9"), (3.2, "#DFE6EC"), (8.4, "#EADCC3")):
        _rumah_desa_lampu((rx, 10.5, 0.0), 0, menyala=True, skala=1.35)
    # Lampu jalan hangat menyala terang
    LT = bahan("tiang-lampu", "#2B313B", 0.45, Metallic=0.82)
    LB = bahan_nyala("bohlam-jalan", "#FFE099", 12.0)
    for lx in (-6.5, -1.8, 3.2, 7.8):
        tabung((lx, 5.2, 0.0), (lx, 5.2, 4.2), 0.06, LT, seg=10, tumpul=0)
        bola((lx, 5.0, 4.2), 0.18, LB, seg=12)
        lampu((lx, 4.8, 3.9), (lx, 2.5, 0.0), 340, 2.2, "#FFD280")

    bidang_cetak("sp-plts", "papan_plts.png", 3.60, 0.84, p=(0.0, 6.8, 3.15), nyala=0.98, murni=True)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    w1 = Tokoh2D("w1", "warga1", skala=1.02, nyala=0.22)
    w2 = Tokoh2D("w2", "warga2", skala=0.98, nyala=0.22)

    rng = random.Random(404)
    cr_xy = []
    for i in range(24):
        x = -6.8 + (13.6 / 23) * i + rng.uniform(-0.18, 0.18)
        if abs(x) < 1.95:
            continue
        cr_xy.append((x, rng.uniform(2.5, 5.4), 0.0, rng.uniform(-12, 12)))
    crowd = sebar_kerumunan(cr_xy, "crowd_cheer", benih=44, nyala=0.20)

    matahari(2.4, "#B5CFFA", (46, -12, -26), 2.4)
    lampu((0.0, -3.5, 2.8), (0.0, 1.5, 1.2), 260, 3.5, "#FFE7BA")
    pasang_bloom(kuat=0.46, batas=1.0, ukuran=0.55)
    kam = Kamera(lensa=32, bukaan=3.6)

    def perbarui(t):
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.055 * abs(math.sin(t * 3.1 + ph))
        hero.atur(lok=(-0.45, 0.45, 0.0), arah=-4, ekspresi="senang", kedip=kedip_otomatis(t, 0.3),
                  bahu_r=ayun_bahu(t, 0.15, 4.7, 22, 148, 0.4, 0.4, 10.0, 2.2), siku_r=18,
                  bahu_l=ayun_bahu(t, 0.2, 4.7, -22, -148, 0.4, 0.4, 10.0, 2.2), siku_l=-18)
        w1.atur(lok=(0.72, 0.65, 0.0), arah=6, kedip=kedip_otomatis(t, 0.9),
                bahu_r=ayun_bahu(t, 0.1, 4.7, 20, 138, 0.4, 0.4, 10.0, 2.0), siku_r=18,
                bahu_l=ayun_bahu(t, 0.1, 4.7, -20, -138, 0.4, 0.4, 10.0, 2.0), siku_l=-18)
        w2.atur(lok=(1.68, 0.85, 0.0), arah=10, kedip=kedip_otomatis(t, 1.5),
                bahu_r=ayun_bahu(t, 0.2, 4.7, 20, 135, 0.4, 0.4, 10.0, 2.1), siku_r=18,
                bahu_l=ayun_bahu(t, 0.2, 4.7, -20, -135, 0.4, 0.4, 10.0, 2.1), siku_l=-18)
        u = halus(0.0, 4.90, t)
        mata = V((0.0, -5.45, 1.65)).lerp(V((0.0, -8.85, 3.05)), u)
        target = V((0.0, 2.4, 1.38)).lerp(V((0.0, 5.2, 2.05)), u)
        kam.lihat(mata, target, fokus=(0.0, 1.2, 1.3))

    return perbarui, 147 / 30


# ---------------------------------------------------------------- e4 (81.60 - 88.90s): Vault Masih Setengah Penuh (Rp9,93 T!) -> Kaget & Gila!
def e4():
    dasar._BAHAN.clear()
    langit("#3B6491", "#B8D0E6", awan=(0.50, 0.78), kuat=0.78)
    LANTAI = bahan("lantai-e4", "#6B5642", 0.44, "#4A3A2B", 10, 0.16, ao=0.62, Coat_Weight=0.28)
    TEMBOK = bahan("tembok-e4", "#C9BFA9", 0.86, "#A69B84", 5.5, 0.22, ao=0.70)
    BAJA = bahan("baja-e4", "#2A313C", 0.45, Metallic=0.82)
    kotak((0, 4.0, -0.05), (22, 24, 0.1), LANTAI, tumpul=0)
    kotak((0, 12.5, 4.2), (22, 0.35, 8.6), TEMBOK, tumpul=0)
    kotak((-7.5, 4.0, 4.2), (0.35, 22, 8.6), TEMBOK, tumpul=0)
    kotak((7.5, 4.0, 4.2), (0.35, 22, 8.6), TEMBOK, tumpul=0)
    kotak((0, 4.0, 8.4), (22, 24, 0.25), BAJA, tumpul=0)

    # 14 palet uang tinggi masih utuh menumpuk!
    me_p = buat_mesh_palet_uang(4, 3, 18, "me-e4")
    pos_p = [(-4.8, 3.2, 1.0), (-2.9, 3.2, 1.15), (2.9, 3.2, 1.12), (4.8, 3.2, 1.05),
             (-4.8, 5.4, 1.25), (-2.8, 5.4, 1.32), (2.8, 5.4, 1.28), (4.8, 5.4, 1.22),
             (-3.8, 8.0, 1.40), (-1.4, 8.0, 1.45), (1.4, 8.0, 1.48), (3.8, 8.0, 1.42),
             (-1.8, 10.4, 1.55), (1.8, 10.4, 1.55)]
    for i, (px, py, scz) in enumerate(pos_p):
        taruh_inst(f"p4_{i}", me_p, (px, py, 0.0), (i % 3 - 1) * 2.5, (1.0, 1.0, scz))
    sebar_uang_lantai(45, ((-3.2, 3.2), (-1.2, 4.0)), benih=84)

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    lampu((-5.0, 2.0, 4.5), (0.0, 3.0, 1.0), 1100, 3.2, "#FFE5B8")
    lampu((0.6, -3.2, 2.6), (0.0, 1.0, 1.2), 280, 3.0, "#EFF6FF")
    lamp_merah = lampu((0.0, -1.5, 2.5), (0.0, 1.0, 1.3), 0.0, 2.4, "#FF3E30")
    pasang_bloom(kuat=0.40, batas=1.08, ukuran=0.52)
    kam = Kamera(lensa=32, bukaan=3.4)

    def perbarui(t):
        eks = "senyum" if t < 1.9 else ("kaget" if t < 3.4 else "panik")
        lamp_merah.data.energy = 240 * halus(3.4, 5.0, t)
        goyang = 0.018 * math.sin(t * 32.0) * math.exp(-max(0, t - 3.5) * 3.0) if t > 3.5 else 0.0
        hero.atur(
            lok=(0.0, 0.65, 0.0), arah=0, hadapan="depan",
            ekspresi=eks, kedip=kedip_otomatis(t, 0.5),
            bahu_r=ayun_bahu(t, 2.4, 7.1, 18, 138, 0.45, 0.4, 5.0, 2.4),
            siku_r=kunci(t, (0, 16), (3.4, 62), (7.3, 66)),
            bahu_l=ayun_bahu(t, 2.4, 7.1, -18, -138, 0.45, 0.4, 5.0, 2.4),
            siku_l=kunci(t, (0, -16), (3.4, -62), (7.3, -66)),
            kepala=6 * math.sin(t * 6.0) if t > 3.5 else 0,
            napas=0.016 * math.sin(t * 3.0),
        )
        u = halus(0.0, 7.30, t)
        mata = V((0.0, -3.55, 1.48)).lerp(V((0.0, -6.95, 2.75)), u) + V((goyang, 0, goyang * 0.6))
        target = V((0.0, 1.25, 1.28)).lerp(V((0.0, 5.5, 2.05)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.8, 1.25))

    return perbarui, 219 / 30


# ---------------------------------------------------------------- f1 (88.90 - 96.70s): Stadion Megah Standar Internasional!
def f1():
    dasar._BAHAN.clear()
    langit("#143B6E", "#6CA7D9", awan=(0.48, 0.78), kuat=0.98)
    PLAZA = bahan("plaza-st", "#B8B4AA", 0.72, "#969288", 12, 0.18, ao=0.52)
    RUMPUT = bahan("rumput-st", "#2C8A3E", 0.82, "#1F6E2E", 14, 0.20, ao=0.45)
    DINDING = bahan("dinding-st", "#EEF1F5", 0.42, "#D2D8E0", 10, 0.12, Coat_Weight=0.45, ao=0.5)
    BIRU_S = bahan("aksen-st", "#1A4D8F", 0.36, Coat_Weight=0.65)
    MENARA = bahan("menara-st", "#2E3540", 0.42, Metallic=0.82)
    SOROT = bahan_nyala("sorot-st", "#FFF6DC", 20.0)

    kotak((0, 10.0, -0.05), (72, 64, 0.1), PLAZA, tumpul=0)
    # Stadion oval arsitektural rapi + atap miring + 4 menara lampu sorot terlihat penuh di langit!
    bola((0, 24.0, 0.02), 8.2, RUMPUT, (1.45, 0.78, 0.02), seg=32)
    # Dinding & tribun bertingkat ramping (tidak memblokir langit!)
    cincin((0, 24.0, 1.1), 11.2, 0.52, DINDING, None, (0, 0, 1), 36)
    cincin((0, 24.0, 2.3), 11.8, 0.42, BIRU_S, None, (0, 0, 1), 36)
    cincin((0, 24.0, 3.3), 12.2, 0.34, DINDING, None, (0, 0, 1), 36)
    # 12 pilar vertikal putih di sekeliling stadion agar berkesan megah
    for ang_d in range(0, 360, 30):
        ar = math.radians(ang_d)
        px = 11.8 * math.cos(ar)
        py = 24.0 + 11.8 * math.sin(ar)
        tabung((px, py, 0.0), (px, py, 3.6), 0.24, DINDING, seg=10, tumpul=0)
    # 4 menara lampu sorot tinggi berkilau bloom!
    for mx, my in ((-12.8, 17.5), (12.8, 17.5), (-13.5, 30.0), (13.5, 30.0)):
        tabung((mx, my, 0.0), (mx, my, 12.0), 0.26, MENARA, seg=10, tumpul=0)
        kotak((mx, my, 12.4), (2.6, 0.55, 1.2), SOROT, tumpul=0.05)

    bidang_cetak("sp-stadion", "papan_stadion.png", 5.8, 1.36, p=(0.0, 9.8, 4.95), nyala=1.02, murni=True)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)

    # 40+ warga bersorak di halaman stadion!
    rng = random.Random(505)
    cr_xy = []
    for i in range(40):
        x = -9.5 + (19.0 / 39) * i + rng.uniform(-0.2, 0.2)
        if abs(x) < 1.65:
            continue
        cr_xy.append((x, rng.uniform(1.8, 5.4), 0.0, rng.uniform(-12, 12)))
    crowd = sebar_kerumunan(cr_xy, "crowd_cheer", benih=55, nyala=0.18)

    matahari(4.8, "#FFF1DA", (46, -12, 38), 1.8)
    lampu((0.0, -4.0, 3.0), (0.0, 3.0, 1.5), 320, 4.0, "#FFFFFF")
    pasang_bloom(kuat=0.46, batas=1.0, ukuran=0.58)
    kam = Kamera(lensa=28, bukaan=4.4)

    def perbarui(t):
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.055 * abs(math.sin(t * 3.2 + ph))
        hero.atur(lok=(0.0, 0.45, 0.0), arah=0, ekspresi="senang", kedip=kedip_otomatis(t, 0.4),
                  bahu_r=ayun_bahu(t, 0.2, 7.5, 22, 148, 0.45, 0.45, 11.0, 2.0), siku_r=18,
                  bahu_l=ayun_bahu(t, 0.2, 7.5, -22, -148, 0.45, 0.45, 11.0, 2.0), siku_l=-18)
        u = halus(0.0, 7.80, t)
        mata = V((0.0, -6.2, 1.85)).lerp(V((-1.0, -13.5, 4.85)), u)
        target = V((0.0, 5.5, 2.35)).lerp(V((0.0, 17.5, 4.25)), u)
        kam.lihat(mata, target, fokus=(0.0, 2.5, 1.5))

    return perbarui, 234 / 30


# ---------------------------------------------------------------- f2 (96.70 - 103.00s): 1 Rumah Sakit + 9 Sekolah Internasional + Ambulans!
def f2():
    dasar._BAHAN.clear()
    langit("#2B86D6", "#CFEBF8", awan=(0.48, 0.78), kuat=1.05)
    TANAH = bahan("tanah-f2", "#5F8F4E", 0.85, "#466E38", 12, 0.22, ao=0.52)
    JALAN = bahan("jalan-f2", "#2D333B", 0.42, "#1E2228", 12, 0.12, ao=0.45)
    PUTIH = bahan("dinding-rs", "#F4F6F9", 0.36, Coat_Weight=0.55, ao=0.45)
    BIRU_K = bahan("kaca-rs", "#1C5A96", 0.12, Coat_Weight=0.95, Metallic=0.35)
    MERAH = bahan_nyala("salib-rs", "#E53529", 3.5)
    ATAP_S = bahan("atap-sek", "#205BA8", 0.62, "#164078", 10, 0.2, ao=0.5)
    DIND_S = bahan("dind-sek", "#F2E9D8", 0.78, "#D6CBB6", 8, 0.18, ao=0.52)
    BAN = bahan("ban-amb", "#171A1F", 0.72)

    kotak((0, 12.0, -0.05), (68, 56, 0.1), TANAH, tumpul=0)
    kotak((0, 2.2, -0.02), (62, 4.4, 0.08), JALAN, tumpul=0)

    # 1 Rumah Sakit Modern (kiri dekat)
    kotak((-2.8, 12.2, 3.4), (4.6, 3.6, 6.8), PUTIH, tumpul=0.04)
    for fz in (2.0, 3.8, 5.5):
        kotak((-2.8, 10.36, fz), (3.8, 0.08, 0.88), BIRU_K, tumpul=0)
    kotak((-2.8, 10.32, 6.6), (1.15, 0.12, 0.34), MERAH, tumpul=0)
    kotak((-2.8, 10.32, 6.6), (0.34, 0.12, 1.15), MERAH, tumpul=0)
    bidang_cetak("sp-rs", "papan_rs.png", 3.6, 0.84, p=(-2.8, 9.6, 4.15), nyala=0.96, murni=True)

    # 9 Sekolah Internasional (3x3 rapi kompak agar 100% masuk frame!)
    for ir in range(3):
        for ic in range(3):
            sx = 1.2 + ic * 2.4
            sy = 10.5 + ir * 3.8
            kotak((sx, sy, 1.35), (2.0, 1.9, 2.7), DIND_S, tumpul=0.02)
            kotak((sx, sy, 2.85), (2.3, 2.2, 0.32), ATAP_S, tumpul=0.02)
            kotak((sx, sy - 0.97, 1.45), (1.5, 0.06, 0.65), BIRU_K, tumpul=0)
    bidang_cetak("sp-sek", "papan_sekolah.png", 3.7, 0.86, p=(2.8, 9.0, 4.25), nyala=0.96, murni=True)

    # Ambulans melaju di tengah jalan agar selalu terlihat jelas!
    amb = kosong("ambulans", None, (-6.0, 3.2, 0.0))
    kotak((0, 0, 1.05), (3.4, 1.55, 1.45), PUTIH, induk=amb, tumpul=0.06)
    kotak((1.1, 0, 0.92), (1.3, 1.48, 1.15), PUTIH, induk=amb, tumpul=0.05)
    kotak((1.2, -0.76, 1.12), (0.85, 0.05, 0.52), BIRU_K, induk=amb, tumpul=0)
    kotak((-0.3, -0.79, 1.12), (0.65, 0.05, 0.20), MERAH, induk=amb, tumpul=0)
    kotak((-0.3, -0.79, 1.12), (0.20, 0.05, 0.65), MERAH, induk=amb, tumpul=0)
    sirine = bola((0.8, 0.0, 1.84), 0.14, MERAH, (1.4, 1.0, 0.7), induk=amb, seg=12)
    roda = [tabung((rx, ry, 0.36), (rx, ry + (0.18 if ry > 0 else -0.18), 0.36), 0.36, BAN, amb, 16, 0.02)
            for rx in (-1.05, 1.10) for ry in (-0.72, 0.72)]

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    rng = random.Random(606)
    cr_xy = [(x, rng.uniform(5.8, 7.6), 0.0, rng.uniform(-10, 10))
             for x in [-6.8 + i * 0.64 for i in range(24)] if abs(x) > 1.2]
    crowd = sebar_kerumunan(cr_xy, "crowd_cheer", benih=66, nyala=0.18)

    matahari(5.0, "#FFF2DA", (46, -12, 38), 1.6)
    lampu((0.0, -4.0, 3.0), (0.0, 3.0, 1.4), 260, 4.0, "#FFFFFF")
    pasang_bloom(kuat=0.35, batas=1.15, ukuran=0.50)
    kam = Kamera(lensa=28, bukaan=4.8)

    def perbarui(t):
        u_a = halus(0.2, 6.1, t)
        amb.location[0] = -6.2 + 12.4 * u_a
        sir_s = 1.0 + 0.35 * math.sin(t * 14.0)
        sirine.scale = (sir_s, sir_s, sir_s)
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.05 * abs(math.sin(t * 3.0 + ph))
        hero.atur(lok=(0.0, -0.35, 0.0), arah=0, ekspresi="senang", kedip=kedip_otomatis(t, 0.5),
                  bahu_r=ayun_bahu(t, 0.2, 6.0, 22, 138, 0.4, 0.4, 10.0, 2.0), siku_r=18,
                  bahu_l=ayun_bahu(t, 0.2, 6.0, -22, -138, 0.4, 0.4, 10.0, 2.0), siku_l=-18)
        u = halus(0.0, 6.30, t)
        mata = V((0.0, -10.8, 2.85)).lerp(V((0.0, -14.8, 4.85)), u)
        target = V((0.2, 8.8, 2.65)).lerp(V((0.4, 11.2, 2.85)), u)
        kam.lihat(mata, target, fokus=(0.0, 4.5, 1.8))

    return perbarui, 189 / 30


# ---------------------------------------------------------------- f3 (103.00 - 105.55s): Penurunan Saldo Visual Hening!
def f3():
    dasar._BAHAN.clear()
    langit("#22344D", "#5E7B9C", awan=(0.50, 0.78), kuat=0.72)
    LANTAI = bahan("lantai-f3", "#6B5642", 0.40, "#4A3A2B", 10, 0.14, ao=0.62, Coat_Weight=0.45)
    TEMBOK = bahan("tembok-f3", "#BEB5A0", 0.86, "#9E947E", 5.5, 0.22, ao=0.70)
    kotak((0, 4.0, -0.05), (22, 24, 0.1), LANTAI, tumpul=0)
    kotak((0, 12.5, 4.2), (22, 0.35, 8.6), TEMBOK, tumpul=0)
    kotak((-7.5, 4.0, 4.2), (0.35, 22, 8.6), TEMBOK, tumpul=0)
    kotak((7.5, 4.0, 4.2), (0.35, 22, 8.6), TEMBOK, tumpul=0)

    me_p = buat_mesh_palet_uang(4, 3, 18, "me-f3")
    shrink = []
    for i, (px, py, scz) in enumerate(((-4.2, 4.0, 1.2), (-2.2, 4.0, 1.25), (2.2, 4.0, 1.22), (4.2, 4.0, 1.18),
                                       (-3.2, 6.8, 1.4), (3.2, 6.8, 1.4), (-1.2, 9.2, 1.5), (1.2, 9.2, 1.5))):
        shrink.append((taruh_inst(f"sh_{i}", me_p, (px, py, 0.0), 0, (1, 1, scz)), scz, i))
    # 4 palet tinggi sisa Rp1,44 T
    for i, (px, py) in enumerate(((-1.9, 5.2), (1.9, 5.2), (-3.0, 8.4), (3.0, 8.4))):
        taruh_inst(f"left_{i}", me_p, (px, py, 0.0), 0, (0.95, 0.95, 1.15))

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    lampu((-4.5, 1.5, 4.2), (0.0, 3.0, 1.0), 900, 3.0, "#FFE2B2")
    lampu((0.4, -3.0, 2.5), (0.0, 1.0, 1.2), 260, 2.8, "#EFF6FF")
    pasang_bloom(kuat=0.35, batas=1.10, ukuran=0.50)
    kam = Kamera(lensa=32, bukaan=3.4)

    def perbarui(t):
        for o, scz, idx in shrink:
            u_d = halus(0.15 + idx * 0.12, 1.35 + idx * 0.12, t)
            o.scale = (1.0, 1.0, max(0.001, scz * (1.0 - u_d)))
        hero.atur(lok=(0.0, 0.65, 0.0), arah=0, ekspresi="kaget" if t < 1.3 else "panik",
                  bahu_r=22, siku_r=38, bahu_l=-22, siku_l=-38, kepala=5 * math.sin(t * 5.0))
        u = halus(0.0, 2.56, t)
        mata = V((0.0, -4.15, 1.55)).lerp(V((0.0, -6.25, 2.25)), u)
        target = V((0.0, 1.65, 1.35)).lerp(V((0.0, 5.2, 1.85)), u)
        kam.lihat(mata, target, fokus=(0.0, 1.2, 1.25))

    return perbarui, 77 / 30


# ---------------------------------------------------------------- g1 (105.55 - 109.30s): Hari 29 Panik Mondar-Mandir!
def g1():
    dasar._BAHAN.clear()
    langit("#1C0B0E", "#4A1519", awan=(0.55, 0.85), kuat=0.72)
    LANTAI = bahan("lantai-g1", "#3D3232", 0.45, "#282020", 10, 0.15, ao=0.62, Coat_Weight=0.32)
    TEMBOK = bahan("tembok-g1", "#5E4644", 0.82, "#422E2C", 6.0, 0.20, ao=0.65)
    BESI = bahan("besi-g1", "#181A1F", 0.35, Metallic=0.88)
    kotak((0, 4.0, -0.05), (20, 18, 0.1), LANTAI, tumpul=0)
    kotak((0, 7.8, 4.0), (20, 0.35, 8.2), TEMBOK, tumpul=0)
    bidang_cetak("sp-h29", "papan_hari29.png", 3.2, 0.75, p=(0.0, 5.8, 3.05), nyala=1.18, murni=True)
    # Bayangan jeruji penjara miring di belakang (tanpa memotong papan!)
    for bx in (-4, -3, -2, 2, 3, 4):
        tabung((bx * 0.95, 6.2, 0.0), (bx * 0.95, 6.2, 5.2), 0.055, BESI, seg=10, tumpul=0)
    me_p = buat_mesh_palet_uang(4, 3, 14, "me-g1")
    taruh_inst("pg1_a", me_p, (-2.8, 3.2, 0.0), 8, (1.0, 1.0, 1.1))
    taruh_inst("pg1_b", me_p, (2.8, 3.2, 0.0), -6, (1.0, 1.0, 1.15))

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.25)
    lampu((0.0, -2.5, 2.8), (0.0, 1.0, 1.2), 340, 2.8, "#FFE0CE")
    lamp_m = lampu((0.0, 3.0, 4.5), (0.0, 2.0, 0.5), 420, 2.5, "#FF382B")
    pasang_bloom(kuat=0.45, batas=1.0, ukuran=0.55)
    kam = Kamera(lensa=34, bukaan=3.2)

    def perbarui(t):
        lamp_m.data.energy = 320 + 220 * math.sin(t * 10.0)
        # Mondar-mandir cepat kiri <-> kanan (balik_x otomatis!)
        p = math.sin(t * 3.4)
        arah_kanan = math.cos(t * 3.4) >= 0
        g = ayun_jalan(t, freq=3.6, amp=28.0)
        hero.atur(lok=(0.88 * p, 0.65, 0.0), arah=0, hadapan="samping", balik_x=(not arah_kanan),
                  ekspresi="panik", **g)
        u = halus(0.0, 3.73, t)
        mata = V((0.0, -4.65, 1.55)).lerp(V((0.0, -4.10, 1.48)), u)
        target = V((0.0, 1.85, 1.45)).lerp(V((0.0, 2.25, 1.55)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.8, 1.25))

    return perbarui, 112 / 30


# ---------------------------------------------------------------- g2 (109.30 - 114.40s): Peluncuran Roket Bakso Raksasa!
def g2():
    dasar._BAHAN.clear()
    langit("#080E1E", "#1C2E52", awan=(0.55, 0.85), kuat=0.72)
    _bintang_langit(75, (28, 56), (9, 32))
    LANDAS = bahan("landas-rkt", "#343942", 0.58, "#22262C", 12, 0.18, ao=0.58)
    PUTIH = bahan("badan-rkt", "#F4F6F9", 0.24, Coat_Weight=0.82, ao=0.4)
    ORANYE = bahan("sirip-rkt", "#E05A2B", 0.34, Coat_Weight=0.7)
    BAJA = bahan("gantry-rkt", "#474F5C", 0.45, Metallic=0.85)
    MANGKOK = bahan("mangkok-rkt", "#F7F3EA", 0.22, Coat_Weight=0.85)
    GARIS_M = bahan("garis-mangkok", "#D13227", 0.35)
    BAKSO_B = bahan("bola-bakso-r", "#8C7460", 0.65, "#6E5847", 10, 0.2)
    API = bahan_nyala("api-rkt", "#FFBA3B", 24.0)
    ASAP = bahan("asap-rkt", "#D8DFE8", 0.88, ao=0.35)

    kotak((0, 12.0, -0.05), (68, 58, 0.1), LANDAS, tumpul=0)
    # Menara gantry baja di samping kiri roket
    kotak((-2.6, 12.0, 4.8), (1.1, 1.1, 9.6), BAJA, tumpul=0)
    for hz in (2.2, 4.4, 6.6, 8.8):
        kotak((-1.5, 12.0, hz), (2.2, 0.24, 0.24), BAJA, tumpul=0)

    # Grup Roket + MANGKOK BAKSO RAKSASA di puncaknya!
    roket = kosong("roket-bakso", None, (0.0, 12.0, 0.0))
    tabung((0, 0, 1.2), (0, 0, 7.6), 0.92, PUTIH, roket, 24, 0.04)
    for sx in (-0.95, 0.95):
        kotak((sx, 0, 2.0), (0.85, 0.14, 1.85), ORANYE, induk=roket, tumpul=0.02)
    tabung((0, 0, 7.6), (0, 0, 8.6), 0.92, ORANYE, roket, 22, 0, r2=0.58)
    # Mangkok bakso raksasa!
    tabung((0, 0, 8.55), (0, 0, 9.85), 0.72, MANGKOK, roket, 24, 0.06, r2=1.42)
    cincin((0, 0, 9.25), 1.09, 0.09, GARIS_M, roket, (0, 0, 1), 24)
    for bx, by, r in ((-0.45, -0.25, 0.42), (0.38, -0.18, 0.46), (0.0, 0.35, 0.40)):
        bola((bx, by, 9.95), r, BAKSO_B, induk=roket, seg=14)
    # Api peluncuran
    api = bola((0, 0, 0.2), 1.05, API, (1.1, 1.1, 2.8), induk=roket, seg=14)
    asap = [bola((math.cos(i) * 1.6, 12.0 + math.sin(i) * 1.0, 0.55), 0.95, ASAP, seg=12) for i in range(8)]

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    lamp_api = lampu((0.0, 10.5, 1.8), (0.0, 12.0, 5.0), 100.0, 3.0, "#FFB84D")
    lampu((0.0, -2.5, 2.4), (0.0, 0.8, 1.2), 240, 2.5, "#C8DCFF")
    pasang_bloom(kuat=0.58, batas=0.92, ukuran=0.62)
    kam = Kamera(lensa=30, bukaan=4.0)

    def perbarui(t):
        liftoff = max(0.0, t - 2.15)
        roket.location[2] = 0.0 if liftoff == 0 else (liftoff ** 2.1) * 2.2
        fl = 0.85 + 0.35 * math.sin(t * 28.0) if t > 1.2 else 0.01
        api.scale = (1.1 * fl, 1.1 * fl, (2.6 + 1.4 * fl) if t > 1.2 else 0.01)
        lamp_api.data.energy = 1400.0 * fl if t > 1.2 else 80.0
        for i, a in enumerate(asap):
            u_a = halus(1.1, 4.8, t)
            a.location = ((math.cos(i * 0.9) * (1.5 + 4.8 * u_a)), 12.0 + math.sin(i) * 1.5, 0.5 + 1.1 * u_a)
            sc = 0.4 + 1.6 * u_a
            a.scale = (sc, sc, sc * 0.72)
        sh = 0.035 * math.sin(t * 42.0) * math.exp(-max(0, t - 2.2) * 0.9) if t > 1.8 else 0.0
        hero.atur(lok=(-0.65, 0.45, 0.0), arah=0, hadapan="belakang",
                  bahu_r=ayun_bahu(t, 1.5, 4.8, 18, 140, 0.5, 0.5, 5.0, 2.0), siku_r=22,
                  bahu_l=-18, siku_l=-18, kepala=-12 * halus(1.8, 4.5, t))
        u = halus(0.0, 5.10, t)
        mata = V((-0.95, -4.65, 1.55)).lerp(V((-0.65, -6.45, 1.85)), u) + V((sh, 0, sh * 0.8))
        target = V((0.0, 11.5, 5.2)).lerp(V((0.0, 12.0, 8.8 + min(8.0, liftoff * 2.2))), u)
        kam.lihat(mata, target, fokus=(0.0, 10.0, 4.0))

    return perbarui, 153 / 30


# ---------------------------------------------------------------- g3 (114.40 - 119.90s): Mangkok Bakso Raksasa di Orbit Bumi!
def g3():
    dasar._BAHAN.clear()
    langit("#02040B", "#08142C", awan=None, kuat=0.35)
    _bintang_langit(95, (18, 46), (-6, 26), (-26, 26), benih=303)
    BUMI = bahan("bumi-orbit", "#1A6ED8", 0.34, "#1E9C4B", 2.2, 0.35, Coat_Weight=0.45)
    ATMO = bahan_nyala("atmo-bumi", "#4CB8FF", 3.4, 0.32)
    MANGKOK = bahan("mangkok-orb", "#F7F3EA", 0.22, Coat_Weight=0.88)
    GARIS = bahan("garis-orb", "#D13227", 0.32)
    KUAH = bahan("kuah-orb", "#C9964B", 0.20, Coat_Weight=0.95)
    BAKSO_B = bahan("bakso-orb", "#8C7460", 0.62, "#6B5544", 12, 0.22)
    DAUN = bahan("daun-bawang", "#3CA84B", 0.52)

    # Cakrawala bumi biru melengkung raksasa di bawah frame!
    bola((0.0, 14.0, -14.8), 14.5, BUMI, seg=42)
    bola((0.0, 14.0, -14.8), 14.95, ATMO, seg=38)

    # Mangkok bakso raksasa melayang & berputar pelan di orbit!
    mb = kosong("bakso-orbit", None, (0.0, 5.2, 2.35))
    tabung((0, 0, -0.55), (0, 0, 0.72), 0.76, MANGKOK, mb, 28, 0.08, r2=1.55)
    cincin((0, 0, 0.14), 1.20, 0.09, GARIS, mb, (0, 0, 1), 28)
    tabung((0, 0, 0.58), (0, 0, 0.68), 1.38, KUAH, mb, 24, 0)
    for bx, by, bz, r in ((-0.52, -0.25, 0.85, 0.44), (0.45, -0.18, 0.88, 0.48), (0.02, 0.42, 0.82, 0.42)):
        bola((bx, by, bz), r, BAKSO_B, induk=mb, seg=18)
    for dx, dy in ((-0.15, -0.55), (0.25, -0.42), (-0.42, 0.30)):
        bola((dx, dy, 0.74), 0.10, DAUN, (1.6, 0.6, 0.3), induk=mb, seg=10)

    matahari(4.8, "#FFF6E5", (38, -14, 24), 1.2)
    lampu((-4.0, 1.5, 5.0), (0.0, 5.2, 2.3), 420, 3.0, "#7EC8FF")
    pasang_bloom(kuat=0.48, batas=0.95, ukuran=0.58)
    kam = Kamera(lensa=34, bukaan=5.0)

    def perbarui(t):
        mb.location[2] = 2.35 + 0.18 * math.sin(t * 1.4)
        mb.rotation_euler = (math.radians(24 + 4 * math.sin(t * 0.9)), math.radians(8 * math.cos(t * 1.1)), math.radians(t * 28.0))
        u = halus(0.0, 5.50, t)
        mata = V((-1.0, -4.45, 3.55)).lerp(V((0.7, -3.55, 3.15)), u)
        target = V((0.0, 5.2, 2.10)).lerp(V((0.0, 5.2, 2.28)), u)
        kam.lihat(mata, target, fokus=(0.0, 5.2, 2.35))

    return perbarui, 165 / 30


# ---------------------------------------------------------------- h1 (119.90 - 129.95s): Hari 30 Sisa Rp79 M + Jeruji Penjara Turun!
def h1():
    dasar._BAHAN.clear()
    langit("#14080B", "#3A1016", awan=(0.55, 0.85), kuat=0.68)
    LANTAI = bahan("lantai-h1", "#332A2C", 0.42, "#221C1D", 10, 0.14, ao=0.62, Coat_Weight=0.35)
    TEMBOK = bahan("tembok-h1", "#4D3E40", 0.84, "#332728", 6.0, 0.20, ao=0.68)
    BESI = bahan("jeruji-h1", "#181B20", 0.34, Metallic=0.90)
    kotak((0, 4.0, -0.05), (20, 18, 0.1), LANTAI, tumpul=0)
    kotak((0, 7.6, 4.0), (20, 0.35, 8.2), TEMBOK, tumpul=0)

    # Hanya 1 palet uang kecil tersisa (Rp79 M!)
    taruh_inst("palet-terakhir", buat_mesh_palet_uang(3, 2, 10, "me-h1"), (-1.45, 2.15, 0.0), -10, (0.95, 0.95, 1.0))
    j_on = bidang_cetak("jam-h1", "jam_2340_on.png", 1.95, 0.73, p=(0.0, 6.2, 4.35), nyala=1.25, murni=True)
    j_off = bidang_cetak("jam-h1-off", "jam_2340_off.png", 1.95, 0.73, p=(0.0, 6.2, 4.35), nyala=1.25, murni=True)

    jeruji = kosong("jeruji-h1", None, (0.0, 1.85, 5.4))
    for x in (-1.8, -1.2, -0.6, 0.0, 0.6, 1.2, 1.8):
        tabung((x, 0, -2.0), (x, 0, 2.0), 0.048, BESI, jeruji, 12, 0)
    for z in (-1.2, 0.0, 1.2):
        kotak((0, 0, z), (3.9, 0.08, 0.08), BESI, induk=jeruji, tumpul=0)

    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.25)
    lampu((0.0, -2.8, 2.6), (0.0, 1.0, 1.2), 320, 2.8, "#FFE2D4")
    lamp_m = lampu((0.0, 2.8, 4.5), (0.0, 1.5, 0.8), 420, 2.8, "#FF3326")
    pasang_bloom(kuat=0.48, batas=0.98, ukuran=0.58)
    kam = Kamera(lensa=33, bukaan=3.2)

    def perbarui(t):
        blink = int(t * 2.0) % 2 == 0
        j_on.hide_render = (not blink)
        j_off.hide_render = blink
        uj = halus(7.20, 7.65, t)
        jeruji.location = (0.0, 1.85, 5.4 - 3.75 * uj)
        sh = 0.028 * math.sin(t * 36.0) * math.exp(-max(0, t - 7.65) * 4.0) if t > 7.6 else 0.0
        lamp_m.data.energy = 320 + 260 * abs(math.sin(t * 4.8))
        hero.atur(
            lok=(0.55 if t > 6.5 else 0.45 + 0.35 * math.sin(t * 2.6), 0.65, 0.0),
            arah=-6, hadapan="depan",
            ekspresi="mikir" if t < 3.4 else "panik", kedip=kedip_otomatis(t, 0.7),
            bahu_r=ayun_bahu(t, 3.0, 9.8, 18, 134, 0.45, 0.4, 5.0, 2.2),
            siku_r=kunci(t, (0, 16), (3.5, 52), (7.6, 66), (10.06, 68)),
            bahu_l=ayun_bahu(t, 3.0, 9.8, -18, -134, 0.45, 0.4, 5.0, 2.2),
            siku_l=kunci(t, (0, -16), (3.5, -52), (7.6, -66), (10.06, -68)),
            kepala=6 * math.sin(t * 5.0) if t > 3.5 else 0,
        )
        u = halus(0.0, 10.06, t)
        mata = V((0.0, -4.45, 1.56)).lerp(V((0.0, -5.25, 1.62)), u) + V((sh, 0, sh * 0.7))
        target = V((0.0, 1.85, 1.45)).lerp(V((0.0, 2.25, 1.65)), u)
        kam.lihat(mata, target, fokus=(0.2, 0.8, 1.3))

    return perbarui, 302 / 30


# ---------------------------------------------------------------- h2 (129.95 - 135.60s): 790.000 Paket Sembako (60+ Tumpukan Instanced!)
def h2():
    dasar._BAHAN.clear()
    langit("#2B8AD8", "#CFEBF8", awan=(0.48, 0.78), kuat=1.06)
    LANTAI = bahan("plaza-h2", "#ABA396", 0.72, "#8C8478", 12, 0.20, ao=0.55)
    TRUK_B = bahan("truk-biru", "#1B5EA8", 0.34, Coat_Weight=0.72)
    TRUK_P = bahan("truk-putih", "#F2F4F7", 0.32, Coat_Weight=0.65)
    BAN = bahan("ban-h2", "#171A1F", 0.72)
    kotak((0, 10.0, -0.05), (68, 56, 0.1), LANTAI, tumpul=0)

    # 60+ tumpukan kardus sembako instanced membentuk gelombang tak berujung!
    me_sb = buat_mesh_kardus_sembako()
    rng = random.Random(707)
    for ir in range(5):
        for ic in range(12):
            sx = -11.0 + ic * 2.0 + rng.uniform(-0.12, 0.12)
            sy = 6.2 + ir * 2.25
            if abs(sx) < 2.1 and ir == 0:
                continue
            sc = rng.uniform(0.92, 1.15)
            taruh_inst(f"sb_{ir}_{ic}", me_sb, (sx, sy, 0.0), rng.uniform(-6, 6), (sc, sc, sc * (1.0 + ir * 0.12)))

    # Truk distribusi di sisi kanan tengah
    tr = kosong("truk-sembako", None, (5.8, 3.6, 0.0))
    kotak((0, 0, 1.65), (4.8, 2.1, 2.1), TRUK_P, induk=tr, tumpul=0.04)
    kotak((-3.1, 0, 1.25), (1.7, 1.95, 1.7), TRUK_B, induk=tr, tumpul=0.05)
    for rx in (-3.0, 1.2):
        for ry in (-0.98, 0.98):
            tabung((rx, ry, 0.44), (rx, ry + (0.2 if ry > 0 else -0.2), 0.44), 0.44, BAN, tr, 14, 0.02)

    bidang_cetak("sp-sb", "papan_sembako.png", 5.2, 1.22, p=(0.0, 5.8, 3.85), nyala=0.98, murni=True)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    cr_xy = [(x, rng.uniform(1.8, 4.6), 0.0, rng.uniform(-12, 12))
             for x in [-9.2 + i * 0.50 for i in range(38)] if abs(x) > 1.35]
    crowd = sebar_kerumunan(cr_xy, "crowd_cheer", benih=77, nyala=0.18)

    matahari(5.0, "#FFF2DA", (46, -12, 38), 1.6)
    lampu((0.0, -4.0, 3.0), (0.0, 3.0, 1.5), 260, 4.0, "#FFFFFF")
    pasang_bloom(kuat=0.28, batas=1.20, ukuran=0.45)
    kam = Kamera(lensa=30, bukaan=4.2)

    def perbarui(t):
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.055 * abs(math.sin(t * 3.1 + ph))
        hero.atur(lok=(0.0, 0.45, 0.0), arah=0, ekspresi="senang", kedip=kedip_otomatis(t, 0.4),
                  bahu_r=ayun_bahu(t, 0.2, 5.4, 22, 148, 0.4, 0.4, 11.0, 2.0), siku_r=18,
                  bahu_l=ayun_bahu(t, 0.2, 5.4, -22, -148, 0.4, 0.4, 11.0, 2.0), siku_l=-18)
        u = halus(0.0, 5.66, t)
        mata = V((0.0, -5.2, 1.72)).lerp(V((-1.4, -10.8, 5.25)), u)
        target = V((0.0, 3.2, 1.65)).lerp(V((0.0, 8.8, 2.65)), u)
        kam.lihat(mata, target, fokus=(0.0, 1.8, 1.4))

    return perbarui, 170 / 30


# ---------------------------------------------------------------- h3 (135.60 - 143.55s): Lega... Tapi Tunggu, Sisa Rp20.000 di Saku!
def h3():
    dasar._BAHAN.clear()
    l_sore = langit("#367CC4", "#F2BE86", awan=(0.48, 0.78), kuat=1.02)
    JALAN = bahan("jalan-h3", "#2E333B", 0.48, "#1E2228", 12, 0.14, ao=0.52)
    TROTOAR = bahan("trot-h3", "#8C8880", 0.72, "#6E6B64", 10, 0.2, ao=0.55)
    kotak((0, 6.0, -0.05), (44, 34, 0.1), JALAN, tumpul=0)
    kotak((0, 1.8, 0.05), (40, 3.2, 0.1), TROTOAR, tumpul=0.015)
    rumah_kampung((-4.8, 7.5, 0.0), 0, "#EADCC3", "#BA4B32", warung=False)
    rumah_kampung((4.6, 7.8, 0.0), 0, "#DFE6EC", "#9C422B", warung=False)
    tiang_kabel([(-5.5, 3.6), (5.5, 3.6)], z=4.8)

    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("uang20k", 1.25), nyala=0.22)
    m_sun = matahari(4.2, "#FFD29E", (54, -10, 32), 2.0)
    l_fill = lampu((0.0, -3.5, 2.5), (0.0, 1.0, 1.2), 260, 2.8, "#FFFFFF")
    pasang_bloom(kuat=0.32, batas=1.15, ukuran=0.48)
    kam = Kamera(lensa=34, bukaan=2.8)

    def perbarui(t):
        twist = t >= 3.85
        u_tw = halus(3.85, 4.75, t)
        # Langit & cahaya mendadak gelap mencekam saat menemukan Rp20.000!
        m_sun.data.energy = 4.2 * (1.0 - 0.72 * u_tw)
        l_fill.data.energy = 260.0 * (1.0 + 0.18 * u_tw)
        eks = "senang" if t < 3.65 else ("kaget" if t < 4.7 else "panik")
        sh = 0.020 * math.sin(t * 36.0) * math.exp(-max(0, t - 3.95) * 3.0) if t > 3.9 else 0.0
        hero.atur(
            lok=(0.0, 0.65, 0.0), arah=0, ekspresi=eks, kedip=kedip_otomatis(t, 0.5),
            bahu_r=ayun_bahu(t, 3.6, 7.8, 16, 118, 0.35, 0.35, 4.0, 2.4),
            siku_r=kunci(t, (0, 14), (3.8, 42), (7.9, 48)),
            bahu_l=ayun_bahu(t, 4.2, 7.8, -16, -124, 0.4, 0.35, 5.0, 2.6),
            siku_l=kunci(t, (0, -14), (4.5, -52), (7.9, -58)),
            kepala=5 * math.sin(t * 6.0) if twist else 0,
            napas=0.015 * math.sin(t * 2.5),
        )
        # Wajib SETELAH hero.atur() agar tidak tertimpa!
        hero.prop_r.hide_render = (t < 3.65)
        # Whip zoom-in dramatis saat uang hijau 20K diangkat!
        mata = V((0.0, -4.45, 1.50)).lerp(V((0.08, -2.55, 1.48)), u_tw) + V((sh, 0, sh * 0.7))
        target = V((0.0, 1.25, 1.32)).lerp(V((0.02, 0.65, 1.44)), u_tw)
        kam.lihat(mata, target, fokus=(0.0, 0.65, 1.38))

    return perbarui, 238 / 30


# ---------------------------------------------------------------- i1 (143.55 - 151.90s): Jalan Malam Sepi 23:40 — Berlari Panik!
def i1():
    dasar._BAHAN.clear()
    langit("#050A16", "#111F3A", awan=(0.55, 0.85), kuat=0.58)
    _bintang_langit(55, (20, 42), (7, 24))
    ASPAL = bahan("aspal-i1", "#141820", 0.22, "#0B0E14", 12, 0.06, Coat_Weight=0.88, ao=0.45)
    TROTOAR = bahan("trot-i1", "#4C5159", 0.64, "#353940", 10, 0.16, ao=0.55)
    RUKO = bahan("ruko-tutup", "#383F4C", 0.82, "#272C36", 8, 0.18, ao=0.62)
    ROLL = bahan("rolling-door", "#222730", 0.45, Metallic=0.75, ao=0.5)
    TIANG = bahan("tiang-i1", "#232830", 0.42, Metallic=0.82)
    LAMPU_B = bahan_nyala("lamp-biru-i1", "#8CC4FF", 11.0)

    kotak((0, 2.0, -0.05), (56, 32, 0.1), ASPAL, tumpul=0)
    kotak((0, 4.2, 0.06), (56, 3.2, 0.12), TROTOAR, tumpul=0.01)
    # Deretan ruko TUTUP (rolling door semua, 0 orang di jalan!)
    for rx in range(-14, 18, 5):
        kotak((rx, 8.2, 2.4), (4.6, 3.6, 4.8), RUKO, tumpul=0.02)
        kotak((rx, 6.38, 1.35), (3.6, 0.08, 2.7), ROLL, tumpul=0)
    for lx in (-9.0, -3.0, 3.0, 9.0, 15.0):
        tabung((lx, 3.6, 0.0), (lx, 3.6, 4.6), 0.065, TIANG, seg=10, tumpul=0)
        bola((lx, 3.2, 4.6), 0.17, LAMPU_B, seg=12)
        lampu((lx, 3.0, 4.2), (lx, 1.0, 0.0), 280, 2.6, "#7EB4FF")

    j_on = bidang_cetak("jam-i1-on", "jam_2340_on.png", 1.85, 0.70, p=(0.0, 5.2, 3.35), nyala=1.35, murni=True)
    j_off = bidang_cetak("jam-i1-off", "jam_2340_off.png", 1.85, 0.70, p=(0.0, 5.2, 3.35), nyala=1.35, murni=True)

    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("uang20k", 1.15), nyala=0.30)
    lampu((0.0, -3.2, 2.6), (0.0, 0.8, 1.2), 340, 3.2, "#CFE2FF")
    pasang_bloom(kuat=0.52, batas=0.96, ukuran=0.58)
    kam = Kamera(lensa=33, bukaan=3.4)

    def perbarui(t):
        blink = int(t * 2.0) % 2 == 0
        j_on.hide_render = (not blink)
        j_off.hide_render = blink
        u = halus(0.0, 8.33, t)
        hx_ = -7.5 + 15.0 * u
        g = ayun_jalan(t, freq=3.9, amp=32.0)
        hero.atur(lok=(hx_, 0.65, 0.0), arah=0, hadapan="samping", ekspresi="panik", **g)
        j_on.location[0] = j_off.location[0] = hx_ + 0.5
        kam.lihat(V((hx_ - 0.6, -4.65, 1.50)), V((hx_ + 0.55, 1.2, 1.38)), fokus=(hx_, 0.65, 1.25))

    return perbarui, 250 / 30


# ---------------------------------------------------------------- i2 (151.90 - 154.20s): Close-Up 20 Menit Lagi -> Sinar Emas Angkringan!
def i2():
    dasar._BAHAN.clear()
    langit("#050A16", "#111F3A", awan=None, kuat=0.58)
    _bintang_langit(40, (16, 34), (6, 20))
    j_on = bidang_cetak("jam-i2-on", "jam_2340_on.png", 1.05, 0.39, p=(0.0, 2.6, 2.38), nyala=1.45, murni=True)
    j_off = bidang_cetak("jam-i2-off", "jam_2340_off.png", 1.05, 0.39, p=(0.0, 2.6, 2.38), nyala=1.45, murni=True)

    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("uang20k", 1.15), nyala=0.24)
    l_biru = lampu((-2.5, -2.5, 2.2), (0.0, 0.65, 1.45), 260, 2.2, "#78B2FF")
    l_emas = lampu((2.8, -1.8, 1.8), (0.0, 0.65, 1.45), 0.0, 2.0, "#FFB84D")
    pasang_bloom(kuat=0.50, batas=0.96, ukuran=0.55)
    kam = Kamera(lensa=38, bukaan=3.6)

    def perbarui(t):
        blink = int(t * 2.5) % 2 == 0
        j_on.hide_render = (not blink)
        j_off.hide_render = blink
        uw = halus(1.15, 2.22, t)
        l_emas.data.energy = 620.0 * uw
        l_biru.data.energy = 260.0 * (1.0 - 0.55 * uw)
        eks = "panik" if t < 1.25 else ("kaget" if t < 1.75 else "senyum")
        hero.atur(
            lok=(0.0, 0.65, 0.0), arah=2, ekspresi=eks,
            bahu_r=92 + 4 * math.sin(t * 14.0) * (1.0 - uw), siku_r=36,
            bahu_l=-22, siku_l=-22, kepala=-3 * uw,
        )
        kam.lihat(V((0.0, -3.45, 1.50)).lerp(V((0.04, -3.10, 1.52)), uw), V((0.0, 0.65, 1.46)), fokus=(0.0, 0.65, 1.46))

    return perbarui, 69 / 30


# ---------------------------------------------------------------- j1 (154.20 - 164.80s): Klimaks Angkringan Kakek, 20K -> Kopi -> 00:00 BEBAS!
def j1():
    dasar._BAHAN.clear()
    langit("#081124", "#1B2D50", awan=(0.55, 0.85), kuat=0.68)
    _bintang_langit(60, (18, 40), (7, 24))
    g, j_on, j_off, j_00, uap_pts = _angkringan_set(jam_mode="2340", etalase=True)
    # Pohon rimbun di kanan belakang + rumah gelap
    _bangun_pohon((3.2, 4.2, 0.0), 1.35, 91)
    rumah_kampung((-4.8, 6.2, 0.0), 0, "#383D47", "#4D2C22", warung=False)

    # Kakek (modular rig!) & Hero (uang20k di kanan, kopi di kiri)
    kakek = Tokoh2D("kakek", "kakek", prop_l=("kopi", 1.0), nyala=0.22)
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("uang20k", 1.05), prop_l=("kopi", 1.0), nyala=0.22)
    surat_robek = bidang_cetak("srt-robek", "prop_surat_robek.png", 0.60, 0.42, p=(0.48, 0.82, 1.55), nyala=0.28, transparan=True)

    # Lampu bohlam hangat sebagai sumber cahaya utama oase!
    lampu((0.0, 0.85, 2.10), (0.0, 0.8, 1.0), 380, 2.2, "#FFD485")
    lampu((0.0, -2.5, 2.4), (0.0, 0.8, 1.2), 200, 3.0, "#B8D2FF")
    lamp_mobil = lampu((-10.0, -1.8, 0.8), (0.0, 1.5, 0.8), 0.0, 1.6, "#FFF2C8")
    pasang_bloom(kuat=0.40, batas=1.08, ukuran=0.52)
    kam = Kamera(lensa=34, bukaan=2.6)

    def perbarui(t):
        # Uap kopi naik terus di atas kedua gelas
        for uo, idx in uap_pts:
            ph = (t * 0.65 + idx * 0.18) % 1.0
            uo.location[2] = 1.32 + 0.34 * ph
            uo.location[0] = (-0.18 if idx % 2 == 0 else 0.04) + 0.025 * math.sin(t * 3.0 + idx)
            sc = 0.65 + 0.55 * ph
            uo.scale = (sc, sc, sc)

        # Sorot lampu mobil lewat sekilas di latar belakang (t=1.6..3.2s)
        um = halus(1.6, 3.2, t)
        lamp_mobil.location = (-10.0 + 20.0 * um, -1.8, 0.85)
        lamp_mobil.data.energy = 380.0 * math.sin(um * math.pi) if 1.6 < t < 3.2 else 0.0

        # Jam digital berubah ke 00:00 BEBAS! saat transaksi tuntas (t=8.0s)
        bebas = t >= 8.0
        blink = int(t * 2.0) % 2 == 0
        j_on.hide_render = bebas or (not blink)
        j_off.hide_render = bebas or blink
        j_00.hide_render = (not bebas)

        # Surat robek melayang bahagia saat 00:00!
        if t >= 7.8:
            usr = halus(7.8, 10.4, t)
            surat_robek.hide_render = False
            surat_robek.location = (0.58 + 0.22 * math.sin(usr * 5.0), 0.72, 1.68 + 0.42 * usr)
            surat_robek.rotation_euler = (0, 0, math.radians(-18 + 38 * usr))
            sc_r = 1.0 - 0.25 * usr
            surat_robek.scale = (sc_r, sc_r, sc_r)
        else:
            surat_robek.hide_render = True

        # Kakek berdiri sedikit lebih tinggi agar rompi cokelat bermotif & wajah tampil utuh di atas meja!
        kakek.atur(
            lok=(-0.56, 1.88, 0.44), arah=4, ekspresi="senang", kedip=kedip_otomatis(t, 1.2),
            bahu_r=18, siku_r=24,
            bahu_l=ayun_bahu(t, 3.0, 5.2, -20, -96, 0.45, 0.4, 4.0, 1.8), siku_l=-28,
            kepala=4 * math.sin(t * 2.4), napas=0.012 * math.sin(t * 2.0),
        )
        kakek.prop_l.hide_render = (t >= 4.9)

        # Hero berdiri DI DEPAN bangku (y=-0.05) supaya kaki & sepatu 100% utuh bebas tembus bangku!
        u_d = halus(0.0, 2.6, t)
        if t < 2.6:
            gw = ayun_jalan(t, freq=2.8, amp=22.0)
            hero.atur(lok=(1.95 - 1.15 * u_d, -0.05, 0.0), arah=-4, hadapan="samping", balik_x=True, ekspresi="senyum", **gw)
            hero.prop_r.hide_render = True
            hero.prop_l.hide_render = True
        else:
            hero.atur(
                lok=(0.80, -0.05, 0.0), arah=-6, hadapan="depan", ekspresi="senang",
                kedip=kedip_otomatis(t, 0.5),
                bahu_r=ayun_bahu(t, 2.8, 4.9, 18, 108, 0.45, 0.35, 4.0, 1.8), siku_r=34,
                bahu_l=ayun_bahu(t, 4.9, 10.4, -18, -104, 0.45, 0.4, 4.0, 1.4), siku_l=-40,
                kepala=4 * math.sin(t * 1.9), napas=0.012 * math.sin(t * 2.1),
            )
            # Wajib SETELAH hero.atur() supaya prop berganti bersih!
            hero.prop_r.hide_render = (t >= 4.9)
            hero.prop_l.hide_render = (t < 4.9)

        u = halus(0.0, 10.60, t)
        mata = V((0.0, -6.35, 1.62)).lerp(V((0.04, -5.85, 1.68)), u)
        target = V((0.0, 1.15, 1.48)).lerp(V((0.04, 1.25, 1.56)), u)
        kam.lihat(mata, target, fokus=(0.0, 0.8, 1.45))

    return perbarui, 318 / 30


# ---------------------------------------------------------------- j2 (164.80 - 177.00s): Penutup Reflektif — Crane-Out Langit Bintang!
def j2():
    dasar._BAHAN.clear()
    langit("#050A18", "#162A4E", awan=(0.55, 0.85), kuat=0.65)
    _bintang_langit(95, (14, 42), (6, 28), (-22, 22), benih=512)
    g, j_on, j_off, j_00, uap_pts = _angkringan_set(jam_mode="0000", etalase=True)
    _bangun_pohon((3.2, 4.2, 0.0), 1.35, 91)
    _bangun_pohon((-3.8, 4.6, 0.0), 1.20, 92)
    rumah_kampung((-5.2, 7.2, 0.0), 0, "#383D47", "#4D2C22", warung=False)

    kakek = Tokoh2D("kakek", "kakek", nyala=0.22)
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_l=("kopi", 1.0), nyala=0.22)
    lampu((0.0, 0.85, 2.10), (0.0, 0.8, 1.0), 400, 2.2, "#FFD485")
    lampu((0.0, -2.5, 2.4), (0.0, 0.8, 1.2), 180, 3.0, "#A9C8FF")
    pasang_bloom(kuat=0.40, batas=1.08, ukuran=0.52)
    kam = Kamera(lensa=32, bukaan=3.4)

    def perbarui(t):
        for uo, idx in uap_pts:
            ph = (t * 0.62 + idx * 0.18) % 1.0
            uo.location[2] = 1.32 + 0.36 * ph
            uo.location[0] = (-0.18 if idx % 2 == 0 else 0.04) + 0.025 * math.sin(t * 2.8 + idx)
            sc = 0.65 + 0.55 * ph
            uo.scale = (sc, sc, sc)
        kakek.atur(lok=(-0.56, 1.88, 0.44), arah=4, ekspresi="senang", kedip=kedip_otomatis(t, 1.0),
                   bahu_r=22 + 6 * math.sin(t * 1.8), siku_r=30, bahu_l=-18, siku_l=-22,
                   kepala=5 * math.sin(t * 1.4), napas=0.012 * math.sin(t * 2.0))
        hero.atur(lok=(0.80, -0.05, 0.0), arah=-6, ekspresi="senyum", kedip=kedip_otomatis(t, 0.4),
                  bahu_r=16, siku_r=18, bahu_l=-98 + 4 * math.sin(t * 1.5), siku_l=-44,
                  kepala=4 * math.sin(t * 1.2), napas=0.012 * math.sin(t * 2.1))
        # Crane zoom-out lambat menyisakan ruang langit berbintang luas untuk pertanyaan penutup & CTA!
        u = halus(0.0, 12.20, t)
        mata = V((0.0, -5.85, 1.62)).lerp(V((0.0, -9.25, 3.65)), u)
        target = V((0.0, 1.35, 1.55)).lerp(V((0.0, 1.85, 2.75)), u)
        kam.lihat(mata, target, fokus=(0.0, 1.0, 1.5))

    return perbarui, 366 / 30


ADEGAN = {
    "a1": a1, "a2": a2, "a3": a3,
    "b1": b1, "b2": b2,
    "c1": c1, "c2": c2, "c3": c3,
    "d1": d1, "d2": d2, "d3": d3,
    "e1": e1, "e2": e2, "e3": e3, "e4": e4,
    "f1": f1, "f2": f2, "f3": f3,
    "g1": g1, "g2": g2, "g3": g3,
    "h1": h1, "h2": h2, "h3": h3,
    "i1": i1, "i2": i2,
    "j1": j1, "j2": j2,
}

if __name__ == "__main__":
    jalankan(ADEGAN)

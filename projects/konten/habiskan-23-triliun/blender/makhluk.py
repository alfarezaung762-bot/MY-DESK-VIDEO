"""Tokoh, ikan, umpan, dan alat pancing. Semua dibuat dari kode, tanpa model dari luar."""
from dasar import *


# ================================================================ tokoh
def ik(a, t, l1, l2, kutub):
    """Letak siku atau lutut supaya ujungnya mencapai t."""
    a, t = V(a), V(t)
    d = t - a
    jauh = min(d.length, (l1 + l2) * 0.999)
    d = d.normalized() * jauh if d.length > 1e-6 else V((0, 0, -0.01))
    t, u = a + d, d.normalized()
    k = V(kutub) - u * V(kutub).dot(u)
    k = k.normalized() if k.length > 1e-6 else V((0, 0, 1))
    x = (l1 * l1 - l2 * l2 + jauh * jauh) / (2 * jauh)
    return a + u * x + k * math.sqrt(max(0.0, l1 * l1 - x * x)), t


class Tokoh:
    """Orang manekin setinggi 1,75 m yang menghadap -Y. Tangan dan kaki diatur lewat titik tujuan."""
    LENGAN, KAKI = 0.285, 0.365

    def __init__(s, kaus="#F28A1E", celana="#2E4A6B", topi="caping", kulit="#B9794E", pelampung=False, alas="sandal"):
        id_ = f"{kaus}{celana}{kulit}"
        KULIT = bahan("kulit" + kulit, kulit, 0.55, Subsurface_Weight=0.08)
        KAUS = bahan("kaus" + kaus, kaus, 0.8, benjol=0.12, skala=30)
        CELANA = bahan("celana" + celana, celana, 0.85, benjol=0.18, skala=40)
        HITAM = bahan("hitam", "#15100E", 0.22)
        BIBIR = bahan("bibir", "#7A3B2A", 0.6)
        s.badan = kosong("badan")
        s.kepala = kosong("kepala", s.badan)
        b, k = s.badan, s.kepala
        kapsul((0, 0, 0.80), (0, 0, 0.88), 0.165, 0.165, CELANA, 0.8, b)
        kapsul((0, 0, 0.93), (0, -0.01, 1.21), 0.17, 0.185, KAUS, 0.8, b)
        kapsul((0, -0.01, 1.32), (0, -0.015, 1.45), 0.055, 0.052, KULIT, 1, b)
        if pelampung:
            MERAH, KUNING = bahan("rompi", "#D9342B", 0.65, benjol=0.15, skala=16), bahan("rompi2", "#F6D743", 0.45)
            kapsul((0, 0, 0.965), (0, -0.01, 1.205), 0.187, 0.2, MERAH, 0.86, b)
            kotak((0, -0.168, 1.08), (0.022, 0.03, 0.27), KAUS, induk=b)
            for z in (0.98, 1.14):
                kotak((0, -0.176, z), (0.09, 0.022, 0.03), bahan("gesper", "#1B1D20", 0.4), induk=b)
                r = 0.19 + (z - 0.965) * 0.055
                cincin((0, -0.004, z), r, 0.012, KUNING, b).scale = (1, 0.87, 1.3)
        # kepala, pusatnya di pangkal leher
        bola((0, -0.02, 0.15), 0.135, KULIT, (0.95, 0.98, 1.12), k)
        s.mata, s.kilau, s.alis = [], [], []
        for x in (-1, 1):
            m = bola((0.05 * x, -0.142, 0.17), 0.0185, HITAM, (1, 0.6, 1.35), k)
            s.kilau.append(bola((0.05 * x + 0.006, -0.153, 0.178), 0.0052, bahan_nyala("kilau", "#FFFFFF", 1.2), (1, 0.6, 1), k, 10))
            s.mata.append(m)
            bola((0.13 * x, -0.01, 0.14), 0.03, KULIT, (0.5, 1, 1.2), k)
            s.alis.append(kapsul((-0.024, 0, 0), (0.024, 0, 0), 0.0068, 0.0068, HITAM, 1, k, 12))
        bola((0, -0.16, 0.13), 0.022, KULIT, (1, 1, 1.1), k)
        def lengkung_mulut(h):
            return [(x * 0.036, -0.1435 - 0.004 * (1 - x * x), 0.083 + h * (x * x - 0.5) * 0.022) for x in (i / 6 - 1 for i in range(13))]
        s.mulut = {"senyum": tali(lengkung_mulut(1), 0.0055, BIBIR, induk=k), "datar": tali(lengkung_mulut(0.05), 0.0055, BIBIR, induk=k),
                   "sedih": tali(lengkung_mulut(-0.9), 0.0055, BIBIR, induk=k), "o": bola((0, -0.142, 0.083), 0.02, BIBIR, (0.9, 0.5, 1.15), k),
                   "tawa": s._tawa(k)}
        if topi == "caping":
            s._caping(k)
        elif topi:
            KAIN = bahan("topi" + topi, topi, 0.85, benjol=0.12, skala=30)
            bola((0, 0.0, 0.225), 0.146, KAIN, (0.98, 1.0, 0.72), k)
            kapsul((0, -0.115, 0.246), (0, -0.215, 0.228), 0.082, 0.076, KAIN, 0.14, k)
        else:
            bola((0, 0.0, 0.185), 0.142, HITAM, (0.98, 1.0, 0.92), k)
        # anggota badan, ditaruh per frame dari pangkal ke ujung
        L, K = s.LENGAN, s.KAKI
        s.lengan = {x: (kapsul((0, 0, 0), (0, 0, L * 0.62), 0.07, 0.062, KAUS), kapsul((0, 0, 0), (0, 0, L), 0.05, 0.045, KULIT), kapsul((0, 0, 0), (0, 0, L), 0.045, 0.036, KULIT), s._tangan(KULIT, x)) for x in (1, -1)}
        s.tungkai = {x: (kapsul((0, 0, 0), (0, 0, K * 0.92), 0.098, 0.088, CELANA), kapsul((0, 0, 0), (0, 0, K), 0.064, 0.045, KULIT), s._kaki(KULIT, alas)) for x in (1, -1)}
        s.atur()

    def _kaki(s, m, alas):
        """Telapak bulat tanpa jari dengan sandal jepit atau sepatu. Titik nol di mata kaki, lantai di z = -0.082."""
        g = kosong("kaki")
        if alas == "sepatu":
            KAIN, PUTIH = bahan("sepatu", "#D8352A", 0.6, benjol=0.1, skala=40), bahan("sepatu-sol", "#F6F4EE", 0.6)
            kapsul((0, 0.045, -0.063), (0, -0.155, -0.063), 0.066, 0.075, PUTIH, 0.27, g)
            kapsul((0, 0.036, -0.034), (0, -0.142, -0.042), 0.059, 0.066, KAIN, 0.72, g)
            kapsul((0, 0.014, -0.03), (0, 0.004, 0.022), 0.058, 0.056, KAIN, 1, g)
            bola((0, -0.172, -0.046), 0.058, PUTIH, (1.08, 0.72, 0.62), g)
            for y, z in ((-0.066, 0.016), (-0.094, 0.011), (-0.122, 0.006)):
                kapsul((-0.03, y, z - 0.006), (0.03, y, z - 0.006), 0.0065, 0.0065, PUTIH, 1, g, 12)
            return g
        SOL, BIRU = bahan("sol", "#F5F3EC", 0.6, "#E4E0D2", 20, 0.05), bahan("biru", "#1E73D8", 0.4)
        kapsul((0, 0.042, -0.0755), (0, -0.158, -0.0755), 0.062, 0.071, BIRU, 0.1, g)
        kapsul((0, 0.042, -0.062), (0, -0.158, -0.062), 0.062, 0.071, SOL, 0.22, g)
        kapsul((0, 0.04, -0.012), (0, -0.152, -0.02), 0.05, 0.058, m, 0.68, g)
        for x in (-1, 1):  # tali jepit membentuk huruf V di atas telapak
            tali([(x * 0.062 * math.cos(a), -0.142 + 0.115 * u, -0.018 + 0.043 * math.sin(a)) for u, a in ((i / 16, math.radians(90 - 125 * i / 16)) for i in range(17))], 0.0105, BIRU, induk=g)
        bola((0, -0.146, 0.026), 0.015, BIRU, (1, 1, 0.8), g)
        return g

    def _tangan(s, m, x):
        return bola((0, 0, 0), 0.052, m)  # permintaan pemilik: tangan bulat polos, tanpa jari

    def _tawa(s, k):
        muka = lambda x, z, d: (x, -(0.02 + 0.1323 * math.sqrt(max(0.05, 1 - (x / 0.128) ** 2 - ((z - 0.15) / 0.151) ** 2))) - 0.003 - d, z)
        r = Rakit()
        for w, z0, dalam, warna, d in ((0.047, 0.092, 0.038, "#5A1F1A", 0), (0.039, 0.0905, 0.012, "#FFFFFF", 0.0014), (0.023, 0.069, 0.012, "#DE6F66", 0.0014)):
            xs = np.linspace(-w, w, 15)
            atas = lambda x: z0 + (0.012 if warna != "#DE6F66" else 0) * (x / w) ** 2
            r.kisi(np.array([[muka(x, atas(x) - q * dalam * math.sqrt(max(0, 1 - (x / w) ** 2)), d) for x in xs] for q in (0, .33, .66, 1)]), hx(warna))
        return r.jadi("tawa", [bahan("mulut-tawa", kasar=0.5, titik=True)], k)[0]

    def _caping(s, k):
        CAPING = bahan("caping", "#E3C27A", 0.7, "#B98F45", 6, 0.6, (1, 1, 14))
        bm = bmesh.new()
        prof = [(0.03, 0.23), (0.14, 0.15), (0.27, 0.055), (0.36, 0.0), (0.355, -0.012), (0.2, 0.07)]
        rg = [[bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for a in (2 * PI * i / 48 for i in range(48))] for r, z in prof]
        pc = bm.verts.new((0, 0, 0.235))
        for i in range(48):
            bm.faces.new((pc, rg[0][i], rg[0][(i + 1) % 48]))
            for a, b in zip(rg, rg[1:]):
                bm.faces.new((a[i], b[i], b[(i + 1) % 48], a[(i + 1) % 48]))
        dari_bm("caping", bm, CAPING, T((0, -0.005, 0.235)) @ R(-7, "X"), induk=k)

    def atur(s, lok=(0, 0, 0), arah=0.0, miring=0.0, samping=0.0, jongkok=0.0, kepala=(0, 0, 0), kiri=None, kanan=None,
             kaki_kiri=None, kaki_kanan=None, mulut="datar", alis=0.0, kedip=0.0, siku=(0.55, 0.35, -0.6)):
        """arah: hadap (derajat); miring: condong ke depan; kepala: (angguk, tengok, teleng) derajat.
        kiri/kanan: tujuan tangan (dunia); kaki_*: geser telapak dari posisi biasa (lokal). alis: -1 marah, 1 kaget."""
        P = T(lok) @ R(arah, "Z")
        B = P @ T((0, 0, 0.84 - jongkok)) @ R(miring, "X") @ R(samping, "Y") @ T((0, 0, -0.84))
        s.badan.matrix_world = B
        s.kepala.matrix_basis = T((0, -0.01, 1.42)) @ R(kepala[1], "Z") @ R(kepala[0], "X") @ R(kepala[2], "Y")
        for x, tuju in ((1, kiri), (-1, kanan)):
            bahu = B @ V((0.2 * x, 0, 1.25))
            tuju = V(tuju) if tuju is not None else B @ V((0.30 * x, -0.05, 0.76))
            e, h = ik(bahu, tuju, s.LENGAN, s.LENGAN, B.to_3x3() @ V((siku[0] * x, siku[1], siku[2])))
            a, a2, b, c = s.lengan[x]
            a.matrix_world = a2.matrix_world = ke_arah(bahu, e)
            b.matrix_world = ke_arah(e, h)
            c.matrix_world = T(h) @ b.matrix_world.to_3x3().normalized().to_4x4()
        for x, geser in ((1, kaki_kiri), (-1, kaki_kanan)):
            pangkal = B @ V((0.095 * x, 0, 0.80))
            g = V(geser or (0, 0, 0))
            tuju = P @ (V((0.115 * x, 0, 0.082)) + g)
            l, m = ik(pangkal, tuju, s.KAKI, s.KAKI, P.to_3x3() @ V((0.1 * x, -1, 0)))
            a, b, c = s.tungkai[x]
            a.matrix_world, b.matrix_world = ke_arah(pangkal, l), ke_arah(l, m)
            c.matrix_world = T(m) @ R(arah + 13 * x, "Z")  # ujung kaki sedikit membuka
        for n, o in s.mulut.items():
            o.hide_render = n != mulut
        for o in s.mata:
            o.scale = (1, 0.6, 1.35 * max(0.14, 1 - kedip))
        for o in s.kilau:  # titik cahaya ikut hilang saat mata tertutup
            o.scale = V((1, 0.6, 1)) * max(0.001, 1 - kedip)
        for x, o in zip((-1, 1), s.alis):
            # alis > 0 terangkat (kaget), alis < 0 menukik ke hidung (kesal)
            o.matrix_basis = T((0.052 * x, -0.150, 0.216 + 0.016 * alis)) @ R(x * (20 * min(0, alis) + 9 * max(0, alis)), "Y") @ ke_arah((-0.024, 0, 0), (0.024, 0, 0))
        s.P, s.B = P, B

    def titik(s, p):
        """Titik lokal badan ke dunia."""
        return s.B @ V(p)


# ================================================================ pancing
class Pancing:
    """jenis 'bambu' (tali diikat di ujung) atau 'panjang' (dengan ril)."""

    def __init__(s, jenis="bambu", panjang=2.0, tebal=0.0165):
        s.jenis, s.panjang, s.N = jenis, panjang, 28
        bambu = jenis == "bambu"
        m = bahan("bambu", "#C9B458", 0.45, "#9FA04A", 5, 0.1) if bambu else bahan("karbon", "#1E2530", 0.25, Coat_Weight=0.8)
        s.batang = tali([(0, 0, i * 0.01) for i in range(s.N)], tebal, m, 0.26)
        s.ruas = []
        for i in (range(2, s.N - 1, 3) if bambu else range(7, s.N, 4)):
            r = tebal * (1 - 0.74 * i / s.N)
            if bambu:
                o = kapsul((0, 0, -0.006), (0, 0, 0.006), r * 1.25, r * 1.25, bahan("ruas", "#8B7A35", 0.6), seg=14)
            else:
                o = kosong("cincin")
                tabung((0, 0, -0.012), (0, 0, 0.012), r * 1.35, bahan("lilit", "#D8A326", 0.3, Metallic=0.6), o, 14)
                cincin((0, 0.03 - 0.012 * i / s.N, 0), 0.02 * (1.35 - i / s.N), 0.0022, bahan("logam", "#C9CED4", 0.2, Metallic=1.0), o, (0, 0.0, 1), 18)
            s.ruas.append((i, o))
        s.ril = Ril() if not bambu else None
        if not bambu:
            GABUS = bahan("gagang", "#B98A56", 0.85, "#A37544", 60, 0.2)
            s.gagang = [kapsul((0, 0, 0), (0, 0, 0.26), 0.0215, 0.02, GABUS, seg=18), kapsul((0, 0, 0), (0, 0, 0.10), 0.0205, 0.0185, GABUS, seg=18)]

    def atur(s, pangkal, arah, lentur=(0, 0, -0.35), putar=0.0, bawah=(0, 0, -1)):
        """Lentur bertambah ke ujung. Mengembalikan letak ujung pancing."""
        a, d, l = V(pangkal), V(arah).normalized(), V(lentur)
        p = [a + d * (s.panjang * u) + l * u ** 2.6 for u in (i / (s.N - 1) for i in range(s.N))]
        atur_tali(s.batang, p)
        for i, o in s.ruas:
            g = (p[min(i + 1, s.N - 1)] - p[i - 1]).normalized()
            x = V(bawah) - g * V(bawah).dot(g)
            x = x.normalized() if x.length > 1e-5 else V((1, 0, 0))
            o.matrix_world = Matrix.Translation(p[i]) @ Matrix((g.cross(x).cross(g).cross(g), x, g)).transposed().to_4x4() if s.jenis != "bambu" else ke_arah(p[i], p[i] + g)
        if s.ril:
            x = (V(bawah) - d * V(bawah).dot(d)).normalized()
            M = Matrix((d.cross(x) * -1, x, d)).transposed().to_4x4()
            s.ril.atur(T(a + d * 0.42) @ M, putar)
            s.gagang[0].matrix_world = ke_arah(a, a + d)
            s.gagang[1].matrix_world = ke_arah(a + d * 0.56, a + d)
        s.ujung = p[-1]
        return p[-1]


class Ril:
    """Penggulung senar. Sumbu Z sejajar batang, +Y menjauhi batang."""

    def __init__(s, skala=1.0):
        HITAM = bahan("ril", "#23272E", 0.35, Coat_Weight=0.6)
        EMAS = bahan("ril2", "#D8A326", 0.25, Metallic=0.9)
        LOGAM = bahan("logam", "#C9CED4", 0.2, Metallic=1.0)
        SENAR = bahan("gulungan", "#E9F2F4", 0.45, benjol=0.5, skala=2.0, regang=(1, 1, 60))
        s.o = kosong("ril")
        s.skala = skala
        kapsul((0, 0.018, -0.05), (0, 0.018, 0.05), 0.008, 0.008, HITAM, 1, s.o, 12)
        kapsul((0, 0.018, 0.0), (0, 0.085, -0.004), 0.0085, 0.012, HITAM, 1, s.o, 14)
        bola((0, 0.095, -0.018), 0.031, HITAM, (0.8, 1.0, 1.15), s.o)
        s.rotor = kosong("rotor", s.o, (0, 0.095, 0.0))
        tabung((0, 0, 0.004), (0, 0, 0.03), 0.029, HITAM, s.rotor, 28)
        for x in (-1, 1):
            kapsul((0.031 * x, 0, 0.014), (0.036 * x, 0, 0.066), 0.0065, 0.0055, HITAM, 1, s.rotor, 12)
        tali([(0.036 * math.cos(a), 0.034 * math.sin(a), 0.068 + 0.006 * math.sin(a)) for a in (PI * i / 16 for i in range(17))], 0.0016, LOGAM, induk=s.rotor)
        tabung((0, 0.095, 0.03), (0, 0.095, 0.037), 0.0275, EMAS, s.o, 32)
        tabung((0, 0.095, 0.037), (0, 0.095, 0.064), 0.0225, SENAR, s.o, 32, 0.05)
        tabung((0, 0.095, 0.064), (0, 0.095, 0.071), 0.0275, EMAS, s.o, 32)
        tabung((0, 0.095, 0.071), (0, 0.095, 0.082), 0.013, HITAM, s.o, 20)
        s.engkol = kosong("engkol", s.o, (0, 0.095, -0.02))
        tabung((0, 0, 0), (0.05, 0, 0), 0.0055, LOGAM, s.engkol, 14)
        kapsul((0.05, 0, 0), (0.056, 0.06, 0), 0.0055, 0.005, HITAM, 1, s.engkol, 12)
        s.knop = kapsul((0.056, 0.06, 0), (0.09, 0.06, 0), 0.0115, 0.013, EMAS, 1, s.engkol, 16)

    def atur(s, M, putar=0.0):
        s.o.matrix_world = M @ Matrix.Scale(s.skala, 4)
        s.engkol.rotation_euler = (putar, 0, 0)
        s.rotor.rotation_euler = (0, 0, putar * 4.6)


class Senar:
    def __init__(s, r=0.0025, m=None, n=22):
        s.n = n
        s.o = tali([(0, 0, i * 0.01) for i in range(n)], r, m or bahan("senar", "#F4F7FA", 0.3))

    def atur(s, a, b, kendur=0.0, sisi=(0, 0, -1)):
        a, b, k = V(a), V(b), V(sisi)
        atur_tali(s.o, [a.lerp(b, u) + k * (kendur * 4 * u * (1 - u)) for u in (i / (s.n - 1) for i in range(s.n))])


def tali_kasar():
    return bahan("tali", "#D9C39A", 0.85, "#B79B6C", 30, 0.6, (1, 1, 3))


def kail(ukuran=1.0, induk=None):
    """Mata kail; lubang ikatannya di (0,0,0), lengkungnya ke bawah."""
    LOGAM = bahan("kail", "#AEB6BE", 0.18, Metallic=1.0)
    g = kosong("kail", induk)
    cincin((0, 0, 0), 0.008, 0.0025, LOGAM, g, (0, 1, 0), 16)
    p = [(0, 0, -0.008), (0, 0, -0.05), (0, 0, -0.085)]
    p += [(0.024 - 0.024 * math.cos(a), 0, -0.085 - 0.026 * math.sin(a)) for a in (PI * i / 14 for i in range(1, 15))]
    p += [(0.048, 0, -0.07), (0.0475, 0, -0.055)]
    tali(p, 0.0032, LOGAM, induk=g)
    tabung((0.0475, 0, -0.057), (0.0465, 0, -0.036), 0.0032, LOGAM, g, 12, 0, 0.0002)
    tabung((0.0475, 0, -0.054), (0.036, 0, -0.063), 0.0024, LOGAM, g, 10, 0, 0.0002)
    g.scale = (ukuran,) * 3
    return g


def pemberat(ukuran=1.0, induk=None):
    TIMAH = bahan("timah", "#5E666E", 0.42, "#727B84", 18, 0.25, Metallic=0.85)
    g = kosong("pemberat", induk)
    kapsul((0, 0, -0.018), (0, 0, -0.05), 0.007, 0.017, TIMAH, 1, g, 24)
    cincin((0, 0, -0.006), 0.007, 0.002, bahan("logam", "#C9CED4", 0.2, Metallic=1.0), g, (0, 1, 0), 14)
    g.scale = (ukuran,) * 3
    return g


# ================================================================ ikan
SPESIES = {
    # atas/bawah: garis punggung dan perut; lebar: setengah tebal badan. Semua dalam satuan panjang ikan.
    "nila": dict(atas=[(0, .026), (.05, .078), (.15, .155), (.28, .225), (.42, .245), (.58, .21), (.75, .13), (.9, .072), (1, .062)],
                 bawah=[(0, -.03), (.05, -.058), (.15, -.105), (.3, -.155), (.45, -.165), (.6, -.14), (.75, -.095), (.9, -.06), (1, -.056)],
                 lebar=[(0, .026), (.05, .046), (.15, .068), (.3, .083), (.5, .075), (.75, .042), (1, .014)],
                 punggung="#4F5F58", sisi="#93A79A", perut="#E9E8D8", sirip="#75877C", ekor=("kipas", .20, 38), mata=(.115, .045, .021, "#E9D9A0"), belang=7),
    "gabus": dict(atas=[(0, .018), (.04, .034), (.12, .05), (.25, .066), (.45, .072), (.7, .064), (.9, .045), (1, .038)],
                  bawah=[(0, -.026), (.04, -.041), (.12, -.055), (.25, -.07), (.45, -.074), (.7, -.06), (.9, -.04), (1, -.034)],
                  lebar=[(0, .038), (.04, .057), (.1, .068), (.22, .07), (.45, .06), (.7, .046), (1, .013)],
                  punggung="#241F17", sisi="#5A4B33", perut="#DCD3B8", sirip="#3B3226", ekor=("bulat", .15, 62), mata=(.075, .024, .0125, "#D9A441"), belang=-9),
    "kakap": dict(atas=[(0, .013), (.06, .036), (.14, .062), (.22, .1), (.34, .148), (.48, .155), (.66, .122), (.86, .064), (1, .052)],
                  bawah=[(0, -.03), (.06, -.056), (.16, -.085), (.32, -.118), (.48, -.122), (.66, -.094), (.86, -.052), (1, -.047)],
                  lebar=[(0, .024), (.06, .04), (.18, .058), (.36, .068), (.6, .052), (.85, .026), (1, .012)],
                  punggung="#5F746C", sisi="#C4CFCB", perut="#F3F3EE", sirip="#6E7A76", ekor=("bulat", .17, 58), mata=(.105, .032, .0165, "#E8B94A"), belang=0),
    "kerapu": dict(atas=[(0, .024), (.06, .065), (.16, .105), (.3, .15), (.46, .158), (.64, .13), (.84, .076), (1, .058)],
                   bawah=[(0, -.046), (.06, -.078), (.16, -.105), (.3, -.13), (.46, -.13), (.64, -.105), (.84, -.062), (1, -.052)],
                   lebar=[(0, .036), (.06, .058), (.16, .076), (.32, .085), (.55, .07), (.8, .038), (1, .014)],
                   punggung="#A8351F", sisi="#D1502F", perut="#EFA07A", sirip="#B8402A", ekor=("bulat", .17, 60), mata=(.115, .05, .019, "#F2D27A"), belang=0, bintik="#7FC4EA"),
    "tuna": dict(atas=[(0, .012), (.06, .046), (.16, .092), (.3, .13), (.44, .132), (.6, .1), (.78, .05), (.92, .018), (1, .012)],
                 bawah=[(0, -.016), (.06, -.046), (.16, -.09), (.3, -.126), (.44, -.128), (.6, -.096), (.78, -.047), (.92, -.018), (1, -.012)],
                 lebar=[(0, .015), (.06, .039), (.16, .074), (.32, .098), (.5, .09), (.7, .056), (.9, .02), (1, .012)],
                 punggung="#10203C", sisi="#93A7B8", perut="#F1F3F4", sirip="#F2C11C", ekor=("sabit", .2, 0), mata=(.085, .008, .0165, "#D7DDE2"), belang=0),
    "teri": dict(atas=[(0, .003), (.08, .04), (.3, .075), (.6, .06), (.9, .03), (1, .026)], bawah=[(0, -.005), (.08, -.045), (.3, -.085), (.6, -.065), (.9, -.03), (1, -.026)],
                 lebar=[(0, .01), (.1, .03), (.35, .042), (.7, .026), (1, .008)],
                 punggung="#3F6B86", sisi="#C8D8E2", perut="#F5F8FA", sirip="#9FB6C4", ekor=("garpu", .16, 0), mata=(.1, .012, .02, "#F2F2F2"), belang=0),
}


class Ikan:
    """Kepala menghadap +X, panjang badan L. renang(t) menekuk badannya."""

    def __init__(s, jenis, L=1.0, rinci=1.0, fase=0.0):
        d = SPESIES[jenis]
        s.jenis, s.L, s.fase = jenis, L, fase
        if d.get("bintik"):
            rinci *= 2.6
        nb, nk = int(46 * rinci), int(26 * rinci)
        u = np.linspace(0, 1, nb)
        ss = u ** 1.55
        at, bw, lb = (lengkung(d[k], ss) for k in ("atas", "bawah", "lebar"))
        th = np.linspace(0, 2 * PI, nk, endpoint=False)
        c, h = (at + bw) / 2, (at - bw) / 2
        st, ct = np.sin(th), np.cos(th)
        Y = lb[:, None] * np.sign(ct) * np.abs(ct) ** 0.92
        Z = c[:, None] + h[:, None] * np.sign(st) * np.abs(st) ** 0.94
        P = np.stack([np.repeat((0.5 - ss)[:, None], nk, 1), Y, Z], -1)
        r = Rakit()
        W = s._warna(d, ss, st)
        r.kisi(P, W, 0, True)
        # moncong ditutup membulat
        q = np.linspace(0, 1, 6)[:, None]
        tp = np.stack([0.5 + 0.016 * np.sin(q * PI / 2).repeat(nk, 1), P[0, :, 1] * np.cos(q * PI / 2), c[0] + (P[0, :, 2] - c[0]) * np.cos(q * PI / 2)], -1)
        r.kisi(tp, np.repeat(W[:1], 6, 0), 0, True)
        s._sirip(r, d, ss, at, bw, lb, jenis)
        sm, zm, rm, wm = d["mata"]
        rm *= 1.22
        ym = float(lengkung(d["lebar"], [sm])[0])
        for y in (-1, 1):
            r.bulat((0.5 - sm, y * ym * 0.84, zm), rm, hx(wm), 1, (1, 0.55, 1), 10)
            r.bulat((0.5 - sm + rm * 0.05, y * (ym * 0.84 + rm * 0.22), zm), rm * 0.62, hx("#0B0B0C"), 1, (1, 0.6, 1), 8)
            # garis mulut
            lm = {"gabus": .1, "kerapu": .1, "kakap": .095, "tuna": .065}.get(jenis, .05)
            q = np.linspace(0, lm, 7)
            zq = lengkung(d["bawah"], q) * 0.35 + lengkung(d["atas"], q) * 0.05 - 0.003
            r.pipa(np.stack([0.5 - q + 0.002, y * (lengkung(d["lebar"], q) * 0.93 + 0.001), zq], -1), 0.0026, hx("#2A1512"), 1, 6)
        r.v = [v * L for v in r.v]
        SISIK = {"tuna": 0.0, "gabus": 0.25, "kerapu": 0.12}.get(jenis, 0.3)
        BADAN = bahan("ikan-" + jenis, kasar=0.26 if jenis != "gabus" else 0.36, titik=True, sisik=SISIK, skala=42 / L, Coat_Weight=0.5)
        SIRIP = bahan("sirip-" + jenis, kasar=0.45, titik=True)
        MATA = bahan("mata-ikan", kasar=0.08, titik=True, Coat_Weight=1.0)
        s.o, s.v0 = r.jadi("ikan-" + jenis, [BADAN, MATA, SIRIP])
        s.s = np.clip(0.5 - s.v0[:, 0] / L, 0, 1.3)

    def _warna(s, d, ss, st):
        A, B, C = (np.array(hx(d[k])) for k in ("punggung", "sisi", "perut"))
        v = st[None, :, None]
        w = np.where(v > 0, B + (A - B) * np.clip(v * 1.25 - 0.1, 0, 1) ** 1.1, B + (C - B) * np.clip(-v * 1.5, 0, 1))
        w = np.repeat(w, len(ss), 0) if w.shape[0] == 1 else w
        S = ss[:, None, None]
        if d["belang"] > 0:  # garis tegak samar
            w = w * (1 - 0.34 * np.clip(np.cos(S * 2 * PI * d["belang"]), 0, 1) * np.clip(v + 0.55, 0, 1))
        elif d["belang"] < 0:  # belang miring khas gabus
            w = w * (1 - 0.55 * np.clip(np.sin((S * -d["belang"] + np.abs(v) * 0.9) * 2 * PI) * 1.6 - 0.2, 0, 1) * np.clip(v + 0.7, 0, 1))
        if s.jenis == "tuna":
            w = np.where((v > 0.12) & (v < 0.3), w * 0.45 + np.array(hx("#D9B53A")) * 0.55, w)
        if d.get("bintik"):
            g = np.random.default_rng(3)
            for _ in range(230):
                a, b = g.uniform(0.02, 1) ** 0.8, g.uniform(-0.6, 1)
                j = ((S - a) / 0.0068) ** 2 + ((v - b) / 0.06) ** 2
                w = np.where(j < 1, np.array(hx(d["bintik"])), w)
        ins = np.exp(-((S - 0.225 - 0.02 * v ** 2) / 0.0075) ** 2) * (np.abs(v) < 0.86)
        return w * (1 - 0.42 * ins)

    def _sirip(s, r, d, ss, at, bw, lb, jenis):
        f = np.array(hx(d["sirip"]))
        Lk = lambda k, x: lengkung(d[k], np.atleast_1d(x))

        def lembar(a, b, w=f, baris=5, y=0.0):
            a, b = np.asarray(a, float), np.asarray(b, float)
            k = np.linspace(0, 1, baris)[:, None, None]
            P = a[None] * (1 - k) + b[None] * k
            P[..., 1] += y
            selang = 1 - 0.24 * (np.arange(len(a)) % 2)
            r.kisi(P, (np.asarray(w)[None, None] * selang[None, :, None] * (0.75 + 0.35 * k)).clip(0, 1), 2)

        def punggung(a, b, tinggi, rebah=0.05, atas=True, w=f, n=26):
            x = np.linspace(a, b, n)
            z = Lk("atas" if atas else "bawah", x)
            t = np.array([tinggi(q) for q in np.linspace(0, 1, n)]) * (1 if atas else -1)
            lembar(np.stack([0.5 - x, 0 * x, z * 0.94], -1), np.stack([0.5 - x - rebah - np.abs(t) * 0.35, 0 * x, z + t], -1), w)

        lonjong = lambda p, m=0.0: (lambda q: p * (m + (1 - m) * math.sin(PI * min(1, q * 0.9 + 0.08)) ** 0.7))
        if jenis == "nila":
            punggung(.2, .86, lambda q: .075 + .05 * q ** 2.2 - .09 * max(0, q - .88) * 6)
            punggung(.62, .87, lonjong(.1), atas=False)
        elif jenis == "gabus":
            punggung(.27, .95, lonjong(.062, .5), .03)
            punggung(.45, .94, lonjong(.05, .5), .03, False)
        elif jenis == "kakap":
            punggung(.3, .52, lambda q: .115 * math.sin(PI * min(1, .28 + q * .72)) ** .8)
            punggung(.55, .8, lonjong(.082))
            punggung(.64, .8, lonjong(.085), atas=False)
        elif jenis == "kerapu":
            punggung(.24, .84, lambda q: .07 + .045 * q ** 2 - .1 * max(0, q - .88) * 6)
            punggung(.62, .82, lonjong(.09), atas=False)
        elif jenis == "tuna":
            punggung(.3, .47, lambda q: .075 * (1 - q) ** .8 + .006, .03, w=np.array(hx("#26364F")))
            sabit = lambda q: .17 * (1 - q) ** 2.4 + .004
            punggung(.53, .62, sabit, .1)
            punggung(.57, .66, sabit, .1, False)
            for a in np.linspace(.68, .95, 8):
                for atas in (True, False):
                    punggung(a, a + .018, lambda q: .017 * (1 - q) + .002, .012, atas, n=4)
        else:
            punggung(.45, .6, lonjong(.05))
            punggung(.62, .78, lonjong(.04), atas=False)
        # ekor
        bentuk, pj, sd = d["ekor"]
        n = 27
        k = np.linspace(-1, 1, n)
        z0 = np.where(k > 0, at[-1], -bw[-1]) * k * 0.95
        a = np.stack([np.full(n, -0.488), 0 * k, z0], -1)
        if bentuk in ("kipas", "bulat"):
            g = np.radians(sd) * k * (0.62 if bentuk == "bulat" else 0.9)
            jj = pj * (1 - (0.0 if bentuk == "bulat" else -0.1) * k ** 2)
            b = np.stack([-0.488 - jj * np.cos(g), 0 * k, z0 + jj * np.sin(g) * 1.15], -1)
        else:
            dalam, tinggi = (.052, .2) if bentuk == "sabit" else (.07, .12)
            b = np.stack([-0.488 - dalam - (pj - dalam) * np.abs(k) ** (1.5 if bentuk == "sabit" else 1.0), 0 * k, np.sign(k) * np.abs(k) ** 0.9 * tinggi], -1)
        lembar(a, b, np.array(hx("#2B3648")) if jenis == "tuna" else f, 7)
        # sirip dada dan perut
        for y in (-1, 1):
            x0 = {"tuna": .28, "gabus": .25}.get(jenis, .27)
            w0 = float(Lk("lebar", x0)[0]) * 0.93
            m = 11
            g = np.linspace(-0.5, 0.55, m)
            pj2 = {"tuna": .2, "gabus": .1, "nila": .19}.get(jenis, .13)
            a = np.stack([np.full(m, 0.5 - x0), np.full(m, y * w0), -.02 + g * .035], -1)
            lebar2 = 0.16 if jenis == "tuna" else 0.8
            b = np.stack([0.5 - x0 - pj2 * np.cos(g * lebar2) * 0.92, y * (w0 + pj2 * 0.34 * np.ones(m)), -.035 - pj2 * 0.22 + pj2 * np.sin(g * lebar2)], -1)
            lembar(a, b, np.array(hx("#26364F")) if jenis == "tuna" else f, 4)
            x1 = .33
            zb = float(Lk("bawah", x1)[0]) * 0.9
            a = np.stack([0.5 - x1 - np.linspace(0, .035, 7), np.full(7, y * .018), np.full(7, zb)], -1)
            b = a + np.stack([-np.linspace(.05, .075, 7), np.full(7, y * .03), -np.linspace(.09, .035, 7)], -1)
            lembar(a, b, f, 3)

    def renang(s, t, kuat=1.0, frek=1.4, belok=0.0, gelepar=0.0):
        """kuat: lebar ayunan ekor; belok: tekukan tetap; gelepar: ayunan seluruh badan (saat terangkat)."""
        A = kuat * (0.012 + 0.085 * s.s ** 2)
        f = 2 * PI * (s.s * 0.95 - frek * t) + s.fase
        y = A * np.sin(f) + belok * s.s ** 2 + gelepar * (s.s - 0.35) ** 2 * np.sin(2 * PI * 3.1 * t + s.fase) * 1.6
        P = s.v0.copy()
        P[:, 1] += y * s.L
        geser_titik(s.o, P)

    def taruh(s, p, arah=(1, 0, 0), skala=1.0, guling=0.0, atas=(0, 0, 1)):
        x = V(arah).normalized()
        y = V(atas).cross(x)
        y = y.normalized() if y.length > 1e-5 else V((0, 1, 0))
        s.o.matrix_world = T(p) @ Matrix((x, y, x.cross(y))).transposed().to_4x4() @ R(guling, "X") @ Matrix.Scale(skala, 4)


# ================================================================ umpan dan benda
class Cacing:
    def __init__(s, r=0.0065, induk=None):
        s.o = tali([(0, 0, -i * 0.004) for i in range(30)], r, bahan("cacing", "#B5605A", 0.35, "#8E4340", 3, 0.5, (1, 1, 90), Coat_Weight=0.5), induk=induk)
        for i, p in enumerate(s.o.data.splines[0].points):
            p.radius = 0.35 + 0.65 * math.sin(PI * min(1, 0.12 + i / 29 * 0.86)) ** 0.5

    def atur(s, t, kail_ukuran=1.0, hidup=1.0):
        """Menempel di lengkung kail, ujungnya menggeliat."""
        k, p = kail_ukuran, []
        for i in range(30):
            u = i / 29
            if u < 0.62:
                a = PI * (0.02 + u / 0.62 * 0.9)
                q = V((0.024 - 0.024 * math.cos(a), 0.0045 * math.sin(u * 34), -0.085 - 0.026 * math.sin(a))) * k
            else:
                w = (u - 0.62) / 0.38
                q = V((0.0475 + 0.012 * math.sin(w * 5 + t * 6) * w * hidup, 0.016 * math.sin(w * 4 - t * 5) * w * hidup, -0.078 - 0.055 * w)) * k
            p.append(q)
        atur_tali(s.o, p)


class Jangkrik:
    """Menghadap +X, panjang badan sekitar 1 satuan sebelum skala."""

    def __init__(s, ukuran=0.12, induk=None):
        s.g = kosong("jangkrik", induk)
        s.g.scale = (ukuran,) * 3
        c1, c2, c3 = hx("#6A3F1D"), hx("#8A5A2B"), hx("#3B2210")
        M = bahan("jangkrik", kasar=0.3, titik=True, Coat_Weight=0.6)
        r = Rakit()
        r.bulat((-0.18, 0, 0), 0.17, c1, 0, (1.75, 0.92, 0.95))
        for i in range(5):
            r.bulat((-0.36 + i * 0.075, 0, 0.004), 0.155 - abs(i - 2) * 0.008, c2 if i % 2 else c1, 0, (0.28, 1.0, 1.02))
        r.bulat((0.16, 0, 0.01), 0.155, c3, 0, (0.85, 1.0, 0.95))
        r.bulat((0.34, 0, 0.0), 0.135, c1, 0, (0.95, 1.05, 1.1))
        for y in (-1, 1):
            r.bulat((0.40, y * 0.1, 0.05), 0.045, hx("#0C0806"), 0, (1, 0.8, 1.1), 8)
            r.pipa([(0.44, y * 0.04, 0.08), (0.62, y * 0.12, 0.26), (0.7, y * 0.24, 0.42), (0.62, y * 0.38, 0.56)], 0.011, c3, 0, 6, 0.004)
            r.kisi(np.array([[(0.12 - 0.62 * a, y * (0.02 + 0.13 * b), 0.155 + 0.03 * math.sin(b * 3) - 0.05 * a) for b in (0, .35, .7, 1)] for a in np.linspace(0, 1, 6)]), hx("#A87436"))
            for x0, x1 in ((0.2, 0.36), (0.08, 0.02)):
                r.pipa([(x0, y * 0.12, -0.06), ((x0 + x1) / 2, y * 0.3, 0.03), (x1, y * 0.36, -0.22), (x1 + 0.05, y * 0.4, -0.25)], 0.02, c2, 0, 6, 0.01)
        s.o, _ = r.jadi("jangkrik", [M], s.g)
        s.kaki = []
        for y in (-1, 1):  # kaki belakang menendang
            k = Rakit()
            k.pipa([(0, 0, 0), (-0.2, y * 0.1, 0.2), (-0.36, y * 0.14, 0.3)], 0.055, c2, 0, 8, 0.028)
            k.pipa([(-0.36, y * 0.14, 0.3), (-0.5, y * 0.16, 0.02), (-0.58, y * 0.17, -0.2), (-0.68, y * 0.17, -0.22)], 0.022, c3, 0, 6, 0.01)
            o, _ = k.jadi("kaki", [M], s.g)
            o.location = (-0.02, y * 0.13, -0.02)
            s.kaki.append(o)

    def atur(s, t, kuat=1.0):
        for i, o in enumerate(s.kaki):
            o.rotation_euler = (0, 0.32 * kuat * math.sin(t * 15 + i * 2.4), 0.1 * kuat * math.sin(t * 13 + i))
        s.o.rotation_euler = (0.12 * kuat * math.sin(t * 11), 0.08 * kuat * math.sin(t * 14), 0)


class Udang:
    def __init__(s, ukuran=0.12, induk=None):
        s.g = kosong("udang", induk)
        s.g.scale = (ukuran,) * 3
        r = Rakit()
        n = 60
        u = np.linspace(0, 1, n)
        a = np.radians(118 - 225 * u)  # melengkung ke bawah
        jr = 0.36 + 0.05 * u
        pusat = np.stack([jr * np.cos(a), 0 * a, jr * np.sin(a)], -1)
        teb = lengkung([(0, .015), (.06, .07), (.2, .115), (.35, .118), (.6, .09), (.85, .055), (1, .035)], u)
        ruas = 1 + 0.07 * np.abs(np.sin(np.clip((u - .33) / .62, 0, 1) * PI * 6)) * (u > .33)
        nm = np.stack([np.cos(a), 0 * a, np.sin(a)], -1)
        th = np.linspace(0, 2 * PI, 18, endpoint=False)
        P = pusat[:, None] + (teb * ruas)[:, None, None] * (nm[:, None] * np.cos(th)[None, :, None] * 1.05 + np.array([0, 1, 0.0])[None, None] * np.sin(th)[None, :, None] * 0.82)
        c1, c2 = np.array(hx("#F0A585")), np.array(hx("#D9694A"))
        w = c1 + (c2 - c1) * (0.5 + 0.5 * np.sin(u * PI * 13))[:, None] * (u > .33)[:, None]
        r.kisi(P, np.repeat(w[:, None], 18, 1), 0, True)
        for y in (-1, 1):
            r.bulat(pusat[4] + np.array([0.0, y * .062, .03]), .024, hx("#120D0C"), 0, n=8)
            r.pipa([pusat[2], pusat[2] + (-.12, y * .06, .22), pusat[2] + (.12, y * .2, .46), pusat[2] + (.5, y * .3, .5)], .007, c2, 0, 5, .003)
            for i in range(5):
                q = pusat[14 + i * 4] - nm[14 + i * 4] * .1
                r.pipa([q + (0, y * .04, 0), q - nm[14 + i * 4] * .1 + (0, y * .1, 0), q - nm[14 + i * 4] * .2 + (0.03, y * .07, 0)], .011, c2, 0, 5, .005)
            for j in (-.5, .5):
                e = pusat[-1]
                r.kisi(np.array([[e + (0, 0, 0), e + (.01, y * .02, 0)], [e + (-.12, y * (.05 + .06 * (j + .5)), -.05 + j * .06), e + (-.1, y * (.1 + .08 * (j + .5)), -.02 + j * .06)], [e + (-.2, y * (.05 + .1 * (j + .5)), -.08 + j * .1), e + (-.18, y * (.12 + .1 * (j + .5)), -.04 + j * .1)]]), c2)
        r.pipa([pusat[1], pusat[0] + (-.05, 0, .05), pusat[0] + (-.18, 0, .1)], .02, c2, 0, 6, .003)
        s.o, _ = r.jadi("udang", [bahan("udang", kasar=0.25, titik=True, Coat_Weight=0.7, Subsurface_Weight=0.1)], s.g)


class Cumi:
    """Badan memanjang di sumbu X; tentakel di arah -X."""

    def __init__(s, ukuran=0.3, induk=None):
        s.g = kosong("cumi", induk)
        s.g.scale = (ukuran,) * 3
        s.u = ukuran
        r = Rakit()
        n, k = 34, 22
        u = np.linspace(0, 1, n)
        jr = lengkung([(0, .004), (.1, .06), (.3, .118), (.6, .14), (.9, .13), (1, .118)], u)
        th = np.linspace(0, 2 * PI, k, endpoint=False)
        P = np.stack([np.repeat((0.62 - 0.72 * u)[:, None], k, 1), jr[:, None] * np.cos(th), jr[:, None] * np.sin(th) * .92], -1)
        g = np.random.default_rng(5)
        w = np.array(hx("#F3DAD3")) * (1 - 0.0 * P[..., :1])
        for _ in range(260):
            a, b = g.uniform(0, 1), g.uniform(0, 2 * PI)
            j = ((u[:, None] - a) / .012) ** 2 + (np.angle(np.exp(1j * (th[None] - b))) / .09) ** 2
            w = np.where(j[..., None] < 1, np.array(hx("#A94A5E")), w)
        r.kisi(P, w, 0, True)
        for y in (-1, 1):
            a = np.linspace(0, 1, 14)
            x = .6 - .36 * a
            r.kisi(np.stack([np.stack([x, y * lengkung([(0, .004), (.1, .06), (.3, .118), (.6, .14), (.9, .13), (1, .118)], a * .5) * .9, 0 * a], -1),
                             np.stack([x - .03, y * (.05 + .17 * np.sin(PI * a) ** .8), .012 * np.sin(a * 9)], -1)]), hx("#EBC4BC"))
            r.bulat((-.17, y * .095, .01), .042, hx("#F7F3EA"), 0, (1, .7, 1), 10)
            r.bulat((-.17, y * .117, .01), .026, hx("#0D0B10"), 0, (1, .6, 1), 8)
        r.bulat((-.16, 0, 0), .1, hx("#EFCFC7"), 0, (1.05, 1, .9))
        s.o, _ = r.jadi("cumi", [bahan("cumi", kasar=.28, titik=True, Coat_Weight=.6, Subsurface_Weight=.15)], s.g)
        TT = bahan("tentakel", "#E9BDB5", .35, "#C98A8E", 14, .2)
        s.lengan = [(i, tali([(0, 0, j * .01) for j in range(14)], .021 if i < 8 else .012, TT, .25 if i < 8 else .8, s.g)) for i in range(10)]

    def atur(s, t, kuncup=0.0):
        for i, o in s.lengan:
            a = 2 * PI * i / 8 if i < 8 else (0.2 if i == 8 else PI + .2)
            pj = .34 if i < 8 else .62
            p = []
            for j in range(14):
                q = j / 13
                buka = (.045 + .11 * q * (1 - kuncup)) if i < 8 else .03 + .05 * q
                gy = .05 * q * math.sin(t * 4 + i * 1.3 - q * 4)
                p.append((-.22 - pj * q, buka * math.cos(a) + gy, buka * math.sin(a) + .05 * q * math.cos(t * 3.4 + i - q * 4)))
            atur_tali(o, p)


def sandal(induk=None, ukuran=1.0):
    """Sandal jepit; jari-jarinya ke +Y, telapak menghadap +Z."""
    g = kosong("sandal", induk)
    g.scale = (ukuran,) * 3
    SOL, BIRU = bahan("sol", "#F5F3EC", 0.6, "#E4E0D2", 20, 0.05), bahan("biru", "#1E73D8", 0.4)
    for warna, z0, z1 in ((BIRU, 0.0, 0.012), (SOL, 0.012, 0.034)):
        bm = bmesh.new()
        tt = []
        for i in range(56):
            a = 2 * PI * i / 56
            y = 0.135 * math.sin(a)
            tt.append(bm.verts.new(((0.05 + 0.011 * y / 0.135) * math.cos(a) + 0.008 * math.cos(y * 12), y, z0)))
        f = bm.faces.new(tt)
        e = bmesh.ops.extrude_face_region(bm, geom=[f])
        bmesh.ops.translate(bm, vec=(0, 0, z1 - z0), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        dari_bm("sol", bm, warna, mulus=False, induk=g)
    for x in (-1, 1):
        p = lambda q: ((0.004, 0.072, 0.034), (0.006, 0.066, 0.058), (0.026 * x + 0.004, 0.03, 0.066), (0.046 * x + 0.004, -0.012, 0.055), (0.056 * x + 0.004, -0.04, 0.03))[q]
        kk = np.linspace(0, 1, 5)
        h = np.linspace(0, 1, 22)
        tali(list(zip(*[lengkung([(kk[i], p(i)[j]) for i in range(5)], h) for j in range(3)])), 0.0085, BIRU, induk=g)
    return g


def botol(induk=None):
    g = kosong("botol", induk)
    BENING = bahan("botol", "#BFE3EE", 0.08, Transmission_Weight=0.85, IOR=1.2)
    r = Rakit()
    z = np.array([0, .004, .05, .1, .15, .175, .2, .215, .235])
    jr = np.array([.02, .033, .034, .032, .034, .03, .014, .0125, .0125])
    zz = np.linspace(0, .235, 40)
    rr = lengkung(list(zip(z, jr)), zz) * (1 - .035 * (np.sin(zz * 260) > .6) * (zz < .15))
    th = np.linspace(0, 2 * PI, 24, endpoint=False)
    r.kisi(np.stack([rr[:, None] * np.cos(th), rr[:, None] * np.sin(th), np.repeat(zz[:, None], 24, 1)], -1), (1, 1, 1), 0, True)
    r.jadi("botol", [BENING], g)
    tabung((0, 0, .228), (0, 0, .25), .0155, bahan("tutup", "#2B7BD6", .4), g, 20)
    tabung((0, 0, .07), (0, 0, .125), .0352, bahan("merek", "#E8443A", .5, "#F7F4EC", 3, 0, (0.2, 0.2, 14)), g, 28, 0)
    return g


def kresek(induk=None):
    """Kantong plastik kusut."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=5, radius=0.12)
    for v in bm.verts:
        p = v.co.copy()
        k = 1 + 0.34 * noise.noise(p * 14) + 0.16 * noise.noise(p * 34 + V((3, 1, 2)))
        atas = halus(0.02, 0.12, p.z)
        v.co = V((p.x * k * (1 - 0.72 * atas), p.y * k * 0.72 * (1 - 0.66 * atas), p.z * k * (1.15 + 0.35 * atas)))
    o = dari_bm("kresek", bm, bahan("kresek", "#E9EEF0", 0.22, "#F9FBFB", 6, 0.35, Transmission_Weight=0.25, Coat_Weight=0.4), T((0, 0, -0.16)), induk=induk)
    for x in (-1, 1):
        tali([(0.012 * x, 0, -0.02), (0.045 * x, 0.004, 0.03), (0.034 * x, 0, 0.075), (0.004 * x, 0, 0.082)], 0.007, bahan("kresek", "#E9EEF0"), induk=o).location = (0, 0, 0.16)
    return o


# ================================================================ percikan dan gelembung
class Percik:
    """Tetes air yang meloncat dari pusat pada detik awal."""

    def __init__(s, pusat, awal, n=70, kuat=2.6, lebar=0.9, r=0.012, permukaan=None, benih=1, arah=(0, 0, 0)):
        g = np.random.default_rng(benih)
        a, m = g.uniform(0, 2 * PI, n), g.uniform(0.15, 1, n) * lebar
        s.v = np.stack([np.cos(a) * m, np.sin(a) * m, g.uniform(0.5, 1, n) * kuat], -1) + np.array(arah)
        s.p0 = np.array(pusat, float) + np.stack([np.cos(a), np.sin(a), 0 * a], -1) * 0.04
        s.r, s.awal, s.z = g.uniform(0.35, 1, n) ** 1.6 * r, awal, pusat[2] if permukaan is None else permukaan
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
        bm.verts.index_update()
        dasar = np.array([v.co[:] for v in bm.verts])
        muka = [[v.index for v in f.verts] for f in bm.faces]
        bm.free()
        s.dasar, k = dasar, Rakit()
        for i in range(n):
            k.tambah(dasar, muka, (0.8, 0.93, 1.0))
        s.o, _ = k.jadi("percik", [bahan("tetes", "#D9F2FF", 0.06, Transmission_Weight=0.55, IOR=1.33)])
        s.perbarui(-1)

    def perbarui(s, t):
        d = t - s.awal
        s.o.hide_render = d < 0 or d > 2.2
        if s.o.hide_render:
            return
        p = s.p0 + s.v * d + np.array([0, 0, -4.9]) * d * d
        r = s.r * (p[:, 2] > s.z - 0.02) * min(1, d * 14)
        geser_titik(s.o, (p[:, None] + s.dasar[None] * r[:, None, None]).reshape(-1, 3))


class Riak:
    """Cincin riak air yang melebar lalu hilang."""

    def __init__(s, p, awal, jauh=0.8, lama=1.4, n=3, warna="#EAF8FF"):
        s.awal, s.jauh, s.lama = awal, jauh, lama
        s.c = []
        for i in range(n):
            m = bahan_nyala(f"riak{i}", warna, 0.9, 0)
            r = Rakit()
            a = np.linspace(0, 2 * PI, 64, endpoint=False)
            r.kisi(np.stack([np.stack([q * np.cos(a), q * np.sin(a), 0 * a], -1) for q in (0.93, 1.0)]), (1, 1, 1), 0, True)
            o, _ = r.jadi("riak", [m])
            o.location = p
            s.c.append((o, m, i * 0.22))

    def perbarui(s, t, ulang=None):
        for o, m, jeda in s.c:
            d = t - s.awal - jeda
            if ulang and d > 0:
                d %= ulang
            u = d / s.lama
            o.hide_render = not 0 < u < 1
            if 0 < u < 1:
                q = 0.05 + s.jauh * u ** 0.7
                o.scale = (q, q, 1)
                atur_alfa(m, 0.75 * (1 - u) ** 1.4)


class Gelembung:
    def __init__(s, kotak_, n=60, r=0.012, laju=0.25, benih=2):
        g = np.random.default_rng(benih)
        s.a, s.b = np.array(kotak_[0], float), np.array(kotak_[1], float)
        s.p = g.uniform(0, 1, (n, 3))
        s.r = g.uniform(0.25, 1, n) ** 2 * r
        s.laju = laju * g.uniform(0.5, 1.4, n)
        s.f = g.uniform(0, 6, n)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1)
        bm.verts.index_update()
        s.dasar = np.array([v.co[:] for v in bm.verts])
        muka = [[v.index for v in f.verts] for f in bm.faces]
        bm.free()
        k = Rakit()
        for _ in range(n):
            k.tambah(s.dasar, muka, (1, 1, 1))
        s.o, _ = k.jadi("gelembung", [bahan("gelembung", "#E6FAFF", 0.05, Transmission_Weight=0.7, IOR=1.1)])

    def perbarui(s, t):
        q = s.p.copy()
        q[:, 2] = (q[:, 2] + t * s.laju / (s.b[2] - s.a[2])) % 1
        p = s.a + (s.b - s.a) * q
        p[:, 0] += 0.02 * np.sin(t * 3 + s.f)
        geser_titik(s.o, (p[:, None] + s.dasar[None] * s.r[:, None, None]).reshape(-1, 3))

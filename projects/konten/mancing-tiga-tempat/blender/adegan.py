"""23 adegan video "Dari Dapat Sandal Sampai Dapat Tuna". Cara pakai ada di dasar.jalankan()."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alam import *

SINI = os.path.dirname(os.path.abspath(__file__))
JADWAL = {a["id"]: a for a in json.load(open(os.path.join(SINI, "..", "jadwal.json")))["adegan"]}
HURUF = os.path.join(SINI, "..", "assets", "fonts", "roboto-bold.ttf")
lama = lambda id_: JADWAL[id_]["frame"] / FPS
KAYU2 = lambda: bahan("kayu", "#9A7049", 0.75, "#6F4C2E", 5, 0.5, (1, 9, 9))


def pegang(o, p, pangkal, condong, lentur=(0, 0, -0.35), jarak=0.42, **k):
    """Tokoh memegang pancing dengan dua tangan; mengembalikan letak ujung pancing."""
    a, d = V(pangkal), V(condong).normalized()
    u = p.atur(a, d, lentur, k.pop("putar", 0.0), k.pop("bawah", (0, 0, -1)))
    o.atur(kanan=a + d * 0.07, kiri=a + d * jarak, **k)
    return u


class Tetes:
    """Tetesan yang jatuh berulang dari satu titik."""

    def __init__(s, n=7, r=0.008, jatuh=1.2):
        s.b = [bola((0, 0, 0), r * random.uniform(0.6, 1.1), bahan("tetes", "#D9F2FF", 0.06, Transmission_Weight=0.55, IOR=1.33), (1, 1, 1.4), seg=10) for _ in range(n)]
        s.f, s.x, s.j = [random.random() for _ in range(n)], [(random.uniform(-.045, .045), random.uniform(-.02, .02)) for _ in range(n)], jatuh

    def perbarui(s, p, t, mulai=0.0):
        for o, f, (x, y) in zip(s.b, s.f, s.x):
            d = ((t * 1.35 + f) % 1) * math.sqrt(2 * s.j / 9.8)
            o.hide_render = t < mulai
            o.location = V(p) + V((x, y, -4.9 * d * d))


# menggantung menghadap kamera di +Y: sumbu Y benda ke atas, sumbu Z ke kamera
GANTUNG = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0))).to_4x4()


# ================================================================ A: sungai
DERMAGA = V((-0.42, 1.42, 0.155))


def _di_dermaga(rumput=240):
    air = sungai(rumput)
    o = Tokoh()
    p = Pancing("bambu", 2.0)
    s = Senar(0.0062, tali_kasar(), 26)
    return air, o, p, s


def a1():
    air, o, p, s = _di_dermaga()
    k, r = Kamera(35, 2.4), Riak((0.12, 3.2, -0.235), 1.12, 0.75, 1.5, 3)
    pc = Percik((0.12, 3.2, -0.25), 1.08, 26, 1.7, 0.5, 0.012)
    ikat = bola((0, 0, 0), 0.012, tali_kasar(), seg=12)

    def pada(t):
        air(t)
        d = kunci(t, (0.05, V((0.1, -0.45, 1.0))), (0.72, V((0.14, 0.95, 0.62))), (1.3, V((0.12, 0.82, 0.62))), (4.4, V((0.12, 0.84, 0.58))))
        l = kunci(t, (0.05, V((0, 0.2, -0.1))), (0.45, V((0, -0.75, 0.1))), (0.95, V((0, 0.2, -0.45))), (1.4, V((0, 0, -0.3))))
        a = DERMAGA + V((0.05, 0.27, 0.93))
        u = pegang(o, p, a, d, l, lok=DERMAGA, arah=184, miring=kunci(t, (0, -8), (0.7, 10), (1.4, 3)), kepala=(kunci(t, (0, -4), (1, 12), (4.2, 8)), kunci(t, (1.6, 0), (2.6, -8), (4, 6)), 0),
                   mulut="senyum" if t < 1.0 or t > 1.7 else "o", alis=kunci(t, (0, 0.2), (1.5, 0.9)), kedip=1 if 2.5 < t < 2.62 else 0)
        jatuh = V((0.12, 3.2, -0.25 + 0.012 * math.sin(t * 3)))
        e = kunci(t, (0.05, u + V((0, -0.9, -0.5))), (0.55, u + V((0, 0.35, 0.55))), (1.1, jatuh)) if t < 1.1 else jatuh
        s.atur(u, e, 0.16 if t > 1 else 0.02)
        ikat.location = u
        r.perbarui(t, 1.9)
        pc.perbarui(t)
        k.lihat(kunci(t, (0, V((1.2, 7.1, 1.55))), (4.4, V((0.9, 6.1, 1.6)))), kunci(t, (0, V((-0.14, 1.6, 0.86))), (4.4, V((-0.12, 1.8, 0.98)))), fokus=(-0.4, 1.7, 1.4))
    return pada, lama("a1")


def _angkat(isi, naik=(0.3, 1.5), puncak=1.42, wajah=None, kamera=None, id_="a2", percik=46):
    """Menarik tali dari air; isi(ujung, t, ayun) menaruh benda di ujung tali."""
    air, o, p, s = _di_dermaga(200)
    k = Kamera(36, 2.0)
    tempat = V((0.36, 3.25, -0.26))
    pc = Percik(tempat, naik[0] + (naik[1] - naik[0]) * 0.42, percik, 2.5, 0.75, 0.015)
    r = Riak(tempat + V((0, 0, 0.02)), naik[0] + (naik[1] - naik[0]) * 0.35, 0.8, 1.2)
    tt = Tetes()

    def pada(t):
        air(t)
        h = halus(*naik, t)
        d = V((0.3, 0.92, 0.42)).lerp(V((0.36, 0.62, 0.86)), h)
        a = DERMAGA + V((0.05, 0.26, 0.9 + 0.08 * h))
        gr = 0.012 * math.sin(t * 46) * (1 - h) * (t < naik[1])
        u = pegang(o, p, a + V((gr, 0, gr)), d, V((0, 0.05, -0.42 + 0.12 * h)), lok=DERMAGA, arah=186, miring=-7 * h, **wajah(t))
        e = V((tempat.x, tempat.y, -0.34)).lerp(V((0.34, 2.98, puncak)), h) + V((0, 0, 0.03 * math.sin((t - naik[1]) * 9) * math.exp(-max(0, t - naik[1]) * 2.5) * (t > naik[1])))
        s.atur(u, e, 0.0)
        ay = 0.32 * math.sin((t - naik[0]) * 6.2) * halus(naik[0] + 0.4, naik[1], t) * math.exp(-max(0, t - naik[1]) * 0.7)
        isi(e, t, ay)
        pc.perbarui(t)
        r.perbarui(t)
        tt.perbarui(e + V((0, 0, -0.32)), t, naik[0] + (naik[1] - naik[0]) * 0.6)
        kamera(k, t, e)
    return pada, lama(id_)


def a2():
    g = []

    def isi(e, t, ay):
        if not g:
            g.append(sandal(ukuran=1.55))
        g[0].matrix_world = T(e) @ Matrix.Rotation(ay, 4, "Y") @ Matrix.Rotation(0.5 * math.sin(t * 2.6) - 0.35, 4, "Z") @ GANTUNG @ Matrix.Scale(1.55, 4) @ T((-0.005, -0.069, -0.05))

    def wajah(t):
        return dict(kepala=(kunci(t, (0, 14), (1.5, 2)), -4, 0), mulut="senyum" if t < 1.45 else "o", alis=0.8 if t < 1.45 else 1.0)

    def kam(k, t, e):
        k.lihat(kunci(t, (0, V((0.5, 5.8, 1.2))), (2.0, V((0.26, 4.95, 1.42)))), kunci(t, (0, V((0.02, 2.0, 0.9))), (1.5, V((0.02, 2.2, 1.3)))), fokus=e if t > 0.9 else (-0.4, 1.8, 1.4))
    return _angkat(isi, (0.12, 1.42), 1.6, wajah, kam, "a2")


def a3():
    g = []

    def isi(e, t, ay):
        if not g:
            g.extend((kresek(), botol(), Senar(0.0045, tali_kasar(), 8)))
        a, b, tl = g
        a.matrix_world = T(e) @ Matrix.Rotation(ay * 0.8, 4, "Y") @ Matrix.Rotation(t * 0.8, 4, "Z") @ Matrix.Scale(1.45, 4) @ T((0, 0, -0.08))
        q = e + V((0.17 + 0.03 * math.sin(t * 5), 0.03, -0.1))
        b.matrix_world = T(q) @ Matrix.Rotation(ay * 1.4 + 0.25, 4, "Y") @ Matrix.Scale(1.25, 4) @ T((0, 0, -0.26))
        tl.atur(e, q, 0.01)

    def wajah(t):
        return dict(kepala=(6, kunci(t, (0.3, 0), (0.8, -14), (1.3, 12)), 5), mulut="sedih", alis=-0.5, kedip=1 if 0.75 < t < 0.88 else 0)

    def kam(k, t, e):
        k.lihat(V((0.1 + 0.1 * t, 5.0 - 0.12 * t, 1.6)), V((0.05, 2.2, 1.28)), fokus=e)
    return _angkat(isi, (-0.55, 0.34), 1.62, wajah, kam, "a3", 34)


# ================================================================ B: kail, pemberat, cacing
def b1():
    air = sungai(120, 40, False)
    k = Kamera(50, 1.1)
    x = V((0, 3.6, 0.93))
    s = Senar(0.0075, tali_kasar(), 24)
    simpul = kosong("simpul")
    bola((0, 0, 0), 0.0165, tali_kasar(), (1, 1, 1.25), simpul, 16)
    serabut = [tali([(0, 0, 0), (0.006 * q, 0.004, -0.025), (0.016 * q, 0, -0.05)], 0.0022, tali_kasar(), 0.4, simpul) for q in (-1.3, -0.4, 0.5, 1.4)]
    kl = kail(3.1)
    c = Cacing(induk=kl)
    pb = pemberat(3.3)
    pc = [Percik(x + V((0, 0, dz)), w, 16, 1.1, 0.5, 0.006, permukaan=-9, benih=i) for i, (w, dz) in enumerate(((4.44, -0.1), (5.08, 0.18), (5.84, -0.25)))]
    MK, MP, MC = 4.44, 5.08, 5.84

    def pada(t):
        air(t)
        ay = 0.055 * math.sin(t * 1.9) + 0.16 * math.sin((t - MK) * 9) * math.exp(-abs(t - MK) * 3) * (t > MK) + 0.1 * math.sin((t - MP) * 9) * math.exp(-abs(t - MP) * 3) * (t > MP)
        e = x + V((ay * 0.55, 0, 0))
        s.atur((0.0, 3.6, 2.6), e, 0.0)
        M = T(e) @ Matrix.Rotation(-ay * 0.9, 4, "Y")
        simpul.matrix_world = M
        for o in serabut:
            o.hide_render = t > MK
        kl.matrix_world = M @ Matrix.Rotation(0.55 + 0.35 * math.sin(t * 0.9), 4, "Z") @ Matrix.Scale(3.1 * muncul(t, MK - 0.05), 4)
        q = muncul(t, MC - 0.05)
        c.o.scale = (q, q, q)
        c.o.location = V((0.024, 0, -0.1)) * (1 - q)
        c.atur(t, 1.0, 1.0)
        pb.matrix_world = T(e + V((ay * -0.12, 0, 0.245))) @ Matrix.Rotation(-ay * 0.6, 4, "Y") @ Matrix.Scale(3.3 * muncul(t, MP - 0.05), 4)
        for z in pc:
            z.perbarui(t)
        mata = kunci(t, (0, V((0.12, 2.2, 1.0))), (3.4, V((-0.08, 2.02, 0.98))), (5.6, V((0.06, 1.7, 0.9))), (7.26, V((0.05, 2.16, 0.84))))
        k.lihat(mata, kunci(t, (0, V((0, 3.6, 1.02))), (4.2, V((0, 3.6, 0.98))), (6.2, V((0.02, 3.6, 0.85)))), fokus=e)
    return pada, lama("b1")


def b2():
    g = []

    def isi(e, t, ay):
        if not g:
            f = Ikan("nila", 0.52)
            g.extend((f, kail(1.5), pemberat(1.5)))
        f, kl, pb = g
        kl.matrix_world = T(e) @ Matrix.Scale(1.5, 4)
        pb.matrix_world = T(e + V((0, 0, 0.13))) @ Matrix.Scale(1.5, 4)
        f.renang(t, 0.7, 2.6, 0.0, 0.5)
        f.o.matrix_world = T(e + V((0.02, 0, -0.13))) @ Matrix.Rotation(ay * 0.7 + 0.12 * math.sin(t * 15), 4, "Y") @ Matrix.Rotation(0.35 * math.sin(t * 5.2), 4, "Z") @ Matrix(((0, 0, -1), (0, 1, 0), (1, 0, 0))).to_4x4() @ T((-0.265, 0, 0))

    def wajah(t):
        return dict(kepala=(kunci(t, (0, 12), (1.1, -2)), 3 * math.sin(t * 7), 0), mulut="senyum" if t < 0.9 else "tawa", alis=1.0, jongkok=0.03 * abs(math.sin(t * 8)) * (t > 1.0))

    def kam(k, t, e):
        k.lihat(kunci(t, (0, V((0.6, 6.2, 1.2))), (3.2, V((0.28, 5.15, 1.42)))), kunci(t, (0, V((0.0, 2.0, 0.9))), (1.3, V((0.02, 2.2, 1.18)))), fokus=e if t > 0.6 else (-0.4, 1.8, 1.4))
    return _angkat(isi, (0.1, 1.15), 1.72, wajah, kam, "b2", 90)


# ================================================================ C: rawa
def _alang(n=15, tinggi=1.5):
    r = Rakit()
    for i in range(n):
        a, h, w = random.uniform(0, 6.28), random.uniform(.6, 1) * tinggi, random.uniform(.011, .02)
        o = np.array([random.gauss(0, .16), random.gauss(0, .16), -.1])
        d, s = np.array([math.cos(a), math.sin(a), 0]), np.array([-math.sin(a), math.cos(a), 0])
        c = np.array(hx(random.choice(("#5C8B3A", "#7FA548", "#96AE55", "#4B7A35"))))
        reb = random.uniform(.1, .5)
        P = [[o + d * reb * h * u * u + [0, 0, h * u * (1 - .12 * u)] - s * w * (1 - u * .93), o + d * reb * h * u * u + [0, 0, h * u * (1 - .12 * u)] + s * w * (1 - u * .93)] for u in np.linspace(0, 1, 8)]
        r.kisi(np.array(P), c)
    for i in range(3):
        o, h = np.array([random.gauss(0, .14), random.gauss(0, .14), -.1]), tinggi * random.uniform(.85, 1.1)
        r.pipa([o, o + [.02, 0, h * .6], o + [.05, .01, h]], .009, hx("#7C9A4C"), 0, 6)
        r.pipa([o + [.05, .01, h * .84], o + [.052, .01, h * .9], o + [.055, .01, h * .97]], .027, hx("#5B3A1E"), 0, 9)
    o, _ = r.jadi("alang", [bahan("alang", kasar=.6, titik=True)])
    o.location = (0, -900, 0)
    return o


def _air_rawa():
    return bahan_air("air-rawa", "#3E5A33", 0.13, 1.1, 0.05)


def _sampan():
    g, n = kosong("sampan"), 40
    x = np.linspace(-1.75, 1.75, n)
    l, a, b = .36 * (1 - np.abs(x / 1.75) ** 3.2) + .015, .2 + .2 * np.abs(x / 1.75) ** 3, -.14 + .24 * np.abs(x / 1.75) ** 4
    r = Rakit()
    for tb, w in ((0, 0), (-.03, 1)):
        th = np.linspace(-1, 1, 17)
        r.kisi(np.stack([np.stack([x, np.sign(q) * np.abs(np.sin(q * PI / 2)) ** .7 * (l + tb), b - tb + (a - b + tb) * np.abs(q) ** 2.2], -1) for q in th]), (1, 1, 1), w)
    r.jadi("sampan", [bahan("sampan", "#6B4A2E", .8, "#4C331F", 4, .5, (1, 7, 7)), bahan("sampan2", "#8A6340", .85, "#6B4A2E", 4, .5, (1, 7, 7))], g)
    kotak((0, 0, .1), (.28, .6, .035), KAYU2(), induk=g)
    return g


def c1():
    langit("#7FB4CF", "#F6E9C8", (0.5, 0.68), 0.95, 5.1)
    matahari(4.6, "#FFE4B5", (55, -8, 52))
    m = _air_rawa()
    permukaan(0, 40, m, (0, 8))
    al = _alang()
    for (x, y), pad in ((((-9, -1.55), (0.5, 13)), 2.6), (((1.75, 9), (1.5, 13)), 2.6), (((-9, 9), (12, 20)), 2.2), (((-6, -1.5), (-2.5, -0.5)), 1.4)):
        o = lahan(lambda a, b: -0.06, x, y, 8, 8, m)
        sebar(o, al, pad, ((0, 0, 0), (0.08, 0.08, 6.28)), (0.7, 1.35), benih=int(abs(x[0] * 7)))
    for _ in range(70):
        x, y = random.uniform(-4.5, 4.5), random.uniform(-1.6, 10)
        if abs(x) > 0.75 or y > 3.4 or y < 0.4:
            teratai((x, y, 0.004), random.uniform(.1, .27), random.uniform(0, 6.28))
    for p in ((-0.95, 0.35, .02), (1.15, 1.2, .02), (-1.5, 2.6, .02), (0.7, 4.2, .02)):
        bunga_teratai(p, .15)
    for x, y, s in ((-6, 19, 1.7), (-2.6, 21, 2.0), (1.4, 20, 1.6), (4.8, 19, 1.9), (8.5, 21, 2.1), (-9.5, 21, 2.1)):
        pohon((x, y, -.2), s, 55)
    o, p, s, g = Tokoh(), Pancing("bambu", 2.0), Senar(0.0042, tali_kasar(), 20), _sampan()
    k, r = Kamera(36, 2.8), Riak((0.62, 0.55, .012), -1, .5, 1.6)

    def pada(t):
        atur_riak(m, t, (.03, .06, .05))
        z = .02 * math.sin(t * 2)
        g.matrix_world = T((-0.1, 2.0, .1 + z)) @ R(24, "Z") @ R(2 * math.sin(t * 1.6), "X")
        a = V((0.02, 1.72, 1.06 + z))
        u = pegang(o, p, a, V((0.34, -0.72, 0.6)), (0, 0, -.38), lok=(-0.1, 2.02, .14 + z), arah=14, miring=3, kepala=(10, kunci(t, (0, -22), (1.2, 16), (2.5, 4)), 0), mulut="senyum", alis=.5, kedip=1 if 1.5 < t < 1.62 else 0)
        s.atur(u, (0.62, 0.55, 0), .03)
        r.perbarui(t + 2, 1.6)
        k.lihat(kunci(t, (0, V((-1.0, -3.9, 1.15))), (2.5, V((0.3, -3.35, 1.3)))), V((0.02, 2.0, 1.02)), fokus=(-0.1, 2.0, 1.4))
    return pada, lama("c1")


def _bawah_rawa(rapat=.07):
    dunia_air("#C4CF7E", "#2A3819", rapat, "#8C9C4E", .85, 5.5, 14)
    lahan(lambda x, y: -1.15 + .16 * noise.noise((x * .7, y * .7, 0)) + .03 * noise.noise((x * 5, y * 5, 1)), (-6, 6), (-3, 9), 80, 80, bahan("lumpur", "#5C4C2B", .95, "#413719", 3, .7))
    gg = []
    for i in range(24):
        x, y = random.uniform(-2.6, 2.6), random.uniform(.9, 6)
        if abs(x) < .35 and y < 2.4:
            continue
        teratai((x, y, 1.02), random.uniform(.16, .34), random.uniform(0, 6))
        gg.append((tali([(x, y, 1.0 - q * .22) for q in range(11)], .011, bahan("tangkai", "#7F9A4A", .6)), x, y, random.uniform(0, 6)))
    lm = [lamun((x, y, -1.15), 9, h, w) for x, y, h, w in ((-1.0, 1.5, 1.1, "#5E8A3C"), (1.05, 1.9, 1.3, "#6F9444"), (-1.7, 3.0, 1.5, "#4F7A38"), (.55, 3.4, 1.2, "#5E8A3C"))]

    def pada(t):
        for f in lm:
            f(t)
        for o, x, y, f in gg:
            atur_tali(o, [(x + .05 * math.sin(t * 1.1 + f + q * .5) * q / 10, y, 1.0 - q * .22) for q in range(11)])
    return pada


def c2():
    """Gabus memburu ikan kecil: menyambar di kata "gabus", lalu sekali lagi ke arah kamera di kata "pemburu"."""
    alam_, k, S1, S2 = _bawah_rawa(), Kamera(38, 2.2), .95, 3.0
    f, b = Ikan("gabus", 1.05, 1.3), Gelembung(((-1, .4, -1.1), (1, 2.5, 1)), 46, .009, .22)
    sn, acak = berkas_sinar(5, 2.4, 4, (1.5, 5), .1), random.Random(4)
    rahang, langit2 = kosong("rahang"), kosong("langit-mulut")  # rahang bawah membuka hanya saat menyambar
    KULIT, RONGGA = bahan("rahang-gabus", "#5A5230", .45), bahan("rongga", "#7A2A22", .55)
    kapsul((0, 0, 0), (.128, 0, 0), .036, .023, KULIT, .5, rahang)
    kapsul((.008, 0, .013), (.116, 0, .011), .029, .018, RONGGA, .4, rahang)
    kapsul((0, 0, 0), (.118, 0, .004), .029, .017, RONGGA, .4, langit2)
    kecil, jalur = [Ikan("nila", .17, .5, i * 1.7) for i in range(9)], []
    for i in range(9):
        p = V((.34 + acak.uniform(-.12, .42), 1.85 + acak.uniform(-.3, .35), -.12 + acak.uniform(-.36, .36)))
        q = p + V((acak.choice((-1, 1)) * acak.uniform(.35, .75), acak.uniform(-.1, .8), acak.uniform(-.35, .5)))
        dekat = {1: ((.24, .5, -.02), (.29, .44, -.07), (.29, .44, -.07)), 2: ((-.02, .66, .2), (.02, .64, .19), (-.4, .55, .5)), 3: ((.46, .7, -.24), (.48, .68, -.23), (.8, .7, -.55))}.get(i)
        if i == 0:
            jalur.append(((0, V((.14, 1.78, -.1))), (S1, V((.33, 1.77, -.13)))))
        elif dekat:
            jalur.append(((0, p), (S1 - .05, p + V((.1, 0, 0))), (1.5, p.lerp(V(dekat[0]), .55)), (2.3, V(dekat[0])), (S2 - .03, V(dekat[1])), (S2 + .3, V(dekat[2]))))
        else:
            jalur.append(((0, p), (S1 - .05, p + V((.1, 0, 0))), (S1 + .4, q), (3.7, q + (q - p) * .3)))
    PERAK = bahan("sisik-lepas", "#E9EEF0", .25)
    sisik = [(bola((0, 0, 0), .007, PERAK, (1, 1, .2), None, 8), V((acak.uniform(-1, 1), acak.uniform(-.7, .3), acak.uniform(-.7, .9)))) for _ in range(20)]

    def badan(t):
        h = kunci(t, (0, V((-1.35, 2.0, -.34))), (.4, V((-.82, 1.92, -.26))), (S1 - .22, V((-.62, 1.88, -.21))), (S1, V((-.2, 1.8, -.15))), (1.7, V((.0, 1.6, -.2))), (S2 - .28, V((-.05, 1.2, -.13))), (S2, V((.04, .9, -.08))), (3.7, V((.08, .84, -.08))))
        a = kunci(t, (0, V((1, -.1, .1))), (S1, V((1, -.06, .06))), (1.7, V((.85, -.55, .02))), (S2 - .28, V((.5, -1, .05))), (S2, V((.55, -1, .02))), (3.7, V((.8, -.9, .02)))).normalized()
        return h, a, h + a * .52

    def pada(t):
        alam_(t)
        b.perbarui(t)
        sn(t)
        h, a, m = badan(t)
        buka = max(halus(s - .17, s - .06, t) * (1 - halus(s + .08, s + .26, t)) for s in (S1, S2))
        a = (a + V((0, 0, .16 * buka))).normalized()
        m = h + a * .49 - V((0, 0, .03))
        f.taruh(h, a)
        f.renang(t + .55 * halus(.6, 1.0, t) + .75 * halus(2.65, 3.1, t), .8 + .7 * halus(S1 - .25, S1, t) * (1 - halus(1.1, 1.6, t)) + .7 * halus(S2 - .3, S2, t), 1.1)
        kecilkan = Matrix.Scale(1 if buka > .02 else .001, 4)
        rahang.matrix_world = f.o.matrix_world @ T((.385, 0, -.02)) @ R(42 * buka, "Y") @ kecilkan
        langit2.matrix_world = f.o.matrix_world @ T((.385, 0, -.028)) @ kecilkan
        for i, g in enumerate(kecil):
            p, d, sk = kunci(t, *jalur[i]), kunci(t + .05, *jalur[i]) - kunci(t - .05, *jalur[i]), 1
            if i < 2:
                q = halus((S1, S2)[i] - .07, (S1, S2)[i] + .04, t)
                p, sk = p.lerp(m, q), max(.001, 1 - q)
            g.taruh(p, d + V((.016, -.003, 0)), sk)
            g.renang(t, 1.3, 2.4)
        s = S2 if t > S2 - .02 else S1
        z, pusat = max(0, t - s), badan(s)[2]
        for n, (o, d) in enumerate(sisik):
            o.matrix_world = T(pusat + d * .3 * (1 - math.exp(-5 * z)) - V((0, 0, .05 * z))) @ R(420 * z + 40 * n, "X") @ Matrix.Scale(max(.001, (t > s) * (1 - halus(.5, 1.0, z))), 4)
        gc = .022 * sum(math.exp(-7 * max(0, t - s)) * (t > s) for s in (S1, S2))
        k.lihat(kunci(t, (0, V((.02, -1.35, .02))), (1.25, V((.06, -1.2, .02))), (2.5, V((.24, -.86, 0))), (3.7, V((.2, -.72, -.02)))) + V((gc * math.sin(t * 61), 0, gc * math.cos(t * 67))),
                kunci(t, (0, V((-.1, 1.85, -.14))), (1.25, V((0, 1.75, -.14))), (2.5, V((.14, .9, -.07))), (3.7, V((.15, .85, -.06)))), fokus=h + a * .42)
    return pada, lama("c2")


def c3():
    """Potongan melintang: jangkrik di permukaan, gabus menyambar dari bawah."""
    langit("#8CC0D8", "#F3ECD0", (0.5, 0.68), 1.0, 5.1)
    matahari(4.6, "#FFEBC6", (46, -10, 34))
    k = Kamera(44)
    # latar: air belakang, tumbuhan, dan langit
    r = Rakit()
    z = np.linspace(0, -2.6, 14)
    c = np.array([np.array(hx("#A9BD62")) * (1 - u) + np.array(hx("#25381A")) * u for u in np.linspace(0, 1, 14) ** .75])
    r.kisi(np.stack([np.stack([0 * z + x, 0 * z + 2.6, z], -1) for x in (-4, 4)], 1), np.repeat(c[:, None], 2, 1))
    r.jadi("latar", [bahan("latar", kasar=1, titik=True)])
    lahan(lambda x, y: -1.62 + .12 * noise.noise((x * .9, y * .9, 0)), (-4, 4), (0, 2.7), 60, 24, bahan("lumpur", "#5C4C2B", .95, "#413719", 3, .7))
    # muka air: lembar tipis berwarna di depan
    kaca = bahan_nyala("kaca", "#7E9A4A", .55, .2)
    r = Rakit()
    r.kisi(np.array([[(-4, -.02, 0), (4, -.02, 0)], [(-4, -.02, -3), (4, -.02, -3)]]), (1, 1, 1))
    r.jadi("kaca", [kaca])
    m = bahan_air("air-rawa", "#6D8A45", .1, 2.0, .06)
    n = 90
    X, Y = np.meshgrid(np.linspace(-3, 3, n), np.linspace(-.02, 2.7, 50))
    r = Rakit()
    r.kisi(np.stack([X, Y, 0 * X], -1), (1, 1, 1))
    air, _ = r.jadi("muka", [m])
    tepi = tali([(x, -.025, 0) for x in np.linspace(-3, 3, n)], .006, bahan_nyala("tepi", "#F2FFE0", 1.1))
    for x, y, q in ((-.62, .55, .2), (.66, .8, .24), (-.95, 1.3, .27), (.35, 1.6, .22), (1.0, .35, .16), (-.3, 2.1, .25)):
        teratai((x, y, .006), q, x * 7)
        tali([(x + .03 * math.sin(i), y, -i * .17) for i in range(10)], .011, bahan("tangkai", "#7F9A4A", .6))
    bunga_teratai((.66, .82, .02), .13)
    al = _alang(15, 1.1)
    for x, y in ((-1.35, 1.9), (1.4, 1.7), (-.9, 2.4), (.8, 2.5), (0, 2.55), (1.9, 2.3), (-1.9, 2.4)):
        o = taut(al.copy())
        o.location, o.rotation_euler = (x, y, 0), (0, 0, x * 3)
    lm = [lamun((x, y, -1.6), 8, h, w) for x, y, h, w in ((-.85, .9, .9, "#5E8A3C"), (.85, 1.2, 1.05, "#6F9444"), (.2, 1.9, .8, "#4F7A38"))]
    P0 = V((0.02, .42, .035))
    s, j, f = Senar(.0028), Jangkrik(.125), Ikan("gabus", .95, 1.3)
    kl = kail(.8)
    SAMBAR = 5.22
    pc = [Percik((.02, .42, 0), SAMBAR, 130, 2.5, .95, .016), Percik((.02, .42, 0), SAMBAR + .05, 60, 3.3, .45, .011, benih=4)]
    gl = Gelembung(((-.9, .1, -1.6), (.9, 1.5, -.04)), 46, .008, .2)

    def pada(t):
        for q in lm:
            q(t)
        gl.perbarui(t)
        turun = halus(0, 1.75, t)
        gerak = .35 + .9 * halus(2.9, 3.3, t)
        a = V((P0.x, P0.y, 1.35)).lerp(P0, turun) + V((.012 * math.sin(t * 13), 0, .008 * math.sin(t * 17))) * gerak
        # riak dari jangkrik lalu dari sambaran
        d = np.hypot(X - P0.x, Y - P0.y)
        A = .007 * gerak * halus(1.6, 2.0, t) * np.exp(-d * 2.4)
        w = A * np.sin(d * 34 - t * 13) + .004 * np.sin(X * 5 + t * 1.6) + .003 * np.sin(X * 11 - t * 2.3 + Y * 3)
        if t > SAMBAR:
            q = t - SAMBAR
            w += .1 * math.exp(-q * 1.6) * np.exp(-((d - q * 1.5) / .28) ** 2) * np.sin((d - q * 1.5) * 16 + 1.5)
        geser_titik(air, np.stack([X, Y, w], -1).reshape(-1, 3))
        atur_tali(tepi, [(x, -.025, z) for x, z in zip(X[0], w[0])])
        atur_riak(m, t, (.05, .04, .1))
        # gabus: mengintai, mendongak, lalu menyambar
        if t < SAMBAR:
            h = kunci(t, (1.6, V((-1.9, .95, -1.12))), (3.6, V((-.42, .62, -1.02))), (4.75, V((-.16, .47, -.92))), (5.02, V((-.18, .45, -1.0))), (SAMBAR, V((-.02, .42, -.32))))
            ar = kunci(t, (1.6, V((1, -.1, .06))), (3.5, V((1, -.12, .16))), (4.75, V((.42, -.02, 1))), (SAMBAR, V((.12, 0, 1))))
        else:
            q = t - SAMBAR
            h = V((-.02 + .32 * q, .42, -.32 + 2.95 * q - 1.75 * q * q))
            ar = V((.12 + .5 * q, 0, 1 - .75 * q))
        f.taruh(h, ar, atas=(-.99, 0, .14) if t > 3.6 else (0, 0, 1)) if t > 4.3 else f.taruh(h, ar)
        f.renang(t, .55 + 1.1 * halus(4.9, 5.2, t), .7 + 2.2 * halus(4.9, 5.2, t))
        if t < SAMBAR + .02:
            q = a
            j.g.matrix_world = T(q) @ R(168, "Z") @ Matrix.Rotation(.12 * math.sin(t * 9) * gerak, 4, "X") @ Matrix.Scale(.125, 4)
        else:
            q = h + ar.normalized() * .47
            j.g.matrix_world = T(q) @ R(168, "Z") @ Matrix.Scale(.125, 4)
        j.atur(t, gerak)
        kl.matrix_world = T(q + V((0, 0, .045))) @ Matrix.Scale(.8, 4)
        s.atur((.02 if t < SAMBAR else .25, .42, 2.4), q + V((0, 0, .045)), .0 if t < SAMBAR else .02)
        for z in pc:
            z.perbarui(t)
        gc = .018 * math.exp(-max(0, t - SAMBAR) * 4) * (t > SAMBAR)
        mata = kunci(t, (0, V((.12, -3.55, .5))), (2.2, V((0, -3.0, .16))), (4.8, V((0, -2.75, .02))), (5.6, V((.05, -3.3, .32))))
        k.lihat(mata + V((gc * math.sin(t * 60), 0, gc * math.cos(t * 71))), kunci(t, (0, V((.02, .45, .28))), (2.2, V((0, .45, -.2))), (4.9, V((0, .45, -.34))), (5.5, V((.05, .45, .18)))))
    return pada, lama("c3")


# ================================================================ D: pantai
def d1():
    ob, _ = pantai()
    o, k = Tokoh(), Kamera(36, 2.8)

    def pada(t):
        ob.perbarui(t + 3)
        h = halus(.55, .95, t)
        o.atur((-.05, -1.7, .2), -6 + 10 * h, kepala=(-3, 8 * math.sin(t * 5) * (t < .5), 7 * math.sin(t * 7) * (t < .7)), miring=3,
               kanan=(-.52, -1.72, 1.12), kiri=V((.42, -1.95, 1.2)).lerp(V((.72, -1.35, 1.62)), h), siku=(.8, .5, -.3), mulut="senyum" if t < .75 else "tawa", alis=1.0, kedip=1 if .4 < t < .5 else 0)
        k.lihat(kunci(t, (0, V((.35, -5.0, 1.55))), (1.35, V((.22, -4.45, 1.58)))), V((.06, -1.6, 1.32)))
    return pada, lama("d1")


def _laut_dangkal(rapat=.035):
    dunia_air("#C9F3EE", "#167F9C", rapat, "#4FC0CC", 1.0, 5.5, 30)
    m = bahan_dasar_laut("pasir-laut", "#D9C897", "#BFAA77", .5)
    lahan(lambda x, y: -1.25 + .1 * noise.noise((x * .8, y * .8, 0)) + .025 * math.sin(x * 5 + 1.5 * noise.noise((x, y, 0))), (-9, 9), (-3, 22), 110, 130, m)
    return m


def d2():
    m, k = _laut_dangkal(), Kamera(40)
    f = Ikan("kakap", 1.1, 1.5)
    kc = [Ikan("teri", .16, .5, i) for i in range(12)]
    lm = [lamun((x, y, -1.25), 9, h, "#5BA35C") for x, y, h in ((-1.15, 2.2, .8), (1.2, 2.9, 1.0), (-1.9, 4.2, 1.1), (1.9, 1.7, .6), (.3, 5, 1.0))]
    sn, b = berkas_sinar(7, 4.5, 7, (3, 9), .13), Gelembung(((-1.6, 0, -1.2), (1.6, 4, 1.8)), 40, .011, .3)
    for p, r in (((-1.3, 3.0, -1.2), .35), ((1.5, 3.8, -1.2), .5), ((.9, 1.6, -1.25), .16)):
        batu(p, r, ("#A9A48F", "#7F7B69"))

    def pada(t):
        atur_kaustik(m, t)
        sn(t)
        b.perbarui(t)
        for q in lm:
            q(t)
        h = kunci(t, (0, V((-1.7, 2.3, -.15))), (1.3, V((-.05, 1.75, .04))), (4.35, V((.16, 1.65, .06))))
        a = kunci(t, (0, V((1, -.12, .05))), (1.4, V((1, -.3, .02))), (3.0, V((1, -.5, .0))), (4.35, V((1, -.34, .03))))
        f.taruh(h, a)
        f.renang(t, .85, 1.0)
        for i, q in enumerate(kc):
            q.taruh((-2.6 + t * .85 + .23 * (i % 5), 4.2 + .25 * (i % 3), .75 + .16 * (i % 4) + .05 * math.sin(t * 2 + i)), (1, .05, .04 * math.sin(t + i)))
            q.renang(t, 1, 3)
        k.lihat(kunci(t, (0, V((.3, -3.3, .2))), (4.35, V((-.1, -2.75, .12)))), kunci(t, (0, V((-.1, 1.7, .0))), (4.35, V((.05, 1.7, -.02)))))
    return pada, lama("d2")


class Umpan:
    """Pelampung merah-putih dengan kail kecil, supaya letak umpan mudah dilihat."""

    def __init__(s, r=.07):
        s.g = kosong("umpan")
        bola((0, 0, 0), r, bahan("pelampung", "#F2F2EE", .3, Coat_Weight=.8), (1, 1, 1.05), s.g)
        bola((0, 0, r * .16), r * 1.012, bahan("pelampung2", "#E3271F", .3, Coat_Weight=.8), (1, 1, .9), s.g)
        tabung((0, 0, r * .9), (0, 0, r * 2.3), r * .13, bahan("pelampung2", "#E3271F"), s.g, 10)
        s.r = r

    def taruh(s, p, miring=(0, 0)):
        s.g.matrix_world = T(p) @ Matrix.Rotation(miring[0], 4, "X") @ Matrix.Rotation(miring[1], 4, "Y")


def _awal_ombak(ob, y, t):
    """Geseran waktu supaya puncak ombak tepat di y pada detik t."""
    f = float(np.interp(y, ob.Y[:, 0], ob.fase[:, 0]))
    return (-(f + ob.laju * t * 2.2 + .55) % (2 * PI)) / (ob.laju * 2.2)


def d3():
    ob, tz = pantai(tinggi_ombak=1.25)
    o, p, s, u, k = Tokoh(), Pancing("bambu", 2.0), Senar(.0065, tali_kasar(), 24), Umpan(), Kamera(33)
    x0 = .34
    t0 = _awal_ombak(ob, 2.75, 1.45)
    pc = Percik((x0, 2.75, .05), .62, 30, 1.8, .5, .014)

    def pada(t):
        ob.perbarui(t + t0)
        d = kunci(t, (-.1, V((.06, -.35, 1))), (.42, V((.1, .95, .5))), (1.0, V((.1, .85, .55))), (2.6, V((.1, .72, .5))))
        kaget = halus(1.9, 2.3, t)
        a = V((-.02, -1.0, 1.05))
        tip = pegang(o, p, a, d, kunci(t, (0, V((0, -.5, 0))), (.6, V((0, .1, -.45))), (1.1, V((0, 0, -.3)))), lok=(-.12, -1.25, .13), arah=183, miring=5 - 9 * kaget,
                     kepala=(kunci(t, (.5, 4), (1.6, 10), (2.5, 34)), -8, 0), mulut="sedih", kaki_kiri=(0, .16 * kaget, 0))
        if t < .62:
            q = kunci(t, (0, V((.1, -2.0, 1.2))), (.3, V((.2, .8, 2.9))), (.62, V((x0, 2.75, .06))))
        else:
            y = kunci(t, (.62, 2.75), (1.35, 2.62), (2.75, .12), (3.35, .02))
            q = V((x0 + .1 * math.sin(t * 2), y, max(ob.tinggi_di(x0, y, t + t0) + .05, tz(x0, y) + .06)))
        u.taruh(q, (.5 * math.sin(t * 5), .5 * math.sin(t * 4.1)))
        s.atur(tip, q + V((0, 0, .12)), .02 + .16 * halus(1.4, 2.8, t))
        pc.perbarui(t)
        k.lihat(kunci(t, (0, V((1.35, -5.0, 3.05))), (3.35, V((1.05, -4.0, 3.2)))), kunci(t, (0, V((.08, 1.5, .62))), (3.35, V((.1, .55, .35)))))
    return pada, lama("d3")


def d4():
    """Pancingan baru yang panjang dibandingkan dengan bambu lama."""
    ob, _ = pantai(palem=False)
    o, a, b, k = Tokoh(alas="sepatu"), Pancing("panjang", 3.9, .017), Pancing("bambu", 2.0), Kamera(35, 4.0)

    def pada(t):
        ob.perbarui(t + 8)
        n = halus(.35, 1.2, t)
        x = V((-.52, -1.86, .22))
        o.atur((0, -1.55, .18), 2, kepala=(-14 * n, 16 * n, 0), kanan=x + V((0, .02, .95 + .12 * n)), kiri=(.5, -1.72, .98), mulut="senyum" if t < 1.1 else "tawa", alis=.9, siku=(.7, .4, -.5))
        a.atur(x + V((0, 0, -1.6 + 1.6 * n)), (-.03, .02, 1), (.12 * math.sin(t * 3), .05, 0), t * 2, (0, -1, 0))
        b.atur((.52, -1.75, .22), (.05, .02, 1), (.1, 0, -.02))
        k.lihat(kunci(t, (0, V((.3, -6.0, 1.5))), (1.5, V((.15, -9.7, 1.8))), (2.65, V((.05, -9.3, 1.9)))), kunci(t, (0, V((0, -1.5, 1.2))), (1.5, V((-.02, -1.5, 2.12))), (2.65, V((-.02, -1.5, 2.16)))), fokus=(0, -1.6, 1.4))
    return pada, lama("d4")


def d5():
    """Ril dari dekat, engkolnya diputar."""
    ob, _ = pantai(palem=False)
    p, k = Pancing("panjang", 3.9, .017), Kamera(55, 1.5)

    def pada(t):
        ob.perbarui(t + 5)
        d = V((.52, .3, .8)).normalized()
        p.atur(V((-.22, -1.72, .86)), d, (0, 0, -.2), t * 8.5, (.25, -1, .1))
        M = p.ril.o.matrix_world
        c = M @ V((0, .06, 0))
        k.lihat(c + kunci(t, (0, V((.34, -.86, .16))), (1.75, V((.22, -.72, .1)))), c + V((.01, 0, .02)), fokus=c)
    return pada, lama("d5")


def d6():
    """Umpan udang di kail."""
    ob, _ = pantai(palem=False)
    k, s, kl, u, pb = Kamera(55, 1.4), Senar(.0026), kail(2.3), Udang(.3), pemberat(2.4)

    def pada(t):
        ob.perbarui(t + 6)
        e = V((.02 + .03 * math.sin(t * 4), -1.6, 1.5))
        s.atur((0, -1.6, 2.6), e)
        q = muncul(t, .1)
        M = T(e) @ Matrix.Rotation(.22 * math.sin(t * 4), 4, "Y")
        kl.matrix_world = M @ R(10, "Z") @ Matrix.Scale(2.3, 4)
        pb.matrix_world = T(e + V((0, 0, .17))) @ Matrix.Scale(2.4, 4)
        u.g.matrix_world = M @ T((.062, -.01, -.19)) @ Matrix.Rotation(.1 * math.sin(t * 13), 4, "Y") @ R(-24, "Y") @ Matrix.Scale(.25 * q, 4)
        k.lihat(kunci(t, (0, V((.2, -3.3, 1.42))), (1.2, V((.08, -3.05, 1.42)))), e + V((.03, 0, -.1)), fokus=e)
    return pada, lama("d6")


def d7():
    """Melempar umpan melewati ombak."""
    ob, tz = pantai(tinggi_ombak=1.1)
    o, p, s, u, k = Tokoh(alas="sepatu"), Pancing("panjang", 3.7, .016), Senar(.0045, n=40), Umpan(.085), Kamera(31)
    AW, JT, X1 = .34, 2.5, .3
    pc = Percik((X1, 40, 0), JT, 60, 6.5, 2.4, .13)
    rk = Riak((X1, 40, .12), JT, 3.2, 1.6)
    PUTIH = bahan_nyala("tanda", "#FFFFFF", 1.15)
    GELAP = bahan_nyala("tanda2", "#0B4461", .9)
    tanda = []
    for y, w, z in ((10, .82, .95), (20, 1.3, 1.45), (30, 2.15, 2.4), (40, 2.55, 2.9)):
        g = kosong("tanda", None, ({10: -1.5, 20: 2.0, 30: -3.0, 40: 3.1}[y], y, {10: .6, 20: 1.3, 30: 2.6, 40: 4.4}[y]))
        tulisan(f"{y} m", (0, 0, 0), z, PUTIH, (80, 0, 0), .02, g, HURUF)
        tulisan(f"{y} m", (z * .035, .06, -z * .04), z, GELAP, (80, 0, 0), .02, g, HURUF)
        tanda.append((g, y))
    T_LEWAT = lambda y: AW + (JT - AW) * (y + 1) / 41

    def lintasan(t):
        q = max(0, min(1, (t - AW) / (JT - AW)))
        return V((.1 + (X1 - .1) * q, -1 + 41 * q, 3.2 + 9.5 * 4 * q * (1 - q) * .62 * (1 - .12 * q) - 3.1 * q))

    def pada(t):
        ob.perbarui(t + 11)
        d = kunci(t, (0, V((.05, -.75, .75))), (.12, V((.05, -.85, .6))), (.42, V((.06, .78, .8))), (.9, V((.06, .9, .55))), (2.6, V((.06, .86, .62))))
        l = kunci(t, (0, V((0, .3, -.3))), (.27, V((0, -1.2, .15))), (.5, V((0, .75, -.3))), (.95, V((0, .1, -.25))))
        m = kunci(t, (0, -12), (.42, 16), (1.1, 6))
        a = V((.05, -1.42 + .2 * halus(.1, .5, t), 1.12 + .22 * math.exp(-((t - .28) / .16) ** 2)))
        tip = pegang(o, p, a, d, l, .4, lok=(-.06, -1.6, .17), arah=182, miring=m, kepala=(kunci(t, (.4, 0), (1.2, -16), (2.6, -2)), 0, 0), kaki_kiri=(0, -.2 * halus(.1, .5, t), 0), mulut="tawa", alis=.8, putar=t * 9 * (t > JT))
        if t < AW:
            q = tip + V((0, -.35, -.55)).lerp(V((0, -.5, .3)), halus(.1, AW, t))
        else:
            q = lintasan(t) if t < JT else V((X1, 40, .1 + .08 * math.sin(t * 3)))
        u.taruh(q, (t * 7 if t < JT else .2, 0))
        s.atur(tip, q, 0 if t < AW else 1.1 * math.sin(PI * min(1, (t - AW) / (JT - AW))) * -.5 + .3 * halus(JT - .3, JT + .6, t))
        for g, y in tanda:
            g.scale = (muncul(t, T_LEWAT(y) - .05, .3),) * 3
        pc.perbarui(t)
        rk.perbarui(t)
        k.lihat(kunci(t, (0, V((1.35, -5.2, 2.2))), (.5, V((1.2, -4.9, 2.4))), (2.4, V((.55, -3.0, 3.9))), (3.75, V((.4, -1.6, 4.0)))), kunci(t, (0, V((.05, 0, 1.75))), (.55, V((.05, 3, 2.6))), (2.4, V((-.2, 17, 1.0))), (3.75, V((-.2, 18, 1.1)))))
    return pada, lama("d7")


def d8():
    """Karang: kerapu keluar dari celah mendekati umpan udang."""
    dunia_air("#A9E9F0", "#0E5F86", .045, "#36A6C4", 1.0, 6.0, 26)
    m = bahan_dasar_laut("pasir-karang", "#CDBF95", "#A99B72", .6)
    lahan(lambda x, y: -1.3 + .15 * noise.noise((x * .8, y * .8, 0)), (-8, 8), (-3, 16), 90, 90, m)
    k = Kamera(38)
    B = ("#8C7F72", "#5E5A5C")
    for p, r in (((-1.35, 2.9, -.75), .85), ((1.5, 3.1, -.6), 1.0), ((.1, 4.3, -.2), 1.25), ((-.9, 4.2, .45), .75), ((1.15, 4.4, .75), .8), ((-2.6, 4.2, -.4), 1.2), ((2.9, 4.5, -.3), 1.2), ((.1, 3.7, -1.25), .5)):
        batu(p, r, B, .85)
    for p, s, w in (((-1.0, 1.75, -1.2), .75, "#F0637F"), ((1.25, 1.95, -1.1), .8, "#F5A142"), ((-1.7, 2.5, -.15), .6, "#B36AD6"), ((1.75, 2.7, .2), .62, "#F0637F"), ((-.75, 3.75, 1.0), .6, "#F5A142"), ((.75, 1.4, -1.25), .42, "#F7D154")):
        karang_cabang(p, s, w)
    for p, r, a, b in (((-1.5, 1.6, -1.15), .3, "#7DBB6B", "#4C8A4B"), ((1.75, 1.6, -1.15), .34, "#D98C5F", "#A35E3B"), ((.2, 1.75, -1.25), .22, "#8FB7E0", "#5A7FB0")):
        karang_otak(p, r, a, b)
    karang_meja((-1.15, 2.35, -.2), .55, "#C98BB9")
    karang_meja((1.35, 2.6, .55), .5, "#8CC59B")
    karang_pipa((.95, 2.2, -.95), .75, "#F2C14E")
    karang_pipa((-.55, 2.0, -1.2), .55, "#E4705A")
    f = Ikan("kerapu", .92)
    kc = [Ikan("teri", .15, .5, i * .7) for i in range(16)]
    s, kl, u = Senar(.0032), kail(1.1), Udang(.17)
    sn, b = berkas_sinar(7, 4, 7, (3, 8), .12), Gelembung(((-1.6, .4, -1.2), (1.6, 4, 2)), 46, .011, .3)

    def pada(t):
        atur_kaustik(m, t)
        sn(t)
        b.perbarui(t)
        e = V((.52 + .03 * math.sin(t * 2.2), 1.35, .3 + .03 * math.sin(t * 3)))
        s.atur((.45, 1.35, 3), e)
        kl.matrix_world = T(e) @ Matrix.Scale(1.1, 4)
        u.g.matrix_world = T(e + V((.035, 0, -.095))) @ Matrix.Rotation(.18 * math.sin(t * 7), 4, "Y") @ R(-24, "Y") @ Matrix.Scale(.17, 4)
        h = kunci(t, (.3, V((-.5, 3.7, -.42))), (1.6, V((-.62, 2.4, -.2))), (2.7, V((-.24, 1.6, .06))), (5.2, V((-.16, 1.5, .08))))
        a = kunci(t, (.3, V((.1, -1, .05))), (1.5, V((.55, -.9, .1))), (2.7, V((1, -.26, .05))), (5.2, V((1, -.4, .04))))
        f.taruh(h + V((0, 0, .018 * math.sin(t * 2))), a)
        f.renang(t, .75, .9)
        for i, q in enumerate(kc):
            v = t * .55 + i * .39
            q.taruh((1.6 * math.cos(v) + .2, 3.2 + .5 * math.sin(v), 1.35 + .22 * math.sin(i * 2.1) + .05 * math.sin(t * 2 + i)), (-math.sin(v), .32 * math.cos(v), 0))
            q.renang(t, 1, 3)
        k.lihat(kunci(t, (0, V((.45, -2.7, .35))), (2.6, V((.12, -2.3, .12))), (5.2, V((0, -2.0, .1)))), kunci(t, (0, V((0, 2.2, .1))), (2.6, V((.06, 1.6, .0)))))
    return pada, lama("d8")


# ================================================================ E: laut lepas
def _nelayan():
    return Tokoh("#2F7FD1", "#4A4038", "#E6E2D8", "#A5683F"), Tokoh("#3FA66B", "#39424D", "#C8452F", "#9A5F3A", alas="sepatu")


def e1():
    ob, _ = pantai(palem=True)
    o, n, k, ph = Tokoh(alas="sepatu"), _nelayan(), Kamera(36, 3.2), Perahu()

    def pada(t):
        ob.perbarui(t + 2)
        M = ph.atur((1.05, 5.6, .16), 205, t, .8)
        for i, (q, x) in enumerate(zip(n, (-.9, 1.0))):
            lok = M @ V((x, 0, .2))
            w = .16 * math.sin(t * 8 + i * 2)
            q.atur(lok, -8 + 14 * i, kanan=lok + V((-.42 + w, -.12, 1.72)), siku=(.8, .3, -.1), mulut="tawa", alis=.7)
        l = kunci(t, (0, .0), (1.0, .12), (1.9, .18), (2.9, 1.0), (4.0, 1.0))
        g = .02 * math.sin(t * 22) * (t > 2.9)
        y = -2.05
        o.atur((-.3, -1.6, .19), 6, miring=2 + 3 * l, jongkok=.02 * abs(math.sin(t * 5)) * (t > 2.8), kepala=(-2, kunci(t, (0, 26), (.9, 24), (1.6, -2)), 0),
               kiri=V((-.13, y, 1.22)).lerp(V((.28, y + .16, 1.34 + g)), l), kanan=V((-.47, y, 1.22)).lerp(V((-.86, y + .16, 1.34 - g)), l), siku=(.8, .4, -.3), mulut="senyum" if t < 2.7 else "tawa", alis=.3 + .7 * l, kedip=1 if 1.25 < t < 1.36 else 0)
        k.lihat(kunci(t, (0, V((.1, -6.7, 1.75))), (4.0, V((-.05, -6.0, 1.62)))), kunci(t, (0, V((.05, -1, 1.35))), (4.0, V((-.06, -1.2, 1.32)))), fokus=(-.3, -1.7, 1.5))
    return pada, lama("e1")


def e2():
    langit("#2F8FDB", "#CFEAF7", (0.53, 0.68), 1.0, 7.7)
    matahari(5.2, "#FFF1DA", (46, 10, 150))
    laut = laut_lepas(60, 5, "#0C638A", .75, 8, 11)
    k, ph = Kamera(36), Perahu()
    o, n = Tokoh(pelampung=True, alas="sepatu"), _nelayan()
    darat = kosong("darat")
    for x, y, r, h in ((-10, -26, 15, 5.5), (-6, 4, 20, 8), (-12, 34, 16, 6)):
        bola((x, y, -.6), 1, bahan("pulau", "#6FA287", 1, "#4F8468", 2.4, .4), (6, r, h), darat)
    bola((0, 4, -.9), 1, bahan("pasir-jauh", "#EAD9AE", 1), (7, 46, 1.5), darat)
    BUSA = bahan("busa", "#F4FBFC", .7, benjol=.6, skala=7)
    ekor = []
    for i in range(130):
        x = random.random() ** .8
        w = .28 + 2.3 * x
        ekor.append((bola((0, 0, 0), random.uniform(.05, .16) * (1 - .5 * x), BUSA, (1.5, 1, .35), seg=10), -3.1 - 10 * x, random.choice((-1, 1)) * w * random.uniform(.75, 1.0) if random.random() < .72 else random.uniform(-.4, .4), random.uniform(0, 6)))
    pc = [Percik((0, 0, 0), -.2 + i * .42, 34, 1.9, .5, .035, permukaan=-3, benih=i, arah=(1.2, 0, .3)) for i in range(10)]

    def pada(t):
        laut(t)
        x = t * 5.2
        M = ph.atur((x, 0, .1), 0, t * 1.5, 1.35)
        for i, z in enumerate(pc):
            z.o.location = (3.0 + max(0, z.awal) * 5.2, 0, .1)
            z.perbarui(t)
        for b, dx, dy, f in ekor:
            b.location = (x + dx, dy, .05 + .09 * math.sin(t * 5 + f + dx))
        lk = lambda px, z=.2: M @ V((px, 0, z))
        a = lk(1.75)
        o.atur(a, 62, miring=8, kepala=(-4, 12, 0), kanan=a + V((.36, -.42, 1.46)), kiri=a + V((.18, .32, .92)), mulut="tawa", alis=.8, siku=(.7, .4, -.3), kaki_kiri=(.05, -.12, 0))
        a = lk(.05)
        n[1].atur(a, 58, miring=4, kepala=(0, -8, 0), kanan=a + V((.2, -.3, 1.0)), kiri=a + V((.25, .3, 1.02)), mulut="senyum")
        a = lk(-2.35)
        n[0].atur(a, 74, miring=6, kiri=a + V((-.5, .22, .72)), kanan=a + V((.1, -.36, .8)), mulut="senyum")
        q = 1 - .62 * halus(-.5, 3.9, t)
        darat.location = (x - 74 - 60 * halus(0, 3.65, t), 6, 0)
        darat.scale = (q, q, q)
        k.lihat(V((x + 8.6 - .5 * t, -5.6 + .5 * t, 2.5 + .25 * t)), V((x + .55, 0, 1.08)))
    return pada, lama("e2")


def _laut_dalam():
    dunia_air("#8FE0F2", "#052E55", .042, "#1F86B4", 1.0, 5.0, 34)
    return berkas_sinar(9, 7, 14, (3, 14), .1, 8)


class Kawanan:
    """Ikan kecil yang bergerak bersama; bentuknya berbagi empat ikan contoh."""

    def __init__(s, n=150, L=.2, benih=6):
        s.c = [Ikan("teri", L, .45, i * 1.6) for i in range(4)]
        for c in s.c:
            c.o.location = (0, -900, 0)
        g = np.random.default_rng(benih)
        a, b, r = g.uniform(0, 2 * PI, n), np.arccos(g.uniform(-1, 1, n)), g.uniform(.25, 1, n) ** .5
        s.q = np.stack([a, b, r], -1)
        s.o = []
        for i in range(n):
            o = taut(bpy.data.objects.new("kecil", s.c[i % 4].o.data))
            s.o.append(o)

    def perbarui(s, t, pusat, besar=(1.0, 1.0, .8), laju=1.1):
        for c in s.c:
            c.renang(t, 1.1, 3.2)
        p = V(pusat)
        for o, (a, b, r) in zip(s.o, s.q):
            w = a + laju * t * (1.25 - .5 * r)
            x = V((math.cos(w) * math.sin(b) * r * besar[0], math.sin(w) * math.sin(b) * r * besar[1], math.cos(b) * r * besar[2] + .06 * math.sin(t * 2 + a * 3)))
            d = V((-math.sin(w), math.cos(w), .14 * math.cos(t * 2 + a * 3)))
            y = V((0, 0, 1)).cross(d).normalized()
            d.normalize()
            o.matrix_world = T(p + x) @ Matrix((d, y, d.cross(y))).transposed().to_4x4()


def e3():
    """Gerombolan tuna memburu ikan kecil dan cumi."""
    sn, k = _laut_dalam(), Kamera(32)
    tn = [Ikan("tuna", random.uniform(1.15, 1.5), .75, i * 1.7) for i in range(15)]
    kw, cm = Kawanan(170, .2), [Cumi(.42) for _ in range(4)]
    b = Gelembung(((-2.5, 1, -3), (2.5, 7, 3.4)), 60, .016, .4)
    jl = [(random.uniform(0, 2 * PI), random.uniform(2.1, 3.7), random.uniform(-1.9, 1.9), random.uniform(.42, .6)) for _ in tn]

    def pada(t):
        sn(t)
        b.perbarui(t)
        for i, (f, (a, r, z, w)) in enumerate(zip(tn, jl)):
            v = a + w * t
            if i < 3:  # tiga ekor melintas dekat kamera
                q = t - (.3 + i * 1.25)
                p = V((-3.6 + q * 2.5, 2.0 + i * .5, (-.75, 1.05, -.2)[i] + .12 * q))
                f.taruh(p, (1, .1 * math.sin(t + i), .06), guling=6 * math.sin(t + i))
            else:
                p = V((r * math.cos(v), 5.4 + r * .8 * math.sin(v), z + .25 * math.sin(t * .8 + a)))
                f.taruh(p, (-math.sin(v), .8 * math.cos(v), .08 * math.cos(t * .8 + a)), guling=-14)
            f.renang(t, .75, 1.7)
        kw.perbarui(t, (.1 + .25 * math.sin(t), 5.2, .1 + .15 * math.sin(t * 1.4)), (1.15, 1.0, 1.0))
        for i, c in enumerate(cm):
            q = halus(3.0 + i * .13, 4.25 + i * .1, t)
            c.g.location = V((2.7 + i * .25, 2.2 + i * .35, -1.6 + i * .28)).lerp(V((-.55 + i * .42, 1.75 + i * .3, -.98 + .27 * (i % 3))), q) + V((0, 0, .04 * math.sin(t * 3 + i)))
            c.g.rotation_euler = (.2 * math.sin(t * 2 + i), -.12, PI - .15)
            c.atur(t + i, .85 * (1 - q) + .1)
        k.lihat(kunci(t, (0, V((.2, -1.6, -.75))), (4.9, V((-.05, -1.2, -.15)))), kunci(t, (0, V((0, 5, .55))), (3.0, V((0, 5, .1))), (4.9, V((0, 4.4, -.25)))))
    return pada, lama("e3")


def e4():
    """Umpan cumi turun, tuna mendekat lalu menyambar."""
    sn, k = _laut_dalam(), Kamera(36)
    c, kl, s, s2, pb = Cumi(.52), kail(1.7), Senar(.0036), Senar(.0036), pemberat(2.0)
    f, lain = Ikan("tuna", 1.55, 1.2), [Ikan("tuna", 1.3, .6, i * 2) for i in range(6)]
    b, SB = Gelembung(((-2, .5, -2.4), (2, 5, 2.8)), 50, .013, .35), 3.98

    def pada(t):
        sn(t)
        b.perbarui(t)
        e = V((.1, 1.7, kunci(t, (0, 2.3), (1.6, .42), (4.6, .34)))) + V((.03 * math.sin(t * 2), 0, .03 * math.sin(t * 3)))
        q = halus(SB, SB + .3, t)
        h = kunci(t, (1.5, V((-3.6, 6.4, -1.3))), (2.9, V((-1.9, 3.4, -.55))), (SB - .22, V((-1.12, 1.95, -.02))), (SB, V((-.72, 1.72, .12))), (SB + .62, V((.75, 1.45, -.3))))
        a = kunci(t, (1.5, V((.6, -1, .2))), (2.9, V((.75, -.9, .3))), (SB, V((1, -.15, .14))), (SB + .62, V((1, -.12, -.4))))
        f.taruh(h, a, guling=10 * math.sin(t * 1.2))
        f.renang(t, .7 + .6 * halus(SB - .5, SB, t), 1.4 + 1.5 * halus(SB - .5, SB, t))
        mulut = h + a.normalized() * .76
        x = e.lerp(mulut, q)
        kl.matrix_world = T(x) @ Matrix.Scale(1.7, 4)
        pb.matrix_world = T(x + V((0, 0, .5))) @ Matrix.Scale(2.0, 4)
        c.g.matrix_world = T(x + V((.04, 0, -.17))) @ Matrix.Rotation(.18 * math.sin(t * 3), 4, "X") @ R(-72 + 8 * math.sin(t * 2.4), "Y") @ Matrix.Scale(.52 * (1 - .92 * q), 4) @ T((-.2, 0, 0))
        c.atur(t, .2)
        s.atur((.1, 1.7, 4.5), x + V((0, 0, .5)), 0)
        s2.atur(x + V((0, 0, .42)), x + V((0, 0, .012)), 0)
        for i, g in enumerate(lain):
            v = i * 1.05 + t * .42
            g.taruh((4.2 * math.cos(v), 11 + 2.5 * math.sin(v), -2.4 + .35 * i), (-math.sin(v), .65 * math.cos(v), 0))
            g.renang(t, .8, 1.5)
        gc = .02 * math.exp(-max(0, t - SB) * 4) * (t > SB)
        k.lihat(kunci(t, (0, V((.35, -1.7, .3))), (2.4, V((.1, -1.35, .12))), (4.6, V((.0, -1.75, .05)))) + V((gc * math.sin(t * 60), 0, gc * math.cos(t * 67))), kunci(t, (0, V((.08, 1.7, .55))), (2.2, V((-.02, 1.8, .12))), (4.6, V((.0, 1.8, .02)))))
    return pada, lama("e4")


def e5():
    """Di perahu: tokoh dan nelayan mengangkat tuna 30 kilo."""
    langit("#2F8FDB", "#CFEAF7", (0.53, 0.68), 1.0, 3.3)
    matahari(5.2, "#FFF1DA", (44, -8, 28))
    laut = laut_lepas(50, 3, "#0C638A", .55, 7, 11)
    k, ph, o, n = Kamera(36, 3.5), Perahu(), Tokoh(pelampung=True, alas="sepatu"), _nelayan()
    f = Ikan("tuna", 1.22, 1.4)
    pc = [Percik((0, -1.1, .1), .55, 90, 3.4, 1.0, .03, permukaan=-1), Percik((.3, -1.1, .1), .72, 50, 2.6, .8, .022, permukaan=-1, benih=7)]

    def pada(t):
        laut(t)
        M = ph.atur((0, 0, .08), 0, t, 1.0)
        w = halus(.45, 1.15, t)
        g = .035 * math.sin(t * 13) * math.exp(-max(0, t - 1.2) * .9)
        la, lb = M @ V((-.42, .02, .2)), M @ V((.72, .06, .2))
        c = V((.12, -.52, .55)).lerp(V((.12, -.42, 1.27)), w) + V((0, 0, g))
        f.taruh(c, (1, 0, .05 * math.sin(t * 3)), guling=8)
        f.renang(t, .35, 1.6, 0, .32 * math.exp(-max(0, t - 1.0) * .8))
        o.atur(la, 4, miring=-6 * w + 14 * (1 - w), kiri=c + V((-.2, -.02, -.16)), kanan=c + V((-.62, .02, -.09)), siku=(.8, .5, -.6), kepala=(6 - 8 * w, 12 * math.sin(t * 2.2) * w, 0), mulut="tawa", alis=1.0, jongkok=.12 * (1 - w))
        n[0].atur(lb, -6, miring=-5 * w + 14 * (1 - w), kiri=c + V((.6, .02, -.06)), kanan=c + V((.22, -.02, -.15)), siku=(.8, .5, -.6), kepala=(4, 8, 0), mulut="tawa", alis=.8, jongkok=.12 * (1 - w))
        q = M @ V((2.1, .05, .2))
        n[1].atur(q, 20, kiri=q + V((.35, -.1, 1.75 + .1 * math.sin(t * 11))), kanan=q + V((-.35, -.1, 1.75 + .1 * math.sin(t * 11 + 1))), siku=(.8, .3, .1), mulut="tawa", alis=1.0)
        for z in pc:
            z.perbarui(t)
        k.lihat(kunci(t, (0, V((.5, -5.4, 1.5))), (3.5, V((.2, -4.3, 1.52)))), kunci(t, (0, V((.15, 0, 1.05))), (1.2, V((.14, 0, 1.24)))), fokus=c)
    return pada, lama("e5")


# ================================================================ F: lapak pasar
def _lapak():
    langit("#BFD9E6", "#F6E7CE", (.5, .7), 1.05, 1.1)
    matahari(4.2, "#FFE9C8", (50, -14, 30))
    KY = KAYU2()
    kotak((0, 2, -.06), (14, 14, .1), bahan("ubin", "#BFB6A6", .8, "#A89F8E", 1.5, .2), tumpul=0)
    ES = bahan("es", "#EAF6FB", .18, "#FFFFFF", 9, .9, Transmission_Weight=.12, Coat_Weight=.5)
    tingkat = ((-.95, .42), (-.35, .78), (.27, 1.14))
    for i, (y, z) in enumerate(tingkat):
        kotak((0, y + .02, z / 2 - .02), (2.05, .62, z), KY)
        kotak((0, y - .3, z + .0), (2.09, .035, .17), bahan("papan", "#2A7FB8", .5, "#2371A5", 2, .15, (.4, 5, 5)))
        r = Rakit()
        X, Y = np.meshgrid(np.linspace(-1.0, 1.0, 90), np.linspace(-.27, .3, 30))
        Z = np.array([[.02 + .028 * abs(noise.noise((a * 13, b * 13, i))) + .02 * abs(noise.noise((a * 29, b * 29, i + 3))) for a, b in zip(p, q)] for p, q in zip(X, Y)])
        r.kisi(np.stack([X, Y + y, Z + z], -1), (1, 1, 1))
        r.jadi("es", [ES], mulus=False)
    # tenda bergaris
    for x in (-1.12, 1.12):
        kapsul((x, .75, 0), (x, .75, 2.9), .035, .035, KY)
        kapsul((x, -1.35, 0), (x, -1.35, 2.62), .035, .035, KY)
    r, L = Rakit(), 14
    for i in range(L):
        a, b = -1.3 + 2.6 * i / L, -1.3 + 2.6 * (i + 1) / L
        w = hx("#D93A2E") if i % 2 else hx("#F8F3E6")
        u = np.linspace(0, 1, 8)
        r.kisi(np.stack([np.stack([0 * u + x, .95 - 2.55 * u, 2.98 - .42 * u - .1 * np.sin(u * PI)], -1) for x in (a, b)], 1), w)
        q = np.linspace(0, PI, 9)
        r.kisi(np.stack([np.stack([a + (b - a) * np.linspace(0, 1, 9), 0 * q - 1.6, 2.56 + 0 * q], -1), np.stack([a + (b - a) * np.linspace(0, 1, 9), 0 * q - 1.62, 2.46 - .07 * np.sin(q)], -1)]), w)
    r.jadi("tenda", [bahan("tenda", kasar=.8, titik=True)])
    for x in (-3.4, 3.3):
        kotak((x, 2.6, 1.0), (2.4, .7, 2.0), KY)
        for i in range(7):
            bola((x - .9 + i * .3, 2.2, 2.08), .13, bahan(("buah1", "buah2", "buah3")[i % 3], ("#F2962E", "#D8402F", "#7DB843")[i % 3], .5), seg=14)
    lampu((0, -3.2, 3.6), (0, 0, 1), 95, 2.4, "#FFF3DF")
    ik_, lab = [], []
    BADAN = lambda jenis, L, x, y, z, rot, g=0: ik_.append((Ikan(jenis, L, 1.2), V((x, y, z)), rot, g))
    BADAN("tuna", 1.55, .04, .27, 1.14 + .205, 4)
    BADAN("kakap", .82, -.52, -.35, .78 + .125, 5)
    BADAN("kerapu", .8, .5, -.35, .78 + .12, -5)
    BADAN("nila", .56, -.6, -.95, .42 + .12, 6)
    BADAN("gabus", .82, .12, -.95, .42 + .08, -4)
    for f, p, rot, g in ik_:
        f.o.matrix_world = T(p) @ R(180 + rot, "Z") @ R(24, "X")
        f.renang(0, .25, 0)
    sd = sandal(ukuran=1.35)
    sd.matrix_world = T((.78, -1.0, .5)) @ R(-24, "Z") @ R(48, "X")
    PAPAN, TINTA, MERAH = bahan("label", "#FFF6DC", .7), bahan("tinta", "#1D1B1A", .6), bahan("tinta-merah", "#C8291E", .6)
    for isi, x, y, z, w in (("TUNA  Rp1,5 jt/ekor", .0, -.05, 1.27, .95), ("KAKAP  Rp80 rb/kg", -.52, -.67, .905, .84), ("KERAPU  Rp150 rb/kg", .5, -.67, .905, .92), ("NILA  Rp35 rb/kg", -.62, -1.275, .545, .74), ("GABUS  Rp60 rb/kg", .16, -1.275, .545, .78), ("SANDAL  Rp0", .8, -1.275, .545, .46)):
        g = kosong("label", None, (x, y - .035, z - .03))
        g.rotation_euler = (math.radians(-10), 0, 0)
        kotak((0, 0, 0), (w, .014, .125), PAPAN, induk=g, tumpul=.006)
        tulisan(isi, (0, -.0095, 0), .073, MERAH if "SANDAL" in isi or "TUNA" in isi else TINTA, (90, 0, 0), .001, g, HURUF)
    return ik_


def e6():
    _lapak()
    o, k = Tokoh(alas="sepatu"), Kamera(32, 3.5)

    def pada(t):
        n = .03 * abs(math.sin(t * 7))
        o.atur((-.1, .98, .22), 0, kepala=(8, 9 * math.sin(t * 2.6), 0), kanan=(-.62, .55, 1.62 + n), kiri=(.42, .55, 1.62 - n), siku=(.9, .4, -.2), mulut="tawa", alis=1.0, jongkok=.02 * abs(math.sin(t * 5)))
        k.lihat(kunci(t, (0, V((-1.0, -2.3, 1.75))), (1.5, V((-.1, -4.0, 1.75))), (3.35, V((.05, -4.3, 1.72)))), kunci(t, (0, V((-.55, .25, 1.38))), (1.5, V((.04, .3, 1.5)))), fokus=(0, .1, 1.35))
    return pada, lama("e6")


def f1():
    _lapak()
    o, k = Tokoh(alas="sepatu"), Kamera(34)

    def pada(t):
        w = .13 * math.sin(t * 9) * (t < 3.3)
        tj = halus(3.4, 3.8, t)
        o.atur((0, 1.02, .22), 0, kepala=(6 + 8 * tj, 7 * math.sin(t * 1.9), 5 * math.sin(t * 2.4)), kanan=V((-.52 + w, .72, 2.0)).lerp(V((-.2, .52, 1.68 - .05 * abs(math.sin(t * 6)))), tj), kiri=(.5, .62, 1.52), siku=(.9, .3, -.2), mulut="tawa" if (t * 2.2) % 1 < .55 or t > 4.9 else "senyum", alis=.8, kedip=1 if 2.2 < t < 2.32 or 5.1 < t < 5.22 else 0)
        k.lihat(kunci(t, (0, V((.75, -2.5, .95))), (2.6, V((.1, -6.1, 1.72))), (5.9, V((0, -5.8, 1.72)))), kunci(t, (0, V((.62, -.9, .55))), (2.6, V((0, 0, 1.33))), (5.9, V((0, 0, 1.36)))))
    return pada, lama("f1")


ADEGAN = {n: f for n, f in list(globals().items()) if n in JADWAL and callable(f)}
if __name__ == "__main__":
    jalankan(ADEGAN)

"""Detik 74,7 sampai 85,9: mengayuh ke arah cahaya, lewat jembatan dan pasar malam."""
from tempat import *
NAIK = dict(boleh=[("telapak_tangan", "torso"), ("tangan", "sepeda"), ("tungkai", "sepeda"), ("telapak", "sepeda"), ("sandal", "sepeda"), ("sol", "sepeda"), ("pinggul", "sepeda"), ("torso", "sepeda"), ("lengan", "sepeda")], muncul=["kembang_api", "umbul", "sepeda", "warga"], abaikan=["asap", "kembang_api", "lampu", "umbul", "kumis", "sepeda", "diagram"])


def bom(daftar, warna="#FFFFFF"):
    """Kilat sinkron: daftar (detik, warna, kuat). Kembalikan fungsi nilai(v) untuk lampu."""
    return lambda v: sum(q * (min(1, (v - t0) / .06) * math.exp(-2.6 * (v - t0))) if v > t0 else 0 for t0, q in daftar)


def lepas(B):
    for b in B:
        if b.li: bpy.data.objects.remove(b.li); b.li = None
    return B


def jalan_kampung(panjang=60, y0=-8):
    malam(ufuk="#6A4C86"); kotak((0, y0 + panjang / 2, -.05), (90, panjang + 60, .1), bahan("tanah-gelap", "#3A3F4A", .95), tumpul=0).name = "tanah"; kotak((0, y0 + panjang / 2, .004), (4.6, panjang + 40, .012), bahan_foto("polyhaven:asphalt_02", 2.6, warna="#5F6875", campur=.4), tumpul=0).name = "aspal"
    for s in (-1, 1): kotak((s * 2.42, y0 + panjang / 2, .05), (.24, panjang + 40, .12), bahan("kerb", "#D8D2C4", .8), tumpul=.02).name = "kerb"
    for i in range(int(panjang / 2.4)): kotak((0, y0 + i * 2.4, .012), (.10, 1.1, .006), bahan("marka", "#F4EFE0", .7), tumpul=0).name = "marka"
    W = (("#F3D9A6", "#3F8F7A"), ("#C9D6E6", "#A9502F"), ("#E8C3B0", "#3E6F8F"), ("#BFD8C2", "#7A4E2E"), ("#D8C6E0", "#8A3B3B")); n = int(panjang / 5.6)
    for i in range(n):
        for s in (-1, 1): w, d = W[(i * 2 + (s > 0)) % 5]; rumah((s * 4.7, y0 + 2.8 + i * 5.6, .017 * (i % 2)), 4.8, w, d, -90 * s, False)
        for s in (-1, 1): lampu_teras = titik_lampu((s * 3.4, y0 + 2.8 + i * 5.6, 2.2), 26, "#FFBE73", .1)
    for i in range(int(panjang / 11)):
        y = y0 + 4 + i * 11; s = 1 if i % 2 else -1; tabung((s * 2.75, y, 0), (s * 2.75, y, 3.9), .05, bahan("tiang-gelap", "#22252E", .5), seg=12).name = "tiang"; tabung((s * 2.75, y, 3.85), (s * 1.9, y, 4.0), .03, bahan("tiang-gelap", "#22252E", .5), seg=10).name = "tiang"; bola((s * 1.85, y, 3.93), .13, nyala("lampu-jalan", "#FFE2AE", 12), (1.3, 1, .55)).name = "lampu_jalan"; titik_lampu((s * 1.8, y, 3.7), 70, "#FFD39A", .15)


def kayuh(T0=74.7, T1=77.3):
    jalan_kampung(64, -6); o = baju_tema("B"); sp = Sepeda(); VS = 3.9; Y = lambda v: (v - T0) * VS; F = Latar(T0, T1, ((-9, 78, 24), (9, 84, 38)), .34, (7, 10), 5); [setattr(b, "tb", .11) for b in F.b]
    gl = lampu((0, 60, 16), (0, 5, 0), 5200, 6, "#FFB98A")
    S = [(74.7, (21, 23), 4.5, lambda v: (-1.05, Y(v) - 2.75, .78), lambda v: (-.55, Y(v) - 2.55, .95), lambda v: (.62, Y(v) + 4, 1.45), lambda v: (.50, Y(v) + 4, 1.75), lambda v: o.MK.translation, (3, -2)),
         (76.15, (27, 29), 3.0, lambda v: (1.35, Y(v) + 2.5, .80), lambda v: (1.05, Y(v) + 2.45, .90), lambda v: (.05, Y(v) + .1, 1.08), lambda v: (.05, Y(v) + .1, 1.10), lambda v: o.MK.translation, (-3, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=2.6); fl = lampu((0, 0, 0), (0, 0, -1), 60, 1.2, "#FFC99A"); hemat_bayangan([], 14, (0, 6, 0)); n = bom([(b.t0, .8) for b in F.b])
    def pada(t):
        v = round(t + T0, 5); y = Y(v); kam(v); m = k.o.matrix_world.translation; F.perbarui(v, m); q = V((.6, y + 2.6, 2.5)); fl.matrix_world = T(q) @ (V((.05, y, .9)) - q).to_track_quat("-Z", "Y").to_matrix().to_4x4(); fl.data.energy = 34 + 40 * n(v)
        sp.naiki(o, (.05, y, .012), 180, y, miring=3.2 * math.sin(y * 2.2), ayun=3.5 * math.sin(y * 2.2), wajah="tawa" if v > 75.9 else "senyum", lirik=(0, .3), kepala=(-7, 0, 0), kedip=kedip(v, 76.7), condong=15)
    pada.periksa = cek(T0, pot, [o], **NAIK, lompat=[(T0, T1)]); return pada, T1 - T0


def jembatan(T0=77.3, T1=80.45):
    malam(ufuk="#6A4C86"); Z = 1.35; AIR = bahan("air-malam", "#0D1D45", .08, Specular_IOR_Level=.8); AIR.surface_render_method = "BLENDED"; b = next(n for n in AIR.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Alpha"].default_value = .50
    kotak((0, 90, -.02), (400, 230, .02), AIR, tumpul=0).name = "air"; kotak((0, 300, -70), (1600, 900, .1), bahan("dasar-air", "#050A1E", 1), tumpul=0).name = "dasar"
    BT = bahan_foto("polyhaven:concrete_floor_02", 1.6, warna="#A9A196", campur=.4); kotak((0, 0, Z - .12), (60, 2.6, .24), BT).name = "jembatan"; MR = bahan("rel-jembatan", "#D94B3A", .5)
    for y in (-1.22, 1.22):
        kotak((0, y, Z + .62), (60, .07, .07), MR).name = "rel_jembatan"; kotak((0, y, Z + .30), (60, .05, .05), MR).name = "rel_jembatan"
        for i in range(-20, 21): kotak((i * 1.1, y, Z + .32), (.07, .07, .64), MR).name = "rel_jembatan"
    for i in range(-3, 4): kotak((i * 6.5, 0, Z / 2 - .9), (.55, 2.2, Z + 1.5), BT).name = "tiang_jembatan"
    LP = []
    for i in range(-5, 6): x = i * 4.4; tabung((x, 1.30, Z), (x, 1.30, Z + 2.5), .035, bahan("tiang-gelap", "#22252E", .5), seg=12).name = "tiang"; bola((x, 1.30, Z + 2.58), .13, nyala("lampu-jembatan", "#FFE2AE", 11)).name = "lampu_jembatan"; q = bola((x, 1.30, -Z - 2.4), .16, nyala("pantul-lampu", "#FFCF8A", 4), (1, 1, 3.2)); q.name = "lampu_pantul"; LP.append(q); titik_lampu((x, .9, Z + 2.3), 34, "#FFD39A", .12)
    rn = random.Random(4)
    for i in range(34):
        x, h = -34 + i * 2.05 + rn.uniform(-.4, .4), rn.uniform(2.4, 5.5); y = 46 + rn.uniform(0, 5); kotak((x, y, h / 2), (1.9, 2, h), bahan(f"seberang{i % 3}", ("#3B3F63", "#4A3F5E", "#33466A")[i % 3], .9), tumpul=0).name = "rumah_jauh"
        for j in range(rn.randint(1, 3)): xx, zz = x + rn.uniform(-.6, .6), rn.uniform(.8, h - .5); kotak((xx, y - 1.02, zz), (.34, .03, .42), nyala("jendela-seberang", "#FFC36B", 4), tumpul=0).name = "rumah_jendela"; kotak((xx, y - 1.02, -zz * 1.2), (.30, .03, .9), nyala("pantul-jendela", "#FFB35A", 1.4), tumpul=0).name = "lampu_pantul"
    # kembang api dan pantulannya di bawah permukaan air
    D = [((-6, 66, 25), 77.95, ("#FF5A46", "#FFD36B"), 10, "inti", 3), ((9, 68, 21), 78.35, ("#5BD6FF",), 8, "bola", 4), ((2, 70, 30), 79.3, ("#FFC64A",), 11, "jurai", 5), ((-14, 70, 20), 79.75, ("#FF7FD0", "#FFE0F4"), 8, "inti", 6)]; B = lepas([Mekar(p, t0, w, r, 200, 2.8, j, s, .11, 6) for p, t0, w, r, j, s in D]); C = lepas([Mekar((p[0], p[1], -p[2] - 2), t0, w, r, 150, 2.8, j, s, .16, 3.2) for p, t0, w, r, j, s in D])
    pr = kosong("perahu"); [setattr(q, "name", "perahu_") for q in (kotak((0, 0, .10), (2.2, .62, .22), bahan("perahu", "#8A5A34", .7), induk=pr, tumpul=.09), kotak((0, 0, .24), (1.5, .44, .06), bahan("perahu-dalam", "#5C3A22", .8), induk=pr))]
    o = baju_tema("B"); sp = Sepeda(); VS = 3.0; X = lambda v: -4.9 + (v - T0) * VS; gl = lampu((0, 40, 16), (0, 0, 0), 0, 6, "#FFB98A"); fl = lampu((0, 0, 0), (0, 0, -1), 90, 1.4, "#FFDDB5")
    S = [(77.3, (24, 26), 5.0, lambda v: (X(v) * .82 + 1.3, -5.6, 1.15), lambda v: (X(v) * .82 + .4, -5.0, 1.45), lambda v: (X(v) + .25, 0, 1.95), lambda v: (X(v) + .25, 0, 2.12), lambda v: o.MK.translation, (0, 0), "halus")]
    kam, pot, k = syuting(T0, T1, S, isi=0, getar=[(79.98, .06, .45)]); hemat_bayangan([], 14); n = bom([(d[1], 1) for d in D])
    def pada(t):
        v = round(t + T0, 5); x = X(v); kam(v); m = k.o.matrix_world.translation; [b_.perbarui(v, m) for b_ in B + C]; pr.matrix_world = T((3.2 + .15 * (v - T0), -2.9, -.02 + .02 * math.sin(v * 1.7))) @ R(12, "Z") @ R(2.5 * math.sin(v * 1.4), "X")
        q = V((x + 1.6, -3.4, Z + 2.2)); fl.matrix_world = T(q) @ (V((x, 0, Z + .9)) - q).to_track_quat("-Z", "Y").to_matrix().to_4x4(); fl.data.energy = 85 + 60 * n(v); b_ = max(0, v - 79.98); dor = math.exp(-5 * b_) * math.sin(b_ * 38) * (v > 79.98); kg = halus(79.98, 80.06, v)
        for i, l in enumerate(LP): l.scale = (1 + .10 * math.sin(v * 5 + i), 1, 1 + .16 * math.sin(v * 3.7 + 2 * i))
        sp.naiki(o, (x, 0, Z + .002), 90, x + 8, miring=2.5 * math.sin(x * 2.4), ayun=3 * math.sin(x * 2.4), wajah=rupa(v, (77, "senyum"), (78.05, "kagum" if False else "tawa"), (79.98, "kaget"), lama=.1), lirik=(.55, .4), kepala=(-6 + 5 * dor, kunci(v, (77.8, 0), (78.15, -34), (80.0, -30)), 0), kedip=kedip(v, 77.7, 79.2), condong=11, gepeng=.03 * dor)
    pada.periksa = cek(T0, pot, [o], **NAIK, lompat=[(T0, T1)]); return pada, T1 - T0


def lapak(x, y, s, i):
    """Lapak pasar malam: meja, atap terpal belang, barang warna-warni, dan bohlam."""
    g = kosong("lapak"); g.matrix_world = T((x, y, 0)) @ R(-90 * s, "Z"); K = lambda *a, **k: kotak(*a, induk=g, **k); KY = bahan("kayu-lapak", "#9A6B3F", .7, "#7F5530", 6, .1); W = ("#E5453C", "#38A3E0", "#5FBF6A", "#FFB52E", "#B565D8")[i % 5]
    K((0, 0, .38), (2.0, .8, .76), KY); K((0, -.41, .38), (2.0, .02, .70), bahan("kain-lapak" + W, W, .8))
    for a in (-.96, .96): tabung((a, -.38, 0), (a, -.38, 1.95), .025, KY, g, 8); tabung((a, .38, 0), (a, .38, 2.2), .025, KY, g, 8)
    for j in range(8): K((-.98 + j * .28, -.12, 2.10), (.28, 1.30, .03), bahan("terpal" + W if j % 2 else "terpal-putih", W if j % 2 else "#F7F1E3", .8), rot=11, sumbu="X", tumpul=0)
    rn = random.Random(i)
    for j in range(16): w = rn.choice(("#FF8A2B", "#E5382C", "#8CC63F", "#FFD23F", "#C23B5A")); bola((-.84 + (j % 8) * .24, -.18 + .26 * (j // 8), .83 + .05 * (j // 8)), .095, bahan("buah" + w, w, .45, Coat_Weight=.3), induk=g, seg=14)
    bola((0, -.30, 1.86), .065, nyala("bohlam-lapak", "#FFD08A", 12), induk=g).name = "lampu_lapak"; titik_lampu(g.matrix_world @ V((0, -.35, 1.72)), 24, "#FFC27A", .08)


def pasar(T0=80.45, T1=85.9):
    jalan_kampung(52, -8); [lapak(s * 2.05, -5 + i * 2.7 + (.9 if s > 0 else 0), s, i * 2 + (s > 0)) for i in range(15) for s in (-1, 1)]; U = [umbul((-2.3, y, 3.1), (2.3, y + .6, 3.1), 10, .3) for y in (1, 7, 13, 19, 25)]; [lampu_gantung((-2.4, y, 2.9), (2.4, y + .4, 2.9), 10, .35, 6, W5, 5) for y in (-2, 4, 10, 16, 22)]
    o = baju_tema("B"); sp = Sepeda(); VS = 3.1; Y = lambda v: (v - T0) * VS - 1.0; rn = random.Random(8); ST = []
    for i in range(20):                                                                                    # pembeli dan pedagang di tepi, menoleh ke langit
        s = 1 if i % 2 else -1; nm = ("ibu", "kakek", "gadis", "pedagang", "ibu2", "kantor")[i % 6]
        if i < 6: w = warga(f"{nm}-p{i}"); w.atur((0, 0, 0), 0, kepala=(-12, 0, 0), wajah=("senyum", "kaget", "tawa")[i % 3], lirik=(0, .5)); ST.append(beku(w))
        patung(ST[i % 6], T((s * (1.38 if i % 3 else 2.95), -3 + i * 1.9, .012)) @ R(rn.uniform(150, 210), "Z"), "warga_pasar")
    LR = [(warga("pelari-l"), .95, 1.5, 3.1), (warga("anak-l"), -.95, .9, 3.1), (warga("gadis-l"), -1.0, -.25, 3.1)]; F = Latar(T0, T1, ((-9, 80, 26), (9, 86, 40)), .5, (8, 11), 8); [setattr(b, "tb", .12) for b in F.b]
    BM = [(81.75, .055), (83.0, .05), (83.75, .06), (84.45, .065), (85.15, .07)]; KL = [(80.78, 1), (82.55, 1), (83.40, 1), (84.18, 1), (84.95, 1.2)]
    S = [(80.45, (25, 26), 4.0, (-1.05, 4.6, .85), (-.95, 4.9, .80), lambda v: (.10, Y(v) + .1, 1.05), lambda v: (.10, Y(v) - .05, 1.02), lambda v: o.MK.translation, (0, 3)),
         (82.15, (30, 34), 3.0, lambda v: (.55, Y(v) + 2.75, 1.02), lambda v: (.35, Y(v) + 2.35, 1.05), lambda v: (.10, Y(v) - .1, 1.10), lambda v: (.10, Y(v) - .1, 1.13), lambda v: o.MK.translation, (0, 0)),
         (84.12, (40, 46), 2.6, lambda v: (-.50, Y(v) + 2.3, .92), lambda v: (-.30, Y(v) + 2.05, .95), lambda v: (.10, Y(v) - .1, 1.02), lambda v: (.10, Y(v) - .1, 1.05), lambda v: o.MK.translation, (0, -3))]
    kam, pot, k = syuting(T0, T1, S, isi=2.4, getar=[(a, b, .4) for a, b in BM]); fl = lampu((0, 0, 0), (0, 0, -1), 40, 1.2, "#FFD2A0"); hemat_bayangan([], 14, (0, 8, 0)); n, d2 = bom(KL), bom([(a, 1) for a, _ in BM])
    def pada(t):
        v = round(t + T0, 5); y = Y(v); kam(v); m = k.o.matrix_world.translation; F.perbarui(v, m); [u(v) for u in U]; q = V((-.7, y + 2.6, 2.6)); fl.matrix_world = T(q) @ (V((.1, y, .9)) - q).to_track_quat("-Z", "Y").to_matrix().to_4x4(); fl.data.energy = 30 + 95 * n(v)
        dor = sum(math.exp(-6 * (v - a)) * math.sin((v - a) * 44) for a, _ in BM if v > a); kj = d2(v)
        sp.naiki(o, (.10, y, .012), 180, y + 9, miring=2.4 * math.sin(y * 2.3), ayun=3 * math.sin(y * 2.3) + 2 * dor, wajah=rupa(v, (80, "senyum"), (81.75, "kaget"), (82.3, "tawa"), (83.75, "kaget"), (84.2, "tawa"), lama=.12), lirik=(0, .45), kepala=(-7 + 5 * dor, 3 * dor, 0), kedip=kedip(v, 81.2, 82.8, 84.8), condong=12, gepeng=.045 * dor)
        for i, (w, x, dy, vs) in enumerate(LR): yy = y + dy - 1.4; berjalan(w, (x, yy, .012), 180, yy / (4 * .24) + .3 * i, 2.0, panjang=.24, wajah="tawa", kepala=(-8, 0, 0))
    pada.periksa = cek(T0, pot, [o], **NAIK, lompat=[(T0, T1)]); return pada, T1 - T0

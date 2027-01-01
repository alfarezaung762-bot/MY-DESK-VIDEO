"""Detik 107,2 sampai 135: matahari kembali, salju mencair jadi lumpur, jemuran yang gagal, dan pertanyaan penutup."""
from jalan import *
from adegan_c import berjaket
CR = {**SALJU, "abaikan": SALJU["abaikan"] + ["jemuran", "baju", "lumpur", "genangan", "es_", "awan"], "muncul": SALJU["muncul"] + ["awan", "genangan", "lumpur", "jemuran"]}


class Awan:
    """Gumpalan awan tebal yang bisa membelah ke kiri dan kanan."""

    def __init__(s, pusat, n=16, sebar=(9, 2.4, 2.0), warna="#8494A8", benih=3):
        rn = random.Random(benih); s.m = bahan(f"awan{warna}{benih}", warna, 1.0, Subsurface_Weight=.2, Emission_Color="#C9D6E6", Emission_Strength=.06); s.q = []
        for i in range(n):
            g = kosong("awan"); p = V(pusat) + V((rn.uniform(-1, 1) * sebar[0], rn.uniform(-1, 1) * sebar[1], rn.uniform(-1, 1) * sebar[2])); r = rn.uniform(1.5, 2.6)
            for _ in range(6):
                o = bola((rn.uniform(-1.6, 1.6), rn.uniform(-.6, .6), rn.uniform(-.35, .5)), r * rn.uniform(.45, .75), s.m, (1.25, .9, .72), g, 24); o.name = "awan_"
                for x in o.data.vertices: x.co *= 1 + .16 * noise.noise(x.co * 1.1 + V((i, 0, 0)))
            s.q.append((g, p, rn.uniform(0, 6)))

    def perbarui(s, v, buka=0.0, dx=0.0):
        for g, p, f in s.q: k = 1 if p.x > 0 else -1; g.location = p + V((k * buka * 13 + dx + .12 * math.sin(v * .8 + f), 0, .08 * math.sin(v * 1.1 + f) + 2.5 * buka)); g.scale = [1 - .25 * buka] * 3


def _lumpur(h):
    """Tanah becek berkilat dengan genangan yang memantulkan langit."""
    LM = bahan("lumpur", "#6E4E34", .22, "#4F3622", 2.2, .8, Coat_Weight=.9, Coat_Roughness=.12); AG = bahan("genangan", "#5F86A3", .03, Coat_Weight=1, Specular_IOR_Level=.9); L = kotak((0, 12.6, .032), (48, 20.9, .036), LM, tumpul=0); L.name = "lumpur"; rn = random.Random(5); G = []
    for i, (x, y, r) in enumerate(((.55, 6.7, .62), (-1.1, 4.0, .42), (1.9, 5.0, .45), (-.4, 9.4, .7), (2.9, 7.0, .4), (-3.4, 6.9, .4), (.2, 3.5, .34), (-1.9, 7.6, .36))):
        n = 40; bm = bmesh.new(); bm.faces.new([bm.verts.new((r * (1 + .22 * noise.noise(V((math.cos(a) * 1.3 + i * 4, math.sin(a) * 1.3, 0)))) * math.cos(a), .72 * r * (1 + .22 * noise.noise(V((math.cos(a) * 1.3, math.sin(a) * 1.3 + i * 4, 3)))) * math.sin(a), 0)) for a in np.linspace(0, 2 * PI, n, endpoint=False)]); o = dari_bm("genangan", bm, AG); o.location = (x, y, .0525); G.append(o)
    return L, G


def _tetes(titik, n=60, benih=3, nama="debu_tetes"):
    """Tetes lelehan yang jatuh berulang dari titik-titik di tritisan."""
    rn = np.random.default_rng(benih); f = rn.uniform(0, 1, (n, 3)); m = bahan("tetes", "#8FD0F5", .04, Coat_Weight=1, Emission_Color="#BFE6FF", Emission_Strength=.15); O = [bola((0, 0, -9), .017, m, (.7, .7, 1.9), seg=10) for _ in range(n)]; [setattr(q, "name", nama) for q in O]; T_ = [V(p) for p in titik]
    def pada(v, ada=1.0):
        for i, q in enumerate(O): w = (v * (.9 + .5 * f[i, 0]) + f[i, 1]) % 1.0; p = T_[int(f[i, 2] * len(T_)) % len(T_)] + V((.12 * (f[i, 0] - .5), 0, 0)); q.location = p - V((0, 0, p.z * w * w)) if i < n * ada else (0, 0, -9)
    return pada


def cair(T0=107.2, T1=116.5):
    """Awan gelap membelah, matahari muncul, genteng menetes, dan halaman berubah jadi lumpur."""
    h = rumahku(kipas=False); ml = pagi(); h.buka(1); h.jari(0); L, G = _lumpur(h); st = selimuti(1, ("ubin", "nat", "plafon", "lumpur", "genangan", "awan")); o = hero(); an, ib = berjaket("sekolah"), berjaket("kebaya2"); AW = Awan((.5, -30, 19), 18, (15, 3, 4.5), "#75859A"); SY = bola((.9, -44, 33), 2.9, nyala("surya-besar", "#FFD36B", 9)); SY.name = "lampu_surya"; SN = []
    for i in range(14): q = kotak((0, 0, 0), (.38, .1, 1.7), nyala("sinar-besar", "#FFE08A", 5)); q.name = "lampu_sinar"; SN.append(q)
    PT = [q for q in bpy.data.objects if q.name.startswith(("salju_", "es_gantung"))]; L0 = {q.name: q.matrix_basis.copy() for q in PT}; TM = [q for q in PT if "tanah" in q.name or "gundukan" in q.name]; HS = HujanSalju(((-6, 2.0, 0), (7, 13, 7)), 1400); TT = _tetes([(x, 2.42, 2.74) for x in np.linspace(-2.5, 2.5, 16)], 70); LS = [q for q in PT if q.name.startswith("salju_atap") and abs(L0[q.name].translation.x) < .5 and 0 < L0[q.name].translation.y < 2.4]
    lh = lampu((-1.8, 8.0, 3.2), (0, 5.0, .8), 40, 1.6, "#FFE9BE"); CP = SemburSalju([(115.02, V((.015, 7.12, .07)), (0, .2, .7), 1.5, 130), (115.02, V((.05, 7.18, .07)), (-.2, .1, .8), 1.2, 90), (115.60, V((.225, 7.22, .07)), (0, .2, .7), 1.4, 120)], (.003, .013), .8, warna=bahan("cipratan-lumpur", "#5C4029", .2, Coat_Weight=1)); LJ = SemburSalju([(112.98 + .02 * i, (-2.2 + .45 * i, 3.35, .10), (0, .5, .6), 1.8, 90) for i in range(11)], (.005, .028), .8)
    S = [(107.2, (28, 24), 9.0, (.4, 7.6, 1.25), (.1, 8.2, 1.35), (.35, -4.0, 5.2), (.35, -4.0, 6.6), lambda v: V((0, -8, 6)), (0, 0)), (111.02, (27, 30), 5.0, (-.95, 9.0, 1.05), (-.55, 8.3, 1.15), (.05, 5.0, 1.12), (.05, 5.0, 1.10), lambda v: V((0, 5.1, 1.1)), (-3, 0)), (112.62, (24, 27), 5.0, (1.6, 6.8, 1.0), (1.2, 6.0, .85), (.10, 2.2, 1.75), (.10, 2.4, 1.25), lambda v: V((0, 2.6, 1.6)), (4, -2)), (114.55, (30, 34), 3.6, (-.60, 8.75, .30), (-.30, 8.60, .36), (.16, 6.9, .30), (.10, 7.0, .46), lambda v: V((.2, 7.0, .3)), (-4, 3))]; kam, pot, k = syuting(T0, T1, S, isi=1.2, getar=[(113.0, .03, .3)])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; b = halus(110.15, 111.0, v); q = 1 - halus(110.1, 111.2, v); cuaca(ml, q, ("#3F9BE0", "#CFEAF7", .85, 3.0 + 1.6 * halus(112.6, 114.2, v), "#FFE3B0"), ("#5E7390", "#A9B8CA", .52, .9, "#DDE8FF")); AW.perbarui(v, b); HS.perbarui(v, m, max(0, 1 - 1.3 * halus(108.5, 110.4, v))); s = 1 - halus(112.4, 114.3, v); st(s if v < 112.62 else s * .8); SY.scale = [.6 + .4 * b + .03 * math.sin(v * 6)] * 3; SY.hide_render = v < 110.05; ml.rotation_euler = [math.radians(e) for e in ((52, 0, 208) if v >= 111.02 else (50, 0, 32))]
        for i, c in enumerate(SN): a = 2 * PI * i / 14 + v * .25; r = 4.6 + .35 * math.sin(v * 5 + i); d = (V(SY.location) - V((.4, 8, 1.3))).normalized(); M = d.to_track_quat("Y", "Z").to_matrix().to_4x4(); c.matrix_world = T(SY.location) @ M @ R(math.degrees(a), "Y") @ T((0, 0, r * b)); c.hide_render = b < .3
        ts = halus(111.4, 114.5, v)
        for c in PT:
            if c in TM: c.matrix_basis = T((0, 0, -.19 * halus(111.0, 114.4, v))) @ L0[c.name]; c.hide_render = v > 114.5
            elif c in LS: u = max(0, v - 112.62); g = min(1.05, 1.5 * u * u); c.matrix_basis = T((0, .891 * g * 1.0 + .9 * max(0, u - .30), -.454 * g - 6.0 * max(0, u - .30) ** 2)) @ L0[c.name]; c.hide_render = u > .52 or (v > 114.5)
            else: c.matrix_basis = L0[c.name] @ T((0, 0, -.11 * ts)); c.hide_render = v > 114.5
        TT(v, halus(110.8, 112.2, v)); LJ.perbarui(v); CP.perbarui(v)
        if v < 114.55:
            A = V((0, 5.0, .06)); P = T(A) @ R(180 if v >= 111.02 else 0, "Z"); u = halus(111.5, 111.8, v); hp = .10 * abs(math.sin((v - 111.7) * 6.5)) * (v > 111.7); far = v > 112.62; A2 = V((.82, 4.5, .06)) if far else A; P2 = T(A2) @ R(180 + (-14 if far else 0), "Z"); o.atur(A2 + V((0, 0, hp if not far else 0)), 180 + (-14 if far else 0) if v >= 111.02 else 0, wajah=rupa(v, (107, "ngeri"), (110.4, "kaget"), (111.4, "tawa"), (112.7, "kaget"), (113.6, "senyum")), kepala=(-12 * (v < 111.02) - 6, 0, 0), kiri=campur_titik(P2 @ V((.12, -.21, .76)), P2 @ V((0.40, -0.14, 1.09)), u if not far else 0), kanan=campur_titik(P2 @ V((-.12, -.22, .70)), P2 @ V((-0.40, -0.14, 1.09)), u if not far else 0), genggam=.3, kedip=kedip(v, 108.7, 111.3, 112.2, 113.9))
            for w, x, y, a, i in ((an, -.85, 5.6, 172, 0), (ib, .85, 4.4, 186, 1)): p = V((x, y, .06 + .08 * abs(math.sin(v * 6 + i)) * (111.6 < v < 112.62))) if v < 112.62 else V((-.72 - .7 * i, 4.9 + .3 * i, .06)); aa = a if v >= 111.02 else a - 180; M = T(p) @ R(aa, "Z") @ Matrix.Scale(w.skala, 4); w.atur(p, aa, wajah="ngeri" if v < 110.4 else "tawa", kepala=(-10 if v < 111.02 else -4, 0, 0), kiri=campur_titik(M @ V((.12, -.21, .74)), M @ V((.40, -.14, 1.08)), halus(111.4, 111.65, v)), kanan=campur_titik(M @ V((-.12, -.22, .70)), M @ V((-.40, -.14, 1.08)), halus(111.4, 111.65, v)))
        else:                                                                                             # kaki hero menginjak lumpur
            u1, u2 = halus(114.70, 115.02, v), halus(115.28, 115.60, v); ll = .13 * math.sin(PI * u1) + .13 * math.sin(PI * u2); fL, fR = 6.72 + .38 * u1, 6.88 + .32 * u2; A = V((.12, (fL + fR) / 2, .040)); o.atur(A, 180, wajah=rupa(v, (114, "senyum"), (115.1, "datar")), kepala=(16, 0, 0), lirik=(0, -.6), kiri=T(A) @ R(180, "Z") @ V((.30, -.14, .62)), kanan=T(A) @ R(180, "Z") @ V((-.30, -.14, .62)), kaki_kiri=(0, A.y - fL, .13 * math.sin(PI * u1)), kaki_kanan=(0, A.y - fR, .13 * math.sin(PI * u2)), kedip=kedip(v, 115.9))
            for iw, w in enumerate((an, ib)): w.atur((70 + 2 * iw + 0 * 1, -30, 0), 0)
    pada.periksa = cek(T0, pot, [o], **CR, lompat=[(111.0, 112.7)]); pada.periksa["boleh"] += [("sandal", "lumpur"), ("sol", "lumpur"), ("telapak", "lumpur"), ("alas", "lumpur"), ("tungkai", "lumpur"), ("sandal", "tanah"), ("sol", "tanah"), ("telapak", "tanah")]; return pada, T1 - T0


def _baju(warna, nama, induk=None, celana=False):
    """Pakaian basah yang menggantung dan berkibar. Kembalikan fungsi atur(M, v, kuat)."""
    if not celana: P = [(-.13, 0), (.13, 0), (.30, -.10), (.245, -.22), (.17, -.17), (.17, -.50), (-.17, -.50), (-.17, -.17), (-.245, -.22), (-.30, -.10)]
    else: P = [(-.15, 0), (.15, 0), (.18, -.55), (.04, -.55), (0, -.20), (-.04, -.55), (-.18, -.55)]
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in P]); bmesh.ops.triangulate(bm, faces=[f]); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=5, use_grid_fill=True); bm.normal_update(); o = dari_bm(nama, bm, warna, mulus=True); s = o.modifiers.new("t", "SOLIDIFY"); s.thickness, s.offset = .022, 0; dt = np.array([q.co[:] for q in o.data.vertices])
    if "pola" not in o.data.attributes: w = o.data.attributes.new("pola", "FLOAT_VECTOR", "POINT"); w.data.foreach_set("vector", np.stack([dt[:, 0], dt[:, 2], dt[:, 0] * 0], -1).astype(np.float32).ravel())
    def atur(M, v, kuat=1.0): q = dt.copy(); g = -q[:, 2]; q[:, 1] += kuat * g * (.16 * np.sin(4.5 * v - 5 * g + 3 * q[:, 0]) + .10); q[:, 0] += .03 * kuat * g * np.sin(3.1 * v + 6 * g); o.data.vertices.foreach_set("co", q.astype(np.float32).ravel()); o.data.update(); o.matrix_world = M
    atur.o = o; return atur


def jemur(T0=116.5, T1=129.0):
    """Satu baju baru digantung, tetangga menunjuk langit mendung, dan hero menyambar jemurannya."""
    from baju import bahan_batik
    h = rumahku(kipas=False, salju_=False); ml = pagi(); h.buka(1); h.jari(0); _lumpur(h); o = hero(); ib, an = berjaket("kebaya2"), berjaket("sekolah"); KY = bahan("tiang-jemur", "#A8703F", .6, "#8A5830", 6, .1); [setattr(tabung((x, 5.4, 0), (x, 5.4, 1.38), .035, KY, seg=16), "name", "jemuran_tiang") for x in (-1.55, 1.75)]; TL = tali([(-1.55, 5.4, 1.31), (.12, 5.4, 1.25), (1.75, 5.4, 1.31)], .009, bahan("tali-jemur", "#2E86C9", .6)); TL.name = "jemuran_tali"; rumah_warga("hijau", (7.0, 6.4, 0), 4.4, 90, 3, 1)
    B1 = _baju(bahan_pola("kaos-jemur", "#E4572E", "#FFF3DC", .09, .35), "baju_jemur"); JP = [bola((0, 0, -9), .022, bahan("jepitan", "#F2C14E", .4), (.7, 1.2, 1.7), seg=12) for _ in range(2)]; [setattr(q, "name", "jemuran_jepit") for q in JP]; EM = kosong("jemuran_ember"); E = bahan("ember-hijau", "#43A85B", .3, Coat_Weight=.5); tabung((0, 0, 0), (0, 0, .26), .19, E, EM, 40, r2=.26).name = "jemuran_ember_"; rn = random.Random(3); [setattr(bola((rn.uniform(-.12, .12), rn.uniform(-.12, .12), .27 + rn.uniform(0, .05)), .11, bahan("cucian" + w, w, .8), (1.1, 1, .6), EM, 18), "name", "jemuran_cucian") for w in ("#2F7FD1", "#F2C14E", "#E8E4DA", "#D9417A", "#5B6FB8")]; EM.location = (-.62, 5.55, .055)
    AW = Awan((2, 27, 15), 16, (15, 3, 3.2), "#5F6E84", 6); HS = HujanSalju(((-6, 2.0, 0), (7, 13, 7)), 1800, angin=(.6, -.2)); TT = _tetes([(x, 2.42, 2.74) for x in np.linspace(-2.5, 2.5, 12)], 26); lj = lampu((JX + .5, 3.3, 1.75), (JX, 1.4, 1.1), 0, .9, "#FFF0D2"); G0 = V((.12, 5.4, 1.25)); EL = V((-.36, 6.04, .055)); XT = V((2.05, 6.25, .055)); V0 = 3.0; lampu((-1.6, 8.4, 3.0), (0, 5.6, .9), 46, 1.6, "#FFF0D2"); CP = SemburSalju([(125.62 + .155 * i, (.42 - .9 * 0 + (.12 if i % 2 else -.12) + 0, 5.7 - V0 * (.155 * i) * 0, .04), (0, .4, .8), 1.3, 10) for i in range(2)], (.006, .020), .6, warna=bahan("cipratan-lumpur", "#5C4029", .2, Coat_Weight=1)); lt = lambda v: 1.45 * max(0, v - 125.62) ** 1.1; WJ = V((-.36, 5.62, .055))
    LR = lambda v: V((-.36 + .12 * lt(v), 5.62 - lt(v), .055)); SB = SemburSalju([(125.7 + .16 * i, LR(125.7 + .16 * i) + V((0, 0, .03)), (0, .7, .8), 1.4, 12) for i in range(9)], (.006, .024), .6, warna=bahan("cipratan-lumpur", "#5C4029", .2, Coat_Weight=1))
    S = [(116.5, (24, 27), 7.0, (1.1, 11.2, 1.35), (.65, 9.9, 1.25), (-.05, 4.6, 1.05), (.0, 5.0, 1.02), lambda v: V((0, 5.8, 1)), (2, 0)), (119.95, (29, 32), 4.5, (.45, 8.7, 1.15), (.25, 8.4, 1.12), (-.08, 5.6, 1.08), (-.08, 5.6, 1.10), lambda v: V((0, 5.8, 1.1)), (-2, 0)), (121.85, (19, 21), 5.0, (.95, 8.10, 1.02), (1.05, 7.95, .98), (2.12, 6.2, 1.00), (2.12, 6.2, 1.04), lambda v: XT + V((0, 0, 1)), (3, -2)), (123.02, (22, 20), 9.0, (.3, 4.2, 1.1), (.3, 4.4, 1.0), (.9, 14, 5.2), (1.4, 14, 6.0), lambda v: V((1, 16, 7)), (0, 3)), (124.1, (36, 42), 3.6, (-.55, 7.85, 1.18), (-.44, 7.55, 1.18), (-.33, 5.7, 1.14), (-.33, 5.7, 1.18), lambda v: o.MK.translation, (0, 0)), (125.08, (23, 20), 6.0, (.75, 2.66, .74), (.62, 2.62, .82), lambda v: LR(v) + V((.15, 0, 1.02)), lambda v: LR(v) + V((.12, 0, 1.06)), lambda v: LR(v) + V((0, 0, 1)), (-3, 4)), (127.12, (40, 52), 4.0, (.30, 5.35, 1.12), (.33, 5.0, 1.14), (.35, 1.8, 1.16), (.35, 1.8, 1.20), lambda v: o.depan_muka(), (0, 0))]; kam, pot, k = syuting(T0, T1, S, isi=1.4, getar=[(125.15, .02, .25)])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; q = halus(121.9, 123.9, v); cuaca(ml, q, ("#3F9BE0", "#CFEAF7", 1.0, 5.0, "#FFE3B0"), ("#5E7390", "#A9B8CA", .60, 1.1, "#DDE8FF")); AW.perbarui(v, 1.35 * (1 - halus(121.6, 123.8, v))); ml.rotation_euler = [math.radians(e) for e in (52, 0, 208)]; HS.perbarui(v, m, .7 * halus(123.4, 124.6, v)); TT(v, .8 if v < 127.12 else .15); lj.data.energy = 26 * (v >= 127.12); SB.perbarui(v); EM.location = EL; angin = .5 + 1.0 * halus(122.5, 124, v)
        gt = halus(120.62, 121.30, v); amb = v >= 125.15; P = T(WJ) @ R(180, "Z"); pg = lambda z=0: V((.10, 5.62, 1.02 + .46 * gt)); jp = v > 121.34 and not amb
        for i, j in enumerate(JP): j.location = G0 + V(((-.10, .10)[i], .0, .0)) if jp else (0, 0, -9)
        X = T(XT) @ R(196, "Z"); kc = halus(121.95, 122.2, v); ib.atur(XT + V((0, 0, .05 * abs(math.sin(v * 9)) * (122.0 < v < 123.0))), 196, wajah=rupa(v, (116, "senyum"), (121.95, "kaget")), kepala=(-8 * kc, 22 * kc * math.sin(v * 3) * .4, 0), kiri=campur_titik(X @ V((.28, -.12, .56)), X @ V((.12, -.26, .98)), kc), kanan=campur_titik(X @ V((-.28, -.12, .56)), X @ V((-0.40, -0.12, 1.09 + .02 * math.sin(v * 20))), kc), genggam=(.3, .3 + 1.7 * kc), kedip=kedip(v, 122.7)); an.atur((60 + 2 * 2, -30, 0), 0)
        if v < 119.95:                                                                                    # keluar rumah dengan ember
            u = v - 116.5; J = pada.J; dt = V((0, 0, 0)); lp, ar, kk, kn, nk, ay = J.di(v); A = V((lp.x, lp.y, .055 + nk)); M = T(A) @ R(ar, "Z"); q1, q2 = halus(118.42, 118.62, v), halus(118.66, 118.98, v); hd = lambda s: M @ campur_titik(campur_titik(V((s * .22, -.32, .50)), V((s * .24, -.36, .34)), q1), V((s * .37, -.10, 1.06)), q2); EM.location = M @ V((0, -.42, .36 * (1 - q1))); o.atur(A, ar, wajah="senyum", miring=3 + 16 * q1 * (1 - q2), kepala=(-6, 0, 5 * math.sin(v * 3)), kiri=hd(1), kanan=hd(-1), kaki_kiri=kk, kaki_kanan=kn, jongkok=turun_pinggul(kk, kn), genggam=.3, kedip=kedip(v, 117.6, 119.3)); B1(T((0, 0, -9)), v)
        elif v < 125.08:
            nn = halus(121.40, 121.62, v); tl = halus(122.15, 122.4, v); kg = halus(124.2, 124.34, v); a = pg(); B1(T(G0 if gt >= 1 else V((.12, 5.54 - .14 * gt, .92 + .33 * gt))) @ R(180, "Z"), v, angin * (.3 + .7 * gt)); ad = lambda s: V((-.01, 5.62 - .14 * gt, .86 + .31 * gt)) if s < 0 else V((-.04, 5.66 - .08 * gt, .80 + .28 * gt)); AG_ = 100; PA = T(WJ) @ R(AG_, "Z")
            if v < 121.85: o.atur(WJ + V((0, 0, .05 * math.sin(PI * nn))), AG_ + 80 * nn, wajah=rupa(v, (119, "senyum")), kepala=(-12 * (1 - nn), 0, 4 * math.sin(v * 3)), kiri=campur_titik(ad(1), P @ V((.30, -.14, .60)), nn) + V((0, .20, -.22)) * math.sin(PI * nn), kanan=campur_titik(ad(-1), P @ V((-.30, -.14, .60)), nn), genggam=.5, kedip=kedip(v, 120.4, 121.6))
            else: o.atur(WJ, 180, wajah=rupa(v, (121, "senyum"), (122.2, "bingung"), (124.22, "kaget"), lama=.08), kepala=(-14 * tl * (1 - kg), -26 * tl * (1 - kg), 0), lirik=(-.4 * tl * (1 - kg), .4 * tl * (1 - kg)), kiri=P @ V((.30, -.14, .60 + .2 * kg)), kanan=P @ V((-.30, -.14, .60 + .2 * kg)), genggam=.3, kedip=kedip(v, 123.0, 124.85))
        elif v < 127.12:                                                                                  # sambar lalu lari
            A = LR(v); u = v - 125.08; ar = 14 * (1 - halus(125.5, 125.7, v)); M = T(A) @ R(ar, "Z"); sb = halus(125.10, 125.30, v); tq = halus(125.30, 125.52, v); tk = campur_titik(V((.12, 5.40, 1.15)), M @ V((0, -.30, .74)), tq); B1(T(G0 if v < 125.24 else tk + V((0, -.03, .10))) @ R(ar + 180, "Z"), v, 1.0 if v < 125.24 else 2.2); kr = campur_titik(campur_titik(M @ V((.30, -.14, .7)), V((.03, 5.46, 1.13)), sb), M @ V((.10, -.34, .74)), tq); kn_ = campur_titik(campur_titik(M @ V((-.30, -.14, .7)), V((-.20, 5.32, 1.02)), sb), M @ V((-.10, -.34, .72)), tq)
            if v < 125.62: o.atur(A + V((0, 0, .07 * math.sin(PI * min(1, max(0, (v - 125.42) / .2))))), ar, wajah="ngeri", kepala=(-6, 0, 0), kiri=kr, kanan=kn_, genggam=.8)
            else: rl = halus(125.62, 125.86, v); f = (v - 125.62) * 2.5; berjalan(o, A + V((0, 0, .05 * rl * abs(math.sin(2 * PI * f)))), ar, f, 2.2 * rl, 1.3, .02 + .22 * rl, wajah="ngeri", kiri=kr, kanan=kn_, genggam=.8, kepala=(-4, 0, 6 * math.sin(v * 14)))
        else:                                                                                             # di balik jendela, memeluk jemuran
            A = V((.35, 1.36, 0)); P = T(A) @ R(180, "Z"); sg = math.sin(v * 1.6); o.atur(A, 180, wajah=rupa(v, (127, "datar"), (128.5, "senyum")), miring=6, kepala=(3 * math.sin((v - 127.3) * 7) * (127.3 < v < 127.8), 9 * math.sin((v - 127.3) * 10) * (127.25 < v < 127.8), 6 * halus(128.0, 128.3, v)), lirik=(0, .5 * (128.0 < v < 128.5)), kiri=P @ V((.13, -.35, .86)), kanan=P @ V((-.13, -.35, .83)), genggam=.6, kedip=kedip(v, 127.75, 128.75)); B1(P @ T((0, -.30, .985)) @ R(6 * sg, "Y"), v, .25)
    J = Jalur((116.5, .75, 3.1, 180), (118.4, -.36, 5.62, 180), (120.0, -.36, 5.62, 180), p=.22); pada.J = J
    pada.periksa = cek(T0, pot, [o, ib], wajah=[(124.3, 125.05, o), (127.2, 128.95, o)], **CR, lompat=[(121.3, 121.9), (125.3, 127.12)]); pada.periksa["abaikan"] += ["maket"]; pada.periksa["boleh"] += [("tangan", "baju"), ("lengan", "baju"), ("torso", "baju"), ("tangan", "jemuran"), ("lengan", "jemuran"), ("torso", "jemuran"), ("sandal", "lumpur"), ("sol", "lumpur"), ("telapak", "lumpur"), ("sandal", "genangan"), ("sol", "genangan"), ("telapak", "genangan")]; return pada, T1 - T0


def tutup(T0=129.0, T1=135.0):
    """Hero dan warga menatap penonton; satu butir salju mendarat di hidungnya."""
    h = rumahku(kipas=False); pagi(); h.buka(1); h.jari(0); selimuti(1.0, ("ubin", "nat", "plafon", "seprai", "bantal")); o = hero(); W = [(berjaket("kebaya2"), -.44, 4.55, 172, "senyum"), (berjaket("sekolah"), -.62, 6.05, 172, "tawa"), (berjaket("kebaya"), .92, 5.25, 194, "tawa"), (berjaket("peci"), .50, 4.40, 186, "senyum"), (berjaket("lurik"), -1.22, 4.95, 164, "senyum")]; HS, NP = HujanSalju(((-6, 2.0, 0), (7, 13, 7)), 2600, angin=(.2, .05)), Napas(); BT = bola((0, 0, -9), .022, bahan("salju-butir", "#FFFFFF", .8), seg=16); BT.name = "debu_butir"; lampu((-1.7, 8.6, 2.8), (0, 5.8, 1), 50, 1.5, "#FFF0D8"); A = V((.05, 5.9, .06)); P = T(A) @ R(180, "Z")
    S = [(129.0, (33, 36), 4.0, (.30, 8.95, 1.22), (.10, 8.6, 1.20), (.04, 5.9, 1.06), (.04, 5.9, 1.08), lambda v: o.depan_muka(), (0, 0)), (131.95, (30, 25), 6.0, (-.35, 9.2, 1.20), (.0, 9.9, 1.42), (.04, 5.6, 1.00), (.04, 5.2, 1.20), lambda v: o.MK.translation, (-3, 0))]; kam, pot, k = syuting(T0, T1, S, isi=1.6)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); n = o.MK @ V((0, -.285, -.02)); BT.location = campur_titik(n + V((.10, .25, 1.0)), n, halus(130.1, 131.25, v)) if 130.1 < v < 131.9 else (0, 0, -9); mj = 131.25 < v < 131.9; tj = halus(132.05, 132.3, v) * (1 - halus(133.6, 133.85, v)); bw = halus(134.0, 134.25, v); gy = .05 * math.sin(v * 7)
        o.atur(A, 180, wajah=rupa(v, (129, "senyum"), (131.3, "kaget"), (131.95, "senyum"), (133.9, "tawa")), kepala=(-3 + 5 * mj, 0, 5 * math.sin(v * 1.8)), lirik=(0, -.35 * mj), kiri=campur_titik(P @ V((.30, -.14, .60)), P @ V((0.40, -0.18, 1.06 + gy)), bw), kanan=campur_titik(campur_titik(P @ V((-.30, -.14, .60)), P @ V((-.20, -.46, .94)), tj), P @ V((-.10, -.36, .60 + .05 * math.sin(v * 12))), bw), genggam=(.3, .3 + 1.7 * max(tj, bw)), kedip=kedip(v, 129.8, 131.1, 132.9, 134.5))
        for i, (w, x, y, a, e) in enumerate(W): p = V((x, y, .06 + .05 * abs(math.sin(v * 5 + i)) * (v > 134.0))); M = T(p) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); u = bw * (i % 2 == 0); w.atur(p, a, wajah=e, kepala=(-2, 0, 4 * math.sin(v * 1.5 + i)), kiri=campur_titik(M @ V((.12, -.21, .74)), M @ V((0.40, -0.12, 1.09 + gy)), u), kanan=M @ V((-.12, -.22, .70)), genggam=.3, kedip=kedip(v, 129.6 + .4 * i, 132.6 + .3 * i))
        NP.perbarui(v, o.MK @ V((0, -.27, -.13)), o.MK.to_3x3() @ V((0, -1, .12)), m, (129.3, 130.6, 132.4, 133.7), 1.1, .7)
    pada.periksa = cek(T0, pot, [o], wajah=[(129.05, 134.9, o)], **SALJU); return pada, T1 - T0

"""Detik 85,9 sampai 130,35: alun-alun, hitung mundur, langit mekar, drone 2027, dan jagung yang terlupakan."""
from adegan_d import bom, lepas
from tempat import *
AMAN = dict(boleh=[("telapak_tangan", "torso"), ("lengan", "torso"), ("tangan", "sepeda")], muncul=["kembang_api", "umbul", "warga", "konfeti", "drone", "gelembung"], abaikan=["asap", "kembang_api", "lampu", "umbul", "warga", "konfeti", "drone", "sepeda", "diagram"])


class Massa:
    """Kerumunan ringan: patung yang memantul dan bergoyang dengan irama berbeda. sorak 0 = menonton, 1 = melompat."""

    def __init__(s, depan=12, belakang=8, kosongkan=1.05, benih=7):
        rn = random.Random(benih); s.G, J = [], {}
        for nm in ("kantor", "ibu", "anak", "pedagang", "gadis", "kakek", "pelari", "ibu2"):
            for q, pose in enumerate((dict(), dict(kiri=V((.30, -.12, 1.28)), kanan=V((-.30, -.14, 1.30))), dict(kanan=V((-.18, -.30, 1.16))))): o = warga(f"{nm}-{q}"); o.lentur = .92; o.atur((0, 0, 0), 0, kepala=(-15, 0, 0), wajah="tawa", lirik=(0, .6), **pose); J[nm, q] = beku(o)
        K = list(J)
        for sisi, baris in ((1, depan), (-1, belakang)):
            for b in range(baris):
                for i in range(-8, 9):
                    x, y = i * .92 + rn.uniform(-.2, .2) + (.46 if b % 2 else 0), sisi * (1.40 + b * 1.02) + rn.uniform(-.18, .18)
                    if b == 0 and abs(x) < kosongkan: continue
                    n = rn.choice(K); M = T((x, y, 0)) @ R(180 + rn.uniform(-14, 14), "Z") @ Matrix.Scale(rn.uniform(.92, 1.06) * (.78 if n[0] == "anak" else 1), 4); s.G.append((patung(J[n], M, f"warga_{n[0]}"), M, rn.uniform(0, 6.28), rn.uniform(.85, 1.15), b))
        s.J = J

    def perbarui(s, v, sorak=0.0):
        for g, M, f, l, b in s.G: h = sorak * .13 * abs(math.sin(v * 5.2 * l + f)) ** 1.3 + .008 * math.sin(v * 1.6 * l + f); g.matrix_world = T((0, 0, max(0, h))) @ M @ R((1.6 + 2.4 * sorak) * math.sin(v * 2.1 * l + f), "Y")

    def tata(s, kam, k, T0, T1, S, tokoh=V((0, 0, 1.0))):
        """Per potongan kamera, sembunyikan warga yang menghalangi pandangan ke tokoh. Tetap sepanjang potongan, jadi tidak ada yang muncul mendadak."""
        s.H, s.t, s.kini = [], [q[0] for q in S], None
        for i, q in enumerate(S):
            a, z, hs = q[0], S[i + 1][0] if i + 1 < len(S) else T1, set()
            for u in (0, .25, .5, .75, .999):
                kam(a + (z - a) * u); c = k.o.matrix_world.translation.copy(); d = tokoh - c
                for n, (g, M, f, l, b) in enumerate(s.G):
                    p = M.translation
                    if c.y > .5 and c.z < 3 and p.y > .3: hs.add(n); continue
                    if (p.xy - c.xy).length < 1.35 and c.z < 3.3: hs.add(n); continue
                    w = (V((p.x, p.y)) - c.xy).dot(d.xy) / max(1e-6, d.xy.length_squared)
                    if 0 < w < .97 and (c.xy + d.xy * w - p.xy).length < .85 and c.z + d.z * w < 1.85: hs.add(n)
            s.H.append(hs)

    def buka(s, v):
        i = max(j for j, t in enumerate(s.t) if t <= v + 1e-6 or j == 0)
        if i != s.kini:
            s.kini = i
            for n, (g, *_) in enumerate(s.G):
                for c in g.children: c.hide_render = n in s.H[i]


def alun(depan=12, belakang=8, kosongkan=1.05):
    malam(); h = type("A", (), {})(); kotak((0, 6, -.05), (160, 160, .1), bahan_foto("polyhaven:brick_pavement_02", 1.7, warna="#8D8478", campur=.4), tumpul=0).name = "tanah"; h.m = Massa(depan, belakang, kosongkan)
    for s in (-1, 1):
        for i in range(8): g = muat("grab3d:" + ("mixed-use-building", "apartment-building", "corner-shop", "cafe-building")[i % 4], tinggi=(8, 11, 7, 6, 9, 12, 8, 7)[i], putar=90 * s); g.location = (-s * (13.0 + i % 2), -20 + i * 6.5, 0); [setattr(c, "name", "gedung_" + c.name) for c in g.children]
        for y in (-9, 9): taruh("polyhaven:tree_small_02", (s * 8.8, y, 0), 40 * s, "pohon", tinggi=6.5)
        for y in (-17, -10, -3, 4, 11, 18): tabung((s * 7.6, y, 0), (s * 7.6, y, 4.2), .05, bahan("tiang-gelap", "#22252E", .5), seg=12).name = "tiang"; bola((s * 7.6, y, 4.3), .20, nyala("lampu-taman", "#FFD9A0", 10)).name = "lampu_taman"; titik_lampu((s * 7.4, y, 4.0), 110, "#FFC98A", .2)
    for x in (-9, 0, 9): g = muat("grab3d:apartment-building", tinggi=11 + abs(x) / 5, putar=0); g.location = (x, -26, 0); [setattr(c, "name", "gedung_" + c.name) for c in g.children]
    for y in (-13, -8.5, -4, 4, 9, 14): lampu_gantung((-7.6, y, 4.3), (7.6, y + 1.2, 4.3), 24, .9, 10, W5, 8)
    M = bahan("gapura", "#E9E2D2", .5); kotak((0, 24, .6), (4.5, 4.5, 1.2), M).name = "tugu"; tabung((0, 24, 1.2), (0, 24, 10.5), .95, M, r2=.42).name = "tugu"; bola((0, 24, 11.0), .62, nyala("puncak-tugu", "#FFC64A", 5)).name = "lampu_tugu"; lampu((0, 19, 1.0), (0, 24, 7), 900, 1.5, "#FFD9A0")
    h.ld, h.lb = lampu((-2.2, 3.4, 3.2), (0, 0, 1.2), 60, 1.6, "#FFE3C2"), lampu((-2.4, -2.8, 2.8), (0, .2, 1), 60, 1.4, "#FFD9B0"); lampu((2.2, -.8, 2.6), (0, .15, 1.3), 34, .6, "#FFC98A"); h.wd, h.wb = lampu((3.4, 7, 7.5), (0, 0, 1), 0, 3, "#FFFFFF"), lampu((-4, -6, 8), (0, 3, 1), 160, 4, "#FFC9A0"); lampu((0, 7, 7), (0, -5, 1), 360, 5, "#FFC3A0")
    return h


BESAR = [((0, 34, 31), ("#FFE9A8", "#FFC64A"), 17, 340, "inti"), ((-11.5, 36, 24), ("#FF2A1E", "#FF6A3C"), 11, 240, "bola"), ((11.6, 37, 23), ("#39E07C",), 11, 240, "bola"), ((-9.0, 40, 43), ("#4BA8FF", "#BFE4FF"), 12, 230, "inti"), ((9.5, 40, 42), ("#FFC64A",), 14, 200, "jurai")]


def langit_pesta(T0, T1, awal=(), jarak=.42, benih=5, z=(20, 44)):
    """Rangkaian ledakan besar. awal: (detik, nomor BESAR); sesudahnya acak bergantian mengisi langit."""
    B = [Mekar(BESAR[i][0], t0, BESAR[i][1], BESAR[i][2], BESAR[i][3], 3.0, BESAR[i][4], 60 + j, .105, 6 if i == 1 else 8, naik=.85) for j, (t0, i) in enumerate(awal)]; rn = random.Random(benih); v, i = T0, 0; W = Latar.PILIH + (((("#FF2A1E", "#FF8A3C")), "bola"), (("#C08BFF",), "bola"))
    while v < T1: w, j = W[(i * 3 + benih) % 7]; p = (-15 + 30 * ((i * .618 + .13 * benih) % 1), rn.uniform(36, 44), rn.uniform(*z)); B.append(Mekar(p, v, w, rn.uniform(8, 13), 190, 2.7, j, 100 + i + benih * 50, .10, 7, naik=.80)); i += 1; v += jarak * rn.uniform(.7, 1.3)
    return lepas(B)


def tiba(T0=85.9, T1=92.0):
    h = alun(13, 9); o = baju_tema("B"); sp = Sepeda(); P = V((0, 0, .002)); F = langit_pesta(T0 - 1, T1, (), 1.15, 3, (24, 40)); HP = [kotak((0, 0, 0), (.07, .012, .13), nyala("layar-warga", "#BFE0FF", 3.5), tumpul=0) for _ in range(26)]; rn = random.Random(2)
    for q in HP: g = rn.choice([x for x in h.m.G if x[1].translation.y > 2]); q.matrix_world = T(g[1].translation + V((rn.uniform(-.1, .1), .12, 1.62))) @ R(rn.uniform(-8, 8), "Y"); q.name = "lampu_hp"
    # gerobak bakso di tempat terpisah, dengan warga di belakangnya
    X = 60; kotak((X, 0, -.045), (30, 30, .1), bahan_foto("polyhaven:brick_pavement_02", 1.7, warna="#8D8478", campur=.4), tumpul=0).name = "tanah"; K = lambda q, u, m, **k: kotak(V((X, 0, 0)) + V(q), u, m, **k); HJ, KY = bahan("gerobak-hijau", "#2F9E6E", .5), bahan("kayu-lapak", "#9A6B3F", .7, "#7F5530", 6, .1)
    K((0, 0, .50), (1.7, .72, .56), HJ).name = "gerobak"; K((0, 0, .80), (1.8, .80, .05), KY).name = "gerobak"; K((-.52, -.04, 1.10), (.62, .60, .56), bahan("kaca-gerobak", "#CFE9F2", .1, Alpha=.25)).name = "asap_kaca"; bpy.data.materials["kaca-gerobak"].surface_render_method = "BLENDED"
    tulisan("BAKSO", (X, -.372, .57), .27, bahan("cat-kuning", "#FFD23F", .5), tebal=.004, huruf=HURUF).name = "gerobak_tulisan"; [tabung((X + a, b, .8), (X + a, b, 1.95), .022, KY, seg=8) for a in (-.85, .85) for b in (-.36, .36)]; K((0, 0, 1.98), (2.0, 1.1, .06), bahan("terpal-merah", "#E5453C", .8), rot=4, sumbu="X").name = "gerobak"
    [bola((X - .72 + (i % 4) * .13, -.12 + .13 * (i // 4), .88 + .02 * (i % 2)), .062, bahan("bakso", "#B08568", .55), seg=14) for i in range(12)]; [setattr(q, "name", "gerobak_roda") for q in (cincin((X - .5, -.42, .20), .20, .022, bahan("roda", "#1D1F26", .7), normal=(0, 1, 0)), cincin((X + .5, -.42, .20), .20, .022, bahan("roda", "#1D1F26", .7), normal=(0, 1, 0)))]
    PN = V((X + .42, -.06, .83)); tabung(PN, PN + V((0, 0, .22)), .25, bahan("panci", "#C9CED4", .25, Metallic=.9), r2=.27).name = "panci"; ku = kosong("kuah"); ku.location = PN + V((0, 0, .20)); tabung((0, 0, 0), (0, 0, .012), .235, bahan("kuah", "#D99A4E", .12, Coat_Weight=.8), ku).name = "kuah_"; [bola((.14 * math.cos(a), .14 * math.sin(a), .02), .052, bahan("bakso", "#B08568", .55), induk=ku, seg=14) for a in (0, 1.3, 2.7, 4.0, 5.2)]; [bola((.09 * math.cos(a), .09 * math.sin(a), .014), .014, bahan("daun-bawang", "#5FBF4A", .6), induk=ku, seg=8) for a in (.6, 2, 3.3, 4.7, 5.8)]
    sd = kosong("sendok"); tabung((0, 0, 0), (0, 0, .42), .010, bahan("logam", "#C9CED4", .25, Metallic=1.0), sd, 10); bola((0, 0, -.01), .045, bahan("logam", "#C9CED4", .25, Metallic=1.0), (1, 1, .55), induk=sd, seg=16); tb = warga("pedagang"); up = AsapHalus(PN + V((0, 0, .22)), .9, 18, .16, .09, "#FFF1DC", .4); bola((X + .1, -.30, 1.84), .07, nyala("bohlam-lapak", "#FFD08A", 12)).name = "lampu_lapak"; lampu((X + 1.2, -2.4, 2.4), (X, 0, 1), 60, 1.2, "#FFE0B8"); [patung(h.m.J[n], T((X + x, y, 0)) @ R(a, "Z"), "warga_x") for n, x, y, a in ((("ibu", 0), -1.5, 1.6, 170), (("kakek", 2), 1.5, 1.7, 190), (("gadis", 1), -.4, 2.5, 180), (("pelari", 0), .7, 2.6, 175), (("ibu2", 0), 2.4, 2.6, 180), (("anak", 1), -2.3, 2.7, 180))]
    PT = T((X + .40, .56, .27)); kotak((X + .4, .62, .13), (1.0, .5, .26), KY).name = "pijakan"; lampu_gantung((X - 3, 2.0, 3), (X + 3, 2.2, 3), 10, .4, 6, W5, 5)
    S = [(85.9, (30, 34), 2.8, (.55, 3.6, .95), (.40, 3.2, 1.00), (.12, 0, 1.08), (.10, 0, 1.12), lambda v: o.depan_muka(), (0, 0)),
         (88.10, (24, 19), 8, (.35, -3.4, 1.55), (.0, -11.5, 9.2), (0, 7, 1.7), (0, 10, 3.6), lambda v: V((0, 4, 1)), (0, 0), "halus"),
         (90.02, (34, 38), 3.2, (X - .45, -3.15, 1.62), (X - .15, -2.85, 1.55), (X + .20, .1, 1.24), (X + .26, .1, 1.24), lambda v: campur_titik(tb.MK.translation, PN + V((0, 0, .2)), .5), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=2.2); h.m.tata(kam, k, T0, T1, S); hemat_bayangan([h.ld], 6)
    def pada(t):
        v = round(t + T0, 5); h.m.buka(v); kam(v); m = k.o.matrix_world.translation; F_ = [b.perbarui(v, m) for b in F]; h.m.perbarui(v, .15); sp.g.matrix_world = Matrix.Scale(1, 4); sp._pasang(T((.62, .10, 0)) @ R(168, "Z") @ R(-5, "Y"), standar=True); M = T(P) @ R(180, "Z")
        o.tampil(v < 88.1 or v > 80); o.atur(P, 180, wajah=rupa(v, (85.9, "senyum"), (86.75, "kaget"), (87.7, "tawa")), kepala=(-8, kunci(v, (86.0, -22), (86.7, 18), (87.3, 0)), 0), lirik=kunci(v, (86.0, V((-.4, .3, 0))), (86.6, V((.4, .3, 0))), (87.3, V((0, .5, 0)))).xy, kiri=M @ V((.30, -.08, .50 + .25 * halus(86.75, 86.95, v))), kanan=M @ V((-.30, -.08, .50 + .25 * halus(86.75, 86.95, v))), kedip=kedip(v, 86.4, 87.5))
        a = 5.2 * min(v, 90.95) + (.5 if v > 90.95 else 0); st = V((.12 * math.cos(a), .12 * math.sin(a), 0)); s0 = PN + V((0, 0, .19)) + st; at = halus(90.95, 91.12, v); hd = s0 + V((-.17, .13, .20)); sd.matrix_world = T(s0) @ (hd - s0).to_track_quat("Z", "Y").to_matrix().to_4x4(); ku.rotation_euler.z = 5.2 * min(v, 91) + 1.6 * (1 - math.exp(-2.2 * max(0, v - 91))); up.perbarui(v, m)
        tb.atur(PT.translation, -4, miring=6 - 6 * at, wajah=rupa(v, (90, "senyum"), (90.95, "kaget")), kepala=(12 - 26 * at, 0, 0), lirik=(0, -.6 + 1.3 * at), kanan=s0 + (hd - s0) * 1.0 + V((0, 0, .0)), kiri=PT @ V((.24, -.24, .86)), genggam=(.4, .9), kedip=kedip(v, 90.5))
    pada.periksa = cek(T0, pot, [o], **{**AMAN, "boleh": AMAN["boleh"] + [("tangan", "tabung")]}); return pada, T1 - T0


def jam(T0=92.0, T1=96.75):
    h = alun(6, 9); o = baju_tema("B"); M = R(180, "Z"); F = langit_pesta(T0 - 1, T1, (), 1.2, 6, (24, 40)); g = kosong("jam_tangan"); HT = bahan("jam-hitam", "#1B1D26", .35, Coat_Weight=.5); EM = bahan("emas-jam", "#FFC83D", .25, Metallic=.8)
    cincin((0, 0, 0), .064, .016, bahan("tali-jam", "#20222C", .6), g, (1, 0, 0)).name = "jam_tali"; k_ = tabung((0, 0, .058), (0, 0, .084), .074, EM, g, 40); k_.name = "jam_badan"; tabung((0, 0, .080), (0, 0, .087), .064, HT, g, 40).name = "jam_layar"; TL = tulisan("23:59", (0, .006, .0885), .046, nyala("angka-jam", "#7DFFB2", 3.2), (0, 0, 0), .0008, g, HURUF); TL.name = "jam_angka"; DT = tulisan("45", (0, -.030, .0885), .022, nyala("angka-detik", "#FFD23F", 3), (0, 0, 0), .0006, g, HURUF); DT.name = "jam_detik"
    JR = kosong("jarum", g); jr = kotak((0, .055, .0885), (.004, .012, .002), nyala("jarum-jam", "#FF5A46", 4), induk=JR, tumpul=0); jr.name = "jam_jarum"; c = bpy.data.curves.new("hati", "CURVE"); c.dimensions, c.fill_mode, c.extrude, c.bevel_depth = "2D", "BOTH", .014, .004; s = c.splines.new("POLY"); a = np.linspace(0, 2 * PI, 48, endpoint=False); s.points.add(47); s.use_cyclic_u = True; [setattr(s.points[i], "co", (.0055 * 16 * math.sin(q) ** 3, .0055 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q)), 0, 1)) for i, q in enumerate(a)]; c.materials.append(nyala("hati", "#FF2348", .75)); ht = taut(bpy.data.objects.new("diagram_hati", c)); ht.parent = o.badan
    S = [(92.0, (40, 74), 2.4, (-.15, 1.85, 1.30), (-.06, 1.55, 1.22), lambda v: g.matrix_world.translation + V((0, 0, .10 * (1 - halus(92.3, 93.6, v)))), lambda v: g.matrix_world.translation + V((0, 0, .02)), lambda v: g.matrix_world.translation, (0, 0), "halus"),
         (95.22, (40, 44), 2.6, (.25, 2.35, 1.02), (.15, 2.05, 1.04), (.02, 0, .98), (.02, 0, 1.0), lambda v: o.depan_muka(), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.8); h.m.tata(kam, k, T0, T1, S); hemat_bayangan([h.ld], 6); la = lampu((.5, 1.6, 1.9), (0, .3, 1.1), 14, .5, "#FFF0DC"); la.data.use_shadow = False
    def pada(t):
        v = round(t + T0, 5); h.m.buka(v); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in F]; h.m.perbarui(v, .1); dk = [95.45, 95.85, 96.25, 96.6]; db = sum(math.exp(-9 * (v - q)) for q in dk if v >= q); an = v < 95.22
        kr = M @ (V((-.10, -.35, .99 + .004 * math.sin(v * 2.2))) if an else V((.29, -.08, .50))); o.atur((0, 0, 0), 180, wajah=rupa(v, (92, "senyum"), (93.4, "kaget"), (95.2, "ngeri"), lama=.2), kepala=(12 if an else -2, 0, 0), lirik=(0, -.75) if an else (0, .1), kiri=kr, kanan=M @ (V((-.27, -.10, .56)) if an else V((-.15, -.215, .765))), gepeng=-.035 * db, kedip=kedip(v, 92.9, 94.6, 96.0), siku=(1, .25, -.5) if an else (.8, .5, -.3))
        L = o.lengan[1].o.data.vertices; n = o.N; q = [sum((L[r * 20 + j].co for j in range(20)), V((0, 0, 0))) / 20 for r in (n - 5, n - 3)]; ax = (q[1] - q[0]).normalized(); z = (m - q[0]).normalized(); z = (z - ax * z.dot(ax)).normalized(); y = z.cross(ax) ; y = y if y.z > 0 else -y; x = y.cross(z); g.matrix_world = T(q[0]) @ Matrix((x, y, z)).transposed().to_4x4()
        d = 45 + int((v - 92) * 1.0); DT.data.body = str(d) if DT.data.body != str(d) else DT.data.body; JR.rotation_euler.z = -math.radians(6 * (d + min(1, ((v - 92) % 1) / .12) - 1)); ht.matrix_basis = T((.055, -.185, .80)) @ R(90, "X") @ Matrix.Scale(max(.001, (.50 + .34 * db) * halus(95.3, 95.45, v)), 4)
    pada.periksa = cek(T0, pot, [o], wajah=[(95.3, 96.7, o)], **{**AMAN, "abaikan": AMAN["abaikan"] + ["jam"]}); return pada, T1 - T0


def mundur(T0=96.75, T1=101.0):
    h = alun(12, 9); o = baju_tema("B"); M = R(180, "Z"); F = langit_pesta(T0 - 1, 99.2, (), 1.3, 9, (24, 40)); HK = (98.36, 99.26, 100.26); AK = [tulisan(a, (0, -.6, 2.42), 1.05, nyala("angka-mundur" + a, w, 2.4), (90, 0, 180), .06, huruf=HURUF) for a, w in (("3", "#FF5A46"), ("2", "#FFD23F"), ("1", "#6FE08A"))]; [setattr(q, "name", "diagram_angka") for q in AK]
    S = [(96.75, (22, 24), 6, (1.8, -5.2, 2.6), (.9, -4.2, 2.2), (0, 5, 1.9), (0, 5, 2.0), lambda v: o.MK.translation, (0, 0), "halus"),
         (98.28, (24, 25), 3.2, (.30, 3.9, .95), (.25, 3.7, .98), (0, 0, 1.62), (0, 0, 1.64), lambda v: o.depan_muka(), (0, 0)), (99.18, (28, 29), 3.0, (-.25, 3.6, .95), (-.20, 3.4, .98), (0, 0, 1.62), (0, 0, 1.64), lambda v: o.depan_muka(), (0, 3)), (100.18, (31, 33), 2.8, (.10, 3.4, .92), (.05, 3.0, .96), (0, 0, 1.62), (0, 0, 1.66), lambda v: o.depan_muka(), (0, -3), "masuk")]
    kam, pot, k = syuting(T0, T1, S, isi=2.2, getar=[(q, .03, .25) for q in HK]); h.m.tata(kam, k, T0, T1, S); hemat_bayangan([h.ld], 6)
    def pada(t):
        v = round(t + T0, 5); h.m.buka(v); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in F]; pk = max([math.sin(PI * min(1, max(0, (v - q + .04) / .42))) for q in HK]); h.m.perbarui(v, .25 + .5 * pk); up = halus(97.0, 97.3, v)
        for q, a in zip(HK, AK): u = (v - q + .03); a.scale = (muncul(u, 0, .2) * (1 - halus(.70, .86, u)) if u > 0 else .0001,) * 3
        an = lambda x: M @ campur_titik((.30 * x, -.08, .50), (.34 * x, -.14, 1.06 + .20 * pk), up); lc = .10 * pk * (v > 98)
        o.atur((0, 0, lc), 180, wajah=rupa(v, (96, "senyum"), (97.2, "tawa")), kepala=(-8 - 4 * pk, 0, 4 * math.sin(v * 3)), lirik=(0, .5), kiri=an(1), kanan=an(-1), genggam=.3 - .2 * up, gepeng=.03 * (1 - pk) * (v > 98.3) - .02 * pk, kedip=kedip(v, 97.6, 99.9), kaki_kiri=(0, .01, .06 * pk * (v > 98)), kaki_kanan=(0, -.02, .05 * pk * (v > 98)))
    pada.periksa = cek(T0, pot, [o], wajah=[(98.4, 100.9, o)], lompat=[(98, 101)], **AMAN); return pada, T1 - T0


def mekar(T0=101.0, T1=111.2):
    h = alun(12, 8); o = baju_tema("B"); M = R(180, "Z"); F = langit_pesta(106.2, T1, ((101.12, 0), (102.1, 4), (103.42, 1), (104.16, 2), (104.96, 3), (105.58, 4)), .20, 4); F += lepas([Mekar(BESAR[0][0], t0, w, 17, 330, 3.0, "inti", 90 + i, .11, 8, naik=.8) for i, (t0, w) in enumerate(((108.55, ("#FFE9A8", "#FFC64A")), (109.5, ("#5BD6FF", "#FFFFFF")), (110.42, ("#FF7FD0", "#FFE0F4"))))]); A = AsapLangit([(-6, 46, 26), (5, 47, 31), (0, 48, 20), (-12, 48, 18), (12, 48, 19), (1, 48, 42)], "#8C7FB0", 8.5, .075)
    W = [(101.12, "#FFD98A"), (102.1, "#FFC64A"), (103.42, "#FF3B2E"), (104.16, "#39E07C"), (104.96, "#4BA8FF"), (105.58, "#FFC64A"), (106.3, "#FF7FD0"), (106.9, "#8CE0FF"), (107.5, "#FFD36B"), (108.55, "#FFE0A0"), (109.5, "#7FDCFF"), (110.42, "#FF9ADB")]; BM = (101.2, 108.62, 109.57, 110.49)
    S = [(101.0, (17, 17), 5.6, (.25, -3.15, .62), (.10, -3.45, .60), (0, 6, 4.6), (0, 6, 5.3), lambda v: o.MK.translation, (0, 0)),
         (103.34, (20, 16), 8, (0, -4.6, 1.15), (0, -5.6, 1.05), (0, 6, 5.0), (0, 6, 6.3), lambda v: V((0, 0, 1.2)), (0, 0), "halus"),
         (108.18, (34, 39), 2.4, (.42, 2.75, .98), (.18, 2.45, 1.02), (.02, 0, 1.28), (.02, 0, 1.30), lambda v: o.depan_muka(), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.8, getar=[(q, .06, .5) for q in BM]); h.m.tata(kam, k, T0, T1, S); hemat_bayangan([h.lb], 6); E0 = h.wb.data.energy; n = [bom([(t0, 1)]) for t0, _ in W]; C = np.array([hx(w) for _, w in W])
    def pada(t):
        v = round(t + T0, 5); h.m.buka(v); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in F]; A.perbarui(v, m); q = np.array([f(v) for f in n]); s = q.sum(); w = (q[:, None] * C).sum(0) / (s + 1e-6) * .7 + .3
        for l, e in ((h.wb, 420), (h.wd, 1100)): l.data.color = tuple(w); l.data.energy = E0 * .5 + e * min(1.5, s)
        h.ld.data.color = tuple(w * .6 + .4); sr = .55 + .3 * math.sin(v); h.m.perbarui(v, sr); dor = sum(math.exp(-6 * (v - a)) * math.sin((v - a) * 42) for a in BM if v > a); lp = abs(math.sin((v - 101) * 5.4)) * halus(101.1, 101.4, v) * (1 - .6 * halus(106, 106.5, v)); g = .06 * math.sin(v * 9)
        o.atur((0, 0, .11 * lp), 180, wajah=rupa(v, (101, "kaget"), (101.7, "tawa"), (108.5, "kaget"), (109.0, "tawa"), (110.42, "kaget"), (110.8, "tawa"), lama=.1), kepala=(-14 + 4 * dor, 5 * math.sin(v * 1.7), 3 * math.sin(v * 2.3)), lirik=(.2 * math.sin(v * 1.3), .65), kiri=M @ V((.405, -.15, 1.12 + g)), kanan=M @ V((-.405, -.15, 1.12 - g)), genggam=.08, gepeng=.04 * dor + .02 * (1 - lp), kedip=kedip(v, 102.6, 109.3), kaki_kiri=(0, .01, .06 * lp), kaki_kanan=(0, -.02, .05 * lp))
    pada.periksa = cek(T0, pot, [o], wajah=[(108.3, 111, o)], lompat=[(101, 111.2)], **AMAN); return pada, T1 - T0


class Drone:
    """Ratusan titik cahaya yang naik lalu menyusun angka 2027."""

    def __init__(s, n=430, pusat=(0, 34, 23), lebar=21, benih=2):
        g = np.random.default_rng(benih); c = bpy.data.curves.new("a", "FONT"); c.body, c.align_x, c.align_y, c.font = "2027", "CENTER", "CENTER", bpy.data.fonts.load(HURUF, check_existing=True); t = taut(bpy.data.objects.new("a", c)); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
        X = np.array([v.co for v in me.vertices]); TR = [tuple(p.vertices) for p in me.polygons]; A = np.array([abs(np.cross(X[t_[1]] - X[t_[0]], X[t_[2]] - X[t_[0]])[2]) if len(t_) >= 3 else 0 for t_ in TR]); Q = []
        while len(Q) < n * 14: i = g.choice(len(TR), 400, p=A / A.sum()); a, b = np.sqrt(g.uniform(size=400)), g.uniform(size=400); T3 = np.array([[X[k] for k in TR[j][:3]] for j in i]); Q += list((1 - a)[:, None] * T3[:, 0] + (a * (1 - b))[:, None] * T3[:, 1] + (a * b)[:, None] * T3[:, 2])
        Q = np.array(Q)[:, :2]; pilih = [0]; d = ((Q - Q[0]) ** 2).sum(1)
        for _ in range(n - 1): j = int(d.argmax()); pilih.append(j); d = np.minimum(d, ((Q - Q[j]) ** 2).sum(1))            # sebaran merata di dalam angka
        Q = Q[pilih]; k = lebar / (Q[:, 0].max() - Q[:, 0].min()); s.b = np.stack([Q[:, 0] * k, 0 * Q[:, 0], Q[:, 1] * k], -1) + np.array(pusat); s.dg = np.clip(((Q[:, 0] - Q[:, 0].min()) / (np.ptp(Q[:, 0]) + 1e-6) * 4).astype(int), 0, 3)
        kol = int(math.sqrt(n * 2.2)); i = np.arange(n); s.a = np.stack([(i % kol - kol / 2) * .55, 24 + (i // kol) * .55 + 0 * i, 0 * i + 2.0], -1).astype(float); u = np.argsort(s.b[:, 0] + g.normal(0, 3, n)); v = np.argsort(s.a[:, 0] + g.normal(0, .5, n)); q = np.empty_like(s.a); q[u] = s.a[v]; s.a = q; s.f = g.uniform(0, 1, n); s.n = n
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); s.V = np.array([w.co for w in bm.verts]); F_ = [tuple(w.index for w in f.verts) for f in bm.faces]; bm.free(); m = len(s.V); me = bpy.data.meshes.new("drone"); me.from_pydata(np.zeros((n * m, 3)).tolist(), [], [tuple(x + i * m for x in f) for i in range(n) for f in F_]); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); s.o = taut(bpy.data.objects.new("drone", me)); s.o.visible_shadow = False

    def perbarui(s, v, naik, jadi, nyala_, kuat=1.0):
        """naik: detik mulai naik; jadi: detik angka terbentuk; nyala_: detik warna emas menyala."""
        u = np.clip((v - naik - .9 * s.f) / (jadi - naik - .9), 0, 1); u = u * u * (3 - 2 * u); tg = (s.a + s.b) / 2 + np.stack([3.0 * np.sin(s.f * 20), 0 * u, 3 + 2 * s.f], -1); P = ((1 - u) ** 2)[:, None] * s.a + (2 * u * (1 - u))[:, None] * tg + (u ** 2)[:, None] * s.b; P += np.stack([np.sin(v * 1.3 + s.f * 40), np.cos(v * 1.1 + s.f * 30), np.sin(v * 1.7 + s.f * 50)], -1) * .05
        e = max(0, min(1, (v - nyala_) / .5)); gl = np.clip((v - nyala_ - .26 * s.dg) / .16, 0, 1) if v > nyala_ else np.zeros(s.n); put, em, bir = np.array(hx("#DDEBFF")), np.array(hx("#FFC02E")), np.array(hx("#7CC4FF")); C = (bir[None] * (1 - u)[:, None] + put[None] * u[:, None]) * (1 - gl)[:, None] + em[None] * gl[:, None]; pl = 1 + .8 * np.exp(-((v - nyala_ - .26 * s.dg - .10) / .14) ** 2); h = np.clip((v - naik + .3 - .3 * s.f) / .3, 0, 1); r = (.115 + .055 * gl) * h * kuat
        s.o.data.vertices.foreach_set("co", (P[:, None] + s.V[None] * r[:, None, None]).astype(np.float32).ravel()); C = np.concatenate([C * (3.6 * pl * (.85 + .15 * np.sin(v * 12 + s.f * 60)))[:, None], np.ones((s.n, 1))], 1); s.o.data.color_attributes["warna"].data.foreach_set("color", np.repeat(C, len(s.V), 0).astype(np.float32).ravel()); s.o.data.update()


def drone(T0=111.2, T1=119.6):
    h = alun(12, 8); o = baju_tema("B"); M = R(180, "Z"); D = Drone(); F = lepas([Mekar(BESAR[i][0], t0, BESAR[i][1], BESAR[i][2], 200, 2.6, BESAR[i][4], i + 4, .1, 7) for t0, i in ((109.9, 4), (110.3, 2), (110.42, 0))]); A = AsapLangit([(-6, 46, 26), (5, 47, 31), (0, 48, 20), (-12, 48, 18), (12, 48, 19)], "#7C7AA8", 8.5, .07); sj = o.tangan
    S = [(111.2, (30, 32), 3.0, (.50, 3.2, .92), (.38, 2.95, .95), (.02, 0, 1.22), (.02, 0, 1.24), lambda v: o.depan_muka(), (0, 0)),
         (112.72, (19, 18), 8, (.2, -4.4, 1.30), (0, -3.6, 1.05), (0, 6, 3.0), (0, 6, 5.0), lambda v: V((0, 0, 1.2)), (0, 0), "halus"),
         (116.62, (23, 25), 9, (0, -3.0, 1.50), (0, -2.4, 1.60), (0, 6, 5.25), (0, 6, 5.35), lambda v: V((0, 30, 20)), (0, 0)),
         (118.45, (42, 46), 2.4, (.10, 2.55, 1.06), (.02, 2.30, 1.08), (0, 0, 1.16), (0, 0, 1.18), lambda v: o.depan_muka(), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=2.0); h.m.tata(kam, k, T0, T1, S); hemat_bayangan([h.lb], 6)
    def pada(t):
        v = round(t + T0, 5); h.m.buka(v); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in F]; A.perbarui(v, m); D.perbarui(v, 112.55, 116.45, 116.78); h.m.perbarui(v, .1); e = halus(116.8, 117.6, v); h.wd.data.color = tuple(np.array(hx("#FFC64A")) * .7 + .3); h.wd.data.energy = 120 + 420 * e; h.ld.data.color = tuple(np.array(hx("#CFE2FF")) * (1 - e) + np.array(hx("#FFD98A")) * e)
        tj = halus(111.45, 111.7, v) * (1 - halus(118.3, 118.45, v)); gt = .012 * math.sin(v * 48) * halus(118.6, 118.7, v) * (1 - halus(119.3, 119.5, v))
        o.atur((0, 0, 0), 180, wajah=rupa(v, (111, "senyum"), (111.4, "bingung"), (112.2, "kaget"), (118.45, "tawa")), kepala=(-12, 0, kunci(v, (111.3, 0), (111.6, 9), (112.6, 4))), lirik=(0, .65), samping=95 * gt, kiri=M @ (V((.29, -.08, .50)) if v < 118.45 else V((.10 + gt, -.225, .74))), kanan=campur_titik(M @ (V((-.29, -.08, .50)) if v < 118.45 else V((-.10 + gt, -.225, .74))), M @ V((-.44, -.15, 1.11)), tj), genggam=(.3 if v < 118.45 else .95, (.3 if v < 118.45 else .95) * (1 - tj) + 2 * tj), kedip=kedip(v, 111.9, 114.2, 118.9))
    pada.periksa = cek(T0, pot, [o], wajah=[(111.3, 112.6, o), (118.5, 119.5, o)], **AMAN); return pada, T1 - T0


def histeris(T0=119.6, T1=130.35):
    h = alun(11, 9); o = baju_tema("B"); M = R(180, "Z"); D = Drone(benih=2); F = langit_pesta(T0 - 1.2, 128.8, (), .52, 11, (30, 46)); KF = Daun(((-3.2, -3.4, .1), (3.2, 3.6, 5.2)), 170, .075, ("#FF5A46", "#FFD23F", "#5BC8FF", "#7BE07B", "#FF7FD0"), (.10, .03), 4); [setattr(q, "name", "konfeti") for q in KF.o]
    GL = kosong("gelembung"); PTH = bahan("gelembung-pikir", "#FFFFFF", .8, Emission_Color="#FFFFFF", Emission_Strength=.55); from hewan_bulat import Jala as _J
    for p, r, q in (((0, 0, 0), .25, (1.25, .22, .92)), ((-.20, 0, .06), .17, (1, .22, 1)), ((.20, 0, .07), .17, (1, .22, 1)), ((0, 0, .15), .17, (1.2, .22, 1)), ((0, 0, -.13), .16, (1.4, .22, .8))): b = bola(p, r, PTH, q, GL); b.name = "gelembung_awan"; garis_tepi(b, .011)
    JG = jagung(Matrix(), .12, 3); JG.parent = GL; JG.matrix_basis = T((.02, -.115, .02)) @ R(52, "Y") @ Matrix.Scale(1.15, 4) @ T((0, 0, -.06)); JG.name = "gelembung_jagung"; BT = [kosong("gelembung_t") for _ in (0, 1)]; [(lambda b: (setattr(b, "name", "gelembung_titik"), garis_tepi(b, .008)))(bola((0, 0, 0), r, PTH, (1, .5, 1), q)) for r, q in zip((.034, .055), BT)]
    S = [(119.6, (25, 23), 4.0, (2.4, 2.2, .60), (-1.6, 2.9, .75), (0, 0, 1.30), (0, 0, 1.36), lambda v: o.MK.translation, (4, -4), "halus"),
         (123.32, (24, 27), 4.0, (.25, 2.9, .48), (.10, 2.6, .55), (0, 0, 1.16), (0, 0, 1.18), lambda v: o.depan_muka(), (0, 0)),
         (126.58, (34, 38), 2.8, (.05, 3.15, 1.12), (.03, 2.85, 1.16), (-.04, 0, 1.46), (-.04, 0, 1.50), lambda v: o.depan_muka(), (0, 0)),
         (128.92, (34, 58), 2.4, (.05, 2.6, 1.10), (.02, 2.2, 1.14), (0, 0, 1.17), (0, 0, 1.17), lambda v: o.depan_muka(), (0, 5), "masuk")]
    kam, pot, k = syuting(T0, T1, S, isi=2.2, getar=[(129.05, .035, .4)]); h.m.tata(kam, k, T0, T1, S); hemat_bayangan([h.ld], 6)
    BG = []                                                                                                # konfeti yang akan menutupi wajah atau terlalu dekat lensa tidak dipakai di bidikan itu
    for a, b in ((119.6, 123.3), (123.32, 126.56)):
        bg = set()
        for v in np.arange(a, b, .05):
            kam(v); KF.perbarui(v); m = np.array(k.o.matrix_world.translation); L = np.array((0, 0, 1.32)) - m; pj = np.linalg.norm(L); L = L / pj; Q = np.array([q.matrix_world.translation for q in KF.o]) - m; s_ = Q @ L; d_ = np.linalg.norm(Q - np.outer(s_, L), axis=1); bg |= set(np.nonzero((s_ > 0) & (s_ < pj + .3) & ((s_ < 1.0) | (d_ < .42 * s_ / pj)))[0].tolist())
        BG.append(bg)
    def pada(t):
        v = round(t + T0, 5); h.m.buka(v); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in F]; D.perbarui(max(v, 118.4), 112.55, 116.45, 116.78); KF.perbarui(v); [setattr(q, "hide_render", v >= 126.58 or i in BG[v >= 123.32]) for i, q in enumerate(KF.o)]; sr = 1 - .65 * halus(123.2, 123.6, v); h.m.perbarui(v, sr); h.wd.data.color = (1, .82, .55); h.wd.data.energy = 330 + 160 * math.sin(v * 5) ** 2
        lp = abs(math.sin((v - 119.6) * 5.6)) if v < 123.32 else 0; g = .05 * math.sin(v * 10); pg = halus(123.4, 123.65, v); pk = halus(126.9, 127.2, v); pn = v >= 128.92; gl = muncul(v, 127.55, .3) * (1 - halus(128.80, 128.9, v)); gm = .012 * math.sin(v * 60) if pn and v < 129.8 else 0
        naik = lambda x: V((.405 * x, -.15, 1.12 + g * x)); pinggang = lambda x: V((.225 * x, -.05, .60)); pipi_ = lambda x: V((.245 * x, -.245, 1.02))
        kr = campur_titik(naik(1), pinggang(1), pg); kn = campur_titik(campur_titik(naik(-1), pinggang(-1), pg), V((-.12, -.262, .93)), pk)
        if pn: kr, kn = pipi_(1), pipi_(-1)
        o.atur((0, 0, .13 * lp), 180, samping=95 * gm, wajah=rupa(v, (119, "tawa"), (123.4, "senyum"), (125.6, "tawa"), (126.5, "senyum"), (127.0, "bingung"), (128.92, "ngeri"), lama=.14), kepala=(kunci(v, (123, -9), (123.6, -4), (126.6, -4), (127.1, -8), (128.9, -8), (129.0, 0)), 0, kunci(v, (126.8, 0), (127.2, 9), (128.8, 9), (128.95, 0)) + 4 * math.sin(v * 6) * (v < 123.3)), lirik=kunci(v, (123, V((0, .5, 0))), (123.6, V((0, 0, 0))), (126.8, V((0, 0, 0))), (127.1, V((.55, .7, 0))), (128.85, V((.55, .7, 0))), (128.95, V((0, 0, 0)))).xy, kiri=M @ kr, kanan=M @ kn, genggam=.1 if pn else (.08 + .72 * pg, .08 + .72 * pg), gepeng=.025 * (1 - lp) * (v < 123.3) - .03 * pg * math.exp(-max(0, v - 123.7) * 5) * math.sin(max(0, v - 123.7) * 16), kedip=kedip(v, 120.8, 124.2, 125.3, 127.4, 128.3), kaki_kiri=(0, .01, .07 * lp), kaki_kanan=(0, -.02, .06 * lp), siku=(1, .55, -.1) if 123.4 < v < 126.6 else (.8, .5, -.3))
        GL.matrix_world = T((-.20, .30, 2.10 + .012 * math.sin(v * 2.4))) @ R(180, "Z") @ Matrix.Scale(max(.0001, gl), 4)
        for i, (b, p) in enumerate(zip(BT, ((-.33, .30, 1.60), (-.37, .30, 1.74)))): b.matrix_world = T(p) @ Matrix.Scale(max(.0001, muncul(v, 127.32 + .1 * i, .2) * (1 - halus(128.80, 128.9, v))), 4)
    pada.periksa = cek(T0, pot, [o], wajah=[(123.5, 130.3, o)], lompat=[(119.6, 123.4)], **{**AMAN, "boleh": AMAN["boleh"] + [("tangan", "muka"), ("jempol", "muka"), ("tangan", "torso")]}); return pada, T1 - T0

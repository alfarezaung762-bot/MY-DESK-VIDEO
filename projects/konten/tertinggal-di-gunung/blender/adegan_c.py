"""Detik 21,8 sampai 45,3: naluri turun mengikuti sungai, tahan, berhenti dan tarik napas, lalu kenapa diam lebih mudah ditemukan."""
from hutan import *
from hutan import _batang, _batu
from pendaki import pendaki_utama, teman
from gaya_jalan import Langkah
from tangan import Isyarat
from adegan_a import AMAN
from adegan_b import TIRAI, _menggenggam


def _tanah_berlapis(x, z, dasar, y0=-1.35, y1=9.0):
    """Potongan gunung dari samping: rumput di atas, muka depannya memperlihatkan lapisan tanah."""
    W = [("#4F6B38", .0), ("#5A4630", .16), ("#7A5C3E", .55), ("#8C7257", 1.3), ("#6E655C", 2.4), ("#55504C", 9)]; K = Tumpukan(); g = np.random.default_rng(3)
    for a in range(len(x) - 1):
        za, zb = z[a], z[a + 1]
        for i in range(len(W) - 1):
            p, q = W[i][1], W[i + 1][1]; r = .05 * math.sin(a * .7 + i * 2); A = [(x[a], y0, max(dasar, za - p - r * (i > 0))), (x[a + 1], y0, max(dasar, zb - p - r * (i > 0))), (x[a + 1], y0, max(dasar, zb - q - .05 * math.sin((a + 1) * .7 + (i + 1) * 2) * (i < 4))), (x[a], y0, max(dasar, za - q - .05 * math.sin(a * .7 + (i + 1) * 2) * (i < 4)))]; K.tambah(A, np.tile(np.array(hx(W[i + 1][0])) * g.uniform(.93, 1.05), (4, 1)))
    m = bahan("tanah-lapis", "#FFFFFF", .95, titik=True, benjol=.4, skala=7); K.jadi("tanah_lapis", m, False); r = Rakit(); Y = np.linspace(y0, y1, 24); X, YY = np.meshgrid(x, Y, indexing="ij"); Z = np.repeat(z[:, None], 24, 1) + .10 * np.clip(YY - .8, 0, 9) ** .8; r.kisi(np.stack([X, YY, Z], -1), (1, 1, 1)); r.jadi("tanah_rumput", [bahan_foto("polyhaven:dirt_floor", 2.0, warna="#5C7A3E", campur=.7)])


def insting(T0=21.8, T1=29.0):
    """Kakinya turun mengikuti garis suara biru, lalu tasnya seperti menariknya balik. Potongan gunung: sungainya putus jadi air terjun."""
    x = np.linspace(-11, 11, 111); JR = 2.35; zp = lambda q: np.where(q < JR, 1.2 - .30 * (q - JR) + .10 * np.sin(q * 1.3), -4.6 + .05 * np.sin(q * 2)); z = zp(x); z[(x > JR - .01) & (x < JR + .22)] = -1.7; B0 = V((60, 0, 0))  # panggung kedua digeser jauh supaya tidak saling terlihat
    h = hutan(benih=13, bebas=((0, 1.6, 2.0), (1.4, 2.0, 1.8), (.4, -1.4, 1.4), (3, 3, 1.4))); cahaya_hutan(); o = pendaki_utama(); TK = TiraiKabut(TIRAI, .17); PD = PakisDekat(((-.95, .5, .8), (1.35, .45, .7))); DB = Debu(((-3, 0, .1), (4, 8, 2.4)), 60); s0 = set(bpy.data.objects)
    _tanah_berlapis(x, z, -7.4); g = np.random.default_rng(5); t = Tumpukan(); b = Tumpukan(); CM = [bentuk_cemara(i) for i in range(2)]
    for i in range(46):
        a = g.uniform(-10.5, 10.5); yy = g.uniform(1.9, 8.5)
        if JR - .8 < a < JR + 1.0: continue
        k_ = g.uniform(.30, .50); zz = float(zp(np.array(a))) + .10 * max(0, yy - .8) ** .8; L = _batang(b, (a, yy, zz), .06, 9 * k_ * .96, g); t.taruh(CM[i % 2], (a, yy, zz - .05), g.uniform(0, 6), k_, 1, L)
    t.jadi("pohon_kecil", bpy.data.materials["daun-hutan"], False); b.jadi("pohon_kecil_batang", bpy.data.materials["batang-hutan"])
    AR_ = bahan("air-potongan", "#38A6E8", .10, "#8FD6FA", 4.0, .4, (.3, 1, 1), Emission_Color=(*hx("#38A6E8"), 1), Emission_Strength=.35); BU = bahan("buih", "#F4FBFF", .5); xs = np.linspace(-11, JR, 80); r = Rakit(); q = np.linspace(-1, 1, 7); r.kisi(np.stack([np.repeat(xs[:, None], 7, 1), -.92 + .42 * q + .10 * np.sin(xs * 1.7)[:, None], zp(xs)[:, None] + .07 - .02 * q ** 2], -1), (1, 1, 1)); r.jadi("tanah_air", [AR_])
    r = Rakit(); u = np.linspace(0, 1, 40); r.kisi(np.stack([np.repeat((JR + .62 * np.sqrt(u))[:, None], 7, 1), -.92 + .42 * q * (1 - .25 * np.sin(u * 3))[:, None], (float(zp(np.array(JR - .01))) + .07 - 5.75 * u ** 1.5)[:, None] + 0 * q], -1), (1, 1, 1)); r.jadi("tanah_airterjun", [AR_]); r = Rakit(); r.kisi(np.stack([(JR + .30 + .62 * np.sqrt(u))[:, None] + (.16 + .26 * u)[:, None] * q, np.full((40, 7), -1.34) - .04 * np.cos(q * 1.5), (float(zp(np.array(JR - .01))) + .05 - 5.75 * u ** 1.5)[:, None] + 0 * q], -1), (1, 1, 1)); r.jadi("tanah_airterjun_muka", [AR_]); kotak((JR + 4.6, .4, -4.60), (8.2, 3.4, .16), AR_, tumpul=.02).name = "tanah_kolam"; BH = [bola((0, 0, 0), .10, BU, seg=12) for _ in range(46)]; [setattr(c, "name", "asap_buih") for c in BH]; fb = g.uniform(0, 1, (46, 4))
    mt_ = [c for c in bpy.data.objects if c not in s0 and c.parent is None]; [setattr(c, "location", c.location + B0) for c in mt_]
    BB = [bahan_nyala(f"sungai{i}", "#3FB7F0", 2.0, 0) for i in range(4)]; RB = [tali([(.5 * math.cos(a), 0, .5 * math.sin(a)) for a in np.linspace(-.75, .75, 25)], .020, m) for m in BB]; [setattr(c, "name", "asap_gema") for c in RB]; [setattr(c, "visible_shadow", False) for c in RB]
    k = Kamera(30, 2.8); lm = lampu((-1.2, -1.4, 2.0), (0, 1.8, 1), 34, 1.3, "#FFF0D8"); C1, C2 = 24.62, 26.14; J, JM = Langkah("menurun"), Langkah("maju"); AH = 62; P0 = V((-.55, 1.35, 0)); dr = J.arah(AH); jl = Lintasan((21.8, 0), (22.8, .25), (24.62, 1.55)); jm = Lintasan((26.14, 0), (28.05, 3.55), (28.5, 3.75, 0), (29.0, 3.75))
    def tapak(d): p = P0 + dr * d; return V((p.x, p.y, float(tinggi_tanah(p.x, p.y)) + .012))
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1.2); PD.perbarui(v); DB.perbarui(v)
        for i, (c, m) in enumerate(zip(RB, BB)):
            u = ((v - 21.8 - .25 * i) / 1.0) % 1.0; c.hide_render = v >= C1
            if v < C1: p = tapak(5.2 - 3.6 * u) + V((0, 0, .72)); w = -dr; Z_ = V((0, 0, 1)); Y_ = Z_.cross(w); c.matrix_world = T(p) @ Matrix((w, Y_, Z_)).transposed().to_4x4() @ Matrix.Scale(.7 + 1.1 * (1 - u), 4); atur_alfa(m, .85 * min(1, u * 6) * min(1, (1 - u) * 5))
        if v < C1: d = jl(v); p = tapak(d); J.atur(o, p, AH, d, wajah="senyum", kepala=(10, -8, 0)); u = (v - T0) / (C1 - T0); q_ = tapak(d + .95 - .25 * u); k.o.data.lens = 28; k.lihat(q_ + V((.55, -1.35, .34 + .10 * u)), p + V((.10, 0, .52 + .10 * u)), p + V((0, 0, .4)), 3)
        elif v < C2: p = tapak(1.62); ta = halus(24.98, 25.16, v); go = math.sin((v - 25.1) * 13) * math.exp(-max(0, v - 25.1) * 2.6) * (v > 25.1); M = T(p) @ R(AH, "Z"); o.atur(p, AH, miring=10 - 26 * ta + 7 * go, kepala=(6 - 4 * ta, -20, 4 * go), wajah=rupa(v, (0, "senyum"), (25.02, "ngeri"), lama=.09), kiri=M @ campur_titik(V((.30, -.14, .60)), V((.46, -.10 - .10 * go, .92 + .10 * go)), ta), kanan=M @ campur_titik(V((-.30, -.14, .60)), V((-.46, -.10 + .10 * go, .92 - .10 * go)), ta), kaki_kiri=(.085, -.23 * (1 - .15 * ta), .13 + .05 * ta + .02 * go), kaki_kanan=(-.085, .02, 0), kedip=kedip(v, 25.7)); u = (v - C1) / (C2 - C1); k.o.data.lens = 27; k.lihat(p + V((1.05, -2.35 + .25 * u, .62)), p + V((.02, 0, .76)), p + V((0, 0, 1)), -4 + 3 * ta)
        else:
            d = jm(v); xx = -2.05 + d; p = B0 + V((xx, -.05, float(zp(np.array(xx))) + .02)); st = halus(28.05, 28.3, v); M = T(p) @ R(90, "Z")
            if v < 28.42: JM.atur(o, p, 90, d, wajah=rupa(v, (0, "senyum"), (28.0, "kaget")), kepala=(4 + 18 * st, 0, 0))
            else: JM.atur(o, p, 90, d, wajah="ngeri", kepala=(24, 0, 0))
            u = halus(27.05, 28.75, v); k.o.data.lens = 30 - 5 * u; k.o.data.dof.aperture_fstop = 8; k.lihat(B0 + V((xx * (1 - u) + 1.9 * u + .9 * (1 - u), -7.6 - 4.6 * u, 2.6 - 1.4 * u)), B0 + V((xx * (1 - u) + 2.2 * u + .55 * (1 - u), 0, 2.05 - 3.35 * u)), p + V((0, 0, 1)), 0)
        for c, f in zip(BH, fb): u = (v * .9 + f[0]) % 1.0; c.hide_render = v < C2; c.location = B0 + V((JR + .55 + (f[1] - .4) * 1.5 * (.4 + u), -.92 + (f[2] - .5) * 1.5, -4.45 + .75 * math.sin(PI * u) * f[3])); c.scale = [.5 + 1.5 * math.sin(PI * u)] * 3
        lm.location = (o.MK.translation + V((-.9, -2.0, .9))) if v < C2 else B0 + V((0, -6, 6)); lm.data.energy = 34 if v < C2 else 500; lm.rotation_euler = (o.MK.translation - lm.location).to_track_quat("-Z", "Y").to_euler()
        if v < C2: k.o.data.dof.aperture_fstop = 2.8
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o], wajah=[(25.1, 26.1, o)], **{**AMAN, "abaikan": [*AMAN["abaikan"], "kaki"]}); return pada, T1 - T0


def berhenti(T0=29.0, T1=36.9):
    """Mondar-mandir panik, lalu satu telapak menapak dan semuanya diam. Duduk di batu, tarik napas, telunjuk menggeleng."""
    hutan(benih=17, bebas=((0, 1.9, 2.1), (0, -1.4, 1.5))); cahaya_hutan(); o = pendaki_utama(); TK = TiraiKabut(TIRAI, .17); PD = PakisDekat(((-1.05, .2, .9), (1.10, .35, .9))); DB = Debu(((-3, 0, .1), (3, 8, 2.4)), 80); DN = Daun(((-3, .2, 0), (3, 7, 3.2)), 18, .055); PF = [bola((0, 0, 0), .06, bahan("debu-tapak", "#B79A72", .95), seg=12) for _ in range(14)]; [setattr(c, "name", "asap_tapak") for c in PF]
    B = Tumpukan(); _batu(B, (0, 2.10, .10), .30, np.random.default_rng(4)); B.jadi("batu_duduk", bpy.data.materials["batu-hutan"]); k = Kamera(30, 2.8); lm = lampu((-1.3, -1.3, 2.1), (0, 1.8, 1), 36, 1.3, "#FFF0D8"); J = Langkah("maju"); C1 = 33.92; SI = Isyarat("acung_satu"); HD = Lintasan((29.0, 90), (29.58, 90), (29.92, -90), (30.33, -90), (30.67, 90), (31.03, 90), (31.37, -90), (31.73, -90), (32.07, 90), (32.85, 90), (33.14, 0), (34, 0)); X_ = Lintasan((29.0, -.55), (29.75, .55, 0), (30.5, -.55, 0), (31.2, .55, 0), (31.9, -.50, 0), (33.02, .12, 0), (36.9, .12)); jr = lambda v: abs(X_(v) + .55) if v < 29.75 else 1.1 + abs(X_(v) - .55) if v < 30.5 else 2.2 + abs(X_(v) + .55) if v < 31.2 else 3.3 + abs(X_(v) - .55) if v < 31.9 else 4.35 + abs(X_(v) + .50)
    def pada(t):
        v = round(t + T0, 5); tn = 1 - .72 * halus(33.0, 33.4, v); TK.perbarui(v, 1.2 - .3 * halus(33.1, 35.5, v)); PD.perbarui(v); DB.perbarui(v); DN.perbarui(29 + (v - 29) if v < 33.2 else 33.2 + .35 * (v - 33.2))
        if v < C1:
            hd = HD(v); p = V((X_(v), 1.75, .004)); s_ = halus(33.0, 33.12, v); J.atur(o, p, float(hd), jr(v), miring=6 * (1 - s_), kepala=(6 * (1 - s_), -.46 * float(hd) + 9 * math.sin(v * 9) * (1 - s_), 0), wajah=rupa(v, (0, "ngeri"), (33.12, "datar"), lama=.10), kedip=kedip(v, 33.5)); u = (v - T0) / (C1 - T0); gt = .02 * (1 - s_); k.o.data.lens = 29 + 3 * halus(33.0, 33.2, v); k.lihat(V((.35 * X_(v) + gt * math.sin(v * 31), -1.15 + .25 * u, 1.18 + gt * math.cos(v * 27))), V((.75 * X_(v), 1.75, .86)), p + V((0, 0, 1.1)), 4 * math.sin(v * 6) * (1 - s_))
        else:
            na = .5 - .5 * math.cos(2 * PI * (v - 34.60) / 1.9) if 34.60 < v < 36.5 else 0; A = V((0, 1.80, .004)); M = T(A); ac = halus(35.66, 35.92, v) * (1 - halus(36.70, 36.88, v)); ge = math.sin((v - 35.75) * 12) * halus(35.75, 35.9, v) * (1 - halus(36.62, 36.75, v)); q = SI.pose(M @ T((0, .06, -.205)), ac); q["kanan"] = q["kanan"] + V((.055 * ge, 0, 0)); q["kiri"] = M @ V((.20, -.27, .37)); q["kanan"] = (M @ V((-.20, -.27, .37))).lerp(q["kanan"], halus(0, .5, ac)); o.atur(A, 0, jongkok=.205 - .012 * na, miring=4 - 7 * na, kepala=(-7 * na, 13 * ge * -1, 0), wajah=rupa(v, (0, "datar"), (34.7, "nikmat"), (35.60, "senyum")), kaki_kiri=(.105, -.29, 0), kaki_kanan=(-.105, -.29, 0), kedip=kedip(v, 36.2), **q)
            u = halus(33.92, 36.9, v); k.o.data.lens = 28 + 8 * u; k.lihat(V((.38 - .2 * u, -1.05 + .15 * u, .92)), V((-.06, 1.75, .78 + .06 * u)), o.MK.translation, 0)
        for i, c in enumerate(PF): u = min(1, max(0, (v - 33.10) / .7)); c.hide_render = not 0 < u < 1; a = 2 * PI * i / 14; c.location = (.12 + (.10 + .42 * u ** .6) * math.cos(a), 1.70 + (.08 + .30 * u ** .6) * math.sin(a), .03 + .09 * u); c.scale = [max(.01, (1 - u) * (1 + 1.5 * u))] * 3
    pada.periksa = cek(T0, [C1 - T0], [o], wajah=[(33.2, 33.9, o), (34.0, 36.8, o)], **{**AMAN, "abaikan": [*AMAN["abaikan"], "batu_duduk"]}); return pada, T1 - T0


def cari(T0=36.9, T1=45.3):
    """Peta mainan dari atas: makin jauh ia berjalan, lingkaran pencarian makin luas. Lalu ia menunggu di jalur dan pendaki lain datang."""
    langit("#9FC3D6", "#E4EFEF", None, .95); matahari(3.0, "#FFF3DC", (42, 0, 30), 5); bloom(.12, 1.4, .5); bpy.context.scene["terang"] = .12; g = np.random.default_rng(8); jx = lambda y: -3.6 + .7 * math.sin(y * .55) if np.isscalar(y) else -3.6 + .7 * np.sin(y * .55); X, Y = np.meshgrid(np.linspace(-17, 19, 60), np.linspace(-14, 24, 60), indexing="ij"); r = Rakit(); r.kisi(np.stack([X, Y, 0 * X - .02], -1), (1, 1, 1)); r.jadi("tanah_peta", [bahan_foto("polyhaven:dirt_floor", 3.4, warna="#5F7D42", campur=.72)]); yy = np.linspace(-14, 24, 160); q = np.linspace(-1, 1, 5); r = Rakit(); r.kisi(np.stack([jx(yy)[:, None] + .62 * q, np.repeat(yy[:, None], 5, 1), 0 * q + np.full((160, 1), .004)], -1), (1, 1, 1)); r.jadi("tanah_jalur_peta", [bahan_foto("polyhaven:dirt_floor", 1.7, warna="#C9A777", campur=.7)])
    DN = bahan("daun-hutan", "#FFFFFF", .55, titik=True); BT = bahan("batang-hutan", "#FFFFFF", .92, titik=True); t, b = Tumpukan(), Tumpukan(); CM, RB = [bentuk_cemara(i) for i in range(3)], [bentuk_rimbun(10 + i) for i in range(2)]; TP = []; jalan_ = [(jx(1.0) + 4.3 * math.sin(u * 1.7), 1.0 + 7.4 * u) for u in np.linspace(0, 1, 20)]
    while len(TP) < 120:
        x, y = g.uniform(-14, 16), g.uniform(-10, 20)
        if abs(x - jx(y)) < 1.35 or any(math.hypot(x - a, y - c) < 1.15 for a, c in jalan_) or any(math.hypot(x - a, y - c) < 1.35 for a, c in TP): continue
        TP.append((x, y)); i = len(TP); cm = i % 3 > 0; k_ = g.uniform(.20, .27) * (1 if cm else 1.25); L = _batang(b, (x, y, 0), .06, (9 if cm else 5) * k_ * .9, g); t.taruh((CM[i % 3] if cm else RB[i % 2]), (x, y, -.02), g.uniform(0, 6), k_, 1, L)
    t.jadi("pohon_peta", DN, False); b.jadi("pohon_peta_batang", BT); o = pendaki_utama(); W = [teman(0), teman(2)]; JW = [Langkah("maju"), Langkah("maju")]; J = Langkah("maju"); SP = Setapak(jalan_); MR, ML = bahan_nyala("cari-tepi", "#FF3B30", 2.2, .95), bahan_nyala("cari-isi", "#FF5A4A", .9, .20); RG = cincin((0, 0, .06), 1.0, .012, MR, seg=120); RG.name = "asap_lingkar"; IS = tabung((0, 0, .02), (0, 0, .024), 1.0, ML, seg=90, tumpul=0); IS.name = "asap_lingkar_isi"; [setattr(c, "visible_shadow", False) for c in (RG, IS)]
    k = Kamera(34, None); C1 = 41.02; jl = Lintasan((36.9, .2), (37.5, .9), (40.7, SP.panjang - .2), (41.02, SP.panjang - .15)); AW = V((jx(1.0), 1.0, .006)); wd = [lambda v: (2.2 * math.cos(v * 1.1) + 1.0, 1.6 * math.sin(v * 1.1) + 1.4), lambda v: (3.1 * math.cos(-v * .9 + 2) + .6, 2.4 * math.sin(-v * .9 + 2) + 1.2)]
    def pada(t):
        v = round(t + T0, 5)
        if v < C1:
            m = jl(v); xy = SP._xy(m); p = V((float(xy[0]), float(xy[1]), .006)); J.atur(o, p, SP.arah(m), m, wajah="senyum" if v < 39 else "bingung"); R0 = .75 + .62 * float(np.linalg.norm(xy - np.array(AW[:2]))) * (1 + .03 * math.sin(v * 5)); c = AW.lerp(p, .5); al = 1.0
            for w in W: w.tampil(False); w.atur((40, -40, 0), 0)
            u = halus(37.2, 40.9, v); k.o.data.lens = 34; k.lihat(V((-3.2, -5.6, 7.2)).lerp(V((-1.5, -9.6, 17.5)), u), V((-3.0, 1.3, .3)).lerp(V((-1.5, 4.4, 0)), u), None, 0)
        else:
            pp = V((AW.x + .62, 1.0, .006)); sr = halus(43.95, 44.2, v); da = lambda i: 7.2 + 1.5 * i - 1.45 * (v - 41.02) if v < 44.55 else 7.2 + 1.5 * i - 1.45 * 3.53; M = T(pp) @ R(-20 + 150 * halus(43.5, 43.8, v), "Z"); hd = -20 + 150 * halus(43.5, 43.8, v); o.atur(pp, hd, wajah=rupa(v, (0, "datar"), (43.9, "tawa")), kiri=M @ V((.30, -.14, .60)), kanan=M @ campur_titik(V((-.30, -.14, .60)), V((-.42 + .07 * math.sin(v * 13), -.12, 1.15)), sr), kepala=(-4 * sr, 0, 0)); R0 = .95 + .05 * math.sin(v * 5); c = pp; al = 1 - halus(44.3, 44.7, v)
            for i, w in enumerate(W):
                w.tampil(True); y = 1.0 + da(i) + .2; x = jx(y); an = math.degrees(math.atan2(jx(y - .3) - x, .3)); Mw = T((x, y, .006)) @ R(an, "Z"); wv = halus(44.1, 44.35, v) * (i == 0); JW[i].atur(w, V((x, y, .006)), an, 1.45 * min(v - 41.02, 3.53), fase=.4 * i, wajah="tawa", kanan=(Mw @ campur_titik(V((-.27, 0, .62)), V((-.42 + .07 * math.sin(v * 12), -.14, 1.14)), wv)) if wv > 0 else None)
            u = halus(41.02, 44.4, v); k.o.data.lens = 34; k.lihat(V((-2.6, -5.4, 7.4)).lerp(V((-2.7, -3.6, 3.7)), u), V((-3.2, 2.9, .3)).lerp(V((-3.2, 2.1, .62)), u), None, 0)
        RG.matrix_world = T((c.x, c.y, .07)) @ Matrix.Diagonal((R0, R0, 2.2, 1)); IS.matrix_world = T((c.x, c.y, .0)) @ Matrix.Diagonal((R0, R0, 1, 1)); atur_alfa(MR, .95 * al); atur_alfa(ML, .20 * al)
    pada.periksa = cek(T0, [C1 - T0], [o, *W], lompat=[(41.0, 41.06)], **AMAN); return pada, T1 - T0

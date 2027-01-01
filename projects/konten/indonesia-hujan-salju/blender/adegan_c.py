"""Detik 32 sampai 52: warga heboh, boneka salju, foto bersama, antre bakso, liburan gratis, lalu tanda bahaya pertama."""
from jalan import *
JK = lambda w: bahan("parasut" + w, w, .40, Coat_Weight=.3, Sheen_Weight=.2)
JAKET = dict(ibu="#F28A3C", ibu2="#8C5BC2", pelari="#2FA7C9", gadis="#E94F7A", pedagang="#4FA35B", kantor="#E0B22F", kakek="#5B6FB8")


def berjaket(nama, **k):
    """Warga dengan jaket parasut tipis dan sandal jepit."""
    from pemeran import _sandal_jepit
    from busana import KHAS, khas
    if nama.split("-")[0] in KHAS: return khas(nama, **k)
    d = nama.split("-")[0]; w = JAKET.get(d); o = warga(nama, **({"baju": JK(w), **k} if w else k)); n = o.nama
    if w:
        o._tempel_dada(f"tk_{n}_zip", [(-.009, .985), (.009, .985), (.009, .235), (-.009, .235)], bahan("ritsleting", "#FBF3E0", .5), .012)
        for s in (-1, 1): o._tempel_dada(f"tk_{n}_saku", [(s * .070, .50), (s * .140, .455), (s * .136, .425), (s * .066, .468)], bahan("jaket-lis", "#2B3A67", .6), .010)
    _sandal_jepit(o, ("#E9A92B", "#2F7FD1", "#D9417A", "#43A85B")[len(n) % 4]); o.lentur = .94; return o


def boneka(p, arah=0):
    """Boneka salju bertudung caping. Kembalikan fungsi caping(tinggi, gepeng)."""
    g = muat("grab3d:snowman", tinggi=1.42); pangkas(g, lambda a, b: a[2] > 1.42 * .82); g.matrix_world = T(p) @ R(arah, "Z"); [setattr(c, "name", "salju_boneka_" + c.name) for c in g.children]
    c = kosong("salju_caping"); AN = bahan("caping", "#D9AE62", .75, "#B98A41", 26, .5, (1, 1, 5)); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=64, radius1=.33, radius2=.012, depth=.20); o = dari_bm("salju_caping_", bm, AN, induk=c); md = o.modifiers.new("t", "SOLIDIFY"); md.thickness = .012
    for r, z in ((.325, -.096), (.215, -.03), (.11, .034)): cincin((0, 0, z), r, .006, bahan("caping-tua", "#8A6128", .7), c).name = "salju_caping_garis"
    return lambda z, q=0: setattr(c, "matrix_world", T(V(p) + V((0, 0, z))) @ Matrix.Diagonal((1 + q * .5, 1 + q * .5, 1 - q, 1)))


def heboh(T0=32.0, T1=37.9):
    h = jalan(); selimuti(1, ("aspal",)); o = hero(); L = [berjaket(n) for n in ("kebaya", "pelari", "gadis", "lurik", "sekolah")]; HS = HujanSalju(((-5, -5, 0), (5, 12, 6)), 2200, angin=(.3, -.1)); NP = Napas()
    PS = ((o, .10, 1.2, 0), (L[0], -1.05, 2.0, .3), (L[1], 1.15, 2.4, .55), (L[2], -.45, 3.4, .1), (L[3], .85, 4.4, .7), (L[4], -1.35, 3.9, .42)); V0 = 2.9; yy = lambda y0, v: y0 - V0 * (v - 32.0)
    def tapak(y0, x, fs, a, b):
        K = []; f0 = 2.9 / (4 * .26)
        for i in range(60):
            t = 32.0 + (i / 2 - fs) / f0
            if a < t < b: K.append((t, (x + (.09 if i % 2 else -.09), yy(y0, t) - .05, .07), (0, .9, .8), 1.5, 9))
        return K
    KJ = [q for w, x, y0, fs in PS[:4] for q in tapak(y0, x, fs, 32.0, 35.6)]; SS = SemburSalju(KJ, (.010, .030), .6)
    XB = 7.4 * 0; BP = V((.35, 6.8, .05)); cp = boneka(BP, 12); an, gd = L[4], L[2]; hp = kotak((0, 0, 0), (.085, .012, .165), bahan("hp", "#1E2230", .25, Coat_Weight=.8)); hp.name = "hp"; SL = V((-.55, 12.2, .05))
    S = [(32.0, (27, 25), 6.0, lambda v: (.45, yy(-2.1, v), .62), lambda v: (.15, yy(-1.75, v), .74), lambda v: (-.05, yy(2.2, v), .86), lambda v: (0, yy(2.0, v), .86), lambda v: (0, yy(1.2, v), 1), (3, -2)),
         (33.62, (31, 46), 4.0, lambda v: (1.55, yy(-.75, v), .98), lambda v: (1.25, yy(-.35, v), .15), lambda v: (-.15, yy(1.45, v), .74), lambda v: (.0, yy(1.12, v), .13), lambda v: (.1, yy(1.1, v), .4), (-3, 3)),
         (35.62, (24, 27), 5.0, (-.25, 3.10, .95), (.10, 3.40, 1.02), (.36, 6.8, .92), (.38, 6.8, .96), lambda v: BP + V((0, -.2, .9)), (0, -2)),
         (36.95, (18, 19), 6.0, lambda v: SL + V((.34, -2.35, 1.42)), lambda v: SL + V((.28, -2.15, 1.38)), lambda v: SL + V((.03, 0, .90)), lambda v: SL + V((.03, 0, .92)), lambda v: SL + V((0, -.2, 1.1)), (7, 4))]
    kam, pot, k = syuting(T0, T1, S, isi=1.8, getar=[(36.55, .012, .25)])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); SS.perbarui(v); hp.location = (0, 0, -9)
        z = kunci(v, (35.6, 2.55), (36.28, 2.40), (36.52, 1.315), (36.6, 1.32)); cp(z, .30 * math.exp(-((v - 36.57) / .05) ** 2) if v > 36.5 else 0)
        if v < 35.62:
            for i, (w, x, y0, fs) in enumerate(PS):
                p = V((x, yy(y0, v), .06)); M = T(p) @ R(0, "Z") @ Matrix.Scale(w.skala, 4); g = .06 * math.sin(v * 13 + i); a = 1.13 if i in (0, 5, 3) else None
                lari(w, p, 0, v - 32.0, V0, fs, wajah="tawa" if i != 4 else "kaget", kepala=(-7, 8 * math.sin(v * 2 + i), 4 * math.sin(v * 9 + i)), kiri=M @ V((.32, -.10, a + g)) if a else None, kanan=M @ V((-.32, -.10, a - g)) if a else None, kedip=kedip(v % 1.9, .9 + .1 * i), genggam=.3)
            NP.perbarui(v, o.MK @ V((0, -.27, -.13)), V((0, -.2, .3)), m, (32.4, 33.3), 1.0)
        elif v < 36.95:
            P = T((-.42, 6.62, .045)) @ R(28, "Z"); hj = .13 * abs(math.sin((v - 36.6) * 8)) * (v > 36.62); q = halus(36.28, 36.5, v); at = lambda s: BP + V((s * .24, -.20, z - .06)); A = P.translation; M = T(A) @ R(28, "Z") @ Matrix.Scale(an.skala, 4); lp = halus(36.55, 36.7, v)
            an.atur(A + V((0, 0, hj)), 28, wajah=rupa(v, (35, "senyum"), (36.55, "tawa")), kepala=(-14, -22, 0), kiri=campur_titik(M @ V((.30, -.30, 1.04)), M @ V((0.40, -0.14, 1.09)), lp), kanan=campur_titik(M @ V((-.12, -.40, 1.02)), M @ V((-0.40, -0.14, 1.09)), lp), kedip=kedip(v, 36.1)); G = T((1.22, 6.72, .045)) @ R(-26, "Z"); tp = .045 * math.sin(v * 24)
            gd.atur(G.translation + V((0, 0, .06 * abs(math.sin(v * 9)))), -26, wajah="tawa", kepala=(-6, 14, 5 * math.sin(v * 5)), kiri=G @ V((.06 + tp, -.34, .86)), kanan=G @ V((-.06 - tp, -.34, .86)), kedip=kedip(v, 36.4)); X = T((-1.45, 7.7, .06)) @ R(24, "Z"); L[0].atur(X.translation, 24, wajah="senyum", kepala=(0, -10, 0), kiri=X @ V((.12, -.22, .72)), kanan=X @ V((-.12, -.22, .68))); o.atur((60 + 2 * 1, -30, 0), 0); L[1].atur((60 + 2 * 2, -30, 0), 0); L[3].atur((60 + 2 * 3, -30, 0), 0)
            NP.perbarui(v, an.MK @ V((0, -.27, -.13)), V((.2, -.6, .2)), m, (35.7, 36.65), 1.0)
        else:
            g = .012 * math.sin(v * 21); P = T(SL) @ R(4, "Z"); o.atur(SL, 4, wajah="tawa", kepala=(-5, 0, 7), samping=3, kiri=SL + V((.46, -.36 + g, .84)), kanan=P @ V((-.30, -.22, 1.06)), genggam=(.3, 3), siku=(.6, .2, -.7), kedip=kedip(v, 37.78)); hp.matrix_world = T(SL + V((.36, -1.10 + g, 1.36))) @ R(12, "X") @ R(3, "Y"); hp.hide_render = True
            for w, x, y, a, e, kk, kn in ((L[0], -.68, .38, 12, "senyum", (.30, -.12, .56), (-.24, -.26, .98)), (L[3], .70, .36, -12, "tawa", (.30, -.12, .56), (-.22, -.30, .96)), (L[2], .04, .86, 0, "tawa", (.32, -.10, 1.2), (-.32, -.10, 1.2)), (an, -.52, -.24, 10, "tawa", (.24, -.20, .70), (-.36, -.06, 1.02)), (L[1], 1.36, .80, -14, "senyum", (.31, -.1, .55), (-.31, -.1, .55))): q = SL + V((x, y, 0)); M = T(q) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); w.atur(q, a, wajah=e, kepala=(-4, 0, 5 * math.sin(v * 2 + x * 5)), kiri=M @ V(kk), kanan=M @ V(kn), genggam=(.3, 3) if w in (L[0], L[3]) else .3, kedip=kedip(v, 37.3 + .2 * x))
            NP.perbarui(v, o.MK @ V((0, -.27, -.13)), V((0, -.5, .2)), m, (37.0, 37.6), .8, .6)
    pada.periksa = cek(T0, pot, [o, *L], wajah=[(32.2, 33.5, o), (37.1, 37.85, o)], **{**SALJU, "abaikan": SALJU["abaikan"] + ["hp"]}, lompat=[(32.0, 35.6)]); pada.periksa["boleh"] += [("tangan", "tk"), ("lengan", "tk"), ("tangan", "caping")]; return pada, T1 - T0


def antre(T0=37.9, T1=42.95):
    """Kamera menyusuri antrean panjang sampai ke gerobak, lalu mangkuk bakso yang mengepul."""
    h = jalan(); selimuti(1, ("aspal", "gerobak", "mangkuk")); G = V((.55, 1.6, .05)); g = muat("grab3d:street-snack-cart", tinggi=2.15); g.matrix_world = T(G) @ R(0, "Z"); [setattr(c, "name", "gerobak_" + c.name) for c in g.children]; bpy.context.view_layer.update(); py = max((c for c in g.children), key=lambda c: (c.matrix_world @ V(c.bound_box[1])).z)
    kotak((.36, 2.04, .09), (.52, .36, .12), bahan("peti", "#9A6238", .7, "#7C4B28", 5, .1)).name = "peti"; PN = bahan("panci", "#C9CED4", .22, Metallic=1.0); PC = G + V((-.36, -.02, .98)); tabung(PC, PC + V((0, 0, .26)), .19, PN, seg=40).name = "gerobak_panci"; tabung(PC + V((0, 0, .245)), PC + V((0, 0, .262)), .172, bahan("kuah", "#C98B45", .12, Coat_Weight=1), seg=40).name = "gerobak_kuah"; BK = bahan("bakso", "#A9826A", .5, "#8E6B57", 20, .2, Coat_Weight=.3)
    for i in range(6): a = i * 1.05; bola(PC + V((.105 * math.cos(a), .105 * math.sin(a), .262)), .038, BK, seg=16).name = "gerobak_bakso"
    pg = berjaket("pedagang"); N = ("kebaya", "lurik", "gadis", "peci", "sekolah", "kebaya2", "pelari", "ibu-2", "kantor-2"); W = [berjaket(n, **({"kain": "#58B08A"} if n == "ibu-2" else {})) for n in N]; o = hero(); Q = [V((-.62 - .10 * math.sin(i * 1.9), 1.45 + .86 * i, .06)) for i in range(10)]; urut = [W[0], o, *W[1:]]; rn = random.Random(4); EK = lambda i: V((-.62 + 1.15 * (1 - math.cos((i - 9) * .24)), 1.45 + .86 * i, .06)); BE = []
    for w in W[1:7]: w.atur((0, 0, 0), 0, wajah="senyum", kiri=V((.12, -.21, .74)) * w.skala, kanan=V((-.12, -.22, .70)) * w.skala); bpy.context.view_layer.update(); BE.append((beku(w, buang=False), w.skala))
    for i in range(10, 27): j, sk = BE[(i * 5) % 6]; patung(j, T(EK(i) + V((rn.uniform(-.06, .06), 0, 0))) @ R(rn.uniform(-22, 22), "Z") @ Matrix.Scale(sk, 4), "warga_antre")
    PP = bahan("papan-bakso", "#FFF6DF", .5); q = kotak(G + V((-.02, -.50, .66)), (.74, .02, .26), PP); q.name = "gerobak_papan"; tulisan("BAKSO", G + V((-.02, -.515, .655)), .20, bahan("huruf-bakso", "#D8322A", .4), (90, 0, 0), .004, None, HURUF).name = "gerobak_huruf"
    mk = muat("grab3d:ramen-bowl", lebar=.34); pangkas(mk, lambda a, b: max(b[0] - a[0], b[1] - a[1]) < .20); [setattr(c, "name", "mangkuk_" + c.name) for c in mk.children]; MK_ = kosong("mangkuk"); mk.parent = MK_; isi = [tabung((0, 0, .125), (0, 0, .132), .135, bahan("kuah", "#C98B45"), MK_, 40)] + [bola((.062 * math.cos(a), .062 * math.sin(a), .142), .040, BK, induk=MK_, seg=24) for a in (0.3, 2.4, 4.5)] + [kotak((.02 + .03 * i, -.09 + .02 * i, .137), (.012, .05, .004), bahan("daun-bawang", "#5FA04A", .6), 40 * i, MK_) for i in range(4)]; [setattr(q, "name", "mangkuk_isi") for q in isi]; MJ = V((.12, -1.55, 0)); 
    A1, A2, HS, NP = AsapHalus(PC + V((0, 0, .28)), 1.7, 30, .20, .20, "#FFFFFF", .42), AsapHalus((0, 0, 0), .75, 26, .085, .24, "#FFFFFF", .55, 9), HujanSalju(((-5, -5, 0), (5, 14, 6)), 2200, angin=(.3, -.1)), [Napas(benih=i) for i in range(3)]; lampu((G.x - .2, G.y - .6, 1.95), G + V((-.3, 0, 1)), 16, .5, "#FFC98A")
    mm = lambda v: V((-.10, 1.02, -9)) if v < 41.0199 else V((.02, .10, .70 + .05 * halus(41.0, 41.5, v)))
    S = [(37.9, (27, 22), 7.0, (-1.00, -.75, 1.02), (-1.30, -2.10, 3.05), (-.35, 3.0, .94), (.05, 5.2, .72), lambda v: V((-.5, 2.6, .9)), (-3, 0), "halus"), (41.02, (30, 36), 3.4, (.34, -1.95, 1.60), (.12, -1.55, 1.50), (.02, .4, .96), (.02, .4, 1.04), lambda v: MK_.matrix_world.translation + V((0, 0, .1)), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.6)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); MK_.matrix_world = T(mm(v)); tr = v >= 41.0199; P = T((.36, 2.04, .16)) @ R(-8, "Z")
        if not tr: ad = v * 3.2; pg.atur(P.translation, -8, wajah="senyum", miring=5, kepala=(10, 0, 0), kiri=P @ V((.30, -.16, .62)), kanan=PC + V((-.20 + .04 * math.cos(ad), .18 + .04 * math.sin(ad), .26)), kedip=kedip(v, 39.6, 40.5))
        else: pg.atur((60 + 2 * 4, -30, 0), 0)
        for i, w in enumerate(urut):
            p = Q[i]; a = 0 if i else 60; bx = .028 * math.sin(v * 2.1 + i * 1.7); gg = .006 * math.sin(v * 50 + i); M = T(p) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); ps = i % 3
            if tr and w is o: continue
            w.atur(p, a, wajah=("senyum", "ngeri", "datar", "tawa")[(i * 3) % 4] if w is not o else "tawa", samping=40 * bx, kepala=(0, (24 if i % 2 else -20) * halus(0, 1, math.sin(v * .9 + i)), 90 * bx), kiri=M @ V(((.12 + gg, -.21, .76), (.10, -.24, .84), (.30, -.10, .54))[ps]), kanan=M @ V(((-.12 - gg, -.22, .70), (-.10, -.24, .82), (-.12, -.22, .72))[ps]), genggam=.3, kedip=kedip((v + .37 * i) % 2.3, 1.0), kaki_kiri=(0, 0, .03 * max(0, math.sin(v * 6 + i))), kaki_kanan=(0, 0, .03 * max(0, -math.sin(v * 6 + i))))
        for i, n in enumerate(NP): w = urut[(2, 5, 7)[i]]; n.perbarui(v, w.MK @ V((0, -.27, -.13)), V((0, -1, .2)), m, (38.0 + .3 * i, 39.4 + .3 * i, 40.8), 1.2)
        A1.perbarui(v, m, 1.0); A2.p = V(mm(v)) + V((0, 0, .15)); A2.perbarui(v, m, 1.0 if tr else .4)
        if tr:                                                                                            # hero memeluk mangkuk panasnya
            p = V((.02, .50, .06)); u = halus(41.9, 42.3, v); o.atur(p, 0, wajah=rupa(v, (41, "kaget"), (41.55, "tawa")), kepala=(11 - 6 * u, 0, 5 * math.sin(v * 2.4)), lirik=(0, -.7 * (1 - u)), kiri=mm(v) + V((.165, .05, .05)), kanan=mm(v) + V((-.165, .05, .05)), genggam=.3, kedip=kedip(v, 41.5, 42.6), miring=3)
    pada.periksa = cek(T0, pot, [o, pg, *W[:4], W[-1]], wajah=[(41.2, 42.9, o)], **{**SALJU, "abaikan": SALJU["abaikan"] + ["gerobak", "mangkuk"], "muncul": SALJU["muncul"] + ["mangkuk"]}); pada.periksa["boleh"] += [("tangan", "mangkuk"), ("tangan", "gerobak"), ("lengan", "gerobak"), ("torso", "mangkuk"), ("tangan", "tk")]; return pada, T1 - T0


def libur(T0=42.95, T1=46.1):
    """Baskom cuci ditarik tetangga seperti kereta salju, lalu hero bersantai ala resor di kursi plastik."""
    h = jalan(); selimuti(1, ("aspal", "plastik", "kursi", "mangkuk")); o = hero(); pl, an, gd, ib = berjaket("pelari"), berjaket("sekolah"), berjaket("kebaya"), berjaket("peci"); bs = baskom(); V0 = 3.1; yy = lambda v: 5.2 - V0 * (v - 42.95); TL = tali([(0, 0, 0), (0, .5, 0), (0, 1, 0)], .012, bahan("tambang", "#D8B36A", .8)); TL.name = "tali_tarik"
    SS = SemburSalju([(42.95 + i * .035, ((.42 if i % 2 else -.42) + .46, yy(42.95 + i * .035) + 1.15, .07), ((.7 if i % 2 else -.7), .8, .6), 1.5, 7) for i in range(50)], (.010, .032), .55, benih=6); HS, NP = HujanSalju(((-5, -6, 0), (5, 12, 6)), 2200, angin=(.3, -.1)), Napas(); KP = V((.10, 17.2, .05))
    ks = taruh("polyhaven:plastic_monobloc_chair_01", KP, 0, "kursi", tinggi=.92); KH = bahan("kacamata-hitam", "#14151A", .08, Coat_Weight=1); kc = kosong("tk_kacamata"); [setattr(q, "name", "tk_kacamata_") for q in ([bola((s * .098, -.262, .005), .088, KH, (1.0, .16, .80), kc, 28) for s in (-1, 1)] + [kotak((0, -.272, .022), (.07, .012, .018), KH, induk=kc)] + [tabung((s * .18, -.235, .02), (s * .268, -.02, .03), .008, KH, kc, 10) for s in (-1, 1)])]
    es = tabung(KP + V((.62, -.05, 0)), KP + V((.62, -.05, .42)), .20, bahan("meja-plastik", "#2F9ED1", .35, Coat_Weight=.4), seg=36, r2=.17); es.name = "meja_plastik"; mk = muat("grab3d:ramen-bowl", lebar=.26); pangkas(mk, lambda a, b: max(b[0] - a[0], b[1] - a[1]) < .15); mk.location = KP + V((.62, -.05, .42)); [setattr(c, "name", "mangkuk_" + c.name) for c in mk.children]; AS = AsapHalus(KP + V((.62, -.05, .52)), .7, 20, .07, .20, "#FFFFFF", .5)
    S = [(42.95, (25, 28), 5.0, lambda v: (1.25, yy(v) - 2.5, .80), lambda v: (1.05, yy(v) - 1.75, .86), lambda v: (.12, yy(v) + 1.0, .70), lambda v: (.22, yy(v) + 1.1, .70), lambda v: (.4, yy(v) + 1.2, .7), (4, -4)), (44.55, (30, 35), 4.0, lambda v: KP + V((-.55, -2.65, .95)), lambda v: KP + V((-.20, -2.30, .92)), lambda v: KP + V((.16, 0, .74)), lambda v: KP + V((.14, 0, .78)), lambda v: KP + V((0, -.2, .9)), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.8)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); SS.perbarui(v); a = v < 44.55; AS.perbarui(v, m, 0 if a else 1)
        if a:
            y = yy(v); p = V((-.46, y, .06)); M = T(p) @ Matrix.Scale(pl.skala, 4); tg = M @ V((.16, .16, .66)); lari(pl, p, 0, v - T0, V0, .1, wajah="tawa", kepala=(-4, 0, 4 * math.sin(v * 9)), kiri=tg, kanan=M @ V((-.12, .18, .66)), genggam=.6, kedip=kedip(v, 43.7)); q = V((.46 + .08 * math.sin(v * 4), y + 1.12, .055 + .02 * abs(math.sin(v * 11)))); R0 = T(q) @ R(5 * math.sin(v * 4), "Z") @ R(4 * math.sin(v * 7), "Y"); bs.matrix_world = R0; dp = q + V((-.22, -.40, .24)); atur_tali(TL, [tg, tg.lerp(dp, .5) - V((0, 0, .05)), dp])
            A = q + V((0, .10, .02)); o.atur(A, 0, jongkok=.13, samping=4 * math.sin(v * 7), wajah="tawa", kepala=(-10, 0, 7 * math.sin(v * 5)), kiri=A + V((0.45, -.14, .93 + .05 * math.sin(v * 12))), kanan=A + V((-0.45, -.14, .93 + .05 * math.sin(v * 12 + 1))), kaki_kiri=(0, -.06, .10), kaki_kanan=(0, -.06, .10), genggam=.3, kedip=kedip(v, 43.4)); kc.matrix_world = T((0, 0, -9))
            for i, (w, x) in enumerate(((an, -.95), (gd, 1.10))): p2 = V((x, y + 2.3 + .4 * i, .06)); M2 = T(p2) @ Matrix.Scale(w.skala, 4); lari(w, p2, 0, v - T0, V0, .3 + .3 * i, wajah="tawa", kiri=M2 @ V((0.40, -0.12, 1.09)), kanan=M2 @ V((-0.40, -0.12, 1.09)), kepala=(-6, 0, 5 * math.sin(v * 8 + i)))
            ib.atur((60 + 2 * 5, -30, 0), 0); NP.perbarui(v, pl.MK @ V((0, -.27, -.13)), V((0, -.2, .3)), m, (43.1, 43.9))
        else:
            for iw, w in enumerate((pl, gd)): w.atur((70 + 2 * iw + 0 * 6, -30, 0), 0)
            bs.matrix_world = T((0, 0, -9)); atur_tali(TL, [(0, 0, -9), (0, .1, -9), (0, .2, -9)]); A = KP + V((0, -.02, .0)); an.atur(KP + V((-.86, .55, 0)), 14, wajah="tawa", kiri=KP + V((-.56, .44, .84 + .04 * math.sin(v * 9))), kanan=KP + V((-1.17, .46, .84 - .04 * math.sin(v * 9)))); X = T(KP + V((1.05, .95, 0))) @ R(-20, "Z"); ib.atur(X.translation, -20, wajah="senyum", kepala=(0, 0, 4 * math.sin(v * 3)), kiri=X @ V((.12, -.21, .72)), kanan=X @ V((-.12, -.22, .68)))
            nn = halus(45.15, 45.4, v); o.atur(A, 0, jongkok=.02, miring=-9, wajah="tawa", kepala=(-2 + 6 * math.sin(v * 5) * nn, 0, -6 + 3 * math.sin(v * 2.5)), kiri=A + V((.34, -.02, .60)), kanan=campur_titik(A + V((-.34, -.02, .60)), A + V((-.38, -.36, .94)), nn), genggam=(.3, .3), kaki_kiri=(.03, -.30, .16), kaki_kanan=(-.03, -.32, .24 + .02 * math.sin(v * 5))); kc.matrix_world = o.MK; NP.perbarui(v, o.MK @ V((0, -.27, -.13)), V((0, -1, .2)), m, (44.7, 45.7))
    pada.periksa = cek(T0, pot, [o, pl, an, gd], **{**SALJU, "abaikan": SALJU["abaikan"] + ["baskom", "kursi", "mangkuk", "tk_kacamata", "meja"], "muncul": SALJU["muncul"] + ["baskom", "tk_kacamata"]}, lompat=[(42.95, 46.1)]); return pada, T1 - T0


def ragu(T0=46.1, T1=52.0):
    """Hero menikmati salju, lalu satu per satu tanda bahaya muncul di belakangnya."""
    h = jalan(lampu_teras=False); selimuti(1, ("aspal",)); o = hero(); an, ib = berjaket("sekolah"), berjaket("kebaya2"); HS, HB, NP = HujanSalju(((-5, -5, 0), (5, 12, 6)), 2600, angin=(.3, -.1)), HujanSalju(((-5, -5, 0), (5, 12, 6)), 3000, laju=2.2, angin=(1.5, -.3), benih=11), Napas(); A = V((0, 3.0, .045)); P = T(A)
    JD = [m for m in bpy.data.materials if m.name.startswith(("jendela-malam", "tirai-malam"))]; EM = [(next(n for n in m.node_tree.nodes if n.type in ("EMISSION", "BSDF_PRINCIPLED")), None) for m in JD]; EM = [(n.inputs["Strength"] if n.type == "EMISSION" else n.inputs["Emission Strength"]) for n, _ in EM]; E0 = [e.default_value for e in EM]
    PJ = selimut(kotak((3.05, 5.5, 2.60), (1.7, 2.6, .05), bahan("longsor", "#FFFFFF"), 0), .34, .02, 77, nama="salju_longsor"); bpy.data.objects.remove(next(q for q in bpy.data.objects if q.name.startswith("kotak") and q.material_slots and q.material_slots[0].material and q.material_slots[0].material.name == "longsor")); L0 = PJ.matrix_basis.copy(); SS = SemburSalju([(50.98, (1.75 + .12 * i, 4.5 + .22 * i, .12), (-.2, -.4, .6), 2.6, 150) for i in range(8)], (.006, .034), .95)
    S = [(46.1, (28, 31), 3.6, (.20, .45, 1.15), (.10, .85, 1.12), (0, 3, .98), (0, 3, 1.04), lambda v: o.MK.translation + V((0, -.2, 0)), (0, 0)), (47.72, (25, 26), 5.0, (-.75, -.35, .72), (-.35, .05, .80), (.10, 3.2, 1.06), (.25, 3.6, 1.06), lambda v: A + V((0, 0, .9)), (-3, 0)), (50.25, (28, 35), 5.0, (-.85, -.10, 1.30), (-.70, .30, 1.26), (.72, 4.2, 1.06), (.66, 4.0, 1.06), lambda v: A + V((0, 0, 1)), (0, 5))]
    kam, pot, k = syuting(T0, T1, S, isi=2.0, getar=[(50.98, .03, .45)])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); HB.perbarui(v, m, halus(49.6, 51.0, v)); SS.perbarui(v); f = kunci(v, (46, 1), (50.35, 1), (50.40, .1), (50.48, .9), (50.56, .15), (50.72, 1), (51.2, 1), (51.24, .05), (51.34, .8), (51.42, 0)); [setattr(e, "default_value", x * f) for e, x in zip(EM, E0)]
        jt = max(0, v - 50.62); PJ.matrix_basis = T((-.9 * min(1, jt / .36), -.2 * min(1, jt / .36), -.5 * 16 * min(jt, .36) ** 2 * 2.3)) @ L0; PJ.hide_render = v > 50.99
        if v < 47.72: u = halus(46.62, 46.85, v); o.atur(A, 0, wajah=rupa(v, (46, "tawa"), (46.40, "bingung")), kepala=(-4, 0, 9 * halus(46.4, 46.6, v)), lirik=(0, 0), kiri=P @ V((.30, -.12, .56)), kanan=campur_titik(P @ V((-.30, -.12, .60)), P @ V((-.40, -.30, 1.02)), u), genggam=(.3, .3 + 1.7 * u), kedip=kedip(v, 46.95, 47.4)); hop = 0
        else:
            q = halus(50.3, 50.6, v); pt = 5 * math.sin(v * 3.2) * (1 - q); hop = .07 * max(0, abs(math.sin((v - 47.7) * 6.2)) - .28) * (v < 50.2); gg = .05 * math.sin(v * 7); o.atur(A + V((0, 0, hop)), pt + 10 * q, wajah=rupa(v, (47, "tawa"), (50.42, "bingung"), (51.02, "kaget")), kepala=(-16 * (1 - q), 52 * halus(50.45, 50.7, v) - 50 * halus(51.45, 51.65, v), 0), lirik=(.5 * q * (v < 51.4), .1), kiri=campur_titik(P @ V((0.40, -0.14, 1.09 + gg)), P @ V((.30, -.14, .60)), q), kanan=campur_titik(P @ V((-0.40, -0.14, 1.09 - gg)), P @ V((-.30, -.14, .60)), q), genggam=.3, kedip=kedip(v, 48.6, 49.7, 51.75))
        lp = v < 50.9
        for w, x, y, i in ((an, -1.25, 5.6, 0), (ib, -.75, 7.4, 1)): p = V((x, y, .045 + .09 * max(0, abs(math.sin(v * 6 + i)) - .28) * lp)); M = T(p) @ R(8, "Z") @ Matrix.Scale(w.skala, 4); w.atur(p, 8, wajah="tawa" if lp else "kaget", kepala=(-8, 0, 0), kiri=campur_titik(M @ V((.40, -.12, 1.09)), M @ V((.30, -.14, .62)), halus(50.84, 51.08, v)), kanan=campur_titik(M @ V((-.40, -.12, 1.09)), M @ V((-.30, -.14, .62)), halus(50.84, 51.08, v)))
        NP.perbarui(v, o.MK @ V((0, -.27, -.13)), V((0, -1, .2)), m, (46.75, 48.2, 49.5, 51.2))
    pada.periksa = cek(T0, pot, [o, an, ib], wajah=[(46.15, 47.7, o)], **SALJU); return pada, T1 - T0

"""Detik 50,5 sampai 74,7: balkon, hitungan kedua, dan penjelasan cahaya lawan suara."""
from tempat import *
BOLEH = dict(boleh=[("telapak_tangan", "torso"), ("tangan", "pagar_balkon")], abaikan=["asap", "kembang_api", "lampu", "umbul", "diagram"], muncul=["kembang_api", "diagram"])


def kota_jauh(y0=62, y1=130, n=420, benih=4):
    """Titik lampu kota di cakrawala."""
    rn = random.Random(benih); M = [nyala(f"titik-kota{i}", w, k) for i, (w, k) in enumerate((("#FFC36B", 5), ("#FFE1A8", 4), ("#FF9E4F", 4), ("#BFE0FF", 3)))]; D = [kotak((0, 0, 0), (1, .2, 1), m, tumpul=0).data for m in M]
    for i in range(n): y = rn.uniform(y0, y1); o = taut(bpy.data.objects.new("lampu_kota", D[i % 4])); o.matrix_world = T((rn.uniform(-.62, .62) * y, y, rn.uniform(.6, 5.5) * rn.random() + .5)) @ Matrix.Scale(rn.uniform(.14, .40), 4)
    for o in list(bpy.data.objects):
        if o.name.startswith("kotak") and o.data in D: bpy.data.objects.remove(o)


def balkon(T0=50.5, T1=59.75):
    malam(); Z = 3.0; kotak((0, 40, -.05), (260, 260, .1), bahan("tanah-gelap", "#2B3040", .95), tumpul=0).name = "tanah"; kampung_jauh(8, 16, 7, 34); kampung_jauh(17, 20, 8, 52); kampung_jauh(29, 24, 9, 80); kota_jauh()
    M = bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna="#F3D9A6", campur=.7); KY, PT = bahan("kusen", "#6B4229", .55, "#58351F", 6, .1, (1, 1, 8)), bahan("lis-putih", "#F6EFDF", .6)
    kotak((0, 1.1, Z - .08), (4.4, 2.9, .16), bahan_foto("polyhaven:concrete_floor_02", 1.6, warna="#C9B79A", campur=.4)).name = "lantai_balkon"
    for x in (-1.45, 1.45): kotak((x, -.30, Z + 1.4), (1.9, .12, 2.8), M).name = "dinding"
    kotak((0, -.30, Z + 2.52), (1.0, .12, .56), M).name = "dinding"; kotak((0, -1.4, Z + 1.3), (3.2, .1, 2.8), bahan("dalam-rumah", "#FFCF8A", .9, Emission_Color="#FFB766", Emission_Strength=.7)).name = "dinding_dalam"
    for x in (-.53, .53): kotak((x, -.25, Z + 1.12), (.09, .18, 2.24), KY).name = "kusen"
    g = kosong("daun_pintu"); g.matrix_world = T((-.48, -.20, Z)) @ R(108, "Z"); kotak((.46, 0, 1.10), (.90, .05, 2.16), bahan("pintu#3F8F7A", "#3F8F7A", .45), induk=g).name = "daun_pintu_"
    kotak((0, .85, Z + 2.86), (4.8, 2.5, .08), bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna="#B5532F", campur=.35), -9, sumbu="X").name = "atap"
    for i in range(23): tabung((-2.1 + i * .19, 2.36, Z), (-2.1 + i * .19, 2.36, Z + .60), .014, PT, seg=10).name = "pagar_balkon"
    kotak((0, 2.36, Z + .63), (4.4, .10, .06), KY).name = "pagar_balkon_atas"; taruh("polyhaven:potted_plant_01", (-1.55, 1.75, Z), 0, "pot", tinggi=.8); taruh("polyhaven:potted_plant_02", (1.6, 1.8, Z), 0, "pot", tinggi=.5); taruh("polyhaven:wooden_stool_01", (1.35, .5, Z), 0, "bangku", tinggi=.42)
    lampu_gantung((-2.2, 2.2, Z + 2.62), (2.2, 2.2, Z + 2.62), 9, .22, 8, W5, 3); titik_lampu((0, .3, Z + 2.3), 26, "#FFBE73", .1); kunci_ = lampu((1.3, 3.6, Z + 2.0), (0, 1.6, Z + .9), 46, 1.2, "#FFE3C2")
    o = baju_tema("B"); J = Jalur((50.5, 0, -.75), (51.75, 0, 1.88), (51.8, 0, 1.88, 180), (60, 0, 1.88, 180), p=.26, tinggi=lambda x, y: Z, cara={0: "rem"})
    HJ = ("#39E07C", "#B8FFD0"); B = [Mekar((2.6, 78, 26), 53.36, HJ, 13, 260, 3.0, "inti", 4, .15, 5), Mekar((-1.6, 78, 27), 55.25, HJ, 14, 280, 3.2, "bola", 5, .15, 5)]; [bpy.data.objects.remove(b.li) or setattr(b, "li", None) for b in B]; A = AsapLangit([(2, 80, 24), (-2, 81, 28)], "#3FA06A", 10, .10); hi = lampu((.2, 5.0, Z + 2.4), (0, 1.6, Z + 1), 0, 1.6, "#5BFF9C")
    S = [(50.5, (24, 27), 4.0, (.55, 5.2, Z + 1.15), (.32, 4.5, Z + 1.15), (0, 1.0, Z + .95), (0, 1.6, Z + .98), lambda v: o.MK.translation, (0, 0)),
         (53.12, (18, 19), 5.6, (.60, -.10, Z + 1.66), (.56, .02, Z + 1.64), (-1.7, 12, Z + 2.05), (-1.6, 12, Z + 2.25), lambda v: o.MK.translation, (0, 0)),
         (55.40, (34, 37), 2.6, (.18, 4.55, Z + 1.06), (.10, 4.35, Z + 1.08), (.09, 1.6, Z + 1.0), (.09, 1.6, Z + 1.02), lambda v: o.depan_muka(), (0, 0), "lurus"),
         (58.62, (44, 56), 2.2, (-.10, 3.90, Z + 1.14), (-.06, 3.70, Z + 1.16), lambda v: o.MK.translation + V((0, 0, -.03)), lambda v: o.MK.translation + V((0, 0, -.01)), lambda v: o.depan_muka(), (0, 3), "masuk")]
    kam, pot, k = syuting(T0, T1, S, isi=2.2, getar=[(58.18, .045, .5)]); hemat_bayangan([kunci_], 9, (0, 1, Z))
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in B]; A.perbarui(v, m); n = sum(min(1, (v - b.t0) / .08) * math.exp(-1.2 * (v - b.t0)) if v > b.t0 else 0 for b in B); hi.data.energy = 70 * n * (v > 55.4)
        lp = J.di(v)[0]; M = T(lp) @ R(180, "Z"); pg = halus(51.95, 52.3, v); hs = sum(math.sin(PI * min(1, max(0, (v - q) / .34))) for q in (55.50, 56.40, 57.44)); b = max(0, v - 58.18); kg = halus(58.18, 58.26, v); dor = math.exp(-5 * b) * math.sin(b * 38) * (v > 58.18); ak = halus(55.2, 55.5, v) * (1 - halus(58.18, 58.35, v)); ay = J.di(v)[5]
        kr = campur_titik(M @ V((.28, -.10 + .18 * ay, .56)), V((lp.x - .27, 2.315, Z + .705)), pg); kn = campur_titik(M @ V((-.28, -.10 - .18 * ay, .56)), V((lp.x + .27, 2.315, Z + .705)), pg); kn = campur_titik(kn, M @ V((-.42, -.15, 1.06 + .05 * hs)), ak); kn = campur_titik(kn, M @ V((-.34, -.26, .98)), kg)
        MI = M.inverted(); gerak(o, J, v, MI @ kr, MI @ kn, miring=12, wajah=rupa(v, (50, "bingung"), (52.6, "senyum"), (53.45, "kaget"), (54.4, "senyum"), (55.4, "bingung"), (58.18, "kaget"), (59.2, "tawa"), lama=.1), lirik=kunci(v, (52, V((0, .2, 0))), (53.5, V((0, .5, 0))), (55.5, V((0, .45, 0))), (58.5, V((0, .3, 0))), (58.8, V((0, .05, 0)))).xy, kepala=(-5 + 7 * hs + 4 * dor, 0, 3 * math.sin(v)), gepeng=.03 * dor, genggam=(.3 + .4 * pg, .3 + .4 * pg * (1 - ak) + (.7 + sum(halus(q, q + .12, v) for q in (55.50, 56.40, 57.44))) * ak), kedip=kedip(v, 52.2, 54.6, 57.0, 59.0))
    pada.periksa = cek(T0, pot, [o], wajah=[(51.5, 53, o), (55.5, 59.7, o)], **BOLEH)
    return pada, T1 - T0


def _busur(warna="#5BC8FF", n=3):
    """Lambang gelombang suara: tiga busur yang merambat ke bawah."""
    g = kosong("diagram_suara"); m = nyala("busur" + warna, warna, 2.2)
    for i in range(n): a = np.linspace(math.radians(-128), math.radians(-52), 18); r = .26 + .17 * i; c = tali([(r * math.cos(q), 0, r * math.sin(q)) for q in a], .026, m, induk=g); c.name = "diagram_busur"
    return g


def sebab(T0=59.75, T1=69.8):
    malam(); bpy.context.scene["terang"] = .30; kotak((0, 3.0, 3), (24, .1, 24), bahan("latar-biru", "#17285E", .95, Emission_Color="#1B2F70", Emission_Strength=.55), tumpul=0).name = "latar"; kotak((0, 0, -.06), (24, 8, .1), bahan("lantai-biru", "#22367A", .9, Emission_Color="#1B2F70", Emission_Strength=.4), tumpul=0).name = "lantai"
    o = baju_tema("B"); PT = pantul(o); AT, BW = 4.95, 1.62; E1 = nyala("tanda-km", "#FFFFFF", 1.4); rn = random.Random(3); [bola((rn.uniform(-3.2, 3.2), 2.9, rn.uniform(.6, 7)), rn.uniform(.012, .03), E1, seg=8) for _ in range(70)]
    X = .98; tabung((X, 0, BW), (X, 0, AT), .016, E1).name = "diagram_garis"; TK = []
    for i in range(4): z = AT - (AT - BW) * i / 3; tabung((X - .12, 0, z), (X + .12, 0, z), .018, E1).name = "diagram_tik"
    KN, BR = nyala("angka-kuning", "#FFD23F", 2.4), nyala("angka-biru", "#7ED6FF", 1.8)
    for i in range(3): q = tulisan(str(i + 1), (X + .36, 0, AT - (AT - BW) * (i + 1) / 3), .42, KN, tebal=.03, huruf=HURUF); q.name = "diagram_angka"; TK.append(q)
    km = tulisan("1 KM", (X + .30, 0, AT - .55), .26, E1, (90, -90, 0), .02, huruf=HURUF); km.name = "diagram_km"
    ch = kosong("diagram_cahaya"); bola((0, 0, 0), .095, nyala("cahaya", "#FFF1B0", 9), induk=ch).name = "diagram_bola"; ek = tabung((0, 0, 0), (0, 0, 1), .045, nyala("ekor-cahaya", "#FFC83D", 4), ch, 16, r2=.004); ek.name = "diagram_ekor"
    su = _busur(); B = [Mekar((0, .3, AT + .55), t0, ("#FF6A4A", "#FFD36B"), .92, 170, 2.2, "inti", i + 3, .014, 6) for i, t0 in enumerate((60.15, 63.95, 64.75, 66.28))]; [bpy.data.objects.remove(b.li) or setattr(b, "li", None) for b in B]
    mk = lampu((0, -2.4, 3.2), (0, 0, 1.2), 0, .8, "#FFD98A"); ku = lampu((-1.6, -3.2, 3.0), (0, 0, 1.0), 90, 1.6, "#FFF0DC"); lampu((2, .8, 3), (0, 0, 1), 60, .8, "#8FB4FF")
    S = [(59.75, 35, 9, (.22, -8.6, 3.15), (.22, -8.2, 3.12), (.22, 0, 3.12), (.22, 0, 3.10), (0, 0, 2), (0, 0), "halus"),
         (63.88, (44, 52), 2.4, (.30, -2.45, 1.30), (.18, -2.10, 1.30), (0, 0, 1.17), (0, 0, 1.18), lambda v: o.depan_muka(), (0, 0)),
         (66.02, 35, 9, (.22, -8.2, 3.12), (.22, -7.9, 3.05), (.22, 0, 3.10), (.22, 0, 3.02), (0, 0, 2), (0, 0), "halus")]
    kam, pot, k = syuting(T0, T1, S, isi=1.2, goyang=.002, getar=[(69.42, .05, .35)]); hemat_bayangan([ku], 20)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in B]
        if v < 63.88: z = kunci(v, (60.35, AT + .35), (62.05, AT - .75)) ; zc = z if v < 62.1 else z + (BW - .28 - z) * min(1, (v - 62.1) / .16); zs = z - .10 * max(0, v - 62.05); lh, ls = 60.3 < v and v < 62.42, v > 60.3; xc, xs = -.34 + .34 * halus(62.05, 62.25, v), .30
        elif v < 66.02: zc, zs, lh, ls, xc, xs = 0, 0, False, False, 0, 0
        else: zc = AT + .3 + (BW - .28 - AT - .3) * min(1, max(0, (v - 66.36) / .10)); zs = AT + (BW - AT) * max(0, min(1, (v - 66.45) / 2.97)); lh, ls, xc, xs = 66.36 < v < 66.56, v > 66.42, -.10, 0
        ch.matrix_world = T((xc, -.1, zc)) @ Matrix.Diagonal((1, 1, 1, 1)); ek.scale = (1, 1, .9 if (62.1 < v < 62.5 or v > 66) else .30)
        for c in ch.children: c.hide_render = not lh
        hb = 1 - halus(69.40, 69.62, v) if v > 66 else 1; su.matrix_world = T((xs, 0, zs + .26)) @ Matrix.Scale(max(.001, (1 if ls else 0) * (.85 + .06 * math.sin(v * 16)) * hb), 4)
        for i, q in enumerate(TK): s = muncul(v, 66.45 + .99 * (i + 1) - .06) * (1 + .35 * math.exp(-max(0, v - 66.45 - .99 * (i + 1)) * 7)) if v > 66.02 else .0001; q.scale = (s,) * 3
        kn = sum(math.exp(-5 * (v - q)) * (v > q) for q in (62.26, 64.05, 64.85, 66.46)); mk.data.energy = 62 * min(1.2, kn); PT(v, 1 if 63.88 <= v < 66.02 and not 65.26 < v < 65.44 and not 64.41 < v < 64.59 else 0); b = max(0, v - 69.42); dor = math.exp(-5 * b) * math.sin(b * 38) * (v > 69.42); kg = halus(69.42, 69.5, v)
        gb = 1 if v < 63.88 or v > 66.02 else 0; o.atur((0, 0, 0), 0, wajah=rupa(v, (59, "senyum"), (62.3, "kaget"), (63.9, "kaget"), (64.6, "senyum"), (66.02, "senyum"), (66.5, "bingung"), (69.42, "kaget"), lama=.1), lirik=kunci(v, (59.8, V((0, .75, 0))), (62.2, V((-.1, .75, 0))), (62.8, V((.3, .75, 0))), (63.9, V((0, .55, 0))), (66.0, V((.0, .75, 0))), (69.3, V((0, .5, 0)))).xy, kepala=(-10 * gb + 5 * dor + 5 * kg, 0, 3 * math.sin(v * 1.3)), kiri=V((.29, -.08, .50 + .22 * kg)), kanan=V((-.29, -.08, .50 + .22 * kg)), gepeng=.03 * dor, kedip=kedip(v, 61.0, 64.45, 65.3, 67.2))
    pada.periksa = cek(T0, pot, [o], wajah=[(64, 66, o)], **BOLEH)
    return pada, T1 - T0


def peta(T0=69.8, T1=74.7):
    malam(ufuk="#22306A"); rn = random.Random(12); kotak((0, 0, -.05), (60, 60, .1), bahan("tanah-peta", "#26365F", .95), tumpul=0).name = "tanah"; JL = bahan("jalan-peta", "#4A5C8F", .9); [kotak(p, u, JL, tumpul=0) for p, u in (((-1.55, 0, .006), (.34, 30, .012)), ((1.5, 0, .006), (.34, 30, .012)), ((0, -2.8, .011), (30, .34, .012)), ((0, 1.2, .011), (30, .30, .012)), ((0, 4.6, .011), (30, .34, .012)))]
    A = [bahan(f"atap-peta{i}", w, .8) for i, w in enumerate(("#B5532F", "#8C4A3A", "#C7743F", "#7A4B52"))]; D, J = bahan("dinding-peta", "#D9C6A4", .9), nyala("jendela-peta", "#FFC36B", 4); r = {}
    H0, H1 = V((-1.0, -3.55, 0)), V((1.0, 3.6, 0))
    for i in range(-11, 12):
        for j in range(-14, 17):
            x, y = i * .62 + rn.uniform(-.08, .08), j * .60 + rn.uniform(-.06, .06)
            if min(abs(x + 1.55), abs(x - 1.5)) < .42 or min(abs(y + 2.8), abs(y - 1.2), abs(y - 4.6)) < .40 or (V((x, y, 0)) - H1).length < 1.05 or (V((x, y, 0)) - H0).length < .55: continue
            h = rn.uniform(.14, .30); g = kosong("rumah_kecil"); g.matrix_world = T((x, y, 0)) @ R(rn.choice((0, 90)) + rn.uniform(-4, 4), "Z"); kotak((0, 0, h / 2), (.36, .30, h), D, induk=g, tumpul=0); bm = bmesh.new(); v = [bm.verts.new(q) for q in ((-.21, -.19, h), (.21, -.19, h), (.21, .19, h), (-.21, .19, h), (-.21, 0, h + .14), (.21, 0, h + .14))]; [bm.faces.new([v[a] for a in f]) for f in ((0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5))]; dari_bm("atap", bm, rn.choice(A), induk=g, mulus=False)
            if rn.random() < .7: kotak((rn.choice((-.08, .08)), -.152, h * .55), (.08, .01, .08), J, induk=g, tumpul=0)
    rm = kosong("rumahmu"); rm.matrix_world = T(H0) @ Matrix.Scale(1.5, 4); kotak((0, 0, .15), (.40, .32, .30), bahan("rumah-kuning", "#FFD98A", .7, Emission_Color="#FFB84A", Emission_Strength=.6), induk=rm); bm = bmesh.new(); v = [bm.verts.new(q) for q in ((-.25, -.21, .30), (.25, -.21, .30), (.25, .21, .30), (-.25, .21, .30), (-.25, 0, .48), (.25, 0, .48))]; [bm.faces.new([v[a] for a in f]) for f in ((0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5))]; dari_bm("atap", bm, bahan("atap-merah", "#E5453C", .6), induk=rm, mulus=False)
    tabung(H1, H1 + V((0, 0, .03)), .95, bahan("alun-peta", "#6FA36A", .9), seg=48); tabung(H1, H1 + V((0, 0, .62)), .06, bahan("tugu-peta", "#F2EBDD", .6), seg=16, r2=.03); bola(H1 + V((0, 0, .66)), .055, nyala("api-tugu", "#FFC64A", 8))
    TT = [bola(H0.lerp(H1, .10 + .80 * i / 22) + V((0, 0, .62)), .042, nyala("titik-jalur", "#FFD23F", 5), seg=12) for i in range(23)]; [setattr(q, "name", "diagram_titik") for q in TT]; E1, KN = nyala("tanda-km", "#FFFFFF", 1.8), nyala("angka-kuning", "#FFD23F", 2.2)
    L_ = [tulisan(s, p, u, m, (62, 0, 0), .012, huruf=HURUF) for s, p, u, m in (("RUMAHMU", H0 + V((.25, -.62, .42)), .30, E1), ("1 KM", H0.lerp(H1, .5) + V((-.72, .1, 1.0)), .52, KN), ("ALUN-ALUN", H1 + V((.10, -1.45, .55)), .34, E1))]; [setattr(q, "name", "diagram_label") for q in L_]
    B = [Mekar(H1 + V((dx, dy, 1.75 + dz)), t0, w, .85, 120, 2.0, j, i + 2, .013, 6) for i, (t0, w, j, dx, dy, dz) in enumerate(((70.3, ("#FF5A46", "#FFD36B"), "inti", 0, 0, 0), (71.3, ("#5BD6FF",), "bola", -.6, .3, .3), (72.2, ("#7BE07B",), "bola", .5, .2, .1), (73.0, ("#FFC64A",), "jurai", -.1, .1, .5), (73.7, ("#FF7FD0", "#FFE0F4"), "inti", .4, 0, .3)))]; [bpy.data.objects.remove(b.li) or setattr(b, "li", None) for b in B]
    ku = lampu((-5, -6, 8), (0, 0, 0), 900, 3, "#FFE3C2"); lampu(H1 + V((0, 0, 2.2)), H1, 60, 1, "#FFC98A")
    S = [(69.8, (28, 31), 9, (-2.2, -8.6, 4.4), (-.55, -8.4, 8.2), (-.9, -2.8, .4), (0, .10, .2), None, (0, 0), "halus")]
    kam, pot, k = syuting(T0, T1, S, isi=0, goyang=.003); hemat_bayangan([ku], 40)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in B]; dn = .03 * abs(math.sin(v * 4)); rm.matrix_world = T(H0) @ Matrix.Diagonal((1.5, 1.5, 1.5 * (1 + dn), 1))
        for i, q in enumerate(TT): s = muncul(v, 71.9 + i * .042, .2) * (1 + .5 * max(0, math.sin(v * 7 - i * .5)) ** 6 * (v > 73)); q.scale = (s,) * 3
        for q, t0 in zip(L_, (70.4, 72.75, 71.6)): q.scale = (muncul(v, t0),) * 3
    pada.periksa = cek(T0, pot, [], **BOLEH)
    return pada, T1 - T0

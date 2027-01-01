"""Detik 66,2 sampai 104,2: gelap gulita, foton, ponsel beku, dan kompor yang tak mau menyala."""
from bersama import *
from adegan_b import beku_kota
import adegan_a as A


class Redup:
    """Memadamkan seluruh dunia, menyisakan mata tokoh. u: 0 terang, 1 gelap."""
    def __init__(s, o):
        s.l = [(x.data, x.data.energy) for x in bpy.data.objects if x.type == "LIGHT"]; w = bpy.context.scene.world.node_tree; s.bg = next(n for n in w.nodes if n.type == "BACKGROUND"); s.k = s.bg.inputs[1].default_value; s.isi = s.l[-1][0]; s.m = []
        for q, w_ in ((o.putih, "#FFFFFF"), (o.kilau, "#FFFFFF")):
            m = q[0].j.o.data.materials[0].copy(); b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Emission Color"].default_value = (1, 1, 1, 1); s.m.append(b)
            for x in q: x.j.o.data.materials[0] = m
        s.air = [(b, b.inputs["Emission Strength"].default_value) for n_ in ("air-hujan",) for b in bpy.data.materials[n_].node_tree.nodes if b.type == "BSDF_PRINCIPLED"]
        s.nyala = [(e, e.inputs[1].default_value) for mt in bpy.data.materials if mt.node_tree and mt.name.startswith(("debu", "asap")) for e in mt.node_tree.nodes if e.type == "EMISSION"]
    def atur(s, u, mata=1.0):
        t = (1 - u) ** 2
        for d, e in s.l[:-1]: d.energy = e * t
        s.isi.energy *= max(t, .012 * u); s.bg.inputs[1].default_value = s.k * max(t, .0006)
        for b in s.m: b.inputs["Emission Strength"].default_value = mata * u
        for b, e in s.air: b.inputs["Emission Strength"].default_value = e * t


def tirai_gelap(a, b, lapis=(.22, .30, .45, .985)):
    """Kotak gelap bertepi lembut: tempat yang tidak punya foton."""
    m = [bahan_nyala("gelap", "#020308", 1.0, q) for q in lapis]; g = []
    for i, q in enumerate(m): e = .12 - .038 * i; c = (V(a) + V(b)) / 2; s = V(b) - V(a) + V((2 * e, 2 * e, 2 * e)); o = kotak((c.x, c.y, max(c.z, s.z / 2 + .004)), s, q, tumpul=0); o.name = "gelap_kotak"; o.visible_shadow = False; g.append(o)
    return g


def gelap(T0=66.2, T1=76.9):
    tr, H, hj = beku_kota(1200); o = hero(); X = -1.75; g = tirai_gelap((X - .72, -1.5, 0), (X + .72, .05, 2.25))
    J = Jalur((66.1, X, -5.3), (70.15, X, -.75), (74.35, X, -.75, 180), (75.29, X, .66), (75.92, X, .66, 0), (99, X, .66, 0), p=.21, cara={0: "lurus"})
    di0 = J.di
    def di(v):  # telapak terangkat lebih cepat saat mulai dan berhenti, jadi tidak menyapu lantai
        lp, ar, kk, kn, nk, ay = di0(v); f = 1 / math.sqrt(J.maju) if 0 < J.maju < 1 else 1; return lp, ar, (kk[0], kk[1], kk[2] * f), (kn[0], kn[1], kn[2] * f), nk, ay
    J.di = di
    kepala = lambda v: o.MK.translation + V((0, 0, 0)); sm = lambda d: (lambda v: J.di(v)[0] + V(d))
    S = [(66.2, 30, 4.5, sm((2.55, 1.15, 1.02)), sm((2.15, .95, 1.06)), sm((0, .10, .98)), sm((0, .06, 1.0)), kepala, (0, 0), "lurus"),
         (70.42, (40, 46), 4, (X + .22, .82, 1.14), (X + .06, .72, 1.15), (X, -.75, 1.14), (X, -.75, 1.14), kepala, (0, 0), "halus"),
         (74.26, 26, 5.0, (-.02, 3.30, 1.42), (-.42, 3.05, 1.30), (X + .10, .0, 1.12), (X + .08, .3, 1.08), lambda v: (X, .66, 1.1), (4, 0))]
    kam, pot, k = syuting(T0, T1, S); hj.kam = k; rd = Redup(o); 
    def pada(t):
        v = round(t + T0, 5); kam(v); u = halus(69.92, 70.30, v) if v < 74.26 else 0; rd.atur(u)
        for q in g: q.hide_render = v < 74.26
        kaget = halus(70.15, 70.4, v); gs = halus(72.6, 72.85, v) * (1 - halus(73.75, 73.95, v)); it = kunci(v, (76.12, 0), (76.32, 1), (76.55, 1), (76.76, 0))
        kd = max(kedip(v, 67.4, 69.2, 70.95, 71.2, 72.1, 74.05, 75.6), 1.0 if 72.75 < v < 73.70 else 0)
        rp = rupa(v, (66.2, "datar"), (69.98, "kaget"), (71.5, "bingung"), (73.72, "ngeri"), (74.3, "bingung"), (75.42, "kaget"), (76.0, "bingung"), (76.65, "senyum"), lama=.15)
        lr = kunci(v, (70.4, V((0, 0, 0))), (71.35, V((0, 0, 0))), (71.5, V((-.85, 0, 0))), (71.85, V((-.85, 0, 0))), (72.0, V((.85, 0, 0))), (72.4, V((.85, 0, 0))), (72.55, V((0, 0, 0))), (73.9, V((0, .3, 0))), (74.3, V((0, 0, 0))), (75.4, V((-.7, 0, 0))), (75.7, V((.7, 0, 0))), (75.9, V((0, 0, 0))))
        ta = tb = None
        if 69.95 < v < 74.26: G = lambda x: (x * (.12 - .02 * math.sin(v * 26) * gs), -.30, 1.10); ay = J.di(v)[5]; e = min(1, abs(J.maju)); sp = halus(69.95, 70.35, v); ta = campur_titik(campur_titik((.27 + .02 * e, .19 * ay, .48 + .16 * e), (.36, -.2, .86), sp), G(1), gs); tb = campur_titik(campur_titik((-.27 - .02 * e, -.19 * ay, .48 + .16 * e), (-.36, -.2, .86), sp), G(-1), gs)
        gerak(o, J, v, ta, tb, wajah=rp, lirik=lr.xy, kedip=kd, condong=36 * it, kepala=(0, kunci(v, (75.25, 0), (75.5, 20), (75.75, -20), (75.95, 0)), 0), siku=(.85, .5, -.3))
        lp = J.di(v)[0]; hj.sibak([(lp.x, lp.y, 1.75, .4)])
        for q in hj.o[::1] if False else (): pass
    pada.periksa = cek(T0, pot, [o], wajah=[(66.4, 69.8, o), (70.6, 74.2, o), (75.4, 75.9, o)], boleh=[("telapak_tangan", "muka")], abaikan=["gelap_"])
    return pada, T1 - T0


def zona(T0=83.0, T1=86.4):
    """Kota terbagi dua: ada foton berarti terang, tidak ada foton berarti gelap."""
    tr, H, hj = beku_kota(500); o = hero(); X = -.6; g = tirai_gelap((-2.4, -3.0, 0), (.55, -.9, 4.6), (.22, .34, .80)); gd = np.random.default_rng(3)
    J = Jalur((82.95, X, -4.45), (84.95, X, -2.25), (85.0, X, -2.25, 62), (99, X, -2.25, 62), p=.22, cara={0: "lurus"})
    ps = [p for p in gd.uniform((-2.3, -6.0, .25), (.9, -3.35, 2.6), (900, 3)) if abs(p[0] - X) > .42]; pl = []
    for p in ps:
        if all((p - q) @ (p - q) > .27 ** 2 for q in pl): pl.append(p)
    ft = Butir(len(pl), .026, "#FFC928", False, 1.3); [ft.atur(i, p) for i, p in enumerate(pl)]
    for b in ft.o:
        for q, _ in b: q.visible_shadow = False
    kepala = lambda v: o.MK.translation
    S = [(83.0, 27, 6.0, (2.55, -3.75, 1.35), (2.40, -3.02, 1.22), (-.5, -3.70, 1.02), (-.55, -2.74, 1.05), kepala, (-3, 1), "halus")]
    kam, pot, k = syuting(T0, T1, S); hj.kam = k; rd = Redup(o); putih = [b for b in (o.putih[0].j.o.data.materials[0], o.kilau[0].j.o.data.materials[0])]
    def pada(t):
        v = round(t + T0, 5); kam(v); dl = halus(84.12, 84.4, v); [setattr(b.inputs["Emission Strength"], "default_value", 7.5 * dl) for b in rd.m]
        gerak(o, J, v, wajah=rupa(v, (83, "senyum"), (84.35, "kaget"), (85.3, "bingung")), kedip=kedip(v, 83.7, 85.2, 85.4, 86.0), lirik=kunci(v, (84.8, V((0, 0, 0))), (85.0, V((.8, 0, 0))), (85.5, V((.8, 0, 0))), (85.7, V((-.8, 0, 0)))).xy)
        lp = J.di(v)[0]; hj.sibak([(lp.x, lp.y, 1.75, .4)])
    pada.periksa = cek(T0, pot, [o], abaikan=["gelap_"])
    return pada, T1 - T0


def foton(T0=76.9, T1=83.0):
    """Penampang mata: foton dari matahari memantul di apel, masuk pupil, dan membentuk gambar terbalik di retina."""
    langit("#1E3A6E", "#31559A", None, .55); kotak((0, 1.6, 0), (9, .1, 9), bahan_nyala("layar-biru", "#1B3566", .85), tumpul=0).name = "layar"; matahari(2.6, "#FFF3DA", (50, 0, 25), 3); lampu((-1.6, -3, 2.6), (0, 0, 0), 150, 2.4, "#FFF1D8"); lampu((2.2, -2.6, -.4), (.3, 0, -.3), 90, 2, "#CFE2FF"); bpy.context.scene["terang"] = .35
    E, RE = V((.38, 0, -.42)), .47; SU, AP = V((-.40, .1, 1.02)), V((-.60, 0, -.42))
    # matahari kartun
    KU = bahan("surya", "#FFC52E", .5, Emission_Color="#FFB21A", Emission_Strength=.75); from tokoh_bulat import Jala, _bulat, garis_tepi
    sg = kosong("surya"); sg.location = SU; garis_tepi(bola((0, 0, 0), .24, KU, induk=sg), .014); sinar = kosong("sinar", sg)
    for i in range(12): q = kosong("s", sinar); q.matrix_basis = R(30 * i, "Y"); garis_tepi(tabung((0, 0, .30), (0, 0, .42), .035, KU, q, 16, 0, r2=.006), .010)
    # apel
    def apel(p, r, tepi, m1="#E5382C", nm="apel"):
        g = kosong(nm); g.location = p; MM = bahan(nm + "-m", m1, .3, Coat_Weight=.6); n, k = 40, 28; ph = np.linspace(0, PI, k); rr = r * (1.0 - .16 * np.cos(ph) ** 6 * np.sign(np.cos(ph)) * 0 + .06 * np.sin(ph) - .62 * np.exp(-(ph / .36) ** 2)); u = np.linspace(0, 2 * PI, n, endpoint=False)
        pr = np.sin(ph) * r * (1.08 + .06 * np.cos(ph)); zz = np.cos(ph) * r * .95 - .34 * r * np.exp(-(ph / .42) ** 2) + .12 * r * np.exp(-((PI - ph) / .4) ** 2)
        Jala(nm + "_isi", np.stack([np.outer(pr, np.cos(u)), np.outer(pr, np.sin(u)), np.repeat(zz[:, None], n, 1)], -1), MM, g, tepi)
        tabung((0, 0, r * .55), (r * .10, 0, r * 1.12), r * .055, bahan("tangkai", "#6B4A2A", .7), g, 12); d = bola((r * .36, 0, r * 1.02), r * .30, bahan("daun-apel", "#6CC04A", .5), (1, .4, .42), g); d.rotation_euler = (0, -.5, 0); return g, MM
    ap, _ = apel(AP, .20, .012)
    # mata terbelah: setengah bola yang menghadap penonton
    PT, IR = bahan("bola-mata", "#FFFDF8", .35), bahan("dalam-mata", "#F3B7A4", .7, "#EFA48E", 5); n, k = 56, 28; th, ph = np.linspace(0, PI, k), np.linspace(0, PI, n)
    bk = lambda r: np.stack([r * np.outer(np.cos(th), np.ones(n)), r * np.outer(np.sin(th), np.sin(ph)), r * np.outer(np.sin(th), np.cos(ph))], -1)
    mt = kosong("mata"); mt.location = E; Jala("mata_dalam", bk(RE * .93), IR, mt, putar=False); Jala("mata_luar", bk(RE), PT, mt, putar=False)
    a = np.linspace(0, 2 * PI, 97); W = lambda r0, r1, y, m, nm: Jala(nm, np.stack([np.stack([r * np.cos(a), 0 * a + y, r * np.sin(a)], -1) for r in (r0, r1)]), m, mt, putar=False)
    W(RE * .93, RE * 1.0, -.002, PT, "mata_cincin"); W(RE * 1.0, RE * 1.028, -.001, bahan("tinta", "#120D0F", .9), "mata_garis"); W(RE * .915, RE * .93, -.003, bahan("tinta"), "mata_garis2")
    LS = bahan("lensa", "#A9E1FA", .08, Coat_Weight=1.0); garis_tepi(bola((-RE * .74, 0, 0), .115, LS, (.42, .55, 1.0), mt), .006)
    for s in (-1, 1): garis_tepi(kotak((-RE * .90, 0, s * .155), (.05, .05, .13), bahan("iris", "#3FA0D8", .4), rot=-14 * s, induk=mt, sumbu="Y"), .006)
    kr = gelembung("kornea", "#DDF5FF"); kr.parent = mt; kr.location = (-RE * .93, .01, 0); kr.scale = (.075, .11, .185)
    ret = kosong("retina", mt); ga, GM = apel((0, 0, 0), .125, .008, nm="bayang"); ga.parent = ret; ret.matrix_basis = T((RE * .70, -.03, 0)) @ R(180, "Y"); bb = next(q for q in GM.node_tree.nodes if q.type == "BSDF_PRINCIPLED"); bb.inputs["Emission Color"].default_value = (*hx("#FF5140"), 1)
    # foton
    N = 30; ft, fm = Butir(N, .025, "#FFD23A", False, .9), Butir(N, .025, "#FF4030", False, .7); gd = np.random.default_rng(2); h = gd.uniform(-.13, .13, N); f0 = (np.arange(N) / N + gd.uniform(0, .012, N)) % 1; PU = E + V((-RE * .93, -.03, 0))
    S = [(76.9, (27, 29), 11, (.0, -3.95, .25), (.04, -3.65, .18), (0, 0, .20), (.0, 0, .16), (0, 0, 0), (0, 0)),
         (79.15, 29, 11, (.42, -2.85, -.18), (.50, -2.60, -.28), (.26, 0, -.26), (.30, 0, -.32), (.3, 0, -.4), (-2, 1)),
         (80.78, 28, 11, (.05, -3.70, .18), (.0, -3.85, .22), (0, 0, .17), (0, 0, .19), (0, 0, 0), (0, 0))]
    kam, pot, k = syuting(T0, T1, S); HT = 81.25
    def pada(t):
        v = round(t + T0, 5); kam(v); w = waktu_dunia(v, [(80.85, 1), (HT, 0)]) - T0; sinar.rotation_euler.y = .5 * w; sg.scale = (1 + .02 * math.sin(w * 5),) * 3
        for i in range(N):
            s = f0[i] + w * .30; ada = s > 1 - .0 or True; q = s % 1; mul = min(1, max(0, (w + .55) * 1.6 - q * 1.0) * 6); A1 = AP + V((.17 * math.cos(h[i] * 3), -.12, h[i])); B0 = SU + V((.20 * math.cos(-1.9 + h[i]), -.05, .20 * math.sin(-1.9 + h[i])))
            C1 = PU + V((0, 0, -h[i] * .28)); D1 = E + V((RE * .70, -.05, -h[i] * .62)); sk = min(1, q * 14, (1 - q) * 12) * mul
            if q < .36: ft.atur(i, B0.lerp(A1, q / .36), skala=sk); fm.atur(i, D1, skala=0)
            else: p = A1.lerp(C1, (q - .36) / .34) if q < .70 else C1.lerp(D1, (q - .70) / .30); fm.atur(i, p, skala=sk); ft.atur(i, p, skala=0)
        ny = halus(78.2, 79.4, v) * (1 - halus(81.6, 82.3, v)); ret.scale = (max(.001, ny * (1 + .03 * math.sin(v * 9))),) * 3; bb.inputs["Emission Strength"].default_value = .55 * ny
    pada.periksa = cek(T0, pot, [], muncul=["molekul"], abaikan=["mata", "apel", "bayang"])
    return pada, T1 - T0


def ponsel(gambar=True):
    g = kosong("ponsel"); kotak((0, 0, 0), (.096, .014, .186), bahan("hp", "#24262E", .25, Coat_Weight=.7), induk=g, tumpul=.006).name = "ponsel_badan"
    m = bpy.data.materials.new("layar-hp"); m.use_nodes = True if not m.node_tree else m.use_nodes; nt = m.node_tree; nt.nodes.clear(); o, e, t = (nt.nodes.new("ShaderNode" + x) for x in ("OutputMaterial", "Emission", "TexImage")); t.image = bpy.data.images.load(os.path.join(D, "../assets/layar-hp.png")); e.inputs[1].default_value = .95; nt.links.new(t.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0])
    me = bpy.data.meshes.new("ponsel_layar"); x, z = .0435, .087; me.from_pydata([(-x, -.0074, -z), (x, -.0074, -z), (x, -.0074, z), (-x, -.0074, z)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], "uv", q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); l = taut(bpy.data.objects.new("ponsel_layar", me)); l.parent = g
    return g


def dapur_beku():
    """Dapur dengan kucing, cangkir, dan kopi yang masih menggantung di udara."""
    latar = ruang(); kc, (cg, ck), cp = putih(), cangkir(bahan("keramik", "#E2453A", .18, Coat_Weight=.8)), Cipratan(34); b = A.gunting_lantai(); z0 = A.tinggi_kulkas(); latar(A.WE); A.kucing_lompat(kc, A.WE, 20, z0)
    cp.atur(A.CKNOCK + V((.075, .01, .115)), halus(A.TABRAK + .02, A.WE + .10, A.WE) * 1.35); ck.hide_render = True; cg.matrix_world = T(A.CKNOCK) @ R(40, "Y") @ R(200, "Z")
    return latar, kc, cg, cp, b


def lapar(T0=86.4, T1=92.0):
    dapur_beku(); o = hero(); hp = ponsel(); L = V((1.22, .52, .009)); AR = -84; P = T(L) @ R(AR, "Z"); GR = bahan_nyala("gerutu", "#FFFFFF", 1.3, .9)
    KY = bahan("balok"); kotak((1.84, .52, 1.50), (.22, 1.55, .035), KY).name = "rak"; kotak((1.84, .52, 1.06), (.20, 1.45, .035), KY).name = "rak"
    for i, (w, y) in enumerate((("#E9604F", -.12), ("#58B08A", .10), ("#F2C14E", .96), ("#4C9BD6", 1.17))): t = .19 + .05 * (i % 2); tabung((1.84, y, 1.518), (1.84, y, 1.518 + t), .072, bahan("toples" + w, w, .25, Coat_Weight=.6)).name = "toples"; tabung((1.84, y, 1.518 + t), (1.84, y, 1.548 + t), .076, KY).name = "toples"
    for i, (w, y) in enumerate((("#FFFDF6", -.10), ("#E9857B", .04), ("#8FD0C4", .18), ("#F2A541", .90))): tabung((1.84, y, 1.078), (1.84, y, 1.17), .05, bahan("cangkir" + w, w, .2, Coat_Weight=.6), r2=.058).name = "toples"
    q = muat("polyhaven:potted_plant_04", tinggi=.34); q.location = (1.82, .54, 1.518); q = muat("polyhaven:potted_plant_02", tinggi=.36); q.location = (1.82, 1.12, 1.078); bingkai((1.94, 1.62, 1.35), .30, .36, "#D9EBD0", -90, 2); bingkai((1.94, .98, 2.20), .34, .30, "#F6D9A8", -90, 0); bingkai((1.94, .42, 2.26), .40, .32, "#BFE3EE", -90, 1)
    gr = [tali([(.022 * math.sin(q * 11), 0, .15 * q) for q in np.linspace(0, 1, 20)], .006, GR) for _ in range(4)]; kepala = lambda v: o.MK.translation + V((0, -.1, 0))
    HP1 = P @ V((-.02, -.40, .99)); LH = P.to_3x3() @ V((0, -1, 0)); MH = lambda v: hp.matrix_world.translation
    S = [(86.4, (23, 26), 4.5, (-.62, .30, .92), (-.38, .36, .98), (1.2, .54, .96), (1.2, .54, 1.0), kepala, (3, -2)),
         (88.86, (34, 38), 3.4, lambda v: P @ V((.05, -1.72, .98)), lambda v: P @ V((.0, -1.52, .96)), lambda v: P @ V((-.02, -.2, .98)), lambda v: P @ V((-.02, -.2, .97)), MH, (-4, 2)),
         (90.40, 27, 3.8, (-.30, .10, 1.08), (-.08, .22, 1.10), (1.2, .54, 1.07), (1.2, .54, 1.08), kepala, (-3, 3))]
    kam, pot, k = syuting(T0, T1, S, isi=3.0)
    def pada(t):
        v = round(t + T0, 5); kam(v); pr = math.sin(v * 24) * halus(86.7, 86.85, v) * (1 - halus(87.45, 87.7, v)); amb = halus(87.75, 88.2, v); tk = max(0, math.sin((v - 88.9) * 9)) * (88.9 < v < 90.2) + max(0, math.sin((v - 90.5) * 15)) * (90.9 < v < 91.5); go = math.sin(v * 34) * halus(91.45, 91.55, v) * (1 - halus(91.9, 92, v))
        tj = 88.86 <= v < 90.40; hpp = V((-.03, -.375, .82 + .004 * tk)) if tj else campur_titik((-.24, -.12, .62), (-.03, -.38, .88), amb) + V((.025 * go, 0, 0)); Mh = P @ T(hpp) @ (R(-8, "X") @ R(-4, "Y") if tj else R(180, "Z") @ R(-34 * amb, "X") @ R(6 * go, "Y")); hp.matrix_world = Mh @ Matrix.Scale(1.45 if tj else 1.0, 4)
        kn = Mh.translation + P.to_3x3() @ V((-.112 if tj else -.080, .015, -.06)); pt = (.10, -.24, .60)
        ktk = Mh @ (V((.092, -.058 - .05 * (1 - tk), -.085)) if tj else V((-.055, -.055 - .045 * (1 - tk), .0))); kr = (P @ V((.10 + .012 * pr, -.235, .62))).lerp(P @ V((.24, -.24, .80)), halus(88.3, 88.7, v)).lerp(ktk, (1 if tj else halus(90.6, 90.8, v)) * (1 - halus(91.4, 91.5, v)))
        o.atur(L, AR, miring=7 * halus(86.6, 86.85, v) * (1 - halus(87.5, 87.8, v)), gepeng=.028 * pr, kanan=(P @ V((-.10 - .012 * pr, -.235, .60))).lerp(kn, halus(87.46, 87.74, v)), kiri=kr, wajah=rupa(v, (86.4, "sedih"), (87.9, "senyum"), (88.8, "bingung"), (90.45, "kaget"), (91.3, "kesal")), lirik=kunci(v, (87.0, V((0, -.8, 0))), (87.7, V((0, -.5, 0))), (88.2, V((0, -.7, 0)))).xy, kepala=(kunci(v, (86.5, 6), (87.6, 6), (88.2, 10), (90.4, 5)), 0, 3 * go), kedip=kedip(v, 87.6, 88.5, 90.8), siku=(.85, .5, -.3))
        for i, q in enumerate(gr):
            z = (v - 86.72 - .16 * i) / .55; q.matrix_world = P @ T(((.25 + .13 * z) * (-1 if i % 2 else 1), -.30, .44 + .10 * z + .09 * (i // 2))) @ R(38 * (-1 if i % 2 else 1), "Y") @ Matrix.Scale(math.sin(PI * z) if 0 < z < 1 else .0001, 4)
        tampak(hp, v > 87.74)
    pada.periksa = cek(T0, pot, [o], wajah=[(86.6, 88.7, o), (90.5, 91.9, o)], boleh=[("tangan", "ponsel"), ("telapak_tangan", "torso"), ("lengan", "ponsel")], abaikan=["hw_", "gerutu"], muncul=["ponsel"], sambung=[("tangan-ponsel", lambda: o.tangan[-1].matrix_world.translation, lambda: hp.matrix_world.translation, 88.3, 91.9, .15)])
    return pada, T1 - T0


def kompor(T0=92.0, T1=104.2):
    """Meja masak bersih: tokoh di belakang meja, kompor di depan. Normal lalu beku, dengan kamera yang sama."""
    langit("#FCE7C4", "#FFF4DF", None, .75); matahari(2.9, "#FFE7C2", (52, 0, -40), 3); lampu((-1.5, -2.6, 2.4), (0, 0, .8), 60, 2.4, "#FFF6E8"); lampu((1.8, -2.0, 1.8), (0, .2, .8), 28, 2, "#DDEBFF"); bpy.context.scene["terang"] = -.12
    kotak((0, 0, -.05), (7, 7, .1), bahan("lantai-k", "#E9DCC2", .6), tumpul=0).name = "lantai"; kotak((0, .08, .30), (2.6, .62, .56), bahan("lemari-k", "#3F8FC4", .45), tumpul=.02).name = "meja"; kotak((0, .06, .605), (2.72, .74, .05), bahan("papan-k", "#DDAE72", .4, "#C99355", 4, .05, (1, 9, 9)), tumpul=.015).name = "meja_atas"
    ub, tp = bahan("ubin-dinding", "#FBF6EA", .12, Coat_Weight=.6), bahan("ubin-hias", "#8FD0C4", .12, Coat_Weight=.6); kotak((0, 1.52, 1.4), (6, .06, 2.9), bahan("nat", "#D8CDBB", .9), tumpul=0).name = "dinding"
    r = {0: Rakit(), 1: Rakit()}
    for i in range(-10, 10):
        for j in range(16): x, z, g = i * .22, .05 + j * .22, .008; r[1 if j == 5 or (i * 7 + j * 3) % 17 == 0 else 0].tambah([(x + g, 1.485, z + g), (x + .22 - g, 1.485, z + g), (x + .22 - g, 1.485, z + .22 - g), (x + g, 1.485, z + .22 - g)], [(0, 1, 2, 3)], (1, 1, 1))
    for q, m in ((0, ub), (1, tp)): r[q].jadi("ubin", [m], mulus=False)
    kotak((0, 1.36, 1.92), (2.4, .24, .04), bahan("papan-k"), tumpul=.01)
    for i, w in enumerate(("#E9604F", "#F2C14E", "#58B08A", "#4C9BD6", "#E9857B")): x = -.8 + i * .4; tabung((x, 1.36, 1.94), (x, 1.36, 2.14 + .05 * (i % 2)), .085, bahan("toples" + w, w, .25, Coat_Weight=.6)); tabung((x, 1.36, 2.14 + .05 * (i % 2)), (x, 1.36, 2.18 + .05 * (i % 2)), .088, bahan("papan-k"))
    # kompor satu tungku
    KP = V((0, .0, .632)); BJA, HT = bahan("baja-k", "#DDE3E8", .22, Metallic=.9), bahan("besi", "#2B2D33", .5); K = kosong("kompor"); K.location = KP; bpy.context.view_layer.update()
    kotak((0, 0, .05), (.52, .36, .10), bahan("badan-kompor", "#E5483A", .25, Coat_Weight=.7), induk=K, tumpul=.02).name = "kompor_badan"; tabung((0, 0, .10), (0, 0, .108), .150, BJA, K, 48).name = "kompor_piring"; tabung((0, 0, .108), (0, 0, .135), .062, HT, K, 40, .2).name = "kompor_tungku"; tabung((0, 0, .135), (0, 0, .142), .045, BJA, K, 32).name = "kompor_tutup"
    for i in range(4): q = kosong("kaki", K); q.matrix_basis = R(45 + 90 * i, "Z"); kotak((.115, 0, .152), (.12, .014, .014), HT, induk=q, tumpul=.004).name = "kompor_kaki"; kotak((.168, 0, .128), (.014, .014, .05), HT, induk=q, tumpul=.004).name = "kompor_kaki"
    kn_ = kosong("kenop", K); kn_.location = (.205, .112, .10); tabung((0, 0, 0), (0, 0, .035), .034, HT, kn_, 32).name = "kompor_kenop"; kotak((0, .012, .038), (.010, .042, .012), bahan("garis-kenop", "#FFFDF6", .5), induk=kn_, tumpul=.002).name = "kompor_kenop2"
    # api, percikan, oksigen, panas
    AB, AO = bahan_nyala("api-biru", "#2E8BFF", 2.2, .85), bahan_nyala("api-jingga", "#FFA21F", 2.4, .95); api = []
    for i in range(12):
        a = i * PI / 6; g = kosong("api"); g.matrix_world = K.matrix_world @ T((.066 * math.cos(a), .066 * math.sin(a), .122)) @ R(math.degrees(a), "Z") @ R(26, "Y")
        for m, rr, h in ((AB, .020, .10), (AO, .011, .06)): z = np.linspace(0, 1, 12); from tokoh_bulat import Jala, _pipa; j = Jala("molekul_api", _pipa(np.stack([0 * z, 0 * z, h * z], -1), rr * np.sin(np.clip(z * .93 + .07, 0, 1) * PI) ** .8 * (1 - .35 * z) + .001, 14), m, g); j.o.visible_shadow = False
        api.append(g)
    PK = [tabung((0, 0, 0), (0, 0, 1), .0032, AO, None, 8, 0, r2=.0008) for _ in range(9)]; [setattr(q, "name", "molekul_percik") for q in PK]
    gd = np.random.default_rng(6); NO = 26; ox, oxb, pn = Butir(NO, .015, "#19B3F2", nyala=.25), Butir(NO, .015, "#DCEAF2"), Butir(14, .011, "#FF7A2A", False, 1.2); sud, tg, ff = gd.uniform(0, 2 * PI, NO), gd.uniform(-.02, .30, NO), gd.uniform(0, 1, NO)
    o = hero(); L = V((0, .66, .002)); P = T(L); em = muat("grab3d:fried-chicken", tinggi=.30); em.location = (-.30, -.02, .632); [setattr(c, "name", "ember_" + c.name) for c in em.children]
    from tokoh_bulat import garis_tepi
    ay = kosong("ayam"); AM = bahan("ayam-goreng", "#C9792F", .6, "#A85E20", 26, .5); garis_tepi(bola((0, 0, 0), .062, AM, (.85, .8, 1.15), ay), .006); garis_tepi(kapsul((0, 0, -.05), (0, 0, -.125), .013, .011, bahan("tulang", "#FFF6E6", .5), 1, ay), .005); bola((0, 0, -.132), .019, bahan("tulang"), (1.3, 1, .8), ay)
    for i in range(16): a, b = gd.uniform(0, 2 * PI), gd.uniform(-1, 1); q = V((.055 * math.cos(a) * math.sqrt(1 - b * b), .052 * math.sin(a) * math.sqrt(1 - b * b), .072 * b)); bola(q, .010, bahan("es", "#E4F6FF", .15, Emission_Color="#CDEBFF", Emission_Strength=.3), (1, 1, .7), ay, 10)
    kepala = lambda v: o.MK.translation + V((0, -.1, 0)); TK = KP + V((0, 0, .14)); dkt = ((.0, -1.36, 1.02), (.0, -1.24, 1.00), (0, 0, .885), (0, 0, .885), TK)
    S = [(92.0, 31, 4.0, (.42, -1.85, 1.12), (.28, -1.55, 1.10), (0, .3, .98), (.0, .3, .98), lambda v: kepala(v), (3, -2)),
         (94.86, 32, 6.0, *dkt, (0, 0)), (99.90, 32, 6.0, *dkt, (0, 0)),
         (101.90, 35, 3.4, (-.26, -1.50, 1.08), (-.16, -1.22, 1.09), (-.03, .5, 1.05), (-.02, .5, 1.07), kepala, (-3, 2))]
    kam, pot, k = syuting(T0, T1, S, [(92.72, .006, .15), (93.4, .006, .15), (93.85, .006, .15)]); CEK = (92.72, 93.38, 93.84)
    def pada(t):
        v = t + T0; kam(v); ny = 94.86 <= v < 99.9; bk = 99.9 <= v < 101.9; dekat = ny or bk; mkn = v >= 101.9
        pt = sum(halus(c - .06, c, v) - halus(c + .10, c + .24, v) for c in CEK) if v < 94.86 else halus(95.3, 95.45, v) if ny else halus(100.05, 100.2, v) if bk else 0; kn_.rotation_euler.z = -1.35 * pt; KN = KP + V((.205, .112, .185))
        em.location.z = .632 if mkn else -4; hl = o.tampil(not dekat); K.location = KP + (V((.24, -.06, 0)) if mkn else V((0, 0, 0)))
        # percikan: menyala sekejap lalu diam di udara
        pc = [c for c in CEK if c <= v] if v < 94.86 else [95.36] if ny and v < 96.3 else [100.12] if bk and v > 100.12 else []
        for i, q in enumerate(PK):
            if pc: a, e = i * 2.4, .5 + .3 * math.sin(i * 1.7); u = min(1, (v - pc[-1]) / .07); p = KP + V((.075 + .035 * u * math.cos(a) * math.cos(e), .035 * u * math.sin(a) * math.cos(e) - .02, .150 + .045 * u * math.sin(e))); d = (p - (KP + V((.075, -.02, .148)))).normalized(); q.matrix_world = T(p) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((1.6, 1.6, .030 * u + .001, 1))
            else: q.matrix_world = T((0, 0, -9))
        nyala = halus(96.1, 96.55, v) * (.72 + .28 * halus(98.6, 99.2, v)) if ny else 0
        for i, g in enumerate(api): s = max(.0001, nyala * (1 + .16 * math.sin(v * 23 + i * 2.1) + .08 * math.sin(v * 41 + i))); g.scale = (min(1.2, nyala * 1.15) + .0001, min(1.2, nyala * 1.15) + .0001, s * 1.35)
        for i in range(NO):
            if ny:
                u = (ff[i] + (v - 94.8) * (.24 + .30 * halus(97.3, 97.8, v))) % 1; rr = .36 * (1 - u) + .05; a = sud[i] + .5 * u; p = KP + V((rr * math.cos(a), rr * math.sin(a) * .8, .13 + tg[i] * (1 - u) + .02 * math.sin(v * 4 + i))); ox.atur(i, p, (v * 90 + i * 40, i * 30, 0), min(1, u * 8, (1 - u) * 9)); oxb.atur(i, p, skala=0)
            elif bk: u = ff[i]; rr = .30 * (1 - u) + .145; a = sud[i] + .5 * u; p = KP + V((rr * math.cos(a), rr * math.sin(a) * .8, .155 + abs(tg[i]) * (1 - u * .6))); oxb.atur(i, p, (i * 40, i * 30, 0), 1); ox.atur(i, p, skala=0)
            else: ox.atur(i, (0, 0, -9), skala=0); oxb.atur(i, (0, 0, -9), skala=0)
        for i in range(14): u = (i / 14 + (v - 98.4) * .7) % 1; a = i * 2.4; pn.atur(i, KP + V((.05 * math.cos(a) * (1 + u), .05 * math.sin(a) * (1 + u), .22 + .34 * u + .0)) + V((.02 * math.sin(v * 7 + i), 0, 0)), skala=(math.sin(PI * u) * halus(98.35, 98.6, v)) if ny else 0)
        if hl:
            if not mkn:
                sb = kunci(v, (92.1, 0), (92.55, 1), (94.0, 1), (94.35, 0)); o.atur(L, 0, miring=10 * sb, kiri=(P @ V((.27, -.12, .66))).lerp(KN, sb), kanan=P @ V((-.24, -.30, .72)), wajah=rupa(v, (92, "senyum"), (92.95, "bingung"), (93.5, "kesal"), (94.05, "bingung")), lirik=(.15 * sb, -.7 * sb), kepala=(9 * sb, 0, kunci(v, (94.0, 0), (94.4, 9))), kedip=kedip(v, 92.35, 93.6, 94.5)); ay.matrix_world = T((0, 0, -9))
            else:
                g1, g2 = 102.62, 103.45; gt = kunci(v, (102.0, 0), (102.45, 1), (102.7, 1), (102.95, .55), (103.3, 1), (103.55, 1), (103.8, .5)); dg = math.sin(v * 48) * halus(102.75, 102.9, v); ky = 1 if any(a < v < a + .32 for a in (g1, g2)) else 0
                H1 = P @ campur_titik((-.24, -.42, .86), (-.055, -.345, .93), gt) + V((.004 * dg, 0, 0)); o.atur(L, 0, miring=3, gepeng=.008 * dg, kanan=H1, kiri=P @ V((.12 + .006 * dg, -.24, .74)), wajah=campur(rupa(v, (101.9, "datar"), (102.7, "sedih"), (103.6, "ngeri")), "kaget", .75 if g1 - .22 < v < g1 or g2 - .2 < v < g2 else 0), lirik=(-.1, -.5), kepala=(4, 1.6 * dg, 0), kedip=ky); ay.matrix_world = T(H1 + V((0, -.012, .115))) @ R(16, "Y")
        else: ay.matrix_world = T((0, 0, -9))
    pada.periksa = cek(T0, pot, [o], wajah=[(92.1, 94.7, o), (102.0, 102.4, o)], boleh=[("telapak_tangan", "kompor"), ("telapak_tangan", "torso"), ("telapak_tangan", "ayam"), ("lengan", "bola"), ("lengan", "kapsul"), ("telapak_tangan", "kapsul"), ("muka", "bola"), ("lengan", "kompor_kenop")], muncul=["tk_hero", "ember", "molekul", "kapsul", "bola"], abaikan=["ember", "tulang"])
    return pada, T1 - T0

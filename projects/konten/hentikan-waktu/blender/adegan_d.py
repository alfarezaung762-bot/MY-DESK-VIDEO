"""Detik 104,2 sampai 170,9: tiga bulan kemudian, kaca toko, gunting dan bantal, lalu dunia hidup lagi."""
from bersama import *
import bersama
from adegan_b import beku_kota
from adegan_c import dapur_beku
import adegan_a as A
from tokoh_bulat import Jala, _bulat, _pipa, garis_tepi


def kepala_dari(o): return lambda v: o.MK.translation + V((0, 0, 0))


def bosan(T0=104.2, T1=120.95):
    tr, H, hj = beku_kota(900, [(0, 1.2, 1.8, 1.7)]); o = gondrong(); gd = np.random.default_rng(12); Y = 1.15
    sf = muat("grab3d:chesterfield-sofa", tinggi=.66); sf.location = (0, Y - .055 + sf["ukuran"][1] / 2, .002); [setattr(c, "name", "sofa_" + c.name) for c in sf.children]; bpy.context.view_layer.update()
    h = bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph, V((0, Y + .06, 1.5)), V((0, 0, -1)))[1].z; JK = .47 - h - .01; KY = -(math.sqrt(.440 ** 2 - (.438 - JK) ** 2) - .015); TS = h + .068
    b = tr("grab3d:money-bag-stack", (1.18, 1.0, .002), -14, "uang", tinggi=.62); b = tr("grab3d:money-bag-stack", (-1.2, 1.35, .002), 20, "uang", tinggi=.5); b = tr("grab3d:fried-chicken", (-.95, .72, .002), 0, "ember", tinggi=.3); b = tr("grab3d:ramen-bowl", (.86, .52, .002), 30, "mangkuk", tinggi=.16)
    # keramaian yang membeku: ratusan patung dari delapan mesh
    pl = [(A_.translation.x, A_.translation.y) for _, _, A_ in H]
    for x, y in gd.uniform((-4.1, -11, ), (4.1, 32), (2600, 2)):
        if math.hypot(x, y - 1.0) < 2.3 or (abs(x) < 1.1 and -3.2 < y < 1.2) or (abs(x - 1.35) < 1.1 and 5.6 < y < 9) or (abs(x - 1.45) < 1.2 and 13.2 < y < 18) or (abs(x + 1.3) < 1 and (17 < y < 21 or 10.6 < y < 13)) or 2.45 < abs(x) < 3.45 or (x < -3.4 and -5.2 < y < -.2): continue
        if all((x - a) ** 2 + (y - c) ** 2 > .78 ** 2 for a, c in pl): pl.append((x, y)); i = int(gd.integers(0, 8)); i = 0 if i == 2 else i; m = H[i]; patung(m[1], T((x, y, tanah_kota(x, y) + .002)) @ R(gd.uniform(0, 360), "Z") @ Matrix.Scale(gd.uniform(.94, 1.05), 4), "ramai")
    KN = bahan("koin", "#F5BE2E", .25, Metallic=.85); koin = []
    for i in range(7): g = kosong("koin"); garis_tepi(tabung((0, -.006, 0), (0, .006, 0), .034, KN, g, 32, .2), .004); koin.append(g)
    es = muat("grab3d:ice-cream-cone", tinggi=.24); [setattr(c, "name", "es_" + c.name) for c in es.children]
    L = V((0, Y, .002)); P = T(L); kp = kepala_dari(o); PK = [P @ V((-.40 + .115 * i, -.40 + .02 * abs(i - 3), .86 + .055 * math.sin(i * 1.05))) for i in range(6)]; TK = [107.55 + .52 * i for i in range(6)]
    S = [(104.2, (40, 27), 3.6, (.20, -.35, 1.02), (.42, -1.75, 1.18), (.02, Y, .98), (.03, Y, .80), kp, (6, 0), "halus"),
         (107.36, 34, 3.4, (-.32, -.72, .98), (-.12, -.52, 1.0), (-.06, Y - .1, .92), (-.05, Y - .1, .93), lambda v: (0, Y - .3, 1.0), (-3, 2)),
         (111.10, (26, 24), 9.0, (.35, -1.7, 1.7), (.6, -9.8, 10.8), (0, Y, .9), (.1, 4.2, .2), None, (0, 0), "halus"),
         (114.22, (36, 44), 2.8, (.46, -.20, .90), (.36, -.12, .92), (-.06, Y - .06, .97), (-.06, Y - .06, .95), kp, (0, 0)),
         (116.45, (34, 41), 3.4, (0, -.95, 1.02), (0, -.90, 1.02), (0, Y, .97), (0, Y, .98), kp, (0, 0), "lurus")]
    kam, pot, k = syuting(T0, T1, S); hj.kam = k
    def pada(t):
        v = t + T0; kam(v); hela = math.sin(PI * max(0, min(1, (v - 110.15) / .9))) + math.sin(PI * max(0, min(1, (v - 106.3) / .9)))
        kn = V((-.29, -.16, TS))
        for i, (p, tk) in enumerate(zip(PK, TK)):
            if v > 107.36: d = halus(tk - .30, tk - .06, v) * (1 - halus(tk + .05, tk + .30, v)); kn = kn.lerp(T(-L) @ (p + V((-.03, .055, -.055))), d)
            koin[i].matrix_world = T(p) @ R(24 * math.sin(i * 2), "Z") if tk - .06 < v < 111.1 else (T(o.tangan[-1].matrix_world.translation + V((.03, -.055, .055))) if tk - .4 < v <= tk - .06 else T((0, 0, -5))); tampak(koin[i], tk - .4 < v < 111.1)
        tampak(koin[6], False); pegang = v >= 116.45 or 104.2 <= v < 107.36; hs = V((.17, -.36, .72 + .01 * math.sin(v * 2))) if pegang else V((.29, -.16, TS))
        es.matrix_world = P @ T(hs + V((0, -.012, .03))); tampak(es, pegang); gg = halus(119.9, 120.15, v)
        rp = rupa(v, (104.2, "datar"), (106.3, "sedih"), (107.4, "datar"), (110.2, "sedih"), (114.2, "sedih"), (116.45, "datar"), (119.95, "senyum"), lama=.3)
        lr = kunci(v, (104.4, V((0, 0, 0))), (105.2, V((-.6, -.1, 0))), (106.0, V((.6, -.2, 0))), (107.3, V((-.1, -.4, 0))), (111, V((-.1, -.4, 0))), (114.3, V((0, -.2, 0))), (115.2, V((0, -.8, 0))), (116.4, V((0, 0, 0))), (118.1, V((0, 0, 0))), (118.3, V((.8, 0, 0))), (118.75, V((.8, 0, 0))), (118.95, V((-.8, 0, 0))), (119.5, V((-.8, 0, 0))), (119.7, V((0, 0, 0))))
        o.atur(L + V((0, 0, 0)), 0, jongkok=JK, gepeng=.03 * hela, miring=4 * hela + 3, kaki_kiri=(.03, KY, 0), kaki_kanan=(-.03, KY, 0), kiri=P @ hs, kanan=P @ kn, wajah=rp, lirik=lr.xy, kepala=(6 * hela + kunci(v, (114.4, 0), (115.5, 12), (116.3, 12), (116.44, 0)), 0, kunci(v, (104.3, 10), (106, 6), (107.3, 0), (119.8, 0), (120.2, 8))), kedip=max(kedip(v, 105.0, 108.4, 109.7, 112, 115.0, 117.0, 119.72), .28 if v < 119.9 else 0))
        hj.sibak([])
    pada.periksa = cek(T0, pot, [o], wajah=[(104.5, 107.2, o), (107.6, 110.9, o), (116.6, 120.9, o)], boleh=[("tungkai", "sofa"), ("torso", "sofa"), ("pinggul", "sofa"), ("telapak_tangan", "es_"), ("telapak_tangan", "sofa"), ("lengan", "sofa"), ("sandal", "sofa"), ("telapak_tangan", "tabung")], muncul=["tabung", "es_"], abaikan=["ramai", "koin"])
    return pada, T1 - T0


def cermin(T0=120.95, T1=131.3):
    """Kaca toko. Bayangannya tokoh kembar yang dicerminkan, dan kota di balik kaca adalah pantulan jalannya."""
    tr, H, hj = beku_kota(700, [(0, 1.6, 4, 3.0)]); o, q = gondrong(), gondrong("cermin"); YK = 1.75; YH = YK - .72
    kotak((0, YK, .006), (6.4, 3.9, .02), bahan_foto("polyhaven:brick_pavement_02", 1.8, warna="#E3C9A8", campur=.45), tumpul=0).name = "trotoar_toko"
    DN, LS, KY = bahan("dinding-toko", "#2F9C8F", .6), bahan("lis-toko", "#FFF6E4", .5), bahan("kayu-toko", "#8A5A35", .5)
    for p, u in (((-2.35, YK + .12, 1.8), (1.7, .24, 3.6)), ((2.35, YK + .12, 1.8), (1.7, .24, 3.6)), ((0, YK + .12, 3.05), (3.0, .24, 1.1)), ((0, YK + .12, .17), (3.0, .24, .34))): kotak(p, u, DN, tumpul=0).name = "toko_dinding"
    for p, u in (((0, YK - .02, .36), (3.12, .34, .07)), ((0, YK, 2.48), (3.12, .30, .09)), ((-1.51, YK, 1.42), (.09, .30, 2.16)), ((1.51, YK, 1.42), (.09, .30, 2.16)), ((0, YK - .06, 3.62), (6.4, .42, .10))): kotak(p, u, LS).name = "toko_lis"
    kotak((0, YK - .05, 2.98), (2.3, .08, .52), KY).name = "toko_papan"; tulisan("TOKO KACA", (0, YK - .10, 2.98), .30, LS, huruf=HURUF, tebal=.012).name = "toko_tulisan"
    for i in range(12): kotak((-1.62 + i * .295, YK - .38, 2.60), (.295, .86, .03), bahan("kanopi%d" % (i % 2), ("#F2A541", "#FFFDF6")[i % 2], .8), rot=20, sumbu="X", tumpul=0).name = "toko_kanopi"
    kc = kotak((0, YK + .02, 1.42), (3.0, .012, 2.1), bahan_nyala("kaca-toko", "#BFE6F5", .85, .055), tumpul=0); kc.visible_shadow = False
    KL = bahan_nyala("kilap-kaca", "#FFFFFF", 1.0, .20)
    for x, w in ((-.95, .16), (-.68, .05), (.98, .11)): s = kotak((x, YK + .005, 1.42), (w, .004, 2.5), KL, rot=24, sumbu="Y", tumpul=0); s.visible_shadow = False; s.scale.z = .84; s.name = "kilap"
    J = Jalur((120.8, -2.05, YH), (123.2, 0, YH), (123.72, 0, YH, 90), (123.98, 0, YH, 180), (99999, 0, YH, 180), p=.17, tinggi=lambda x, y: .016, cara={0: "keluar" and "rem"})
    CM = lambda p: V((p[0], 2 * YK - p[1], p[2])); mk = lambda v: q.MK.translation
    S = [(120.95, 29, 4.0, lambda v: (J.di(v)[0].x + 1.25, -.95, 1.18), lambda v: (J.di(v)[0].x + 1.10, -.80, 1.16), lambda v: (J.di(v)[0].x - .12, YH + .25, 1.02), lambda v: (J.di(v)[0].x - .14, YH + .30, 1.04), kepala_dari(o), (0, 0), "lurus"),
         (124.28, (29, 32), 3.6, (-1.25, -.20, 1.32), (-1.14, -.04, 1.28), (.16, 2.4, 1.08), (.14, 2.4, 1.10), mk, (-2, 1)),
         (127.42, (25, 29), 3.0, (.06, YH + .25, 1.12), (.02, YH + .32, 1.12), (.0, 2.5, 1.06), (.0, 2.5, 1.08), mk, (3, -3)),
         (129.60, (30, 50), 3.0, (.05, YK - .02 + .9, 1.13), (.0, YK - .02 + .9, 1.13), (0, YH, 1.12), (0, YH, 1.13), kepala_dari(o), (0, 5))]
    kam, pot, k = syuting(T0, T1, S, [(129.62, .02, .45)])
    def pada(t):
        v = round(t + T0, 5); dpn = v >= 129.6; ber = 1 if v > 123.95 else 0
        for x in bpy.data.objects:
            if x.name.startswith(("toko_", "kaca", "kilap")) or x is kc: x.hide_render = dpn
        o.tampil(not 127.42 <= v < 129.6); q.tampil(not dpn)
        lm = halus(125.15, 125.45, v) * (1 - halus(126.05, 126.3, v)); rm = halus(127.55, 127.85, v) * (1 - halus(128.4, 128.6, v)); lg = halus(128.65, 128.9, v); cd = halus(126.35, 126.7, v) * (1 - halus(127.2, 127.42, v)); kg = halus(129.62, 129.74, v)
        ka = V((-.29, -.05, .54)).lerp(V((-.36, -.22, 1.02)) + V((.07 * math.sin(v * 13), 0, 0)), lm).lerp(V((-.345, -.09, .92 + .03 * math.sin(v * 10))), rm).lerp(V((-.22, -.36, .70)), lg).lerp(V((-.21, -.30, .86)), kg); ki = V((.29, -.05, .54)).lerp(V((.21, -.30, .86)), kg)
        kpl = [kunci(v, (121, 13), (122.9, 13), (123.15, 0)) + 7 * lg * (1 - kg), kunci(v, (123.35, 0), (123.62, 52), (123.80, 52), (124.05, 0)), kunci(v, (124.6, 0), (125.0, 13), (126.3, 13), (126.6, -10), (127.4, -10), (127.6, 0))]
        rp = rupa(v, (120.9, "sedih"), (123.2, "datar"), (123.7, "kaget"), (124.5, "bingung"), (126.35, "kaget"), (127.0, "bingung"), (128.55, "sedih"), (129.6, "kaget"), lama=.14); lr = kunci(v, (121, V((0, -.4, 0))), (123.1, V((0, -.4, 0))), (123.3, V((.8, 0, 0))), (124.2, V((0, 0, 0))), (128.6, V((0, 0, 0))), (128.8, V((-.5, -.8, 0))), (129.55, V((-.5, -.8, 0))), (129.62, V((0, 0, 0))))
        kd = kedip(v, 121.8, 124.7, 125.9, 127.3, 128.5, 130.7); kam(v); st = v >= 123.72
        M = gerak(o, J, v, tuple(ki) if st else None, tuple(ka) if st else None, ayun=.5, miring=8, condong=10 * cd, wajah=rp, lirik=lr.xy, kepala=tuple(kpl), kedip=kd, siku=(.85, .5, -.3))
        lp, ar, kk, kn, nk, ay = J.di(v); A3 = M
        if not dpn: q.atur(CM(M.translation), 180 - ar - 0, jongkok=turun_pinggul(kk, kn), miring=8 * min(1, J.maju) + 10 * cd, kiri=CM(o.tangan[-1].matrix_world.translation), kanan=CM(o.tangan[1].matrix_world.translation), kaki_kiri=(-kn[0], kn[1], kn[2]), kaki_kanan=(-kk[0], kk[1], kk[2]), wajah=rp, lirik=(-lr.x, lr.y), kepala=(kpl[0], -kpl[1], -kpl[2]), kedip=kd, siku=(.85, .5, -.3))
        hj.sibak([])
    pada.periksa = cek(T0, pot, [o, q], wajah=[(121.2, 123.2, o), (124.6, 129.5, q), (129.7, 131.2, o)], boleh=[("telapak_tangan", "muka"), ("lengan", "muka")], muncul=["toko", "kaca", "kilap", "kotak", "tk_"], abaikan=["kilap", "kotak"])
    return pada, T1 - T0


def _studio(warna, terang=.0):
    langit("#F4F7FB", "#FFFFFF", None, .7); kotak((0, 2.2, 0), (12, .1, 12), bahan_nyala("layar" + warna, warna, .95), tumpul=0).name = "layar"; matahari(2.8, "#FFF0D8", (48, 0, -30), 3); lampu((-1.8, -3.2, 2.6), (0, 0, 0), 95, 2.4, "#FFF6E8"); lampu((2.2, -2.6, .3), (0, 0, 0), 45, 2, "#DDEBFF"); bpy.context.scene["terang"] = terang


def sel(T0=131.3, T1=137.8):
    """Atas: jam dunia diam. Bawah: sel tubuh terus membelah lalu menua. Setelah itu jam pasir umur."""
    _studio("#F7B9A6", .05); atas = kotak((0, 1.9, 2.4), (12, .1, 4.0), bahan_nyala("layar-beku", "#9CC3E0", .95), tumpul=0); atas.name = "layar_beku"; grs = kotak((0, 1.0, .40), (12, .02, .035), bahan_nyala("garis-bagi", "#FFFFFF", 1.0), tumpul=0); grs.name = "layar_garis"
    jm = Jam(T((0, .2, 1.12)) @ R(90, "X"), .42); garis_tepi(tabung((0, 0, -.03), (0, 0, .02), .197, bahan("bingkai-jam"), jm.g, 56), .010); gd = np.random.default_rng(4)
    ES = bahan("es-jam", "#EAF7FF", .1, Emission_Color="#CFEBFF", Emission_Strength=.25, Coat_Weight=1.0)
    for i in range(16): a = PI + PI * i / 15; h = .06 + .08 * abs(math.sin(i * 1.7)); garis_tepi(kapsul((.44 * math.cos(a), .12, 1.12 + .44 * math.sin(a)), (.44 * math.cos(a), .12, 1.12 + .44 * math.sin(a) - h), .030, .004, ES, 1, None, 14), .006)
    # sel: tiap sel membelah pada gilirannya
    MU, TU = [bahan("sel-" + c, c, .35, Coat_Weight=.5, Subsurface_Weight=.15) for c in ("#F58CA0", "#B9A59A")]; IN, IT = bahan("inti", "#B23A66", .4), bahan("inti-tua", "#6E5A52", .6)
    pos = [(-.46, -.06), (-.16, .10), (.16, -.02), (.47, .08), (-.32, -.42), (.0, -.34), (.33, -.40), (-.55, -.74), (-.18, -.76), (.16, -.74), (.52, -.76)]; S_ = []
    for i, (x, z) in enumerate(pos):
        for j in (0, 1):
            g = kosong("sel"); r = .150; b = bola((0, 0, 0), r, MU, induk=g); e = garis_tepi(b, .010); n = bola((.02, -r * .80, .015), .058, IN, (1, .5, 1), g); b2 = bola((0, 0, 0), r, TU, induk=g); garis_tepi(b2, .010); n2 = bola((.02, -r * .80, .015), .050, IT, (1, .5, .8), g)
            kr = [tali([(r * 1.0 * math.sin(a) * math.cos(c), -r * 1.012 * math.cos(a), r * 1.0 * math.sin(a) * math.sin(c)) for a in np.linspace(.45, .95, 8)], .0045, IT, induk=g) for c in (.3, 1.6, 2.7, 4.1, 5.3)]; S_.append((g, (b, *[y for y in bpy.data.objects if y.name.startswith("bola_tepi") and y.data is b.data], n), (b2, *[y for y in bpy.data.objects if y.name.startswith("bola") and y.data is b2.data and y is not b2], n2, *kr), i, j))
    # jam pasir umur
    JP = kosong("jam_pasir"); KY, KC, PS = bahan("kayu-jam", "#9A5B34", .45, Coat_Weight=.4), gelembung("kaca-pasir", "#DDF5FF"), bahan("pasir", "#F5B53C", .7, "#E39A22", 40, .3); bpy.data.objects.remove(KC); KM = bpy.data.materials["kaca-pasir"]
    for z in (-.72, .72): garis_tepi(tabung((0, 0, z - .045), (0, 0, z + .045), .46, KY, JP, 56, .3), .012)
    for a in (40, 140, 220, 320): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); garis_tepi(tabung((.38 * c, .38 * s, -.68), (.38 * c, .38 * s, .68), .034, KY, JP, 20), .009)
    zz = np.linspace(-.66, .66, 60); rk = .035 + .30 * np.clip(np.abs(zz) / .66, 0, 1) ** .55 * np.where(np.abs(zz) > .60, np.sqrt(np.clip(1 - ((np.abs(zz) - .60) / .075) ** 2, 0, 1)), 1); rk[np.abs(zz) < .02] = .03; an = np.linspace(0, 2 * PI, 48, endpoint=False)
    kl = Jala("kaca_pasir", np.stack([np.outer(rk, np.cos(an)), np.outer(rk, np.sin(an)), np.repeat(zz[:, None], 48, 1)], -1), KM, JP, 0); kl.o.visible_shadow = False
    rz = lambda z: np.interp(z, zz, rk) * .93; ps1, ps2 = (Jala("pasir", np.zeros((26, 48, 3)) + np.linspace(0, 1e-3, 26)[:, None, None], PS, JP) for _ in (0, 1)); alir = tabung((0, 0, -.60), (0, 0, .02), .012, PS, JP, 16, 0); bt = [bola((0, 0, 0), .011, PS, induk=JP, seg=8) for _ in range(16)]
    def isi(j, a, b, cekung):
        z = np.linspace(a, max(a + 1e-3, b), 20); r = rz(z); q = np.linspace(1, 0, 6); P = np.stack([np.outer(r, np.cos(an)), np.outer(r, np.sin(an)), np.repeat(z[:, None], 48, 1)], -1); tp = np.stack([np.outer(r[-1] * q, np.cos(an)), np.outer(r[-1] * q, np.sin(an)), np.repeat((z[-1] + cekung * (1 - q))[:, None], 48, 1)], -1); j.atur(np.concatenate([P, tp]))
    o = gondrong(); S = [(131.3, 30, 9.0, (.0, -4.05, .42), (.0, -3.80, .36), (0, 0, .34), (0, 0, .28), (0, 0, .3), (0, 0)), (133.35, (34, 38), 6.5, (.10, -2.75, -.22), (.0, -2.45, -.28), (.02, 0, -.30), (.0, 0, -.32), (0, -.1, -.3), (-2, 2)), (135.28, (27, 30), 7.0, (.05, -3.05, 1.02), (-.05, -2.80, .98), (-.02, 0, .94), (-.02, 0, .92), (0, -.2, .95), (2, -2))]
    kam, pot, k = syuting(T0, T1, S); L = V((-.42, .30, 0)); P = T(L) @ R(34, "Z")
    pc = {i: 131.75 + .42 * ((i * 4) % 11) for i in range(11)}
    def pada(t):
        v = t + T0; kam(v); b = v >= 135.28; jm.atur(12.0, 1.2 * math.sin(v * 38) * (.4 + .6 * (math.sin(v * 3) > .6)))
        for x in (atas, grs): x.hide_render = b
        for x in jm.g.children_recursive: x.hide_render = b
        for x in bpy.data.objects:
            if x.data and x.type == "MESH" and x.data.materials and x.data.materials[0] is ES: x.hide_render = b
        for g, mu, tu, i, j in S_:
            x, z = pos[i]; u = halus(pc[i], pc[i] + .55, v); tua = v > pc[i] + 1.5; gy = .012 * math.sin(v * 5 + i * 2 + j); d = .085 * u * (1 if j else -1); aa = i * 1.1; sk = (1 - .16 * u) * (1 + .05 * math.sin(v * 7 + i)); q = 1 + .20 * math.sin(PI * u)
            g.matrix_world = T((x + d * math.cos(aa) + gy, .02 * j, z + d * math.sin(aa) * .7 + .01 * math.cos(v * 4 + i))) @ R(-math.degrees(aa) * .6, "Y") @ Matrix.Diagonal((sk * q, sk, sk / q, 1)) if not b else T((0, 0, -9))
            for y in mu: y.hide_render = bool(b or tua or (j and u <= 0))
            for y in tu: y.hide_render = bool(b or not tua or (j and u <= 0))
        JP.location = (.27, 0, .82) if b else (0, 0, -9); u = halus(135.2, 137.9, v) * .75 + .15; isi(ps1, .03, .60 - .50 * u, -.06 - .05 * u); isi(ps2, -.655, -.62 + .40 * u, .07)
        for i, x in enumerate(bt): f = (i / 16 + v * 2.2) % 1; x.location = (.010 * math.sin(i * 3), .010 * math.cos(i * 5), .0 - .55 * f * f)
        if o.tampil(b): tk = halus(135.5, 135.75, v); o.atur(L, 34, miring=6 * tk, kiri=P @ V((.20, -.30, .84)).lerp(V((.21, -.31, .90)), tk), kanan=P @ V((-.21, -.31, .90)), wajah=rupa(v, (135.2, "bingung"), (135.55, "ngeri")), lirik=(.3, -.1 + .3 * math.sin(v * 5)), kepala=(0, 0, 3 * math.sin(v * 9)), kedip=kedip(v, 136.4))
    pada.periksa = cek(T0, pot, [o], wajah=[(135.5, 137.7, o)], boleh=[("telapak_tangan", "muka")], muncul=["bola", "tk_", "tali", "layar", "kotak", "kapsul", "tabung"], abaikan=["bola", "tali", "tabung", "kapsul", "pasir", "kaca", "kotak", "layar"])
    return pada, T1 - T0


def mohon(T0=140.05, T1=147.35):
    latar, kc, cg, cp, bn = dapur_beku(); o = gondrong(); kp = kepala_dari(o); kk_ = kc.kp.matrix_world.translation.copy()
    J = Jalur((139.95, -1.62, .42), (140.75, .15, .58), (141.85, .15, .58, 82), (999, .15, .58, 82), p=.22, cara={0: "lurus"}); asli = J.di
    def geser(v):  # "geser ke samping": satu loncatan kecil sambil tetap menghadap kamera
        h = asli(v)
        if v < 141.98: return h
        p = loncat(v, 141.98, 142.34, (.15, .58, 0), (.15, .82, 0), .09); return V((p.x, p.y, h[0].z)), h[1], (0, 0, 0), (0, 0, 0), p.z, 0
    J.di = geser
    S = [(140.05, 24, 4.2, (1.80, .30, 1.22), (1.72, .38, 1.18), (-.4, .42, 1.00), (.1, .56, 1.02), kp, (4, -2)),
         (141.75, (27, 33), 3.2, (1.82, .62, 1.10), (1.74, .72, 1.12), (.15, .74, 1.02), (.15, .82, 1.06), kp, (-2, 1))]
    kam, pot, k = syuting(T0, T1, S)
    def pada(t):
        v = round(t + T0, 5); kam(v); kepl = halus(140.75, 141.0, v) * (1 - halus(141.75, 142.0, v)); do = halus(142.9, 143.3, v) * (1 - halus(146.1, 146.6, v)); gt = math.sin(v * 38) * .006 * halus(144.2, 144.5, v) * (1 - halus(145.4, 145.6, v)); lm = halus(146.2, 146.7, v)
        ki = V((.29, -.05, .54)).lerp(V((.27, -.16, .96)), kepl).lerp(V((.040, -.335 + gt, .90)), do); ka = V((-.29, -.05, .54)).lerp(V((-.27, -.16, .96)), kepl).lerp(V((-.040, -.335 + gt, .90)), do); jl = v < 140.75
        pj = halus(143.02, 143.12, v); ing = 145.25 < v < 145.95; kd = (0.0, 1.0) if ing else (1.0 if 143.05 < v < 146.15 else kedip(v, 141.3, 142.3, 146.9))
        gerak(o, J, v, None if jl else tuple(ki), None if jl else tuple(ka), miring=9, condong=7 * lm, wajah=rupa(v, (140, "ngeri"), (141.75, "bingung"), (143.0, "sedih"), (145.2, "bingung"), (146.1, "sedih"), lama=.12), lirik=(-.85, -.2) if ing else kunci(v, (140.8, V((0, 0, 0))), (141.0, V((-.8, 0, 0))), (141.3, V((.8, 0, 0))), (141.6, V((0, 0, 0))), (146.1, V((-.7, 0, 0))), (146.6, V((0, -.7, 0)))).xy, kepala=(kunci(v, (143.0, 0), (143.4, -9), (146.0, -9), (146.6, 13)), kunci(v, (140.8, 0), (141.05, -22), (141.4, 22), (141.7, 0)), 4 * math.sin(v * 3) * do), kedip=kd, gepeng=.03 * lm, siku=(.85, .5, -.3))
    pada.periksa = cek(T0, pot, [o], wajah=[(140.8, 147.3, o)], boleh=[("telapak_tangan", "muka"), ("telapak_tangan", "telapak_tangan"), ("lengan", "muka")], abaikan=["hw_"])
    return pada, T1 - T0


def lari(T0=137.8, T1=140.05):
    tr, H, hj = beku_kota(1500); o = gondrong(); J = Jalur((137.7, -.25, 5.6), (140.3, -.25, -1.6), p=.30, cara={0: "lurus"}); g = lambda d: (lambda v: J.di(v)[0] + V(d))
    S = [(137.8, 26, 4.5, g((.55, -2.25, .72)), g((-.10, -1.85, 1.02)), g((0, 0, .98)), g((0, 0, 1.02)), kepala_dari(o), (-6, 5), "lurus")]
    kam, pot, k = syuting(T0, T1, S, [(137.8, .010, 2.4)]); hj.kam = k
    def pada(t):
        v = t + T0; kam(v); a = math.sin(v * 15); gerak(o, J, v, (.36, -.16 + .1 * a, .98 + .06 * a), (-.36, -.16 - .1 * a, .98 - .06 * a), miring=12, wajah="ngeri", samping=4 * a, kepala=(-6, 0, -4 * a)); lp = J.di(v)[0]; hj.sibak([(lp.x, lp.y - d, 1.75, .45) for d in (0, .25, .5)] + [(lp.x, lp.y + .3 * i, 1.75, .42) for i in range(1, 24)])
    pada.periksa = cek(T0, pot, [o], wajah=[(137.9, 140, o)])
    return pada, T1 - T0


UJUNG = V((-.345, -.70, .355))   # ujung gunting


def _bantal():
    g = kosong("bantal"); a = _bulat((.235, .185, .075), 48, 28, .72); m = bahan_pola("bantal", "#B79BE8", "#EFE6FF", .06, .4); Jala("bantal_isi", a, m, g, .010, np.stack([a[..., 0], a[..., 1]], -1))
    for x in (-1, 1):
        for y in (-1, 1): bola((.20 * x, .155 * y, 0), .020, bahan("kancing-bantal", "#F2C14E", .6), induk=g)
    return g


def gunting(T0=147.35, T1=156.1):
    latar, kc, cg, cp, (bn, gt) = dapur_beku(); o = gondrong(); bt = _bantal(); kp = kepala_dari(o); D0, G0, B0 = kc.badan.o, gt.matrix_world.copy(), bn.location.copy()
    a, b = V((-.46, -.47, .80)), UJUNG; ttk = [bola((0, 0, 0), .0115, bahan_nyala("jalur", "#FF3B30", 1.6), seg=12) for _ in range(13)]; [setattr(q, "name", "jalur") for q in ttk]
    kil = [bola((0, 0, 0), 1, bahan_nyala("kilau-tajam", "#FFFFFF", 2.5), seg=12) for _ in range(2)]; [setattr(q, "name", "jalur_kilau") for q in kil]
    LA, LB = V((-.05, .52, .009)), V((-.15, -1.02, KARPET)); PB = T(LB) @ R(-136, "Z"); SP = R(-136, "Z").to_3x3()
    S = [(147.35, 25, 5.6, (-.46, -2.28, .36), (-.42, -2.08, .34), (-.25, -.5, .62), (-.25, -.52, .60), lambda v: kp(v) if v < 149.4 else kk(v), (4, 0), "halus"),
         (150.35, (30, 44), 3.6, (.10, -1.60, .46), (.02, -1.44, .40), (-.34, -.62, .72), (-.355, -.70, .33), UJUNG, (-4, 2), "halus"),
         (153.55, (24, 25.5), 5.0, (-1.56, -.16, .50), (-1.46, -.24, .50), (-.22, -.98, .56), lambda v: (-.22, -.98, .57 + .17 * halus(155.45, 155.85, v)), lambda v: (-.2, -.95, .6), (3, -1))]
    kk = lambda v: kc.kp.matrix_world.translation; kam, pot, k = syuting(T0, T1, S)
    def pada(t):
        v = round(t + T0, 5); kam(v); akhir = v >= 153.55; mun = halus(149.55, 149.75, v)
        for i, q in enumerate(ttk): s = i / 12; p = a.lerp(b, s) + V((.10 * math.sin(PI * s), .03 * math.sin(PI * s), .05 * math.sin(PI * s))); n = halus(150.55 + .07 * i, 150.70 + .07 * i, v) * (1 - halus(153.4, 153.55, v)); q.matrix_world = T(p) @ Matrix.Scale(max(.0001, n * (1 + .25 * math.sin(v * 11 - i * .8))), 4)
        kl = max(0, math.sin((v - 151.55) * PI / .55)) if 151.55 < v < 152.10 else max(0, math.sin((v - 152.7) * PI / .5)) if 152.7 < v < 153.2 else 0
        for j, q in enumerate(kil): q.matrix_world = T(b) @ R(45 + 90 * j + 60 * (v - 151), "Y") @ Matrix.Diagonal((.0035 * kl + 1e-5, .0035 * kl + 1e-5, .085 * kl + 1e-5, 1))
        if not akhir:
            P = T(LA) @ R(-10, "Z"); o.atur(LA, -10, jongkok=kunci(v, (147.7, .02), (148.5, .19)), miring=kunci(v, (147.5, 0), (148.6, 9), (149.5, 12)), kiri=P @ V((.27, -.12, .46)).lerp(V((.345, -.12, .80)), mun), kanan=P @ V((-.27, -.12, .46)).lerp(V((-.345, -.12, .80)), mun), wajah=rupa(v, (147.3, "sedih"), (148.1, "bingung"), (149.55, "kaget")), lirik=kunci(v, (147.7, V((0, -.4, 0))), (148.2, V((-.4, -.2, 0))), (149.2, V((-.4, -.3, 0))), (149.5, V((-.2, -.9, 0)))).xy, kepala=(kunci(v, (147.6, 6), (149.3, 8), (149.6, 16)), 0, 0), kedip=kedip(v, 148.0, 149.0)); gt.matrix_world = G0; tampak(gt, True); bn.location = B0; bt.location = (0, 0, -5)
        else:
            am = halus(153.60, 153.86, v); bw = halus(153.90, 154.32, v); tb = halus(154.42, 154.95, v); tp = max(0, math.sin((v - 155.02) * 14)) * (155.02 < v < 155.5); lg = halus(155.55, 155.85, v)
            PG, PJ = G0.translation + V((.06, -.02, .02)), PB @ V((-.56, -.06, .42)); hb = PG.lerp(PJ, bw); awal = PB @ V((-.26, -.30, .42)); ka = awal.lerp(PG, am).lerp(PJ, bw) if v < 154.42 else PJ.lerp(PB @ V((-.24, -.22, .46)), halus(154.42, 154.9, v))
            gt.matrix_world = T(hb) @ Matrix.Rotation(math.radians(58 * bw), 4, V((-.72, -.69, 0))) @ T(-PG) @ G0; tampak(gt, v < 154.36); bn.location = B0.lerp(B0 + V((-.10, .34, 0)), halus(153.95, 154.30, v))
            bp = (PB @ V((.52, -.26, .40))).lerp(V((-.33, -.66, .100)), tb) + SP @ V((.10 * math.sin(PI * tb), -.13 * math.sin(PI * tb), .17 * math.sin(PI * tb ** .8))); bp.z = max(bp.z, .100 + .36 * (1 - halus(154.62, 154.96, v)) * halus(154.42, 154.6, v)); hd = SP @ V((-.17, .08, .06)).lerp(V((.0, .190, .110)), tb); bt.matrix_world = T(bp) @ R(26 * (1 - tb), "X") @ Matrix.Diagonal((1, 1, 1 - .22 * tp, 1)); ki = bp + hd + V((0, 0, -.03 * tp)) if v < 155.55 else (bp + hd).lerp(PB @ V((.18, -.31, .80)), lg)
            o.atur(LB, -136, kaki_kanan=(-.04, .11, 0), kaki_kiri=(.02, -.02, 0), jongkok=.15 - .06 * lg, miring=27 - 17 * lg, kiri=ki, kanan=ka.lerp(PB @ V((-.24, -.26, .60)), lg), wajah=rupa(v, (153.5, "ngeri"), (154.9, "bingung"), (155.55, "senyum")), lirik=(0, -.7 * (1 - lg)), kepala=(6 - 6 * lg, 20 * lg, 0), kedip=kedip(v, 155.5))
    pada.periksa = cek(T0, pot, [o], wajah=[(147.8, 149.3, o)], boleh=[("telapak_tangan", "gunting"), ("jempol", "gunting"), ("telapak_tangan", "bantal"), ("jempol", "bantal"), ("telapak_tangan", "tabung"), ("telapak_tangan", "cincin"), ("telapak_tangan", "tali"), ("lengan", "bantal"), ("telapak_tangan", "muka")], abaikan=["hw_", "jalur", "bola", "tali", "tabung"], muncul=["gunting", "tabung", "tali", "cincin", "bantal", "bola"], sambung=[("tangan-gunting", lambda: o.tangan[-1].matrix_world.translation, lambda: gt.matrix_world @ (G0.inverted() @ (G0.translation + V((.06, -.02, .02)))), 153.9, 154.35, .06)])
    return pada, T1 - T0


def hidup1(T0=156.1, T1=158.05):
    """Jarum jam bergerak lagi, kopi tumpah ke lantai, kucing mendarat di bantal."""
    latar, kc, cg, cp, (bn, gt) = dapur_beku(); o = gondrong(); bt = _bantal(); tampak(gt, False); bn.location = (-.52, -.50 + .02, KARPET); gn = bola((.42, -.33, .020), 1, bahan("kopi-cair"), seg=40); gn.name = "kopi_genangan"; JM = V((.18, 1.70, 2.36)); LB = V((-.38, .20, .009)); PB = T(LB); H = 157.02; PJ = V((-.33, -.66, .100)); K0 = V((-.4, -.45, .93)); cb = cg.matrix_world.copy()
    S = [(156.1, (50, 58), 3.5, (.34, .42, 2.26), (.30, .50, 2.28), JM, JM, JM, (3, 0)), (156.92, (24, 27), 5.6, (-.02, -2.35, .66), (-.12, -2.12, .56), (-.10, -.45, .74), (-.17, -.45, .60), lambda v: (-.3, -.45, .6), (-3, 2))]
    kam, pot, k = syuting(T0, T1, S, [(157.38, .012, .3)], isi=13.0)
    def pada(t):
        v = round(t + T0, 5); w = max(0, v - H); kam(v); latar(A.WE + w * 1.0, v, 0); s = v - 156.1; latar.jam.atur(12.0, 1.8 * math.sin(v * 46) * halus(156.15, 156.5, v)) if v < 156.62 else latar.jam.atur(13.0 + (v - 156.62) * 1.6)
        u = min(1, w / .36); jt = u * u; land = max(0, w - .36); pk = math.exp(-land * 5.5) * math.sin(land * 17) if land else 0; p = K0.lerp(PJ + V((-.02, 0, .245)), u); p.z = K0.z + (PJ.z + .245 - K0.z) * jt + .035 * max(0, pk); lj = 1 - halus(.18, .42, w)
        d = V((.93, -.22, -.08)).lerp(V((.80, -.60, 0)), halus(.1, .5, w)); kc.atur(T(p) @ d.to_track_quat("X", "Z").to_matrix().to_4x4(), lj, 2 + w * 5, kaget=.75 * (1 - halus(.6, .9, w)), kedip=1.0 if .38 < w < .62 else 0)
        bt.matrix_world = T(PJ) @ Matrix.Diagonal((1 + .10 * abs(pk), 1 + .10 * abs(pk), 1 - .34 * math.exp(-land * 4) * (land > 0) - .10, 1)); cp.atur(A.CKNOCK + V((.075, .01, .115)), halus(A.TABRAK + .02, A.WE + .10, A.WE) * 1.35, w if w > 0 else 0, .03)
        gn.scale = V((.34, .22, .006)) * max(1e-4, halus(.30, .75, w)); z = max(.092, .80 - 4.9 * w * w); hz = max(0, w - .39); cg.matrix_world = T((.04 + .06 * min(w, .55), -.49 - .10 * min(w, .55), z + .10 * max(0, math.sin(hz * 12)) * math.exp(-hz * 6))) @ R(40 + 50 * min(1, w / .39), "Y") @ R(200, "Z")
        kg = halus(157.42, 157.6, v); o.atur(LB, 0, jongkok=.10, miring=10 - 6 * kg, kiri=PB @ V((.20, -.31, .82)).lerp(V((.34, -.20, .96)), kg), kanan=PB @ V((-.20, -.31, .82)).lerp(V((-.34, -.20, .96)), kg), wajah=rupa(v, (156, "ngeri"), (157.42, "tawa"), lama=.12), lirik=(0, -.4), kepala=(6 - 8 * kg, 0, 0))
    pada.periksa = cek(T0, pot, [o], boleh=[("telapak_tangan", "muka"), ("telapak_tangan", "hw_")], abaikan=["hw_", "cangkir", "bola", "tali", "tabung", "cincin", "gunting"], muncul=["kopi"])
    return pada, T1 - T0


class KotaHidup:
    """Kota yang sama, tetapi warganya hidup. perbarui(w) memakai waktu dunia, jadi bisa dihentikan lagi."""
    def __init__(s, n=900, pelari=(.15, 9.0)):
        s.pl = pelari
        s.tr = kota(); s.hj = Hujan(n=n, r=.0085); s.b = Burung((-3.5, 9.5, 3.4), (1.1, -.9, .12), 7, (2.0, 2.0, .7), .24, "#F7F5F0", 8); s.d = Daun(((-3, 1, .4), (3, 11, 3.4)), 26, .085); s.a = Asap((3.3, .15, 1.35), .7, .05, 4, .25)
        s.o = {k: warga(k) for k in ("kantor", "ibu", "anak", "gadis", "kakek", "pelari", "pedagang")}; s.py = payung(Matrix()); s.bl = bola((0, 0, 0), .13, bahan("bola", "#E5382C", .3, Coat_Weight=.6)); s.bl.name = "bola_main"
        s.mb = next(o for o in bpy.data.objects if o.name.startswith("1960s-compact-car") and o.location.y > 15)
    def perbarui(s, w, geser=0.0):
        s.hj.perbarui(w); s.b.perbarui(w); s.d.perbarui(w); s.a.perbarui(w); O = s.o
        def jl(n, x, y, ar, laju, p=.22, **k): r = math.radians(ar); d = laju * w; berjalan(O[n], (x + math.sin(r) * d, y - math.cos(r) * d, k.pop("z", .002)), ar, d / (4 * p * O[n].skala), 1, panjang=p, **k)
        jl("kantor", -1.35, 1.2, 176, 1.7, .27, wajah="senyum"); jl("pelari", *s.pl, -4, 1.9, .28, wajah="tawa"); jl("kakek", -3.45, 6.4, 6, .55, .14, z=.112, wajah="senyum", ayun=.5); yb = -1.0 + .8 * w; M = T((-3.5, yb, .112)) @ R(180, "Z"); jl("ibu", -3.5, -1.0, 180, .8, .2, z=.112, wajah="senyum", kanan=M @ V((-.20, -.27, .98))); s.py.matrix_world = M @ T((-.20, -.29, 1.62)) @ R(4 * math.sin(w * 3), "Y")
        f = (w * 1.05) % 1; h = max(0, math.sin(PI * f)) * .30; P = T((1.0, 4.6, .002)) @ R(-22, "Z"); bz = 1.42 + .95 * 4 * f * (1 - f); O["anak"].atur((1.0, 4.6, .002 + h * .55), -22, wajah="tawa", kiri=P @ V((.24, -.12, .84 + h * .55)), kanan=P @ V((-.24, -.12, .84 + h * .55)), kepala=(-10, 0, 0), jongkok=.04 * (h < .05)); s.bl.matrix_world = P @ T((0, -.28, bz - .10)) @ R(w * 200, "X")
        P = T((3.4, 3.6, .112)) @ R(-40, "Z"); O["gadis"].atur((3.4, 3.6, .112), -40, wajah="tawa", kanan=P @ V((-.33, -.10, 1.02 + .0)) + V((.05 * math.sin(w * 11), 0, 0)), kepala=(0, 0, 5 * math.sin(w * 4))); P = T((3.75, -1.15, .112)) @ R(-120, "Z"); O["pedagang"].atur((3.75, -1.15, .112), -120, wajah="tawa", kiri=P @ V((.30, -.16, .98)) + V((0, .05 * math.sin(w * 9), .03 * math.sin(w * 9))), kanan=P @ V((-.2, -.3, .7)))
        s.mb.location.y = 19 - 1.3 * w


def hidup2(T0=158.05, T1=159.62):
    K = KotaHidup(1100); S = [(158.05, 24, 7.0, (.25, -3.3, 1.35), (-.05, -2.2, 1.75), (-.1, 4, 1.35), (-.1, 4.5, 1.25), (0, 3, 1), (-2, 2), "lurus")]; kam, pot, k = syuting(T0, T1, S); K.hj.kam = k
    def pada(t): v = round(t + T0, 5); kam(v); K.perbarui(v - 157.6)
    pada.periksa = cek(T0, pot, [K.o["kantor"], K.o["anak"], K.o["pelari"]], abaikan=["bola"], boleh=[("telapak_tangan", "payung")], lompat=[(158, 160)])
    return pada, T1 - T0


def selamat(T0=159.62, T1=165.45):
    """Rambutnya kembali seperti semula, lalu memeluk kucing yang selamat."""
    latar = ruang(); o, g = hero(), gondrong(); kc = putih(); bt = _bantal(); PJ = V((-.33, -.66, .100)); LB = V((.34, -.52, KARPET)); L2 = V((-.05, .02, .012)); kp = lambda v: (o if v > 160.2 else g).MK.translation
    pf = [bola((0, 0, 0), 1, bahan("kepul", "#FFFFFF", .9, Emission_Color="#FFFFFF", Emission_Strength=.35), seg=20) for _ in range(16)]; [setattr(q, "name", "molekul_kepul") for q in pf]; gd = np.random.default_rng(3); ar = gd.normal(size=(16, 3)); ar /= np.linalg.norm(ar, axis=1)[:, None]
    HT = bahan("hati", "#FF5C77", .35, Coat_Weight=.6); hati = []
    for i in range(6):
        q = np.linspace(0, 2 * PI, 60, endpoint=False); X, Z = 16 * np.sin(q) ** 3, 13 * np.cos(q) - 5 * np.cos(2 * q) - 2 * np.cos(3 * q) - np.cos(4 * q); lp = [np.stack([X * k, 0 * X + y, Z * k], -1) for k, y in ((.02, -.28), (.6, -.24), (.92, -.10), (1.0, 0), (.92, .10), (.02, .24))]; h = kosong("hati"); Jala("molekul_hati", np.stack(lp) * np.array([1 / 17, .5, 1 / 17]), HT, h, .10); hati.append(h)
    S = [(159.62, 27, 4.0, (.10, -2.05, .98), (.02, -1.85, .98), (-.05, 0, 1.0), (-.05, 0, 1.02), kp, (-3, 3)),
         (161.12, (29, 32), 3.6, (-.46, -2.30, .70), (-.38, -2.10, .68), (-.33, -.4, .68), (-.33, -.4, .68), lambda v: kc.kp.matrix_world.translation, (2, 0)),
         (163.15, (33, 38), 3.6, (.0, -1.75, 1.02), (.0, -1.60, 1.04), (-.02, 0, 1.03), (-.02, 0, 1.04), kp, (-2, 2))]
    kam, pot, k = syuting(T0, T1, S, isi=10.0)
    def pada(t):
        v = round(t + T0, 5); kam(v); latar(20 + v - T0, v); PF = 160.18; baru = v >= PF
        for i, q in enumerate(pf): z = (v - PF + .07) / .60; q.matrix_world = T(L2 + V((0, -.12, .95)) + V(ar[i].tolist()) * (.18 + .42 * halus(0, 1, z))) @ Matrix.Scale(max(1e-4, .17 * math.sin(PI * min(1, z)) ** .6 * (.7 + .5 * (i % 3) / 2)) if 0 < z < 1 else 1e-4, 4)
        g.tampil(not baru); o.tampil(baru); P2 = T(L2)
        if v < 161.12:
            h = max(0, math.sin((v - 160.35) * PI / .36)) * .13 if 160.35 < v < 160.71 else max(0, math.sin((v - 160.74) * PI / .34)) * .10 if 160.74 < v < 161.08 else 0; ns = halus(160.2, 160.35, v)
            if not baru: g.atur(L2, 0, kiri=P2 @ V((.33, -.22, .92)), kanan=P2 @ V((-.33, -.22, .92)), wajah="tawa", kepala=(0, 0, 5 * math.sin(v * 9)), gepeng=.02 * math.sin(v * 18))
            else: Q = T(L2 + V((0, 0, h))); o.atur(L2 + V((0, 0, h)), 0, kiri=Q @ V((.33, -.22, .92)).lerp(V((.35, -.14, 1.14)), ns), kanan=Q @ V((-.33, -.22, .92)).lerp(V((-.35, -.14, 1.14)), ns), wajah="tawa", kepala=(-5, 0, 6 * math.sin(v * 9)), kaki_kiri=(0, 0, .04 * min(1, h * 12)), kaki_kanan=(0, 0, .04 * min(1, h * 12)), gepeng=-.03 * min(1, h * 9))
            kc.atur(T(PJ + V((0, .0, -3))), 0)
        elif v < 163.15:
            LB = V((-.33, -.17, KARPET)); PB = T(LB); el = math.sin((v - 161.2) * 7); kn = halus(161.35, 161.7, v); K = T(PJ + V((0, -.02, .245))) @ R(-82, "Z"); kc.atur(K, 0, v * 4, kedip=1.0 if v > 161.85 else kedip(v, 161.3), kepala=(-6 * kn, 0, 6 * el * kn)); tj = K @ V((.010 + .03 * el, .0, .290)); o.atur(LB, 0, jongkok=.13, miring=13, kanan=(PB @ V((-.24, -.24, .55))), kiri=(PB @ V((.24, -.24, .55))).lerp(tj, kn), wajah="tawa" if v > 162.0 else "senyum", lirik=(0, -.6), kepala=(6, 0, 5), kedip=kedip(v, 162.4))
        else:
            ay = 3.5 * math.sin((v - 163.1) * 4.2); K = P2 @ R(ay, "Y") @ T((.03, -.285, .70)) @ R(-68, "Z") @ R(-34, "Y"); tw = .5 + .5 * math.sin(v * 16) if v > 164.3 else 0; kc.atur(K, 0, v * 5, kedip=1.0 if v > 163.9 else 0, kepala=(20, -12, 8 + ay), kaki=[(.0, 0, .06), (.0, 0, .06), (.05, 0, .05), (.05, 0, .05)])
            o.atur(L2, 0, samping=ay, kiri=P2 @ R(ay, "Y") @ V((.135, -.36, .66)), kanan=P2 @ R(ay, "Y") @ V((-.135, -.36, .60)), wajah=campur("senyum", "tawa", .5 + .5 * tw) if v > 164.2 else "senyum", kedip=1.0 if 163.6 < v < 164.3 or v > 164.8 else 0, kepala=(3, 0, ay * 1.5), gepeng=.012 * tw, siku=(1, .3, -.2))
        bt.location = PJ if v < 163.15 else (PJ + V((-.25, 0, 0)))
        for i, q in enumerate(hati): z = (v - 163.35 - .28 * i) / 1.3; sd = -1 if i % 2 else 1; q.matrix_world = T((sd * (.30 + .07 * (i % 3)) + .03 * math.sin(v * 5 + i), -.25, 1.05 + .55 * z)) @ Matrix.Scale(max(1e-4, .055 * math.sin(PI * z) ** .5) if 0 < z < 1 else 1e-4, 4)
    pada.periksa = cek(T0, pot, [o, g], wajah=[(159.7, 160.1, g), (160.5, 161.1, o), (161.2, 163.1, o), (163.2, 165.4, o)], lompat=[(160.3, 161.12)], boleh=[("tangan", "hw_"), ("lengan", "hw_"), ("telapak_tangan", "torso")], abaikan=["hw_", "bola"], muncul=["tk_", "bantal"])
    return pada, T1 - T0


def tutup(T0=165.45, T1=170.9):
    """Tokoh menunjuk penonton, menjentikkan jari, dan dunia berhenti lagi."""
    K = KotaHidup(1000, (1.1, 0.0)); o = hero(); L = V((-.02, .9, .002)); P = T(L); K.hj.kam = None; JT = 169.58; S = [(165.45, (28, 31), 4.2, (.38, -1.75, 1.10), (.12, -1.30, 1.12), (.0, .9, 1.02), (.0, .9, 1.06), kepala_dari(o), (-2, 1), "halus"), (168.5, (38, 48), 3.4, (-.12, -1.0, 1.10), (.0, -.86, 1.12), (-.03, .9, 1.06), (-.03, .9, 1.08), kepala_dari(o), (3, -1))]
    kam, pot, k = syuting(T0, T1, S)
    def pada(t):
        v = round(t + T0, 5); kam(v); w = waktu_dunia(v, [(JT - .02, 1), (JT + .06, 0)]) - 163.5; K.perbarui(w); lp = [(L.x, L.y, 1.72, .40)]; pt = halus(167.0, 167.25, v) * (1 - halus(168.35, 168.5, v)); an = halus(168.75, 169.1, v); jk = halus(JT - .10, JT, v) * (1 - halus(JT, JT + .12, v)); sb = halus(165.7, 166.1, v) * (1 - halus(166.8, 167.05, v))
        ka = V((-.27, -.06, .50)).lerp(V((-.34, -.14, 1.02 + .0)) + V((.05 * math.sin(v * 12), 0, 0)), sb).lerp(V((-.13, -.52, .90 + .012 * math.sin(v * 9))), pt).lerp(V((-.30, -.26, 1.06 - .05 * jk)), an); ki = V((.27, -.06, .50)).lerp(V((.24, -.22, .60)), pt)
        o.atur(L, 0, miring=6 * pt, kanan=P @ ka, kiri=P @ ki, wajah=rupa(v, (165.4, "senyum"), (166.4, "tawa"), (167.0, "senyum"), (168.5, "bingung"), (169.3, "senyum"), (JT + .15, "tawa")), lirik=kunci(v, (168.5, V((0, 0, 0))), (168.7, V((.6, .6, 0))), (169.2, V((.6, .6, 0))), (169.35, V((0, 0, 0))), (JT + .3, V((0, 0, 0))), (JT + .4, V((-.7, 0, 0))), (JT + .75, V((-.7, 0, 0))), (JT + .85, V((0, 0, 0)))).xy, kepala=(0, 0, kunci(v, (165.5, -5), (166.8, 5), (168.4, 0), (168.8, 11), (169.3, 0), (JT + .2, -6))), kedip=kedip(v, 166.2, 167.7, 169.2, JT + 1.0), gepeng=.01 * math.sin(v * 5))
        for q in K.hj.o:
            m = q.matrix_world.translation
            if (abs(m.x - L.x) < .42 and abs(m.y - L.y + .05) < .45 and m.z < 1.75) or (m - k.o.matrix_world.translation).length < .8: q.matrix_world = T((0, 0, -9))
    pada.periksa = cek(T0, pot, [o], wajah=[(165.5, 170.8, o)], abaikan=["bola", "tk_"])
    return pada, T1 - T0

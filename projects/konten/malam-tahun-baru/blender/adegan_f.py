"""Detik 130,35 sampai 152,6: ngebut pulang, Ibu, jagung gosong, kucing menertawakan, dan penutup."""
from adegan_d import NAIK, jalan_kampung, lepas
from tempat import *
RUMAH = dict(boleh=[("telapak_tangan", "torso"), ("lengan", "torso"), ("tangan", "jagung"), ("tangan", "ember"), ("lengan", "ember"), ("tangan", "muka"), ("jempol", "muka")], muncul=["kembang_api", "umbul", "sepeda"], abaikan=["asap", "kembang_api", "lampu", "umbul", "kumis", "sepeda"])


def ngebut(T0=130.35, T1=132.7):
    jalan_kampung(70, -6); o = baju_tema("B"); sp = Sepeda(); VS = 6.4; Y = lambda v: 56 - (v - T0) * VS; F = lepas(Latar(T0, T1, ((-10, 92, 26), (10, 98, 42)), .5, (8, 11), 13).b); [setattr(b, "tb", .12) for b in F]
    DB = Semburan(60, .42, "kawat", ("#C9B79A", "#E8DCC4", "#B8A78A"), .55, .006, 1.0, 6); GR = Semburan(26, .30, "kawat", ("#DDEBFF", "#FFFFFF"), .001, .0, 1, 3)
    S = [(130.35, (24, 25), 3.4, lambda v: (1.95, Y(v) - 1.9, .62), lambda v: (1.55, Y(v) - 2.1, .70), lambda v: (.05, Y(v) - .1, .98), lambda v: (.05, Y(v) - .1, 1.00), lambda v: o.MK.translation, (5, 2)),
         (131.55, (30, 36), 2.8, lambda v: (.25, Y(v) - 2.7, 1.00), lambda v: (.10, Y(v) - 2.3, 1.04), lambda v: (.05, Y(v), 1.12), lambda v: (.05, Y(v), 1.14), lambda v: o.MK.translation, (-4, 3))]
    kam, pot, k = syuting(T0, T1, S, isi=2.6, goyang=.012); fl = lampu((0, 0, 0), (0, 0, -1), 42, 1.2, "#FFD2A0"); hemat_bayangan([], 14, (0, 30, 0))
    def pada(t):
        v = round(t + T0, 5); y = Y(v); kam(v); m = k.o.matrix_world.translation; [b.perbarui(v, m) for b in F]; DB.perbarui(v, (.05, y + .55, .05), m, .55); q = V((-.7, y - 2.6, 2.6)); fl.matrix_world = T(q) @ (V((.05, y, .9)) - q).to_track_quat("-Z", "Y").to_matrix().to_4x4()
        gy = math.sin((v - T0) * 13); sp.naiki(o, (.05, y, .012), 0, (v - T0) * VS * .62, miring=5.5 * gy, ayun=4 * gy, wajah=rupa(v, (130, "ngeri"), (131.5, "kaget"), (132.1, "ngeri")), lirik=(0, 0), kepala=(3, 0, 2 * gy), kedip=kedip(v, 131.3), condong=22)
    pada.periksa = cek(T0, pot, [o], **{**NAIK, "muncul": NAIK["muncul"] + ["percik"]}, lompat=[(T0, T1)]); return pada, T1 - T0


def _ember(n="ember_ibu"):
    g = kosong(n); m = bahan("ember-biru", "#2F7FD1", .4, Coat_Weight=.3); a = tabung((0, 0, 0), (0, 0, .24), .105, m, g, 32, r2=.14); a.name = n + "_badan"; b = cincin((0, 0, .24), .141, .009, m, g); b.name = n + "_bibir"; c = tali([(.14 * math.cos(q), 0, .24 + .15 * math.sin(q)) for q in np.linspace(0, PI, 14)], .006, bahan("logam", "#C9CED4", .25, Metallic=1.0), induk=g); c.name = n + "_gagang"; return g


def ibu(T0=132.7, T1=136.1):
    h = halaman(sepeda=False, gosong=1.6, bara=False); o = baju_tema("B"); sp = Sepeda(); w = warga("ibu"); w.lentur = .92; L = Latar(T0, T1, ((-10, 26, 9.5), (10, 34, 17)), .7, (2.4, 4), 15); em = _ember(); h.asap = AsapHalus((.78, -.60, .70), 2.3, 40, .34, .13, "#C9CFDD", .24); PW = T((1.42, -.05, .016)) @ R(-32, "Z"); AS2 = AsapHalus((.2, .2, .15), 2.2, 22, .85, .045, "#AEB9D2", .10)
    J = Jalur((132.5, -2.0, -1.35), (133.75, -.18, -.95), (133.8, -.18, -.95, 118), (137, -.18, -.95, 118), p=.25, tinggi=lambda x, y: .016, cara={0: "rem"}); T_ = [bola((0, 0, 0), .014, bahan("tetes", "#BFE6FF", .1, Alpha=.8), (1, 1, 1.5), seg=10) for _ in range(5)]; [setattr(q, "name", "asap_tetes") for q in T_]
    S = [(132.7, (22, 24), 4.0, (.1, -4.7, 1.35), (.25, -4.4, 1.30), (.52, 0, 1.02), (.56, 0, 1.00), lambda v: V((.6, -.5, 1)), (0, 0)),
         (134.32, (29, 32), 3.0, (.62, -3.35, 1.16), (.72, -3.1, 1.16), (1.12, -.3, 1.04), (1.14, -.3, 1.05), lambda v: w.MK.translation, (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.9); hemat_bayangan([h.kunci])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; L.perbarui(v, m); h.asap.perbarui(v, m); AS2.perbarui(v, m); sp.g.matrix_world = Matrix.Scale(1, 4); sp._pasang(T((-2.05, -.15, .016)) @ R(120, "Z") @ R(5, "Y"), standar=True); lp, ar, *_x, ay = J.di(v); M = T(lp) @ R(ar, "Z"); l_ = halus(134.35, 134.7, v)
        gerak(o, J, v, V((.28, -.08 + .18 * ay, .54)), V((-.28, -.08 - .18 * ay, .54)), miring=12, wajah=rupa(v, (132, "ngeri"), (134.0, "kaget"), (135.0, "sedih")), lirik=(.5 * (v > 133.8), -.1), kepala=(2, 0, 0), kedip=kedip(v, 134.1, 135.4))
        gd = .10 * math.sin((v - 134.6) * 9) * halus(134.6, 134.75, v) * (1 - halus(135.6, 135.8, v)); hb = PW @ V((-.30, -.22, .30)); em.matrix_world = T(hb) @ R(-32, "Z") @ R(18, "X"); w.atur(PW.translation, -32, wajah=rupa(v, (132, "senyum"), (134.35, "datar"), (134.9, "senyum")), kepala=(2, -24 + 60 * gd, 6 * l_), lirik=(-.4, 0), kanan=em.matrix_world @ V((0, 0, .40)), kiri=campur_titik(PW @ V((.26, -.08, .54)), PW @ V((.225, -.06, .62)), l_), genggam=(.3 + .5 * l_, .95), kedip=kedip(v, 133.5, 135.2), siku=(1, .5, -.2))
        for i, q in enumerate(T_): u = (v * 1.5 + i / 5) % 1; q.location = em.matrix_world @ V((.05 * (i - 2), -.13, .22)) + V((0, 0, -.42 * u * u)); q.scale = (1 - .3 * u, 1 - .3 * u, 1.5) if q.location.z > .05 else (.001,) * 3
    pada.periksa = cek(T0, pot, [o, w], wajah=[(134.4, 136, w)], **RUMAH); return pada, T1 - T0


def gosong(T0=136.1, T1=142.6):
    h = halaman(gosong=1.6, bara=False); o = baju_tema("B"); c, _ = kucing_pita(rapat=.9); L = Latar(T0, T1, ((-10, 26, 9.5), (10, 34, 17)), .7, (2.4, 4), 17); L.b += lepas([Mekar((-13.5, 19, 11.2), 139.4, ("#FFC46B", "#FF5A46"), 3.6, 140, 2.8, "inti", 11, .040, 8), Mekar((-9.0, 21, 12.8), 140.9, ("#FF7FD0",), 2.8, 120, 2.6, "bola", 12, .040, 7)]); P = T((.66, -.10, .016)) @ R(2, "Z"); J = h.J[1]; DM = J.matrix_world.copy(); h.asap = AsapHalus((.78, -.60, .72), 1.2, 26, .20, .08)
    AJ = AsapHalus((0, 0, 0), .5, 10, .07, .12, laju=.45); MC = T((2.55, .36, .985)) @ R(-72, "Z"); lk = [lampu((3.9, -.1, 2.0), (2.55, .4, 1.3), 30, .7, "#FFE0B8"), lampu((1.6, 1.2, 2.0), (2.55, .45, 1.3), 30, .5, "#FFB36B"), lampu((3.3, 1.9, 2.1), (2.55, .45, 1.3), 26, .5, "#7FA6FF")]
    SY = [tali([(.0215 * math.sqrt(max(0, 1 - (y / .0385) ** 2 - (z / .0405) ** 2)) + .0015, y, z) for y, z in ((.029 * math.cos(q), -.010 + .023 * math.sin(q)) for q in np.linspace(0, PI, 19))], .0046, bg[0].o.active_material, induk=e_) for e_, bg in c.mata]; [setattr(q, "name", "kumis_mata_tertawa") for q in SY]  # mata "^ ^" saat kucing tertawa
    S = [(136.1, (31, 34), 2.8, (.95, -2.65, 1.20), (.85, -2.45, 1.16), (.52, -.1, 1.00), (.50, -.1, 1.02), lambda v: J.matrix_world.translation, (0, 0)),
         (138.95, (36, 40), 2.2, (3.52, -1.15, 1.12), (3.40, -.95, 1.16), (2.50, .40, 1.33), (2.50, .40, 1.36), lambda v: c.kp.matrix_world.translation, (0, 0)),
         (141.05, (52, 60), 2.0, (3.18, -.85, 1.36), (3.12, -.72, 1.38), (2.53, .36, 1.44), (2.53, .36, 1.45), lambda v: c.kp.matrix_world.translation, (0, 5))]
    kam, pot, k = syuting(T0, T1, S, isi=1.7); hemat_bayangan([h.kunci, lk[0]])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; L.perbarui(v, m); h.asap.perbarui(v, m, .7); u = halus(136.25, 136.9, v); hd = P @ V((-.31, -.33, .82)); MJ = T(hd) @ R(8 + 10 * math.sin(v * 1.7), "Z") @ R(-6, "Y") @ T((0, 0, .12)); J.matrix_world = MJ if v > 136.9 else T(DM.translation.lerp(MJ.translation, u) + V((0, 0, .06 * math.sin(PI * u)))) @ DM.to_quaternion().slerp(MJ.to_quaternion(), u).to_matrix().to_4x4(); pk = J.matrix_world @ V((0, 0, -.12)); AJ.p = J.matrix_world @ V((0, 0, .16)); AJ.perbarui(v, m)
        rt = halus(137.9, 138.05, v); o.atur(P.translation, 2, wajah=rupa(v, (136, "bingung"), (136.95, "kaget"), (137.95, "sedih")), lirik=(-.35, -.35), kepala=(6, -6, -9 * rt), kanan=pk + V((-.015 * (1 - u), .012 - .017 * (1 - u), .045 * (1 - u))), kiri=P @ V((.27, -.08, .54)), genggam=(.3, .75), miring=6, jongkok=.012 * rt, kedip=kedip(v, 137.4, 138.4), siku=(1.1 - .3 * u, .25 + .25 * u, .45 - .8 * u))
        tw = halus(139.5, 139.7, v) * (1 - .55 * (math.sin(v * 23) > .2)) if v > 139.5 else 0; tw = min(1, tw); gt = math.sin(v * 23) * halus(139.5, 139.8, v); c.atur(T((0, 0, .006 * abs(gt))) @ MC, ekor=v * 2.2, kepala=(-6 + 3 * gt - 5 * halus(139.5, 139.9, v), kunci(v, (138.9, -14), (139.5, 14)), 5 * math.sin(v * 3)), lirik=(-.2, -.1), tawa=.85 * tw, napas=v * 1.6, angin=v, kaget=.1, kedip=max(kedip(v, 139.2), min(.90, 1.65 * (sm := max(halus(139.86, 139.98, v) * (1 - halus(140.76, 140.88, v)), halus(141.45, 141.57, v) * (1 - halus(142.2, 142.32, v)))))), kuping=(6 * gt, 6 * gt))
        for (_, bg), q in zip(c.mata, SY):
            z = bg[0].o.scale.z; q.hide_render = sm < .55; [setattr(b.o, "hide_render", sm >= .55 or (i > 2 and z < .5)) for i, b in enumerate(bg)]
            for b, x, y, zz in ((bg[3], .0265, .010, .0135), (bg[4], .0275, -.010, -.0125)): b.o.location = (x, y, zz * z * .92); b.o.scale = (1, 1, min(1, z))
    pada.periksa = cek(T0, pot, [o], wajah=[(136.3, 138.9, o)], sambung=[("tangan-jagung", lambda: o.tangan[-1].matrix_world.translation, lambda: J.matrix_world @ V((0, 0, -.12)), 136.95, 138.9, .06)], **{**RUMAH, "boleh": RUMAH["boleh"] + [("lengan", "jagung"), ("torso", "jagung")]}); return pada, T1 - T0


def tutup(T0=142.6, T1=152.6):
    h = halaman(gosong=1.6, bara=False); o = baju_tema("B"); w = warga("ibu"); w.lentur = .92; c, _ = kucing_pita(); L = Latar(T0, T1, ((-11, 26, 10), (11, 34, 17)), .55, (2.8, 4.4), 21); L.b += lepas([Mekar((2, 30, 21), 142.75, ("#FFE9A8", "#FF5A46"), 7, 220, 2.9, "inti", 51, .06, 8), Mekar((-7, 30, 24), 143.5, ("#FFC64A",), 7, 170, 3.0, "jurai", 52, .06, 8), Mekar((7, 31, 25), 144.2, ("#5BD6FF",), 6, 190, 2.6, "bola", 53, .06, 8), Mekar((-1, 31, 27), 144.75, ("#FF7FD0", "#FFE0F4"), 6, 190, 2.6, "inti", 54, .06, 8), Mekar((3.5, 30, 24), 147.2, ("#7BE07B",), 6, 190, 2.8, "bola", 55, .06, 8), Mekar((-4, 30, 24), 149.0, ("#FFC64A",), 6.5, 170, 3.0, "jurai", 56, .06, 8), Mekar((2, 30, 25), 150.8, ("#FF5A46", "#FFC46B"), 6.5, 200, 2.8, "inti", 57, .06, 8)])
    kotak((.52, -1.30, .23), (.62, .46, .46), bahan("peti-kayu", "#9A6B3F", .7, "#7F5530", 6, .1)).name = "peti"; MC = T((.52, -1.30, .463)); PO = V((-.28, -1.30, .016)); PI_ = V((-1.0, -.90, .016)); J = h.J[1]; f2 = lampu((-.2, -4.3, 2.4), (0, -1.2, 1), 40, 1.6, "#FFE9CF")
    S = [(142.6, (19, 20), 5.6, (.05, -4.75, .62), (.0, -5.35, .74), (-.12, 0, 1.72), (-.12, 0, 1.95), lambda v: V((-.3, -1.3, 1.1)), (0, 0)),
         (145.25, (21, 22), 3.6, (-.10, -4.70, 1.02), (-.12, -4.45, 1.04), (-.14, -1.0, 1.02), (-.14, -1.0, 1.04), lambda v: o.depan_muka(), (0, 0)),
         (148.15, (25, 27), 3.2, (.13, -3.95, 1.08), (.14, -3.70, 1.10), (.12, -1.0, 1.00), (.11, -1.0, 1.02), lambda v: o.depan_muka(), (0, 0)),
         (150.88, (23, 21), 3.6, (-.10, -4.5, 1.0), (-.12, -4.9, 1.05), (-.14, -1.0, 1.10), (-.14, -1.0, 1.30), lambda v: o.depan_muka(), (0, 0), "halus")]
    kam, pot, k = syuting(T0, T1, S, isi=1.9); hemat_bayangan([h.kunci])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; L.perbarui(v, m); h.asap.perbarui(v, m, .5); d = v >= 145.25; ao, ai, ac = (6, 14, -96) if d else (180, 172, 82); M, Mi = T(PO) @ R(ao, "Z"), T(PI_) @ R(ai, "Z"); lb = math.sin(v * 9) * halus(145.4, 145.6, v) * (1 - halus(147.0, 147.2, v)); la_ = halus(145.3, 145.55, v) * (1 - halus(147.1, 147.4, v)); tj = halus(148.2, 148.45, v) * (1 - halus(149.6, 149.85, v)); sr = halus(150.95, 151.2, v); g = .05 * math.sin(v * 9)
        kn = M @ V((-.28, -.08, .52)); kn = campur_titik(kn, M @ V((-.36 + .05 * lb, -.20, 1.12)), la_); kn = campur_titik(kn, M @ V((-.36, -.14, 1.16 + g)), sr); kr = campur_titik(campur_titik(M @ V((.28, -.08, .52)), M @ V((.42, -.15, 1.06 + .02 * math.sin(v * 7))), tj), M @ V((.36, -.14, 1.16 - g)), sr) if d else M @ V((.33, -.12, 1.14 + g)); kn = kn if d else M @ V((-.33, -.12, 1.14 - g)); lp = abs(math.sin((v - 150.95) * 6)) * sr * .07 if d else 0
        o.atur(PO + V((0, 0, lp)), ao, wajah=rupa(v, (142, "tawa"), (145.2, "tawa"), (147.4, "senyum"), (148.3, "tawa"), (149.8, "senyum"), (150.95, "tawa"), lama=.14), kepala=(-12 if not d else 4 * math.sin(v * 3.2) * (1 - sr), 5 * math.sin(v * 1.1) if d else 0, 5 * math.sin(v * 1.9)), lirik=(0, .6) if not d else (0, 0), kiri=kr, kanan=kn, genggam=(.3 - .22 * sr + 1.7 * tj, .3 - .22 * max(sr, la_)) if d else .08, kedip=kedip(v, 143.6, 146.3, 147.9, 149.4, 151.4), kaki_kiri=(0, .01, .5 * lp), kaki_kanan=(0, -.02, .5 * lp))
        w.atur(PI_, ai, wajah=rupa(v, (142, "senyum"), (150.95, "tawa")), kepala=(-10 if not d else -2, 0, 3 * math.sin(v * 1.5)), lirik=(0, .55) if not d else (.1, 0), kiri=Mi @ (V((.27, -.09, .56)) if d else V((.27, -.09, .55))), kanan=Mi @ campur_titik((-.27, -.09, .56), (-.33, -.16, 1.10 + g), sr if d else 0), kedip=kedip(v, 144.1, 146.9, 150.2))
        c.atur(MC @ R(ac, "Z"), ekor=v * 1.7, kepala=(-12 if not d else -4, kunci(v, (145.3, 0), (146.6, 0), (147.0, -20), (148.0, -20), (148.4, 0)), 5 * math.sin(v * 1.4)), lirik=(0, .2 if not d else 0), napas=v, angin=v, kaget=.3, tawa=.7 * sr * (math.sin(v * 14) > -.2), kedip=kedip(v, 146.0, 148.9, 150.5))
    pada.periksa = cek(T0, pot, [o, w], wajah=[(145.3, 152.5, o)], lompat=[(150.9, 152.6)], **RUMAH); return pada, T1 - T0

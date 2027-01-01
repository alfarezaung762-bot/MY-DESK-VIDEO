"""Detik 0 sampai 23,45: halaman rumah, misi, jagung di panggangan, dan kembang api kawat."""
from tempat import *


def buka_v1(T0=0.0, T1=9.15):  # pembuka versi pertama, diganti pembuka.py karena 5 detik awalnya terlalu tenang
    h = halaman(); o = baju_tema("B"); L = Latar(T0, T1, ((-10, 26, 9.5), (10, 34, 17)), .62, (2.6, 4.4), 3); PT = pantul(o); L.b += [Mekar((3.5, 30, 24), 5.75, ("#FFE9A8", "#FF5A46"), 6.0, 190, 2.8, "inti", 41, .06, 8), Mekar((-9, 30, 27), 6.9, ("#FFC64A",), 6.5, 150, 3.0, "jurai", 42, .06, 8), Mekar((8, 31, 20), 7.7, ("#5BD6FF",), 5.0, 170, 2.6, "bola", 43, .06, 8)]; [setattr(b, "li", None) for b in L.b]
    P = T((-.30, -.45, .016)) @ R(14, "Z")
    S = [(0, (20, 24), 9, (-5.2, -10.5, 8.4), (-1.0, -5.6, 2.3), (.5, 9, 3.6), (.0, .3, 1.20), None, (0, 0), "halus"),
         (3.28, (38, 44), 2.2, (-.62, -2.75, 1.02), (-.52, -2.20, 1.05), lambda v: o.MK.translation + V((.02, 0, -.10)), lambda v: o.MK.translation + V((.02, 0, -.04)), lambda v: o.depan_muka(), (0, 0)),
         (6.02, (20, 21), 5.6, (.10, -2.85, .36), (-.20, -3.05, .42), (-.42, .6, 1.62), (-.40, .8, 1.86), lambda v: o.depan_muka(), (-4, 2))]
    kam, pot, k = syuting(T0, T1, S, isi=1.7)
    hemat_bayangan([h.kunci])
    def pada(t):
        v = round(t + T0, 5); kj = halus(6.25, 6.55, v) * (1 - .35 * halus(7.5, 7.7, v) + .35 * halus(7.8, 8.0, v)); ay = .02 * math.sin(v * 2.2)
        kn = campur_titik(P @ V((-.30, -.08, .48 + ay)), P @ V((-.44, -.14, 1.13)), kj); kr = campur_titik(P @ V((.30, -.08, .48 - ay)), P @ V((.27, -.12, .60)), kj)
        o.atur(P.translation, 14, wajah=rupa(v, (0, "senyum"), (5.0, "tawa"), (8.4, "senyum")), lirik=kunci(v, (0, V((.2, .7, 0))), (4.0, V((-.2, .75, 0))), (5.0, V((.3, .7, 0))), (6.2, V((.1, .6, 0)))).xy, kepala=(-11 + 2 * math.sin(v * 1.3), kunci(v, (3.3, 10), (4.6, -8), (6.0, 6)), 3 * math.sin(v * .9)), kiri=kr, kanan=kn, kedip=kedip(v, 2.2, 3.75, 5.4, 7.2, 8.7), gepeng=-.03 * kj * math.sin(max(0, v - 6.55) * 14) * math.exp(-max(0, v - 6.55) * 4), miring=-3 * kj, genggam=(.3, .3 + 1.7 * kj))
        kam(v); m = k.o.matrix_world.translation; L.perbarui(v, m); h.kedip(v); h.asap.perbarui(v, m); PT(v, kunci(v, (3.3, 0), (3.6, 1), (6, 1), (6.05, 0)))
    pada.periksa = cek(T0, pot, [o], wajah=[(3.4, 9, o)], boleh=[("telapak_tangan", "torso")], muncul=["kembang_api", "umbul"], abaikan=["asap", "kembang_api", "lampu"])
    return pada, T1 - T0


def panggang(T0=9.15, T1=14.05):
    h = halaman(); o = baju_tema("B"); L = Latar(T0, T1, ((-10, 26, 9.5), (10, 34, 17)), .8, (2.4, 4), 6); P = T((.66, -.10, .016)) @ R(2, "Z"); J = h.J[1]; DM = J.matrix_world.copy()
    S = [(9.15, (36, 40), 3.2, (1.75, -2.10, 1.42), (1.50, -2.05, 1.26), (.70, -.36, .90), (.72, -.40, .84), lambda v: J.matrix_world.translation, (0, 0)),
         (11.72, (25, 27), 3.2, (1.10, -2.15, .98), (1.00, -2.05, 1.00), (.62, .10, .96), (.62, .10, 1.00), lambda v: campur_titik(DM.translation, o.depan_muka(), halus(11.95, 12.35, v)), (0, -3))]
    kam, pot, k = syuting(T0, T1, S, isi=1.7); hemat_bayangan([h.kunci]); SA = kosong("samping")
    def pada(t):
        v = round(t + T0, 5); u = halus(9.75, 10.55, v); lp = halus(10.62, 10.80, v); pr = DM.translation + V((-.20, -.06, .17)) * (1 - u) + V((0, .0, .07)) * math.sin(PI * u)
        J.matrix_world = T(pr) @ R(-16 * (1 - u), "X") @ DM.to_3x3().to_4x4(); pk = J.matrix_world @ V((0, 0, -.12))
        tj = halus(11.95, 12.2, v); wag = math.sin((v - 12.2) * 15) * halus(12.2, 12.35, v) * (1 - halus(13.0, 13.25, v)); bs = P @ V((-.26, -.10, .60)); ang = P @ V((-.40 + .05 * wag, -.19, 1.05))
        kn = campur_titik(campur_titik(pk + V((-.015, -.005, .045)), bs, lp), P @ V((-.35, -.28, .83)), math.sin(PI * lp) * .9); kn = campur_titik(kn, ang, tj)
        o.atur(P.translation, 2, miring=kunci(v, (9.2, 4), (10.5, 6), (10.9, 4), (11.9, 6), (13.3, 4)), kiri=P @ V((.27, -.06, .56)), kanan=kn, wajah=rupa(v, (9, "senyum"), (11.9, "bingung"), (12.15, "kesal"), (13.25, "senyum")), lirik=kunci(v, (9.2, V((.1, -.8, 0))), (10.9, V((.1, -.7, 0))), (11.9, V((.15, -.6, 0))), (12.5, V((.1, -.35, 0))), (13.3, V((.3, .1, 0)))).xy, kepala=(kunci(v, (9.2, 9), (10.8, 8), (12.0, 6), (13.3, 0)), 0, kunci(v, (12, 0), (12.4, 7), (13.2, 7), (13.5, -4))), kedip=kedip(v, 9.5, 11.2, 13.1), siku=(1.1, .25, .45) if v < 11.72 else (.8, .5, -.2), genggam=(.3, (.75 - .45 * lp) * (1 - tj) + 2 * tj))
        kam(v); m = k.o.matrix_world.translation; L.perbarui(v, m); h.kedip(v); h.asap.perbarui(v, m, .6)
    pada.periksa = cek(T0, pot, [o], wajah=[(11.8, 14, o)], sambung=[("tangan-jagung", lambda: o.tangan[-1].matrix_world.translation, lambda: J.matrix_world @ V((0, 0, -.12)), 9.2, 10.6, .09)], boleh=[("tangan", "jagung"), ("telapak_tangan", "torso"), ("lengan", "jagung")], muncul=["kembang_api"], abaikan=["asap", "kembang_api", "lampu"])
    return pada, T1 - T0


def kawat(T0=14.05, T1=23.45):
    h = halaman(); o = baju_tema("B"); L = Latar(T0, T1, ((-10, 27, 10), (10, 35, 17)), 1.5, (2, 3.2), 9); W = Kawat(); P = T((-.42, -.62, .016)) @ R(10, "Z"); PD = 20.25
    TG = lambda v: P @ V((-.40, -.34 + .02 * math.sin(v * 2), .98 + .015 * math.sin(v * 3.1)))
    ujung = lambda v: TG(v) + V((-.05, -.10, .22))
    S = [(14.05, (30, 33), 3.4, (.25, -3.25, 1.12), (.10, -2.95, 1.10), (-.50, -.3, .98), (-.54, -.3, 1.00), lambda v: o.depan_muka(), (0, 0)),
         (15.86, (46, 52), 2.0, (-1.55, -2.35, 1.18), (-1.38, -2.10, 1.20), lambda v: ujung(v) + V((.10, 0, -.02)), lambda v: ujung(v) + V((.08, 0, -.02)), lambda v: ujung(v), (0, -3)),
         (18.12, (28, 31), 2.6, (-1.45, -2.95, 1.02), (.10, -3.0, 1.12), (-.66, -.60, 1.08), (-.66, -.60, 1.10), lambda v: o.depan_muka(), (0, 3), "halus"),
         (21.02, 27, 4.5, (-.42, -3.55, 1.02), (-.42, -3.40, 1.02), (-.42, 0, .98), (-.42, 0, .98), lambda v: o.depan_muka(), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.5, goyang=.004); hemat_bayangan([h.kunci]); E0 = h.kunci.data.energy
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; tu = halus(21.9, 22.3, v); an = halus(14.15, 14.6, v); tg = campur_titik(P @ V((-.30, -.10, .55)), TG(v), an); tg = campur_titik(tg, P @ V((-.30, -.40, .86)), tu)
        MW = T(tg) @ R(10, "Z") @ R(-14 + 6 * math.sin(v * 1.7), "Y") @ R(22 - 40 * tu, "X"); p, n = W.perbarui(v, MW, m, 14.75, PD); h.kunci.data.energy = E0 * (1 - .35 * n)
        rs = kunci(v, (15, V((-.5, .15, 0))), (20.2, V((-.55, .1, 0))), (20.8, V((-.5, 0, 0))), (21.1, V((0, 0, 0))), (21.8, V((0, 0, 0))), (22.05, V((-.45, -.45, 0))), (22.9, V((-.45, -.45, 0))), (23.05, V((0, 0, 0))))
        o.atur(P.translation, 10, kanan=tg, kiri=P @ V((.29, -.06, .48 + .01 * math.sin(v * 2))), wajah=rupa(v, (14, "senyum"), (14.8, "tawa"), (20.1, "senyum"), (20.45, "kaget"), (21.05, "datar"), (22.3, "bingung"), lama=.2), lirik=rs.xy, kepala=(kunci(v, (21.8, 0), (22.1, 9), (22.9, 9), (23.1, 0)), kunci(v, (14.1, 0), (14.8, -20), (20.8, -20), (21.0, 0), (21.8, 0), (22.1, -16), (23.1, -4)), kunci(v, (22.1, 0), (22.5, 8))), kedip=kedip(v, 15.4, 17.2, 19.0, 21.35, 21.6, 23.0), gepeng=.02 * halus(20.3, 20.6, v), siku=(.8, .5, -.35), genggam=(.3, .95))
        L.perbarui(v, m); h.kedip(v); h.asap.perbarui(v, m)
    pada.periksa = cek(T0, pot, [o], wajah=[(18.3, 23.4, o)], boleh=[("tangan", "kawat"), ("telapak_tangan", "torso")], muncul=["kembang_api", "kawat"], abaikan=["asap", "kembang_api", "lampu", "kawat"])
    return pada, T1 - T0

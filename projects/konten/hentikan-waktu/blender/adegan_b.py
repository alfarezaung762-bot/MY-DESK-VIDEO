"""Detik 27,3 sampai 66,2: kota yang beku, gelembung napas, keliling kota, dan suara yang hilang."""
from bersama import *
import bersama
DIAM = 3.0  # waktu dunia yang dibekukan


def beku_kota(n=1500, tambah=()):
    tr = kota(); H = patung_kota(tr)
    hj = Hujan(n=n, hindar=[(*A.translation.xy, 1.75, .42) for _, _, A in H] + [(1.35, 7.2, 1.4, 1.1), *tambah])
    Burung((-1.0, 9.5, 3.6), (.7, -.75, .25), 6, (2.4, 2.4, .7), .24, "#F7F5F0", 8).perbarui(.4); Daun(((-3, 1, .4), (3, 11, 3.4)), 30, .085).perbarui(DIAM); Asap((3.3, .15, 1.35), .7, .05, 4, .25).perbarui(3.1)
    return tr, H, hj


def jalan(T0=27.3, T1=38.1):
    tr, H, hj = beku_kota(); o = hero()
    TN = lambda x, y: .142 if -6 < x < -3.72 and abs(y + 2.6) < .75 else .124 if 2.5 < abs(x) < 2.76 else tanah_kota(x, y)
    J = Jalur((26.7, -5.45, -2.6), (28.5, -1.62, -2.55), (28.95, -1.62, -2.55, 90), (29.45, -1.62, -2.55, 172), (31.35, -.12, 1.25), (31.4, -.12, 1.25, 0), (40, -.12, 1.25, 0), p=.27, tinggi=TN, cara={0: "rem"})
    di0 = J.di
    def di(v):  # telapak terangkat lebih cepat saat mulai dan berhenti, jadi tidak menyapu lantai
        lp, ar, kk, kn, nk, ay = di0(v); f = 1 / math.sqrt(J.maju) if 0 < J.maju < 1 else 1; return lp, ar, (kk[0], kk[1], kk[2] * f), (kn[0], kn[1], kn[2] * f), nk, ay
    J.di = di
    TT = V((.18, .82, 1.02)); tb = kapsul((0, 0, -.018), (0, 0, .070), .034, .008, bahan("air-hujan"), 1, None, 32); tb.name = "hujan_besar"; tb.location = TT
    riak = [cincin((0, 0, 0), .04, .0010, bahan_nyala("riak-air", "#DDF4FF", 1.4, .7)) for _ in range(3)]
    kepala = lambda v: o.MK.translation + V((0, -.1, 0))
    S = [(27.3, 25, 4, (.95, -3.15, 1.02), (.35, -2.95, 1.10), lambda v: (o.MK.translation.x * .75 - .5, -2.6, 1.0), lambda v: (o.MK.translation.x * .75 - .3, -2.55, 1.05), kepala, (4, -2)),
         (29.40, 23, 6.3, (-1.25, -5.0, 1.25), (.55, -3.5, 3.3), (-1.0, 1.0, 1.2), (.05, 3.6, .75), (-.4, 2.6, 1.1), (0, 0), "halus"),
         (31.38, (27, 30), 2.4, (.10, -.30, 1.04), (.16, -.24, 1.08), (.04, .9, 1.07), (.04, .9, 1.08), lambda v: TT if v < 32.9 else kepala(v), (0, 0)),
         (33.80, 34, 3.2, (.55, -.42, 1.10), (.20, -.08, 1.14), (-.10, 1.2, 1.06), (-.11, 1.2, 1.12), kepala, (-3, 2))]
    kam, pot, k = syuting(T0, T1, S)
    hj.kam = k
    def pada(t):
        v = t + T0; lp = J.di(v)[0]; kam(v)
        nafas = math.sin((v - 35.6) * 2 * PI / 1.9) * halus(35.3, 35.8, v)
        ay = J.di(v)[5]; e = min(1, abs(J.maju)); bk = halus(28.22, 28.50, v) * (1 - halus(28.86, 29.12, v)); kr = campur_titik((.27 + .02 * e, .19 * ay, .48 + .16 * e), (.40, -.20, .92), bk); kn = campur_titik((-.27 - .02 * e, -.19 * ay, .48 + .16 * e), (-.40, -.20, .92), bk)
        s = halus(31.55, 32.0, v) * (1 - halus(33.0, 33.4, v))
        if v > 31.38: kr = campur_titik((.28, -.05, .50), T(-lp) @ (TT + V((.045, .062, -.012)) + V((.05, .04, -.03)) * (1 - halus(31.75, 32.05, v))), s); kn = (-.28, -.05, .50)
        if v > 33.8: kn = campur_titik((-.28, -.05, .50), (-.045, -.215, .74 + .008 * nafas), halus(35.5, 36.0, v))
        rp = rupa(v, (27.3, "bingung"), (28.52, "kaget"), (29.4, "kaget"), (31.4, "bingung"), (32.05, "kaget"), (33.0, "bingung"), (35.2, "kaget"), (36.4, "bingung"), lama=.12)
        lr = kunci(v, (28.5, V((0, 0, 0))), (28.65, V((-.8, 0, 0))), (28.8, V((.8, 0, 0))), (31.4, V((0, 0, 0))), (31.5, V((.25, -.5, 0))), (32.9, V((.25, -.4, 0))), (33.9, V((.3, .8, 0))), (35.3, V((.3, .7, 0))), (35.6, V((0, -.7, 0))), (36.5, V((0, -.5, 0))), (36.8, V((0, 0, 0))))
        M = gerak(o, J, v, kr, kn, miring=11, wajah=rp, lirik=lr.xy, gepeng=-.028 * nafas, kepala=(kunci(v, (33.8, 0), (34.2, -9), (35.2, -9), (35.7, 9), (36.6, 0)), kunci(v, (29.5, 0), (29.9, 24), (30.5, -24), (31.1, 0)), kunci(v, (36.4, 0), (36.9, 11))), kedip=kedip(v, 28.95, 32.5, 34.6, 36.2, 37.4), siku=(.85, .5, -.3))
        lm = kunci(v, (28.5, 0), (28.75, 1), (29.3, 1), (29.5, 0))
        g = V((.014, .004, .004)) * halus(32.02, 32.3, v); tb.location = TT + g; tb.hide_render = not 31.38 <= v < 33.8; q = .16 * math.sin((v - 32.02) * 24) * math.exp(-max(0, v - 32.02) * 3) * (v > 32.02); tb.scale = (1 + q, 1 - q, 1)
        for i, r in enumerate(riak):
            z = v - 32.04 - .2 * i; r.matrix_world = T(TT + g) @ R(90, "X") @ Matrix.Scale(max(.0001, .7 + 3.4 * halus(0, .9, z)) if 0 < z < .9 else .0001, 4)
        hj.sibak([(lp.x, lp.y, 1.75, .40), (-1.6, -2.55, 1.75, .3), *((tuple(M @ V((.33, -.44, 1.04))) + (.14, "b"),) if s > .1 else ())])
    pada.periksa = cek(T0, pot, [o], wajah=[(28.6, 29.3, o), (31.6, 38, o)], boleh=[("telapak_tangan", "torso")], muncul=["hujan"])
    return pada, T1 - T0


def _paru(o):
    """Paru-paru merah muda yang menempel di depan dada, mengembang saat menarik napas."""
    g = kosong("paru", o.badan); m = bahan("paru", "#F08A94", .45, "#E2707C", 14, .15); from tokoh_bulat import Jala, _bulat
    for x in (-1, 1): q = kosong("paru_sisi", g); q.location = (.056 * x, 0, 0); j = Jala("molekul_paru", _bulat((.046, .030, .085)), m, q, .006); [setattr(a, "matrix_basis", R(8 * x, "Y")) for a in (j.o, j.g)]
    Jala("molekul_paru", _bulat((.011, .012, .06)), bahan("tenggorok", "#F6B3B4", .5), g, .005).o.matrix_basis = T((0, 0, .10))
    return g


def napas(T0=38.1, T1=45.2):
    tr, H, hj = beku_kota(700); o = hero(); L = V((-.12, 1.25, .002)); AR = 48; g = np.random.default_rng(11)
    P = T(L) @ R(AR, "Z"); PS = P @ V((0, -.16, 1.10)); RB = .60
    ps = [p for p in g.uniform((-1.35, .35, .25), (1.25, 2.1, 2.45), (900, 3)) if (V(p) - PS).length > RB + .07 and not (abs(p[0] + .12) < .34 and abs(p[1] - 1.25) < .3 and p[2] < .95) and not (-.42 < p[0] < .40 and p[1] < 1.2 and .80 < p[2] < 1.55)]  # tidak menempel di depan wajah
    pilih = []
    for p in ps:
        if all((p - q) @ (p - q) > .17 ** 2 for q in pilih): pilih.append(p)
    diam = Butir(len(pilih), .020, "#A9C9DA"); [diam.atur(i, p, g.uniform(0, 180, 3)) for i, p in enumerate(pilih)]
    N = 30; masuk, keluar = Butir(N, .019, "#22B8F0", nyala=.25), Butir(16, .017, "#F4A95E", nyala=.15); arah = g.normal(size=(N, 3)); arah /= np.linalg.norm(arah, axis=1)[:, None]; f0, sp = g.uniform(0, 1, N), g.uniform(.5, .92, N)
    gl = gelembung(); paru = _paru(o); mu = lambda: o.MK @ V((0, -.272, -.13))
    S = [(38.1, 33, 5, (.35, -2.30, 1.25), (.25, -1.95, 1.22), (-.05, 1.2, 1.10), (-.02, 1.2, 1.10), lambda v: PS, (0, 0)),
         (40.52, 33, 4.5, (.15, -1.55, 1.15), (.12, -1.35, 1.13), (.02, 1.2, 1.08), (.03, 1.2, 1.07), lambda v: PS, (-3, 1)),
         (43.0, 40, 4.0, (.75, -.85, 1.02), (.62, -.75, 1.00), (.02, 1.15, .98), (.02, 1.15, .97), lambda v: P @ V((0, -.25, 1.0)), (3, -1))]
    kam, pot, k = syuting(T0, T1, S)
    def pada(t):
        v = round(t + T0, 5); m = (v - 40.7) / 2.3; u = m % 1 if v > 40.6 else 0; tarik = halus(0, .48, u) * (1 - halus(.52, 1, u)); dlm = (u < .5) if v > 40.6 else False
        o.atur(L, AR, gepeng=-.03 * tarik, miring=-4 * tarik, kiri=P @ V((.27, -.06, .50)), kanan=P @ V((-.27, -.06, .50)), wajah=campur("bingung" if v < 40.9 else "senyum", (1.0, 1, .1, .5, .022, 0, .62, 1, .4), .9 * (tarik > .05 or not dlm) * (v > 40.7)) if v < 44.7 else "senyum", lirik=kunci(v, (38.1, V((.6, .5, 0))), (39.2, V((-.6, .5, 0))), (40.6, V((0, .3, 0))), (41.2, V((.1, -.1, 0)))).xy, kedip=kedip(v, 39.0, 41.6, 43.9), kepala=(-5 * tarik, 0, 0))
        b = muncul(v, 40.62, .45); gl.matrix_world = T(PS) @ Matrix.Scale(RB * b * (1 + .015 * math.sin(v * 3)), 4)
        M = mu()
        for i in range(N):
            D = V(arah[i].tolist()); pt = PS + D * (RB * sp[i]) + V((math.sin(v * 1.6 + i), math.cos(v * 1.3 + 2 * i), math.sin(v * 1.9 + 3 * i))) * .035
            dm = (pt - o.MK.translation); pt = pt if dm.length > .36 else o.MK.translation + dm.normalized() * .36
            if v > 40.7 and i % 5 < 3: q = halus(.02 + .22 * f0[i], .24 + .24 * f0[i], u) if u < .5 else 1; pt = pt.lerp(M, q); sk = max(0, 1 - max(0, q - .75) * 4) if u < .5 else muncul(u, .80 + .15 * f0[i], .12)
            else: sk = 1
            masuk.atur(i, pt, (v * 60 + i * 40, v * 45 + i * 70, 0), sk * b if v < 41.2 else sk)
        dp = (o.MK.to_3x3() @ V((0, -1, -.15))).normalized()
        for i in range(16):
            q = max(0, min(1, (u - .52 - .012 * i) / .38)) if v > 41 else 0; pt = M + dp * (.02 + .36 * q) + V((.10 * math.sin(i * 2.4), 0, .13 * math.cos(i * 1.7))) * q; keluar.atur(i, pt, (i * 50 + v * 60, i * 20, 0), math.sin(PI * q) ** .5 if 0 < q < 1 else 0)
        paru.matrix_basis = T((0, -.165 - .012 * tarik, .735)) @ Matrix.Scale(max(.0001, muncul(v, 43.05, .35)) * (.86 + .26 * tarik), 4)
        kam(v)
    pada.periksa = cek(T0, pot, [o], wajah=[(38.2, 45, o)], abaikan=["gelembung"])
    return pada, T1 - T0


def keliling(T0=45.2, T1=54.1):
    tr, H, hj = beku_kota(1700); o = hero(); from tokoh_bulat import Jala, _pipa
    JL = Jalur((47.55, -.55, -5.2), (50.2, .05, 1.0), p=.27, cara={0: "lurus"})
    bpy.context.view_layer.update(); atap = bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph, V((1.35, 7.35, 3)), V((0, 0, -1)))[1]
    ko, MK = bersama.KANTOR; TI = bahan("tinta-spidol", "#17120F", .6); kumis = []
    for x in (1, -1):
        q = np.linspace(0, 1, 14); gz = ko.muka(x * (.006 + .092 * q), -.068 - .030 * np.sin(q * PI) + .036 * q ** 2, .006); Pt = np.array([MK @ V(p) for p in gz.tolist()]); kumis.append((Jala("kumis_spidol", _pipa(Pt, .010 * (1 - q ** 3) + .002, 10), TI), Pt, q))
    sp = kosong("spidol"); tabung((0, 0, 0), (0, 0, .25), .013, bahan("spidol", "#E5483A", .35), sp, 20).name = "spidol_isi"; tabung((0, 0, -.018), (0, 0, 0), .006, TI, sp, 16).name = "spidol_ujung"
    PH = V((-1.61, 3.67, .002)); AH = 0; muka_k = MK @ V((0, -.30, -.08))
    d = V((muka_k.x - PH.x, muka_k.y - PH.y, 0)); AH = math.degrees(math.atan2(d.x, -d.y)); P3 = T(PH) @ R(AH, "Z")
    kepala = lambda v: o.MK.translation + V((0, -.1, 0)); jalan_x = lambda v: JL.di(v)[0]
    S = [(45.2, (34, 40), 3.0, (.42, -.62, 1.12), (.18, -.40, 1.13), (-.11, 1.2, 1.10), (-.11, 1.2, 1.11), kepala, (-3, 2)),
         (47.62, 25, 4.5, lambda v: jalan_x(v) + V((1.75, 1.75, .85)), lambda v: jalan_x(v) + V((.95, 2.15, 1.05)), lambda v: jalan_x(v) + V((-.05, -.2, .98)), lambda v: jalan_x(v) + V((0, 0, 1.02)), kepala, (-3, 3), "lurus"),
         (50.08, 30, 4.5, (-1.05, 6.35, 1.30), (-1.20, 6.00, 1.22), (-1.27, 3.5, 1.06), (-1.27, 3.5, 1.07), muka_k, (3, -1)),
         (51.38, 24, 4.5, (-.15, 4.55, .80), (.25, 4.25, .70), (1.25, 7.1, 1.62), (1.28, 7.1, 1.68), lambda v: kepala(v), (6, -4)),
         (52.58, 22, 5.0, (.25, -.75, .42), (.12, -.62, .30), lambda v: (0, 1.25, 1.02 + .55 * o.A.translation.z), lambda v: (0, 1.25, 1.05 + .55 * o.A.translation.z), kepala, (-5, 4))]
    kam, pot, k = syuting(T0, T1, S, [(53.55, .02, .3)]); hj.kam = k
    def pada(t):
        v = round(t + T0, 5); zona = []
        for j, Pt, q in kumis: a = max(1e-3, halus(50.45, 51.05, v)); j.atur(_pipa(np.array([Pt[0] + (np.array([np.interp(a * x, q, Pt[:, i]) for i in range(3)]) - Pt[0]) for x in q]), .010 * (1 - q ** 3) + .002, 10))
        sp.matrix_world = T((0, 0, -5))
        if v < 47.62:
            L = V((-.12, 1.25, .002)); P = T(L); n = kunci(v, (45.3, 0), (46.2, 1)); gs = halus(46.9, 47.3, v)
            o.atur(L, 0, gepeng=.02 * math.sin((v - 46.9) * 20) * gs, kiri=P @ campur_titik((.27, -.06, .50), (.12 + .03 * math.sin(v * 20) * gs, -.30, .80), halus(46.5, 46.9, v)), kanan=P @ campur_titik((-.045, -.215, .74), (-.04 - .03 * math.sin(v * 20) * gs, -.31, .78), halus(46.4, 46.9, v)), wajah=rupa(v, (45.2, "bingung"), (45.75, "datar"), (46.45, "senyum"), (47.15, "tawa"), lama=.3), lirik=kunci(v, (45.3, V((0, -.2, 0))), (46.0, V((0, 0, 0))), (46.6, V((.75, 0, 0))), (47.0, V((-.75, 0, 0))), (47.35, V((0, 0, 0)))).xy, kepala=(kunci(v, (46.4, 0), (47.0, 5)), 0, kunci(v, (46.4, 0), (47.0, -7))), kedip=kedip(v, 45.7, 46.35)); zona = [(L.x, L.y, 1.75, .4)]
        elif v < 50.08:
            a = 14 * math.sin((v - 47.6) * 5); lp = JL.di(v)[0]
            gerak(o, JL, v, (.50, -.02, .86 + .14 * math.sin(a / 14)), (-.50, -.02, .86 - .14 * math.sin(a / 14)), miring=9, samping=a * .3, wajah="tawa", kepala=(-8, 0, -a * .5), kedip=kedip(v, 48.6)); y = -5.4
            while y < lp.y + .1: zona.append((-.55 + .6 * (y + 5.2) / 6.2, y, 1.65, .48)); y += .3
        elif v < 51.38:
            u = halus(50.45, 51.05, v); ti = kumis[0][1]; tj = V([float(np.interp(u, kumis[0][2], ti[:, i])) for i in range(3)]) if v < 50.78 else V([float(np.interp(u, kumis[1][2], kumis[1][1][:, i])) for i in range(3)])
            ar = (P3 @ V((.22, -.12, .84)) - tj).normalized(); tg = tj + ar * .245
            tk = halus(51.02, 51.18, v); o.atur(PH, AH, miring=12 - 7 * tk, kiri=tg.lerp(P3 @ V((.20, -.33, .92)), tk), kanan=P3 @ V((-.24, -.20, .70)).lerp(V((-.06, -.30, .84)), tk), siku=(.2, .1, -1), wajah=rupa(v, (50, "senyum"), (50.98, "tawa")), lirik=(.2, 0), kepala=(0, 14 + 46 * tk, 5), gepeng=.02 * math.sin(v * 22) * (v > 50.95)); sp.matrix_world = T((tj + ar * .02) if tk <= 0 else o.tangan[1].matrix_world.translation - ar * .20) @ ar.to_track_quat("Z", "Y").to_matrix().to_4x4()
        elif v < 52.58:
            a = 9 * math.sin((v - 51.3) * 6); L = atap + V((0, 0, .002)); P = T(L) @ R(-22, "Z")
            o.atur(L, -22, jongkok=.10 + .03 * math.sin(v * 9), samping=a, kiri=P @ V((.48, -.05, .74 + .10 * math.sin(v * 6))), kanan=P @ V((-.48, -.05, .74 - .10 * math.sin(v * 6))), kaki_kiri=(.07, -.05, 0), kaki_kanan=(-.07, .05, 0), wajah="tawa", kepala=(-4, 0, -a))
        else:
            h = v - 52.86; z = max(0, 4.6 * h - 6.6 * h * h) if h > 0 else 0; jk = kunci(v, (52.6, 0), (52.80, .13), (52.90, 0), (53.52, 0), (53.62, .10), (53.82, 0)); L = V((0, 1.25, .002 + z)); P = T(L); nk = halus(52.76, 53.10, v)
            o.atur(L, 0, jongkok=jk, kiri=P @ campur_titik((.30, .10, .56), (.43, -.08, 1.10), nk), kanan=P @ campur_titik((-.30, .10, .56), (-.43, -.08, 1.10), nk), kaki_kiri=(.05 * min(1, z * 4), .06 * min(1, z * 4), .10 * min(1, z * 3)), kaki_kanan=(-.05 * min(1, z * 4), 0, .02 * min(1, z * 3)), wajah="tawa", kepala=(-7, 0, 0), gepeng=-.05 * min(1, z * 3)); zona = [(0, 1.25, 1.75 + z, .42), (.36, 1.13, 2.4, .2), (-.36, 1.13, 2.4, .2)]
        kam(v); hj.sibak(zona)
    pada.periksa = cek(T0, pot, [o], wajah=[(45.3, 47.5, o), (47.9, 49.9, o), (51.5, 52.5, o), (52.7, 54, o)], lompat=[(52.7, 53.7)], boleh=[("tangan", "spidol"), ("telapak_tangan", "telapak_tangan"), ("telapak_tangan", "torso"), ("telapak_tangan", "warga_kantor")], abaikan=["kumis_spidol", "spidol"], muncul=["kumis"])
    return pada, T1 - T0


def suara(T0=54.1, T1=66.2):
    tr, H, hj = beku_kota(1100, [(0, 1.25, 1.75, 1.15)]); o, q = hero(), warga("gadis-dengar"); g = np.random.default_rng(5)
    GN = bahan_nyala("gelombang", "#FFFFFF", 1.5, .9); pecah = [cincin((0, 0, 0), .10, .0045, GN) for _ in range(4)]; X0, X1, Y, Z = -.635, .635, 1.25, 1.04
    kis = [(x, y, z) for x in np.linspace(-.29, .29, 7).tolist() for y in (0,) for z in np.linspace(-.26, .30, 6).tolist()]; ud, es = Butir(len(kis), .032, "#1FA9EA", False, .15), Butir(len(kis), .032, "#EAF4FA", False)
    busur = [tali([(math.cos(a), 0, math.sin(a)) for a in np.linspace(-.85, .85, 24)], .013, GN) for _ in range(5)]
    layar = [kotak((0, 2.25, 1.2), (7, .05, 5), bahan_nyala("layar" + w, w, .92), tumpul=0) for w in ("#FFCF6B", "#8FB3D4")]
    for i, l in enumerate(layar): l.name = f"layar_{i}"
    lama = [None]; L0 = V((0, 1.25, .002)); kepala = lambda v: o.MK.translation + V((0, -.1, 0)); sisi = ((.0, -1.42, 1.14), (.0, -1.28, 1.12), (0, 1.25, 1.08), (0, 1.25, 1.08), (0, 1.15, 1.03))
    S = [(54.1, 36, 3.4, (.62, -.95, 1.05), (.42, -.72, 1.08), (.02, 1.2, 1.08), (.0, 1.2, 1.09), kepala, (3, -2)),
         (56.12, (38, 46), 3.0, (-.12, -.55, 1.12), (-.06, -.50, 1.14), (0, 1.2, 1.12), (0, 1.2, 1.12), kepala, (0, -5)),
         (57.72, 28, 5.6, *sisi, (0, 0)), (60.52, 28, 5.6, *sisi, (0, 0)),
         (62.95, 25, 8.0, (1.25, -1.6, 1.7), (2.9, -8.5, 7.2), (0, 1.2, 1.0), (.1, 2.4, .6), (0, 1.2, 1), (0, 0), "halus")]
    kam, pot, k = syuting(T0, T1, S)
    def pada(t):
        v = round(t + T0, 5); dua = 57.72 <= v < 62.95; q.tampil(dua)
        if lama[0] != dua: lama[0] = dua; [setattr(x, "hide_render", dua) for x in hj.o]  # hujan tidak ikut di diagram
        layar[0].hide_render, layar[1].hide_render = not (dua and v < 60.52), not (dua and v >= 60.52); normal = v < 60.52
        if dua:
            v0 = 57.95 if normal else 60.75; ber = v > v0; mu = .55 + .45 * math.sin((v - v0) * 15) if ber else 0
            if not normal and v > 62.1: mu = 0
            o.atur((X0, Y, .002), 90, kiri=T((X0, Y, 0)) @ V((.06, .30, .52)), kanan=T((X0, Y, 0)) @ V((.05, -.30, .52)), miring=3 * mu, wajah=campur("datar" if normal or v < 62.1 else "bingung", "tawa", .35 + .65 * mu if ber and mu else 0), kepala=(-3 * mu, 0, 0))
            dg = halus(59.0, 59.3, v) if normal else 0; q.atur((X1, Y, .002), -90, kanan=T((X1, Y, 0)) @ campur_titik((-.05, .30, .52), (-.06, .335, 1.12), 0), kiri=T((X1, Y, 0)) @ V((-.05, -.30, .52)), wajah=campur("datar", "tawa", dg), kepala=(0, 0, 5 * math.sin((v - 59) * 10) * dg), gepeng=.02 * math.sin((v - 59) * 10) * dg, kedip=kedip(v, 58.6) if normal else 0)
            for i, (x, y, z) in enumerate(kis):
                if normal:
                    kf = (x + .29) / .58; mk = halus(0, .25, v - v0 - .05 - kf * .75); dx = .036 * math.sin(kf * 11 - (v - v0) * 13) * mk; p = (x + dx, Y + y + .006 * math.sin(v * 3 + i), Z + z + .006 * math.sin(v * 2.6 + i * 2)); ud.atur(i, p, skala=1 + .22 * mk * math.sin(kf * 11 - (v - v0) * 13 + 1.5)); es.atur(i, p, skala=0)
                else:
                    gt = .0025 * math.sin(v * 70 + i) * (x < -.25) * (ber and v < 62.1); p = (x + gt, Y + y, Z + z); u = halus(60.52, 60.72 + .15 * ((i * 7) % 5) / 5, v); ud.atur(i, p, skala=1 - u); es.atur(i, p, skala=u)
            for r in pecah: r.matrix_world = T((0, 0, -9))
            for i, r in enumerate(busur):
                lj = 1.15 if normal else 1.6; z = ((v - v0) * lj - i / 5) ; ok = ber and z > 0 and (normal or v < 62.1); z %= 1; jr = (.06 + .62 * z) if normal else (.05 + .06 * min(1, z * 2))
                r.matrix_world = T((-.40, Y - .06, Z - .10)) @ Matrix.Scale(jr, 4) if ok and (normal or z < .75) else T((0, 0, -9))
        else:
            for i in range(len(kis)): ud.atur(i, (0, 0, -9), skala=0); es.atur(i, (0, 0, -9), skala=0)
            for r in busur: r.matrix_world = T((0, 0, -9))
            P = T(L0); tr_ = 54.25 < v < 56.05 and not 55.0 < v < 55.2; mu = .6 + .4 * math.sin(v * 17) if tr_ else 0; c = halus(54.1, 54.3, v) * (1 - halus(56.0, 56.2, v)); tl = halus(56.35, 56.75, v) * (1 - halus(57.4, 57.7, v)); dg = 0 if v < 62.9 else 1
            o.atur(L0, 0, miring=6 * mu * c + 3 * dg, kiri=P @ campur_titik(campur_titik((.27, -.06, .50), (.20, -.33, .98), c), (.375, -.01, 1.10), tl), kanan=P @ campur_titik(campur_titik((-.27, -.06, .50), (-.20, -.33, .98), c), (-.05, -.235, .83), tl), wajah=rupa(v, (54.1, "kaget"), (56.05, "bingung"), (62.9, "sedih")) if not tr_ else campur("datar", "tawa", .3 + .7 * mu), kepala=(-6 * mu * c + 8 * dg, 0, 10 * tl), lirik=(.5 * tl, .1 * tl), kedip=kedip(v, 56.2, 57.1))
            for i, r in enumerate(pecah):
                z = ((v - 54.3) * 1.6 + i / 4) % 1; M = o.MK @ T((0, -.275 - .10 * min(1, z * 2.2), -.13)) @ R(90, "X"); r.matrix_world = M @ Matrix.Scale(.35 + .75 * min(1, z * 2.2), 4) if tr_ and z < .72 else T((0, 0, -9))
        kam(v)
    pada.periksa = cek(T0, pot, [o, q], wajah=[(54.2, 55.9, o), (56.3, 57.6, o)], boleh=[("telapak_tangan", "muka"), ("telapak_tangan", "torso")], muncul=["tk_gadis", "layar"], abaikan=["gelombang", "tali"])
    return pada, T1 - T0

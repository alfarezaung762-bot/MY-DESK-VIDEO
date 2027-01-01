"""Detik 23,45 sampai 50,5: ujung gang, sepeda, air mancur cahaya, kucing tetangga, dan langit yang memerah."""
from tempat import *


def gang(anak=True, pancur=True, kucing=True):
    """Gang kampung memanjang ke +Y. Air mancur cahaya di (0, 9). Kucing di pagar kanan."""
    malam(); h = type("G", (), {})(); kotak((0, 8, -.05), (60, 60, .1), bahan_foto("polyhaven:dirt_floor", 2.6, warna="#8A7358", campur=.35), tumpul=0).name = "tanah"; kotak((0, 8, .006), (3.9, 30, .02), bahan_foto("polyhaven:brick_pavement_02", 1.7, warna="#B79F88", campur=.45), tumpul=.004).name = "paving"
    PG = bahan_foto("polyhaven:painted_plaster_wall", 2.0, warna="#7FB7A6", campur=.65); LP = bahan("lis-pagar", "#EFE5CF", .7)
    for x, y0, y1 in ((2.05, 5.2, 11.4), (-2.05, 9.6, 15)): kotak((x, (y0 + y1) / 2, .46), (.16, y1 - y0, .92), PG).name = "pagar"; kotak((x, (y0 + y1) / 2, .95), (.26, y1 - y0 + .1, .07), LP).name = "pagar_atas"
    for x, y, w, d, a in ((-3.6, 1.2, "#F3D9A6", "#3F8F7A", 90), (-3.6, 6.8, "#C9D6E6", "#A9502F", 90), (-4.6, 12.8, "#E8C3B0", "#3E6F8F", 90), (3.6, 1.6, "#BFD8C2", "#7A4E2E", -90), (4.9, 8.2, "#F0CDA0", "#3F8F7A", -90), (3.9, 14.6, "#D8C6E0", "#8A3B3B", -90)): rumah((x, y, 0), 4.6, w, d, a, y < 9)
    rumah((.4, 19, 0), 5.2, "#F3D9A6", "#8A4B3A", 0, True); kampung_jauh(26, 14, 5, 34); tiang_listrik((-1.85, 3.8, 0), [(1.9, 12.2, 0)]); tiang_listrik((1.9, 12.2, 0), [(-6, 24, 0)])
    lampu_gantung((-2.6, 4.6, 3.0), (2.6, 5.6, 3.1), 12, .45, 6, W5, 4); lampu_gantung((-2.7, 9.8, 3.1), (2.9, 10.6, 3.2), 12, .45, 6, W5, 4); lampu_gantung((-2.8, 14.2, 3.2), (2.8, 14.6, 3.2), 12, .4, 5, W5, 5); h.umbul = [umbul((-2.6, 7.2, 3.1), (2.7, 7.7, 3.2)), umbul((-2.7, 12.2, 3.2), (2.8, 12.4, 3.3))]
    taruh("polyhaven:potted_plant_01", (-1.75, 5.4, .016), 0, "pot", tinggi=.9); taruh("polyhaven:potted_plant_01", (1.70, 3.6, .016), 90, "pot", tinggi=.8); taruh("polyhaven:plastic_monobloc_chair_01", (-1.55, 7.6, .016), 60, "kursi", tinggi=.86)
    if pancur: h.pc = Pancur((0, 9, .016))
    h.an = []
    if anak:
        for i, (nm, x, y, a) in enumerate((("anak", -.95, 10.35, 18), ("gadis", .05, 10.75, -2), ("anak", 1.05, 10.45, -22), ("pelari", -1.45, 9.35, 62), ("kakek", 1.5, 11.6, -10), ("ibu2", -.55, 11.9, 6))): h.an.append((warga(f"{nm}-{i}", skala=.78 if i < 4 else 1), V((x, y, .016)), a, i))
    if kucing: h.kc, _ = kucing_pita(); h.MK = T((2.05, 7.55, .985)) @ R(158, "Z")
    h.kunci = lampu((-1.2, 5.2, 3.0), (0, 8, .8), 60, 1.4, "#FFDDB0"); lampu((1.6, 12, 3.4), (0, 8, 1), 80, 1, "#7FA6FF")
    def warga_(v, sorak=1.0):
        for o, p, a, i in h.an:
            f = 1.55 + .13 * i; q = (v * f + .37 * i) % 1.0; l = max(0, math.sin(PI * q / .62)) if q < .62 and i < 4 and sorak > .5 else 0; A = T(p) @ R(a, "Z") @ Matrix.Scale(o.skala, 4); an = .10 * math.sin(v * 7 + i)
            tk = [A @ V((x * (.30 + .04 * math.sin(v * 9 + i)), -.16, (1.12 + an * x) if i < 4 else .62)) for x in (1, -1)]
            o.atur(p + V((0, 0, .15 * l)), a, wajah="tawa" if i != 4 else "senyum", kepala=(4 if i < 4 else 7, 0, 5 * math.sin(v * 2.3 + i)), lirik=(0, -.45), kiri=tk[0], kanan=tk[1], gepeng=.05 * math.exp(-((q - .66) / .06) ** 2) - .03 * l, kaki_kiri=(0, .02, .05 * l), kaki_kanan=(0, -.03, .07 * l), kedip=kedip(v % (2.7 + .3 * i), 1.1))
    h.warga = warga_
    return h


ANAK = dict(boleh=[("telapak_tangan", "torso"), ("tangan", "sepeda"), ("tungkai", "sepeda"), ("telapak", "sepeda"), ("sandal", "sepeda"), ("sol", "sepeda"), ("pinggul", "sepeda"), ("torso", "sepeda"), ("lengan", "sepeda")], muncul=["kembang_api", "umbul", "sepeda"], abaikan=["asap", "kembang_api", "lampu", "umbul", "kumis", "sepeda"])


def sorak(T0=23.45, T1=29.0):
    h = gang(kucing=False); o = baju_tema("B"); sp = Sepeda(); P = V((-.35, 1.6, .016)); XB = .55; N0, V0 = 26.95, 3.1
    jr = lambda v: 0 if v < N0 else (.5 * 2.6 * (v - N0) ** 2 if v < N0 + V0 / 2.6 else .5 * V0 ** 2 / 2.6 + V0 * (v - N0 - V0 / 2.6))
    S = [(23.45, (28, 31), 4.0, (-1.45, -1.25, 1.50), (-1.30, -.95, 1.46), (.06, 5, .98), (.10, 6, .92), lambda v: campur_titik(o.MK.translation, V((0, 9, .6)), halus(24.3, 24.8, v)), (0, 0)),
         (26.12, (25, 27), 4.0, (-1.05, 3.85, .98), (-.85, 4.15, .90), (.42, 1.75, .92), (.46, 2.0, .92), lambda v: o.MK.translation, (0, -3)),
         (27.55, (23, 25), 3.6, lambda v: (-1.50, 2.35 + jr(v), .42), lambda v: (-1.45, 2.75 + jr(v), .50), lambda v: (XB, 1.75 + jr(v), .80), lambda v: (XB, 1.80 + jr(v), .80), lambda v: o.MK.translation, (-3, 2))]
    kam, pot, k = syuting(T0, T1, S, isi=2.6); lampu((-1.6, -.2, 2.8), (0, 1.6, 1), 46, 1.4, "#FFD9A8"); lampu((-1.7, 5.4, 2.6), (.4, 2.6, .9), 60, 1.2, "#FFD9A8"); hemat_bayangan([h.kunci], 12, (0, 6, 0))
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; h.pc.perbarui(v, m); h.warga(v); [u(v) for u in h.umbul]
        if v < 26.12:
            sp.g.matrix_world = Matrix.Scale(1, 4); sp._pasang(T((XB + .35, 1.75, .016)) @ R(180, "Z") @ R(-5, "Y"), standar=True); o.KAKI = .225; tl = kunci(v, (23.7, 0), (23.95, 28), (24.6, 28), (25.0, 0)); hp = .035 * abs(math.sin((v - 25.0) * 9)) * halus(25.0, 25.1, v)
            o.atur(P + V((0, 0, hp)), 180, wajah="tawa", kepala=(0, tl, 0), kiri=T(P) @ R(180, "Z") @ V((.30, -.10, .50 + .3 * halus(25.0, 25.2, v))), kanan=T(P) @ R(180, "Z") @ V((-.30, -.10, .50 + .3 * halus(25.0, 25.2, v))), kaki_kiri=(0, 0, 0), kaki_kanan=(0, 0, 0))
        else:
            j = jr(v); nk = .11 * (1 - halus(26.2, 26.5, v)); sp.naiki(o, (XB, 1.6 + j, .016), 180, j, miring=2.5 * math.sin(j * 4.4) * (v > N0), ayun=3 * math.sin(j * 4.4), naik=nk, wajah=rupa(v, (26, "senyum"), (26.9, "tawa")), lirik=(0, .1), kepala=(-6, 0, 0), kedip=kedip(v, 26.7, 28.2), condong=8 + 6 * halus(N0, N0 + .4, v))
    pada.periksa = cek(T0, pot, [o], **ANAK, lompat=[(25.0, 29.0)])
    return pada, T1 - T0


def pancur(T0=29.0, T1=36.85):
    h = gang(); o = baju_tema("B"); sp = Sepeda(); P = T((-.52, 7.55, .016)) @ R(160, "Z"); c = h.kc
    S = [(29.0, (21, 23), 4.5, (.62, 4.05, .72), (.42, 4.30, .86), (-.12, 9.2, .92), (-.16, 9.2, .96), (0, 9, .6), (3, 0)),
         (31.80, (33, 38), 2.0, (.62, 8.85, 1.02), (.78, 8.62, 1.08), lambda v: c.kp.matrix_world.translation + V((0, 0, -.07)), lambda v: c.kp.matrix_world.translation + V((0, 0, -.05)), lambda v: c.kp.matrix_world.translation, (0, 0)),
         (34.55, (66, 74), 2.0, (.70, 8.55, 1.28), (.86, 8.40, 1.32), lambda v: c.kp.matrix_world.translation + V((0, 0, .02)), lambda v: c.kp.matrix_world.translation + V((0, 0, .03)), lambda v: c.kp.matrix_world.translation, (-2, 2))]
    kam, pot, k = syuting(T0, T1, S, isi=2.2); hemat_bayangan([h.kunci], 12, (0, 6, 0)); sl = lampu((.9, 9.4, 1.6), (2.05, 7.55, 1.4), 9, .4, "#FFD08A")
    sl.data.use_shadow = False
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; h.pc.perbarui(v, m); h.warga(v); [u(v) for u in h.umbul]; sl.data.energy = 26 * riak_cahaya(v, 3)
        sp.g.matrix_world = Matrix.Scale(1, 4); sp._pasang(T((-1.62, 6.35, .016)) @ R(168, "Z") @ R(-5, "Y"), standar=True); lp = .06 * abs(math.sin((v - 29.3) * 5.2)) * (v < 31.7)
        o.atur(P.translation + V((0, 0, lp)), 160, wajah="tawa", kepala=(4, 18, 3 * math.sin(v * 2)), lirik=(.3, -.3), kiri=P @ V((.33, -.20, .96 + .04 * math.sin(v * 8))), kanan=P @ V((-.30, -.22, .92 + .04 * math.sin(v * 8 + 1))), kedip=kedip(v, 30.1))
        c.atur(h.MK, kepala=(kunci(v, (31.8, 6), (32.6, 0), (34.6, -3)), kunci(v, (31.8, -22), (32.7, -30), (34.6, -26)), 5 * math.sin(v * 1.6)), lirik=(-.1 + .1 * math.sin(v * 1.1), -.1), ekor=v * 1.6, napas=v, angin=v, kaget=.5 + .3 * halus(33.9, 34.3, v), kedip=kedip(v, 32.55, 35.5), kuping=(8 * kedip(v, 33.2, 35.0, lama=.2), 8 * kedip(v, 33.3, lama=.2)))
    pada.periksa = cek(T0, pot, [o], **ANAK, lompat=[(29.0, 31.8)])
    return pada, T1 - T0


def misi(T0=36.85, T1=40.1):
    h = gang(); o = baju_tema("B"); c = h.kc; P = T((1.02, 7.72, .016)) @ R(12, "Z"); M = T((2.05, 7.72, .985)) @ R(-112, "Z")
    S = [(36.85, (21, 22.5), 3.4, (1.44, 5.00, 1.22), (1.46, 5.22, 1.24), (1.50, 7.6, 1.10), (1.50, 7.6, 1.12), lambda v: o.depan_muka(), (0, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.7); hemat_bayangan([h.kunci], 12, (0, 6, 0)); fl = lampu((.2, 5.0, 1.0), (1.4, 7.6, 1.1), 20, .6, "#FFC977"); fl.data.use_shadow = False
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; h.pc.perbarui(v, m); h.warga(v); [u(v) for u in h.umbul]; fl.data.energy = 20 * riak_cahaya(v, 3) * (1 - .8 * halus(38.6, 39.4, v)); g = math.sin((v - 37.9) * 11) * halus(37.85, 38.0, v) * (1 - halus(38.8, 39.0, v))
        kj = halus(39.0, 39.3, v)
        o.atur(P.translation, 12, wajah=rupa(v, (36, "senyum"), (37.85, "datar"), (39.05, "senyum")), kepala=(-10 * kj, 16 * g + 6 * kj, 0), lirik=kunci(v, (36.9, V((-.5, -.4, 0))), (37.7, V((-.4, -.3, 0))), (37.95, V((0, 0, 0))), (39.0, V((0, 0, 0))), (39.2, V((.1, .7, 0)))).xy, kiri=P @ V((.29, -.08, .50)), kanan=campur_titik(P @ V((-.29, -.08, .50)), P @ V((-.33, -.34, .80)), kj), genggam=(.3, .3 + 1.7 * kj), kedip=kedip(v, 37.5, 38.9, 39.7))
        c.atur(M, kepala=(kunci(v, (37.8, 2), (38.2, -4)), kunci(v, (36.9, 26), (37.8, 26), (38.2, -34), (39.2, -34), (39.5, 10)), kunci(v, (38.1, 0), (38.5, 14), (39.1, 14), (39.4, 0))), lirik=(0, .1), ekor=v * 1.6, napas=v, angin=v, kaget=.4, kedip=kedip(v, 37.2, 38.7))
    pada.periksa = cek(T0, pot, [o], **ANAK, wajah=[(37, 40, o)])
    return pada, T1 - T0


def merah(T0=40.1, T1=50.5):
    h = gang(pancur=False, anak=False); o = baju_tema("B"); c = h.kc; P = V((-.35, 6.9, .016)); M = T((2.05, 7.9, .985)) @ R(-150, "Z"); ME = ("#FF2A1E", "#FF6A3C"); B = [Mekar((-3.2, 60, 25), 40.28, ME, 13, 260, 3.0, "inti", 1, .13, 3.6), Mekar((2.5, 60, 27), 44.95, ME, 14, 280, 3.2, "bola", 2, .13, 3.6)]
    for b in B: bpy.data.objects.remove(b.li); b.li = None
    kl = lampu((-1.5, 15, 7), (0, 7, 1), 0, 4, "#FF4A3A"); mk = lampu((-.6, 4.4, 2.6), (-.3, 6.9, 1.2), 0, 1.6, "#FF5A48"); A = AsapLangit([(-3, 62, 24), (4, 63, 28)], "#B0403C", 9, .12)
    S = [(40.1, (19, 21), 5.6, (.15, 3.1, .42), (.05, 3.4, .50), (-.10, 9, 2.75), (-.10, 9, 2.95), lambda v: o.MK.translation, (0, 0)),
         (42.55, (38, 44), 2.4, (-.05, 4.55, 1.10), (-.18, 4.95, 1.12), lambda v: o.MK.translation + V((0, 0, -.08)), lambda v: o.MK.translation + V((0, 0, -.04)), lambda v: o.depan_muka(), (0, 0)),
         (45.05, (26, 27), 4.0, (-.35, 3.75, 1.02), (-.35, 3.95, 1.03), (-.30, 7, 1.22), (-.30, 7, 1.22), lambda v: o.depan_muka(), (0, 0), "lurus"),
         (48.95, (44, 47), 2.4, (.35, 5.0, 1.16), (.22, 5.15, 1.18), lambda v: o.MK.translation + V((-.04, 0, -.05)), lambda v: o.MK.translation + V((-.04, 0, -.04)), lambda v: o.depan_muka(), (0, 4))]
    kam, pot, k = syuting(T0, T1, S, isi=1.7, getar=[(48.5, .05, .5)]); hemat_bayangan([h.kunci], 12, (0, 6, 0)); db = Debu(((-1.6, 5.4, .4), (1.4, 8.2, 3.2)), 70, .0022, kuat=1.2)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; [u(v) for u in h.umbul]; [b.perbarui(v, m) for b in B]; A.perbarui(v, m); db.perbarui(v); [setattr(q, "hide_render", v < 48.52) for q in db.o]
        n = sum(min(1, (v - b.t0) / .08) * math.exp(-1.15 * (v - b.t0)) if v > b.t0 else 0 for b in B); kl.data.energy = 900 * n; mk.data.energy = 75 * n * (v >= 42.55)
        ar = kunci(v, (40.55, 150), (40.95, 180)) if v < 42.55 else 6; hs = 0
        for j, q in enumerate((45.16, 45.82, 46.72)): hs += math.sin(PI * min(1, max(0, (v - q) / .32)))
        b = max(0, v - 48.5); dor = math.exp(-5 * b) * math.sin(b * 38) * (v > 48.5); kg = halus(48.5, 48.58, v); A2 = T(P) @ R(ar, "Z"); gr = halus(49.15, 49.4, v); gk = .02 * math.sin(v * 22) * gr
        lc = .05 * math.sin(PI * min(1, max(0, (v - 48.5) / .22)))
        o.atur(P + V((0, 0, lc)), ar, wajah=rupa(v, (40, "kaget"), (42.6, "kaget"), (43.5, "senyum"), (45.1, "bingung"), (48.5, "ngeri"), (49.05, "bingung"), lama=.10), lirik=kunci(v, (42.6, V((0, .7, 0))), (45.0, V((0, .7, 0))), (45.2, V((0, .55, 0))), (48.45, V((.1, .5, 0))), (48.6, V((0, 0, 0))), (49.1, V((-.4, .5, 0))), (49.7, V((.4, .4, 0)))).xy, kepala=(-9 + 7 * hs * (v < 48.4) + 6 * kg + 3 * dor, 4 * math.sin(v), kunci(v, (49.0, 0), (49.3, 11))), samping=1.5 * dor, gepeng=.03 * dor,
               kiri=A2 @ V((.29, -.08, .50 + .30 * kg * (1 - gr))), kanan=campur_titik(campur_titik(A2 @ V((-.29, -.08, .50)), A2 @ V((-.42, -.15, 1.06 + .05 * hs)), halus(44.95, 45.2, v) * (1 - halus(48.5, 48.7, v))), A2 @ V((-.375, -.07 + gk, 1.12)), gr), genggam=(.3, .3 + (.7 + sum(halus(q, q + .12, v) for q in (45.16, 45.82, 46.72))) * halus(44.95, 45.1, v) * (1 - halus(48.5, 48.62, v))), kedip=kedip(v, 43.2, 44.6, 47.4, 49.3, 50.0))
        c.atur(M, kepala=(-8 + 8 * kg, kunci(v, (40, -20), (48.5, -20), (48.7, 30)), 0), lirik=(0, .3), ekor=v * 1.4 + 3 * kg, napas=v, angin=v, kaget=.4 + .6 * kg, kedip=kedip(v, 42, 46.2))
    pada.periksa = cek(T0, pot, [o], **ANAK, wajah=[(42.7, 50.4, o)], lompat=[(48.5, 48.8)])
    return pada, T1 - T0

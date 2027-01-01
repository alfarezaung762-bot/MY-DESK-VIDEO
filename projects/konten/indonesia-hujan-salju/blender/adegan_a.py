"""Detik 0 sampai 18,55: bangun kedinginan, jendela terbuka, seluruh kampung putih, dan jari yang menyentuh salju."""
from rumahku import *
from kota_udara import SaljuSekitar, gabung, kota_udara, langit_terang, pudar_jauh
from tidur import Selimut, rebahkan
AMAN = dict(boleh=[("telapak_tangan", "torso"), ("lengan", "torso"), ("tangan", "daun_jendela"), ("tangan", "kusen"), ("tangan", "salju"), ("lengan", "kusen"), ("lengan", "salju"), ("sol", "salju"), ("sandal", "salju"), ("telapak", "salju")], muncul=["debu", "asap", "salju"], abaikan=["debu", "asap", "lampu", "tali", "nat", "daun_jendela", "kipas", "pohon", "salju", "kembang"])


def kamar(T0=0.0, T1=6.6):
    """Tidur dengan kaki menyembul dan es yang tumbuh, terbangun kedinginan, lalu lari membuka jendela."""
    h = rumahku(); pagi(); o = hero(beku=True); h.selimut.hide_render = True; SL = Selimut(bahan_pola("selimut-kamar", "#E2683C", "#F6E3C2", .10, .35)); selimuti(1.0, ("ubin", "seprai", "selimut-kamar", "bantal", "nat", "kipas", "plafon"))
    ef, jf = bahan_embun("embun-lantai", (.35, 1.9, 0), skala=8); kotak((.2, .2, .004), (4.2, 3.4, .001), ef, tumpul=0).name = "asap_embun_lantai"; HS, NP = HujanSalju(((-4, 1.9, 0), (5, 11, 6)), 1500, angin=(.5, -.25)), Napas(); es, js = bahan_embun("embun-seprai", (-1.52, -.30, .55), skala=11); kotak((-1.52, .76, .5425), (1.24, 1.98, .001), es, tumpul=0).name = "asap_embun_seprai"
    rn = random.Random(9); TP, TK = [], []
    for i in range(260):
        x, y = rn.uniform(-.9, 1.7), rn.uniform(-.34, 1.75)
        if math.hypot(x - .35, y - 1.22) < .45 or (y > .75 and x < .5): continue
        TP.append((x, y, -1, rn.uniform(.10, .22)))
    for i in range(900):                                                                                    # kristal di kasur: merambat dari ujung ranjang ke arah kaki
        x, y = rn.uniform(-2.12, -.92), rn.uniform(-.24, .47); d = abs(x + 1.52)
        if d < .235 + .10 * max(0, .1 - y) and y > .05 or d < .13 or any(math.hypot(x - a, y - b) < .062 for a, b, *_ in TK): continue
        TK.append((x, y, -.55 + 1.75 * (y + .24) / .7 + .25 * d + rn.uniform(-.06, .06), rn.uniform(.08, .20) * (.7 + .9 * d)))
    PE, PK = PecahEs(TP), PecahEs(TK, 7); PK.q = [(q, T((0, 0, .54)) @ M, t) for q, M, t in PK.q]
    ln = [lampu((JX, 2.7, 1.75), (JX, .2, .7), 62, 1.2, "#A9CCFF"), lampu((-1.3, -1.5, 2.3), (.35, .7, 1.0), 15, 1.0, "#FFD9B0")]; lk = lampu((JX - 1.2, 4.4, 2.6), (JX, 1.6, 1.2), 20, 1.6, "#FFF4E6"); lt = lampu((-.35, -.75, 2.3), (-1.5, .9, .7), 30, 1.1, "#E3EEFF")
    for q in bpy.data.objects:                                                                             # lapisan bening tidak perlu bayangan: 11,7 detik per frame jadi 3 detik
        if q.type == "MESH" and any(m and m.surface_render_method == "BLENDED" for m in q.data.materials): q.visible_shadow = False
    CB = 2.76; LT = T((-1.52, .75, .705)) @ R(-80, "X") @ T((0, 0, -.47))
    ma = Lintasan((0, (-1.30, -1.02, .98)), (1.05, (-1.36, -.72, 1.04)), (1.62, (-1.30, .42, 1.78)), (2.0, (-1.36, .62, 1.70), (0, 0, 0)), (2.76, (-1.42, .76, 1.56))); li_ = Lintasan((0, (-1.52, .46, .78)), (1.05, (-1.52, .52, .80)), (1.62, (-1.52, 1.34, .92)), (2.0, (-1.52, 1.40, .92), (0, 0, 0)), (2.76, (-1.52, 1.43, .93))); ls = Lintasan((0, 27), (1.05, 31), (1.62, 25), (2.0, 27), (2.76, 32)); gl = Lintasan((0, -6), (1.05, 0), (1.62, 5), (2.76, 0))
    mb = Lintasan((2.76, (.62, -.75, 1.30)), (3.20, (-.38, -.08, 1.24)), (4.30, (-.50, .25, 1.26))); lb = Lintasan((2.76, (-.22, 1.05, 1.18)), (3.20, (.40, 1.5, 1.26)), (4.30, (.38, 1.7, 1.30))); lsb = Lintasan((2.76, 22), (3.2, 24), (4.3, 27)); k = Kamera(27, 3)
    def pada(t):
        v = round(t + T0, 5); luar = v >= 4.24; tidur = v < CB; h.buka(muncul(v, 4.27, .42) if v > 4.27 else 0); jf(2.6); js(.35 + 1.5 * halus(-.5, 1.3, v)); h.jari(.35 + 1.0 * halus(2.3, 4.0, v)); h.bilah.rotation_euler.y = v * 5; PE.perbarui(v); PK.perbarui(v); SL.atur(v, 1.0 if tidur else .12); ln[0].data.energy = 14 if luar else 62
        if tidur:
            bg = halus(2.10, 2.24, v); gg = .006 * math.sin(v * 62); dg = 1 - .6 * bg; kk = lambda s: (.012 * math.sin(v * 47 + s) * dg, -.018 * dg * math.sin(v * 36 + s), .010 + .010 * math.sin(v * 41 + 2 * s) * dg); hd = lambda s: V((s * .125 + gg, -.235, .835 + .004 * math.sin(v * 55 + s)))
            o.atur((0, 0, 0), 0, wajah=rupa(v, (0, "ngeri"), (2.12, "kaget"), (2.5, "ngeri"), lama=.10), kepala=(10 + 1.6 * math.sin(v * 44) * dg - 12 * bg, 0, 3.0 * math.sin(v * 33) * dg), kiri=hd(1), kanan=hd(-1), kaki_kiri=kk(0), kaki_kanan=kk(2.2), genggam=.3, kedip=1 - bg if v < 2.3 else 0, siku=(.45, .35, -1)); rebahkan(o, LT)
            k.o.data.lens, k.o.data.dof.aperture_fstop = ls(v), 3.4; k.lihat(ma(v), li_(v), V((-1.52, .40, .74)) if v < 1.25 else o.depan_muka(), gl(v))
        else:
            pt = halus(2.76, 3.14, v); A = loncat(v, 2.72, 3.14, (-.42, .86, 0), (.35, 1.22, 0), .09); ar = 128 + 52 * pt; cd = halus(4.75, 5.2, v)
            if luar: A, ar = V((.35, 1.36, 0)), 180
            P = T(A) @ R(ar, "Z"); u = halus(3.12, 3.4, v); kr = campur_titik(P @ V((.13, -.19, .70)), P @ V((.22, -.44, .98)), u); kn = campur_titik(P @ V((-.12, -.20, .74)), P @ V((-.22, -.44, .98)), u)
            if luar: q = halus(4.24, 4.55, v); kr = campur_titik(P @ V((.24, -.46, .98)), P @ V((.40, -.36, .87)), q); kn = campur_titik(P @ V((-.24, -.46, .98)), P @ V((-.40, -.36, .87)), q)
            o.atur(A, ar, wajah=rupa(v, (0, "ngeri"), (2.9, "bingung"), (4.5, "kaget"), lama=.12), kepala=(-3 * cd, 0, 6 * cd), lirik=(0, 0) if v < 4.24 else kunci(v, (4.3, V((0, 0, 0))), (5.4, V((0, 0, 0))), (5.6, V((-.5, .1, 0))), (6.1, V((.5, .2, 0)))).xy, kiri=kr, kanan=kn, miring=9 * cd * luar, genggam=.3, kedip=kedip(v, 3.6, 5.95), siku=(.9, .3, -.5)); rebahkan(o, None)
            if not luar: m, tj, L, g, fk, f = mb(v), lb(v), lsb(v), 4 * (1 - halus(2.76, 3.3, v)), V((JX, 1.7, 1.3)), 3.6
            else: u = 1 - (1 - (v - 4.24) / 2.36) ** 2; m, tj, L, g, fk, f = V((1.05, 5.0, 1.10)).lerp(V((.46, 3.45, 1.24)), u), V((.35, 1.5, 1.42)).lerp(V((.35, 1.5, 1.27)), u), 27 + 9 * u, 3 - 3 * u, o.depan_muka(), 3.0
            k.o.data.lens = L; k.o.data.dof.aperture_fstop = f; k.lihat(m, tj, fk, g)
        c = k.o.matrix_world.translation; HS.perbarui(v, c); mk = o.MK; NP.perbarui(v, mk @ V((0, -.27, -.13)), mk.to_3x3() @ V((0, -1, .12)), c, (.25, 1.40, 2.28, 3.1, 4.75, 5.75)); lk.data.energy = 20 * luar; ln[1].data.energy = 15 * (not luar); lt.data.energy = 30 * tidur + 8 * (not tidur and not luar); bpy.context.scene.view_settings.exposure = (-.05 if luar else .0) + (.6 * math.exp(-(v - 4.27) / .16) if v >= 4.27 else 0)
    pada.periksa = cek(T0, [CB - T0, 4.24 - T0], [o], wajah=[(1.75, 2.7, o), (4.9, 6.55, o)], lompat=[(2.7, 3.3)], **{**AMAN, "abaikan": AMAN["abaikan"] + ["selimut", "kasur", "bantal", "ranjang", "seprai"]}); return pada, T1 - T0


def _tetangga(daftar):
    """Warga yang berdiri dan heran di halaman masing-masing. daftar: (nama, x, y, arah, pose)."""
    W = []
    for n, x, y, a, k in daftar: w = orang(n); w.lentur = .92; W.append((w, V((x, y, .06)), a, k))
    def f(v):
        for i, (w, p, a, k) in enumerate(W):
            M = T(p) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); g = .05 * math.sin(v * 5 + i)
            tk = dict(heran=((.24, -.30, .98), (-.24, -.30, .98)), tunjuk=((.27, -.08, .52), (-.38, -.30, 1.16 + g)), peluk=((.10, -.21, .74), (-.10, -.22, .70)), sorak=((.40, -.14, 1.09 + g), (-.40, -.14, 1.09 - g)))[k]
            w.atur(p, a, wajah=dict(heran="kaget", tunjuk="kaget", peluk="ngeri", sorak="tawa")[k], kepala=(-6, 6 * math.sin(v * .9 + i), 3 * math.sin(v * 1.7 + i)), kiri=M @ V(tk[0]), kanan=M @ V(tk[1]), genggam=(.3, 2 if k == "tunjuk" else .3), kedip=kedip(v % 2.9, .7 + .2 * i), miring=4 * (k == "peluk"))
    f.w = [q[0] for q in W]; return f


def halaman(T0=6.6, T1=12.3):
    """Satu terbangan: dari balik punggungnya keluar lewat jendela, melewati genteng dan mangga tetangga, lalu naik sampai satu kota Bekasi terlihat putih."""
    for i, (j, x, a) in enumerate((("joglo", -17.2, 0), ("hijau", -11.2, 0), ("kampung", 3.8, 0), ("tingkat", 9.7, 0), ("gedek", 15.4, 0))): rumah_warga(j, (x, 28.6, 0), 4.6, a, i + 3, i + 1)  # baris di belakang warung, ikut diselimuti salju
    h = rumahku(); ml = pagi(); h.buka(1); h.jari(1.35); o = hero(beku=True); h.selimut.hide_render = True; MG = pohon_mangga((-2.9, 27.4, 0), 7.0, 80, 5, 22)
    W = _tetangga((("kebaya2", -.55, 7.1, 28, "heran"), ("sekolah", 1.95, 7.2, -8, "sorak"), ("lurik", -6.4, 5.4, 160, "peluk"), ("kebaya", .05, 12.0, 6, "tunjuk"), ("peci", 4.1, 11.6, -20, "sorak")))
    selimuti(1.0, ("ubin", "seprai", "selimut-kamar", "bantal", "nat", "plafon", "kipas"))
    for g in {q.parent for q in bpy.data.objects if q.name.startswith("gedung_") and q.parent and q.parent.location.y > 40}: g.location = {-14: (-41, 100, 0), 2: (300, 300, 0), 16: (43, 104, 0)}[round(g.location.x)]  # apartemen digeser ke tepi supaya kotanya terlihat
    for q in bpy.data.objects:                                                                             # kabel yang melintang persis di jalur kamera
        if q.name.startswith("tali_listrik") and min(c[0] for c in q.bound_box) < 0 < max(c[0] for c in q.bound_box): q.hide_render = True
    KT = kota_udara("BEKASI", pohon=gabung(pohon_mangga((0, 0, 0), 5.0, 0, 8, 8))); langit_terang(1.42, "#F7EADB", "#7FA9D8"); pudar_jauh(70, 560, .76, "#F7EADB", 1.0); jejak([(1.35, 8.6), (.95, 6.4), (1.05, 4.2), (-.2, 3.3), (-1.3, 3.5)]); jejak([(-.55, 7.0), (-.2, 9.2), (-1.8, 11.2)])
    DK, JH, NP = SaljuSekitar(), SaljuSekitar((70, 90, 44), 1900, (.030, .062), 1.5, (.9, .2), 9, 11, "debu_salju_jauh", 1), Napas()
    li = [lampu((JX - .9, -.9, 2.3), (.2, 1.3, 1.1), 26, 1.0, "#FFE2BC"), lampu((JX, 2.6, 2.0), (JX, .6, 1.0), 40, 1.2, "#CFE2FF")]
    ma = Lintasan((6.6, (.66, -1.30, 1.52)), (6.98, (.70, -.72, 1.52)), (7.26, (.84, .85, 1.49)), (7.42, (.84, 2.35, 1.50)), (7.75, (.95, 6.2, 2.5)), (8.2, (1.1, 11.8, 7.3)), (8.75, (.7, 17.4, 9.5)), (9.75, (.1, 21.6, 9.6)), (10.4, (.0, 23.6, 15.0)), (11.2, (.0, 25.6, 24.4)), (12.3, (.2, 27.2, 29.4), (.1, .7, .7)))
    lh = Lintasan((6.6, (.20, 6.0, 1.05)), (7.26, (.45, 9.0, 1.45)), (7.75, (.3, 17.0, 3.0)), (8.2, (-.2, 25.0, 3.6)), (8.75, (-1.0, 33.0, 4.0)), (9.75, (-1.1, 44.0, 3.4)), (10.4, (-.3, 66.0, 3.0)), (11.2, (0, 98.0, 5.0)), (12.3, (0, 106.0, 6.0)))
    ls = Lintasan((6.6, 25), (7.1, 24), (7.5, 18.5), (8.8, 20), (10.4, 20), (12.3, 21.5)); gl = Lintasan((6.6, 0), (7.3, -2), (7.8, 5), (8.7, -3), (9.8, 2), (11.2, 0), (12.3, 0)); k = Kamera(25, 6)
    def pada(t):
        v = round(t + T0, 5); A = V((.14, 1.36, 0)); P = T(A) @ R(180, "Z"); luar = v > 7.42
        o.atur(A, 180, wajah="kaget", miring=9, kepala=(-3, 12 * math.sin((v - 6.6) * 2.2), 5), lirik=(.2, .2), kiri=P @ V((.40, -.36, .87)), kanan=P @ V((-.40, -.36, .87)), genggam=.3, siku=(.9, .3, -.5)); W(v); KT.perbarui(v)
        for i, c in enumerate((h.mangga, MG)): c.rotation_euler = (.010 * math.sin(v * 1.6 + i), .012 * math.sin(v * 1.3 + i), math.radians((30, 80)[i]))
        m = ma(v); k.o.data.lens = ls(v); k.o.data.clip_start = .03 if v < 7.8 else .35; k.o.data.dof.aperture_fstop = 5 if v < 7.3 else 11; k.lihat(m, lh(v), V((.3, 7, 1.2)) if v < 7.3 else lh(v), gl(v)); c = k.o.matrix_world.translation
        DK.perbarui(v, c, luar=lambda Q: Q[:, 1] > 2.35); JH.perbarui(v, c, luar=lambda Q: Q[:, 1] > 9); NP.perbarui(v, o.MK @ V((0, -.27, -.13)), o.MK.to_3x3() @ V((0, -1, .12)), c, (6.62,)); li[0].data.energy, li[1].data.energy = (0, 0) if luar else (26, 40)
        bpy.context.scene.view_settings.exposure = .02 - .06 * halus(7.2, 7.7, v) + .22 * halus(8.0, 10.6, v)  # kotanya sedikit lebih terang supaya terasa putih
    pada.periksa = cek(T0, [], [o], **{**AMAN, "abaikan": AMAN["abaikan"] + ["kota", "selimut", "kasur", "bantal", "ranjang", "seprai"]}); return pada, T1 - T0


def sentuh(T0=12.3, T1=18.55):
    h = rumahku(kipas=False); pagi(); h.buka(1); h.jari(0); o = hero(beku=True); W = _tetangga((("kebaya", -3.0, 11.0, 0, "heran"), ("sekolah", -1.9, 10.9, 10, "sorak"), ("lurik", 3.6, 11.2, 0, "peluk"))); selimuti(1.0, ("ubin", "seprai", "selimut-kamar", "bantal", "nat", "plafon"))
    HS, NP = HujanSalju(((-4, 1.9, 0), (5, 10, 5)), 1500, angin=(.35, -.12)), Napas(); ku = lampu((1.5, 3.6, 2.4), (.35, 1.5, 1.1), 24, 1.2, "#FFF4E6"); lampu((-.6, .5, 2.2), (.35, 1.3, 1.1), 20, .9, "#FFDDB0"); bt = gundukan((0, 0, -9), (.036, .034), .036, 3, "salju_colek"); S_ = V((.60, 2.07, .90))
    S = [(12.3, (28, 31), 3.4, (1.62, 3.55, 1.46), (1.36, 3.42, 1.38), V((.42, 1.72, 1.06)), lambda v: V((.41, 1.64, 1.12)), lambda v: o.tangan[-1].matrix_world.translation, (4, 0), "halus"),
         (14.42, (28, 31), 2.8, (.68, 3.45, 1.22), (.56, 3.18, 1.22), (.43, 1.5, 1.15), (.42, 1.5, 1.16), lambda v: o.depan_muka(), (0, 0)),
         (17.38, (30, 36), 2.8, (.35, 3.15, 1.20), (.35, 2.95, 1.20), (.35, 1.4, 1.17), (.35, 1.4, 1.17), lambda v: o.depan_muka(), (0, 4), "masuk")]
    kam, pot, k = syuting(T0, T1, S, isi=1.6, goyang=.003)
    def pada(t):
        v = round(t + T0, 5); A = V((.35, 1.58, 0)); P = T(A) @ R(180, "Z"); a = halus(12.45, 13.1, v); b = halus(13.55, 14.2, v); tr = halus(17.3, 17.55, v); sn = S_ + V((0, 0, .075 - .035 * math.sin(PI * halus(13.0, 13.6, v)))); at = P @ V((-.36, -.44, .905)); kn = campur_titik(campur_titik(P @ V((-.34, -.36, .92)), sn, a), at, b); kn = campur_titik(kn, P @ V((-.36, -.30, .90)), tr)
        o.atur(A, 180, wajah=rupa(v, (12, "bingung"), (15.0, "kaget"), (16.4, "bingung"), (17.4, "datar"), lama=.14), miring=9 + 6 * a * (1 - b), kepala=(kunci(v, (12.4, 10), (13.6, 12), (14.3, 6), (15.0, -3), (16.4, 0), (17.4, 2)), kunci(v, (12.4, -16), (14.2, -14), (15.0, 0)), kunci(v, (16.3, 0), (16.6, 11), (17.3, 11), (17.5, 0))), lirik=kunci(v, (12.4, V((-.3, -.7, 0))), (14.3, V((-.5, -.5, 0))), (15.0, V((0, 0, 0))), (16.4, V((.3, .4, 0))), (17.3, V((0, 0, 0)))).xy, kiri=P @ V((.40, -.36, .87)), kanan=kn, genggam=(.3, .3 + 1.7 * a * (1 - tr)), kedip=kedip(v, 13.4, 15.9, 17.5, 17.75), siku=(.9, .3, -.5))
        W(v); kam(v); c = k.o.matrix_world.translation; HS.perbarui(v, c); NP.perbarui(v, o.MK @ V((0, -.27, -.13)), o.MK.to_3x3() @ V((0, -1, .12)), c, (12.5, 14.5, 15.7, 17.0)); j = o.jari[-1].jari[0].o; q = max((j.matrix_world @ x.co for x in j.data.vertices), key=lambda x: x.z if b > .5 else -x.y if False else x.z); bt.location = q - V((0, 0, .012)) if v > 13.45 and v < 17.32 else (0, 0, -9)
    pada.periksa = cek(T0, pot, [o], wajah=[(14.6, 18.5, o)], **{**AMAN, "boleh": AMAN["boleh"] + [("lengan", "dinding")]}); return pada, T1 - T0

"""Detik 6,2 sampai 21,8: kenangan "lima menit lagi", sendirian di jalan bercabang, asal pilih kiri sampai buntu, lalu berteriak."""
from hutan import *
from pendaki import pendaki_utama, teman
from gaya_jalan import Langkah
from tangan import tunjuk
from adegan_a import AMAN
KIRI = ((.05, 3.0), (-.45, 4.1), (-1.5, 5.4), (-3.1, 6.7), (-5.2, 7.8), (-8.2, 8.7))  # cabang ke kiri, menanjak lalu habis
TIRAI = (9.5, 13, 17.5, 23, 30, 38)


def _dunia(benih=7, bebas=()):
    """Hutan yang sama untuk semua adegan di jalan bercabang, lengkap dengan papannya."""
    S = Setapak(KIRI); hutan(benih=benih, bebas=(*S.bebas(1.15), (0, 1.8, 1.4), (-.75, 4.9, .8), *bebas)); S.gelar(); papan_jalur(-.62, 5.0, 8); cahaya_hutan(); return S


def _menggenggam(M, turun=0.0): return dict(kiri=M @ V((.30, -.14, .60 - turun)), kanan=M @ V((-.30, -.14, .60 - turun)))


def cabang(T0=6.2, T1=13.3):
    """Temannya tertawa "lima menit lagi", lalu di bingkai yang sama semua lenyap dan ia sendirian di depan jalan bercabang."""
    _dunia(bebas=((.1, -2.6, 1.2),)); o = pendaki_utama(); W = [teman(i) for i in range(4)]; J = [Langkah("maju") for _ in W]; TK = TiraiKabut(TIRAI, .17); GK = GumpalKabut(26, "#D3DEDF", 5); KR = KabutRendah((3.2, 4.6, 6.4)); PD = PakisDekat(((-1.05, -.2, .9), (1.10, .2, .9))); DB = Debu(((-2, 0, .1), (2, 7, 2.4)), 60); DN = Daun(((-3, .5, 0), (3, 8, 3.4)), 16, .055)
    hangat = lampu((-1.6, -1.2, 2.4), (0, 1.8, 1), 70, 1.6, "#FFD9A0"); isi = lampu((1.8, -1.4, 1.8), (.3, 1.9, 1), 14, 1.4, "#E8F1F4"); k = Kamera(29, 2.6); C1 = 9.78; A, F = V((.40, 1.95, .004)), V((-.40, 1.75, .004)); f1, f2 = GK.f[:, 0], GK.f[:, 1]
    mt = Lintasan((6.2, (.10, -1.05, 1.22)), (9.78, (.04, -.72, 1.20)), (10.95, (.04, -.72, 1.20), (0, 0, 0)), (13.3, (.42, -3.10, 2.35))); li = Lintasan((6.2, (.0, 1.85, .93)), (9.78, (.0, 1.85, .95)), (10.95, (.0, 1.85, .95), (0, 0, 0)), (13.3, (-.30, 3.4, .86))); ls = Lintasan((6.2, 25), (9.78, 27), (10.95, 27), (13.3, 27))
    def letak(i, v): return (4.6 * f1[i] + .25 * math.sin(v * .4 + i), 7.5 + 7 * (.5 + .5 * f2[i]), .5 + 1.1 * (.5 + .5 * GK.f[i, 2]))
    def pada(t):
        v = round(t + T0, 5); lalu = v < C1; TK.perbarui(v, 1.0 if lalu else 1.35); PD.perbarui(v); DB.perbarui(v); DN.perbarui(v); hangat.data.energy = 70 if lalu else 0; isi.data.energy = 14 if lalu else 26
        for i, w in enumerate(W):
            if not w.tampil(lalu): w.atur((40 + i, -40, 0), 0); continue
            if i == 0:
                P = T(F) @ R(14, "Z"); n = halus(8.36, 8.66, v) * (1 - halus(9.42, 9.70, v)); q = tunjuk(P, "kanan", (-3.0, 1.35, 1.30), n); kb = halus(6.95, 7.2, v) * (1 - halus(8.0, 8.3, v)); q["kiri"] = P @ campur_titik(V((.30, -.14, .60)), V((.40, -.30, .84 + .05 * math.sin(v * 13))), kb)
                w.atur(F, 14 - 22 * n, miring=2 + 3 * math.sin(v * 3.2), kepala=(-3 + 4 * math.sin(v * 6.4) * (.3 + .7 * kb), 26 - 40 * n, 4 * math.sin(v * 2.1)), wajah=rupa(v, (0, "senyum"), (6.9, "tawa")), kedip=kedip(v, 7.7, 9.0), **q); continue
            y = 3.2 + .95 * i + .55 * (v - T0); p = V((jalur_x(y) + (0, -.02, .36, .16)[i], y, .004)); J[i].atur(w, p, 180, y, fase=.27 * i, wajah="senyum", kepala=(0, 14 * math.sin(v * 1.3 + 2 * i), 0))
        if lalu: M = T(A) @ R(-24, "Z"); an = math.sin(max(0, v - 9.0) * 11) * halus(8.95, 9.1, v) * (1 - halus(9.5, 9.7, v)); o.atur(A, -24, miring=2, kepala=(5 * an, -24, 0), wajah="senyum", kedip=kedip(v, 6.9, 8.6), **_menggenggam(M))
        else:
            u = halus(11.05, 11.55, v); hd = -24 + 204 * u; p = loncat(v, 11.05, 11.55, A, V((.12, 2.02, .004)), .08); M = T(p) @ R(hd, "Z"); cr = halus(11.75, 12.05, v) * (1 - halus(12.35, 12.6, v)); cn = halus(12.55, 12.85, v)
            o.atur(p, hd, miring=2 - 4 * halus(10.0, 10.2, v), kepala=(3, -24 * (1 - halus(9.98, 10.15, v)) + 46 * math.sin((v - 10.15) * 5.2) * halus(10.15, 10.25, v) * (1 - halus(10.85, 11.05, v)) + 44 * cr - 44 * cn, 0), wajah=rupa(v, (0, "senyum"), (9.96, "bingung"), (10.62, "kaget"), (11.0, "ngeri")), kedip=kedip(v, 10.3, 12.2), **_menggenggam(M))
        k.o.data.lens = ls(v); k.lihat(mt(v), li(v), F + V((0, 0, 1)) if v < 8.0 else V((.1, 1.95, 1)), 0); GK.perbarui(v, k.o.matrix_world.translation, letak, lambda i, v: .16 if v >= C1 else .05); KR.perbarui(v, k.o.matrix_world.translation, .5 if lalu else 1.5)
    pada.periksa = cek(T0, [C1 - T0], [o, *W], wajah=[(6.3, 9.7, W[0]), (9.9, 10.9, o)], **AMAN); return pada, T1 - T0


def kiri(T0=13.3, T1=16.9):
    """Telunjuknya asal memilih kiri, jalurnya makin sempit, lalu buntu ditutup semak."""
    U = Setapak(KIRI).panjang; e = Setapak(KIRI).titik(U - .55); S = _dunia(bebas=((.6, -.9, 1.0), (e.x + 1.6, e.y - 1.3, 1.3))); a0 = math.radians(S.arah(U)); d = V((math.sin(a0), -math.cos(a0), 0)); s_ = V((-d.y, d.x, 0)); SM = [e + d * (.62 + .10 * abs(i)) + s_ * (.42 * i) for i in range(-3, 4)] + [e + d * 1.25 + s_ * (.55 * i) for i in range(-3, 4)]
    semak([(p.x, p.y, (1.05, 1.35, 1.15, 1.5, 1.2, 1.4, 1.0)[i % 7] * (1 if i < 7 else 1.45)) for i, p in enumerate(SM)]); o = pendaki_utama(); JM, JL = Langkah("maju"), Langkah("menanjak"); TK = TiraiKabut(TIRAI, .17); DB = Debu(((-9, 1, .1), (2, 10, 2.4)), 90); BR = Burung(e + V((-.5, .6, 1.6)), (1.7, -2.4, 1.6), 6, (.5, .4, .3), .16, "#3A332E", 8); [setattr(x, "name", "burung") for b, sy, *_ in BR.ekor for x in (b, *sy)]
    k = Kamera(30, 2.8); lm = lampu((1.6, -1.5, 2.2), (0, 2, 1), 30, 1.4, "#FFF0D8"); C1, C2 = 14.62, 15.88; A = V((.12, 2.02, .004)); TP_ = (14.62, 15.04, 15.46); SP_ = (2.85, 5.1, U - 3.6); jr = lambda v: (lambda k: SP_[k] + 1.45 * (v - TP_[k]))(max(i for i in range(3) if v >= TP_[i] or i == 0))
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1.2); DB.perbarui(v); BR.perbarui(max(-.2, v - 16.12))
        for b, sy, *_ in BR.ekor:
            for x in (b, *sy): x.hide_render = v < 16.12
        if v < C1:
            P = T(A) @ R(180, "Z"); n = halus(13.86, 14.14, v); g = math.sin((v - 13.3) * 15) * (1 - halus(13.72, 13.86, v)); q = tunjuk(P, "kiri", (-3.2, 2.35, 1.16), n); o.atur(A, 180, miring=2 + 3 * n, samping=-3 * n, kepala=(2, 34 * g + 48 * n, 3 * n), wajah="senyum", **q); u = halus(13.3, 14.62, v); k.o.data.lens = 28 + 3 * u; k.lihat(V((.78, -.62, 1.62)).lerp(V((.62, -.36, 1.50)), u), V((-.20, 2.9, .98)).lerp(V((-.42, 3.0, 1.02)), u), V((.1, 2, 1.1)), 0); lm.location = (1.6, -1.2, 2.2)
        elif v < C2:
            m = jr(v); p = S.titik(m); hd = S.arah(m); JM.atur(o, p, hd, m, wajah=rupa(v, (0, "senyum"), (15.30, "bingung")), kepala=(0, 20 * math.sin((v - 14.62) * 6), 0)); c = S.titik(min(U, m + 1.75)); k.o.data.lens = 26; k.lihat(c + V((.10, 0, 1.28 + .015 * math.sin(v * 21))), p + V((0, 0, .92)), p + V((0, 0, 1.15)), 2 * math.sin(v * 7)); lm.location = c + V((.6, -.6, 1.6))
        else:
            m0, m1 = U - 1.30, U - .55; m = m0 + (m1 - m0) * halus(15.55, 16.30, v); p = S.titik(m); hd = S.arah(U); M = JL.atur(o, p, hd, m, wajah=rupa(v, (0, "bingung"), (16.18, "kaget"), (16.62, "datar")), kepala=(-6 * halus(16.2, 16.3, v), 118 * halus(16.46, 16.66, v), 0), kedip=kedip(v, 16.74)); c = e - d * 2.35 + s_ * .55; k.o.data.lens = 29 + 3 * halus(16.3, 16.9, v); k.lihat(c + V((0, 0, 1.42)), e + d * .3 + V((0, 0, .90)), p + V((0, 0, 1.15)), -2); lm.location = c + V((.3, -.4, 1.2))
        lm.rotation_euler = (V((o.MK.translation)) - lm.location).to_track_quat("-Z", "Y").to_euler()
    pada.periksa = cek(T0, [C1 - T0, TP_[1] - T0, TP_[2] - T0, C2 - T0], [o], wajah=[(14.75, 15.8, o)], **AMAN); return pada, T1 - T0


def teriak(T0=16.9, T1=21.8):
    """Gelombang teriakannya menembus kabut lalu bubar, dan yang menjawab cuma angin. Lalu garis biru suara sungai naik dari lembah."""
    hutan(benih=11, bebas=((0, 1.8, 1.5), (.2, -2.6, 1.4), *((x, 2.2 + .10 * x, 1.5) for x in np.arange(1.5, 14, 1.4)), *((x, 4.2 + .22 * x, 1.3) for x in np.arange(4, 14, 1.4)))); cahaya_hutan(); o = pendaki_utama(); TK = TiraiKabut(TIRAI, .17); GK = GumpalKabut(20, "#D3DEDF", 9); KR = KabutRendah((3.0, 4.4, 6.2)); PD = PakisDekat(((-1.0, .1, .9), (1.02, -.1, .8))); DN = Daun(((-5, .2, 0), (5, 9, 3.2)), 46, .06, angin=(2.6, .2)); DB = Debu(((-3, 0, .1), (4, 8, 2.4)), 70)
    y = np.linspace(-6, 26, 90); q = np.linspace(-1, 1, 7); X = 12.5 + 1.1 * np.sin(y * .33)[:, None] + 1.25 * q; Y = np.repeat(y[:, None], 7, 1); r = Rakit(); r.kisi(np.stack([X, Y, tinggi_tanah(X, Y) + .10 - .05 * q * q], -1), (1, 1, 1)); r.jadi("tanah_sungai", [bahan("air-sungai", "#4FA9D8", .12, "#BFE6F5", 3.0, .5, (1, .25, 1), Emission_Color=(*hx("#4FA9D8"), 1), Emission_Strength=.25)])
    BT = [bahan_nyala(f"gema{i}", "#FFF6D8", 1.3, 0) for i in range(4)]; RT = [cincin((0, 0, 0), .5, .014, m, seg=64) for m in BT]; BB = [bahan_nyala(f"sungai{i}", "#3FB7F0", 2.0, 0) for i in range(5)]; RB = [tali([(.5 * math.cos(a), 0, .5 * math.sin(a)) for a in np.linspace(-.75, .75, 25)], .050, m) for m in BB]; [setattr(x, "name", "asap_gema") for x in (*RT, *RB)]; [setattr(x, "visible_shadow", False) for x in (*RT, *RB)]
    k = Kamera(30, 2.6); lm = lampu((-1.2, -1.2, 2.0), (0, 1.8, 1.1), 34, 1.3, "#FFF0D8"); A = V((0, 1.8, .004)); C1, C2 = 18.42, 20.02; f1, f2 = GK.f[:, 0], GK.f[:, 1]; SG = V((12.5, 5.2, float(tinggi_tanah(12.5, 5.2)) + .2))
    def letak(i, v): return (5 * f1[i] + .5 * v, 7 + 8 * (.5 + .5 * f2[i]), .5 + 1.2 * (.5 + .5 * GK.f[i, 2]))
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1.25); PD.perbarui(v * (2.2 if C1 <= v < C2 else 1)); DN.perbarui(v); DB.perbarui(v); tr = halus(17.02, 17.22, v) * (1 - halus(18.05, 18.3, v)); hd = 0 if v < C2 else 34 * halus(20.35, 20.7, v); M = T(A) @ R(hd, "Z"); dg = halus(20.62, 20.95, v)
        ka = M @ campur_titik(campur_titik(V((.30, -.14, .60)), V((.215, -.40, 1.02)), tr if v < C1 else 0), V((.44, -.02, 1.11)), dg); kn = M @ campur_titik(V((-.30, -.14, .60)), V((-.215, -.40, 1.02)), tr if v < C1 else 0)
        o.atur(A, hd, miring=3 - 12 * halus(16.95, 17.1, v) * (1 - halus(17.1, 17.25, v)) + 9 * tr + 5 * dg, kepala=(-8 * tr + 1.2 * tr * math.sin(v * 55), 12 * math.sin((v - 18.4) * 4) * (C1 <= v < C2) + 16 * dg, 13 * dg), wajah=rupa(v, (0, "bingung"), (17.05, "kaget"), (18.15, "bingung"), (19.35, "sedih"), (20.40, "datar"), (20.85, "kaget"), (21.2, "bingung"), lama=.10), kiri=ka, kanan=kn, kedip=kedip(v, 18.7, 19.6, 20.2))
        mu = o.MK.translation + V((0, -.28, -.09))
        for i, (c, m) in enumerate(zip(RT, BT)):
            u = (v - 17.18 - .22 * i) / 1.05; ada = 0 < u < 1 and v < C2; c.hide_render = not ada
            if ada: rr = .16 + 1.5 * u ** .8; c.matrix_world = T(mu + V((0, -.10 - 1.35 * u, .05 * u))) @ R(90, "X") @ Matrix.Diagonal((rr * 2, rr * 2, 1, 1)); atur_alfa(m, .85 * (1 - u) ** 1.2 * min(1, u * 8))
        tl = o.MK.translation + V((.25, -.05, 0))
        for i, (c, m) in enumerate(zip(RB, BB)):
            u = (v - 20.72 - .16 * i) / 1.0; ada = v >= C2 and u > 0; u = u % 1.0 if ada else 0; c.hide_render = not ada
            if ada: p = SG.lerp(tl, u ** .85); w = (SG - tl).normalized(); X = V((-w.x, -w.y, -w.z)); Zz = (V((0, 0, 1)) - X * X.z).normalized(); Yy = Zz.cross(X); sk = .6 + 1.5 * (1 - u); c.matrix_world = T(p) @ Matrix((X, Yy, Zz)).transposed().to_4x4() @ Matrix.Scale(sk, 4); atur_alfa(m, .95 * min(1, u * 6) * min(1, (1 - u) * 5))
        if v < C1: u = (v - T0) / (C1 - T0); gt = .012 * tr; k.o.data.lens = 30 - 5 * halus(17.0, 17.3, v); k.lihat(V((.10 + gt * math.sin(v * 47), -.45 - .25 * u, 1.18 + gt * math.cos(v * 53))), V((0, 1.8, 1.02)), mu, 3 * tr)
        elif v < C2: u = (v - C1) / (C2 - C1); k.o.data.lens = 24; k.lihat(V((.35 - .3 * u, -4.6, .62)), V((.05, 3, 1.75)), A + V((0, 0, 1)), 0)
        else: u = halus(20.75, 21.65, v); k.o.data.lens = 34 - 7 * u; k.lihat(V((-.75, .02, 1.28)).lerp(V((-1.30, .30, 1.62)), u), V((.12, 1.8, 1.10)).lerp(V((1.02, 2.35, .92)), u), o.MK.translation, 0)
        lm.data.energy = 34 if v < C1 or v >= C2 else 8; GK.perbarui(v, k.o.matrix_world.translation, letak, lambda i, v: .13); KR.perbarui(v, k.o.matrix_world.translation, 1.2)
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o], wajah=[(17.0, 18.35, o), (20.1, 21.0, o)], **AMAN); return pada, T1 - T0

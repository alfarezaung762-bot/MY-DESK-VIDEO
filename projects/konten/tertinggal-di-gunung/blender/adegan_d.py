"""Detik 45,3 sampai 82,6: telepon darurat yang kehilangan sinyal, peluit di tali dada, lalu gelap dan dingin."""
from barang import *
from hutan import _batu
from tangan import Isyarat, tunjuk
from adegan_a import AMAN
from adegan_b import TIRAI
DUDUK = {**AMAN, "abaikan": [*AMAN["abaikan"], "batu_duduk", "hp", "peluit", "pin", "kain"]}


def _tempat_duduk(benih=17, bebas=()):
    """Tempat ia duduk di atas batu, sama seperti di adegan berhenti."""
    h = hutan(benih=benih, bebas=((0, 1.9, 2.1), (0, -1.4, 1.5), *bebas)); B = Tumpukan(); _batu(B, (0, 2.10, .10), .30, np.random.default_rng(4)); B.jadi("batu_duduk", bpy.data.materials["batu-hutan"]); return h


def _turunan(x, y):
    while x is not None:
        if x == y: return True
        x = x.parent
    return False


def telepon(T0=45.3, T1=61.8):
    """1-1-5 di layar telepon, garis sinyal padam satu per satu, baterai 10%, disimpan dulu, dan nanti dinyalakan di tempat terbuka."""
    _tempat_duduk(); cahaya_hutan(); W1 = bpy.context.scene.world; o = pendaki_utama(); TK = TiraiKabut(TIRAI, .17); KR = KabutRendah((3.4, 4.8, 6.6)); PD = PakisDekat(((-1.05, .2, .9), (1.10, .35, .9))); DB = Debu(((-3, 0, .1), (3, 8, 2.4)), 60); h = HP(); PN = pin("#FF3B30"); KPL = [x for x in bpy.data.objects if x.type == "MESH" and _turunan(x, o.kepala)]; lm = lampu((-1.3, -1.3, 2.1), (0, 1.8, 1), 36, 1.3, "#FFF0D8"); lp = lampu((.35, 1.62, 1.30), (0, 1.3, .7), 3.0, .5, "#FFF6E6")
    B = V((70, 0, 0)); tz = padang(B); W2 = langit("#4FA3E3", "#DCEFF9", (.50, .64), .95); bpy.context.scene.world = W1; GH = bahan_nyala("bar-besar", "#35D07F", 1.5, 1); BB = [kotak((B.x + .36 + .17 * i, 1.32, 1.72 + .085 * i), (.125, .05, .16 + .17 * i), GH, tumpul=.015) for i in range(4)]; [setattr(b, "name", "asap_bar") for b in BB]; LB = lampu(B + V((-1.6, -2.2, 2.4)), B + V((0, 1.3, 1)), 60, 1.6, "#FFF0D0")
    k = Kamera(30, 2.8); C1, C2, C3, C4, C5 = 48.15, 52.30, 54.85, 57.75, 59.20; A = V((0, 1.80, .004)); SI = Isyarat("acung_satu"); P0 = V((0, 1.375, .715)); MT = V((0, 1.475, 1.115)); U = (V((0, 0, 1)) - (MT - P0).normalized() * (MT - P0).normalized().z).normalized()
    mt = Lintasan((48.15, 0), (50.4, .35), (52.30, .45)); AB = B + V((0, 1.30, tz(0, 1.3) + .004))
    def pada(t):
        v = round(t + T0, 5); sc = bpy.context.scene; sc.world = W2 if v >= C5 else W1; TK.perbarui(v, 1.1); PD.perbarui(v); DB.perbarui(v); pov = C1 <= v < C4; lp.data.energy = 3.0 if pov else 0; lm.data.energy = 36; tampilkan(PN.children, v < C1 and v > 46.95); tampilkan(KPL, not pov)
        if v < C1:
            id_ = halus(45.75, 46.05, v) * (1 - halus(46.75, 47.0, v)); q = SI.pose(T(A) @ T((0, .06, -.205)), id_); q["kiri"] = A + V((.20, -.27, .37)); q["kanan"] = (A + V((-.20, -.27, .37))).lerp(q["kanan"], halus(0, .5, id_)); gl = halus(47.0, 47.2, v); duduk(o, A, 0, miring=4, kepala=(-3 * id_ - 14 * gl, 0, 5 * id_), wajah=rupa(v, (0, "datar"), (45.7, "senyum"), (47.05, "tawa")), kedip=kedip(v, 46.5), **q)
            s = muncul(v, 46.98, .34); PN.matrix_world = T((0, 1.78, 1.36 + .045 * abs(math.sin((v - 47.2) * 6)) * math.exp(-max(0, v - 47.3) * 1.2))) @ R(18 * math.sin(v * 2.2), "Z") @ Matrix.Scale(.92 * s, 4); u = (v - T0) / (C1 - T0); k.o.data.lens = 29 - 4 * halus(46.7, 47.3, v); k.lihat(V((-.30 + .2 * u, -1.05, 1.0)), V((0, 1.75, .88 + .16 * halus(46.7, 47.3, v))), A + V((0, 0, .95)), 0); h.atur(JAUH)
        elif v < C4:
            tk = max(math.exp(-((v - x) / .055) ** 2) for x in (49.60, 49.84, 50.10, 51.30)); go = .004 * math.sin(v * 2.3); c = P0 + V((go, 0, .003 * math.sin(v * 3.1))); Mh = layar_mata(c, MT); sg = 4 if v < 53.25 else 3 if v < 53.55 else 2 if v < 53.85 else 1 if v < 54.10 else 0; dg = halus(49.55, 49.66, v) + halus(49.79, 49.90, v) + halus(50.05, 50.16, v) + (v > 51.22)
            h.atur(Mh, "batre" if v >= C3 else "telepon", digit=dg, bar=sg, tekan=tk, u=max(.02, muncul(v, 56.30, .3)) * (1 + .05 * math.sin((v - 56.4) * 14) * (v > 56.6))); ki = Mh @ V((-.128, -.125, -.020)); kn = Mh @ V((.128, -.125, -.020)).lerp(V((.078, -.205, .040)), halus(49.2, 49.45, v) * (1 - halus(51.6, 51.9, v))) + (MT - P0).normalized() * (-.014 * tk); g = 1 + halus(49.0, 49.3, v) * (1 - halus(51.7, 52.0, v))
            o.atur(A, 0, jongkok=.205, miring=4, kepala=(0, 0, 0), wajah="datar", kiri=ki, kanan=kn if v < C2 else Mh @ V((.128, -.125, -.020)), genggam=(.5, g if v < C2 else .5), kaki_kiri=(.105, -.29, 0), kaki_kanan=(-.105, -.29, 0), siku=(1.0, .5, -.3))
            if v < C2: f = Mh @ V((0, .030, 0)); d = .45 - .10 * mt(v); r = 0; L = 27
            elif v < C3: u = halus(52.3, 53.3, v); f = Mh @ V((.030 * u, .02 + .085 * u, 0)); d = .42 - .22 * u; r = 3 * u; L = 27
            else: u = (v - C3) / (C4 - C3); f = Mh @ V((0, -.005, 0)); d = .42 - .10 * u; r = -3 + 2 * u; L = 27
            n = (MT - P0).normalized(); k.o.data.lens = L; m = f + n * d; k.lihat(m, f, c, r)
        elif v < C5:
            sm = halus(58.30, 58.62, v); mati = v > 58.02; Mh = T(A + V((0, -.40, .66)).lerp(V((.03, -.20, .44)), sm)) @ R(180, "Z") @ R(62 + 20 * sm, "X"); h.atur(Mh if sm < .98 else JAUH, "mati" if mati else "batre"); duduk(o, A, 0, miring=6 - 2 * sm, kepala=(12 - 12 * sm, 0, 0), wajah=rupa(v, (0, "ngeri"), (58.10, "datar"), (58.6, "senyum")), kiri=Mh @ V((.085, -.09, 0)), kanan=(Mh @ V((-.085, -.02, 0))).lerp(A + V((-.20, -.27, .37)), halus(58.7, 58.95, v)), kedip=kedip(v, 58.35)); k.o.data.lens = 32; k.lihat(V((-.55, -.35, 1.12)), V((0, 1.72, .80)), o.MK.translation, -2)
        else:
            a = halus(59.35, 59.75, v); j = halus(59.9, 60.4, v); Mt = T(AB) @ R(-16, "Z"); go = .05 * math.sin(v * 2.6) * (1 - .6 * j); kn = Mt @ V((-.26 + go, -.16, 1.06)); o.atur(AB, -16, miring=-2 - 3 * a, kepala=(-14 * a, 10 * a, 0), wajah=rupa(v, (0, "senyum"), (60.4, "tawa")), kiri=Mt @ V((.30, -.14, .60)), kanan=(Mt @ V((-.30, -.14, .60))).lerp(kn, a), genggam=(.3, .7), kedip=kedip(v, 60.2)); h.atur(T(kn + V((0, -.02, .11))) @ R(-16, "Z") @ R(80, "X"), "sinyal"); u = (v - C5) / (T1 - C5); k.o.data.lens = 26; k.lihat(B + V((-.75 + .5 * u, -2.75, 1.05)), B + V((.16, 1.4, 1.12)), AB + V((0, 0, 1)), 0)
            for i, b in enumerate(BB): s = muncul(v, 60.05 + .22 * i, .30); b.scale = (s, 1, s)
        tampilkan(BB, v >= 60.05); KR.perbarui(v, k.o.matrix_world.translation, 1.0)
        if not pov and v < C5: lm.rotation_euler = (o.MK.translation - lm.location).to_track_quat("-Z", "Y").to_euler()
    pada.periksa = cek(T0, [c - T0 for c in (C1, C2, C3, C4, C5)], [o], wajah=[(45.4, 48.1, o), (57.8, 59.1, o)], **{**DUDUK, "boleh": [*DUDUK["boleh"], ("telapak_tangan", "kepala"), ("lengan", "kepala")]}); return pada, T1 - T0


def peluit(T0=61.8, T1=72.9):
    """Gesper di dada ternyata peluit. Tiga tiupan, jeda, tiga lagi, menembus hutan."""
    _tempat_duduk(); cahaya_hutan(surya=2.6, warna="#FFE2B8", atas="#8FA6B8", bawah="#EDE3D6"); o = pendaki_utama(); TK = TiraiKabut(TIRAI, .17, "#E3E0DA"); KR = KabutRendah((3.4, 4.8, 6.6)); DB = Debu(((-3, 0, .1), (3, 8, 2.4)), 60); PL = Peluit(); A = V((0, 1.80, .004)); lm = lampu((-1.3, -1.3, 2.1), (0, 1.8, 1), 36, 1.3, "#FFEBCB"); k = Kamera(30, 2.6); C1, C2 = 64.10, 68.02; ST = (68.50, 68.84, 69.18, 70.60, 70.94, 71.28); CB = CincinBunyi(ST, "#FFE27A", 1.25, 2.1, 2.3); CJ = CincinBunyi(ST, "#FFF3C4", 1.7, 5.0, 7.0, 1.2, .010); BR = Burung(V((-1.2, 7, 2.9)), (1.1, -.5, 1.5), 8, (1.4, .8, .7), .20, "#3A332E", 8); KL = [bola((0, 0, 0), .010, bahan_nyala("kilau-kecil", "#FFF6D0", 5, 1), (1, .3, 1), seg=8) for _ in range(5)]; [setattr(c, "name", "asap_kilau") for c in KL]
    TG = bpy.data.objects.new("titik_gesper", None)
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1.1); DB.perbarui(v); BR.perbarui(max(-.1, v - 68.75))
        for b, sy, *_ in BR.ekor:
            for x in (b, *sy): x.hide_render = v < 68.75
        G = o.badan.matrix_world @ V((0, -.215, .252)) if hasattr(o, "badan") else A + V((0, -.24, .52)); ang = halus(66.55, 66.95, v); na = halus(67.35, 67.65, v)
        if v < C2:
            kn0, kr0 = A + V((-.20, -.27, .37)), A + V((.20, -.27, .37)); M_ = T(A); pg = halus(65.75, 66.15, v); s = A + V((-.02, -.36, .62)); q = kn0.lerp(A + V((-.055, -.335, .50)), pg).lerp(A + V((-.10, -.44, .66)), ang).lerp(A + V((-.24, -.42, .86)), na); duduk(o, A, 0, miring=4, kepala=(16 * halus(64.0, 64.4, v) * (1 - na) - 4 * na, 0, 6 * na), wajah=rupa(v, (0, "datar"), (62.45, "kaget"), (64.2, "bingung"), (67.35, "tawa"), lama=.10), kanan=q, kiri=kr0, genggam=(.3, .8 if pg > .5 else .3), kedip=kedip(v, 63.6, 66.3)); Mp = T(q + V((.045, -.045, .045))) @ R(-20 + 40 * na, "Z") @ R(-14, "X"); PL.atur(Mp if ang > .02 else JAUH, A + V((0, -.235, .60)), .6 + 1.1 * ang)
            for i, c in enumerate(KL): u = ((v - 64.55 - .22 * i) / .7); c.hide_render = not 0 < u < 1 or v < C1; a = i * 1.3; c.location = A + V((.07 * math.cos(a), -.27, .545 + .055 * math.sin(a))); c.scale = [max(.01, math.sin(PI * min(1, max(0, u)))) * 1.0, .3, max(.01, math.sin(PI * min(1, max(0, u)))) * 2.2]
            if v < C1: u = halus(62.35, 64.1, v); k.o.data.lens = 28 + 6 * u; k.o.data.dof.aperture_fstop = 2.6; k.lihat(V((.30 - .25 * u, -1.0 + .75 * u, .98 - .10 * u)), V((0, 1.72, .84)).lerp(A + V((0, -.12, .64)), u), A + V((0, -.2, .8 - .2 * u)), 0)
            else: u = halus(64.1, 65.5, v); w = halus(66.7, 67.5, v); k.o.data.lens = 34; k.o.data.dof.aperture_fstop = 5; k.lihat(V((.16 - .10 * u, 1.02 + .06 * u, .66)).lerp(V((.12, -.30, .98)), w), A + V((0, -.20, .565)).lerp(A + V((-.05, -.05, .84)), w), (A + V((0, -.23, .55))).lerp(A + V((-.18, -.4, .86)), w), 3 - 3 * w)
        else:
            for c in KL: c.hide_render = True
            tp = max(halus(x - .10, x, v) * (1 - halus(x + .20, x + .30, v)) for x in ST); AA = V((0, 1.62, .004)); M_ = T(AA); mu = AA + V((0, -.335, 1.015)); o.atur(AA, 0, miring=2 - 8 * tp, kepala=(-6 * tp, 0, 0), wajah=rupa(v, (0, "senyum"), (69.5, "bingung"), (70.3, "senyum"), (71.5, "bingung")), kiri=M_ @ V((.30, -.14, .60)), kanan=mu + V((-.085, -.055, -.02)), genggam=(.3, .9), gepeng=.0, kedip=kedip(v, 69.75)); PL.atur(T(mu + V((0, -.030, .0))) @ R(0, "Z"), AA + V((0, -.22, .77)), 1.5); u = (v - C2) / (T1 - C2); k.o.data.lens = 25; k.o.data.dof.aperture_fstop = 4; k.lihat(V((.55 - .4 * u, -.95 - 2.1 * halus(69.4, 71.6, v), 1.02 + .35 * u)), V((0, 1.9, .98 + .14 * u)), AA + V((0, 0, 1)), 0)
        CB.perbarui(v, V((0, 1.62 - .40, 1.03)), (0, -1, .03)); CJ.perbarui(v, V((0, 2.6, 1.3)), (0, 1, .10)); KR.perbarui(v, k.o.matrix_world.translation, 1.0); lm.rotation_euler = (o.MK.translation - lm.location).to_track_quat("-Z", "Y").to_euler()
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o], wajah=[(62.0, 63.9, o), (68.1, 72.8, o)], **{**DUDUK, "boleh": [*DUDUK["boleh"], ("telapak_tangan", "kepala")]}); return pada, T1 - T0


def gelap(T0=72.9, T1=82.6):
    """Hari menggelap. Sepasang mata ternyata kunang-kunang, sosok putih ternyata kain, dan yang berbahaya: napasnya sendiri mengembun."""
    _tempat_duduk(bebas=((-1.9, 3.6, .9), (1.7, 4.2, .9))); cahaya_hutan(); W1 = bpy.context.scene.world; bg = next(n for n in W1.node_tree.nodes if n.type == "BACKGROUND"); rp = next(n for n in W1.node_tree.nodes if n.type == "VALTORGB"); sn = next(q for q in bpy.data.objects if q.type == "LIGHT" and q.data.type == "SUN"); o = pendaki_utama(); TK = TiraiKabut(TIRAI, .17, "#B9C2D6"); KR = KabutRendah((3.4, 4.8, 6.6), warna="#A9B8D6"); A = V((0, 1.80, .004)); k = Kamera(30, 2.6); C1, C2, C3 = 77.12, 79.70, 81.10
    semak([(-1.75 + .32 * i, 3.75 + .12 * (i % 2), .95 + .2 * (i % 3)) for i in range(5)], 74); KU = bahan_nyala("kunang", "#D8FF5A", 14, 1); MT_ = [bola((0, 0, 0), .040, KU, seg=12) for _ in range(2)]; SY = [kotak((0, 0, 0), (.055, .022, .003), bahan("sayap-kunang", "#C9D7F2", .4), tumpul=0) for _ in range(4)]; [setattr(c, "name", "asap_kunang") for c in (*MT_, *SY)]
    KP = Terpal("#EEF2F7", 20, "putih", .10); DH = tali([V((1.05, 4.1, 2.15)).lerp(V((2.6, 4.4, 2.35)), t) for t in np.linspace(0, 1, 8)], .035, bahan("dahan", "#4A3A30", .9)); DH.name = "batang_dahan"; NP = Napas(9, "#C9D8F2", .13); lm = lampu((-1.6, -1.2, 2.3), (0, 1.8, 1), 30, 1.4, "#FFE6C4"); bl = lampu((1.9, 4.6, 3.4), (0, 1.8, .8), 0, 1.6, "#7FA2FF"); mt = lampu((-1.2, .9, 1.0), (-1.1, 3.7, .7), 0, .8, "#6F8FE0")
    warna_ = ((hx("#E6EEEC"), hx("#8FB0BE")), (hx("#F0A06A"), hx("#5B6AA0")), (hx("#26345F"), hx("#0C1536")))
    def pada(t):
        v = round(t + T0, 5); s1, s2 = halus(72.9, 74.8, v), halus(74.6, 76.9, v); TK.perbarui(v, 1.1)
        for i in (0, 1): c = [a + (b - a) * s1 for a, b in zip(warna_[0][i], warna_[1][i])]; c = [a + (b - a) * s2 for a, b in zip(c, warna_[2][i])]; rp.color_ramp.elements[i].color = (*c, 1)
        bg.inputs[1].default_value = .95 - .20 * s1 - .33 * s2; sn.data.energy = 3.4 - 1.4 * s1 - 1.75 * s2; sn.data.color = [a + (b - a) * s1 * (1 - s2) + (c - a) * s2 for a, b, c in zip((1, .88, .68), (1, .50, .25), (.35, .48, 1))]; sn.rotation_euler = [math.radians(q) for q in (52 + 22 * s1 - 24 * s2, 0, 28 + 40 * s1 + 80 * s2)]; lm.data.energy = 30 + 34 * s2; lm.data.color = [a + (b - a) * s2 for a, b in zip(hx("#FFE6C4"), hx("#A9BEFF"))]; bl.data.energy = 85 * s2; TK.s_w = None; TK.w = [a * (1 - .62 * s2) for a in hx("#B9C2D6")]
        tampilkan([KP.o], C2 <= v < C3); mt.data.energy = 26 if C1 <= v < C2 else 30 if C2 <= v < C3 else 0; mt.location = (-1.2, .9, 1.0) if v < C2 else (1.0, 1.6, 1.9); mt.rotation_euler = ((V((-1.1, 3.7, .7)) if v < C2 else V((1.75, 4.2, 1.3))) - mt.location).to_track_quat("-Z", "Y").to_euler()
        if v < C1: ks = halus(73.0, 73.4, v) * (1 - halus(74.3, 74.7, v)); duduk(o, A, 0, miring=5 + 4 * s2, kepala=(3 + 8 * halus(74.9, 75.5, v), 38 * math.sin((v - 73.0) * 2.4) * ks, 0), wajah=rupa(v, (0, "senyum"), (74.3, "bingung"), (75.3, "sedih"), (76.5, "ngeri")), kedip=kedip(v, 73.9, 75.2, 76.2)); u = (v - T0) / (C1 - T0); k.o.data.lens = 27 + 3 * u; k.lihat(V((.45 - .3 * u, -1.55 + .35 * u, 1.02)), V((0, 1.9, .98)), A + V((0, 0, .95)), 0)
        elif v < C2:
            br = halus(79.02, 79.45, v); duduk(o, A, 0, miring=3, kepala=(0, 40, 0), wajah="ngeri"); k.o.data.lens = 30 + 5 * halus(77.2, 78.8, v); k.lihat(V((-1.0, .55, .92)), V((-1.12, 3.7, .74)), V((-1.12, 3.5, .74)), 2)
        elif v < C3: duduk(o, A, 0, miring=3, kepala=(0, -40, 0), wajah="ngeri"); k.o.data.lens = 27 + 3 * (v - C2); k.lihat(V((1.35, .75, .98)), V((1.75, 4.2, 1.38)), V((1.75, 4.2, 1.4)), -3)
        else: gg = .007 * math.sin(v * 88); lm.data.energy = 60; duduk(o, A + V((gg, 0, 0)), 0, turun=.012, miring=9, kepala=(6, 0, 3 * math.sin(v * 80) * .3), wajah=rupa(v, (0, "ngeri"), (81.5, "sedih")), kiri=A + V((.055 + gg, -.27, .50)), kanan=A + V((-.055 + gg, -.27, .54)), kedip=kedip(v, 81.9)); u = (v - C3) / (T1 - C3); k.o.data.lens = 31 + 3 * u; k.lihat(V((.22, .02, 1.0)), V((.02, 1.74, .84)), o.MK.translation, 2)
        for i, c in enumerate(MT_):
            q = max(0, v - 79.0); kd = 1 - .95 * kedip(v, 78.15, lama=.14); c.hide_render = not C1 <= v < C2; c.location = V((-1.22 + .20 * i, 3.10, .78)) + V(((i - .5) * 1.5 * q + .10 * math.sin(q * 9 + i), -.8 * q, .95 * q + .10 * math.sin(q * 11 + 2 * i))); c.scale = (1, 1, max(.06, 1.25 * kd if q == 0 else 1))
            for j in (0, 1): w = SY[2 * i + j]; w.hide_render = c.hide_render or q <= 0; w.matrix_world = T(c.location + V((.03 * (1 if j else -1), 0, .04))) @ R((1 if j else -1) * (30 + 40 * math.sin(v * 60)), "Y")
        an = math.sin(v * 3.1); KP.atur((1.50, 4.22, 2.12), (2.02, 4.30, 2.16), (1.36 + .10 * an, 4.05 + .12 * math.sin(v * 2.3), .52), (2.16 + .12 * an, 4.12, .50), .02, .11, v * .6, .02); NP.perbarui(v, o.MK.translation + V((0, -.27, -.10)), (0, -1, .10), k.o.matrix_world.translation, (81.14, 81.95) if v >= C3 else (), 1.0, 1.25); KR.perbarui(v, k.o.matrix_world.translation, 1.1)
    pada.periksa = cek(T0, [c - T0 for c in (C1, C2, C3)], [o], wajah=[(73.0, 77.0, o), (81.2, 82.5, o)], **DUDUK); return pada, T1 - T0

"""Detik 52 sampai 65,7: jalan selicin kaca, ban, motor tergelincir, macet, kabel berselimut es, listrik padam."""
from kendaraan import *
from adegan_c import berjaket
JL = {**SALJU, "abaikan": SALJU["abaikan"] + ["mobil", "motor", "ban"], "muncul": SALJU["muncul"] + ["motor", "mobil"]}


def licin(T0=52.0, T1=54.4):
    """Hero kehilangan keseimbangan di aspal es sementara mobil berputar pelan di belakangnya."""
    h = jalan(es=True); selimuti(1, ("es-aspal", "cat-mobil")); o = hero(); g, rd = mobil(.5); HS = HujanSalju(((-5, -5, 0), (5, 14, 6)), 2400, angin=(.5, -.1)); lampu((1.6, -1.0, 2.6), (.3, 1.8, .8), 40, 1.4, "#FFF4E6"); A0 = V((.40, 2.2, .016)); SS = SemburSalju([(52.2 + i * .05, (.40 + (.1 if i % 2 else -.1), 2.1, .03), (0, .3, .5), 1.0, 5) for i in range(40)], (.006, .016), .45, warna=bahan_es())
    S = [(52.0, (24, 27), 5.0, (-.55, -1.15, .34), (-.10, -.70, .42), (.12, 3.2, .74), (.26, 3.0, .80), lambda v: A0 + V((0, 0, .7)), (-4, 3))]; kam, pot, k = syuting(T0, T1, S, isi=1.6)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); SS.perbarui(v); u = (v - 52.0) / 2.4; g.matrix_world = T((-1.35 + .9 * u, 11.5 - 7.4 * (1 - (1 - u) ** 1.5), .012)) @ R(25 + 285 * u, "Z"); putar_roda(rd, v * 7)
        w = 8.5; s1, s2 = math.sin(v * w), math.cos(v * w); P = T(A0 + V((.05 * math.sin(v * 3), 0, 0))); lean = 15 * math.sin(v * 5.2)
        o.atur(P.translation, 12, wajah="ngeri", samping=lean, miring=10 * math.cos(v * 4.1), kepala=(4, 0, -lean * .7), kiri=P @ V((.45, -.10 + .16 * s1, .78 + .14 * s2)), kanan=P @ V((-.45, -.10 - .16 * s1, .78 - .14 * s2)), kaki_kiri=(.02, .20 * s1, .02 + .03 * max(0, s2)), kaki_kanan=(-.02, -.20 * s1, .02 + .03 * max(0, -s2)), jongkok=.045, genggam=.3)
    pada.periksa = cek(T0, pot, [o], lompat=[(52.0, 54.4)], **JL); return pada, T1 - T0


def ban(T0=54.4, T1=57.3):
    """Ban biasa berputar di tempat; ban salju berpaku menggigit es dan maju."""
    studio("#CFE4F3"); ES = bahan("es-lantai", "#A9D3EC", .05, "#D6EEFA", 1.4, .03, Coat_Weight=1, Coat_Roughness=.02); kotak((0, .6, .01), (3.4, 5.4, .06), ES, tumpul=.02).name = "es_lantai"; HS = HujanSalju(((-3, -4, 0), (3, 5, 4)), 700, angin=(.2, 0)); PL, BT = bahan("pelek", "#D7DDE2", .22, Metallic=.9), bahan("baut", "#59636D", .3, Metallic=.9)
    def satu(x, paku):
        g = kosong("ban"); q = muat("grab3d:car-tire", tinggi=1.0, putar=0); q.parent = g; q.matrix_basis = R(90, "Z") @ T((0, 0, -.5)); [setattr(c, "name", "ban_" + c.name) for c in q.children]; w = .30; tabung((-.10, 0, 0), (.10, 0, 0), .325, PL, g, 48).name = "ban_pelek"
        for s in (-1, 1):
            tabung((s * .10, 0, 0), (s * .125, 0, 0), .07, BT, g, 24).name = "ban_as"
            for i in range(5): a = 2 * PI * i / 5; tabung((s * .10, .18 * math.cos(a), .18 * math.sin(a)), (s * .108, .18 * math.cos(a), .18 * math.sin(a)), .062, bahan("lubang-pelek", "#2A323A", .6), g, 20).name = "ban_lubang"
        if paku:
            PK = bahan("paku-ban", "#F4F7FA", .15, Metallic=1.0); AL = bahan("alur-ban", "#1B2026", .9)
            for i in range(30):
                a = 2 * PI * i / 30
                for x_ in ((-.115, -.04, .04, .115) if i % 2 else (-.08, 0, .08)): u = V((0, math.cos(a), math.sin(a))); tabung(V((x_, 0, 0)) + u * .485, V((x_, 0, 0)) + u * .530, .015, PK, g, 10, r2=.007).name = "ban_paku"
                blk = kotak((0, 0, 0), (.30, .055, .030), AL, induk=g, tumpul=.008); blk.matrix_basis = R(math.degrees(a), "X") @ T((0, 0, .494)) @ R(16 if i % 2 else -16, "Z"); blk.name = "ban_blok"
        return g
    a, b = satu(0, False), satu(0, True); SS = SemburSalju([(54.4 + i * .03, (-.05 if False else -.02, .18, .06), (.0, 1.3, .55), 1.7, 6) for i in range(96)], (.006, .020), .5, warna=bahan("serpih-es", "#EAF6FF", .3, Emission_Color="#CFE9FF", Emission_Strength=.3)); S2 = SemburSalju([(56.52, (.36 + .05 * i, .1, .06), (0, 0, .7), 1.6, 12) for i in range(5)], (.008, .024), .6)
    S = [(54.4, (36, 27), 5.0, (-1.05, -3.6, .92), (-.50, -3.8, 1.02), (.0, 0, .60), (.05, 0, .60), None, (3, 0)), ]; kam, pot, k = syuting(T0, T1, S, isi=1.4); lampu((1.8, -2.4, 2.4), (0, 0, .5), 60, 1.4, "#FFF2DC"); lampu((-2.2, 1.6, 2.2), (0, 0, .6), 50, 1.0, "#BFE0FF")
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); SS.perbarui(v); S2.perbarui(v); g = kunci(v, (56.05, 0), (56.40, 1)); xa = -.42 * g; gt = .012 * math.sin(v * 47); a.matrix_world = T((xa + .05 * math.sin(v * 6.5), .02 * math.sin(v * 9), .535 + abs(gt))) @ R(7 * math.sin(v * 6.5), "Z") @ R(-v * 1100, "X"); SS.o.location = (xa, 0, 0)
        u = v - 56.18; z = .565 + max(0, 2.6 - .5 * 40 * u * u) if 0 <= u < .37 else (.565 + .10 * abs(math.sin((u - .37) * 16)) * math.exp(-(u - .37) * 9) if u >= .37 else 9); mj = .55 * halus(56.70, 57.35, v); b.matrix_world = T((.42, .15 - mj, z)) @ R(-math.degrees(mj / .52), "X")
    pada.periksa = cek(T0, pot, [], muncul=["ban", "es", "salju"], abaikan=["ban", "salju", "es"]); return pada, T1 - T0


def gelincir(T0=57.3, T1=59.2):
    """Motor selip pelan: motornya rebah, pengendaranya meluncur duduk sambil berputar. Tidak ada yang terluka."""
    h = jalan(es=True); selimuti(1, ("es-aspal", "scooter", "Scooter")); w = berjaket("kantor"); helm(w); mt = Motor(); HS = HujanSalju(((-5, -5, 0), (5, 14, 6)), 2400, angin=(.5, -.1)); lampu((1.2, .2, 2.6), (0, 2.6, .8), 40, 1.4, "#FFF4E6"); an = berjaket("anak"); hr = hero(); ts = 58.16; y1 = 8.2 - 4.2 * (ts - 57.3)
    SS = SemburSalju([(ts + .10 + i * .04, (.35 + .03 * i, y1 - .5 - .09 * i, .05), (.4, -.6, .7), 1.5, 14) for i in range(16)], (.008, .028), .6)
    S = [(57.3, (26, 30), 5.0, (-.95, -1.10, .52), (-.55, -.55, .62), (.10, 4.0, .80), (.22, 1.9, .55), lambda v: w.MK.translation, (-3, 4), "lurus")]; kam, pot, k = syuting(T0, T1, S, isi=1.6)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); SS.perbarui(v); u = v - ts
        if u < .16: y = 8.2 - 4.2 * (v - 57.3); g = halus(57.75, 58.16, v); mt.naiki(w, (.05 + .05 * math.sin(v * 9) * g, y, .012), 26 * halus(0, .16, u), 9 * math.sin(v * 13) * g + 24 * halus(0, .16, u), 4.2 * (v - 57.3), wajah=rupa(v, (57, "datar"), (57.85, "ngeri")), kepala=(0, 0, 0), kedip=kedip(v, 57.55))
        else:
            q = u - .16; e = 1 - math.exp(-2.6 * q); r = halus(0, .24, q); ym = 8.2 - 4.2 * (ts + .16 - 57.3); mt.atur(T((.10 + .78 * e, ym - 1.05 * e, .012 + .02 * r)) @ R(26 + 150 * e, "Z") @ T((0, 0, .17 * r)) @ R(24 + 60 * r, "Y"), 4.2 * v); w.KAKI = .29 - .02 * r
            tb = ts + .16; mi = 9 * math.sin(tb * 13) + 24; M0 = T((.05 + .05 * math.sin(tb * 9), ym, .012)) @ R(26, "Z") @ R(mi, "Y"); A0 = M0 @ (Motor.SADEL - V((0, 0, .465))); h0 = lambda x: M0 @ V((Motor.PEGANG.x * x, Motor.PEGANG.y, Motor.PEGANG.z)); lp = halus(0, .20, q)
            A = V((A0.x + (.15 - A0.x) * e, A0.y - 1.75 * e, A0.z * (1 - r) - .323 * r + .16 * math.sin(PI * min(1, q / .24)))); ar = 26 - 400 * e; M = T(A) @ R(ar, "Z"); w.atur(A, ar, wajah="kaget" if q < .5 else "ngeri", miring=6 - 14 * r, samping=mi * (1 - r), kepala=(0, 0, 10 * r * math.sin(v * 11)), kiri=campur_titik(h0(1), M @ V((.40, -.10, .80 + .08 * math.sin(v * 17))), lp), kanan=campur_titik(h0(-1), M @ V((-.40, -.10, .80 - .08 * math.sin(v * 17))), lp), kaki_kiri=(-.02 + .07 * r, -.38 + .02 * r, .045 + .335 * r), kaki_kanan=(.02 - .07 * r, -.38 + .02 * r, .045 + .335 * r), genggam=.3)
        X = T((-1.55, 5.2, .06)) @ R(30, "Z"); hr.atur(X.translation, 30, wajah=rupa(v, (57, "datar"), (58.2, "kaget")), kepala=(0, -10, 0), kiri=X @ V((.26, -.24, .60 + .45 * halus(58.2, 58.4, v))), kanan=X @ V((-.26, -.24, .60 + .45 * halus(58.2, 58.4, v)))); Y = T((1.75, 6.4, .06)) @ R(-24, "Z"); an.atur(Y.translation, -24, wajah="kaget", kiri=Y @ V((.10, -.18, .72)), kanan=Y @ V((-.10, -.18, .72)))
    pada.periksa = cek(T0, pot, [w, hr, an], lompat=[(57.3, 59.2)], **JL); pada.periksa["boleh"] += [("tungkai", "aspal"), ("pinggul", "aspal"), ("torso", "aspal"), ("tangan", "tk")]; return pada, T1 - T0


def macet(T0=59.2, T1=60.3):
    """Dua lajur mobil bersalju yang tidak bergerak, dilihat dari atas."""
    h = jalan(es=True); L = []
    for i, (x, y, a, r) in enumerate(((1.05, 1.2, 180, .5), (-1.05, 2.4, 0, .02), (1.1, 5.2, 176, .66), (-1.0, 6.5, -5, .33), (1.0, 9.2, 184, .10), (-1.1, 10.6, 4, .80), (1.05, 13.4, 178, .5), (-1.05, 14.8, 0, .22), (1.0, 17.6, 182, .72), (-1.0, 19, 0, .5), (1.05, 21.8, 180, .3), (-1.05, 23.2, 2, .05))): g, _ = mobil(r, .95, True); g.matrix_world = T((x, y, .012)) @ R(a, "Z"); L.append((g, x, y, a))
    selimuti(1, ("es-aspal", "scooter", "cat-mobil")); mt = Motor(); w = berjaket("pedagang"); helm(w, "#2F7FD1"); HS = HujanSalju(((-6, -4, 0), (6, 20, 9)), 3200, angin=(.5, -.1)); ma = Lintasan((59.2, (.15, -1.9, 2.1)), (60.3, (-.2, -2.6, 4.3))); k = Kamera(24, 8); AS = [AsapHalus((x + .3, y - 1.75 if a > 90 else y + 1.75, .25), .8, 10, .16, .16, "#E8EEF6", .7, 3 + i) for i, (g, x, y, a) in enumerate(L[:4])]
    def pada(t):
        v = round(t + T0, 5); m = ma(v); k.o.data.lens = 24; k.lihat(m, V((0, 5.6, .3)), V((0, 5, .6)), 2 * math.sin(v * 2)); HS.perbarui(v, m); [q.perbarui(v, m) for q in AS]; mt.naiki(w, (0, 4.2, .012), 180 - 8, 3 * math.sin(v * 5), 0, wajah="datar")
        for i, (g, x, y, a) in enumerate(L): kl = max(0, math.sin(v * 9 + i * 2)) * (i % 3 == 0); g.matrix_world = T((x, y, .012 + .012 * kl)) @ R(a, "Z") @ R(1.2 * kl, "Y")
    pada.periksa = cek(T0, [], [w], lompat=[(T0, T1)], **JL); return pada, T1 - T0


def kabel(T0=60.3, T1=65.7):
    """Kabel listrik melengkung dibebani es, lalu lampu kampung padam bergantian sampai gelap."""
    h = jalan(tiang=False); selimuti(1, ("aspal", "kabel")); [tiang_listrik(a) for a in h.tiang]; KB, ESK = bahan("kabel", "#17181C", .7), bahan("es-kabel", "#D9EEFA", .12, Coat_Weight=1, Emission_Color="#9CCBEA", Emission_Strength=.12); n = 29; K = []
    for a, b in zip(h.tiang, h.tiang[1:]):
        for x in (-.55, 0, .55): A, B = V(a) + V((x, 0, 5.78)), V(b) + V((x, 0, 5.78)); t1 = tali([A.lerp(B, i / (n - 1)) for i in range(n)], .016, KB); t1.name = "tali_listrik"; t2 = tali([A.lerp(B, i / (n - 1)) for i in range(n)], .055, ESK); t2.name = "tali_es"; gt = [tabung((0, 0, 0), (0, 0, -1), .022, ESK, None, 8, tumpul=0, r2=.002) for _ in range(20)]; [setattr(q, "name", "tali_es_gantung") for q in gt]; K.append((A, B, t1, t2, gt))
    HS = HujanSalju(((-6, -4, 0), (6, 16, 9)), 3400, laju=1.8, angin=(1.0, -.2)); o = hero(); rn = random.Random(5); GJ = [[rn.uniform(.35, 1) for _ in range(20)] for _ in K]; PR = V((-2.45, 8, 5.78)); PK = Semburan(70, .22, "kawat", ("#FFF3C0", "#9FD8FF", "#FFFFFF"), 1.6) if False else None; KL = bpy.data.lights.new("kilat", "POINT"); KO = taut(bpy.data.objects.new("lampu_kilat", KL)); KO.location = PR + V((.3, -.4, -.2)); KL.color = hx("#9FD4FF"); BL = bola(PR + V((.0, -.12, -.25)), .16, nyala("kilat-biru", "#BFE6FF", 14)); BL.name = "lampu_bola"; SS = SemburSalju([(63.05 + .09 * i, PR + V((0, -.1, -.2)), (.3, -.3, .3), 2.4, 40) for i in range(5)], (.008, .022), .55, warna=nyala("bunga-api", "#FFE9A8", 9))
    RM = {}
    for q in bpy.data.objects:                                                                             # jendela tiap rumah dipadamkan sendiri-sendiri
        if q.type == "MESH" and q.material_slots and q.material_slots[0].material and q.material_slots[0].material.name.startswith(("jendela-malam", "tirai-malam")): RM.setdefault((q.parent.name if q.parent else q.name), []).append(q)
    ur = sorted(RM, key=lambda n_: -bpy.data.objects[n_].matrix_world.translation.y); JM = {}
    for i, n_ in enumerate(ur):
        for q in RM[n_]: q.data = q.data.copy(); m0 = q.data.materials[0]; ky = (i, m0.name); m1 = JM.setdefault(ky, None) or m0.copy(); JM[ky] = m1; q.data.materials[0] = m1
    SK = {}; [SK.setdefault(i, []).append((s := next(x for x in m1.node_tree.nodes if x.type in ("EMISSION", "BSDF_PRINCIPLED"))).inputs["Strength" if s.type == "EMISSION" else "Emission Strength"]) for (i, _), m1 in JM.items()]; E0 = {i: [e.default_value for e in q] for i, q in SK.items()}; mt_ = [63.30 + 1.72 * (i / max(1, len(ur) - 1)) ** .9 for i in range(len(ur))]
    ma = Lintasan((60.3, (-1.05, 1.2, 1.30)), (62.9, (-1.35, 3.0, 1.55)), (62.95, (1.05, -4.0, 2.30)), (65.7, (.55, -2.5, 2.05))); li_ = Lintasan((60.3, (-2.35, 8.6, 5.0)), (62.9, (-2.35, 11.6, 4.6)), (62.95, (-.2, 10, 2.15)), (65.7, (-.1, 10, 1.75))); k = Kamera(26, 9); ml = h.ml; MT = next(x for x in bpy.data.materials["putih-mata"].node_tree.nodes if x.type == "BSDF_PRINCIPLED"); MT.inputs["Emission Color"].default_value = (1, 1, 1, 1)
    def pada(t):
        v = round(t + T0, 5); a = v < 62.95; b = halus(60.3, 62.6, v); m = ma(v); k.o.data.lens = 27 + 5 * (v - 60.3) / 2.6 if a else 25 + 3 * (v - 62.95) / 2.75; k.lihat(m, li_(v), li_(v), -5 + 3 * (v - 60.3) if a else 0); HS.perbarui(v, m); SS.perbarui(v)
        for j, (A, B, t1, t2, gt) in enumerate(K):
            sg = .5 + 1.25 * b; gy = .05 * math.sin(v * 2.3 + j); P = [A.lerp(B, i / (n - 1)) + V((gy * math.sin(PI * i / (n - 1)), 0, -4 * sg * (i / (n - 1)) * (1 - i / (n - 1)))) for i in range(n)]; atur_tali(t1, P); atur_tali(t2, [p - V((0, 0, .012)) for p in P]); t2.data.bevel_depth = .018 + .045 * b
            for i, q in enumerate(gt): p = P[min(n - 2, 2 + int(i * (n - 4) / 20))]; q.matrix_world = T(p - V((0, 0, .02))) @ Matrix.Diagonal((1, 1, (.04 + .42 * b) * GJ[j][i], 1))
        g = halus(62.95, 64.9, v) if not a else 0; cuaca(ml, 0, ("#7F9CBC", "#D5DFEA", .72, 1.9, "#F3F6FF"), ("#0B1424", "#16243A", .10, .10, "#8FB0E8")) if g == 0 else cuaca(ml, .30 + .70 * g if v < 65.08 else 1, ("#7F9CBC", "#D5DFEA", .72, 1.9, "#F3F6FF"), ("#070D18", "#101B2C", .05 if v > 65.08 else .16, .05 if v > 65.08 else .25, "#8FB0E8"))
        for i, q in SK.items():
            u = v - mt_[i]; f = 1 if u < -.22 else (.25 if int(u * 34) % 2 else 1) if u < 0 else 0
            for e, x in zip(q, E0[i]): e.default_value = x * f * (1 + 1.2 * g)
        kl = max([math.exp(-((v - tk) / .035) ** 2) for tk in (63.08, 63.19, 63.33, 63.60)]); KL.energy = 900 * kl; BL.hide_render = kl < .15; BL.scale = [.5 + 1.2 * kl] * 3
        gl = v > 65.08; bpy.context.scene.view_settings.exposure = -2.6 if gl else -.05; MT.inputs["Emission Strength"].default_value = 5.0 if gl else 0
        bl = halus(64.70, 64.96, v); ar0 = 176 * (1 - bl); P0 = V((.10, 1.55, .06 + .09 * math.sin(PI * bl))); PM = T(P0) @ R(ar0, "Z"); o.atur(P0, ar0, wajah=rupa(v, (60, "kaget"), (64.95, "ngeri"), lama=.02), kepala=(-14, 0, 0) if v < 64.95 else (0, 0, 0), kiri=PM @ V((.30, -.12, .56)), kanan=PM @ V((-.30, -.12, .56)), kedip=kedip(v, 65.32, 65.5, lama=.08))
    pada.periksa = cek(T0, [62.95 - T0], [o], lompat=[(64.68, 65.0)], **JL); return pada, T1 - T0

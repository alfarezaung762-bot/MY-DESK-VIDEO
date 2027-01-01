"""Detik 18,55 sampai 32: khatulistiwa, es Puncak Jaya yang hampir habis, lalu suhu jatuh di bawah nol."""
from jalan import *
from busana import khas
PETA = os.path.join(D, "../assets/peta/bumi.jpg")


def bola_bumi(p, r):
    """Bola dunia dari peta Natural Earth. Kembalikan (empty, fungsi titik(bujur, lintang, jari))."""
    g = kosong("bumi"); g.location = p; n, m = 120, 60; lo, la = np.radians(np.linspace(-180, 180, n + 1)), np.radians(np.linspace(-90, 90, m + 1)); v = [(r * math.cos(b) * math.cos(a), r * math.cos(b) * math.sin(a), r * math.sin(b)) for a in lo for b in la]; f = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m)]
    me = bpy.data.meshes.new("bumi"); me.from_pydata(v, [], f); uv = me.uv_layers.new(name="uv"); q = [(i, j) for i in range(n) for j in range(m) for i, j in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; uv.data.foreach_set("uv", [x for i, j in q for x in (i / n, j / m)]); me.polygons.foreach_set("use_smooth", [True] * len(f)); mt = bahan("bumi-kulit", "#2B78C8", .38, Coat_Weight=.35); nt = mt.node_tree; t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(PETA), check_existing=True); nt.links.new(t.outputs[0], next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"]); me.materials.append(mt); o = taut(bpy.data.objects.new("bumi_bola", me)); o.parent = g
    return g, lambda a, b, k=1.0: V((r * k * math.cos(math.radians(b)) * math.cos(math.radians(a)), r * k * math.cos(math.radians(b)) * math.sin(math.radians(a)), r * k * math.sin(math.radians(b))))


def gunung(p, s=1.0):
    """Puncak bersalju abadi di atas alas kayu. Kembalikan fungsi es(q): 1 penuh, 0 habis."""
    n = 96; X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n), indexing="ij"); X, Y = X * np.sqrt(1 - Y ** 2 / 2), Y * np.sqrt(1 - X ** 2 / 2); r = np.hypot(X, Y); H = np.zeros((n, n))
    for i in range(n):
        for j in range(n): q = V((X[i, j] * 2.1 + 3, Y[i, j] * 2.1, 1.7)); H[i, j] = .55 * (1 - abs(noise.noise(q))) + .28 * (1 - abs(noise.noise(q * 2.3))) + .12 * noise.noise(q * 5.1)
    Z = np.clip(1 - r, 0, 1) ** 1.25 * (.72 + .75 * H); Z = Z / Z.max() * 1.30; k = np.clip((r - .93) / .07, 0, 1); Z = Z * (1 - k); m = bahan("batu-gunung", "#7D7A78", .92, "#565357", 7, .7); nt = m.node_tree; b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"); N, L = nt.nodes.new, nt.links.new
    ge, sx, nz, ad, cr = N("ShaderNodeNewGeometry"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeTexNoise"), N("ShaderNodeMath"), N("ShaderNodeValToRGB"); L(ge.outputs["Position"], sx.inputs[0]); nz.inputs["Scale"].default_value = 6; L(ge.outputs["Position"], nz.inputs["Vector"]); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = .38; L(nz.outputs[0], ad.inputs[0]); L(sx.outputs[2], ad.inputs[2]); mp = N("ShaderNodeMapRange"); mp.inputs["From Min"].default_value, mp.inputs["From Max"].default_value = p[2] + .15, p[2] + .2 + 1.3 * s; L(ad.outputs[0], mp.inputs["Value"]); L(mp.outputs[0], cr.inputs[0])
    e = cr.color_ramp.elements; e[0].color, e[1].color = (*hx("#3E7F3C"), 1), (*hx("#8B8784"), 1); e[1].position = .62; x = e.new(.36); x.color = (*hx("#5F7A45"), 1); x = e.new(.46); x.color = (*hx("#6D6866"), 1); L(cr.outputs[0], b.inputs["Base Color"])
    R1 = Rakit(); R1.kisi(np.stack([X * s, Y * s, Z * s], -1), (1, 1, 1)); o, _ = R1.jadi("gunung", [m]); o.location = p; tabung(V(p) - V((0, 0, .30)), V(p) + V((0, 0, .004)), 1.0 * s, bahan("alas-kayu", "#9A6238", .5, "#7C4B28", 5, .1), seg=80).name = "gunung_alas"
    i0, j0 = np.unravel_index(Z.argmax(), Z.shape); d = np.hypot(X - X[i0, j0], Y - Y[i0, j0]); J = np.array([[noise.noise(V((X[i, j] * 5, Y[i, j] * 5, 9))) for j in range(n)] for i in range(n)]); R2 = Rakit(); R2.kisi(np.stack([X * s, Y * s, Z * s], -1), (1, 1, 1)); e2, _ = R2.jadi("es_puncak", [bahan("es-abadi", "#F2F8FE", .30, benjol=.3, skala=9, Coat_Weight=.6, Subsurface_Weight=.25, Subsurface_Scale=.05, Emission_Color="#BFE2FF", Emission_Strength=.10)]); e2.location = p
    puncak = V(p) + V((X[i0, j0] * s, Y[i0, j0] * s, Z.max() * s))
    def es(q): t = np.clip((.10 + .50 * q) * (1 + .55 * J) - d, -.06, .30) * (.30 + .10 * q); t = np.where(t > 0, t, -.03); e2.data.vertices.foreach_set("co", np.stack([X * s, Y * s, (Z + t) * s], -1).astype(np.float32).ravel()); e2.data.update(); e2.hide_render = q <= 0
    return es, puncak


def fakta(T0=18.55, T1=27.4):
    studio(); o = hero(); B = V((.06, .95, 2.02)); r = .80; g, ttk = bola_bumi(B, r); pass
    KH = nyala("garis-khatulistiwa", "#FF5A2E", 3.2); busur = [tali([ttk(107 + a + 6 * i, 0, 1.012) for i in range(2)], .013, KH, induk=g) for a in range(-180, 180, 6)]; [setattr(q, "name", "tali_khatulistiwa") for q in busur]
    MR = bahan("pin-merah", "#E5382C", .25, Coat_Weight=.8); pin = kosong("pin", g); bola((0, 0, .20), .068, MR, induk=pin).name = "pin_kepala"; tabung((0, 0, .17), (0, 0, 0), .040, MR, pin, 24, r2=.004).name = "pin_batang"; bola((0, -.055, .20), .026, bahan("putih-pin", "#FFFFFF", .4), induk=pin); q0 = ttk(107, -6.2, 1.0); MP = T(q0) @ (q0.normalized() + V((0, 0, .75))).to_track_quat("Z", "Y").to_matrix().to_4x4()
    es, pk = gunung((8.25, .55, .30), .80); es(1); sy = bola((9.05, 1.35, 2.55), .30, nyala("surya-kecil", "#FFB02E", 5)); sy.name = "lampu_surya"; sinar = [kotak((0, 0, 0), (.05, .02, .17), nyala("sinar-kecil", "#FFC85A", 4)) for _ in range(12)]; [setattr(q, "name", "lampu_sinar") for q in sinar]; tetes = [bola((0, 0, -9), .022, bahan("tetes", "#6FC3F2", .06, Coat_Weight=1), (.8, .8, 1.2), seg=14) for _ in range(14)]; [setattr(q, "name", "debu_tetes") for q in tetes]
    py = payung(T((0, 0, -9)), "#F2C14E"); lampu((-1.6, -2.6, 2.8), (.2, .5, 1), 70, 1.6, "#FFF2DC"); lh = lampu((9.6, -.6, 2.8), pk, 30, .8, "#FFC07A"); lampu((6.6, -2.2, 2.6), (8.2, .4, 1), 60, 1.5, "#FFF2DC")
    S = [(18.55, (32, 36), 6.0, (.45, -4.45, 1.30), (.10, -4.05, 1.36), (.0, .5, 1.42), (.04, .5, 1.50), lambda v: V((.0, .1, 1.6)), (0, 0)), (21.62, (25, 28), 5.0, (7.3, -4.60, 1.40), (7.7, -4.30, 1.50), (8.02, .3, 1.18), (8.03, .3, 1.22), lambda v: pk, (0, 0)), (24.86, (28, 34), 5.0, (8.7, -4.35, 1.55), (8.35, -4.0, 1.60), (7.98, .2, 1.24), (8.02, .2, 1.34), lambda v: pk, (-2, 0))]
    kam, pot, k = syuting(T0, T1, S, isi=1.6)
    def pada(t):
        v = round(t + T0, 5); kam(v); g.rotation_euler.z = math.radians(-90 - kunci(v, (18.55, 15), (20.0, 104), (21.7, 112))); u = muncul(v, 20.02, .30); pin.matrix_basis = MP @ T((0, 0, .5 * (1 - u))) @ Matrix.Scale(max(.001, u), 4)
        for i, b in enumerate(busur): b.hide_render = (abs(-180 + 6 * i) + 1) / 182 > halus(20.42, 21.15, v)
        q = kunci(v, (21.6, 1), (25.05, .96), (26.35, .10), (27.4, 0.0)); es(max(.02, q)); hot = halus(26.3, 26.9, v); sy.scale = [1 + .45 * hot + .05 * math.sin(v * 9)] * 3; lh.data.energy = 30 + 90 * hot
        for i, c in enumerate(sinar): a = 2 * PI * i / 12 + v * .5; R_ = .44 + .16 * hot + .03 * math.sin(v * 7 + i); c.matrix_world = T(sy.location + V((R_ * math.cos(a), 0, R_ * math.sin(a)))) @ R(90 - math.degrees(a), "Y")
        for i, c in enumerate(tetes): w = (v * .8 + i * .37) % 1.0; a = i * 2.399; ya = 25.1 < v < 27.3; c.location = pk + V(((.06 + .40 * w) * math.cos(a), -abs((.06 + .40 * w) * math.sin(a)), -.04 - .66 * w ** 1.1 + .06)) if ya else (0, 0, -9)
        if v < 21.62:
            P = T((-.12, -.10, 0)); g.location.z = B.z + .025 * math.sin(v * 2.1); o.atur(P.translation, 10, wajah=rupa(v, (18, "bingung"), (20.4, "datar")), kepala=(-15 + 13 * halus(20.6, 20.9, v), 16 * (1 - halus(20.6, 20.9, v)), 0), lirik=(.2 * (v < 20.6), .7 * (v < 20.6)), kanan=P @ V((-.29, -.10, .52)), kiri=campur_titik(P @ V((.30, -.12, .55)), P @ V((0.40, -0.12, 1.09)), halus(19.7, 20.0, v)), genggam=(.3 + 1.7 * halus(19.7, 20.0, v), .3), kedip=kedip(v, 19.4, 21.2))
        else:
            n = halus(25.35, 25.75, v); A = loncat(v, 25.0, 25.4, (7.18, -.50, 0), (7.44, -.42, .0), .10); P = T(A) @ R(30, "Z"); tg = campur_titik(P @ V((.27, -.16, .60)), V(A) + V((.38, .04, 1.22)), n); py.matrix_world = T(tg) @ R(20 * n, "Y") @ T((0, 0, .60)) if v > 25.35 else T((0, 0, -9))
            o.atur(A, 30, wajah=rupa(v, (21, "senyum"), (23.6, "datar"), (25.1, "ngeri")), kepala=(-14 - 6 * n, 12, 0), lirik=(.4, .4), kiri=tg, kanan=P @ V((-.29, -.12, .55 + .25 * n)), genggam=.3, kedip=kedip(v, 22.7, 24.4, 26.2))
    pada.periksa = cek(T0, pot, [o], boleh=[("tangan", "payung"), ("lengan", "payung"), ("rambut", "payung")], muncul=["payung", "pin", "bumi", "es_puncak"], abaikan=["payung", "bumi", "pin", "gunung", "es_puncak"], lompat=[(25.0, 25.4)]); return pada, T1 - T0


def jatuh(T0=27.4, T1=32.0):
    """Kampung yang masih hangat, termometer raksasa jatuh dari 30 ke -3, salju menyapu semuanya."""
    h = rumahku(kasur=False, kipas=False, plafon=True); h.buka(1); h.jari(0); ml = next(o for o in bpy.data.objects if o.name.startswith("matahari")) if any(o.name.startswith("matahari") for o in bpy.data.objects) else pagi(); o = hero(); W = [(khas("kebaya2"), V((-1.35, 4.9, .045)), 172), (khas("sekolah"), V((-.55, 5.4, .045)), 180)]
    st = selimuti(0, ("ubin", "nat", "plafon", "termo")); PT = [q for q in bpy.data.objects if q.name.startswith(("salju_", "es_gantung"))]; L0 = {q.name: q.matrix_basis.copy() for q in PT}; HS = HujanSalju(((-6, 2.0, 0), (7, 13, 7)), 2600, angin=(.9, .3)); NP = Napas()
    g = kosong("termo"); g.matrix_world = T((1.02, 6.55, .06)) @ R(180 - 14, "Z"); PU = bahan("termo-putih", "#FBFBF7", .35, Coat_Weight=.5); kotak((0, .05, 1.30), (.62, .10, 2.55), PU, induk=g, tumpul=.05).name = "termo_papan"; tabung((0, -.03, .55), (0, -.03, 2.42), .062, bahan("termo-kaca", "#DCE7EE", .15), g, 28).name = "termo_kaca"; MR = nyala("termo-merah", "#FF3B2E", 1.6); BR = nyala("termo-biru", "#2F8DFF", 1.8); bl = [bola((0, -.06, .42), .150, m, induk=g) for m in (MR, BR)]; [setattr(q, "name", "termo_bola") for q in bl]; kl = [tabung((0, 0, 0), (0, 0, 1), .046, m, g, 24, tumpul=0) for m in (MR, BR)]; [setattr(q, "name", "termo_isi") for q in kl]
    H = bahan("termo-hitam", "#22303F", .6); z0 = lambda c: .80 + (c + 10) * .036
    for c in range(-10, 36, 5): kotak((.13, -.005, z0(c)), (.10 if c % 10 == 0 else .06, .012, .010), H, induk=g, tumpul=0).name = "termo_garis"; (setattr(tulisan(str(c).replace("-", "\u2212"), (.225, -.004, z0(c)), .085, H if c else BR, (90, 0, 0), .002, g, HURUF), "name", "termo_angka") if c % 10 == 0 else None)
    kotak((0, -.012, z0(0)), (.50, .008, .008), BR, induk=g, tumpul=0).name = "termo_nol"; lampu((.2, 10.4, 3.4), (1.2, 6.2, 1.2), 90, 1.8, "#FFF4E6"); ma = Lintasan((27.4, (-.35, 12.6, 1.75)), (29.3, (.30, 11.3, 1.55)), (30.6, (.62, 10.7, 1.45)), (32.0, (.45, 11.9, 1.75))); li_ = Lintasan((27.4, (.10, 5.0, 1.55)), (29.3, (.42, 5.8, 1.42)), (30.6, (.58, 5.9, 1.28)), (32.0, (.36, 5.4, 1.62))); ls = Lintasan((27.4, 27), (29.3, 33), (30.6, 35), (32.0, 28)); k = Kamera(30, 6); P = T((.02, 6.45, .045)) @ R(176, "Z")
    def pada(t):
        v = round(t + T0, 5); c = kunci(v, (27.4, 31), (29.7, 30), (29.85, 31), (30.55, 4), (31.25, -2.2), (31.45, -3.4), (31.65, -3)) + .12 * math.sin(v * 9); q = halus(30.05, 31.35, v); cuaca(ml, q); st(q)
        for a in PT: y = L0[a.name].translation.y; u = halus(30.15, 30.95, v - .012 * abs(y - 9)); a.hide_render = u < .02; a.matrix_basis = T((0, 0, -.24 * (1 - u))) @ L0[a.name]
        for i in (0, 1): ya = (c < 0) == bool(i); bl[i].hide_render = kl[i].hide_render = not ya; kl[i].matrix_basis = T((0, -.075, .50)) @ Matrix.Diagonal((1, 1, z0(c) - .50, 1))
        gt = .02 * math.sin(v * 70) * (30.0 < v < 31.4); g.matrix_world = T((1.02 + gt, 6.55, .06)) @ R(166, "Z"); m = ma(v); k.o.data.lens = ls(v); k.lihat(m, li_(v), V((.5, 6.4, 1.2)), 3 * math.sin((v - 27.4) * .8)); HS.perbarui(v, m, q, 1.9)
        e = halus(30.6, 30.9, v); G = .006 * math.sin(v * 58) * e; o.atur(P.translation, 176, wajah=rupa(v, (27, "bingung"), (30.0, "kaget"), (30.9, "ngeri")), kepala=(-6, kunci(v, (27.6, 0), (28.0, -30), (31.2, -28), (31.5, 0)), 3 * math.sin(v * 24) * e), lirik=(-.4 * (28 < v < 31.3), .3), kiri=campur_titik(P @ V((.30, -.10, .54)), P @ V((.12 + G, -.21, .76)), e), kanan=campur_titik(P @ V((-.30, -.10, .54)), P @ V((-.12 - G, -.22, .70)), e), genggam=.3, miring=6 * e, kedip=kedip(v, 28.4, 29.4))
        for i, (w, p, a) in enumerate(W): M = T(p) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); w.atur(p, a, wajah=rupa(v, (27, "senyum"), (30.4 + .1 * i, "kaget")), kepala=(-8 * e, -14, 0), kiri=campur_titik(M @ V((.29, -.10, .54)), M @ V((.12, -.22, .76)), e), kanan=campur_titik(M @ V((-.29, -.10, .54)), M @ V((-.12, -.22, .70)), e), kedip=kedip(v, 28 + .3 * i))
        NP.perbarui(v, o.MK @ V((0, -.27, -.13)), o.MK.to_3x3() @ V((0, -1, .12)), m, (31.0,))
    pada.periksa = cek(T0, [], [o], **SALJU); pada.periksa["muncul"] += ["termo", "es_gantung"]; pada.periksa["abaikan"] += ["termo", "es_gantung"]; return pada, T1 - T0

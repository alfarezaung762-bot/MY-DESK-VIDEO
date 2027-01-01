"""Detik 83,6 sampai 107,2: sawah hangat lalu membeku, sel tanaman tertusuk kristal es, gagal panen, rumah dingin, bahaya arang."""
from jalan import *
from adegan_c import berjaket
SW = {**SALJU, "abaikan": SALJU["abaikan"] + ["padi", "sawah", "bukit", "caping"], "muncul": SALJU["muncul"] + ["padi", "caping", "sawah"]}


def caping(o):
    """Caping bambu di kepala petani."""
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=56, radius1=.44, radius2=.012, depth=.24); q = dari_bm(f"tk_{o.nama}_caping", bm, bahan("caping", "#D9AE62", .75, "#B98A41", 26, .5, (1, 1, 5)), induk=o.kepala); q.matrix_basis = T((0, .02, .33)) @ R(-4, "X"); m = q.modifiers.new("t", "SOLIDIFY"); m.thickness = .012
    for r, z in ((.43, -.115), (.28, -.03), (.14, .045)): c = cincin((0, 0, z), r, .007, bahan("caping-tua", "#8A6128", .7), o.kepala); c.matrix_basis = q.matrix_basis @ c.matrix_basis; c.name = f"tk_{o.nama}_caping_garis"


def bekukan(awalan, warna="#D6E9F7"):
    """Warna es menyapu dari +Y ke -Y pada semua bahan berawalan ini. Kembalikan pengatur letak sapuan (y dunia)."""
    A = []
    for m in [m for m in bpy.data.materials if m.name.startswith(awalan) and m.node_tree]:
        nt = m.node_tree; b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not b: continue
        N, L = nt.nodes.new, nt.links.new; g, s, a, r, x, z = (N("ShaderNode" + q) for q in ("NewGeometry", "SeparateXYZ", "Math", "MapRange", "Mix", "TexNoise")); L(g.outputs["Position"], s.inputs[0]); z.inputs["Scale"].default_value = 1.6; L(g.outputs["Position"], z.inputs["Vector"]); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = 1.4; L(z.outputs[0], a.inputs[0]); L(s.outputs[1], a.inputs[2]); L(a.outputs[0], r.inputs["Value"]); x.data_type = "RGBA"; x.inputs[7].default_value = (*hx(warna), 1); w = b.inputs["Base Color"]
        if w.links: L(w.links[0].from_socket, x.inputs[6])
        else: x.inputs[6].default_value = w.default_value[:]
        r.inputs["To Max"].default_value = .86; L(r.outputs[0], x.inputs[0]); L(x.outputs[2], w); A.append(r)
    def f(y):
        for r in A: r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = y, y + .7
    f(99); return f


def petak(tahap="stage3", ny=13, nx=9):
    """Hamparan sawah berair dengan pematang, bukit, pohon mangga, dan rumah. Kembalikan (daftar padi, pengatur goyang/rebah)."""
    kotak((0, 14, -.10), (80, 70, .1), bahan("sawah-tanah", "#7C6A3E", .95), tumpul=0).name = "sawah_tanah"; kotak((0, 12, -.02), (60, 50, .02), bahan("sawah-air", "#5E8FA8", .05, "#7FB3C6", 1.2, .03, Coat_Weight=1), tumpul=0).name = "sawah_air"; PM = bahan("sawah-pematang", "#6E8B3A", .95, "#7C6A3E", 5, .6); [setattr(kotak((x, 14, .03), (.55, 60, .16), PM, tumpul=.05), "name", "sawah_pematang") for x in (-3.3, 0, 3.3)]; [setattr(kotak((0, y, .03), (40, .5, .16), PM, tumpul=.05), "name", "sawah_pematang") for y in (9.4, 17.5)]
    rn = random.Random(7); L = []
    for sx in (-1, 1):
        for blok, (y0, n) in enumerate(((.9, ny), (10.0, 9))):
            for i in range(nx if not blok else 7):
                for j in range(n):
                    x, y = sx * (.62 + .30 * i) + rn.uniform(-.05, .05), y0 + j * (.62 if not blok else .8) + rn.uniform(-.06, .06); g = muat("grab3d:rice-crop-growth", tinggi=None, buang=tuple(q for q in ("stage1", "stage2", "stage3", "stage4") if q != tahap)); s = rn.uniform(.52, .66) / g["ukuran"][2]
                    for c in g.children: c.name = "padi_" + c.name
                    L.append((g, V((x, y, -.03)), rn.uniform(0, 360), s, rn.uniform(0, 6), rn.uniform(.6, 1.1)))
    for x, y, r, h, w in ((-14, 44, 13, 7, "#5E8F4C"), (8, 50, 17, 9, "#4F8048"), (26, 44, 12, 6, "#6B9A55")): q = bola((x, y, -1), 1, bahan("bukit" + w, w, 1), (r, r * .6, h), seg=36); q.name = "bukit"
    def f(v, kuat=1.0, rebah=0.0):
        for g, p, a, s, fs, k in L: rb = 74 * max(0, min(1, rebah * 1.6 - .6 * ((p.y * 1.7 + p.x) % 1))) * k; g.matrix_world = T(p) @ R(5 * kuat * math.sin(v * 1.9 + p.x * .9 + p.y * .6) + rb * (.6 if fs > 3 else -.6), "Y") @ R(rb, "X") @ R(a, "Z") @ Matrix.Scale(s, 4)
    return L, f


def sawah(T0=83.6, T1=91.0):
    """Sawah hangat di bawah matahari, lalu titik beku menyapu dari kejauhan."""
    ml = pagi(); cuaca(ml, 0); L, ang = petak(); rumah((-7.5, 21, 0), 4.6, "#F3D9A6", "#3F8F7A", 0, False); rumah((7.8, 22, 0), 4.6, "#BFD8C2", "#7A4E2E", 0, False); pohon_mangga((5.4, 12.5, 0), 4.4, salju_=False); pohon_mangga((-5.8, 14.5, 0), 4.8, 80, 5, salju_=False); st = selimuti(0, ("padi", "rice", "sawah-air")); bk = bekukan(("rice", "sawah-air", "sawah-pematang", "daun-mangga", "bukit")); pt = berjaket("kakek"); caping(pt); o = hero(); HS = HujanSalju(((-6, -2, 0), (6, 14, 7)), 2400, angin=(.8, -.6)); NP = Napas()
    BR = Burung((0, 16, 4.6), (1, .1, 0), 7, (2.4, 1.2, .8), .30, "#FFFFFF", 4); SR = bola((3.4, 40, 17), 2.2, nyala("surya", "#FFD66B", 6)); SR.name = "lampu_surya"; lampu((-1.6, -1.6, 2.8), (0, 2.6, 1), 50, 1.6, "#FFF2DC")
    S = [(83.6, (24, 28), 6.0, (.95, -1.9, .50), (.45, -1.3, .95), (.05, 5.0, 1.10), (.0, 4.6, 1.05), lambda v: V((0, 3.0, .9)), (3, 0)), (87.68, (30, 34), 4.5, (-.95, .35, .72), (-.75, .65, .78), (-1.2, 3.8, .55), (-1.0, 3.6, .55), lambda v: V((-1.1, 2.6, .5)), (-3, 0)), (89.62, (24, 27), 7.0, (.55, -1.7, 1.15), (.20, -1.2, 1.10), (0, 5.0, 1.0), (0, 4.0, 1.0), lambda v: V((0, 3.0, .9)), (0, -3))]; kam, pot, k = syuting(T0, T1, S, isi=1.4)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; q = halus(89.75, 90.85, v); cuaca(ml, q); st(q); bk(kunci(v, (89.70, 64), (89.98, 24), (90.88, -1.5))); ang(v, 1 + 1.2 * halus(89.7, 90.2, v)); HS.perbarui(v, m, q, 2.0); BR.perbarui(v); SR.hide_render = q > .5; SR.scale = [1 - .6 * q] * 3
        P = T((-.10, 3.35, .11)) @ R(6, "Z"); e = halus(90.1, 90.4, v); gg = .006 * math.sin(v * 57) * e; pt.atur(P.translation, 6, wajah=rupa(v, (83, "senyum"), (89.95, "kaget"), (90.6, "ngeri")), kepala=(-2, 14 * math.sin(v * .9) * (1 - e), 2 * math.sin(v * 1.7)), kiri=campur_titik(P @ V((.31, -.10, .56)), P @ V((.12, -.21 + gg, .76)), e), kanan=campur_titik(P @ V((-.34, -.14, .96 + .04 * math.sin(v * 5))), P @ V((-.12, -.22 - gg, .70)), e), genggam=.3, kedip=kedip(v, 85.3, 87.0, 89.85))
        X = T((.55, 4.6, .11)) @ R(-14, "Z"); o.atur((X.translation) if v < 87.679 or v > 89.619 else (30, 0, 0), -14, wajah=rupa(v, (83, "senyum"), (90.0, "kaget"), (90.7, "ngeri")), kepala=(-3, 0, 4 * math.sin(v * 1.4)), kiri=campur_titik(X @ V((.30, -.12, .56)), X @ V((.12, -.21, .76)), e) if v < 87.679 or v > 89.619 else None, kanan=campur_titik(X @ V((-.30, -.12, .56)), X @ V((-.12, -.22, .70)), e) if v < 87.679 or v > 89.619 else None, kedip=kedip(v, 84.6, 86.4))
        NP.perbarui(v, pt.MK @ V((0, -.27, -.13)), V((0, -1, .2)), m, (90.35,))
    pada.periksa = cek(T0, pot, [pt], **SW); pada.periksa["abaikan"] += ["burung", "maket"]; return pada, T1 - T0


def sel(T0=91.0, T1=93.2):
    """Di dalam daun: sel hijau montok, kristal es tumbuh, menusuk dinding sel sampai isinya keluar."""
    pagi("#1F5B3A", "#3F8F55", .55, 1.2, "#EFFFE8"); rn = random.Random(4); DS = bahan("dinding-sel", "#8FD06A", .30, "#6FB850", 6, .15, Coat_Weight=.5, Subsurface_Weight=.4, Subsurface_Scale=.1); IS = bahan("isi-sel", "#CFF09A", .12, Coat_Weight=1, Emission_Color="#A6E05F", Emission_Strength=.25); IT = bahan("inti-sel", "#E8A33A", .35, Coat_Weight=.6); KL = bahan("kloroplas", "#2F9A3E", .4, Coat_Weight=.5); VK = bahan("vakuola", "#9BE0E8", .08, Coat_Weight=1); CL = []; kotak((0, 1.0, 1.0), (14, .1, 14), bahan("daun-latar", "#3F8F45", .8, "#2F7A38", 4, .2), tumpul=0).name = "sel_latar"
    for i in range(-2, 4):
        for j in range(-2, 5):
            x, z = i * .98 + (.49 if j % 2 else 0) - .3, .1 + j * .80; g = kosong("sel"); g.location = (x, 0, z); w = [kotak((s * .455, 0, 0), (.07, .52, .80), DS, induk=g, tumpul=.03) for s in (-1, 1)] + [kotak((0, 0, s * .365), (.96, .52, .07), DS, induk=g, tumpul=.03) for s in (-1, 1)]; q = bola((0, .06, 0), 1, IS, induk=g, seg=40); [setattr(c, 'co', V([math.copysign(abs(e) ** .55, e) * u for e, u in zip(c.co, (.425, .15, .335))])) for c in q.data.vertices]; v_ = bola((.10, -.02, -.02), .20, VK, (1.15, .5, .9), g, 24); n = bola((-.22, -.08, .14), .098, IT, induk=g, seg=20); kp = [bola((rn.uniform(-.34, .34), -.10, rn.choice((-.25, .25)) + rn.uniform(-.03, .03)), .046, KL, (1.4, .7, .9), g, 14) for _ in range(6)]; [setattr(c, "name", "sel_") for c in (*w, q, v_, n, *kp)]; CL.append((g, w, q, v_, n, kp, x, z, rn.uniform(0, 6)))
    ES = bahan("es-kristal", "#DDF3FF", .04, Coat_Weight=1, IOR=1.4, Emission_Color="#7FCBFF", Emission_Strength=.35); PK = []
    for c in range(9):
        p = V(((c % 3 - 1) * .98 + (.49 if c // 3 % 2 else 0) - .3 + .46, -.34, .1 + (c // 3) * .80 + .40)); t0 = 91.18 + .10 * (abs(c - 4)) + rn.uniform(0, .08)
        for i in range(11): a = 2 * PI * i / 11 + rn.uniform(-.2, .2); L = rn.uniform(.26, .56); r = rn.uniform(.022, .042); d = V((math.cos(a), rn.uniform(-.55, .15), math.sin(a))).normalized(); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r, radius2=r * .7, depth=L * .75); bmesh.ops.translate(bm, vec=(0, 0, L * .375), verts=bm.verts); at = [q for q in bm.verts if q.co.z > L * .7]; at.sort(key=lambda q: math.atan2(q.co.y, q.co.x)); u = bm.verts.new((0, 0, L)); [bm.faces.new((at[k_], at[(k_ + 1) % 6], u)) for k_ in range(6)]; o = dari_bm("es_kristal", bm, ES, mulus=False); PK.append((o, T(p) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4(), t0 + rn.uniform(0, .10)))
    SM = SemburSalju([(91.95 + .06 * i, ((i % 3 - 1) * .9 - .1 + rn.uniform(-.2, .2), -.40, .35 + .55 * (i // 3)), (rn.uniform(-.4, .4), -.6, .5), 1.1, 26) for i in range(9)], (.012, .036), .9, 3.2, warna=bahan("cairan-sel", "#B9EB6E", .08, Coat_Weight=1, Emission_Color="#A6E05F", Emission_Strength=.2)); lampu((-1.6, -3.2, 2.8), (0, 0, .9), 110, 1.6, "#FFFBE8"); lampu((2.2, -2.2, .2), (0, 0, .9), 60, 1.0, "#9FE0FF")
    S = [(91.0, (30, 38), 3.2, (.55, -4.1, 1.35), (.18, -3.5, 1.05), (.12, 0, .92), (.12, 0, .90), lambda v: V((.1, -.3, .9)), (-6, 4))]; kam, pot, k = syuting(T0, T1, S, isi=.6, getar=[(91.95, .018, .3)])
    def pada(t):
        v = round(t + T0, 5); kam(v); r = halus(91.85, 92.6, v); by = halus(91.1, 92.0, v)
        for g, w, q, vk, n, kp, x, z, f in CL: d = max(0, 1 - math.hypot(x - .1, z - .9) / 2.0); e = r * min(1, d * 2.2); s = 1 + .025 * math.sin(v * 5 + f) * (1 - r); g.matrix_world = T((x + .012 * math.sin(v * 50 + f) * by * (1 - r), 0, z)) @ R(5 * e * math.sin(f), "Y"); q.scale = (s - .28 * e, 1 - .3 * e, s - .46 * e); vk.scale = [max(.05, 1 - .85 * e)] * 3; n.location = (-.22 + .10 * e, -.08, .14 - .30 * e); [setattr(c, "scale", [1 - .35 * e] * 3) for c in kp]
        for o, M, t0 in PK: u = muncul(v, t0, .42) * (.62 + .38 * r); o.matrix_world = M @ Matrix.Scale(max(.001, u), 4); o.hide_render = u < .01
        bk = halus(91.2, 92.6, v); DS.node_tree.nodes; SM.perbarui(v)
    pada.periksa = cek(T0, pot, [], muncul=["es", "debu", "sel"], abaikan=["es", "debu", "sel", "lampu"]); return pada, T1 - T0


def gagal(T0=93.2, T1=96.8):
    """Padi rebah membeku dan mangga rontok; petani memegang kepalanya."""
    ml = pagi(); L, ang = petak("stage4"); PH = pohon_mangga((1.75, 8.3, 0), 4.3, 30, 2, 0); pohon_mangga((-4.6, 10.5, 0), 4.6, 80, 5); rumah((-7.5, 21, 0), 4.6, *WR[0], 0, False); rumah((7.8, 22, 0), 4.6, *WR[3], 0, False); selimuti(1, ("padi", "rice", "sawah-air", "mangga")); bk = bekukan(("rice", "sawah-air", "sawah-pematang", "daun-mangga", "bukit")); bk(-9); bertutup(tebal=.17); [hamparan(a, b, .4, 24, .08, .05, 3 + i, bagi=.3) for i, (a, b) in enumerate(((-.30, .30), (-3.6, -3.0), (3.0, 3.6)))]; hamparan(-14, 14, 8.0, 10.2, .06, .07, 8, bagi=.3); pt = berjaket("kakek"); caping(pt); o = hero(); HS = HujanSalju(((-6, -2, 0), (6, 14, 7)), 3000, angin=(.5, -.2)); NP = Napas(); m_ = bahan("mangga", "#F0B63A", .42, "#8CB043", 5, Coat_Weight=.35); rn = random.Random(3); MG = []
    for i in range(16): x, y = 1.75 + rn.uniform(-1.25, 1.25), 8.3 + rn.uniform(-1.4, -.5); q = bola((x, y, 2.0), .095, m_, (.86, .8, 1.18), seg=20); q.name = "pohon_buah"; MG.append((q, V((x, y, rn.uniform(1.75, 2.25))), 94.35 + .13 * i + rn.uniform(0, .05), rn.uniform(-90, 90)))
    SS = SemburSalju([(t + math.sqrt(2 * (p.z - .16) / 9.0), (p.x, p.y, .16), (0, -.2, .6), 1.1, 16) for _, p, t, _ in MG], (.008, .028), .6)
    S = [(93.2, (27, 30), 5.0, (-.75, -.55, .72), (-.55, -.10, .82), (.0, 3.4, .72), (.0, 3.2, .74), lambda v: pt.MK.translation, (0, 3)), (94.02, (28, 31), 6.0, (.95, 3.4, 1.15), (1.05, 3.9, 1.20), (1.60, 8.2, 1.45), (1.60, 8.2, 1.25), lambda v: V((1.7, 7.4, 1.2)), (0, 0)), (95.55, (22, 25), 8.0, (.35, .2, 1.05), (.15, -1.6, 2.35), (0, 4.6, .60), (0, 5.4, .80), lambda v: V((0, 3.4, .8)), (0, -2), "halus")]; kam, pot, k = syuting(T0, T1, S, isi=1.5)
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; HS.perbarui(v, m); ang(v, .25, 1.0); SS.perbarui(v)
        for q, p, t0, a in MG: u = max(0, v - t0); j = math.sqrt(2 * (p.z - .16) / 9.0); z = p.z - 4.5 * min(u, j) ** 2; q.matrix_world = T((p.x, p.y, z + .012 * math.sin(v * 40) * (0 < t0 - v < .2))) @ R(a * min(1, u / j), "X")
        A = V((-.05, 3.3, .13)); sh = 7 * math.sin(v * 5.5); pt.atur(A - V((0, 0, .0)), 4, jongkok=.10, miring=12, wajah="sedih", kepala=(12, sh, 0), kiri=T(A) @ V((.37, -.20, 1.00)), kanan=T(A) @ V((-.37, -.20, 1.00)), genggam=.3, kedip=kedip(v, 93.8, 95.9)); X = T((.46, 4.15, .13)) @ R(16, "Z"); o.atur(X.translation, 16, wajah="sedih", kepala=(10, -18, 0), kiri=X @ V((.30, -.12, .56)), kanan=X @ V((-.30, -.36, .80)), kedip=kedip(v, 94.3, 96.1)); NP.perbarui(v, pt.MK @ V((0, -.27, -.13)), V((0, -.8, -.1)), m, (93.4, 95.7))
    pada.periksa = cek(T0, pot, [pt, o], **SW); pada.periksa["boleh"] += [("tangan", "caping"), ("tangan", "tk")]; return pada, T1 - T0


def dingin(T0=96.8, T1=103.55):
    """Hero terbungkus selimut, angin dingin masuk dari lubang angin, dan satu-satunya alat di kamar cuma kipas angin."""
    h = rumahku(); pagi(); o = hero(); h.selimut.hide_render = True; h.jari(1.35); selimuti(1, ("ubin", "seprai", "selimut-kamar", "bantal", "nat", "kipas", "plafon")); SL = bahan_pola("sarung-kotak", "#C8352F", "#F6E3C2", .085, .30, "kotak", "#2B3A67"); A = V((-1.22, .55, .06)); AR = 62; n, r_ = 48, 14; q = Rakit(); q.kisi(np.zeros((n, r_, 3)), (1, 1, 1), 0, True); SR, _ = q.jadi("sarung", [SL]); a = np.linspace(0, 2 * PI, n, endpoint=False)
    if "pola" not in SR.data.attributes: w = SR.data.attributes.new("pola", "FLOAT_VECTOR", "POINT"); w.data.foreach_set("vector", np.array([[(a[i] * .26, j * .055, 0) for j in range(r_)] for i in range(n)], np.float32).ravel())
    HS, NP = HujanSalju(((-3, 2.1, 0), (4, 8, 4)), 900, angin=(.2, -.1)), Napas(); m = nyala("angin-dingin", "#5DB9FF", 1.4); m2 = bahan("asap-angin", "#8FD0FF", .4, Emission_Color="#5DB9FF", Emission_Strength=1.2); AG = []; vt = [q.location.copy() for q in h.ventilasi]
    for i, p in enumerate(vt):
        for d in range(2): tl = tali([(0, 0, 0)] * 14, .016, m2, kecil=None); tl.name = "asap_angin"; AG.append((tl, p, i, d))
    ES = es_gantung((JX - .62, DY - .02, JZ1 + .16), (JX + .62, DY - .02, JZ1 + .16), 14, (.06, .22), 8); K0 = V((1.62, 1.05, 0)); MK_ = h.kipas.matrix_world.copy(); es_gantung(MK_ @ V((-.13, -.10, .875)), MK_ @ V((.13, -.10, .875)), 7, (.08, .24), 5, "kipas_es"); [setattr(bola(MK_ @ V((x, y, z)), r, bahan_salju(), (1.25, 1.2, .55), seg=20), "name", "kipas_salju") for x, y, z, r in ((-.07, -.10, 1.315, .055), (.05, -.10, 1.325, .06), (0, .03, 1.165, .075))]
    lampu((-.2, -1.2, 2.2), A + V((0, 0, .8)), 26, 1.2, "#FFDDB4"); lj = lampu((JX, 2.7, 1.75), (-.6, .4, .8), 46, 1.2, "#A9CCFF"); lampu((.6, -.9, 1.6), K0 + V((0, 0, 1)), 14, .8, "#DCEBFF"); SV = SemburSalju([(100.1 + .05 * i, vt[i % 4] + V((0, -.16, 0)), (0, -1.6, -.25), 1.3, 5) for i in range(50)], (.005, .014), .9, 1.2)
    S = [(96.8, (30, 36), 4.0, (.75, -1.55, 1.05), (.35, -1.10, 1.02), (-1.10, .62, .74), (-1.12, .60, .80), lambda v: o.depan_muka(), (3, 0)), (100.02, (24, 28), 5.0, (-.75, -1.30, 1.10), (-.35, -.75, 1.45), (JX, 1.9, 1.72), (JX, 1.9, 1.98), lambda v: V((JX, 1.9, 2.1)), (-5, 2)), (102.36, (28, 36), 4.0, (.55, -1.35, 1.02), (.80, -1.00, 1.08), (1.50, 1.05, .92), (1.60, 1.05, 1.02), lambda v: K0 + V((0, -.1, 1.05)), (0, 5))]; kam, pot, k = syuting(T0, T1, S, isi=.7)
    def pada(t):
        v = round(t + T0, 5); kam(v); mt = k.o.matrix_world.translation; HS.perbarui(v, mt); SV.perbarui(v); h.bilah.rotation_euler.y = v * 1.2; gg = .010 * math.sin(v * 58); P = T(A) @ R(AR, "Z"); o.atur(A + V((gg * .6, 0, 0)), AR, wajah=rupa(v, (96, "ngeri"), (99.1, "sedih"), (99.6, "ngeri")), jongkok=.0, miring=6, kepala=(6 + 2 * math.sin(v * 26), 14 * math.sin(v * .8), 2.5 * math.sin(v * 24)), kiri=P @ V((.10, -.27, .70)), kanan=P @ V((-.10, -.27, .66)), kaki_kiri=(-.01, -.12, .36), kaki_kanan=(.01, -.12, .36), kedip=kedip(v, 97.6, 99.3), genggam=.3)
        C = np.zeros((n, r_, 3)); zz = np.linspace(.36, .985, r_)
        for j, z in enumerate(zz): f = j / (r_ - 1); rx = np.interp(f, (0, .45, .8, 1), (.40, .335, .285, .165)); ry = np.interp(f, (0, .45, .8, 1), (.43, .34, .29, .165)); w = 1 + .035 * np.sin(7 * a + 1.3 * f) * (1 - f) + .012 * np.sin(v * 40 + 3 * a); C[:, j] = np.stack([rx * np.cos(a) * w, ry * np.sin(a) * w - .06 * (1 - f) - .055 * f, np.full(n, z + .012 * math.sin(3))], -1)
        ca, sa = math.cos(math.radians(AR)), math.sin(math.radians(AR)); X, Y = A.x + gg + C[..., 0] * ca - C[..., 1] * sa, A.y + C[..., 0] * sa + C[..., 1] * ca; dk = np.clip((-.845 - X) / .05, 0, 1) * (Y > -.30); C[..., 2] = np.where(dk > 0, np.maximum(C[..., 2], (.562 - A.z + .020 * (np.arange(r_) / r_)[None]) * dk + C[..., 2] * (1 - dk)), C[..., 2])  # sarung terhampar di atas kasur, tidak terpotong
        SR.data.vertices.foreach_set("co", C.astype(np.float32).ravel()); SR.data.update(); SR.matrix_world = T(A + V((gg, 0, 0))) @ R(AR, "Z")
        for tl, p, i, d in AG:
            u = ((v - 97.0) * .75 + .23 * i + .5 * d) % 1.0; L = []
            for s in range(14): w = max(0, min(1, u * 1.5 - .5 * (1 - s / 13))); L.append(p + V(((.10 + .03 * i) * math.sin(3.2 * w + i + 2 * d) * w - .3 * w * w, -.10 - 2.3 * w, -.70 * w * w + .035 * math.sin(6 * w + v * 2 + i))))
            atur_tali(tl, L); tl.hide_render = not .06 < u < .97; tl.data.bevel_depth = .015 * math.sin(PI * min(1, max(0, u)))
        NP.perbarui(v, o.MK @ V((0, -.27, -.13)), o.MK.to_3x3() @ V((0, -1, .12)), mt, (97.1, 98.3, 99.4))
    pada.periksa = cek(T0, pot, [o], wajah=[(97.0, 99.9, o)], lompat=[(96.8, 103.55)], **{**SALJU, "abaikan": SALJU["abaikan"] + ["sarung", "ranjang", "kasur", "bantal", "selimut", "ventilasi"], "muncul": SALJU["muncul"] + ["sarung"]}); pada.periksa["boleh"] += [("tangan", "sarung"), ("lengan", "sarung"), ("tungkai", "kasur"), ("telapak", "kasur"), ("sandal", "kasur"), ("sol", "kasur"), ("pinggul", "kasur"), ("torso", "kasur")]; return pada, T1 - T0


def arang(T0=103.55, T1=107.2):
    """Peringatan: kotak kaca bertanda kamar tertutup terisi gas ungu dari anglo; hero di luar menyilangkan tangan."""
    studio("#CFE4F3"); o = hero(); C = V((.20, .85, 0)); w, d, t_ = 1.40, 1.05, 1.45; KY = bahan("rangka-kamar", "#7A4B2C", .5, "#643C22", 6, .1); KC = bahan("kaca-kamar", "#CFE4EE", .05, Alpha=.10, Coat_Weight=1); KC.surface_render_method = "BLENDED"
    for x in (-1, 1):
        for y in (-1, 1): kotak(C + V((x * w / 2, y * d / 2, t_ / 2)), (.06, .06, t_), KY).name = "kamar_tiang"
    for z in (.03, t_): [setattr(kotak(C + V((0, y * d / 2, z)), (w, .06, .06), KY), "name", "kamar_balok") for y in (-1, 1)]; [setattr(kotak(C + V((x * w / 2, 0, z)), (.06, d, .06), KY), "name", "kamar_balok") for x in (-1, 1)]
    kotak(C + V((0, -d / 2, t_ / 2)), (w - .06, .01, t_), KC, tumpul=0).name = "asap_kaca"; kotak(C + V((0, d / 2, t_ / 2)), (w, .02, t_), bahan("dinding-kamar", "#F3D9A6", .8), tumpul=0).name = "kamar_dinding"; kotak(C + V((0, 0, .02)), (w, d, .04), bahan("lantai-kamar", "#D9C7A6", .4), tumpul=0).name = "kamar_lantai"; kotak(C + V((0, 0, t_ + .04)), (w + .1, d + .1, .04), KY).name = "kamar_atap"; kotak(C + V((.45, d / 2 - .02, .85)), (.42, .02, .40), bahan("jendela-tutup", "#8FB4C8", .2)).name = "kamar_jendela"; kotak(C + V((-.42, d / 2 - .02, .55)), (.40, .03, 1.02), bahan("pintu-kamar", "#3F8F7A", .5)).name = "kamar_pintu"
    G = C + V((0, -.05, .04)); TL = bahan("anglo", "#B5623A", .8, "#8E4527", 6, .4); tabung(G, G + V((0, 0, .16)), .15, TL, seg=40, r2=.12).name = "anglo"; tabung(G + V((0, 0, .16)), G + V((0, 0, .34)), .13, TL, seg=40, r2=.24).name = "anglo"; cincin(G + V((0, 0, .34)), .235, .018, TL).name = "anglo"; rn = random.Random(2); AR = bahan("arang-hitam", "#1B1A1C", .9, benjol=.6, skala=14); BR = nyala("bara", "#FF5A1E", 5)
    for i in range(22): a, r = rn.uniform(0, 6.28), .17 * math.sqrt(rn.random()); kotak(G + V((r * math.cos(a), r * math.sin(a), .345 + rn.uniform(0, .04))), (.075, .05, .05), AR if i % 3 else BR, rn.uniform(0, 180)).name = "anglo_arang"
    A1, A2 = AsapHalus(G + V((0, 0, .40)), .95, 34, .26, .26, "#8E5BD0", .30, 3), AsapHalus(G + V((.15, .1, .45)), .85, 30, .34, .22, "#B08AE8", .24, 8); lb = bpy.data.lights.new("bara", "POINT"); lb.color, lb.energy = hx("#FF7A3A"), 6; taut(bpy.data.objects.new("lampu_bara", lb)).location = G + V((0, -.05, .55)); KM = kotak(C + V((0, 0, .75)), (w - .10, d - .08, 1.36), bahan("asap-gas", "#7A45C4", .9, Alpha=.0), tumpul=0); KM.name = "asap_gas"; MG = KM.data.materials[0]; MG.surface_render_method = "BLENDED"; bg = next(n for n in MG.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    X = kosong("tanda_silang"); MX = bahan("silang-merah", "#E3221B", .3, Coat_Weight=.6, Emission_Color="#FF2A1E", Emission_Strength=.35); [setattr(q, "name", "tanda_silang_") for q in [kotak((0, 0, 0), (1.12, .07, .15), MX, a, X, .03, "Y") for a in (45, -45)]]; lampu((-1.8, -2.6, 2.6), (0, .4, .9), 60, 1.6, "#FFF2DC")
    S = [(103.55, (23, 26), 7.0, (.45, -3.9, 1.15), (.05, -3.6, 1.10), (-.07, .3, .78), (-.10, .3, .80), lambda v: V((0, 0, .9)), (3, 0))]; kam, pot, k = syuting(T0, T1, S, isi=1.2, getar=[(104.42, .03, .3)])
    def pada(t):
        v = round(t + T0, 5); kam(v); m = k.o.matrix_world.translation; u = v - 104.24; s = 0 if u < 0 else (1 + 1.6 * (1 - min(1, u / .17)) ** 2); X.matrix_world = T(C + V((.10, -d / 2 - .10 - .5 * (1 - min(1, max(0, u) / .17)), .78))) @ Matrix.Scale(max(.001, s), 4); g = halus(104.6, 106.6, v); A1.perbarui(v, m, .5 + .9 * g); A2.perbarui(v, m, .3 + 1.0 * g); bg.inputs["Alpha"].default_value = .34 * g; lb.energy = 6 + 1.5 * math.sin(v * 13)
        P = T((-.56, -.60, 0)) @ R(12, "Z"); gl = 15 * math.sin((v - 104.0) * 8.5) * halus(103.95, 104.15, v) * (1 - halus(105.3, 105.6, v)); c = halus(103.8, 104.1, v); o.atur(P.translation, 12, wajah=rupa(v, (103, "datar"), (103.95, "ngeri"), (105.8, "kaget"), (106.5, "ngeri")), kepala=(0, gl, 0), kiri=campur_titik(P @ V((.30, -.12, .56)), P @ V((-.09, -.36, .82)), c), kanan=campur_titik(P @ V((-.30, -.12, .56)), P @ V((.09, -.40, .80)), c), genggam=.3, kedip=kedip(v, 104.95, 106.3))
    pada.periksa = cek(T0, pot, [o], **{**SALJU, "abaikan": SALJU["abaikan"] + ["kamar", "anglo", "tanda"], "muncul": SALJU["muncul"] + ["tanda"]}); pada.periksa["boleh"] += [("lengan", "lengan"), ("tangan", "lengan"), ("tangan", "tangan")]; return pada, T1 - T0

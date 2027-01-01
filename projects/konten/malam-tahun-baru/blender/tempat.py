"""Tempat dan benda bergerak: halaman, gang, balkon, sepeda, percikan kawat, air mancur cahaya, dan kembang api latar."""
from malam import *
W5 = ("#FFC46B", "#FF7D6B", "#7FD6FF", "#FFD98A", "#9BE38B")


def taruh(a, p, putar=0, nm="benda", **k):
    o = muat(a, putar=putar, **k); o.location = p
    for c in o.children: c.name = nm + "_" + c.name
    return o


def lebar_lampu(o, w): o.data.color = hx(w)


# ------------------------------------------------------------ halaman rumah
def halaman(sepeda=True, panggang=True, gosong=.12, bara=True):
    """Halaman rumah malam hari. Kembalikan namespace: panggangan, jagung, lampu bara, asap."""
    malam(); h = type("H", (), {})()
    kotak((0, 3, -.05), (60, 60, .1), bahan_foto("polyhaven:dirt_floor", 2.6, warna="#8A7358", campur=.35), tumpul=0).name = "tanah"
    kotak((0, .2, .006), (6.4, 5.4, .02), bahan_foto("polyhaven:brick_pavement_02", 1.7, warna="#C9A98A", campur=.45), tumpul=.004).name = "paving"
    rumah((-1.35, 2.9, 0)); kampung_jauh(10.5); tiang_listrik((3.1, 6.2, 0), [(-9, 9, 0), (12, 7, 0)])
    for x, y, w, d, a in ((-8.2, -1.0, "#A9C4B4", "#8A4B3A", 78), (8.0, .5, "#E2B7A0", "#3E6F8F", -82)): rumah((x, y, 0), 4.4, w, d, a, False)
    PG = bahan_foto("polyhaven:painted_plaster_wall", 2.0, warna="#7FB7A6", campur=.65)
    kotak((2.55, 1.4, .46), (.16, 5.2, .92), PG).name = "pagar"; kotak((2.55, 1.4, .95), (.26, 5.3, .07), bahan("lis-pagar", "#EFE5CF", .7)).name = "pagar_atas"
    if sepeda: h.sepeda = Sepeda(); h.sepeda.parkir((-1.62, .95, .016), 68)
    taruh("polyhaven:plastic_monobloc_chair_01", (1.75, 1.15, .016), -28, "kursi", tinggi=.86); taruh("polyhaven:wooden_stool_01", (1.18, .72, .016), 10, "bangku", tinggi=.42)
    taruh("polyhaven:potted_plant_01", (.95, 2.35, .12), 40, "pot", tinggi=.95); taruh("polyhaven:potted_plant_01", (-3.2, 1.4, .016), 0, "pot", tinggi=1.05); taruh("polyhaven:planter_pot_clay", (1.45, 2.5, .016), 0, "pot", tinggi=.34)
    h.ember = taruh("polyhaven:wooden_bucket_02", (2.1, .35, .016), 0, "ember", tinggi=.34)
    taruh("polyhaven:tree_small_02", (4.1, 4.6, 0), 30, "pohon", tinggi=4.6); taruh("polyhaven:Lantern_01", (1.18, .72, .436), 20, "lentera", tinggi=.30); bola((1.18, .72, .53), .030, nyala("api-lentera", "#FFC061", 14), (1, 1, 1.5)).name = "lampu_api"; titik_lampu((1.18, .72, .60), 6, "#FFB04A", .04)
    lampu_gantung((-3.6, 1.7, 2.62), (2.34, -.95, 2.75), 14, .40, 7, W5); lampu_gantung((-3.6, 1.7, 2.62), (2.7, 3.6, 2.9), 12, .35, 5, W5); tabung((2.34, -.95, 0), (2.34, -.95, 2.8), .028, bahan("tiang-bambu", "#B89552", .6), seg=12).name = "tiang_bambu"
    if panggang:
        h.g, h.bara, h.li, h.J = panggangan((.78, -.62, .016), -14, 3, gosong); h.asap = AsapHalus((.78, -.60, .72))
        for o in [h.g, *h.g.children_recursive]: o.name = "panggangan_" + o.name
    if panggang and not bara:                                                                               # api sudah disiram: arang hitam, celah gelap
        h.li.data.energy = 0; AR = bahan('arang', '#17130F', .95, benjol=.6, skala=30)
        for q in [q for q in bpy.data.objects if q.type == 'MESH' and q.material_slots and q.material_slots[0].material and q.material_slots[0].material.name.startswith(('bara', 'celah-bara'))]: q.data = q.data.copy(); q.data.materials[0] = AR
    h.kunci = lampu((-1.7, -3.2, 2.2), (-.2, -.4, 1.05), 44, 1.4, "#FFE6C8"); lampu((1.2, 1.2, 2.5), (-.3, -.4, 1.2), 60, .6, "#7FA6FF")
    h.kedip = lambda v: setattr(h.li.data, "energy", (5 + 1.0 * math.sin(v * 9.1) + .8 * math.sin(v * 15.7 + 1)) * (1 if bara else 0)) if panggang else None
    return h


class Latar:
    """Kembang api kecil di kejauhan yang muncul bergiliran selama adegan. Hanya beberapa buah yang dibuat ulang tiap kali."""
    PILIH = ((("#FF5A46", "#FFC46B"), "inti"), (("#5BD6FF",), "bola"), (("#7BE07B",), "bola"), (("#FFC64A",), "jurai"), (("#FF7FD0", "#FFE0F4"), "inti"))

    def __init__(s, T0, T1, kotak_=((-9, 25, 9), (9, 33, 16)), jarak=.95, jari=(2.2, 3.6), benih=1, mulai_=-.8, lewati=()):
        rn = random.Random(benih); s.b, v, i, ganti = [], T0 + mulai_, 0, 0
        while v < T1:
            if not any(a <= v <= b for a, b in lewati):
                w, j = s.PILIH[(i + benih) % 5]; p = [rn.uniform(a, b) for a, b in zip(*kotak_)]; p[0] = kotak_[0][0] + (kotak_[1][0] - kotak_[0][0]) * ((i * .382 + .17 * benih) % 1)
                s.b.append(Mekar(p, v, w, rn.uniform(*jari), 110, 2.5, j, i + benih * 10, .045, 7)); bpy.data.objects.remove(s.b[-1].li); s.b[-1].li = None; i += 1
            v += jarak * rn.uniform(.7, 1.3)

    def perbarui(s, v, mata):
        for b in s.b: b.perbarui(v, mata)


# ------------------------------------------------------------ percikan
class Semburan:
    """Percik cahaya berumur pendek yang lahir terus-menerus. jenis: kawat (memancar ke segala arah) atau pancur (menyembur ke atas)."""
    K = 6

    def __init__(s, n=90, umur=.16, jenis="kawat", warna=("#FFE08A", "#FFB43C", "#FFFFFF"), kuat=1.0, tebal=.0026, terang=10, benih=2):
        s.K = 12 if jenis == "pancur" else 6; g = np.random.default_rng(benih); s.n, s.u, s.j, s.k, s.tb, s.tr = n, umur, jenis, kuat, tebal, terang; s.f = g.uniform(0, 1, n); d = g.normal(size=(40, n, 3))
        if jenis == "pancur": a = g.uniform(0, 2 * PI, (40, n)); r = np.abs(g.normal(0, .155, (40, n))); d = np.stack([r * np.cos(a), r * np.sin(a), g.uniform(.82, 1.06, (40, n))], -1); s.d = d
        else: s.d = _norm(d) * g.uniform(.35, 1.0, (40, n, 1))
        W = np.array([hx(w) for w in warna]); s.w = W[np.arange(n) % len(W)]; K = s.K; me = bpy.data.meshes.new("percik"); me.from_pydata(np.zeros((n * K * 2, 3)).tolist(), [], [(q * K * 2 + 2 * j, q * K * 2 + 2 * j + 1, q * K * 2 + 2 * j + 3, q * K * 2 + 2 * j + 2) for q in range(n) for j in range(K - 1)])
        me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); s.o = taut(bpy.data.objects.new("kembang_api_percik", me)); s.o.visible_shadow = False

    def perbarui(s, v, pusat, mata, hidup=1.0):
        s.o.hide_render = hidup <= .01
        if s.o.hide_render: return
        q = v / s.u + s.f; c, a = np.floor(q).astype(int) % 40, (q % 1.0) * s.u; d = s.d[c, np.arange(s.n)]; K = s.K; u = np.linspace(0, 1, K); dt = np.minimum(a, s.u * .42)[:, None] * u[None]; w = np.maximum(a[:, None] - dt, 0)[..., None]
        if s.j == "kawat": P = np.array(pusat) + d[:, None] * s.k * (1 - np.exp(-w * 16)) - np.array([0, 0, 1.2]) * w ** 2
        else: P = np.array(pusat) + d[:, None] * s.k * w - np.array([0, 0, 4.9]) * w ** 2
        g = np.gradient(P, axis=1); m = np.array(mata) - P; x = np.cross(g, m); x /= np.linalg.norm(x, axis=2, keepdims=True) + 1e-6; padam = 1 - (a / s.u) ** 3; l = (s.tb * (1 - .8 * u))[None] * (padam * hidup ** .5)[:, None]
        s.o.data.vertices.foreach_set("co", np.stack([P - x * l[..., None], P + x * l[..., None]], 2).astype(np.float32).ravel())
        C = np.concatenate([np.broadcast_to(s.w[:, None] * s.tr, (s.n, K, 3)), ((1 - u)[None] ** 1.1 * padam[:, None] * min(1, hidup * 1.5))[..., None]], -1); s.o.data.color_attributes["warna"].data.foreach_set("color", np.repeat(C[:, :, None], 2, 2).astype(np.float32).ravel()); s.o.data.update()


def _norm(a): return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)


def riak_cahaya(v, benih=0): return .80 + .13 * math.sin(v * 31 + benih) + .09 * math.sin(v * 53 + 2 * benih) + .06 * math.sin(v * 17)


class Kawat:
    """Kembang api kawat yang sudah menyala di tangan: ujungnya merayap turun, lalu padam dan menyisakan kawat hangus."""

    def __init__(s, panjang=.30):
        s.g = kosong("kawat"); s.L = panjang; s.kawat = tabung((0, 0, -.05), (0, 0, panjang), .0032, bahan("kawat", "#8D8F95", .4, Metallic=.8), s.g, 8); s.isi = tabung((0, 0, .06), (0, 0, panjang), .0062, bahan("salut-kawat", "#6F6A66", .9), s.g, 10); s.hangus = tabung((0, 0, .06), (0, 0, panjang), .0050, bahan("hangus", "#16130F", 1), s.g, 10)
        s.api, s.pj = bola((0, 0, 0), .011, nyala("ujung-kawat", "#FFF1C4", 30), induk=s.g, seg=12), Semburan(120, kuat=.23, tebal=.0021); s.api.name = "lampu_ujung"; s.li = titik_lampu((0, 0, 0), 0, "#FFC46A", .03); s.asap = AsapHalus((0, 0, 0), .45, 10, .05, .10, laju=.5)
        for o in (s.kawat, s.isi, s.hangus): o.name = "kawat_" + o.name

    def perbarui(s, v, M, mata, mulai_, padam):
        """M: tangan ke dunia, kawat menunjuk +Z. Nyala dari mulai_ sampai padam."""
        s.g.matrix_world = M; u = max(0, min(1, (v - mulai_) / (padam - mulai_))); h = halus(mulai_ - .05, mulai_ + .12, v) * (1 - halus(padam - .22, padam, v)); z = s.L - (s.L - .10) * u; s.api.location = (0, 0, z); s.api.scale = (max(.001, h),) * 3
        s.isi.scale = (1, 1, max(.001, (z - .06) / (s.L - .06))); s.hangus.scale = (.8, .8, 1) if v > mulai_ else (.001,) * 3; p = M @ V((0, 0, z)); s.pj.perbarui(v, p, mata, h); s.li.location, s.li.data.energy = p, 13 * h * riak_cahaya(v); s.asap.p = p; s.asap.perbarui(v, mata, max(.25 * h, halus(padam - .1, padam + .2, v) * (1 - halus(padam + 1.6, padam + 3.0, v))))
        return p, h


class Pancur:
    """Air mancur cahaya setinggi pinggang di tanah, dengan lampu yang berkedip mengikuti semburannya."""

    def __init__(s, p, tinggi=.80):
        s.p = V(p); s.a = Semburan(330, .86, "pancur", ("#FFE9A6", "#FFC54A", "#FF9A3A", "#FFFFFF"), math.sqrt(2 * 9.8 * tinggi) / 1.02, .0062, 11, 5); s.b = Semburan(70, .20, "kawat", kuat=.22, tebal=.004, benih=8)
        tabung(s.p, s.p + V((0, 0, .10)), .055, bahan("tabung-kertas", "#D2322F", .7), seg=24, r2=.040).name = "tabung"; s.li = titik_lampu(s.p + V((0, 0, .45)), 0, "#FFC062", .12); s.asap = AsapHalus(s.p + V((0, 0, .5)), 2.0, 22, .32, .07, "#FFE1B0", .35)

    def perbarui(s, v, mata, h=1.0):
        s.a.perbarui(v, s.p + V((0, 0, .10)), mata, h); s.b.perbarui(v, s.p + V((0, 0, .13)), mata, h); s.li.data.energy = 60 * h * riak_cahaya(v, 1); s.li.location = s.p + V((.03 * math.sin(v * 13), .03 * math.sin(v * 11), .45)); s.asap.perbarui(v, mata, .6 * h)


# ------------------------------------------------------------ sepeda
class Sepeda:
    """Sepeda yang benar-benar dikayuh: roda, pedal, setang, dan kaki pengendara mengikuti jarak yang ditempuh. Menghadap -Y seperti tokoh."""
    U = .72; SADEL, PEGANG, ENGKOL, JARI, RODA = V((0, .216, .680)), V((.172, -.050, .700)), V((0, .0685, .183)), .098, .2286

    def __init__(s):
        s.g = muat("grab3d:bicycle", tinggi=s.U); bpy.context.view_layer.update(); s.b = {}
        for c in s.g.children_recursive:
            if c.type == "MESH": s.b[c.name.split("bicycle_")[1].split(".")[0]] = (c, s.g.matrix_world.inverted() @ c.matrix_world)
        for n, (c, _) in s.b.items(): c.parent = None; c.name = "sepeda_" + n

    def _pasang(s, M, putar=0.0, engkol=0.0, setang=0.0, standar=False):
        for n, (c, r) in s.b.items():
            q = Matrix()
            if n.startswith("wheel"): p = V((0, -.5085 if "front" in n else .508, .3175)) * s.U; q = T(p) @ R(putar, "X") @ T(-p)
            if n == "crank": q = T(s.ENGKOL) @ R(engkol, "X") @ T(-s.ENGKOL)
            if n in ("steering", "wheel_front"): p = V((0, -.30, .5)) * s.U; q = T(p) @ R(setang, "Z") @ T(-p) @ q
            if n == "kickstand": c.hide_render = not standar
            c.matrix_world = M @ q @ s.g.matrix_world @ r

    def parkir(s, p, arah): s.g.matrix_world = Matrix.Scale(1, 4); s._skala(); s._pasang(T(p) @ R(arah, "Z") @ R(5, "Y"), standar=True)

    def _skala(s):
        if not hasattr(s, "_u"): s._u = True

    def naiki(s, o, p, arah, jarak, miring=0.0, setang=0.0, ayun=0.0, kiri=None, kanan=None, naik=0.0, **k):
        """p: titik tanah di bawah sepeda; jarak: meter yang sudah ditempuh (menentukan putaran roda dan kaki)."""
        M = T(V(p)) @ R(arah, "Z") @ R(miring, "Y"); e = -math.degrees(jarak / s.RODA) ; en = e / 2.4; s._pasang(M, e, en, setang)
        o.KAKI = .318; lk = V((0, s.SADEL.y - .015, s.SADEL.z - .468 + naik)); A = M @ T(lk); o.siku_naik = True
        def pedal(x): a = math.radians(en) + (0 if x > 0 else PI); return s.ENGKOL + V((.112 * x, s.JARI * math.cos(a), s.JARI * math.sin(a) + .012))
        gs = [tuple(pedal(x) - lk - V((.105 * x, 0, 0))) for x in (1, -1)]; pg = lambda x: M @ (R(setang, "Z") @ V((s.PEGANG.x * x, s.PEGANG.y, s.PEGANG.z + .022)))
        o.atur(A.translation, arah, miring=k.pop("condong", 9), samping=miring * .8 + ayun, kiri=kiri or pg(1), kanan=kanan or pg(-1), kaki_kiri=gs[0], kaki_kanan=gs[1], siku=(.9, .35, -.45), genggam=k.pop("genggam", .95), **k)
        return M


# ------------------------------------------------------------ hiasan gang
def umbul(a, b, n=14, turun=.35):
    """Bendera segitiga warna-warni yang melambai. Kembalikan fungsi perbarui(v)."""
    a, b = V(a), V(b); f = lambda u: a.lerp(b, u) - V((0, 0, turun * 4 * u * (1 - u))); tali([f(i / 24) for i in range(25)], .006, bahan("kabel", "#17181C", .7)).name = "tali_umbul"; O = []; d = (b - a).normalized()
    for i in range(n):
        w = ("#E5453C", "#FFFFFF", "#FFC83D", "#38A3E0", "#5FBF6A")[i % 5]; bm = bmesh.new(); v = [bm.verts.new(q) for q in ((-.10, 0, 0), (.10, 0, 0), (0, 0, -.24))]; bm.faces.new(v); o = dari_bm("umbul", bm, bahan("umbul" + w, w, .8, Subsurface_Weight=.2), mulus=False); O.append((o, T(f((i + .5) / n)) @ R(math.degrees(math.atan2(d.y, d.x)), "Z"), i))
    def p(v):
        for o, M, i in O: o.matrix_world = M @ R(16 * math.sin(v * 2.1 + i * .9) + 7 * math.sin(v * 4.7 + i), "X")
    return p


def pantul(o):
    """Kilau kembang api yang terpantul di pupil: titik warna kecil yang mekar bergiliran."""
    if o.GAYA_WAJAH == "stikman": return lambda v, kuat: None                                              # mata sederhana, tanpa kilau
    B = []
    for i in range(2):
        for j, w in enumerate(("#FF6A55", "#FFD36B", "#6FD8FF")): q = bola((0, 0, 0), .0052, nyala("pantul" + w, w, 5), induk=o.kepala, seg=10); q.name = f"tk_{o.nama}_pantul"; B.append((q, i, j))
    def f(v, kuat):
        for q, i, j in B:
            x = o.pupil[i].j.o.data.vertices; c = V((0, 0, 0))
            for w in x: c += w.co
            c /= max(1, len(x)); u = (v * .9 + j / 3) % 1; zz = [w.co.z for w in x]; s = 0 if o.pupil[i].j.o.hide_render else kuat * math.sin(PI * u) * .9 * min(1, (max(zz) - min(zz)) / .034); q.hide_render = s < .02; q.location = c + V((-.010 + .009 * j, -.004, -.010 + .005 * j)); q.scale = (max(.001, s), .35 * max(.001, s), max(.001, s))
    return f

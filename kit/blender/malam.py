"""Benda dan efek malam hari: lampu gantung, panggangan jagung, rumah dan kampung jauh, tiang listrik, kucing berpita, asap, dan kembang api.

Langit malamnya ada di cahaya.py: malam().

Kembang api di sini hanya tontonan di langit: garis cahaya yang mekar lalu jatuh, bukan benda yang dirakit."""
from bersama import *
from tokoh_bulat import Jala, _bulat, garis_tepi
from kucing_bulu import KucingBulu
from pemeran import pita


def lampu_gantung(a, b, n=9, turun=.35, energi=5, warna=("#FFC46B",), jarak_lampu=3):
    """Kabel melengkung dengan bohlam. Tiap jarak_lampu bohlam ada satu sumber cahaya sungguhan."""
    a, b = V(a), V(b); f = lambda u: a.lerp(b, u) - V((0, 0, turun * 4 * u * (1 - u)))
    tali([f(i / 30) for i in range(31)], .008, bahan("kabel", "#17181C", .7)).name = "tali_kabel"
    for i in range(n):
        p = f((i + .5) / n); w = warna[i % len(warna)]
        tabung(p, p - V((0, 0, .06)), .018, bahan("fiting", "#20222A", .5), seg=12); bola(p - V((0, 0, .105)), .048, nyala("bohlam" + w, w, 9), (1, 1, 1.15), seg=18).name = "lampu_bohlam"
        if i % jarak_lampu == jarak_lampu // 2: titik_lampu(p - V((0, 0, .18)), energi, w)


# ------------------------------------------------------------ benda
def jagung(M, gosong=.12, benih=1, kulit=True):
    """Tongkol jagung: butir satu per satu, sebagian kecoklatan, dengan kulit hijau yang disibak jadi pegangan."""
    g = np.random.default_rng(benih); r = Rakit(); L, baris = .24, 15
    jari = lambda u: .031 * (1 - .10 * u) * math.sqrt(max(.02, 1 - max(0, (u - .72) / .30) ** 2))
    kuning, tua, hitam = np.array(hx("#FFC933")), np.array(hx("#C9741C")), np.array(hx("#241008"))
    for j in range(27):
        u = j / 26; R0 = jari(u)
        for i in range(baris):
            a = 2 * PI * (i + .5 * (j % 2) * .25) / baris; x = g.random(); atas = .5 + .5 * math.cos(a - 1.2) if gosong < 1 else 1.0
            c = hitam if x < gosong * atas * 1.6 else tua if x < gosong * 3.2 * atas + .05 else kuning * g.uniform(.88, 1.06)
            r.bulat((R0 * math.cos(a), R0 * math.sin(a), u * L), .0075, c, 0, (1.05, 1.05, .78), 6)
    r.pipa([(0, 0, -.02), (0, 0, L * .97)], .024, hx("#E8B84A"), 0, 10)
    if kulit:
        for i in range(7):
            a = 2 * PI * i / 7 + g.uniform(-.2, .2); s = np.linspace(0, 1, 9); w = .020 * np.sin(PI * np.clip(s * .9 + .1, 0, 1)) ** .7
            d, q = np.array([math.cos(a), math.sin(a), 0]), np.array([-math.sin(a), math.cos(a), 0]); P = np.outer(.020 + .030 * s ** 1.5, d) + np.outer(-.005 - .125 * s, (0, 0, 1.0))
            r.kisi(np.stack([P - w[:, None] * q, P + .006 * d, P + w[:, None] * q], 1), np.array(hx("#8FB24A")) * g.uniform(.8, 1.1), 1)
        r.pipa([(0, 0, -.02), (0, 0, -.15)], .010, hx("#A9B86A"), 1, 8)
    o, _ = r.jadi("jagung", [bahan("butir-jagung", "#FFC933", .28, titik=True, Coat_Weight=.35, Subsurface_Weight=.12), bahan("kulit-jagung", "#8FB24A", .7, titik=True)]); o.matrix_world = M
    return o


def panggangan(p, arah=0, n=3, gosong=.12):
    """Panggangan arang rendah khas halaman rumah. Kembalikan (empty, daftar bara, lampu bara, daftar jagung)."""
    g = kosong("panggangan"); g.matrix_world = T(p) @ R(arah, "Z"); B = bahan("besi-panggang", "#2A2B30", .45, "#4A3B34", 14, .15, Metallic=.6)
    for x, y, u in ((0, -.17, (.74, .02, .17)), (0, .17, (.74, .02, .17)), (-.36, 0, (.02, .34, .17)), (.36, 0, (.02, .34, .17)), (0, 0, (.72, .33, .02))): kotak((x, y, .58 if u[2] > .1 else .50), u, B, induk=g, tumpul=.004)
    for x in (-.33, .33):
        for y in (-.14, .14): tabung((x, y, .50), (x * 1.12, y * 1.25, 0), .013, B, g, 10)
    for i in range(17): tabung((-.33 + i * .0412, -.175, .668), (-.33 + i * .0412, .175, .668), .0035, bahan("jeruji", "#8A8D94", .3, Metallic=.9), g, 8)
    rn = random.Random(5); bara = []
    for i in range(46):
        k = rn.random(); m = nyala(f"bara{i % 6}", ("#FF5A1C", "#FF7A2A", "#FF3D12", "#FFA24A", "#D9330C", "#FF6A1E")[i % 6], (2.0, 2.8, 1.7, 3.4, 1.4, 2.4)[i % 6]) if k < .62 else bahan("arang", "#17130F", .95, benjol=.6, skala=30)
        bara.append(bola((rn.uniform(-.31, .31), rn.uniform(-.13, .13), .535 + rn.uniform(0, .035)), rn.uniform(.022, .040), m, (1, rn.uniform(.7, 1), .75), g, 9))
    li = titik_lampu(T(p) @ V((0, 0, .63)), 6, "#FF9448", .10)
    for x in (-.22, -.11, 0, .11, .22): kotak((x, -.182, .565), (.055, .006, .035), nyala("celah-bara", "#FF5A1C", 1.9), induk=g, tumpul=0)     # celah angin memperlihatkan bara
    J = [jagung(g.matrix_world @ T((-.20 + i * .19, .10 - .02 * (i % 2), .705)) @ R(28, "Z") @ R(90, "X") @ R(37 * i, "Z"), gosong, i + 1) for i in range(n)]
    return g, bara, li, J


def rumah(p, lebar=4.6, dinding="#F3D9A6", pintu="#3F8F7A", arah=0, lampu_=True, dalam=3.0):
    """Rumah kampung: dinding plester, atap genteng tanah liat, teras ubin, jendela menyala."""
    g = kosong("rumah"); g.matrix_world = T(p) @ R(arah, "Z"); K = lambda q, u, m, **k: kotak(q, u, m, induk=g, **k)
    M = bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna=dinding, campur=.7); G = bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna="#B5532F", campur=.35, normal=1.4); PT, KY = bahan("lis-putih", "#F6EFDF", .6), bahan("kusen", "#6B4229", .55, "#58351F", 6, .1, (1, 1, 8))
    b = lebar / 2; K((0, dalam / 2, 1.45), (lebar, dalam, 2.9), M); K((0, -.02, .22), (lebar + .02, .06, .44), bahan("plint", "#8C5A44", .8))
    for s in (-1, 1): o = K((0, dalam / 2 + s * (dalam / 4 + .30), 3.42), (lebar + .9, dalam / 2 + 1.15, .10), G); o.matrix_basis = T((0, dalam / 2 + s * (dalam / 4 + .28), 3.42)) @ R(-s * 27, "X")
    K((0, dalam / 2, 3.99), (lebar + .95, .22, .12), bahan("wuwungan", "#8E3E24", .8))
    K((0, -.75, .06), (lebar, 1.5, .12), bahan_foto("polyhaven:concrete_floor_02", 1.6, warna="#C9B79A", campur=.4)); o = K((0, -.72, 2.72), (lebar + .6, 1.75, .07), G); o.matrix_basis = T((0, -.72, 2.70)) @ R(13, "X")
    for s in (-1, 1): tabung((s * (b - .25), -1.32, .12), (s * (b - .25), -1.32, 2.52), .055, PT, g, 20)
    K((-.55, -.03, 1.15), (.92, .08, 2.12), bahan("pintu" + pintu, pintu, .45)); K((-.55, -.02, 1.17), (1.06, .06, 2.24), KY); bola((-.20, -.09, 1.05), .032, bahan("gagang-emas", "#E9B949", .25, Metallic=.8), induk=g)
    J = nyala("jendela-malam", "#FFC777", 2.6)
    K((.95, -.02, 1.42), (1.20, .05, 1.16), KY); K((.95, -.05, 1.42), (1.04, .03, 1.00), J); TR = nyala("tirai-malam", "#FF9E57", 1.5)
    for s in (-1, 1):                                                                                      # tirai lipit supaya jendela tidak tampak seperti kotak polos
        for i in range(6): o = tabung((.95 + s * (.50 - i * .045), -.066, .94), (.95 + s * (.50 - i * .045 * (1 - .15 * i)), -.066, 1.90), .024, TR, g, 10)
    tabung((.95, -.07, 1.62), (.95, -.07, 1.90), .008, bahan("kabel", "#17181C", .7), g, 8)
    for x in (.95,): K((x, -.075, 1.42), (.045, .03, 1.0), KY); K((x, -.075, 1.42), (1.04, .03, .045), KY)
    if lampu_: tabung((.15, -.7, 2.62), (.15, -.7, 2.45), .012, bahan("kabel", "#17181C", .7), g, 8); bola((.15, -.7, 2.38), .075, nyala("lampu-teras", "#FFD08A", 12), induk=g).name = "lampu_teras"; titik_lampu(g.matrix_world @ V((.15, -.7, 2.25)), 34, "#FFBE73", .10)
    return g


def kampung_jauh(y=11, n=15, benih=3, lebar=26):
    """Deret rumah tetangga di kejauhan: siluet atap, jendela menyala, antena, tandon air."""
    rn = random.Random(benih); A = [bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna=w, campur=.55) for w in ("#7A3A28", "#5E3A34", "#6E4630")]
    D = [bahan(f"dinding-jauh{i}", w, .9) for i, w in enumerate(("#B99E7C", "#8FA3A8", "#C2A08F", "#A9AF8C"))]; J = [nyala(f"jendela-jauh{i}", w, k) for i, (w, k) in enumerate((("#FFC36B", 3.5), ("#FFE1A8", 2.6), ("#FF9E4F", 2.4), ("#BFE0FF", 1.8)))]
    for i in range(n):
        x = -lebar / 2 + (i + rn.uniform(.2, .8)) * lebar / n; yy = y + rn.uniform(-1.5, 5); w, h, d = rn.uniform(2.0, 3.0), rn.uniform(2.2, 4.6), 2.4
        kotak((x, yy + d / 2, h / 2), (w, d, h), rn.choice(D), tumpul=0).name = "rumah_jauh"
        for s in (-1, 1): o = kotak((0, 0, 0), (w + .5, d / 2 + .75, .09), A[i % 3], tumpul=0); o.name = "rumah_atap"; o.matrix_basis = T((x, yy + d / 2 + s * (d / 4 + .16), h + .42)) @ R(-s * 30, "X")
        for k in rn.sample((-.28, 0, .28), rn.randint(1, 3)): kotak((x + k * w, yy - .02, h * rn.choice((.45, .45, .72))), (.42, .03, .52), rn.choice(J), tumpul=0).name = "rumah_jendela"
        if rn.random() < .4: tabung((x + .5, yy + 1, h + .7), (x + .5, yy + 1, h + 2.0), .018, bahan("antena", "#23252C", .6), seg=6).name = "rumah_antena"
        if rn.random() < .25: tabung((x - .5, yy + 1.6, h + .6), (x - .5, yy + 1.6, h + 1.5), .42, bahan("tandon", "#E06A2B", .6), seg=20).name = "rumah_tandon"


def tiang_listrik(p, ke=None):
    m = bahan("tiang-beton", "#8B8E92", .85); tabung(p, V(p) + V((0, 0, 6.2)), .10, m, seg=16, r2=.07); kotak(V(p) + V((0, 0, 5.7)), (1.3, .08, .08), m)
    for x in (-.55, 0, .55):
        for q in (ke or []): a, b = V(p) + V((x, 0, 5.78)), V(q) + V((x, 0, 5.78)); tali([a.lerp(b, i / 24) - V((0, 0, 1.6 * (i / 24) * (1 - i / 24))) for i in range(25)], .012, bahan("kabel", "#17181C", .7)).name = "tali_listrik"


# ------------------------------------------------------------ kembang api (hanya cahaya di langit)
def bahan_kilau(nama="kilau"):
    """Pancaran warna per titik; alfa titik menjadi tembus pandang."""
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama); nt = m.node_tree or (setattr(m, "use_nodes", True) or m.node_tree); nt.nodes.clear(); N = nt.nodes.new
    o, e, tr, mx, at = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader"), N("ShaderNodeAttribute")
    at.attribute_name = "warna"; L = nt.links.new; L(at.outputs["Color"], e.inputs[0]); L(at.outputs["Alpha"], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"
    return m


class Mekar:
    """Bunga api di langit. warna: satu atau beberapa hex; jenis: bola, cincin, jurai (menjuntai seperti dahan), inti (dua lapis)."""
    K = 14

    def __init__(s, pusat, t0, warna=("#FF4A3D",), jari=6.0, n=150, lama=2.6, jenis="bola", benih=1, tebal=.035, terang=9.0, naik=0.0):
        s.naik = naik  # detik garis cahaya melesat naik sebelum mekar; 0 = langsung mekar
        g = np.random.default_rng(benih); s.p, s.t0, s.R, s.lama, s.tb, s.k, s.jenis = np.array(pusat, float), t0, jari, lama, tebal, terang, jenis
        i = np.arange(n) + .5; ph, th = np.arccos(1 - 2 * i / n), PI * (1 + 5 ** .5) * i; d = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1)
        if jenis == "cincin": a = 2 * PI * i / n; d = np.stack([np.cos(a), .35 * np.sin(a), np.sin(a) * .93], -1)
        d += g.normal(0, .035, d.shape); s.d, s.v = d / np.linalg.norm(d, axis=1, keepdims=True), g.uniform(.90, 1.06, n); s.f = g.uniform(0, 6, n)
        if jenis == "inti": s.v[: n // 3] *= .48
        W = np.array([hx(w) for w in warna]); s.w = W[(np.arange(n) >= n // 3).astype(int) % len(W)] if jenis == "inti" else W[np.arange(n) % len(W)]
        s.n = n; me = bpy.data.meshes.new("mekar"); K = s.K; muka = [(q * K * 2 + 2 * j, q * K * 2 + 2 * j + 1, q * K * 2 + 2 * j + 3, q * K * 2 + 2 * j + 2) for q in range(n) for j in range(K - 1)]
        me.from_pydata(np.zeros((n * K * 2, 3)).tolist(), [], muka); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); s.o = taut(bpy.data.objects.new("kembang_api", me)); s.o.visible_shadow = False
        a = bpy.data.lights.new("lampu", "POINT"); a.color, a.shadow_soft_size, a.energy = tuple(W[-1]), 2.5, 0; s.li = taut(bpy.data.objects.new("lampu", a)); s.li.location = pusat

    def tempat(s, a):
        a = np.maximum(a, 0); lb = 1 - np.exp(-(1.7 if s.jenis == "jurai" else 2.6) * a); g = (.115 if s.jenis == "jurai" else .055) * s.R * a ** 1.9
        return s.p + s.d * (s.v * s.R)[:, None] * lb[:, None] - np.stack([0 * g, 0 * g, g], -1)

    def perbarui(s, v, mata, daya=0):
        a = v - s.t0; s.o.hide_render = not -s.naik < a < s.lama
        if s.naik and -s.naik < a <= 0:                                                                    # satu garis yang melesat dari bawah, melambat mendekati puncak
            K = s.K; u = np.linspace(0, 1, K); w = np.clip((a + s.naik) / s.naik - u * .20, 0, 1); tg = 1 - (1 - w) ** 2.0; H = s.R * 1.9; P = s.p + np.stack([.05 * s.R * np.sin(w * 9 + s.f[0]) * (1 - w), 0 * w, H * (tg - 1)], -1)
            g = np.gradient(P, axis=0) + 1e-6; q = np.cross(g, np.array(mata) - P); q /= np.linalg.norm(q, axis=1, keepdims=True) + 1e-6; l = s.tb * 1.9 * (1 - u) ** .8; X = np.tile(np.array(s.p), (s.n * K * 2, 1)); X[:K * 2] = np.stack([P - q * l[:, None], P + q * l[:, None]], 1).reshape(-1, 3)
            C = np.zeros((s.n * K * 2, 4)); ht = np.array(hx("#FFE3A8")); C[:K * 2] = np.repeat(np.concatenate([np.outer(np.exp(-u * 1.2), ht * s.k * .9), ((1 - u) ** 1.2 * min(1, (a + s.naik) * 9))[:, None]], 1), 2, 0); s.o.data.vertices.foreach_set("co", X.astype(np.float32).ravel()); s.o.data.color_attributes["warna"].data.foreach_set("color", C.astype(np.float32).ravel()); s.o.data.update()
            if s.li: s.li.data.energy = 0
            return
        if s.li: s.li.data.energy = daya * (min(1, a / .06) * math.exp(-1.5 * a) if a > 0 else 0)
        if s.o.hide_render: return
        K, dt = s.K, (.075 if s.jenis == "jurai" else .040) * min(1, .35 + a); P = np.stack([s.tempat(np.full(s.n, a - j * dt)) for j in range(K)], 1); g = np.gradient(P, axis=1); m = np.array(mata) - P; q = np.cross(g, m); q /= np.linalg.norm(q, axis=2, keepdims=True) + 1e-6
        u = np.linspace(0, 1, K); padam = max(0, 1 - a / s.lama) ** .8; kelip = np.where(a > s.lama * .55, .45 + .55 * np.sin(v * 38 + s.f * 9) ** 2, 1.0)
        l = s.tb * (1 - u) ** .7 * (.55 + .45 * padam); X = np.stack([P - q * l[None, :, None], P + q * l[None, :, None]], 2).reshape(-1, 3); s.o.data.vertices.foreach_set("co", X.astype(np.float32).ravel())
        putih = np.exp(-u * 9) * math.exp(-a * 1.6) + .30 * np.exp(-u * 14); c = (s.w[:, None, :] * (1 - putih[None, :, None]) + putih[None, :, None]) * s.k * (.35 + .65 * padam) * kelip[:, None, None]
        al = np.broadcast_to(((1 - u) ** 1.3 * min(1, padam * 1.6))[None], (s.n, K)); C = np.repeat(np.concatenate([c, al[..., None]], -1)[:, :, None], 2, 2).reshape(-1, 4)
        s.o.data.color_attributes["warna"].data.foreach_set("color", C.astype(np.float32).ravel()); s.o.data.update()


class AsapLangit:
    """Asap tipis bekas kembang api: cakram lembut yang menangkap warna ledakan."""

    def __init__(s, tempat, warna="#6E7FA8", jari=3.0, alfa=.10, benih=2):
        g = np.random.default_rng(benih); s.q = []; n = 40
        for p in tempat:
            r = jari * g.uniform(.6, 1.3); a = np.linspace(0, 2 * PI, n, endpoint=False); X, C = [(0, 0, 0)], [(*hx(warna), alfa)]
            for k in (.35, .7, 1.0):
                w = 1 + .16 * np.sin(3 * a + g.uniform(0, 6)) + .10 * np.sin(7 * a + g.uniform(0, 6)); X += [(k * r * c * z, k * r * .75 * d * z, 0) for c, d, z in zip(np.cos(a), np.sin(a), w)]; C += [(*hx(warna), alfa * (1 - k) ** 1.2)] * n
            muka = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(2) for i in range(n)]
            me = bpy.data.meshes.new("asap"); me.from_pydata([tuple(map(float, x)) for x in X], [], muka); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.array(C, np.float32).ravel()); o = taut(bpy.data.objects.new("asap_langit", me)); o.visible_shadow = False; s.q.append((o, V(p)))

    def perbarui(s, v, mata):
        for i, (o, p) in enumerate(s.q): x = p + V((.10 * v + .2 * math.sin(v * .3 + i), 0, .04 * v)); o.matrix_world = T(x) @ (V(mata) - x).to_track_quat("Z", "Y").to_matrix().to_4x4()


class AsapHalus:
    """Asap tipis yang mengembang sambil naik: banyak cakram lembut menghadap kamera, tanpa tepi yang terlihat."""

    def __init__(s, pusat, tinggi=1.5, n=26, jari=.19, alfa=.10, warna="#C4CEEA", laju=.22, benih=4):
        g = np.random.default_rng(benih); s.p, s.h, s.r, s.v, s.n = V(pusat), tinggi, jari, laju, n; s.f = g.uniform(0, 1, (n, 4)); s.o = []
        m = 28; a = np.linspace(0, 2 * PI, m, endpoint=False); ring = (0, .2, .4, .6, .8, 1.0); X = [(0, 0, 0)] + [(k * c, k * d, 0) for k in ring[1:] for c, d in zip(np.cos(a), np.sin(a))]
        muka = [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)] + [(1 + j * m + i, 1 + (j + 1) * m + i, 1 + (j + 1) * m + (i + 1) % m, 1 + j * m + (i + 1) % m) for j in range(4) for i in range(m)]
        s.C = np.array([(*hx(warna), alfa * math.exp(-4.2 * k * k) * (1 - k) ** .5) for k in [0] + [k for k in ring[1:] for _ in range(m)]], np.float32)
        for i in range(n): me = bpy.data.meshes.new("asap"); me.from_pydata([tuple(map(float, x)) for x in X], [], muka); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); o = taut(bpy.data.objects.new("asap_halus", me)); o.visible_shadow = False; s.o.append(o)

    def perbarui(s, v, mata, kuat=1.0):
        for o, f in zip(s.o, s.f):
            u = (f[0] + v * s.v) % 1.0; x = s.p + V((.10 * u * math.sin(4 * u + 6 * f[1] - v * .9) + .16 * u * (f[2] - .4) + .10 * u * u, .08 * u * (f[3] - .5), s.h * u)); r = s.r * (.28 + 1.25 * u) * (.8 + .4 * f[3])
            o.matrix_world = T(x) @ (V(mata) - x).to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((r, r * 1.35, 1, 1))
            C = s.C.copy(); C[:, 3] *= kuat * min(1, u * 7) * (1 - u) ** 1.1; o.data.color_attributes["warna"].data.foreach_set("color", C.ravel()); o.data.update()


def kucing_pita(nama="tetangga", rapat=1.0):
    """Kucing Persia putih tetangga dengan pita merah di dahi. Kembalikan (kucing, pita)."""
    c = KucingBulu(nama, rapat=rapat)
    return c, pita(c)


# ------------------------------------------------------------ baju malam tahun baru

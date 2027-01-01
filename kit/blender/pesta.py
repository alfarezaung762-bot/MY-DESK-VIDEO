"""Pesta malam dari udara: angka raksasa berbohlam yang bisa ditembus kamera, lautan rumah berlampu, jalan berhias, dan kertas warna. Dari pembuka malam-tahun-baru."""
from tempat import *
FREDOKA = os.path.join(AKAR, "kit/assets/fonts/fredoka.woff2")
ALUN = V((0, -64, 0))                                                                                      # pusat alun-alun: dari sini pestanya terlihat


# ------------------------------------------------------------ angka raksasa berlampu
def _huruf(isi, m=None, geser=0.0, tebal=0.0, tumpul=0.0, isi_bidang="FULL"):
    """Satu huruf Fredoka menjadi jala di bidang XZ, menghadap -Y. geser menebalkan garisnya."""
    c = bpy.data.curves.new("huruf", "FONT"); c.font = bpy.data.fonts.load(FREDOKA, check_existing=True); c.body, c.size, c.offset, c.extrude, c.bevel_depth, c.bevel_resolution, c.resolution_u = isi, 1.0, geser, tebal, tumpul, 2, 8
    if isi_bidang == "NONE": c.dimensions, c.fill_mode = "2D", "NONE"
    o = bpy.data.objects.new("huruf", c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    if geser:
        asli = _huruf(isi, None, isi_bidang="NONE"); q = np.array([v.co.xy for v in asli.vertices]); e = np.array([x.vertices[:] for x in asli.edges]); q = np.concatenate([q[e[:, 0]] * (1 - u) + q[e[:, 1]] * u for u in np.linspace(0, 1, 5)])
        for v in me.vertices:
            p = np.array(v.co.xy); i = np.argmin(((q - p) ** 2).sum(1)); d = np.linalg.norm(p - q[i]); batas = geser + tumpul
            if d > batas * 1.02: p = q[i] + (p - q[i]) / d * batas; v.co.x, v.co.y = float(p[0]), float(p[1])
    if m: me.materials.clear(); me.materials.append(m)
    return me


def _sumbu(isi, jarak, dalam_):
    """Titik-titik di tengah garis huruf, berjarak sama, untuk menaruh bohlam."""
    me = _huruf(isi, None, isi_bidang="NONE"); T_ = {}; P = [np.array(v.co.xy) for v in me.vertices]
    for e in me.edges: a, b = e.vertices; T_.setdefault(a, []).append(b); T_.setdefault(b, []).append(a)
    L, sisa = [], set(T_)
    while sisa:
        a = min(sisa); q, l = [a], None; sisa.discard(a)
        while True:
            n = next((x for x in T_[q[-1]] if x in sisa), None)
            if n is None: break
            q.append(n); sisa.discard(n)
        if len(q) > 3: L.append(np.array([P[i] for i in q]))
    def di_dalam(p): return sum(((a[1] > p[1]) != (b[1] > p[1])) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0] for l in L for a, b in zip(l, np.roll(l, -1, 0))) % 2 == 1
    H = []
    for l in L:
        t = np.concatenate([l, l[:1]]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(t, axis=0), axis=1))]); n = max(3, round(s[-1] / jarak))
        for u in np.arange(n) / n * s[-1]:
            i = min(len(s) - 2, int(np.searchsorted(s, u, "right") - 1)); g = (t[i + 1] - t[i]) / (np.linalg.norm(t[i + 1] - t[i]) + 1e-9); p = t[i] + (t[i + 1] - t[i]) * (u - s[i]) / max(1e-9, s[i + 1] - s[i]); nm = np.array([g[1], -g[0]])
            q = p + nm * dalam_ if di_dalam(p + nm * .006) else p - nm * dalam_
            if all(np.linalg.norm(q - x) > jarak * .72 for x in H): H.append(q)
    return H


def bahan_kelap(nama="bohlam-angka"):
    """Bohlam yang menyala bergiliran: warna titik R = giliran, simpul 'waktu' diubah tiap frame."""
    m = bpy.data.materials.new(nama); nt = m.node_tree or (setattr(m, "use_nodes", True) or m.node_tree); N, L = nt.nodes.new, nt.links.new; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    at, sp, wk, a, f, r = N("ShaderNodeAttribute"), N("ShaderNodeSeparateColor"), N("ShaderNodeValue"), N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMapRange"); at.attribute_name = "warna"; wk.name = "waktu"
    a.operation, f.operation = "ADD", "FRACT"; L(at.outputs["Color"], sp.inputs[0]); L(sp.outputs[0], a.inputs[0]); L(wk.outputs[0], a.inputs[1]); L(a.outputs[0], f.inputs[0]); L(f.outputs[0], r.inputs["Value"])
    r.inputs["From Min"].default_value, r.inputs["From Max"].default_value, r.inputs["To Min"].default_value, r.inputs["To Max"].default_value = .35, .60, 3.5, 17.0
    b.inputs["Base Color"].default_value = (*hx("#FFF0C0"), 1); b.inputs["Emission Color"].default_value = (*hx("#FFD88A"), 1); L(r.outputs[0], b.inputs["Emission Strength"])
    return m


class AngkaLampu:
    """Angka raksasa gaya papan lampu pasar malam: bingkai emas, muka merah, bohlam berkelip. Tiap angka bisa digerakkan sendiri."""

    def __init__(s, isi, pusat, em, jarak=.155):
        EM = bahan("angka-emas", "#FFB52A", .30, Metallic=.55, Emission_Color="#FF9A1E", Emission_Strength=.75); MR = bahan("angka-merah", "#C9201C", .45, Emission_Color="#FF2A18", Emission_Strength=.55); s.bl = bahan_kelap(); s.g, s.em = [], em; q, x = [], 0.0
        for ch in isi:
            bk, mk = _huruf(ch, EM, .058, .050, .010), _huruf(ch, MR, .036, .010, .004); xs = [v.co.x for v in bk.vertices]; q.append((ch, bk, mk, x - min(xs), max(xs) - min(xs))); x += max(xs) - min(xs) + jarak - .116
        lebar = x - jarak + .116; s.pusat = V(pusat)
        for i, (ch, bk, mk, geser, w) in enumerate(q):
            g = kosong("angka_langit"); A = T(s.pusat) @ R(90, "X") @ Matrix.Scale(em, 4); cx = geser + (min(v.co.x for v in bk.vertices) + max(v.co.x for v in bk.vertices)) / 2 - lebar / 2; dx = geser - lebar / 2
            r = Rakit(); H = _sumbu(ch, .064, .0275); [r.bulat((p[0], p[1], .064), .0215, (((k * .25) % 1.0), 0, 0), 0, (1, 1, .8), 15) for k, p in enumerate(H)]; bo, _ = r.jadi("angka_langit_bohlam", [s.bl])
            for me, nm, z in ((bk, "bingkai", 0), (mk, "muka", .052)): o = taut(bpy.data.objects.new("angka_langit_" + nm, me)); o.parent = g; o.matrix_basis = T((dx, -.288, z))
            bo.parent = g; bo.matrix_basis = T((dx, -.288, 0)); g.matrix_world = A; s.g.append((g, A, V((cx, 0, 0)), w))
        s.semua = [c for g, *_ in s.g for c in g.children]

    def titik(s, i, x=0.0, z=0.0): return s.g[i][1] @ (s.g[i][2] + V((x, z, 0)))                          # titik dunia pada angka ke-i

    def perbarui(s, v, putar=(), tampil=True):
        """putar: {nomor: (derajat, titik engsel lokal)}."""
        s.bl.node_tree.nodes["waktu"].outputs[0].default_value = -v * 2.6
        for i, (g, A, c, w) in enumerate(s.g):
            d, e = dict(putar).get(i, (0, (0, 0))); p = T(c + V((e[0], e[1], 0))); g.matrix_world = A @ p @ R(d, "Z") @ p.inverted()
        for o in s.semua: o.hide_render = not tampil


# ------------------------------------------------------------ kampung dan kota dari udara
def _rumah_kecil(r, x, y, w, d, h, putar, dinding, atap, rn):
    c, s = math.cos(putar), math.sin(putar); G = lambda a, b, z: (x + a * c - b * s, y + a * s + b * c, z); b, e, t, o = w / 2, d / 2, h + d * .31, .38
    r.tambah([G(-b, -e, 0), G(b, -e, 0), G(b, e, 0), G(-b, e, 0), G(-b, -e, h), G(b, -e, h), G(b, e, h), G(-b, e, h), G(-b, 0, t), G(b, 0, t)], [(0, 1, 5, 4), (1, 2, 6, 5, 9)[:4], (2, 3, 7, 6), (3, 0, 4, 7), (4, 7, 8), (5, 9, 6)], dinding, 0)
    z = h - o * .62 + .07; r.tambah([G(-b - o, -e - o, z), G(b + o, -e - o, z), G(b + o, 0, t + .08), G(-b - o, 0, t + .08), G(b + o, e + o, z), G(-b - o, e + o, z)], [(0, 1, 2, 3), (3, 2, 4, 5)], atap, 0)
    for (ax, ay, nx, ny, l) in ((0, -e, 0, -1, w), (0, e, 0, 1, w), (-b, 0, -1, 0, d), (b, 0, 1, 0, d)):
        for k in (-.24, .24):
            if rn.random() < .62: q, z0 = .40, h * .42; px, py = ax + nx * .03 + (k * l if nx == 0 else 0), ay + ny * .03 + (k * l if ny == 0 else 0); ux, uy = (q, 0) if nx == 0 else (0, q); r.tambah([G(px - ux, py - uy, z0), G(px + ux, py + uy, z0), G(px + ux, py + uy, z0 + .95), G(px - ux, py - uy, z0 + .95)], [(0, 1, 2, 3)], (1, 1, 1), rn.choice((1, 1, 2, 3)))


def kolam_cahaya(daftar, nama="kolam_cahaya"):
    """Genangan cahaya lembut di tanah: (x, y, z, jari, warna, kuat). Jauh lebih ringan daripada ratusan lampu sungguhan."""
    m = 20; a = np.linspace(0, 2 * PI, m, endpoint=False); X, F, C = [], [], []; K = (.22, .45, .72, 1.0)
    for x, y, z, r, w, q in daftar:
        n0 = len(X); X.append((x, y, z)); C.append((*(np.array(hx(w)) * 1.6), q))
        for j, k in enumerate(K):
            for c, d in zip(np.cos(a), np.sin(a)): X.append((x + r * k * c, y + r * k * d, z)); C.append((*(np.array(hx(w)) * 1.6), q * math.exp(-3.4 * k * k) * (1 - k) ** .6))
        F += [(n0, n0 + 1 + i, n0 + 1 + (i + 1) % m) for i in range(m)] + [(n0 + 1 + j * m + i, n0 + 1 + (j + 1) * m + i, n0 + 1 + (j + 1) * m + (i + 1) % m, n0 + 1 + j * m + (i + 1) % m) for j in range(len(K) - 1) for i in range(m)]
    me = bpy.data.meshes.new(nama); me.from_pydata([tuple(map(float, p)) for p in X], [], F); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.array(C, np.float32).ravel()); o = taut(bpy.data.objects.new(nama, me)); o.visible_shadow = False
    return o


def dunia_malam(benih=6):
    """Lautan rumah kecil, jalan berlampu, alun-alun dengan tugu, dan gedung kota di cakrawala. Semuanya jala gabungan supaya ringan."""
    rn = random.Random(benih); kotak((0, -10, -.075), (460, 460, .05), bahan("tanah-gelap", "#2A3145", .95), tumpul=0).name = "tanah_luas"; r = Rakit(); KL = []; J = [bahan("udara-dinding", "#FFFFFF", .85, titik=True)] + [nyala(f"udara-jendela{i}", w, k) for i, (w, k) in enumerate((("#FFC36B", 5), ("#FFE1A8", 4), ("#FF9E4F", 4)))]
    AT = [np.array(hx(w)) for w in ("#C4603A", "#A34C38", "#D07B48", "#8E4B46", "#B5532F", "#4F7F8F", "#5C8A6A")]; DD = [np.array(hx(w)) for w in ("#E9D3A8", "#C9D6E6", "#E8C3B0", "#BFD8C2", "#D8C6E0")]; X_, Y_ = (-37, -20.5, 20.5, 37), (-88, -44.5, -22, 20, 38)
    for i in range(-11, 12):
        for j in range(-19, 13):
            x, y = i * 5.3 + rn.uniform(-.5, .5), -10 + j * 5.0 + rn.uniform(-.4, .4)
            if abs(x) < 9.2 and y > -52 or min(abs(x - q) for q in X_) < 3.1 or (min(abs(y - q) for q in Y_) < 3.0 and abs(x) > 9.5) or (V((x, y, 0)) - ALUN).length < 17.5 or (abs(x) < 15 and -5 < y < 19): continue
            _rumah_kecil(r, x, y, rn.uniform(3.4, 4.3), rn.uniform(3.2, 3.9), rn.uniform(2.4, 4.4), rn.choice((0, PI / 2)) + rn.uniform(-.06, .06), rn.choice(DD) * .8, rn.choice(AT) * rn.uniform(.8, 1.15), rn)
            if rn.random() < .5: KL.append((x + rn.uniform(-2.4, 2.4), y - 2.6, .03, rn.uniform(1.6, 2.6), rn.choice(("#FFB45E", "#FFC98A", "#FF9E57")), .50))
    r.jadi("kampung_udara", J, mulus=False); LJ = Rakit()                                                    # lampu jalan: bola terang di tiang, genangan cahaya di aspal
    for q in X_:
        for k in range(-13, 8): y = k * 8.0 + 4 * (q > 0); LJ.bulat((q, y, 4.2), .20, (1, 1, 1), 0, n=7); KL.append((q, y, .04, 4.4, "#FFC27A", .62))
    for q in Y_:
        for k in range(-7, 8):
            if abs(k) > 1: LJ.bulat((k * 8.0, q, 4.2), .20, (1, 1, 1), 0, n=7); KL.append((k * 8.0, q, .04, 4.4, "#FFC27A", .62))
    LJ.jadi("lampu_jalan_udara", [nyala("lampu-udara", "#FFE0A8", 12)]); G = Rakit(); JG = [bahan("gedung-jauh", "#FFFFFF", .9, titik=True)] + J[1:]
    for arah, y0 in ((1, 84), (-1, -118)):                                                                   # deret gedung di dua cakrawala
        for i in range(-13, 14):
            w, h, x, y = rn.uniform(6, 11), rn.uniform(9, 26) * (1.35 if rn.random() < .2 else 1), i * 9.5 + rn.uniform(-2, 2), y0 + arah * rn.uniform(0, 26); b, e = w / 2, 4; G.tambah([(x - b, y - e, 0), (x + b, y - e, 0), (x + b, y + e, 0), (x - b, y + e, 0), (x - b, y - e, h), (x + b, y - e, h), (x + b, y + e, h), (x - b, y + e, h)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], np.array(hx(rn.choice(("#39406B", "#4A3F66", "#2F4672")))), 0); f = y - arah * (e + .05)
            for a in range(int(w / 1.6)):
                for c in range(int(h / 2.0)):
                    if rn.random() < .44: xx, zz = x - b + .8 + a * 1.6, 1.2 + c * 2.0; G.tambah([(xx - .42, f, zz - .5), (xx + .42, f, zz - .5), (xx + .42, f, zz + .5), (xx - .42, f, zz + .5)], [(0, 1, 2, 3)], (1, 1, 1), rn.choice((1, 1, 2, 3)))
    G.jadi("kota_cakrawala", JG, mulus=False)
    tabung(ALUN + V((0, 0, .0)), ALUN + V((0, 0, .06)), 15.5, bahan("alun-batu", "#7D7468", .8), seg=64).name = "alun_lantai"; M = bahan("gapura", "#E9E2D2", .5); kotak(ALUN + V((0, 0, .7)), (5, 5, 1.4), M).name = "tugu"; tabung(ALUN + V((0, 0, 1.4)), ALUN + V((0, 0, 13)), 1.1, M, r2=.45).name = "tugu"; bola(ALUN + V((0, 0, 13.5)), .55, nyala("puncak-tugu", "#FFB52E", 3)).name = "lampu_tugu"; lampu(ALUN + V((0, -7, 1)), ALUN + V((0, 0, 8)), 1500, 2, "#FFD9A0")
    HP = Rakit()                                                                                            # ribuan orang di alun-alun: lautan titik layar HP
    for _ in range(620): a, q = rn.uniform(0, 2 * PI), 3.6 + 11.4 * math.sqrt(rn.random()); HP.bulat((ALUN.x + q * math.cos(a), ALUN.y + q * math.sin(a), 1.5), rn.uniform(.07, .13), np.array(hx(rn.choice(("#CFE6FF", "#FFE7B8", "#BFE0FF", "#FFD0E8")))), 0, n=5)
    HP.jadi("lampu_hp_alun", [_nyala_titik()]); KL.append((*ALUN.xy, .10, 17, "#FFB76B", .55))
    return KL


def _nyala_titik(kuat=7.0):
    m = bahan("nyala-titik", "#FFFFFF", .6, titik=True); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); at = next(n for n in nt.nodes if n.type == "ATTRIBUTE"); nt.links.new(at.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = kuat
    return m


WARNA_RUMAH = (("#F3D9A6", "#3F8F7A"), ("#C9D6E6", "#A9502F"), ("#E8C3B0", "#3E6F8F"), ("#BFD8C2", "#7A4E2E"), ("#D8C6E0", "#8A3B3B"))


def jalan_pesta(y0=-7.4, n=8, KL=None):
    """Jalan kampung berhias dari alun-alun ke halaman tokoh: rumah berderet, lampu gantung, umbul-umbul."""
    U = []; kotak((0, -28.6, .004), (5.0, 52, .012), bahan_foto("polyhaven:asphalt_02", 2.6, warna="#6A7280", campur=.4), tumpul=0).name = "aspal"
    for s in (-1, 1): kotak((s * 2.62, -28.6, .05), (.24, 52, .12), bahan("kerb", "#D8D2C4", .8), tumpul=.02).name = "kerb"
    for i in range(20): kotak((0, -52 + i * 2.4, .012), (.10, 1.1, .006), bahan("marka", "#F4EFE0", .7), tumpul=0).name = "marka"
    for i in range(n):
        y = y0 - i * 5.6
        for s in (-1, 1):
            w, d = WARNA_RUMAH[(i * 2 + (s > 0)) % 5]; rumah((s * 4.95, y, .017 * (i % 2)), 4.8, w, d, -90 * s, False); bola((s * 4.2, y + .15 * s, 2.36), .085, nyala("lampu-teras", "#FFD08A", 12)).name = "lampu_teras"
            if i < 5: titik_lampu((s * 3.5, y, 2.1), 30, "#FFBE73", .1)
            if KL is not None: KL.append((s * 3.3, y, .15, 2.4, "#FFB45E", .45))
        lampu_gantung((-3.0, y + 1.6, 3.35), (3.0, y + 1.9, 3.35), 12, .42, 7, W5, 5)
        if KL is not None: [KL.append((x, y + 1.7, .022, 1.5, W5[k % 5], .13)) for k, x in enumerate((-1.7, 0, 1.7))]
        if i % 2 == 0: U.append(umbul((-3.0, y - 1.2, 3.45), (3.0, y - .9, 3.45), 13, .38))
    return U


# ------------------------------------------------------------ yang beterbangan
class PercikTerbang:
    """Bara dan kilau yang menggantung di sepanjang lintasan. Karena kamera melesat, blur gerak mengubahnya jadi garis kecepatan."""

    def __init__(s, jalur, t0, t1, n=420, benih=9):
        rn = random.Random(benih); r = Rakit(); W = [np.array(hx(w)) for w in ("#FFD98A", "#FFB04A", "#FFFFFF", "#FF9E57", "#9FD8FF")]
        for _ in range(n):
            t = rn.uniform(t0, t1); p = jalur(t); a, q = rn.uniform(0, 2 * PI), rn.uniform(1.0, 5.5); x = V((p.x + q * math.cos(a), p.y + rn.uniform(-1, 1), p.z + q * math.sin(a)))
            if x.z > .25: r.bulat(x, rn.uniform(.012, .034) * (1 + q * .12), rn.choice(W), 0, n=5)
        o, _ = r.jadi("debu_terbang", [_nyala_titik()]); o.visible_shadow = False


class Kertas:
    """Kertas warna yang tersapu angin kamera: melesat melewati tokoh, melambat, lalu jatuh berputar."""

    def __init__(s, asal, n=46, t0=2.62, benih=3, naik=False):
        g = np.random.default_rng(benih); s.t0, s.n = t0 + g.uniform(0, .34, n), n; sisi = np.where(np.arange(n) % 2, 1, -1); s.p = np.array(asal) + g.uniform((0, -.5, -.35), (.9, .5, 1.0), (n, 3)) * np.stack([sisi, 1 + 0 * sisi, 1 + 0 * sisi], -1) + np.stack([sisi * .50, 0 * sisi, 0 * sisi], -1); s.d = np.stack([sisi * g.uniform(0, .9, n), g.uniform(1.6, 4.6, n), g.uniform(.1, 1.5, n)], -1)
        if naik: s.d = np.stack([-sisi * g.uniform(-.3, 1.5, n), g.uniform(-.7, 1.2, n), g.uniform(3.2, 6.4, n)], -1)
        s.f, s.w = g.uniform(0, 6.28, (n, 3)), g.uniform(5, 13, (n, 3)); s.u = g.uniform(.030, .052, n)
        W = np.array([hx(w) for w in ("#FF5A46", "#FFD23F", "#5BC8FF", "#7BE07B", "#FF7FD0", "#FFFFFF")]); me = bpy.data.meshes.new("konfeti"); me.from_pydata(np.zeros((n * 4, 3)).tolist(), [], [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)]); m = bahan("kertas-warna", "#FFFFFF", .7, titik=True); me.materials.append(m)
        me.color_attributes.new("warna", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.repeat(np.concatenate([W[np.arange(n) % 6], np.ones((n, 1))], 1), 4, 0).astype(np.float32).ravel()); s.o = taut(bpy.data.objects.new("konfeti", me)); s.o.visible_shadow = False

    def perbarui(s, v, hilang=5.2):
        a = np.maximum(0, v - s.t0)[:, None]; P = s.p + s.d * (1 - np.exp(-2.3 * a)) / 1.15 + np.stack([.10 * np.sin(3 * a[:, 0] + s.f[:, 0]), 0 * a[:, 0], -.62 * np.maximum(0, a[:, 0] - .15) ** 1.15], -1); P[:, 2] = np.maximum(P[:, 2], .035); q = s.f + s.w * np.minimum(a, 1.9)
        c, d, e, f = np.cos(q[:, 0]), np.sin(q[:, 0]), np.cos(q[:, 1]), np.sin(q[:, 1]); x, y = np.stack([c * e, d * e, -f], -1), np.stack([-d, c, 0 * c], -1); h = (s.u * (a[:, 0] > 0) * (v < hilang))[:, None]
        s.o.data.vertices.foreach_set("co", np.stack([P - x * h - y * h * .6, P + x * h - y * h * .6, P + x * h + y * h * .6, P - x * h + y * h * .6], 1).astype(np.float32).ravel()); s.o.data.update()


def pesta(daftar, benih=70):
    """Banyak kembang api sekaligus, tanpa lampu. daftar: (detik, x, y, z, jari, warna, jenis, jumlah, tebal, naik)."""
    B = [Mekar((x, y, z), t0, w, r, n, 3.0, j, benih + i, tb, 8, naik=nk) for i, (t0, x, y, z, r, w, j, n, tb, nk) in enumerate(daftar)]
    for b in B: bpy.data.objects.remove(b.li); b.li = None
    return B

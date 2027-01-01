"""Detik 0 sampai 9,15, versi kedua: satu terbangan tanpa potongan yang menahan jempol penonton.

Kamera mulai di tengah pesta kembang api, menembus lubang angka 0 pada 2026 raksasa, menukik ke lautan lampu kampung,
melesat di jalan berhias, mengerem tepat di depan wajah tokoh, lalu memutar ke punggungnya untuk melihat langit pecah.
Pembuka versi pertama tetap ada di adegan_a.py dengan nama buka_v1."""
from tempat import *

FREDOKA = os.path.join(D, "../assets/fonts/fredoka.woff2")
ALUN = V((0, -64, 0))                                                                                      # pusat alun-alun: dari sini pestanya terlihat
TUNJUK = dict(p=(-.29, -.475, .755), siku=(.8, .5, -.35))                                                  # tangan kanan saat menunjuk penonton
ANGKA_Y, ANGKA_Z, EM_ = -50.0, 24.6, 7.7                                                                   # letak dan ukuran angka 2026


# ------------------------------------------------------------ gerak kamera
class Lintasan:
    """Kurva mulus lewat titik (detik, nilai[, laju]). Lajunya dihitung dari tetangga, jadi kamera tidak pernah tersentak."""

    def __init__(s, *q):
        s.t = np.array([a[0] for a in q], float); s.p = np.array([np.atleast_1d(np.array(a[1], float)) for a in q]); h = np.diff(s.t); d = np.diff(s.p, axis=0) / h[:, None]
        s.m = np.zeros_like(s.p); s.m[1:-1] = (d[:-1] * h[1:, None] + d[1:] * h[:-1, None]) / (h[:-1] + h[1:])[:, None]; s.m[0], s.m[-1] = d[0], d[-1]
        for i, a in enumerate(q):
            if len(a) > 2: s.m[i] = np.atleast_1d(np.array(a[2], float))

    def __call__(s, v):
        i = int(np.clip(np.searchsorted(s.t, v, "right") - 1, 0, len(s.t) - 2)); h = s.t[i + 1] - s.t[i]; u = min(1.0, max(0.0, (v - s.t[i]) / h))
        r = (2 * u ** 3 - 3 * u * u + 1) * s.p[i] + (u ** 3 - 2 * u * u + u) * h * s.m[i] + (3 * u * u - 2 * u ** 3) * s.p[i + 1] + (u ** 3 - u * u) * h * s.m[i + 1]
        return float(r[0]) if len(r) == 1 else V(r.tolist())


def arah_ke(tengok, angguk):
    """Arah pandang dari derajat: tengok 0 = ke +Y, positif ke kiri; angguk positif ke atas."""
    a, b = math.radians(tengok), math.radians(angguk); return V((-math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)))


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


def ringankan(o, sisa=.14, blok=60):
    """Buang sebagian besar daun sebuah pohon foto. tree_small_02 berisi 1,78 juta titik, lebih dari separuh adegan, padahal hanya siluet malam."""
    a = o.data; n, m = len(a.polygons), len(a.loops); ls, lt, mi, vi = (np.empty(k, np.int32) for k in (n, n, n, m)); a.polygons.foreach_get("loop_start", ls); a.polygons.foreach_get("loop_total", lt); a.polygons.foreach_get("material_index", mi); a.loops.foreach_get("vertex_index", vi); co = np.empty(len(a.vertices) * 3, np.float32); a.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    acak = np.random.default_rng(3).random(len(co) // blok + 2); ps = np.nonzero(acak[vi[ls] // blok] < sisa)[0]; lt2 = lt[ps]; ls2 = np.concatenate([[0], np.cumsum(lt2)[:-1]]).astype(np.int32); ambil = np.repeat(ls[ps], lt2) + (np.arange(lt2.sum()) - np.repeat(ls2, lt2)); pakai, baru = np.unique(vi[ambil], return_inverse=True)
    b = bpy.data.meshes.new(a.name + "-ringan"); b.vertices.add(len(pakai)); b.vertices.foreach_set("co", co[pakai].ravel()); b.loops.add(len(ambil)); b.loops.foreach_set("vertex_index", baru.astype(np.int32).ravel()); b.polygons.add(len(ps)); b.polygons.foreach_set("loop_start", ls2); b.polygons.foreach_set("material_index", mi[ps]); b.polygons.foreach_set("use_smooth", np.ones(len(ps), bool))
    for u in a.uv_layers: x = np.empty(m * 2, np.float32); u.data.foreach_get("uv", x); b.uv_layers.new(name=u.name).data.foreach_set("uv", x.reshape(-1, 2)[ambil].ravel())
    for q in a.materials: b.materials.append(q)
    b.update(); b.validate(); o.data = b


def pesta(daftar, benih=70):
    """daftar: (detik, x, y, z, jari, warna, jenis, jumlah, tebal, naik)."""
    B = [Mekar((x, y, z), t0, w, r, n, 3.0, j, benih + i, tb, 8, naik=nk) for i, (t0, x, y, z, r, w, j, n, tb, nk) in enumerate(daftar)]
    for b in B: bpy.data.objects.remove(b.li); b.li = None
    return B


EMAS, MERAH, BIRU, HIJAU, PINK, UNGU = ("#FFF0B8", "#FFC64A"), ("#FF3A28", "#FFB04A"), ("#4FC8FF",), ("#4BE07C",), ("#FF7FD0", "#FFE0F4"), ("#B48CFF", "#FFFFFF")


def buka(T0=0.0, T1=9.15):
    h = halaman(); next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN").data.energy = 1.25
    [ringankan(q) for q in list(bpy.data.objects) if q.type == "MESH" and q.name.startswith("pohon_tree") and len(q.data.vertices) > 3e5]
    KL = dunia_malam(); U = jalan_pesta(KL=KL); kolam_cahaya(KL); A = AngkaLampu("2026", (0, ANGKA_Y, ANGKA_Z), EM_); JD, x, q = [], 0.0, []
    for i, c in enumerate("31DESEMBER"): a, b = _huruf(c, nyala("judul-langit", "#FFF7E0", 3.2), .030, .030, .006), _huruf(c, bahan("judul-tepi", "#8E1512", .5, Emission_Color="#B01A14", Emission_Strength=.35), .076, .020, .006); xs = [v.co.x for v in a.vertices]; q.append((a, b, x - min(xs))); x += max(xs) - min(xs) + (.34 if i == 1 else .105)
    for a, b, dx in q:
        for me, z in ((a, .03), (b, 0)): o_ = taut(bpy.data.objects.new("angka_langit_judul", me)); o_.matrix_world = T((0, ANGKA_Y, ANGKA_Z + EM_ * .505)) @ R(90, "X") @ Matrix.Scale(EM_ * .315, 4) @ T((dx - (x - .105) / 2, -.288, z)); JD.append(o_)
    o = baju_tema("B"); P = T((-.30, -1.35, .016)) @ R(4, "Z"); N0 = A.titik(1)                               # N0: pusat lubang angka nol
    # warga di tepi jalan: tiga anak melompat, sisanya patung yang bergoyang
    AN = [(warga("anak-1", skala=.78), V((1.55, -4.35, .012)), 6), (warga("gadis-1", skala=.80), V((-1.75, -4.9, .012)), -8), (warga("pelari-1", skala=.80), V((1.95, -6.1, .012)), 4)]; WG, rn, ST = [], random.Random(4), {}
    for i, nm in enumerate(("ibu", "kakek", "pedagang", "ibu2", "kantor", "gadis")):
        w = warga(nm + "-j"); w.lentur = .92; w.atur((0, 0, 0), 0, kepala=(-13, 0, 0), wajah="tawa", lirik=(0, .6), **(dict(kiri=V((.30, -.12, 1.28)), kanan=V((-.30, -.14, 1.30))) if i % 2 else dict(kanan=V((-.33, -.20, 1.16))))); ST[i] = beku(w)
    for i in range(16): s = 1 if i % 2 else -1; M = T((s * rn.uniform(1.75, 2.2), -7.6 - i * 1.9 + rn.uniform(-.4, .4), .012)) @ R(rn.uniform(-14, 14), "Z"); WG.append((patung(ST[i % 6], M, "warga_jalan"), M, rn.uniform(0, 6.28), rn.uniform(.85, 1.15)))
    # langit: pesta di sekitar angka, lalu puncaknya di atas alun-alun
    B = pesta([(-.62, -11, -26, 38, 15, MERAH, "inti", 300, .10, 0), (-.40, 12, -24, 42, 15, BIRU, "bola", 280, .10, 0), (-.13, .5, -20, 47, 17, EMAS, "inti", 320, .115, 0), (.30, -13, -32, 25, 8.5, HIJAU, "bola", 200, .07, 0), (.52, 13, -30, 27, 9, PINK, "inti", 220, .07, 0), (.86, -4, -22, 38, 13, UNGU, "inti", 240, .09, 0), (1.10, 7, -18, 34, 12, EMAS, "inti", 240, .09, 0),
               (1.50, -11, 36, 24, 9, MERAH, "inti", 200, .09, 0), (1.78, 9, 40, 27, 10, BIRU, "bola", 200, .09, 0), (2.20, -2, 42, 30, 11, EMAS, "jurai", 200, .09, 0), (2.62, 11, 38, 22, 8, PINK, "inti", 180, .08, 0), (3.10, -10, 38, 23, 9, HIJAU, "bola", 180, .08, 0), (3.70, 9.5, 38, 23, 9, MERAH, "inti", 180, .08, 0), (4.30, -9, 38, 24, 9, BIRU, "bola", 180, .08, 0),
               (4.80, 52, -9, 27, 14, PINK, "inti", 120, .10, 0), (4.96, 50, 9, 30, 14, EMAS, "jurai", 120, .10, 0), (5.16, 42, -30, 28, 14, BIRU, "bola", 120, .10, 0),
               (5.55, -13, -74, 27, 10, MERAH, "inti", 220, .10, 0), (5.92, 12, -76, 30, 10, BIRU, "bola", 220, .10, .5), (6.30, -5, -78, 24, 9, HIJAU, "bola", 200, .10, .5),
               (6.70, 0, -68, 43, 33, EMAS, "inti", 900, .15, .95), (7.06, -16, -74, 30, 13, PINK, "inti", 240, .11, .6), (7.26, 16, -74, 31, 13, BIRU, "bola", 240, .11, .6), (7.44, 2, -76, 58, 13, MERAH, "inti", 240, .11, .6),
               (7.22, -8.5, 30, 27, 11, PINK, "inti", 260, .085, 0), (7.36, 9, 31, 29, 11, BIRU, "bola", 260, .085, 0), (7.80, .2, 30, 30, 13, EMAS, "inti", 320, .095, 0), (8.16, -8, 31, 22, 9, HIJAU, "bola", 230, .08, 0), (8.38, 8, 32, 24, 10, MERAH, "inti", 240, .08, 0), (8.66, -1, 31, 35, 12, UNGU, "inti", 280, .09, 0)])
    PT = [q for q in bpy.data.objects if q.name.startswith(("tugu", "lampu_tugu"))]; ENG, PTH = (-.17, .27), .56; pr = Semburan(90, .22, "kawat", kuat=2.6, tebal=.035, terang=9, benih=12)      # angka 6 lepas dari engselnya
    # lintasan terbang
    ma = Lintasan((0, (.25, -84.5, 21.6)), (.50, (.10, -78.0, 22.3)), (1.00, (-.9, -67.0, 23.6)), (1.45, (N0.x, ANGKA_Y, N0.z + .1), (-1.0, 40, -4)), (1.72, (-1.75, -39.5, 18.6)), (2.06, (.12, -26.4, 4.7)), (2.36, (.16, -14.8, 2.05)), (2.66, (-.16, -6.5, 1.42)), (2.90, (-.36, -3.12, 1.05), (0, 2.2, -.2)), (3.10, (-.37, -3.16, 1.03), (0, 0, 0)), (3.98, (-.37, -3.05, 1.03)), (4.94, (-.40, -2.98, 1.04)),
                  (5.22, (-1.62, -2.48, 1.12)), (5.46, (-2.05, -1.12, 1.18)), (5.70, (-1.32, .16, 1.14)), (5.98, (-.44, .76, .98)), (6.40, (-.33, 1.02, .88)), (6.84, (-.31, 1.10, .84)), (7.74, (-.28, 1.24, .78)))
    tg, ag, gl, ls = Lintasan((0, 0), (1.0, 1), (1.45, 0), (2.0, -1), (2.6, 0)), Lintasan((0, 1.4), (.55, 1.0), (1.05, 1.5), (1.42, -6), (1.66, -37), (1.96, -34), (2.24, -12), (2.55, -3)), Lintasan((0, -3), (.55, -9), (1.05, 16), (1.45, 34), (1.74, -17), (2.10, 9), (2.42, -4), (2.80, 0), (4.94, 0), (5.40, 7), (6.1, 0), (7.74, 0)), Lintasan((0, 20), (1.0, 18.5), (1.45, 16), (2.3, 16), (2.72, 21), (3.0, 25, 0), (4.40, 23.8, 0), (4.54, 26.4, 0), (4.94, 26.2, 0), (5.46, 21), (6.0, 18), (7.74, 17))
    k = Kamera(20, 8); li = lampu((0, 0, 0), (0, 0, -1), 1, .9, "#FFF4E6"); PercikTerbang(ma, .5, 2.6); KT, KU = Kertas((-.35, -3.1, 1.0)), Kertas((-.30, -1.7, .45), 110, 7.62, 5, True); sinar, sb = lampu((.4, -9, 7.5), (-.3, -1, 1), 0, 3.2, "#FFFFFF"), lampu((1.4, -4.6, 3.4), (-.3, -1.35, 1.1), 0, 1.6, "#FFFFFF"); KS = [lampu(q, V(q) - V((0, -4, 12)), 0, 9, "#FFFFFF") for q in ((-8, -34, 34), (9, -22, 36))]
    for q in (sinar, sb, *KS): q.data.use_shadow = False
    hemat_bayangan([h.kunci]); getar = [(1.45, .035, .30), (2.86, .06, .45), (4.46, .02, .22), (6.72, .045, .8)]; dentum = [(1.45, 1.1, .10), (6.72, 1.25, .32)]
    def cahaya(v, daftar):                                                                                  # jumlah kilat dan warnanya pada detik v
        q = [(p * (min(1, (v - t) / .05) * math.exp(-2.3 * (v - t))), V(hx(w))) for t, p, w in daftar if v > t]; n = sum(a for a, _ in q); return n, (sum((c * a for a, c in q), V((0, 0, 0))) / n if n > 1e-4 else V((1, 1, 1)))
    DEPAN = [(2.95, .7, "#FFC64A"), (3.42, .6, "#FF5A46"), (3.98, .9, "#FFD98A"), (4.46, .55, "#FF7FD0"), (5.0, .5, "#5BC8FF"), (5.55, .5, "#FF5A46"), (5.92, .5, "#5BC8FF"), (6.30, .5, "#7BE07B"), (6.72, 2.6, "#FFD27A"), (7.06, .8, "#FF7FD0"), (7.26, .8, "#5BC8FF"), (7.78, 1.0, "#FFD27A"), (8.10, 1.0, "#FF7FD0"), (8.40, .9, "#FF9A5A"), (8.70, 1.0, "#5BC8FF")]
    ATAS = [(b.t0, 1.0, "#%02X%02X%02X" % tuple(int(255 * min(1, c) ** .45) for c in b.w[-1])) for b in B[:9]]
    def pada(t):
        v = round(t + T0, 5); sc = bpy.context.scene; muka = v >= 7.74
        # kamera: arah bebas saat terbang, lalu mengunci wajah tokoh, lalu langit
        if muka: u = halus(7.74, 9.15, v); m, f = V((.34, -3.75, .42)).lerp(V((-.55, -4.15, .50)), u), None; tj, L, r_ = V((-.30, -.9, 1.52)).lerp(V((-.34, -.9, 1.66)), u), 21, -5 + 8 * u
        else:
            m, L, r_ = ma(v), ls(v), gl(v); bebas = m + arah_ke(tg(v), ag(v)) * 10; kp = o.MK.translation + V((-.075 * halus(3.9, 4.1, v) * (1 - halus(4.9, 5.2, v)), 0, -.05)); d1 = (bebas - m).normalized().lerp((kp - m).normalized(), halus(2.02, 2.62, v)); at_ = V((-.32, -14, 1.2 + 7.6 * halus(5.8, 6.8, v))); d2 = d1.lerp((at_ - m).normalized(), halus(5.74, 6.26, v)); tj = m + d2 * 6
        goy = .004 * 35 / L; m = m + V((math.sin(v * 1.7), 0, math.sin(v * 2.1))) * goy * .6; tj = tj + V((math.sin(v * 1.3), 0, math.sin(v * 1.9))) * goy
        for a, q, lm in getar:
            if a <= v < a + lm: tj = tj + V((math.sin(v * 71), math.sin(v * 59 + 1), math.sin(v * 83 + 2))) * q * (1 - (v - a) / lm) ** 2
        k.o.data.lens = L; dk = V(o.depan_muka()); k.o.data.dof.aperture_fstop = 3.4 if 2.75 < v < 5.1 else 6 if v > 2.3 else 16; k.lihat(m, tj, dk if v > 2.3 else m + (tj - m).normalized() * 30, r_)
        sc.view_settings.exposure = .35 + sum(p * math.exp(-(v - a) / lm) for a, p, lm in dentum if v >= a) * .55
        j = min(3.2, max(.6, (dk - m).length)); li.data.energy = 1.8 * j * j * halus(2.3, 2.7, v); pl = m + V((0, 0, .2 * j)); li.matrix_world = T(pl) @ (dk - pl).to_track_quat("-Z", "Y").to_matrix().to_4x4()
        # dunia
        [u_(v) for u_ in U]; [b.perbarui(v, m) for b in B]; h.kedip(v); h.asap.perbarui(v, m, .6); KT.perbarui(v); KU.perbarui(v, 99); tau = max(0, v - PTH); A.perbarui(v, {3: (-27 * (1 - math.exp(-2.4 * tau) * math.cos(10 * tau)), ENG)} if v > PTH else {}, v < 1.62)
        for q in JD: q.hide_render = v > 1.62
        for q in PT: q.hide_render = v < 3                                                                  # dari atas tugunya hanya tampak seperti tiang gelap di tengah layar
        pr.perbarui(v, A.titik(3, *ENG) + V((0, -.5, 0)), m, (1 if v > PTH else 0) * math.exp(-2.2 * tau) * (v < 1.6)); n, c = cahaya(v, DEPAN); sinar.data.energy, sinar.data.color = 900 * n, c[:]; sb.data.energy, sb.data.color = 60 * n * (v > 2.6), c[:]; n, c = cahaya(v, ATAS)
        for q in KS: q.data.energy, q.data.color = 6500 * min(1.6, n), c[:]
        for w, p, a in AN: f = 1.5 + .14 * (a > 0); q = (v * f + .31 * a) % 1.0; l = max(0, math.sin(PI * q / .62)) if q < .62 else 0; M = T(p) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); w.atur(p + V((0, 0, .15 * l)), a, wajah="tawa", kepala=(-13, 0, 5 * math.sin(v * 2.3 + a)), lirik=(0, .6), kiri=M @ V((.32, -.14, 1.16 + .06 * math.sin(v * 9 + a))), kanan=M @ V((-.32, -.14, 1.16 - .06 * math.sin(v * 9 + a))), gepeng=.05 * math.exp(-((q - .66) / .06) ** 2) - .03 * l, kaki_kiri=(0, .02, .05 * l), kaki_kanan=(0, -.03, .07 * l))
        for i, (g, M, f, l) in enumerate(WG): g.matrix_world = T((0, 0, .10 * abs(math.sin(v * 5.0 * l + f)) ** 1.3)) @ M @ R(3.5 * math.sin(v * 2.1 * l + f), "Y")
        # tokoh: kaget diterpa kamera, menunjuk penonton, mengangkat satu jari, menatap langit, bersorak
        kg = halus(2.52, 2.74, v) * (1 - halus(3.16, 3.36, v)); tk = halus(3.28, 3.44, v) * (1 - halus(3.92, 4.06, v)); st = halus(3.92, 4.08, v) * (1 - halus(5.0, 5.3, v)); ln = halus(5.36, 5.62, v) * (1 - halus(6.74, 6.88, v)); sr = halus(6.80, 6.98, v); ay = .02 * math.sin(v * 2.2); g = .05 * math.sin(v * 10); b = max(0, v - 2.78); dor = math.exp(-5 * b) * math.sin(b * 30) * (v > 2.78)
        lc = .13 * abs(math.sin((v - 7.0) * 6.4)) * halus(6.98, 7.1, v); kn = P @ V((-.29, -.08, .50 + ay)); kr = P @ V((.29, -.08, .50 - ay)); kn = campur_titik(kn, P @ V((-.34, -.24, .88)), kg); kr = campur_titik(kr, P @ V((.34, -.24, .88)), kg); kn = campur_titik(kn, P @ V(TUNJUK["p"]), tk); kn = campur_titik(kn, P @ V((-.42, -.15, 1.08 + .02 * math.sin(v * 7))), st); kr = campur_titik(kr, P @ V((.38, -.24, 1.14)), ln); nk = V((0, 0, lc))
        kn = campur_titik(kn, P @ V((-.36, -.13, 1.18 + g)), sr) + nk * sr; kr = campur_titik(kr, P @ V((.36, -.13, 1.18 - g)), sr) + nk * sr
        o.atur(P.translation + nk, 4, wajah=rupa(v, (0, "senyum"), (2.50, "kaget"), (3.24, "senyum"), (4.46, "tawa"), (5.4, "senyum"), (6.72, "kaget"), (7.3, "tawa"), lama=.12), lirik=kunci(v, (0, V((0, .6, 0))), (2.4, V((0, .3, 0))), (2.9, V((0, 0, 0))), (4.94, V((-.05, 0, 0))), (5.2, V((-.7, .1, 0))), (5.6, V((0, .6, 0)))).xy, kepala=(kunci(v, (2.4, -8), (2.7, -7), (3.3, 0), (5.3, 0), (5.8, -17), (7.7, -15), (7.75, -9)) + 4 * dor, kunci(v, (4.94, 0), (5.25, -30), (5.6, -12), (5.9, 4)), kunci(v, (3.3, 0), (3.6, -6), (4.0, 7), (4.5, 5), (5.2, 0)) + 4 * math.sin(v * 5) * sr), miring=-9 * kg - 2 * dor + 8 * tk - 3 * halus(5.7, 6.0, v), gepeng=.05 * dor + .035 * math.sin(max(0, v - 4.0) * 14) * math.exp(-max(0, v - 4.0) * 5) * (v > 4.0) - .02 * sr * lc / .13, kiri=kr, kanan=kn, genggam=(.3 + 1.7 * ln, .3 + 1.7 * max(tk, st)), kaki_kiri=(0, .01, .45 * lc), kaki_kanan=(0, -.02, .5 * lc), kedip=kedip(v, 1.2, 3.15, 4.30, 5.3, 8.0), siku=tuple(a + (b - a) * tk for a, b in zip((.8, .5, -.35), TUNJUK["siku"])))
    pada.periksa = cek(T0, [7.74 - T0], [o], wajah=[(2.95, 4.9, o), (7.8, 9.1, o)], lompat=[(6.95, 9.15)], boleh=[("telapak_tangan", "torso"), ("lengan", "torso")], muncul=["kembang_api", "angka_langit", "konfeti"], abaikan=["asap", "kembang_api", "lampu", "umbul", "sepeda", "debu", "angka_langit", "kolam", "kota_", "konfeti", "warga", "diagram"])
    return pada, T1 - T0

"""Bahan dan benda bersalju: pagi mendung, salju yang menempel di permukaan atas, selimut genteng, butir jatuh, embun beku, dan napas.

Cara pakai: bangun tempatnya dulu seperti biasa, lalu panggil selimuti() paling akhir. Benda bernama tk_ (tokoh) tidak ikut memutih."""
from tempat import *

PUTIH_SALJU = "#EAF1FA"


# ------------------------------------------------------------ cahaya
def pagi(atas="#7F9CBC", bawah="#D5DFEA", kuat=.72, surya=1.9, warna="#F3F6FF", miring=(50, 0, 32), terang=.12):
    """Pagi bersalju: langit pucat, matahari lembut di balik awan, bayangan kebiruan."""
    langit(atas, bawah, (.30, .80), kuat, 3.0); m = matahari(surya, warna, miring, 9); bloom(.22, 1.25, .45); bpy.context.scene["terang"] = terang; bpy.context.scene.eevee.shadow_pool_size = "1024"
    return m


# ------------------------------------------------------------ bahan
def bahan_salju(nama="salju", warna=PUTIH_SALJU, kasar=.62):
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bahan(nama, warna, kasar, benjol=.35, skala=5, Subsurface_Weight=.18, Subsurface_Scale=.06, Specular_IOR_Level=.35, Emission_Color="#BFD6F2", Emission_Strength=.05)
    return m


def bahan_es(nama="es", warna="#CFE8F7", alfa=.75):
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bahan(nama, warna, .10, benjol=.25, skala=9, Coat_Weight=.8, Alpha=alfa, Emission_Color="#9CCBEA", Emission_Strength=.08); m.surface_render_method = "BLENDED"
    return m


def selimuti(jumlah=1.0, kecuali=()):
    """Tambahkan salju ke semua bahan: permukaan yang menghadap ke atas memutih, tepinya tidak rata. Kembalikan simpul pengatur (0 bersih, 1 penuh)."""
    pakai = set()
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVE", "FONT") and not o.name.startswith(("tk_", "warga", "debu", "asap", "prabot", "banner", *kecuali)):
            for s in o.material_slots:
                if s.material: pakai.add(s.material)
    atur = []
    for m in pakai:
        if m.name.startswith(("salju", "es", "garis-tepi", "kilau", "asap", "debu", "embun", "prabot", "banner", *kecuali)) or not m.node_tree or m.get("bersalju"): continue
        nt = m.node_tree; b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not b or b.inputs["Emission Strength"].default_value > 1: continue
        N, L = nt.nodes.new, nt.links.new; g, sx, nz, ad, mr, ml, vl, mx = N("ShaderNodeNewGeometry"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeTexNoise"), N("ShaderNodeMath"), N("ShaderNodeMapRange"), N("ShaderNodeMath"), N("ShaderNodeValue"), N("ShaderNodeMix")
        L(g.outputs["True Normal"], sx.inputs[0]); nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 3.2, 4; L(g.outputs["Position"], nz.inputs["Vector"])
        ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = .9; L(nz.outputs[0], ad.inputs[0]); L(sx.outputs[2], ad.inputs[2])                 # normal atas + noda
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .86, 1.06; L(ad.outputs[0], mr.inputs["Value"]); vl.outputs[0].default_value = jumlah; vl.name = "salju"
        ml.operation = "MULTIPLY"; ml.use_clamp = True; L(mr.outputs[0], ml.inputs[0]); L(vl.outputs[0], ml.inputs[1]); mx.data_type = "RGBA"; mx.inputs[7].default_value = (*hx(PUTIH_SALJU), 1)
        w = b.inputs["Base Color"]
        if w.links: L(w.links[0].from_socket, mx.inputs[6])
        else: mx.inputs[6].default_value = w.default_value[:]
        L(ml.outputs[0], mx.inputs[0]); L(mx.outputs[2], w); m["bersalju"] = True; atur.append(vl.outputs[0])
    return lambda q: [setattr(s, "default_value", q) for s in atur]


# ------------------------------------------------------------ salju tebal
def selimut(o, tebal=.13, lebih=.05, benih=0, bagi=.16, nama="salju_atap"):
    """Lapisan salju montok di atas benda berbentuk papan (atap, pagar, meja, mobil). Tepinya membulat dan sedikit menggantung."""
    bb = np.array([list(c) for c in o.bound_box]); a, b = bb.min(0), bb.max(0); MW = o.matrix_basis.copy() if o.parent is None else o.matrix_world.copy(); sk = MW.to_scale(); w, d = (b[0] - a[0]) * sk.x, (b[1] - a[1]) * sk.y
    nx, ny = max(5, int(w / bagi)), max(5, int(d / bagi)); U, W_ = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny), indexing="ij"); tepi = np.minimum(np.minimum(U, 1 - U) * w, np.minimum(W_, 1 - W_) * d); bulat = np.sqrt(np.clip(1 - (1 - np.clip(tepi / (tebal * 1.1), 0, 1)) ** 2, 0, 1))
    lx, ly = lebih / sk.x, lebih / sk.y; X, Y = a[0] - lx + (b[0] - a[0] + 2 * lx) * U, a[1] - ly + (b[1] - a[1] + 2 * ly) * W_
    H = np.array([[noise.noise(V((X[i, j] * sk.x * 1.1 + benih * 7.3, Y[i, j] * sk.y * 1.1, benih))) for j in range(ny)] for i in range(nx)]); Z = b[2] + (tebal * bulat * (1 + .38 * H) - .03 * (1 - bulat)) / sk.z
    r = Rakit(); r.kisi(np.stack([X, Y, Z], -1), (1, 1, 1)); q, _ = r.jadi(nama, [bahan_salju()]); q.matrix_world = MW; return q


def es_gantung(a, b, n=14, panjang=(.10, .34), benih=1, nama="es_gantung"):
    """Deret es runcing yang menggantung dari tritisan."""
    rn = random.Random(benih); a, b = V(a), V(b); O = []
    for i in range(n): p = a.lerp(b, (i + rn.uniform(.1, .9)) / n); q = rn.uniform(*panjang); o = tabung(p, p - V((0, 0, q)), rn.uniform(.014, .026), bahan_es(), seg=10, tumpul=0, r2=.002); o.name = nama; O.append(o)
    return O


class PecahEs:
    """Pecahan es yang menusuk naik dari lantai, menyusul arah rambatan. titik: [(x, y, detik muncul, tinggi)]."""

    def __init__(s, titik, benih=4):
        rn = random.Random(benih); m = bahan("es-tajam", "#BFE6FA", .05, "#7CC4EE", 7, Coat_Weight=1.0, IOR=1.45, Emission_Color="#58B8F2", Emission_Strength=.28); s.q = []
        for x, y, t, h in titik:
            for k in range(rn.randint(2, 4)):
                hh, r = h * rn.uniform(.45, 1.1), rn.uniform(.012, .030); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=5, radius1=r, radius2=r * .55, depth=hh * .72); bmesh.ops.translate(bm, vec=(0, 0, hh * .36), verts=bm.verts); u = bm.verts.new((r * .2, 0, hh)); a = [q for q in bm.verts if q is not u and q.co.z > hh * .7]; a.sort(key=lambda q: math.atan2(q.co.y, q.co.x)); [bm.faces.new((a[i], a[(i + 1) % len(a)], u)) for i in range(len(a))]
                o = dari_bm("debu_es", bm, m, mulus=False); s.q.append((o, T((x + rn.uniform(-.03, .03), y + rn.uniform(-.03, .03), -.004)) @ R(rn.uniform(0, 360), "Z") @ R(rn.uniform(4, 34), "X"), t + rn.uniform(0, .09)))

    def perbarui(s, v):
        for o, M, t in s.q: u = muncul(v, t, .20); o.matrix_world = M @ Matrix.Diagonal((min(1, u * 1.3), min(1, u * 1.3), u, 1)); o.hide_render = u < .01


def gundukan(p, jari=(.6, .5), tinggi=.18, benih=0, nama="salju_gundukan"):
    """Tumpukan salju kecil di tanah atau di atas benda."""
    n, k = 26, 9; a = np.linspace(0, 2 * PI, n, endpoint=False); q = np.linspace(0, 1, k); P = []
    for u in q: g = [1 + .22 * noise.noise(V((math.cos(x) * 1.6 + benih * 3.1, math.sin(x) * 1.6, benih + u))) for x in a]; P.append([(jari[0] * u * c * h, jari[1] * u * s * h, tinggi * (1 - u ** 2) ** .8) for c, s, h in zip(np.cos(a), np.sin(a), g)])
    r = Rakit(); r.kisi(np.array(P), (1, 1, 1), 0, True); o, _ = r.jadi(nama, [bahan_salju()]); o.location = p; return o


def hamparan(x0, x1, y0, y1, z=0.0, tebal=.07, benih=1, lubang=(), bagi=.30, nama="salju_tanah"):
    """Lapisan salju di tanah yang bergelombang lembut. lubang: [(x, y, jari)] tempat saljunya menipis (jejak, jalan yang diinjak)."""
    nx, ny = int((x1 - x0) / bagi) + 1, int((y1 - y0) / bagi) + 1; X, Y = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny), indexing="ij"); H = np.array([[noise.noise(V((X[i, j] * .55 + benih * 5, Y[i, j] * .55, benih))) + .4 * noise.noise(V((X[i, j] * 1.9, Y[i, j] * 1.9, benih + 4))) for j in range(ny)] for i in range(nx)])
    Z = z + tebal * (1 + .28 * H)
    for x, y, r in lubang: Z -= (tebal * .75) * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (r * r))
    r = Rakit(); r.kisi(np.stack([X, Y, Z], -1), (1, 1, 1)); o, _ = r.jadi(nama, [bahan_salju()]); return o


def bertutup(awalan=("kotak",), bahan_nama="clay_roof", tebal=.15, benih=0):
    """Beri selimut salju pada semua atap genteng yang sudah ada di adegan."""
    bpy.context.view_layer.update(); L = [o for o in bpy.data.objects if o.type == "MESH" and o.name.startswith(awalan) and o.material_slots and o.material_slots[0].material and bahan_nama in o.material_slots[0].material.name]
    return [selimut(o, tebal, .06, benih + i, .22) for i, o in enumerate(L)]


# ------------------------------------------------------------ butir jatuh
class HujanSalju:
    """Butir salju yang turun sambil bergoyang. Satu jala gabungan; selalu mengisi kotak di sekitar kamera."""

    def __init__(s, kotak_=((-7, -4, 0), (7, 14, 7)), n=1300, laju=1.15, besar=(.008, .020), angin=(.35, .05), benih=5, dekat=1.5):
        g = np.random.default_rng(benih); s.a, s.l = np.array(kotak_[0], float), np.array(kotak_[1], float) - np.array(kotak_[0], float); s.n, s.v, s.w, s.dk = n, laju, angin, dekat; s.p, s.f, s.r = g.uniform(0, 1, (n, 3)), g.uniform(0, 6.28, (n, 3)), g.uniform(*besar, n)
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); bm.verts.ensure_lookup_table(); s.o8 = np.array([q.co[:] for q in bm.verts]); F = [tuple(q.index for q in f.verts) for f in bm.faces]; bm.free(); K = len(s.o8); me = bpy.data.meshes.new("butir"); me.from_pydata(np.zeros((n * K, 3)).tolist(), [], [tuple(K * i + k for k in f) for i in range(n) for f in F]); me.polygons.foreach_set("use_smooth", [True] * (n * len(F)))
        me.materials.append(bahan("salju-butir", "#FFFFFF", .8, Emission_Color="#EAF3FF", Emission_Strength=.55)); s.o = taut(bpy.data.objects.new("debu_salju", me)); s.o.visible_shadow = False

    def perbarui(s, v, mata=None, deras=1.0, laju=None):
        q = s.p.copy(); t = v; q[:, 2] -= (s.v if laju is None else laju) * t / s.l[2] * (.75 + .5 * s.f[:, 0] / 6.28); q[:, 0] += s.w[0] * t / s.l[0]; q[:, 1] += s.w[1] * t / s.l[1]; P = s.a + (q % 1.0) * s.l; P[:, 0] += .10 * np.sin(1.7 * t + s.f[:, 1]); P[:, 1] += .10 * np.sin(1.3 * t + s.f[:, 2]); r = s.r * (np.arange(s.n) < s.n * deras)
        if mata is not None: r = r * (np.linalg.norm(P - np.array(mata), axis=1) > s.dk)                       # jangan menempel di lensa
        s.o.data.vertices.foreach_set("co", (P[:, None] + s.o8[None] * r[:, None, None]).astype(np.float32).ravel()); s.o.data.update()


class Napas:
    """Kepulan napas dingin: tiap embusan keluar dari mulut, mengembang, lalu hilang."""

    def __init__(s, n=9, warna="#F4F9FF", alfa=.24, benih=1):
        g = np.random.default_rng(benih); s.f = g.uniform(-1, 1, (n, 4)); m = 26; a = np.linspace(0, 2 * PI, m, endpoint=False); ring = (0, .25, .5, .75, 1.0); X = [(0, 0, 0)] + [(k * c, k * d, 0) for k in ring[1:] for c, d in zip(np.cos(a), np.sin(a))]
        muka = [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)] + [(1 + j * m + i, 1 + (j + 1) * m + i, 1 + (j + 1) * m + (i + 1) % m, 1 + j * m + (i + 1) % m) for j in range(3) for i in range(m)]; s.C = np.array([(*hx(warna), alfa * math.exp(-3.2 * k * k) * (1 - k) ** .5) for k in [0] + [k for k in ring[1:] for _ in range(m)]], np.float32); s.o = []
        for i in range(n): me = bpy.data.meshes.new("napas"); me.from_pydata([tuple(map(float, x)) for x in X], [], muka); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); o = taut(bpy.data.objects.new("asap_napas", me)); o.visible_shadow = False; s.o.append(o)

    def perbarui(s, v, mulut, arah, mata, saat, lama=1.25, kuat=1.0):
        """saat: daftar detik embusan. mulut dan arah: titik dan vektor dunia."""
        t0 = max([t for t in saat if t <= v], default=None); u = 9 if t0 is None else (v - t0) / lama; ar = V(arah).normalized(); sp = ar.cross(V((0, 0, 1))).normalized()
        for i, (o, f) in enumerate(zip(s.o, s.f)):
            k = u * 1.15 - .05 * i; o.hide_render = not 0 < k < 1
            if o.hide_render: continue
            j = 1 - math.exp(-2.6 * k); x = V(mulut) + ar * (.05 + .42 * j * (1 + .25 * f[0])) + sp * (.13 * f[1] * j) + V((0, 0, .07 * f[2] * j + .10 * k * k)); r = .035 + .17 * j * (1 + .3 * f[3]); o.matrix_world = T(x) @ (V(mata) - x).to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((r, r, 1, 1))
            C = s.C.copy(); C[:, 3] *= kuat * min(1, k * 9) * (1 - k) ** 1.3; o.data.color_attributes["warna"].data.foreach_set("color", C.ravel()); o.data.update()


# ------------------------------------------------------------ embun beku yang merambat
def bahan_embun(nama, pusat, warna="#E8F5FF", skala=7.0):
    """Kristal es bercabang yang merambat dari satu titik dunia. Kembalikan (bahan, fungsi jari-jari)."""
    m = bpy.data.materials.new(nama); nt = m.node_tree or (setattr(m, "use_nodes", True) or m.node_tree); nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    o, b, tr, mx, g, sb, ln, jr, nz, v1, v2, mt, ad, cl, pw, br = (N("ShaderNode" + x) for x in ("OutputMaterial", "BsdfPrincipled", "BsdfTransparent", "MixShader", "NewGeometry", "VectorMath", "VectorMath", "Value", "TexNoise", "TexVoronoi", "TexVoronoi", "Math", "Math", "MapRange", "Math", "Math"))
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value, b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = (*hx(warna), 1), .25, (*hx("#BFE4FF"), 1), .45
    sb.operation = "SUBTRACT"; sb.inputs[1].default_value = pusat; L(g.outputs["Position"], sb.inputs[0]); ln.operation = "LENGTH"; L(sb.outputs[0], ln.inputs[0]); nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 2.4, 5; L(g.outputs["Position"], nz.inputs["Vector"])
    for q, sk in ((v1, skala), (v2, skala * 3.1)): q.feature = "DISTANCE_TO_EDGE"; q.inputs["Scale"].default_value = sk; L(g.outputs["Position"], q.inputs["Vector"])
    jr.outputs[0].default_value = 0; jr.name = "jari"; mt.operation = "MULTIPLY_ADD"; mt.inputs[1].default_value = -.55; L(nz.outputs[0], mt.inputs[0]); L(ln.outputs["Value"], mt.inputs[2])           # jarak yang tepinya bergerigi
    ad.operation = "SUBTRACT"; L(jr.outputs[0], ad.inputs[0]); L(mt.outputs[0], ad.inputs[1]); cl.inputs["From Min"].default_value, cl.inputs["From Max"].default_value = .26, .62; L(ad.outputs[0], cl.inputs["Value"])
    pw.operation = "SUBTRACT"; pw.use_clamp = True; pw.inputs[0].default_value = 1.0; br.operation = "MULTIPLY"; br.inputs[1].default_value = 9.0; mn = N("ShaderNodeMath"); mn.operation = "MINIMUM"; L(v1.outputs["Distance"], mn.inputs[0]); L(v2.outputs["Distance"], mn.inputs[1]); L(mn.outputs[0], br.inputs[0]); L(br.outputs[0], pw.inputs[1])  # garis kristal
    q = N("ShaderNodeMath"); q.operation = "MULTIPLY_ADD"; q.inputs[1].default_value, q.inputs[2].default_value = .80, .16; L(pw.outputs[0], q.inputs[0]); al = N("ShaderNodeMath"); al.operation = "MULTIPLY"; al.use_clamp = True; L(q.outputs[0], al.inputs[0]); L(cl.outputs[0], al.inputs[1])
    tp = N("ShaderNodeMapRange"); tp.inputs["From Min"].default_value, tp.inputs["From Max"].default_value, tp.inputs["To Min"].default_value, tp.inputs["To Max"].default_value = .30, .85, 2.6, .30; L(ad.outputs[0], tp.inputs["Value"]); L(tp.outputs[0], b.inputs["Emission Strength"])
    L(al.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(b.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"
    return m, lambda r: setattr(jr.outputs[0], "default_value", r)


def ringankan(o, sisa=.14, blok=60):
    """Buang sebagian besar daun pohon foto yang sangat berat (lihat catatan di pembuka malam-tahun-baru)."""
    a = o.data; n, m = len(a.polygons), len(a.loops); ls, lt, mi, vi = (np.empty(k, np.int32) for k in (n, n, n, m)); a.polygons.foreach_get("loop_start", ls); a.polygons.foreach_get("loop_total", lt); a.polygons.foreach_get("material_index", mi); a.loops.foreach_get("vertex_index", vi); co = np.empty(len(a.vertices) * 3, np.float32); a.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    acak = np.random.default_rng(3).random(len(co) // blok + 2); ps = np.nonzero(acak[vi[ls] // blok] < sisa)[0]; lt2 = lt[ps]; ls2 = np.concatenate([[0], np.cumsum(lt2)[:-1]]).astype(np.int32); ambil = np.repeat(ls[ps], lt2) + (np.arange(lt2.sum()) - np.repeat(ls2, lt2)); pakai, baru = np.unique(vi[ambil], return_inverse=True)
    b = bpy.data.meshes.new(a.name + "-ringan"); b.vertices.add(len(pakai)); b.vertices.foreach_set("co", co[pakai].ravel()); b.loops.add(len(ambil)); b.loops.foreach_set("vertex_index", baru.astype(np.int32).ravel()); b.polygons.add(len(ps)); b.polygons.foreach_set("loop_start", ls2); b.polygons.foreach_set("material_index", mi[ps]); b.polygons.foreach_set("use_smooth", np.ones(len(ps), bool))
    for u in a.uv_layers: x = np.empty(m * 2, np.float32); u.data.foreach_get("uv", x); b.uv_layers.new(name=u.name).data.foreach_set("uv", x.reshape(-1, 2)[ambil].ravel())
    for q in a.materials: b.materials.append(q)
    b.update(); b.validate(); o.data = b


def pohon_mangga(p, tinggi=4.7, putar=30, benih=2, buah=16, salju_=True):
    """Pohon mangga rimbun buatan sendiri: tajuk bulat berlapis daun panjang, buah bertangkai, dan salju di puncak tiap gumpal."""
    rn = random.Random(benih); ac = np.random.default_rng(benih); g = kosong("pohon"); g.location = p; g.rotation_euler.z = math.radians(putar); k = tinggi / 4.7; KU = bahan("kulit-mangga", "#6B4C34", .95, "#4A3222", 9, .5); batang = [((0, 0, -.1), (.05, .02, 1.0), .17, .13), ((.05, .02, .95), (.0, .05, 1.75), .13, .10)]; gp = []
    for i in range(7): w = 2 * PI * i / 7 + rn.uniform(-.2, .2); r, z = rn.uniform(.75, 1.05), rn.uniform(2.45, 3.05); u = (r * math.cos(w), r * math.sin(w), z); batang.append(((.0, .05, 1.65), u, .085, .03)); gp.append((V(u), rn.uniform(.68, .86)))
    batang.append(((.0, .05, 1.7), (0, 0, 3.3), .09, .03)); gp += [(V((0, 0, 3.55)), .92), (V((.35, -.3, 3.95)), .60), (V((-.4, .3, 3.85)), .62)]
    for a, b, r, r2 in batang: tabung(V(a) * k, V(b) * k, r * k, KU, g, 12, r2=r2 * k).name = "pohon_batang"
    L = np.array([(0, 0, 0), (-.030, .07, .006), (.030, .07, .006), (-.036, .16, 0), (.036, .16, 0), (-.018, .25, -.02), (.018, .25, -.02), (0, .31, -.045)]) * k * 1.15; F = [(0, 2, 1), (1, 2, 4, 3), (3, 4, 6, 5), (5, 6, 7)]; vs, fs, mt = [], [], []
    for c, r in gp:
        n = int(420 * (r / .8) ** 2); d = ac.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; q = np.array(c) + d * r * ac.uniform(.80, 1.04, (n, 1)) * (1, 1, .82)
        for i in range(n):
            if any((V(q[i]) - c2).length < r2 * .72 for c2, r2 in gp): continue
            y = V((d[i][0], d[i][1], d[i][2] * .3 - .75 + ac.uniform(-.3, .3))).normalized(); z = V(d[i]); x = y.cross(z).normalized(); z = x.cross(y); M = np.array([x, y, z]); o = len(vs) * 8; vs.append(L @ M + q[i] * k); fs += [tuple(o + j for j in f) for f in F]; mt += [int(ac.integers(0, 3))] * 4
    me = bpy.data.meshes.new("daun-mangga"); me.from_pydata(np.concatenate(vs).tolist(), [], fs); [me.materials.append(bahan(n, w, .5, Coat_Weight=.25)) for n, w in (("daun-mangga-a", "#2F6B36"), ("daun-mangga-b", "#3F7F3B"), ("daun-mangga-c", "#265A33"))]; me.polygons.foreach_set("material_index", mt); me.polygons.foreach_set("use_smooth", [True] * len(fs)); d = bpy.data.objects.new("pohon_daun", me); bpy.context.scene.collection.objects.link(d); d.parent = g
    ISI = bahan("isi-mangga", "#1F4A2C", 1.0)
    for c, r in gp:
        bola(c * k, r * .80 * k, ISI, (1, 1, .82), seg=20, induk=g).name = "pohon_isi"
        if salju_:
            q = bola((c + V((0, 0, r * .30))) * k, r * .93 * k, bahan_salju(), (1, 1, .62), seg=40, induk=g); q.name = "salju_pohon"
            for x in q.data.vertices:                                                                      # tepi salju bergelombang, bagian bawah masuk ke dalam daun
                h = noise.noise(x.co * 4.5 / k + c * 3); x.co *= 1 + .10 * h
                if x.co.z < .10 * k + .16 * k * h: x.co.x *= .80; x.co.y *= .80
    m = bahan("mangga", "#F0B63A", .42, "#8CB043", 5, Coat_Weight=.35)
    for i in range(buah):
        c, r = gp[i % 7]; w = math.atan2(c.y, c.x) + rn.uniform(-.7, .7); q = (c + V((math.cos(w) * r * .62, math.sin(w) * r * .62, -r * rn.uniform(.82, 1.05)))) * k; tabung(q + V((0, 0, .34)) * k, q, .007 * k, bahan("tangkai", "#5B4A2C", .8), g, 6).name = "pohon_tangkai"; bola(q - V((0, 0, .095)) * k, .092 * k, m, (.86, .8, 1.18), seg=20, induk=g).name = "pohon_mangga"
        if salju_: bola(q - V((0, 0, .015)) * k, .072 * k, bahan_salju(), (1.05, 1, .50), seg=16, induk=g).name = "salju_mangga"
    return g


def jejak(titik, z=.088, langkah=.34, nama="salju_jejak"):
    """Bekas sandal di salju sepanjang garis patah."""
    m = bahan("bekas-salju", "#A9BDD3", .9); i = 0
    for a, b in zip(titik, titik[1:]):
        a, b = V((*a, z)), V((*b, z)); n = max(1, int((b - a).length / langkah)); d = (b - a).normalized(); s = V((-d.y, d.x, 0))
        for j in range(n): o = bola((0, 0, 0), .10, m, (.55, 1.15, .06), seg=16); o.matrix_world = T(a.lerp(b, j / n) + s * (.09 if i % 2 else -.09)) @ R(math.degrees(math.atan2(d.y, d.x)) - 90, "Z") @ Matrix.Diagonal((.55, 1.15, .06, 1)); o.name = nama; i += 1


# ------------------------------------------------------------ gerak kamera panjang
class Lintasan:
    """Kurva mulus lewat titik (detik, nilai[, laju])."""

    def __init__(s, *q):
        s.t = np.array([a[0] for a in q], float); s.p = np.array([np.atleast_1d(np.array(a[1], float)) for a in q]); h = np.diff(s.t); d = np.diff(s.p, axis=0) / h[:, None]
        s.m = np.zeros_like(s.p); x = d[:-1] * d[1:]; s.m[1:-1] = np.where(x > 0, 2 * x / np.where(np.abs(d[:-1] + d[1:]) < 1e-9, 1, d[:-1] + d[1:]), 0)  # tidak pernah melewati titiknya
        for i, a in enumerate(q):
            if len(a) > 2: s.m[i] = np.atleast_1d(np.array(a[2], float))

    def __call__(s, v):
        i = int(np.clip(np.searchsorted(s.t, v, "right") - 1, 0, len(s.t) - 2)); h = s.t[i + 1] - s.t[i]; u = min(1.0, max(0.0, (v - s.t[i]) / h))
        r = (2 * u ** 3 - 3 * u * u + 1) * s.p[i] + (u ** 3 - 2 * u * u + u) * h * s.m[i] + (3 * u * u - 2 * u ** 3) * s.p[i + 1] + (u ** 3 - u * u) * h * s.m[i + 1]
        return float(r[0]) if len(r) == 1 else V(r.tolist())

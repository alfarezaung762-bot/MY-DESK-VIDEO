"""Alam: tanah, air, ombak, tumbuhan, karang, laut lepas, dan perahu."""
from makhluk import *


# ================================================================ sebaran (Geometry Nodes)
def sebar(alas, contoh, padat, putar=((-0.2, -0.2, 0), (0.2, 0.2, 6.28)), skala=(0.6, 1.5), syarat=(), benih=0):
    """Menyebar benda contoh di permukaan alas. syarat: [(sumbu 0/1/2, '>' atau '<', nilai), ...] di ruang alas."""
    ng = bpy.data.node_groups.new("sebar", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = ng.nodes.new, ng.links.new
    aktif = lambda k: [s for s in k if s.enabled]
    gi, go, dp = N("NodeGroupInput"), N("NodeGroupOutput"), N("GeometryNodeDistributePointsOnFaces")
    dp.inputs["Density"].default_value, dp.inputs["Seed"].default_value = padat, benih
    pos, sx = N("GeometryNodeInputPosition"), N("ShaderNodeSeparateXYZ")
    L(pos.outputs[0], sx.inputs[0])
    pilih = None
    for sumbu, tanda, nilai in syarat:
        c = N("FunctionNodeCompare")
        c.data_type, c.operation = "FLOAT", "GREATER_THAN" if tanda == ">" else "LESS_THAN"
        a = aktif(c.inputs)
        a[1].default_value = nilai
        L(sx.outputs[sumbu], a[0])
        if pilih is None:
            pilih = c.outputs[0]
        else:
            b = N("FunctionNodeBooleanMath")
            b.operation = "AND"
            L(pilih, b.inputs[0])
            L(c.outputs[0], b.inputs[1])
            pilih = b.outputs[0]
    if pilih is not None:
        L(pilih, dp.inputs["Selection"])
    ob = N("GeometryNodeObjectInfo")
    ob.inputs["Object"].default_value = contoh
    ob.inputs["As Instance"].default_value = True
    iop, jn = N("GeometryNodeInstanceOnPoints"), N("GeometryNodeJoinGeometry")
    rv, rs = N("FunctionNodeRandomValue"), N("FunctionNodeRandomValue")
    rv.data_type, rs.data_type = "FLOAT_VECTOR", "FLOAT"
    aktif(rv.inputs)[0].default_value, aktif(rv.inputs)[1].default_value = putar
    aktif(rs.inputs)[0].default_value, aktif(rs.inputs)[1].default_value = skala
    L(gi.outputs[0], dp.inputs["Mesh"])
    L(dp.outputs["Points"], iop.inputs["Points"])
    L(ob.outputs["Geometry"], iop.inputs["Instance"])
    L(aktif(rv.outputs)[0], iop.inputs["Rotation"])
    L(aktif(rs.outputs)[0], iop.inputs["Scale"])
    L(iop.outputs[0], jn.inputs[0])
    L(gi.outputs[0], jn.inputs[0])
    L(jn.outputs[0], go.inputs[0])
    alas.modifiers.new("sebar", "NODES").node_group = ng
    return ng


def bahan_acak(nama, w1, w2, kasar=0.6):
    """Warna berbeda untuk tiap salinan yang disebar."""
    m = bahan(nama, w1, kasar)
    nt = m.node_tree
    oi, rp = nt.nodes.new("ShaderNodeObjectInfo"), nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*hx(w1), 1), (*hx(w2), 1)
    nt.links.new(oi.outputs["Random"], rp.inputs[0])
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    return m


def rumpun(m, n=11, tinggi=(0.09, 0.2), lebar=(0.005, 0.009), rebah=0.55, jari=0.05):
    bm = bmesh.new()
    for _ in range(n):
        a, l, w = random.uniform(0, 6.28), random.uniform(*tinggi), random.uniform(*lebar)
        o, d, s = V((random.uniform(-jari, jari), random.uniform(-jari, jari), 0)), V((math.cos(a), math.sin(a), 0)), V((-math.sin(a), math.cos(a), 0))
        prev = None
        for k in range(6):
            t = k / 5
            c, ww = o + d * (l * rebah * t * t) + V((0, 0, l * t * (1 - 0.18 * t))), w * (1 - t * 0.95)
            cur = (bm.verts.new(c - s * ww), bm.verts.new(c + s * ww))
            if prev:
                bm.faces.new((prev[0], prev[1], cur[1], cur[0]))
            prev = cur
    return dari_bm("rumpun", bm, m, T((0, -900, 0)))


def lahan(fungsi, x=(-15, 15), y=(-8, 26), nx=150, ny=190, m=None):
    r = Rakit()
    X, Y = np.meshgrid(np.linspace(*x, nx + 1), np.linspace(*y, ny + 1))
    Z = np.array([[fungsi(a, b) for a, b in zip(p, q)] for p, q in zip(X, Y)])
    r.kisi(np.stack([X, Y, Z], -1), (1, 1, 1))
    return r.jadi("lahan", [m])[0]


def bahan_tinggi(nama, w_bawah, w_atas, z0, z1, kasar=0.95):
    """Warna tanah menurut ketinggian (misalnya lumpur di bawah, rumput di atas)."""
    m = bahan(nama, w_atas, kasar)
    nt = m.node_tree
    geo, sep, mr, rp = (nt.nodes.new(x) for x in ("ShaderNodeNewGeometry", "ShaderNodeSeparateXYZ", "ShaderNodeMapRange", "ShaderNodeValToRGB"))
    mr.inputs[1].default_value, mr.inputs[2].default_value = z0, z1
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*hx(w_bawah), 1), (*hx(w_atas), 1)
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nt.links.new(sep.outputs[2], mr.inputs[0])
    nt.links.new(mr.outputs[0], rp.inputs[0])
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    return m


# ================================================================ tumbuhan
_CONTOH = {}


def gerombol_daun():
    if "daun" not in _CONTOH:
        bm = bmesh.new()
        for _ in range(7):
            M = T([random.uniform(-0.09, 0.09) for _ in range(3)]) @ Matrix.Rotation(random.uniform(0, 6.28), 4, "Z") @ Matrix.Rotation(random.uniform(-1.1, 1.1), 4, "X")
            bm.faces.new([bm.verts.new(M @ V(p)) for p in ((0, 0, 0), (0.035, 0.05, 0.012), (0.03, 0.11, 0.01), (0, 0.16, 0), (-0.03, 0.11, 0.01), (-0.035, 0.05, 0.012))])
        _CONTOH["daun"] = dari_bm("gerombol", bm, bahan_acak("daunan", "#2F6B2A", "#8DBB45"), T((0, -900, 0)), False)
    return _CONTOH["daun"]


def pohon(p, s, padat=70):
    x, y, z = p
    kapsul((x, y, z - 0.2), (x + 0.1, y, z + 1.7 * s), 0.13 * s, 0.08 * s, bahan("batang", "#7A6040", 0.9, "#5B452C", 10, 0.6))
    for _ in range(7):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=4, radius=random.uniform(0.6, 0.95) * s)
        k = random.random() * 50
        for v in bm.verts:
            v.co *= 1 + 0.22 * noise.noise(v.co * 2.6 / s + V((k, 0, 0))) + 0.1 * noise.noise(v.co * 8 / s + V((0, k, 0)))
        o = dari_bm("tajuk", bm, bahan("tajuk", "#3C7F33", 0.7, "#5FA244", 3, 0.6), T((x + random.uniform(-0.8, 0.8) * s, y + random.uniform(-0.5, 0.5) * s, z + random.uniform(1.8, 2.9) * s)))
        sebar(o, gerombol_daun(), padat, ((0, 0, 0), (6.28, 6.28, 6.28)), (0.6, 1.5), benih=random.randint(0, 999))


def pisang(p, s):
    x, y, z = p
    kapsul((x, y, z - 0.1), (x + 0.05 * s, y, z + 1.3 * s), 0.12 * s, 0.07 * s, bahan("bp", "#8FA651", 0.6, "#B9A25C", 6, 0.2))
    m = bahan("daun-pisang", "#4E9A34", 0.45, "#6DB843", 4, 0.1)
    for i in range(8):
        a, pj, lk, w0 = i * 0.785 + random.uniform(-0.25, 0.25), random.uniform(1.2, 1.7) * s, random.uniform(0.6, 1.1), 0.2 * s
        d, n = V((math.cos(a), math.sin(a), 0)), V((-math.sin(a), math.cos(a), 0))
        r, P = Rakit(), []
        for k in range(22):
            t = k / 21
            c = V((x + 0.05 * s, y, z + 1.25 * s)) + d * (pj * 0.75 * t) + V((0, 0, pj * (0.95 * t - lk * t * t)))
            w = w0 * math.sin(PI * min(1, 0.06 + t * 0.94)) ** 0.6 * (0.15 if t < 0.12 else 1) * (1 - 0.1 * (k % 3 == 0))
            P.append([c - n * w + V((0, 0, w * 0.35)), c, c + n * w + V((0, 0, w * 0.35))])
        r.kisi(np.array(P), (1, 1, 1))
        r.jadi("daun", [m])


def kelapa(p, tinggi=6.0, condong=(1.2, 0.0), s=1.0):
    x, y, z = p
    q = [(x + condong[0] * (i / 20) ** 1.8, y + condong[1] * (i / 20) ** 1.8, z - 0.3 + tinggi * i / 20) for i in range(21)]
    bt = tali(q, 0.17 * s, bahan("batang-kelapa", "#A38A68", 0.9, "#7E6748", 2, 0.8, (1, 1, 7)), 0.6)
    pc = V(q[-1])
    r, m = Rakit(), bahan("daun-kelapa", "#3F8A34", 0.5, "#79B347", 2.5, 0.1)
    for i in range(17):
        a, naik, pj = i * 2.4 + random.uniform(-0.2, 0.2), random.uniform(0.15, 0.95), random.uniform(2.1, 2.9) * s
        d, n = V((math.cos(a), math.sin(a), 0)), V((-math.sin(a), math.cos(a), 0))
        tulang = [pc + d * (pj * u * (1 - 0.12 * u)) + V((0, 0, pj * (naik * u - (0.75 + naik * 0.55) * u * u))) for u in (k / 22 for k in range(23))]
        r.pipa(tulang, 0.022 * s, (1, 1, 1), 0, 5, 0.006 * s)
        for k in range(2, 23):
            u = k / 22
            for sisi in (-1, 1):
                l = 0.62 * s * math.sin(PI * min(1, 0.1 + u * 0.88)) ** 0.7
                a0 = tulang[k]
                ujung = a0 + n * (sisi * l * 0.8) + d * (l * 0.42) - V((0, 0, l * 0.5))
                w = d * 0.035 * s
                r.kisi(np.array([[a0 - w, a0 + w], [(a0 + ujung) / 2 - w * 0.9 + V((0, 0, .05 * s)), (a0 + ujung) / 2 + w * 0.9 + V((0, 0, .05 * s))], [ujung, ujung + w * 0.12]]), (1, 1, 1))
    r.jadi("pelepah", [m])[0].visible_shadow = bt.visible_shadow = False
    for i in range(5):
        bola(pc + V((0.16 * math.cos(i * 1.3), 0.16 * math.sin(i * 1.3), -0.17)), 0.13 * s, bahan("butir", "#7F9A3C", 0.5), (1, 1, 1.15), seg=14)


def batu(p, r, w=("#8C8B84", "#6B6A64"), pipih=0.7):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=4, radius=r)
    k = random.random() * 90
    for v in bm.verts:
        v.co *= 1 + 0.35 * noise.noise(v.co * (1.4 / r) + V((k, 0, 0))) + 0.1 * noise.noise(v.co * (4.5 / r) + V((0, k, 0)))
        v.co.z *= pipih
    return dari_bm("batu", bm, bahan("batu" + w[0], w[0], 0.9, w[1], 5, 0.7), T(p) @ Matrix.Rotation(random.uniform(0, 6), 4, "Z"))


def teratai(p, r, putar=0.0, induk=None):
    m = bahan("teratai", "#3E8F45", 0.35, "#6FB65A", 5, 0.12, Coat_Weight=0.4)
    k = Rakit()
    a = np.linspace(0.2, 2 * PI - 0.2, 40)
    k.kisi(np.stack([np.stack([q * r * np.cos(a), q * r * np.sin(a), 0.012 + 0.03 * r * q ** 6 + 0.006 * np.sin(a * 9) * q], -1) for q in (0.02, 0.35, 0.7, 0.92, 1.0)]), (1, 1, 1))
    o, _ = k.jadi("teratai", [m], induk)
    o.location, o.rotation_euler = p, (0, 0, putar)
    return o


def bunga_teratai(p, s=0.12):
    m, k = bahan("bunga", "#F29AC0", 0.5, "#FBD6E5", 3, 0), Rakit()
    for lap, (n, buka, pj) in enumerate(((9, 1.0, 1.0), (8, 0.62, 0.92), (6, 0.3, 0.8))):
        for i in range(n):
            a = 2 * PI * (i + lap * 0.5) / n
            d, t = np.array([math.cos(a), math.sin(a), 0]), np.array([-math.sin(a), math.cos(a), 0])
            P = []
            for u in np.linspace(0, 1, 7):
                c = d * buka * u * pj + np.array([0, 0, (1 - buka * 0.72) * u * pj + 0.12 * u * u])
                w = 0.24 * math.sin(PI * min(1, 0.12 + u * 0.86)) ** 0.8
                P.append([c - t * w + [0, 0, w * .3], c, c + t * w + [0, 0, w * .3]])
            k.kisi(np.array(P) * s, (1, 1, 1))
    k.bulat((0, 0, 0.22 * s), 0.17 * s, (1, 1, 1), 1)
    o, _ = k.jadi("bunga", [m, bahan("sari", "#F6C945", 0.6)])
    o.location = p


# ================================================================ air
def bahan_air(nama="air", warna="#1F7F7A", riak=0.35, skala=1.6, kasar=0.06, regang=(1, 2.4, 1)):
    """Air dengan riak yang bisa digerakkan: atur_riak(m, t)."""
    m = bahan(nama, warna, kasar, None, skala, riak, regang, IOR=1.33, Specular_IOR_Level=0.9)
    mp = next(n for n in m.node_tree.nodes if n.type == "MAPPING")
    m["peta"] = mp.name
    return m


def atur_riak(m, t, laju=(0.05, 0.16, 0.12)):
    m.node_tree.nodes[m["peta"]].inputs["Location"].default_value = [t * v for v in laju]


def permukaan(z, ukuran, m, p=(0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=ukuran)
    return dari_bm("air", bm, m, T((p[0], p[1], z)))


class Ombak:
    """Laut di tepi pantai. y = 0 garis air, y besar = ke tengah laut. Ombak pecah di sekitar y = PECAH."""
    PECAH = 7.5

    def __init__(s, x=(-13, 13), jauh=160, laju=1.35, tinggi=1.0):
        s.laju, s.tinggi = laju, tinggi
        y = np.concatenate([np.linspace(-3.5, 16, 190), 16 + (jauh - 16) * np.linspace(0, 1, 70)[1:] ** 2.2])
        xs = np.linspace(-1, 1, 110)
        s.Y = np.repeat(y[:, None], len(xs), 1)
        s.X = xs[None] * (x[1] + np.clip(y, 0, None)[:, None] * 0.75)
        k = 2 * PI / np.interp(y, [-3, 1, 8, 30, jauh], [3.2, 3.6, 5.5, 10, 16])
        s.fase = np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(y))])[:, None]
        s.A = np.interp(y, [-3, 0, 2, 6, 7.5, 10, 20, 60, jauh], [.03, .06, .16, .3, .42, .3, .17, .1, .05])[:, None] * tinggi
        s.acak = np.array([[noise.noise((a * .16, b * .1, 0)) for a, b in zip(p, q)] for p, q in zip(s.X, s.Y)])
        s.busa = np.array([[noise.noise((a * 1.7, b * 2.3, 1)) + .5 * noise.noise((a * 4.1, b * 5, 2)) for a, b in zip(p, q)] for p, q in zip(s.X, s.Y)])
        s.dangkal = np.clip(s.Y / 11, 0, 1) ** 0.8
        m = bahan("laut-tepi", kasar=0.08, titik=True, benjol=0.18, skala=1.3, IOR=1.33, Specular_IOR_Level=0.7)
        nt = m.node_tree
        a, b = next(n for n in nt.nodes if n.type == "ATTRIBUTE"), next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs[3].default_value, mr.inputs[4].default_value = 0.07, 0.75
        nt.links.new(a.outputs["Alpha"], mr.inputs[0])
        nt.links.new(mr.outputs[0], b.inputs["Roughness"])
        s.m = m
        m["peta"] = next(n for n in nt.nodes if n.type == "MAPPING").name
        r = Rakit()
        r.kisi(np.stack([s.X, s.Y, 0 * s.X], -1), (0, 0, 0))
        s.o, _ = r.jadi("ombak", [m])

    def puncak(s, y, t, geser=0.0):
        p = np.interp(y, s.Y[:, 0], s.fase[:, 0]) + s.laju * t * 2.2 + geser
        return p

    def tinggi_di(s, x, y, t):
        i = int(np.argmin(np.abs(s.Y[:, 0] - y)))
        p = s.fase[i, 0] + s.laju * t * 2.2 + 2.2 * noise.noise((x * .16, y * .1, 0))
        return float(s.A[i, 0] * (math.exp(1.7 * (math.cos(p) - 1)) * 1.35 - 0.35))

    def perbarui(s, t):
        p = s.fase + s.laju * t * 2.2 + s.acak * 2.2
        S = np.exp(1.7 * (np.cos(p) - 1)) * 1.35 - 0.35
        z = s.A * S + 0.05 * np.sin(s.laju * t * 1.1) * (s.Y < 3)
        z += 0.02 * np.sin(s.X * 2.1 + t * 1.7) * np.clip(s.Y / 4, 0, 1)
        geser_titik(s.o, np.stack([s.X, s.Y, z], -1).reshape(-1, 3))
        u = np.mod(p, 2 * PI) / (2 * PI)  # 0 tepat setelah puncak lewat
        zona = np.interp(s.Y, [-2, 0, 6.5, 8.5, 11], [1, 1, 1, .7, 0])
        b = np.clip((np.exp(-u * 4.2) + np.clip(S - .55, 0, 1) * 1.6) * zona * 1.25 + s.busa * .55 - .32, 0, 1)
        b = np.maximum(b, np.clip(1 - np.abs(s.Y + .15) / .5, 0, 1) * np.clip(.5 + s.busa, 0, 1) * .8)
        pantai, tengah, dalam = (np.array(hx(w)) for w in ("#8FCFC0", "#1F9DA8", "#0F5E88"))
        d = s.dangkal[..., None]
        w = np.where(d < .5, pantai + (tengah - pantai) * d * 2, tengah + (dalam - tengah) * (d * 2 - 1))
        w = w * (1 + .3 * np.clip(S, 0, 1)[..., None]) * (1 - b[..., None]) + np.array([.93, .97, .98]) * b[..., None]
        s.o.data.color_attributes["warna"].data.foreach_set("color", np.concatenate([w, b[..., None]], -1).astype(np.float32).ravel())
        atur_riak(s.m, t, (0.1, 0.5, 0.2))


def laut_lepas(ukuran=60, ulang=3, warna="#0E5A7C", ombak=0.9, angin=9, rinci=11):
    """Laut terbuka dari Ocean modifier. Kembalikan fungsi perbarui(t)."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1)
    m = bahan("laut", warna, 0.07, None, 0.9, 0.22, IOR=1.33, Specular_IOR_Level=0.8)
    m["peta"] = next(n for n in m.node_tree.nodes if n.type == "MAPPING").name
    o = dari_bm("laut", bm, m)
    d = o.modifiers.new("laut", "OCEAN")
    d.geometry_mode, d.resolution, d.viewport_resolution = "GENERATE", rinci, rinci
    d.spatial_size, d.size, d.repeat_x, d.repeat_y = ukuran, 1.0, ulang, ulang
    d.wave_scale, d.wind_velocity, d.choppiness, d.wave_alignment, d.depth, d.random_seed = ombak, angin, 1.1, 0.35, 200, 3

    def perbarui(t):
        d.time = 2 + t * 0.85
        atur_riak(m, t, (0.12, 0.3, 0.2))
    return perbarui


# ================================================================ bawah air
def dunia_air(atas="#5FC4D6", bawah="#0B4F6E", rapat=0.05, warna="#2BA0BC", kuat=1.0, sinar=5.0, akhir=40):
    langit(atas, bawah, None, kuat)
    s = matahari(sinar, "#DFF7FF", (24, 12, 20), 2)
    kabut_air(warna, rapat, akhir)
    bpy.context.scene["pantulan"], bpy.context.scene["terang"] = False, 0.05
    return s


def bahan_dasar_laut(nama, w1, w2, kaustik=0.9):
    """Pasir bawah air dengan jaring cahaya yang bergerak: atur_kaustik(m, t)."""
    m = bahan(nama, w1, 0.95, w2, 3, 0.5)
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    geo, vo, rp = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeTexVoronoi"), nt.nodes.new("ShaderNodeValToRGB")
    vo.voronoi_dimensions, vo.feature = "4D", "DISTANCE_TO_EDGE"
    vo.inputs["Scale"].default_value = 1.5
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (kaustik,) * 3 + (1,), (0, 0, 0, 1)
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.0, 0.11
    nt.links.new(geo.outputs["Position"], vo.inputs["Vector"])
    nt.links.new(vo.outputs[0], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.55
    m["kaustik"] = vo.name
    return m


def atur_kaustik(m, t):
    m.node_tree.nodes[m["kaustik"]].inputs["W"].default_value = t * 0.7


def berkas_sinar(n=7, lebar=6, tinggi=9, y=(2, 9), kuat=0.11, benih=3):
    """Tiang cahaya dari permukaan."""
    g, hasil = np.random.default_rng(benih), []
    for i in range(n):
        m = bahan_nyala(f"sinar{i}", "#CFF6FF", 1.0, kuat)
        r = Rakit()
        w0, w1, x = g.uniform(.12, .4), g.uniform(.5, 1.3), g.uniform(-lebar, lebar)
        r.kisi(np.array([[(-w0, 0, 0), (w0, 0, 0)], [(-w1 - .9, 0, -tinggi), (w1 - .9, 0, -tinggi)]]), (1, 1, 1))
        o, _ = r.jadi("sinar", [m])
        o.location = (x, g.uniform(*y), tinggi * 0.55)
        hasil.append((o, m, g.uniform(0, 6), kuat * g.uniform(.5, 1.2)))

    def perbarui(t):
        for o, m, f, a in hasil:
            atur_alfa(m, a * (0.65 + 0.35 * math.sin(t * 1.1 + f)))
    return perbarui


def karang_cabang(p, s, warna, n=16):
    r, c = Rakit(), np.array(hx(warna))
    for i in range(n):
        a, m = random.uniform(0, 6.28), random.uniform(0.25, 1)
        q = [np.array([0, 0, 0.0])]
        d = np.array([math.cos(a) * m * .7, math.sin(a) * m * .7, 1.0])
        for _ in range(5):
            d = d + np.random.normal(0, .22, 3)
            q.append(q[-1] + d / np.linalg.norm(d) * .2)
        r.pipa(q, .055, c, 0, 8, .034)
        r.bulat(q[-1], .042, c * .4 + .6, 0, n=7)
        k = q[2] + np.array([math.cos(a + 1.4), math.sin(a + 1.4), .8]) * .22
        r.pipa([q[2], (q[2] + k) / 2 + [0, 0, .02], k], .04, c, 0, 7, .026)
        r.bulat(k, .034, c * .4 + .6, 0, n=7)
    o, _ = r.jadi("karang", [bahan("karang", kasar=.7, titik=True)])
    o.matrix_world = T(p) @ Matrix.Scale(s, 4)
    return o


def karang_otak(p, r, w1, w2):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=26, radius=r)
    return dari_bm("otak", bm, bahan("otak" + w1, w1, .85, w2, 7 / r * .4, 1.0), T(p) @ Matrix.Diagonal((1, 1, .72, 1)))


def karang_meja(p, r, warna):
    m = bahan("meja" + warna, warna, .85, benjol=.8, skala=9)
    tabung(V(p), V(p) + V((0, 0, r * .55)), r * .16, m, seg=16, r2=r * .3)
    for i in range(3):
        o = bola(V(p) + V((random.uniform(-.2, .2) * r, random.uniform(-.2, .2) * r, r * (.55 + i * .13))), r * (1 - i * .24), m, (1, .86, .075))
        o.rotation_euler = (random.uniform(-.1, .1), random.uniform(-.1, .1), random.uniform(0, 6))


def karang_pipa(p, s, warna):
    m = bahan("pipa" + warna, warna, .8, benjol=.5, skala=12)
    for i in range(6):
        a, h = i * 1.05, random.uniform(.35, .85) * s
        q = V(p) + V((math.cos(a) * .13 * s, math.sin(a) * .13 * s, -.05))
        tabung(q, q + V((math.cos(a) * .1 * s, math.sin(a) * .1 * s, h)), .07 * s, m, seg=16, r2=.095 * s)


def lamun(p, n, tinggi, warna="#3F8F57", m=None):
    """Rumput air yang melambai: kembalikan perbarui(t)."""
    m = m or bahan("lamun" + warna, warna, .55, benjol=.1)
    isi = []
    for _ in range(n):
        q = V(p) + V((random.gauss(0, .35), random.gauss(0, .3), 0))
        h = random.uniform(.55, 1) * tinggi
        o = tali([(0, 0, h * i / 9) for i in range(10)], .012, m, .3)
        o.scale = (1.7, .5, 1)
        o.location = q
        isi.append((o, h, random.uniform(0, 6)))

    def perbarui(t):
        for o, h, f in isi:
            atur_tali(o, [(.16 * h * (i / 9) ** 1.6 * math.sin(t * 1.5 + f - i * .3), .06 * h * (i / 9) ** 1.5 * math.cos(t * 1.1 + f), h * i / 9) for i in range(10)])
    return perbarui


# ================================================================ perahu
class Perahu:
    """Perahu nelayan bercadik, haluan ke +X, panjang sekitar 6,4 m."""

    def __init__(s, cadik=True):
        s.g = kosong("perahu")
        PUTIH, BIRU, MERAH = bahan("cat-putih", "#F4F2EA", .45, benjol=.08, skala=6), bahan("cat-biru", "#1C6FC2", .4), bahan("cat-merah", "#D8352B", .4)
        KAYU = bahan("kayu", "#9A7049", .75, "#6F4C2E", 5, .5, (1, 9, 9))
        n = 44
        x = np.linspace(-3.0, 3.4, n)
        lebar = lengkung([(-3.0, .42), (-2, .6), (0, .7), (1.6, .56), (2.8, .24), (3.4, .025)], x)
        atas = lengkung([(-3.0, .62), (-1.5, .5), (0.5, .5), (2, .68), (2.8, .92), (3.4, 1.3)], x)
        lunas = lengkung([(-3.0, -.1), (-2, -.22), (1, -.24), (2.4, -.08), (3.1, .42), (3.4, 1.0)], x)

        def pita(a, b, tebal=0.0, m=7):
            """Lambung di antara tinggi relatif a..b (0 lunas, 1 bibir)."""
            u = np.linspace(a, b, m)
            P = []
            for sisi in (-1, 1):
                P.append(np.stack([np.stack([x, sisi * (lebar * np.sin(q * PI / 2) ** .62 + tebal), lunas + (atas - lunas) * q], -1) for q in u]))
            return P
        r = Rakit()
        for a, b, w in ((0, .52, 1), (.52, .66, 0), (.66, .86, 2), (.86, 1.0, 0)):
            for P in pita(a, b):
                r.kisi(P, (1, 1, 1), w)
        for P in pita(.42, 1.0, -.035):
            r.kisi(P, (1, 1, 1), 3)
        r.jadi("lambung", [PUTIH, MERAH, BIRU, KAYU], s.g)
        for sisi in (-1, 1):
            tali(np.stack([x, sisi * lebar, atas + .012], -1), .036, MERAH, induk=s.g)
        z = np.linspace(-1, 1, 7)
        r = Rakit()
        L = np.interp(x[1:-6], x, lebar) * .86
        r.kisi(np.stack([np.stack([x[1:-6], L * q, 0 * L + .2 + .0 * q], -1) for q in z]), (1, 1, 1))
        r.jadi("geladak", [KAYU], s.g)
        kotak((-3.0, 0, .3), (.06, .82, .66), PUTIH, induk=s.g)
        for px in (-1.7, .1, 1.7):
            kotak((px, 0, .47), (.26, 2 * float(np.interp(px, x, lebar)) * .98, .045), KAYU, induk=s.g)
        if cadik:
            BB = bahan("bambu", "#C9B458", .45, "#9FA04A", 5, .1)
            for px in (-1.5, 1.35):
                tali([(px, q, .72 - .5 * (abs(q) / 2.2) ** 2.4) for q in np.linspace(-2.2, 2.2, 25)], .042, BB, induk=s.g)
            for sisi in (-1, 1):
                tali([(px, sisi * 2.2, .12 + .1 * max(0, px - 1.6) ** 2) for px in np.linspace(-2.5, 2.9, 22)], .075, BB, induk=s.g)
        # mesin tempel
        kotak((-3.2, 0, .78), (.3, .24, .32), bahan("mesin", "#22262C", .35, Coat_Weight=.6), induk=s.g, tumpul=.06)
        tabung((-3.2, 0, .62), (-3.26, 0, -.45), .045, bahan("mesin", "#22262C"), s.g, 16)
        # bendera
        tabung((2.75, 0, .9), (2.75, 0, 2.1), .017, KAYU, s.g, 10)
        s.bendera = []
        for i, w in enumerate(("#D8352B", "#F7F5F0")):
            r = Rakit()
            a, b = np.meshgrid(np.linspace(0, .62, 14), np.linspace(0, .19, 4))
            r.kisi(np.stack([-a, 0 * a, 2.08 - i * .19 - b], -1), (1, 1, 1))
            o, v = r.jadi("bendera", [bahan("bendera" + w, w, .8)], s.g)
            o.location = (2.75, 0, 0)
            s.bendera.append((o, v))

    def atur(s, p, arah=0.0, t=0.0, oleng=1.0):
        s.M = T(V(p) + V((0, 0, .05 * oleng * math.sin(t * 1.7)))) @ R(arah, "Z") @ R(2.6 * oleng * math.sin(t * 1.35), "Y") @ R(3.2 * oleng * math.sin(t * 1.05 + 1), "X")
        s.g.matrix_world = s.M
        for o, v in s.bendera:
            P = v.copy()
            P[:, 1] = .07 * np.sin(v[:, 0] * 11 + t * 11) * -v[:, 0] / .4
            geser_titik(o, P)
        return s.M


# ================================================================ sungai
def sungai(rumput=240, pohon_padat=60, dermaga=True):
    """Tepi sungai (air di y 1..10) dengan dermaga kayu x -1.1..0.26, y -0.9..1.9, lantainya z = 0.155."""
    bpy.context.scene["terang"] = 0.42
    langit()
    matahari()

    def tinggi(x, y):
        tepi = 0.25 * math.sin(x * 0.9) + 0.18 * math.sin(x * 2.3 + 1)
        z = -1.3 * halus(0.75 + tepi, 2.1 + tepi, y) + 1.45 * halus(9.2 - tepi, 11.4 - tepi, y) + max(0, y - 15) * 0.09
        if dermaga and -1.14 < x < 0.3 and -0.95 < y < 1.3:
            z -= 0.36  # kolong dermaga, supaya rumput tidak menembus papan
        return z + 0.07 * noise.noise((x * 0.8, y * 0.8, 0)) + 0.02 * noise.noise((x * 4, y * 4, 3))
    o = lahan(tinggi, (-15, 15), (-15, 26), 150, 228, bahan_tinggi("tanah", "#6E5236", "#5C8A33", -0.45, 0.1))
    RUMPUT = bahan_acak("rumput", "#4C8A2B", "#A2C64E")
    if rumput:
        sebar(o, rumpun(RUMPUT), rumput, syarat=[(2, ">", -0.1)])
    m = bahan_air()
    permukaan(-0.26, 20, m, (0, 5))
    pisang((-1.75, 0.35, tinggi(-1.75, 0.35)), 1.0)
    pisang((2.35, 11.9, tinggi(2.35, 11.9)), 1.5)
    for x, y, s in ((-7, 13, 1.5), (-4.3, 12.4, 1.2), (-2.2, 14, 1.6), (0.6, 13.4, 1.2), (4.6, 13.2, 1.5), (7, 12.6, 1.3), (-9.5, 14.5, 1.8), (2.6, 16, 1.9), (9.6, 15, 1.8),
                    (-6.5, -9, 1.5), (-3.4, -11, 1.7), (-0.6, -9.6, 1.3), (2.4, -11.4, 1.8), (5.6, -9.4, 1.5)):
        pohon((x, y, tinggi(x, y)), s, pohon_padat)
    for x, y, r, h in ((-14, 62, 22, 9), (10, 70, 26, 12), (34, 60, 20, 7), (-38, 66, 24, 8)):
        bola((x, y, -1), 1, bahan("bukit", "#7FA9A0", 1.0, "#6C9A8C", 0.3), (r, 10, h))
    for _ in range(9):
        x = random.uniform(-3.4, 3.4)
        if abs(x + 0.4) > 0.8:
            batu((x, 1.35 + 0.25 * math.sin(x * 0.9), -0.25), random.uniform(0.1, 0.24))
    if dermaga:
        KAYU = bahan("kayu", "#9A7049", 0.75, "#6F4C2E", 5, 0.5, (1, 9, 9))
        for i in range(9):
            kotak((-0.42 + random.uniform(-0.02, 0.02), -0.75 + i * 0.31, 0.13), (1.35, 0.27, 0.05), KAYU, random.uniform(-0.9, 0.9))
        for x in (-1.0, 0.16):
            for y in (-0.6, 1.6):
                kapsul((x, y, -1.4), (x, y, 0.24), 0.05, 0.05, KAYU)
    return lambda t: atur_riak(m, t)


# ================================================================ pantai
def pantai(berkarang=False, palem=True, tinggi_ombak=1.0):
    """Pantai menghadap laut (+Y). Garis air di y = 0. Kembalikan benda Ombak."""
    langit("#3A97E0", "#D3EDF8", (0.53, 0.68), 1.0, 2.3)
    matahari(5.2, "#FFF1DA", (46, 0, -68))

    def tinggi(x, y):
        z = -0.115 * y if y < 0 else -0.09 * y
        return z + 0.05 * noise.noise((x * .5, y * .5, 0)) + 0.012 * noise.noise((x * 5, y * 5, 2)) + (0.25 * halus(-4, -9, y))
    m = bahan_tinggi("pasir", "#B08D5F", "#EBD6A6", 0.0, 0.16)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    nz, bp = m.node_tree.nodes.new("ShaderNodeTexNoise"), m.node_tree.nodes.new("ShaderNodeBump")
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 14, 8
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.5, 0.03
    m.node_tree.links.new(nz.outputs[0], bp.inputs["Height"])
    m.node_tree.links.new(bp.outputs[0], b.inputs["Normal"])
    lahan(tinggi, (-16, 16), (-13, 20), 160, 170, m)
    if palem:
        kelapa((-4.3, -2.2, .25), 5.6, (1.5, 1.2))
        kelapa((5.2, -3.0, .3), 6.4, (-1.3, 1.6), 1.1)
    for _ in range(9):
        x, y = random.uniform(-5, 5), random.uniform(-5, -.8)
        if abs(x) > .9:
            batu((x, y, tinggi(x, y)), random.uniform(.03, .08), ("#E8DCC6", "#C9B79A"), .5)
    return Ombak(tinggi=tinggi_ombak), tinggi

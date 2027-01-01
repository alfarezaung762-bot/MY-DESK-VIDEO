"""Jalan kampung memanjang ke +Y, benda musim dingin, dan alat bantu adegan luar rumah."""
from rumahku import *
from kampung import gapura
KIRI, KANAN = ("kampung", "hijau", "joglo", "tingkat", "warung", "gedek"), ("tingkat", "warung", "kampung", "gedek", "joglo", "hijau")
PAGAR = ("#7FB7A6", "#E9D9B8", "#C9785A", "#8FB3D9", "#D9C27A", "#B8C98F")
SALJU = dict(boleh=[("telapak_tangan", "torso"), ("lengan", "torso"), ("sandal", "salju"), ("sol", "salju"), ("telapak", "salju"), ("alas", "salju"), ("tungkai", "salju"), ("tangan", "salju"), ("lengan", "salju")], muncul=["debu", "asap", "salju", "tali", "pohon", "molekul"], abaikan=["debu", "asap", "lampu", "tali", "nat", "daun_jendela", "kipas", "pohon", "salju", "kembang", "rumah", "gedung", "es"])
WR = (("#F3D9A6", "#3F8F7A"), ("#C9D6E6", "#A9502F"), ("#E8C3B0", "#3E6F8F"), ("#BFD8C2", "#7A4E2E"), ("#D8C6E0", "#8A3B3B"), ("#F0CDA0", "#2F7F8F"))


def studio(lantai="#CFE4F3", atas="#8FC3EA", bawah="#C4DDF0", kuat=.85, surya=2.6):
    """Latar polos untuk adegan penjelasan."""
    pagi(atas, bawah, kuat, surya, "#FFF6E6"); o = kotak((0, 0, -.05), (60, 60, .1), bahan("lantai-studio" + lantai, lantai, .75), tumpul=0); o.name = "lantai"; return o


def cuaca(ml, q, cerah=("#3F9BE0", "#CFEAF7", 1.0, 4.4, "#FFE9C4"), dingin=("#7F9CBC", "#D5DFEA", .72, 1.9, "#F3F6FF")):
    """Langit dan matahari di antara hari cerah (q=0) dan pagi bersalju (q=1)."""
    nt = bpy.context.scene.world.node_tree; r = next(n for n in nt.nodes if n.type == "VALTORGB" and n.color_ramp.elements[1].position > .5 and n.color_ramp.elements[0].position < .01); b = next(n for n in nt.nodes if n.type == "BACKGROUND"); C = lambda i: V(hx(cerah[i])).lerp(V(hx(dingin[i])), q); N = lambda i: cerah[i] + (dingin[i] - cerah[i]) * q
    r.color_ramp.elements[1].color, r.color_ramp.elements[0].color = (*C(0), 1), (*C(1), 1); b.inputs[1].default_value = N(2); ml.data.energy, ml.data.color = N(3), C(4)


def pangkas(g, buang):
    """Buang pulau jala yang memenuhi buang(min, max), dalam satuan benda g (dasar z = 0). Untuk model yang semua bagiannya menyatu."""
    for c in g.children:
        me = c.data.copy(); c.data = me; bm = bmesh.new(); bm.from_mesh(me); M = c.matrix_basis.copy(); sudah, hapus = set(), []; bm.verts.ensure_lookup_table()
        for v in bm.verts:
            if v.index in sudah: continue
            tumpuk, isi = [v], []; sudah.add(v.index)
            while tumpuk:
                q = tumpuk.pop(); isi.append(q)
                for e in q.link_edges:
                    w = e.other_vert(q)
                    if w.index not in sudah: sudah.add(w.index); tumpuk.append(w)
            P = np.array([(M @ q.co)[:] for q in isi])
            if buang(P.min(0), P.max(0)): hapus += isi
        bmesh.ops.delete(bm, geom=hapus, context="VERTS"); bm.to_mesh(me); bm.free()


def baskom(warna="#D93B3B", induk=None):
    """Baskom cuci plastik yang dijadikan papan luncur."""
    g = kosong("baskom", induk); m = bahan("plastik" + warna, warna, .28, Coat_Weight=.5); q = tabung((0, 0, .02), (0, 0, .30), .36, m, g, 48, r2=.47); q.name = "baskom_badan"; cincin((0, 0, .30), .465, .026, m, g).name = "baskom_bibir"; tabung((0, 0, .285), (0, 0, .306), .435, bahan("plastik-dalam" + warna, "#8E1F24", .5), g, 48).name = "baskom_isi"; return g


class SemburSalju:
    """Butir salju yang terlempar sekali pada saat tertentu. kejadian: [(detik, titik, arah, kuat, banyak)]."""

    def __init__(s, kejadian, r=(.008, .028), lama=.75, g=6.0, benih=3, nama="debu_semburan", warna=None):
        rn = np.random.default_rng(benih); T_, P_, W_, R_ = [], [], [], []
        for t, p, a, k, n in kejadian:
            u = rn.normal(size=(n, 3)); u[:, 2] = np.abs(u[:, 2]) + .4; T_ += [t + abs(x) for x in rn.normal(0, .02, n)]; P_.append(np.array(p) + rn.normal(size=(n, 3)) * .03); W_.append((np.array(a) + u * .55) * k * rn.uniform(.45, 1.15, (n, 1))); R_.append(rn.uniform(*r, n))
        s.t, s.p, s.w, s.r, s.lm, s.g = np.array(T_), np.concatenate(P_), np.concatenate(W_), np.concatenate(R_), lama, g; n = len(s.t); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); s.b = np.array([q.co[:] for q in bm.verts]); F = [tuple(q.index for q in f.verts) for f in bm.faces]; bm.free(); K = len(s.b)
        me = bpy.data.meshes.new(nama); me.from_pydata(np.zeros((n * K, 3)).tolist(), [], [tuple(K * i + k for k in f) for i in range(n) for f in F]); me.polygons.foreach_set("use_smooth", [True] * (n * len(F))); me.materials.append(warna or bahan_salju()); s.o = taut(bpy.data.objects.new(nama, me))

    def perbarui(s, v):
        u = v - s.t; h = (u > 0) & (u < s.lm); q = np.clip(u, 0, s.lm); P = s.p + s.w * q[:, None]; P[:, 2] -= .5 * s.g * q * q; r = s.r * h * np.clip((s.lm - q) / (.35 * s.lm), 0, 1); P[~h] = (0, 0, -9); s.o.data.vertices.foreach_set("co", (P[:, None] + s.b[None] * r[:, None, None]).astype(np.float32).ravel()); s.o.data.update()


def jalan(es=False, tebal=.085, tiang=True, lampu_teras=False, jauh=True):
    """Jalan kampung selebar 4,4 m sepanjang sumbu Y, rumah saling berhadapan. es=True: aspalnya selicin kaca."""
    ml = pagi(); h = type("J", (), {})(); h.ml = ml; kotak((0, 12, -.06), (90, 110, .1), bahan("tanah-luar", "#8A7358", .95), tumpul=0).name = "tanah"
    AS = bahan("es-aspal", "#6F8CA6", .045, "#C5DDEE", 1.6, .04, Coat_Weight=1.0, Coat_Roughness=.02, Specular_IOR_Level=.8) if es else bahan_foto("polyhaven:asphalt_02", 2.6, warna="#6A7280", campur=.4); kotak((0, 12, .0 if es else .0115), (4.4, 90, .024 if es else .047), AS, tumpul=0).name = "aspal"
    LP = bahan("lis-pagar", "#EFE5CF", .7); h.pagar = []
    for i in range(6):
        for s in (-1, 1):
            y = -6 + i * 6.2 + (1.4 if s > 0 else 0); PG = bahan_foto("polyhaven:painted_plaster_wall", 2.0, warna=PAGAR[(i * 2 + (s > 0)) % 6], campur=.65); rumah_warga((KANAN if s > 0 else KIRI)[i], (s * 5.2, y, 0), 4.5, -90 * s, i * 2 + (s > 0), i + (s > 0))
            for y0, y1 in ((y - 2.7, y - .75), (y + .75, y + 3.1)): kotak((s * 2.75, (y0 + y1) / 2, .36), (.14, y1 - y0, .72), PG).name = "pagar"; q = kotak((s * 2.75, (y0 + y1) / 2, .75), (.22, y1 - y0 + .06, .06), LP); q.name = "pagar_atas"; h.pagar.append(q)
    rumah_warga("joglo", (.2, 36, 0), 5.4, 0, 0, 1); gapura((0, 25.5, 0)); banner(T((2.32, 10.4, 1.02)) @ R(-20, "Z"), .66)
    if jauh:
        for x, y, t in ((-9, 52, 20), (3, 56, 25), (14, 50, 18)): g = muat("grab3d:apartment-building", tinggi=t); g.location = (x, y, 0); [setattr(c, "name", "gedung_" + c.name) for c in g.children]
    h.tiang = [(-2.45, -2, 0), (-2.45, 8, 0), (-2.45, 18, 0), (-2.45, 28, 0)]
    if tiang: [tiang_listrik(a, [b]) for a, b in zip(h.tiang, h.tiang[1:])]; tiang_listrik(h.tiang[-1])
    if tebal:
        bertutup(tebal=.17); salju_ragam(selimut, bahan_salju()); [selimut(q, .11, .02, 40 + i) for i, q in enumerate(h.pagar)]; h.tepi = [hamparan(a, b, -12, 40, 0, tebal, 3 + i, bagi=.34) for i, (a, b) in enumerate(((-9, -2.12), (2.12, 9)))]
        if not es: h.jalan_salju = hamparan(-2.3, 2.3, -12, 40, .036, .034, 9, bagi=.24)
        for i, (x, y, r, t) in enumerate(((-2.2, 1.2, .55, .22), (2.25, 4.4, .6, .26), (-2.2, 10.5, .7, .3), (2.2, 13, .6, .22), (2.3, -1.6, .5, .2))): gundukan((x, y, .02), (r, r * .9), t, i)
    return h


def lari(o, p, arah, v, laju=3.0, fase=0.0, panjang=.26, tinggi=.05, **k):
    """Lari di tempat p (sudah bergerak menurut waktu). Satu putaran = 4 x panjang."""
    f = v * laju / (4 * panjang) + fase; berjalan(o, V(p) + V((0, 0, tinggi * abs(math.sin(2 * PI * f)))), arah, f, 2.2, 1.3, panjang, **k)

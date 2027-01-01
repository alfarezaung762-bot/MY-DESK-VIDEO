"""Alat dasar Blender 5.2: warna, bahan, bentuk, langit, kamera, gerak, dan perulangan render.

Tiap adegan adalah fungsi yang membangun isinya lalu mengembalikan (perbarui, durasi).
perbarui(t) menyetel semua benda untuk detik ke-t, jadi frame mana pun bisa dirender sendiri-sendiri.
"""
import bpy, bmesh, math, os, random, sys, time
import numpy as np
from mathutils import Euler, Matrix, Vector, noise

FPS = 30
PI = math.pi
V = Vector
T = Matrix.Translation
R = lambda sudut, sumbu: Matrix.Rotation(math.radians(sudut), 4, sumbu)


def mulai(benih=4):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    random.seed(benih)
    np.random.seed(benih)


def hx(s):
    c = [int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


# ---------------------------------------------------------------- gerak
def halus(a, b, x):
    u = max(0.0, min(1.0, (x - a) / (b - a)))
    return u * u * (3 - 2 * u)


def kunci(t, *titik):
    """Nilai di antara titik kunci (detik, nilai); peralihannya halus. Nilai boleh angka atau Vector."""
    if t <= titik[0][0]:
        return titik[0][1]
    for (a, va), (b, vb) in zip(titik, titik[1:]):
        if t <= b:
            u = halus(a, b, t)
            return va + (vb - va) * u
    return titik[-1][1]


def muncul(t, awal, lama=0.32):
    """Skala 0 ke 1 dengan sedikit pantulan."""
    u = (t - awal) / lama
    if u <= 0:
        return 0.0001
    if u >= 1:
        return 1.0
    return max(0.0001, 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2)


# ---------------------------------------------------------------- bahan
_BAHAN = {}


def _pohon(m):
    if not m.node_tree:
        m.use_nodes = True
    return m.node_tree


def _utama(nt):
    return next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")


def bahan(nama, warna="#FFFFFF", kasar=0.6, warna2=None, skala=8.0, benjol=0.0, regang=(1, 1, 1), titik=False, sisik=0.0, ao=0.45, ao_jarak=0.48, kasar_var=0.14, lumut_atas=None, fresnel=0.0, **k):
    """Bahan PBR realistis (API Blender 5.2): AO + roughness variation wajib bawaan, optional slope moss & Fresnel rim."""
    if nama in _BAHAN:
        return _BAHAN[nama]
    m = bpy.data.materials.new(nama)
    nt = _pohon(m)
    b = _utama(nt)
    b.inputs["Base Color"].default_value = (*hx(warna), 1)
    b.inputs["Roughness"].default_value = kasar
    for kk, v in k.items():
        nm = kk.replace("_", " ")
        if nm in b.inputs:
            b.inputs[nm].default_value = (*hx(v), 1) if isinstance(v, str) else v
    sumber_warna = None
    if titik:
        a = nt.nodes.new("ShaderNodeAttribute")
        a.attribute_name = "warna"
        nt.links.new(a.outputs["Color"], b.inputs["Base Color"])
        sumber_warna = a.outputs["Color"]
    if warna2 or benjol or sisik or kasar_var:
        tc, mp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = regang
        nt.links.new(tc.outputs["Object"], mp.inputs[0])
        if sisik:
            nz = nt.nodes.new("ShaderNodeTexVoronoi")
            nz.inputs["Scale"].default_value = skala
        else:
            nz = nt.nodes.new("ShaderNodeTexNoise")
            nz.inputs["Scale"].default_value = skala
            nz.inputs["Detail"].default_value = 8
            nz.inputs["Roughness"].default_value = 0.62
        nt.links.new(mp.outputs[0], nz.inputs["Vector"])
        if warna2:
            r = nt.nodes.new("ShaderNodeValToRGB")
            r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = 0.30, 0.70
            r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*hx(warna), 1), (*hx(warna2), 1)
            nt.links.new(nz.outputs[0], r.inputs[0])
            nt.links.new(r.outputs[0], b.inputs["Base Color"])
            sumber_warna = r.outputs[0]
        if kasar_var:
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.25, 0.75
            mr.inputs["To Min"].default_value = max(0.03, kasar - kasar_var)
            mr.inputs["To Max"].default_value = min(0.98, kasar + kasar_var)
            nt.links.new(nz.outputs[0], mr.inputs["Value"])
            nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
        if benjol or sisik:
            bp = nt.nodes.new("ShaderNodeBump")
            bp.inputs["Strength"].default_value = benjol or sisik
            bp.inputs["Distance"].default_value = 0.045 if not sisik else 0.004
            nt.links.new(nz.outputs[0], bp.inputs["Height"])
            nt.links.new(bp.outputs[0], b.inputs["Normal"])
    if lumut_atas:
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        rp_m = nt.nodes.new("ShaderNodeValToRGB")
        rp_m.color_ramp.elements[0].position, rp_m.color_ramp.elements[0].color = 0.56, (0, 0, 0, 1)
        rp_m.color_ramp.elements[1].position, rp_m.color_ramp.elements[1].color = 0.84, (1, 1, 1, 1)
        mx_m = nt.nodes.new("ShaderNodeMix")
        mx_m.data_type = "RGBA"
        mx_m.blend_type = "MIX"
        mx_m.inputs[7].default_value = (*hx(lumut_atas), 1)
        nt.links.new(geo.outputs["Normal"], sep.inputs[0])
        nt.links.new(sep.outputs["Z"], rp_m.inputs[0])
        nt.links.new(rp_m.outputs["Color"], mx_m.inputs["Factor"])
        if sumber_warna is not None:
            nt.links.new(sumber_warna, mx_m.inputs[6])
        else:
            mx_m.inputs[6].default_value = (*hx(warna), 1)
        nt.links.new(mx_m.outputs[2], b.inputs["Base Color"])
        sumber_warna = mx_m.outputs[2]
    if ao > 0:
        nao = nt.nodes.new("ShaderNodeAmbientOcclusion")
        nao.samples = 12
        nao.inputs["Distance"].default_value = ao_jarak
        if sumber_warna is not None:
            nt.links.new(sumber_warna, nao.inputs["Color"])
        else:
            nao.inputs["Color"].default_value = (*hx(warna), 1)
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        mx.blend_type = "MULTIPLY"
        mx.inputs["Factor"].default_value = ao
        if sumber_warna is not None:
            nt.links.new(sumber_warna, mx.inputs[6])
        else:
            mx.inputs[6].default_value = (*hx(warna), 1)
        nt.links.new(nao.outputs["AO"], mx.inputs[7])
        nt.links.new(mx.outputs[2], b.inputs["Base Color"])
        sumber_warna = mx.outputs[2]
    if fresnel > 0:
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.22
        if "Coat Weight" in b.inputs:
            mr_f = nt.nodes.new("ShaderNodeMapRange")
            mr_f.inputs["To Min"].default_value = k.get("Coat_Weight", 0.0)
            mr_f.inputs["To Max"].default_value = min(1.0, k.get("Coat_Weight", 0.0) + fresnel)
            nt.links.new(lw.outputs["Facing"], mr_f.inputs["Value"])
            nt.links.new(mr_f.outputs["Result"], b.inputs["Coat Weight"])
    _BAHAN[nama] = m
    return m


def pasang_bloom(kuat=0.55, batas=1.0, ukuran=0.6):
    """Compositor Glare Fog Glow khusus API Blender 5.2+."""
    sc = bpy.context.scene
    sc.use_nodes = True
    ng = bpy.data.node_groups.new("CompBloom", "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    sc.compositing_node_group = ng
    rl = ng.nodes.new("CompositorNodeRLayers")
    gl = ng.nodes.new("CompositorNodeGlare")
    out = ng.nodes.new("NodeGroupOutput")
    for k, v in (("Type", "Fog Glow"), ("Quality", "Medium"), ("Threshold", batas), ("Strength", kuat), ("Size", ukuran)):
        if k in gl.inputs:
            gl.inputs[k].default_value = v
    ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
    ng.links.new(gl.outputs["Image"], out.inputs["Image"])


def bahan_nyala(nama, warna, kuat=1.0, alfa=1.0):
    """Bahan yang bersinar sendiri, bisa tembus pandang. Input alfa diubah lewat atur_alfa()."""
    m = bpy.data.materials.new(nama)
    nt = _pohon(m)
    nt.nodes.clear()
    o, e, tr, mx = (nt.nodes.new(x) for x in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader"))
    e.inputs[0].default_value, e.inputs[1].default_value = (*hx(warna), 1), kuat
    mx.inputs[0].default_value = alfa
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(e.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    m.surface_render_method = "BLENDED"
    m["campur"] = mx.name
    return m


def atur_alfa(m, a):
    m.node_tree.nodes[m["campur"]].inputs[0].default_value = max(0.0, min(1.0, a))


# ---------------------------------------------------------------- bentuk
def taut(o):
    bpy.context.scene.collection.objects.link(o)
    return o


def kosong(nama="kosong", induk=None, lok=(0, 0, 0)):
    o = taut(bpy.data.objects.new(nama, None))
    o.parent = induk
    o.location = lok
    return o


def dari_bm(nama, bm, m, mw=Matrix(), mulus=True, induk=None):
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    if mulus:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.materials.append(m)
    o = taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    o.matrix_basis = mw
    return o


def bola(p, r, m, s=(1, 1, 1), induk=None, seg=28):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg * 2 // 3), radius=r)
    return dari_bm("bola", bm, m, T(p) @ Matrix.Diagonal((*s, 1)), induk=induk)


def ke_arah(p1, p2):
    d = V(p2) - V(p1)
    return T(p1) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()


def _bm_kapsul(L, r1, r2, pipih=1.0, seg=26):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=17, radius=1)
    for v in bm.verts:
        atas = v.co.z > 0
        r = r2 if atas else r1
        v.co = V((v.co.x * r, v.co.y * r * pipih, v.co.z * r + (L if atas else 0)))
    return bm


def kapsul(p1, p2, r1, r2, m, pipih=1.0, induk=None, seg=26):
    return dari_bm("kapsul", _bm_kapsul((V(p2) - V(p1)).length, r1, r2, pipih, seg), m, ke_arah(p1, p2), induk=induk)


def tabung(p1, p2, r, m, induk=None, seg=32, tumpul=0.15, r2=None):
    L = (V(p2) - V(p1)).length
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=L)
    bmesh.ops.translate(bm, vec=(0, 0, L / 2), verts=bm.verts)
    if tumpul:
        tepi = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle() > 0.8]
        bmesh.ops.bevel(bm, geom=tepi, offset=min(r, L) * tumpul, segments=3, affect="EDGES")
    return dari_bm("tabung", bm, m, ke_arah(p1, p2), induk=induk)


def kotak(p, s, m, rot=0.0, induk=None, tumpul=0.012, sumbu="Z"):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=s, verts=bm.verts)
    if tumpul:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(tumpul, min(s) * 0.45), segments=2, affect="EDGES")
    return dari_bm("kotak", bm, m, T(p) @ R(rot, sumbu), induk=induk, mulus=False)


def cincin(p, r1, r2, m, induk=None, normal=(0, 0, 1), seg=40):
    """Donat tipis: r1 jari-jari besar, r2 jari-jari kawat."""
    c = tali([(r1 * math.cos(2 * PI * i / seg), r1 * math.sin(2 * PI * i / seg), 0) for i in range(seg)], r2, m, tutup=True)
    c.parent = induk
    c.matrix_basis = T(p) @ V(normal).to_track_quat("Z", "Y").to_matrix().to_4x4()
    return c


def tali(titik, r, m, kecil=None, induk=None, tutup=False):
    """Kurva berpenampang bulat. kecil = perbandingan jari-jari di ujung."""
    c = bpy.data.curves.new("tali", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.use_fill_caps = "3D", r, 4, True
    s = c.splines.new("POLY")
    s.points.add(len(titik) - 1)
    s.use_cyclic_u = tutup
    for i, p in enumerate(titik):
        s.points[i].co = (*p, 1)
        s.points[i].radius = 1 if kecil is None else 1 + (kecil - 1) * i / (len(titik) - 1)
    c.materials.append(m)
    o = taut(bpy.data.objects.new("tali", c))
    o.parent = induk
    return o


def atur_tali(o, titik):
    s = o.data.splines[0]
    s.points.foreach_set("co", np.array([(*p, 1.0) for p in titik], np.float32).ravel())
    o.data.update_tag()


def lengkung(titik, x):
    """Kurva halus (Hermite) melewati titik (x, y)."""
    px, py = (np.array([p[i] for p in titik], float) for i in (0, 1))
    g = np.gradient(py, px)
    x = np.asarray(x, float)
    i = np.clip(np.searchsorted(px, x) - 1, 0, len(px) - 2)
    h = px[i + 1] - px[i]
    u = np.clip((x - px[i]) / h, 0, 1)
    return (2 * u ** 3 - 3 * u ** 2 + 1) * py[i] + (u ** 3 - 2 * u ** 2 + u) * h * g[i] + (-2 * u ** 3 + 3 * u ** 2) * py[i + 1] + (u ** 3 - u ** 2) * h * g[i + 1]


class Rakit:
    """Mengumpulkan potongan jala (numpy) menjadi satu benda berwarna per titik."""

    def __init__(s):
        s.v, s.f, s.m, s.c, s.n = [], [], [], [], 0

    def tambah(s, titik, muka, warna, bahan=0):
        titik = np.asarray(titik, float).reshape(-1, 3)
        warna = np.asarray(warna, float)
        if warna.ndim == 1:
            warna = np.tile(warna, (len(titik), 1))
        s.v.append(titik)
        s.c.append(warna)
        s.f += [tuple(i + s.n for i in f) for f in muka]
        s.m += [bahan] * len(muka)
        s.n += len(titik)

    def kisi(s, P, warna, bahan=0, melingkar=False):
        """P berbentuk (baris, kolom, 3)."""
        a, b = P.shape[:2]
        kol = b if melingkar else b - 1
        muka = [(i * b + j, i * b + (j + 1) % b, (i + 1) * b + (j + 1) % b, (i + 1) * b + j) for i in range(a - 1) for j in range(kol)]
        w = np.asarray(warna, float)
        s.tambah(P.reshape(-1, 3), muka, w.reshape(-1, 3) if w.ndim > 1 else w, bahan)

    def bulat(s, p, r, warna, bahan=0, skala=(1, 1, 1), n=14):
        th, ph = np.linspace(0, PI, n), np.linspace(0, 2 * PI, 2 * n, endpoint=False)
        P = np.stack([np.outer(np.sin(th), np.cos(ph)) * r * skala[0], np.outer(np.sin(th), np.sin(ph)) * r * skala[1], np.outer(np.cos(th), np.ones_like(ph)) * r * skala[2]], -1) + np.array(p)
        s.kisi(P, warna, bahan, True)

    def pipa(s, titik, r, warna, bahan=0, n=8, r2=None):
        titik = np.asarray(titik, float)
        g = np.gradient(titik, axis=0)
        g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
        acu = np.array([0, 0, 1.0]) if abs(g[0][2]) < 0.9 else np.array([1.0, 0, 0])
        u = np.cross(g, acu)
        u /= np.linalg.norm(u, axis=1, keepdims=True) + 1e-9
        w = np.cross(g, u)
        a = np.linspace(0, 2 * PI, n, endpoint=False)
        rr = np.linspace(r, r if r2 is None else r2, len(titik))[:, None, None]
        P = titik[:, None, :] + rr * (u[:, None, :] * np.cos(a)[None, :, None] + w[:, None, :] * np.sin(a)[None, :, None])
        s.kisi(P, warna, bahan, True)

    def jadi(s, nama, daftar_bahan, induk=None, mulus=True):
        v, c = np.concatenate(s.v), np.concatenate(s.c)
        me = bpy.data.meshes.new(nama)
        me.from_pydata(v.tolist(), [], s.f)
        me.polygons.foreach_set("material_index", s.m)
        if mulus:
            me.polygons.foreach_set("use_smooth", [True] * len(s.f))
        for m in daftar_bahan:
            me.materials.append(m)
        a = me.color_attributes.new("warna", "FLOAT_COLOR", "POINT")
        a.data.foreach_set("color", np.concatenate([c, np.ones((len(c), 1))], 1).astype(np.float32).ravel())
        me.update()
        o = taut(bpy.data.objects.new(nama, me))
        o.parent = induk
        return o, v


def geser_titik(o, P):
    o.data.vertices.foreach_set("co", np.asarray(P, np.float32).ravel())
    o.data.update()


def tulisan(isi, p, ukuran, m, rot=(90, 0, 0), tebal=0.0, induk=None, huruf=None):
    c = bpy.data.curves.new("tulisan", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.extrude = isi, ukuran, "CENTER", "CENTER", tebal
    if huruf:
        c.font = bpy.data.fonts.load(huruf, check_existing=True)
    c.materials.append(m)
    o = taut(bpy.data.objects.new("tulisan", c))
    o.parent = induk
    o.matrix_basis = T(p) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
    return o


# ---------------------------------------------------------------- langit, cahaya, kamera
def langit(atas="#3F9BE0", bawah="#CFEAF7", awan=(0.52, 0.66), kuat=1.0, benih=0.0):
    w = bpy.data.worlds.new("langit")
    bpy.context.scene.world = w
    if not w.node_tree:
        w.use_nodes = True
    nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    N = nt.nodes.new
    tc, sx, rp, mp, nz, cr, mx = (N(x) for x in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB", "ShaderNodeMapping", "ShaderNodeTexNoise", "ShaderNodeValToRGB", "ShaderNodeMix"))
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.0, 0.55
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*hx(bawah), 1), (*hx(atas), 1)
    mp.inputs["Scale"].default_value, mp.inputs["Location"].default_value = (1.6, 1.6, 4.2), (benih, benih * 0.7, 0)
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value, nz.inputs["Roughness"].default_value = 1.9, 9, 0.55
    mx.data_type = "RGBA"
    mx.inputs[7].default_value = (1.05, 1.05, 1.06, 1)
    L = nt.links.new
    L(tc.outputs["Generated"], sx.inputs[0])
    L(sx.outputs[2], rp.inputs[0])
    if awan:
        cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = awan
        L(tc.outputs["Generated"], mp.inputs[0])
        L(mp.outputs[0], nz.inputs["Vector"])
        L(nz.outputs[0], cr.inputs[0])
        L(cr.outputs[0], mx.inputs[0])
    else:
        mx.inputs[0].default_value = 0
    L(rp.outputs[0], mx.inputs[6])
    L(mx.outputs[2], bg.inputs[0])
    bg.inputs[1].default_value = kuat
    return w


def matahari(energi=5.0, warna="#FFEFD6", miring=(48, -6, 38), sudut=1.6):
    s = bpy.data.lights.new("matahari", "SUN")
    s.energy, s.angle, s.color = energi, math.radians(sudut), hx(warna)
    o = taut(bpy.data.objects.new("matahari", s))
    o.rotation_euler = [math.radians(a) for a in miring]
    return o


def lampu(p, target, energi, ukuran=2.0, warna="#FFFFFF"):
    a = bpy.data.lights.new("lampu", "AREA")
    a.energy, a.size, a.color = energi, ukuran, hx(warna)
    o = taut(bpy.data.objects.new("lampu", a))
    o.matrix_world = T(p) @ (V(target) - V(p)).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    return o


class Kamera:
    def __init__(s, lensa=35, bukaan=None):
        c = bpy.data.cameras.new("kamera")
        c.sensor_fit, c.sensor_height, c.lens = "VERTICAL", 24, lensa
        c.clip_start, c.clip_end = 0.02, 2000
        if bukaan:
            c.dof.use_dof, c.dof.aperture_fstop = True, bukaan
        s.o = taut(bpy.data.objects.new("kamera", c))
        bpy.context.scene.camera = s.o

    def lihat(s, mata, target, fokus=None, guling=0.0):
        mata, target = V(mata), V(target)
        s.o.matrix_world = T(mata) @ (target - mata).to_track_quat("-Z", "Y").to_matrix().to_4x4() @ R(guling, "Z")
        if s.o.data.dof.use_dof:
            s.o.data.dof.focus_distance = ((V(fokus) if fokus is not None else target) - mata).length


def kabut_air(warna="#1C86A8", rapat=0.05, akhir=40, kotak_=((-24, -6, -12), (24, 34, 12))):
    """Kabut di dalam kotak besar. (Kabut di World memblokir matahari, jadi tidak dipakai.)"""
    m = bpy.data.materials.new("kabut")
    nt = _pohon(m)
    nt.nodes.clear()
    o, v = nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeVolumePrincipled")
    v.inputs["Color"].default_value, v.inputs["Density"].default_value = (*hx(warna), 1), rapat
    v.inputs["Emission Color"].default_value, v.inputs["Emission Strength"].default_value = (*hx(warna), 1), rapat * 0.55
    nt.links.new(v.outputs[0], o.inputs["Volume"])
    a, b = V(kotak_[0]), V(kotak_[1])
    kotak((a + b) / 2, b - a, m, tumpul=0)
    e = bpy.context.scene.eevee
    e.volumetric_end, e.volumetric_samples, e.volumetric_tile_size = akhir, 48, "8"


def langit_fisik(elevasi_deg=16.0, putar_deg=52.0, kuat=0.10, udara=1.25, ozon=2.0, awan=(0.52, 0.76), benih=0.0):
    """Langit Rayleigh fisik (API Blender 5.2 MULTIPLE_SCATTERING) — kuat rendah (0.04–0.12) agar kontras matahari alami!"""
    w = bpy.data.worlds.new("langit-fisik")
    bpy.context.scene.world = w
    if not w.node_tree:
        w.use_nodes = True
    nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = "MULTIPLE_SCATTERING"
    sky.sun_disc = False
    sky.sun_elevation = math.radians(elevasi_deg)
    sky.sun_rotation = math.radians(putar_deg)
    sky.air_density = udara
    sky.ozone_density = ozon
    L = nt.links.new
    if awan:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1.8, 1.8, 4.6)
        mp.inputs["Location"].default_value = (benih, benih * 0.7, 0.0)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 2.2
        nz.inputs["Detail"].default_value = 8
        nz.inputs["Roughness"].default_value = 0.56
        cr = nt.nodes.new("ShaderNodeValToRGB")
        cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = awan
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        # Skala radiansi awan disamakan dengan output fisik MULTIPLE_SCATTERING (~8–18)
        mx.inputs[7].default_value = (12.0, 10.5, 9.0, 1.0)
        L(tc.outputs["Generated"], mp.inputs[0])
        L(mp.outputs[0], nz.inputs["Vector"])
        L(nz.outputs[0], cr.inputs[0])
        L(cr.outputs[0], mx.inputs[0])
        L(sky.outputs["Color"], mx.inputs[6])
        L(mx.outputs[2], bg.inputs[0])
    else:
        L(sky.outputs["Color"], bg.inputs[0])
    bg.inputs[1].default_value = kuat
    return w


def probe_pantul_planar(nama, lok, skala=(12.0, 12.0, 1.0), jarak=0.45):
    """Reflection Plane probe untuk pantulan cermin akurat pada genangan/air/sungai."""
    lp = bpy.data.lightprobes.new(nama, "PLANE")
    lp.influence_distance = jarak
    o = taut(bpy.data.objects.new(nama, lp))
    o.location = lok
    o.scale = skala
    return o


def kabut_volumetrik(warna="#C8E0B8", rapat=0.013, anisotropi=0.72, akhir=28.0, kotak_=((-14.0, -3.5, 0.05), (14.0, 19.0, 10.5)), bayangan=True):
    """Volume Scatter lokal untuk god rays & kedalaman udara (tanpa menutup cahaya dunia)."""
    m = bpy.data.materials.new("kabut-vol")
    nt = _pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    vs = nt.nodes.new("ShaderNodeVolumeScatter")
    vs.inputs["Color"].default_value = (*hx(warna), 1.0)
    vs.inputs["Density"].default_value = rapat
    vs.inputs["Anisotropy"].default_value = anisotropi
    nt.links.new(vs.outputs[0], out.inputs["Volume"])
    a, b = V(kotak_[0]), V(kotak_[1])
    o = kotak((a + b) / 2, b - a, m, tumpul=0)
    o.visible_shadow = False
    e = bpy.context.scene.eevee
    e.volumetric_end = akhir
    e.volumetric_samples = 32
    e.volumetric_tile_size = "8"
    e.use_volumetric_shadows = bayangan
    e.volumetric_shadow_samples = 12
    return o


def pasang_atmosfer(kuat_bloom=0.34, batas=1.08, ukuran=0.48,
                    lift=(0.96, 0.98, 1.03, 1.0), gamma=(1.01, 1.0, 0.99, 1.0), gain=(1.06, 1.01, 0.94, 1.0),
                    mist_mulai=None, mist_dalam=28.0, mist_warna="#C8DFEE", mist_kuat=0.42):
    """Compositor Blender 5.2 lengkap: Mist Pass + Fog Glow Bloom + ColorBalance Lift/Gamma/Gain."""
    sc = bpy.context.scene
    if mist_mulai is not None and sc.world is not None:
        bpy.context.view_layer.use_pass_mist = True
        sc.world.mist_settings.start = mist_mulai
        sc.world.mist_settings.depth = mist_dalam
        sc.world.mist_settings.falloff = "QUADRATIC"
    sc.use_nodes = True
    ng = bpy.data.node_groups.new("CompAtmos", "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    sc.compositing_node_group = ng
    rl = ng.nodes.new("CompositorNodeRLayers")
    img_out = rl.outputs["Image"]
    if mist_mulai is not None and "Mist" in rl.outputs:
        m_mul = ng.nodes.new("ShaderNodeMath")
        m_mul.operation = "MULTIPLY"
        m_mul.inputs[1].default_value = mist_kuat
        ng.links.new(rl.outputs["Mist"], m_mul.inputs[0])
        mx_m = ng.nodes.new("ShaderNodeMix")
        mx_m.data_type = "RGBA"
        mx_m.blend_type = "MIX"
        mx_m.inputs[7].default_value = (*hx(mist_warna), 1.0)
        ng.links.new(m_mul.outputs["Value"], mx_m.inputs["Factor"])
        ng.links.new(img_out, mx_m.inputs[6])
        img_out = mx_m.outputs[2]
    gl = ng.nodes.new("CompositorNodeGlare")
    for k, v in (("Type", "Fog Glow"), ("Quality", "Medium"), ("Threshold", batas), ("Strength", kuat_bloom), ("Size", ukuran)):
        if k in gl.inputs:
            gl.inputs[k].default_value = v
    ng.links.new(img_out, gl.inputs["Image"])
    cb = ng.nodes.new("CompositorNodeColorBalance")
    cb.inputs[1].default_value = 1.0
    cb.inputs[2].default_value = "Lift/Gamma/Gain"
    cb.inputs[4].default_value = lift
    cb.inputs[6].default_value = gamma
    cb.inputs[8].default_value = gain
    ng.links.new(gl.outputs["Image"], cb.inputs[0])
    out = ng.nodes.new("NodeGroupOutput")
    ng.links.new(cb.outputs["Image"], out.inputs["Image"])


def partikel_debu(jumlah=50, rentang=((-4, 4), (-2, 8), (0.4, 4.2)), warna="#FFF0B8", kuat=4.2, skala=0.018, benih=7):
    """Partikel debu cahaya melayang (shared mesh ringan). Kembalikan list (obj, base_z, ph)."""
    rng = random.Random(benih)
    m = bahan_nyala("debu-cahaya", warna, kuat, 0.72)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    me = bpy.data.meshes.new("me_debu_cahaya")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    out = []
    for i in range(jumlah):
        o = taut(bpy.data.objects.new(f"debu_{i}", me))
        bx = rng.uniform(*rentang[0])
        by = rng.uniform(*rentang[1])
        bz = rng.uniform(*rentang[2])
        s = skala * rng.uniform(0.65, 1.45)
        o.location = (bx, by, bz)
        o.scale = (s, s, s)
        o.visible_shadow = False
        out.append((o, bz, rng.uniform(0, 6.28)))
    return out


# ---------------------------------------------------------------- render
def siapkan(W, H, sampel, pantulan=True, terang=0.22, tampilan="AgX - Punchy"):
    sc = bpy.context.scene
    r = sc.render
    r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage = "BLENDER_EEVEE", W, H, 100
    r.image_settings.file_format, r.image_settings.compression = "PNG", 15
    e = sc.eevee
    e.taa_render_samples, e.use_raytracing = sampel, sc.get("pantulan", pantulan)
    e.use_shadows = True
    e.shadow_resolution_scale = 1.0
    w = os.environ.get("WARNA", "AgX")
    sc.view_settings.view_transform = w
    try:
        sc.view_settings.look = tampilan if w == "AgX" else "None"
    except TypeError:
        pass
    sc.view_settings.exposure = float(os.environ.get("TERANG", sc.get("terang", terang)))


def jalankan(ADEGAN):
    """blender -b --factory-startup -P adegan.py -- <nama> diam <keluaran.png> <L> <T> <sampel> <detik,detik,...>
    blender -b --factory-startup -P adegan.py -- <nama> gerak <folder> <L> <T> <sampel>"""
    a = sys.argv[sys.argv.index("--") + 1:]
    nama, cara, keluar, W, H, sampel = a[0], a[1], os.path.abspath(a[2]), int(a[3]), int(a[4]), int(a[5])
    t0 = time.time()
    mulai()
    perbarui, durasi = ADEGAN[nama]()
    siapkan(W, H, sampel)
    sc = bpy.context.scene

    def gambar(t, berkas):
        perbarui(t)
        sc.render.filepath = berkas
        bpy.ops.render.render(write_still=True)

    if cara == "diam":
        for i, t in enumerate(float(x) for x in a[6].split(",")):
            gambar(t, keluar.replace(".png", f"-{i + 1}.png"))
        n = i + 1
    else:
        n = 0
        raw_perf = os.environ.get("PERFORMA")
        if raw_perf is not None:
            performa = max(50, min(100, int(raw_perf)))
        else:
            performa = 50 if os.environ.get("SANTAI") == "1" else 80
        for f in range(round(durasi * FPS)):
            berkas = os.path.join(keluar, f"{f + 1:04d}.png")
            if not os.path.exists(berkas):
                tf0 = time.time()
                gambar(f / FPS, berkas)
                dt_f = time.time() - tf0
                n += 1
                if performa < 100:
                    jeda_f = dt_f * ((100.0 / performa) - 1.0)
                    time.sleep(min(jeda_f, 12.0))
    print(f"HASIL {nama} {cara} {n} gambar, durasi {durasi:.2f}, waktu {time.time() - t0:.1f} detik", flush=True)

"""Contoh adegan Blender yang sudah teruji: tokoh menarik sandal dari sungai.

Gambar diam : blender -b --factory-startup -P contoh-adegan.py -- BLENDER_EEVEE 1080 1920 32 hasil.png
Animasi     : blender -b --factory-startup -P contoh-adegan.py -- BLENDER_EEVEE 1080 1920 32 folder_frame 2.5
              (angka terakhir = detik; frame PNG 30 fps, bisa dilanjutkan kalau terhenti)

Yang bisa dipakai ulang: mat, capsule, tali, tinggi (bentuk tanah), sebar rumput dan daun,
daun_pisang, pohon, langit berawan, dan pengaturan render. Ganti tokoh dan ceritanya untuk video lain.
"""
import bpy, bmesh, math, os, random, sys, time
from mathutils import Vector, Matrix, noise

ARG = sys.argv[sys.argv.index("--") + 1:]
ENG, W, H, SPP, OUT = ARG[0], int(ARG[1]), int(ARG[2]), int(ARG[3]), os.path.abspath(ARG[4])
DETIK, FPS = (float(ARG[5]) if len(ARG) > 5 else 0), 30
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(4)


def hx(s):
    c = [int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def mat(name, col, rough=0.6, col2=None, scale=8.0, bump=0.0, stretch=(1, 1, 1), **k):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    b.inputs["Base Color"].default_value = (*hx(col), 1)
    b.inputs["Roughness"].default_value = rough
    for kk, v in k.items():
        b.inputs[kk.replace("_", " ")].default_value = v
    if col2 or bump:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = stretch
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = scale
        nz.inputs["Detail"].default_value = 6
        nt.links.new(tc.outputs["Object"], mp.inputs[0])
        nt.links.new(mp.outputs[0], nz.inputs["Vector"])
        if col2:
            r = nt.nodes.new("ShaderNodeValToRGB")
            r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = 0.35, 0.65
            r.color_ramp.elements[0].color = (*hx(col), 1)
            r.color_ramp.elements[1].color = (*hx(col2), 1)
            nt.links.new(nz.outputs[0], r.inputs[0])
            nt.links.new(r.outputs[0], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump")
            bp.inputs["Strength"].default_value = bump
            bp.inputs["Distance"].default_value = 0.05
            nt.links.new(nz.outputs[0], bp.inputs["Height"])
            nt.links.new(bp.outputs[0], b.inputs["Normal"])
    return m


def add(name, bm, m, mw=Matrix(), smooth=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.matrix_world = mw
    sc.collection.objects.link(o)
    return o


def ball(name, p, r, m, s=(1, 1, 1), T=Matrix()):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=r)
    return add(name, bm, m, T @ Matrix.Translation(p) @ Matrix.Diagonal((*s, 1)))


def capsule(name, p1, p2, r1, r2, m, T=Matrix(), flat=1.0):
    p1, p2 = Vector(p1), Vector(p2)
    d = p2 - p1
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=17, radius=1)
    for v in bm.verts:
        up = v.co.z > 0
        r = r2 if up else r1
        v.co = Vector((v.co.x * r, v.co.y * r * flat, v.co.z * r + (d.length if up else 0)))
    return add(name, bm, m, T @ Matrix.Translation(p1) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4())


def box(name, p, s, m, rot=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=s, verts=bm.verts)
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.012, segments=2, affect="EDGES")
    return add(name, bm, m, Matrix.Translation(p) @ Matrix.Rotation(rot, 4, "Z"))


def tali(name, pts, r, m, taper=None):
    c = bpy.data.curves.new(name, "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = r
    c.bevel_resolution = 4
    s = c.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1)
        s.points[i].radius = 1 if not taper else 1 + (taper - 1) * i / (len(pts) - 1)
    c.materials.append(m)
    o = bpy.data.objects.new(name, c)
    sc.collection.objects.link(o)
    return o


# ---------- bahan ----------
KULIT = mat("kulit", "#B9794E", 0.55, Subsurface_Weight=0.08)
KAUS = mat("kaus", "#F28A1E", 0.8, "#E87C12", 30, 0.15)
CELANA = mat("celana", "#2E4A6B", 0.85, "#28405E", 40, 0.2)
CAPING = mat("caping", "#E3C27A", 0.7, "#B98F45", 6, 0.6, (1, 1, 14))
BAMBU = mat("bambu", "#C9B458", 0.45, "#9FA04A", 5, 0.1, (1, 1, 1))
RUAS = mat("ruas", "#8B7A35", 0.6)
HITAM = mat("hitam", "#15100E", 0.25)
SENAR = mat("senar", "#F4F7FA", 0.3)
SOL = mat("sol", "#F5F3EC", 0.6, "#E4E0D2", 20, 0.05)
BIRU = mat("biru", "#1E73D8", 0.4)
KAYU = mat("kayu", "#9A7049", 0.75, "#6F4C2E", 5, 0.5, (1, 9, 9))
DAUN = mat("daun", "#4E9A34", 0.45, "#6DB843", 4, 0.1)
DAUN2 = mat("daun2", "#3C7F33", 0.7, "#5FA244", 3, 0.6)
DAUN3 = mat("daun3", "#5B9B3B", 0.7, "#86BC4C", 3, 0.6)
BATANG = mat("batang", "#7A6040", 0.9, "#5B452C", 10, 0.6)
BUKIT = mat("bukit", "#7FA9A0", 1.0, "#6C9A8C", 0.3)
TETES = mat("tetes", "#EAF7FF", 0.05, Transmission_Weight=0.9, IOR=1.33)


# ---------- tanah, air, rumput ----------
def halus(a, b, x):
    t = max(0, min(1, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def tinggi(x, y):
    tepi = 0.25 * math.sin(x * 0.9) + 0.18 * math.sin(x * 2.3 + 1)
    z = -1.3 * halus(0.75 + tepi, 2.1 + tepi, y) + 1.45 * halus(9.2 - tepi, 11.4 - tepi, y)
    z += max(0, y - 15) * 0.09
    return z + 0.07 * noise.noise((x * 0.8, y * 0.8, 0)) + 0.02 * noise.noise((x * 4, y * 4, 3))


bm = bmesh.new()
nx, ny = 150, 190
g = [[bm.verts.new((x := -15 + 30 * i / nx, y := -8 + 34 * j / ny, tinggi(x, y))) for i in range(nx + 1)] for j in range(ny + 1)]
for j in range(ny):
    for i in range(nx):
        bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]))
TANAH = mat("tanah", "#5E8A34", 0.95)
nt = TANAH.node_tree
geo, sep, ramp = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeValToRGB")
mr = nt.nodes.new("ShaderNodeMapRange")
mr.inputs[1].default_value, mr.inputs[2].default_value = -0.45, 0.1
ramp.color_ramp.elements[0].color = (*hx("#6E5236"), 1)
ramp.color_ramp.elements[1].color = (*hx("#5C8A33"), 1)
nt.links.new(geo.outputs["Position"], sep.inputs[0])
nt.links.new(sep.outputs[2], mr.inputs[0])
nt.links.new(mr.outputs[0], ramp.inputs[0])
nt.links.new(ramp.outputs[0], next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"])
tanah = add("tanah", bm, TANAH)

AIR = mat("air", "#1F7F7A", 0.06, None, 1.6, 0.35, (1, 2.4, 1), IOR=1.33, Specular_IOR_Level=0.9)
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=20)
add("air", bm, AIR, Matrix.Translation((0, 5, -0.26)))

RUMPUT = mat("rumput", "#5E9E35", 0.6)
nt = RUMPUT.node_tree
oi, rp = nt.nodes.new("ShaderNodeObjectInfo"), nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].color = (*hx("#4C8A2B"), 1)
rp.color_ramp.elements[1].color = (*hx("#A2C64E"), 1)
nt.links.new(oi.outputs["Random"], rp.inputs[0])
nt.links.new(rp.outputs[0], next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"])
bm = bmesh.new()
for _ in range(11):
    a, l, w = random.uniform(0, 6.28), random.uniform(0.09, 0.2), random.uniform(0.005, 0.009)
    o, d, n = Vector((random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05), 0)), Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    prev = None
    for k in range(5):
        t = k / 4
        c = o + d * (l * 0.55 * t * t) + Vector((0, 0, l * t * (1 - 0.18 * t)))
        ww = w * (1 - t * 0.95)
        cur = (bm.verts.new(c - n * ww), bm.verts.new(c + n * ww))
        if prev:
            bm.faces.new((prev[0], prev[1], cur[1], cur[0]))
        prev = cur
rumpun = add("rumpun", bm, RUMPUT, Matrix.Translation((0, -60, 0)))

ng = bpy.data.node_groups.new("sebar", "GeometryNodeTree")
ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
N, L = ng.nodes, ng.links
gi, go = N.new("NodeGroupInput"), N.new("NodeGroupOutput")
dp = N.new("GeometryNodeDistributePointsOnFaces")
dp.inputs["Density"].default_value = 260
pos, sx, cmp = N.new("GeometryNodeInputPosition"), N.new("ShaderNodeSeparateXYZ"), N.new("FunctionNodeCompare")
cmp.data_type, cmp.operation = "FLOAT", "GREATER_THAN"
cmp.inputs[1].default_value = -0.1
ob = N.new("GeometryNodeObjectInfo")
ob.inputs["Object"].default_value = rumpun
ob.inputs["As Instance"].default_value = True
iop, jn = N.new("GeometryNodeInstanceOnPoints"), N.new("GeometryNodeJoinGeometry")
rv = N.new("FunctionNodeRandomValue")
rv.data_type = "FLOAT_VECTOR"
aktif = lambda kumpulan: [s for s in kumpulan if s.enabled]
aktif(rv.inputs)[0].default_value, aktif(rv.inputs)[1].default_value = (-0.2, -0.2, 0), (0.2, 0.2, 6.28)
rs = N.new("FunctionNodeRandomValue")
rs.data_type = "FLOAT"
aktif(rs.inputs)[0].default_value, aktif(rs.inputs)[1].default_value = 0.6, 1.5
L.new(gi.outputs[0], dp.inputs["Mesh"])
L.new(pos.outputs[0], sx.inputs[0])
L.new(sx.outputs[2], cmp.inputs[0])
L.new(cmp.outputs[0], dp.inputs["Selection"])
L.new(dp.outputs["Points"], iop.inputs["Points"])
L.new(ob.outputs["Geometry"], iop.inputs["Instance"])
L.new(aktif(rv.outputs)[0], iop.inputs["Rotation"])
L.new(aktif(rs.outputs)[0], iop.inputs["Scale"])
L.new(iop.outputs[0], jn.inputs[0])
L.new(gi.outputs[0], jn.inputs[0])
L.new(jn.outputs[0], go.inputs[0])
tanah.modifiers.new("rumput", "NODES").node_group = ng
bm = bmesh.new()  # segerombol daun kecil untuk tajuk pohon
for _ in range(7):
    m3 = Matrix.Translation([random.uniform(-0.09, 0.09) for _ in range(3)]) @ Matrix.Rotation(random.uniform(0, 6.28), 4, "Z") @ Matrix.Rotation(random.uniform(-1.1, 1.1), 4, "X")
    bm.faces.new([bm.verts.new(m3 @ Vector(p)) for p in ((0, 0, 0), (0.035, 0.05, 0.012), (0.03, 0.11, 0.01), (0, 0.16, 0), (-0.03, 0.11, 0.01), (-0.035, 0.05, 0.012))])
DAUNAN = RUMPUT.copy()
rm = next(n for n in DAUNAN.node_tree.nodes if n.type == "VALTORGB")
rm.color_ramp.elements[0].color, rm.color_ramp.elements[1].color = (*hx("#2F6B2A"), 1), (*hx("#8DBB45"), 1)
gerombol = add("gerombol", bm, DAUNAN, Matrix.Translation((0, -60, 0)), False)
ng2 = ng.copy()
for n in ng2.nodes:
    if n.type == "OBJECT_INFO":
        n.inputs["Object"].default_value = gerombol
    elif n.type == "DISTRIBUTE_POINTS_ON_FACES":
        n.inputs["Density"].default_value = 75
    elif n.type == "COMPARE":
        n.inputs[1].default_value = -100
    elif n.type == "RANDOM_VALUE" and n.data_type == "FLOAT_VECTOR":
        aktif(n.inputs)[0].default_value, aktif(n.inputs)[1].default_value = (0, 0, 0), (6.28, 6.28, 6.28)


# ---------- tanaman ----------
def daun_pisang(o, arah, panjang, lebar, lengkung, m):
    bm = bmesh.new()
    d, n = Vector((math.cos(arah), math.sin(arah), 0)), Vector((-math.sin(arah), math.cos(arah), 0))
    prev = None
    for k in range(17):
        t = k / 16
        c = Vector(o) + d * (panjang * 0.75 * t) + Vector((0, 0, panjang * (0.95 * t - lengkung * t * t)))
        w = lebar * math.sin(math.pi * min(1, 0.06 + t * 0.94)) ** 0.6 * (0.15 if t < 0.12 else 1)
        cur = (bm.verts.new(c - n * w + Vector((0, 0, w * 0.35))), bm.verts.new(c), bm.verts.new(c + n * w + Vector((0, 0, w * 0.35))))
        if prev:
            bm.faces.new((prev[0], prev[1], cur[1], cur[0]))
            bm.faces.new((prev[1], prev[2], cur[2], cur[1]))
        prev = cur
    add("daun", bm, m)


def pisang(x, y, s):
    z = tinggi(x, y)
    capsule("batang", (x, y, z - 0.1), (x + 0.05 * s, y, z + 1.3 * s), 0.12 * s, 0.07 * s, mat("bp", "#8FA651", 0.6, "#B9A25C", 6, 0.2))
    for i in range(8):
        daun_pisang((x + 0.05 * s, y, z + 1.25 * s), i * 0.785 + random.uniform(-0.25, 0.25), random.uniform(1.2, 1.7) * s, 0.2 * s, random.uniform(0.6, 1.1), DAUN)


def pohon(x, y, s):
    z = tinggi(x, y)
    capsule("batang", (x, y, z - 0.2), (x + 0.1, y, z + 1.7 * s), 0.13 * s, 0.08 * s, BATANG)
    for _ in range(7):
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=4, radius=random.uniform(0.6, 0.95) * s)
        k = random.random() * 50
        for v in bm.verts:
            v.co *= 1 + 0.22 * noise.noise(v.co * 2.6 / s + Vector((k, 0, 0))) + 0.1 * noise.noise(v.co * 8 / s + Vector((0, k, 0)))
        tj = add("tajuk", bm, random.choice((DAUN2, DAUN3)), Matrix.Translation((x + random.uniform(-0.8, 0.8) * s, y + random.uniform(-0.5, 0.5) * s, z + random.uniform(1.8, 2.9) * s)))
        tj.modifiers.new("daun", "NODES").node_group = ng2


pisang(-1.75, 0.35, 1.0)
pisang(2.35, 11.9, 1.5)
for x, y, s in ((-7, 13, 1.5), (-4.3, 12.4, 1.2), (-2.2, 14, 1.6), (0.6, 13.4, 1.2), (4.6, 13.2, 1.5), (7, 12.6, 1.3), (-9.5, 14.5, 1.8), (2.6, 16, 1.9), (9.6, 15, 1.8)):
    pohon(x, y, s)
for x, y, r, h in ((-14, 62, 22, 9), (10, 70, 26, 12), (34, 60, 20, 7), (-38, 66, 24, 8)):
    ball("bukit", (x, y, -1), 1, BUKIT, (r, 10, h))
for _ in range(9):
    x = random.uniform(-3.4, 3.4)
    y = 1.35 + 0.25 * math.sin(x * 0.9)
    if abs(x + 0.4) > 0.8:
        ball("batu", (x, y, -0.25), random.uniform(0.1, 0.24), mat("batu", "#8C8B84", 0.9, "#6B6A64", 6, 0.5), (1.3, 1, 0.7))

# ---------- dermaga ----------
for i in range(9):
    box("papan", (-0.42 + random.uniform(-0.02, 0.02), -0.75 + i * 0.31, 0.13), (1.35, 0.27, 0.05), KAYU, random.uniform(-0.015, 0.015))
for x in (-1.0, 0.16):
    for y in (-0.6, 1.6):
        capsule("tiang", (x, y, -1.4), (x, y, 0.24), 0.05, 0.05, KAYU)

# ---------- tokoh ----------
T = Matrix.Translation((-0.42, -0.1, 0.155)) @ Matrix.Rotation(math.radians(24), 4, "Z")
P = lambda *a: T @ Vector(a)
for s in (-1, 1):
    capsule("paha", (0.095 * s, 0, 0.80), (0.115 * s, -0.03, 0.50), 0.098, 0.088, CELANA, T)
    capsule("betis", (0.115 * s, -0.03, 0.50), (0.115 * s, 0.0, 0.10), 0.062, 0.045, KULIT, T)
    capsule("kaki", (0.115 * s, 0.03, 0.045), (0.125 * s, -0.15, 0.038), 0.045, 0.042, KULIT, T)
capsule("pinggul", (0, 0, 0.80), (0, 0, 0.88), 0.165, 0.165, CELANA, T, 0.8)
capsule("badan", (0, 0, 0.93), (0, -0.01, 1.21), 0.17, 0.185, KAUS, T, 0.8)
capsule("leher", (0, -0.01, 1.32), (0, -0.015, 1.46), 0.055, 0.052, KULIT, T)
ball("kepala", (0, -0.03, 1.57), 0.135, KULIT, (0.95, 0.98, 1.12), T)
for s in (-1, 1):
    ball("mata", (0.05 * s, -0.152, 1.59), 0.017, HITAM, (1, 0.6, 1.35), T)
    ball("telinga", (0.13 * s, -0.02, 1.56), 0.03, KULIT, (0.5, 1, 1.2), T)
    capsule("alis", (0.075 * s, -0.146, 1.645), (0.028 * s, -0.158, 1.632 if s > 0 else 1.655), 0.007, 0.007, HITAM, T)
ball("hidung", (0, -0.17, 1.55), 0.022, KULIT, (1, 1, 1.1), T)
capsule("mulut", (-0.022, -0.155, 1.497), (0.022, -0.155, 1.503), 0.006, 0.006, mat("bibir", "#7A3B2A", 0.6), T)
capsule("lenganL", (0.2, 0, 1.24), (0.29, -0.09, 1.08), 0.068, 0.062, KAUS, T)
capsule("lenganL2", (0.28, -0.08, 1.09), (0.27, -0.31, 1.13), 0.045, 0.036, KULIT, T)
capsule("lenganR", (-0.2, 0, 1.24), (-0.23, -0.12, 1.06), 0.068, 0.062, KAUS, T)
capsule("lenganR2", (-0.23, -0.12, 1.06), (0.1, -0.29, 0.98), 0.045, 0.036, KULIT, T)
ball("tanganL", (0.265, -0.335, 1.145), 0.044, KULIT, (1, 1, 1), T)
ball("tanganR", (0.115, -0.305, 0.98), 0.044, KULIT, (1, 1, 1), T)
bm = bmesh.new()  # caping
prof = [(0.0, 0.235), (0.03, 0.23), (0.14, 0.15), (0.27, 0.055), (0.36, 0.0), (0.355, -0.012), (0.2, 0.07)]
rings = [[bm.verts.new((r * math.cos(a), r * math.sin(a), z)) for a in (2 * math.pi * i / 48 for i in range(48))] for r, z in prof[1:]]
top = bm.verts.new((0, 0, prof[0][1]))
for i in range(48):
    bm.faces.new((top, rings[0][i], rings[0][(i + 1) % 48]))
    for a, b in zip(rings, rings[1:]):
        bm.faces.new((a[i], b[i], b[(i + 1) % 48], a[(i + 1) % 48]))
add("caping", bm, CAPING, T @ Matrix.Translation((0, -0.01, 1.655)) @ Matrix.Rotation(math.radians(-7), 4, "X"))

# ---------- pancingan dan sandal ----------
a, b = P(0.115, -0.305, 0.98), P(0.265, -0.335, 1.145)
arah = (b - a).normalized()
joran = [a - arah * 0.28 + arah * (1.82 * t) + Vector((0, 0, -0.42 * t ** 3)) for t in (i / 24 for i in range(25))]
tali("joran", joran, 0.0165, BAMBU, 0.28)
for i in range(2, 24, 3):
    d = (joran[i + 1] - joran[i]).normalized() * 0.006
    r = 0.0205 * (1 - 0.72 * i / 24)
    capsule("ruas", joran[i] - d, joran[i] + d, r, r, RUAS)
ujung = joran[-1]
sandal = Vector((ujung.x + 0.02, ujung.y, ujung.z - 0.72))
tali("senar", [ujung, ujung + Vector((0.01, 0, -0.35)), sandal + Vector((0, -0.045, 0.075))], 0.0022, SENAR)
gantungan = [sc.collection.objects["senar"]]
S = Matrix.Translation(sandal) @ Matrix.Rotation(math.radians(14), 4, "Y") @ Matrix.Rotation(math.radians(-16), 4, "Z") @ Matrix.Rotation(math.radians(90), 4, "X") @ Matrix.Scale(1.6, 4)
for warna, z0, z1 in ((BIRU, 0.0, 0.012), (SOL, 0.012, 0.034)):
    bm = bmesh.new()
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        y = 0.135 * math.sin(t)
        pts.append(bm.verts.new(((0.05 + 0.011 * y / 0.135) * math.cos(t) + 0.008 * math.cos(y * 12), y, z0)))
    f = bm.faces.new(pts)
    e = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, 0, z1 - z0), verts=[v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    gantungan.append(add("sol", bm, warna, S, False))
for s in (-1, 1):
    gantungan.append(tali("jepit", [S @ Vector(p) for p in ((0.004, 0.072, 0.034), (0.006, 0.066, 0.058), (0.026 * s + 0.004, 0.03, 0.066), (0.046 * s + 0.004, -0.012, 0.055), (0.056 * s + 0.004, -0.04, 0.03))], 0.0085, BIRU))
for i in range(7):
    tetes = ball("tetes", sandal + Vector((random.uniform(-0.05, 0.05), random.uniform(-0.02, 0.02), -0.2 - i * 0.12)), random.uniform(0.006, 0.013), TETES, (1, 1, 1.5))
    gantungan.append(tetes)
ayun = bpy.data.objects.new("ayun", None)  # poros ayunan di ujung pancingan
ayun.location = ujung
sc.collection.objects.link(ayun)
for o in gantungan:
    o.parent = ayun
    o.matrix_parent_inverse = Matrix.Translation(ujung).inverted()

# ---------- cahaya, langit, kamera ----------
w = bpy.data.worlds.new("langit")
sc.world = w
w.use_nodes = True
nt = w.node_tree
bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
tc, sx, rp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeValToRGB")
rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.0, 0.55
rp.color_ramp.elements[0].color = (*hx("#CFEAF7"), 1)
rp.color_ramp.elements[1].color = (*hx("#3F9BE0"), 1)
mp, nz, cr = nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeValToRGB")
mp.inputs["Scale"].default_value = (1.6, 1.6, 4.2)
nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value, nz.inputs["Roughness"].default_value = 1.9, 9, 0.55
cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = 0.52, 0.66
mx = nt.nodes.new("ShaderNodeMix")
mx.data_type = "RGBA"
mx.inputs[7].default_value = (1.05, 1.05, 1.06, 1)
nt.links.new(tc.outputs["Generated"], sx.inputs[0])
nt.links.new(sx.outputs[2], rp.inputs[0])
nt.links.new(tc.outputs["Generated"], mp.inputs[0])
nt.links.new(mp.outputs[0], nz.inputs["Vector"])
nt.links.new(nz.outputs[0], cr.inputs[0])
nt.links.new(cr.outputs[0], mx.inputs[0])
nt.links.new(rp.outputs[0], mx.inputs[6])
nt.links.new(mx.outputs[2], bg.inputs[0])
bg.inputs[1].default_value = 1.0
sun = bpy.data.lights.new("matahari", "SUN")
sun.energy, sun.angle, sun.color = 5.0, math.radians(1.6), (1.0, 0.93, 0.82)
so = bpy.data.objects.new("matahari", sun)
so.rotation_euler = (math.radians(48), math.radians(-6), math.radians(38))
sc.collection.objects.link(so)

cam = bpy.data.cameras.new("kamera")
cam.sensor_fit, cam.sensor_height, cam.lens = "VERTICAL", 24, 35
cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop = True, 6.3, 1.6
co = bpy.data.objects.new("kamera", cam)
eye, look = Vector((0.35, -6.3, 1.55)), Vector((0.02, 0, 1.38))
co.location = eye
co.rotation_euler = (look - eye).to_track_quat("-Z", "Y").to_euler()
sc.collection.objects.link(co)
sc.camera = co

r = sc.render
r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage = ENG, W, H, 100
r.filepath = OUT
r.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"
for lk in ("AgX - Punchy", "Punchy", "AgX - High Contrast"):
    try:
        sc.view_settings.look = lk
        break
    except TypeError:
        pass
sc.view_settings.exposure = 0.6
if ENG == "CYCLES":
    p = bpy.context.preferences.addons["cycles"].preferences
    p.compute_device_type = "OPTIX"
    p.get_devices()
    for d in p.devices:
        d.use = d.type == "OPTIX"
    sc.cycles.device, sc.cycles.samples, sc.cycles.use_denoising = "GPU", SPP, True
    sc.cycles.denoiser, sc.cycles.max_bounces = "OPTIX", 6
    r.use_persistent_data = True
else:
    sc.eevee.taa_render_samples = SPP
    sc.eevee.use_raytracing = True
t0 = time.time()
if DETIK:
    sc.render.fps, sc.frame_start, sc.frame_end = FPS, 1, round(DETIK * FPS)
    for f in range(1, sc.frame_end + 1):
        t = (f - 1) / FPS
        ayun.rotation_euler = (0.05 * math.sin(5.1 * t), 0.2 * math.sin(6.0 * t) * math.exp(-0.35 * t), 0)
        ayun.keyframe_insert("rotation_euler", frame=f)
        maju = t / DETIK
        co.location = eye.lerp(Vector((0.3, -5.5, 1.6)), maju * maju * (3 - 2 * maju))
        co.keyframe_insert("location", frame=f)
    r.filepath = os.path.join(OUT, "####")
    r.use_overwrite, r.use_placeholder = False, False  # lewati frame yang sudah ada
    bpy.ops.render.render(animation=True)
else:
    bpy.ops.render.render(write_still=True)
print(f"HASIL {ENG} {W}x{H} sampel={SPP} detik={DETIK} waktu={time.time() - t0:.1f}s")

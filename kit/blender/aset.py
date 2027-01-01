"""Memakai aset nyata di Blender: model glTF/GLB, tekstur foto, dan langit HDRI.

    from aset import muat, bahan_foto, langit_foto
    ketel = muat("polyhaven:vintage_electric_kettle", tinggi=0.24)   # Empty; dasarnya di z = 0, berpusat di x/y
    ketel.location = (0.4, 1.7, 0.92)
    lantai = bahan_foto("polyhaven:wood_floor", ukuran=1.6)          # 1,6 m per ulangan
    langit_foto("polyhaven:garden_nook", kuat=0.8, putar=120)

Aset diunduh otomatis oleh kit/aset/cari_aset.py bila belum ada. Cari dulu namanya lewat perintah `cari`.
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(AKAR, "kit", "aset"))
from cari_aset import unduh  # noqa: E402

_SUDAH = {}


def semua(o):
    return [o, *o.children_recursive]


def batas(benda):
    """Kotak batas dunia dari sebuah Empty beserta isinya: (min, max)."""
    p = [o.matrix_world @ Vector(c) for o in semua(benda) if o.type == "MESH" for c in o.bound_box]
    return Vector([min(q[i] for q in p) for i in range(3)]), Vector([max(q[i] for q in p) for i in range(3)])


def muat(aset, tinggi=None, lebar=None, putar=0.0, res="1k", buang=()):
    """Model sebagai Empty yang siap ditaruh. Panggilan kedua membuat kembaran ringan (mesh sama).

    putar: derajat supaya mukanya menghadap -Y. buang: potongan nama bagian yang tidak ikut dimuat."""
    adegan = bpy.context.scene
    kunci = (adegan.as_pointer(), aset, res)
    if kunci not in _SUDAH:
        d = unduh(aset, res)
        f = next(os.path.join(d, x) for x in sorted(os.listdir(d)) if x.endswith((".gltf", ".glb")))
        lama = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=f)
        baru = [o for o in bpy.data.objects if o not in lama]
        bpy.context.view_layer.update()
        jala = [(o.data, o.matrix_world.copy(), o.name) for o in baru if o.type == "MESH" and not any(b.lower() in o.name.lower() for b in buang)]
        for o in baru:
            bpy.data.objects.remove(o)
        _SUDAH[kunci] = jala
    g = bpy.data.objects.new(aset.split(":")[1], None)
    adegan.collection.objects.link(g)
    isi = []
    for me, mw, nm in _SUDAH[kunci]:
        o = bpy.data.objects.new(nm, me)
        adegan.collection.objects.link(o)
        o.matrix_world = Matrix.Rotation(math.radians(putar), 4, "Z") @ mw
        isi.append(o)
    bpy.context.view_layer.update()
    p = [o.matrix_world @ Vector(c) for o in isi for c in o.bound_box]
    a, b = (Vector([f(q[i] for q in p) for i in range(3)]) for f in (min, max))
    s = tinggi / (b.z - a.z) if tinggi else lebar / (b.x - a.x) if lebar else 1.0
    M = Matrix.Scale(s, 4) @ Matrix.Translation((-(a.x + b.x) / 2, -(a.y + b.y) / 2, -a.z))
    for o in isi:
        mw = M @ o.matrix_world
        o.parent = g
        o.matrix_parent_inverse = Matrix()
        o.matrix_basis = mw
    g["ukuran"] = [(b - a)[i] * s for i in range(3)]
    return g


def _gambar(p, warna):
    im = bpy.data.images.load(p, check_existing=True)
    im.colorspace_settings.name = "sRGB" if warna else "Non-Color"
    return im


def bahan_foto(aset, ukuran=1.0, res="1k", warna=None, campur=0.0, kasar=None, normal=1.0, ao=0.7, putar=0.0, **k):
    """Bahan dari foto permukaan nyata, menempel menurut koordinat DUNIA (tanpa UV).

    ukuran: meter per ulangan. warna + campur: mewarnai ulang tanpa kehilangan teksturnya. kasar: pengali kekasaran."""
    nama = f"foto-{aset}-{ukuran}-{warna}-{campur}-{putar}"
    if nama in bpy.data.materials:
        return bpy.data.materials[nama]
    d = unduh(aset, res)
    m = bpy.data.materials.new(nama)
    if not m.node_tree:
        m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    g, mp = N("ShaderNodeNewGeometry"), N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / ukuran,) * 3
    mp.inputs["Rotation"].default_value = (0, 0, math.radians(putar))
    L(g.outputs["Position"], mp.inputs[0])

    def foto(nm, warna_):
        t = N("ShaderNodeTexImage")
        t.image, t.projection, t.projection_blend = _gambar(os.path.join(d, nm + ".jpg"), warna_), "BOX", 0.15
        L(mp.outputs[0], t.inputs[0])
        return t.outputs[0]

    ada = lambda nm: os.path.exists(os.path.join(d, nm + ".jpg"))
    c = foto("warna", True)
    if warna:
        h = [int(warna[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        x = N("ShaderNodeMix")
        x.data_type, x.blend_type, x.inputs[0].default_value = "RGBA", "MULTIPLY" if campur < 0 else "MIX", abs(campur)
        x.inputs[7].default_value = (*[v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in h], 1)
        L(c, x.inputs[6])
        c = x.outputs[2]
    if ada("ao") and ao:
        x = N("ShaderNodeMix")
        x.data_type, x.blend_type, x.inputs[0].default_value = "RGBA", "MULTIPLY", ao
        L(c, x.inputs[6]); L(foto("ao", False), x.inputs[7])
        c = x.outputs[2]
    L(c, b.inputs["Base Color"])
    if ada("kasar"):
        r = foto("kasar", False)
        if kasar:
            y = N("ShaderNodeMath")
            y.operation, y.use_clamp, y.inputs[1].default_value = "MULTIPLY", True, kasar
            L(r, y.inputs[0])
            r = y.outputs[0]
        L(r, b.inputs["Roughness"])
    if normal and ada("tinggi"):  # Bump dari peta tinggi: benar untuk proyeksi kotak, tidak seperti normal map bertangen
        y = N("ShaderNodeBump")
        y.inputs["Strength"].default_value, y.inputs["Distance"].default_value = min(1.0, 0.6 * normal), 0.02 * ukuran
        L(foto("tinggi", False), y.inputs["Height"]); L(y.outputs[0], b.inputs["Normal"])
    for kk, v in k.items():
        b.inputs[kk.replace("_", " ")].default_value = v
    return m


def langit_foto(aset, kuat=1.0, putar=0.0, res="2k", latar=None):
    """HDRI sebagai sumber cahaya dan pantulan. latar=(warna hex) mengganti yang terlihat kamera, cahayanya tetap."""
    d = unduh(aset, res)
    f = next(os.path.join(d, x) for x in os.listdir(d) if x.endswith(".hdr"))
    w = bpy.data.worlds.new("langit-foto")
    bpy.context.scene.world = w
    if not w.node_tree:
        w.use_nodes = True
    nt = w.node_tree
    N, L = nt.nodes.new, nt.links.new
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc, mp, e = N("ShaderNodeTexCoord"), N("ShaderNodeMapping"), N("ShaderNodeTexEnvironment")
    mp.inputs["Rotation"].default_value = (0, 0, math.radians(putar))
    e.image = bpy.data.images.load(f, check_existing=True)
    L(tc.outputs["Generated"], mp.inputs[0]); L(mp.outputs[0], e.inputs[0]); L(e.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = kuat
    if latar:
        lp, b2, mx = N("ShaderNodeLightPath"), N("ShaderNodeBackground"), N("ShaderNodeMixShader")
        h = [int(latar[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        b2.inputs[0].default_value = (*[v ** 2.2 for v in h], 1)
        o = next(n for n in nt.nodes if n.type == "OUTPUT_WORLD")
        L(lp.outputs["Is Camera Ray"], mx.inputs[0]); L(bg.outputs[0], mx.inputs[1]); L(b2.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    return w

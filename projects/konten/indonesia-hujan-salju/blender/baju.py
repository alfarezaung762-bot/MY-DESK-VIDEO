"""Tokoh utama berkemeja batik lengan pendek, celana gelap, dan sandal jepit. Permintaan pemilik 31 Desember 2026: jangan memakai baju tidur garis."""
from bersama import *
import pemeran
from pemeran import _tokoh, _sandal_jepit, _ganti, RAMBUT_HERO, KULIT_TERANG
from busana import KHAS, khas
MOTIF = "parang"


def bahan_batik(motif, ubin=.34, lengan=None, kulit=KULIT_TERANG, nama=None):
    """Kain batik dari ubin gambar; motifnya mengikuti atribut 'pola' (meter), jadi ikut meliuk bersama badan. lengan: mulai bagian ini (0-1) menjadi kulit."""
    nama = nama or f"batik-{motif}" + ("-lengan" if lengan else ""); m = bpy.data.materials.get(nama)
    if m: return m
    m = bahan(nama, "#FFFFFF", .78, Sheen_Weight=.25); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); N, L = nt.nodes.new, nt.links.new; a, k, g = N("ShaderNodeAttribute"), N("ShaderNodeVectorMath"), N("ShaderNodeTexImage"); a.attribute_name = "pola"; k.operation = "SCALE"; k.inputs["Scale"].default_value = 1 / ubin; g.image = bpy.data.images.load(os.path.abspath(os.path.join(D, f"../assets/batik/{motif}.png")), check_existing=True); L(a.outputs["Vector"], k.inputs[0]); L(k.outputs[0], g.inputs[0]); w = g.outputs[0]
    if lengan:
        s, x = N("ShaderNodeSeparateXYZ"), N("ShaderNodeMix"); q = N("ShaderNodeMath"); q.operation, q.inputs[1].default_value, x.data_type = "GREATER_THAN", lengan * .5, "RGBA"; x.inputs[7].default_value = (*hx(kulit), 1); L(a.outputs["Vector"], s.inputs[0]); L(s.outputs[1], q.inputs[0]); L(q.outputs[0], x.inputs[0]); L(w, x.inputs[6]); w = x.outputs[2]
    L(w, b.inputs["Base Color"]); return m


def hero(pakaian="batik", nama="hero", rambut="belah", motif=None, beku=False):
    """Wajah, rambut, badan, dan tangan sama seperti tokoh 3D Real Setup 1; hanya bajunya kemeja batik."""
    q = motif or MOTIF; B = bahan_batik(q); bahan_batik(q, nama="kerah-" + B.name)                             # kerah bermotif sama
    o = _tokoh(nama, "stikman", gaya_rambut=rambut, rambut=RAMBUT_HERO, baju=B, celana=bahan("celana-gelap", "#2C3142", .85, Sheen_Weight=.2)); _ganti(o, "lengan", bahan_batik(q, lengan=.46)); _sandal_jepit(o, "#2F7FD1"); o.lentur = .94; o.atur()
    if beku: beku_muka(o)
    return o


def warga(nama, **k):
    """Warga seperti biasa, tetapi batik hanya dipakai tokoh utama supaya ia mudah dikenali."""
    if nama.startswith("kakek"): k.setdefault("baju", bahan("koko-hijau", "#4F8A6B", .8, Sheen_Weight=.2))
    return pemeran.warga(nama, **k)


def orang(nama, **k):
    """Warga biasa atau warga berbusana khas (kebaya, peci, lurik, sekolah), tergantung namanya."""
    return khas(nama, **k) if nama.split("-")[0] in KHAS else warga(nama, **k)


def beku_muka(o):
    """Rambut berselimut salju tipis dan es kecil menggantung di telinga."""
    from salju import bahan_es, bahan_salju
    A, B_, C = o.KEPALA; n = f"tk_{o.nama}_beku"
    for x, y, z, r, u in ((-.13, -.06, .345, .105, (1.15, 1.0, .42)), (.12, -.07, .345, .095, (1.2, 1.0, .42)), (0, .07, .36, .13, (1.2, 1.0, .36)), (-.235, -.02, .265, .06, (.8, 1.1, .55)), (.23, -.02, .265, .06, (.8, 1.1, .55))): bola((x, y, z), r, bahan_salju(), u, o.kepala, 20).name = n
    for s in (-1, 1):
        for d, l in ((-.018, .085), (.016, .125), (.045, .06)): p = V((s * (A + .012), d - .01, -.075)); tabung(p, p - V((0, 0, l)), .014, bahan("es-telinga", "#BFE6FA", .06, Coat_Weight=1, Emission_Color="#58B8F2", Emission_Strength=.2), o.kepala, 10, tumpul=0, r2=.001).name = n

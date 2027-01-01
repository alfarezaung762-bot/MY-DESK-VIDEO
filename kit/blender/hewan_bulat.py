"""Hewan sepasang dengan tokoh_bulat.py: 3D, bergaris tepi tebal, dan bisa bergerak penuh.

    from hewan_bulat import Kucing
    k = Kucing("oren")            # atau Kucing("putih", **PUTIH)
    k.atur(M, lompat=0.0, ekor=t * 3, lirik=(0, 0), kedip=0, kaget=0)     # M: letak dada; hadap +X, atas +Z
lompat 0 = duduk meringkuk, 1 = terentang di udara. Untuk berjalan isi kaki=[4 geseran (x, y, z)].
"""
import math

import numpy as np
from dasar import PI, R, T, V, bahan, bpy, kosong
from mathutils import Matrix
from tokoh_bulat import Jala, _bulat, _pipa, bahan_pola


def _belang(nama, dasar, belang, anyam=0.4):
    """Bulu belang: pita bergelombang mengikuti panjang badan."""
    m = bahan_pola(nama, dasar, belang, 0.075, 0.42, anyam=anyam, kasar=0.9)
    nt = m.node_tree
    if "gelombang" not in nt.nodes:
        a = next(n for n in nt.nodes if n.type == "ATTRIBUTE")
        s = next(n for n in nt.nodes if n.type == "SEPXYZ")
        nz, ad = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeVectorMath")
        nz.name, nz.inputs["Scale"].default_value = "gelombang", 9
        k = nt.nodes.new("ShaderNodeVectorMath")
        k.operation, k.inputs[1].default_value = "MULTIPLY", (0.05, 0.05, 0)
        nt.links.new(a.outputs["Vector"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Color"], k.inputs[0])
        nt.links.new(a.outputs["Vector"], ad.inputs[0]); nt.links.new(k.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], s.inputs[0])
    return m


PUTIH = dict(dasar="#FFFFFF", belang="#FBF7F1", putih="#FFFFFF", mata="#58B4E6", nyala=0.16)


class Kucing:
    def __init__(s, nama="kucing", dasar="#F0A04B", belang="#D9772B", putih="#FFF6E8", mata="#8FC93A", tebal=0.0105, nyala=0.0, anyam=0.4, senyum=False):
        n = lambda x: f"hw_{nama}_{x}"
        B, P, H = _belang("bulu-" + nama, dasar, belang, anyam), bahan("bulu-putih", putih, 0.9), bahan("tinta", "#120D0F", 0.9, Specular_IOR_Level=0.0)
        O = bahan("bulu-polos" + nama, dasar, 0.9)
        for m in (B, P, O, _belang("bulu-kepala" + nama, dasar, belang, 0.0)):  # bulu putih tetap putih di tempat teduh
            b = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED")
            b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = (1, 0.98, 0.95, 1), nyala
        s.kp, s.N = kosong(n("kepala")), 20
        q = np.linspace(0, 1, s.N)
        ang = np.linspace(0, 2 * PI, 20, endpoint=False)
        pl = lambda p, r: np.stack([np.repeat((q * p)[:, None], 20, 1), np.repeat((ang * r)[None], s.N, 0)], -1)
        nol = np.zeros((s.N, 3)); nol[:, 0] = q
        s.rb = 0.092 * (1 - np.abs(2 * q - 1) ** 5 * 0.55) * (1 + 0.10 * np.cos(2 * PI * q))
        s.badan = Jala(n("badan"), _pipa(nol, s.rb), B, None, tebal, pl(0.42, 0.092))
        s.perut = Jala(n("perut"), _pipa(nol, s.rb * 0.8), P, None, 0)
        s.re = 0.030 * (1 - 0.25 * q) * np.clip((1.04 - q) * 9, 0.25, 1)
        s.ekor = Jala(n("ekor"), _pipa(nol, s.re), B, None, tebal * 0.85, pl(0.40, 0.03))
        s.rk = np.where(q > 0.86, 0.037, 0.034)
        s.kaki, s.telapak = [], []
        for i in range(4):
            s.kaki.append(Jala(n(f"kaki{i}"), _pipa(nol, s.rk), B, None, tebal * 0.85, pl(0.16, 0.034)))
            g = kosong(n(f"telapak{i}"))
            j = Jala(n(f"cakar{i}"), _bulat((0.052, 0.042, 0.034)), P, g, tebal * 0.8)
            for o in (j.o, j.g): o.matrix_basis = T((0.012, 0, 0))
            s.telapak.append(g)
        k = s.kp
        a = _bulat((0.128, 0.142, 0.122), 40, 26)
        pol = np.stack([a[..., 2] * 1.0 + 0.3, a[..., 1]], -1)
        Jala(n("muka"), a, _belang("bulu-kepala" + nama, dasar, belang, 0.0), k, tebal * 1.05, np.stack([a[..., 1] * 0.55 + 0.037, a[..., 2]], -1))
        for y in (-1, 1):
            for r, h, x, m, tb in ((0.052, 0.120, 0, O, tebal * 0.9), (0.033, 0.088, 0.018, bahan("dalam-telinga", "#F3B2A6", 0.8), 0)):
                z = np.linspace(0, 1, 8)
                g = np.stack([x + 0 * z, 0 * z, z * h], -1)
                e = Jala(n("telinga"), _pipa(g, r * (1 - z ** 1.4) + 0.004, 14), m, k, tb)
                for o in (e.o, e.g):
                    if o: o.matrix_basis = T((0.004, 0.080 * y, 0.074)) @ R(-22 * y, "X") @ Matrix.Diagonal((0.62, 1, 1, 1))
        for y in (-1, 1):
            c = Jala(n("pipi"), _bulat((0.040, 0.046, 0.036)), P, k)
            c.o.matrix_basis = T((0.108, 0.030 * y, -0.040))
            for z in (-1, 0, 1):
                q3 = np.linspace(0, 1, 6)
                w = np.stack([0.128 + 0.012 * q3 - 0.05 * q3 ** 2, y * (0.055 + 0.135 * q3), -0.040 + 0.024 * z * q3 - 0.012 * q3 ** 2], -1)
                Jala(n("kumis"), _pipa(w, np.full(6, 0.0016), 5), bahan("kumis", "#FFFFFF", 0.5), k)
        for nm, r, p, m in (("dagu", (0.030, 0.034, 0.022), (0.110, 0, -0.066), P), ("hidung", (0.012, 0.017, 0.012), (0.147, 0, -0.018), bahan("hidung", "#E27C84", 0.4))):
            Jala(n(nm), _bulat(r), m, k).o.matrix_basis = T(p)
        if senyum:  # garis mulut melengkung di moncong; untuk gambar dekat
            for y in (-1, 1):
                u = np.linspace(0, 1, 14); yy, zz = y * 0.036 * u, -0.050 - 0.013 * np.sin(PI * np.clip(u * 1.05, 0, 1)) + 0.012 * u ** 2
                xx = 0.108 + 0.040 * np.sqrt(np.clip(1 - ((np.abs(yy) - 0.030) / 0.046) ** 2 - ((zz + 0.040) / 0.036) ** 2, 0.02, 1)) + 0.0015
                Jala(n("garis_senyum"), _pipa(np.stack([xx, yy, zz], -1), 0.0030 * (1 - 0.55 * u ** 3), 8), H, k)
        s.mata = []
        for y in (-1, 1):
            g = kosong(n("mata")); g.parent = k
            g.matrix_basis = T((0.104, 0.054 * y, 0.022)) @ R(24 * y, "Z")
            bg = [Jala(n(x), _bulat(r), m, g) for x, r, m in (("mata_tepi", (0.018, 0.040, 0.046), H), ("mata_iris", (0.022, 0.034, 0.040), bahan("iris-" + mata, mata, 0.25)), ("mata_pupil", (0.0245, 0.021, 0.031), H), ("mata_kilau", (0.006, 0.009, 0.010), bahan("kilau-mata", "#FFFFFF", 0.3, Emission_Color="#FFFFFF", Emission_Strength=0.6)))]
            bg[3].o.matrix_basis = T((0.021, 0.008, 0.014))
            s.mata.append((g, bg))
        s.mulut = kosong(n("mulut")); s.mulut.parent = k
        Jala(n("mulut_isi"), _bulat((0.020, 0.024, 0.024)), bahan("mulut", "#5B1A20", 0.6), s.mulut)
        s.atur(Matrix())

    def atur(s, M, lompat=0.0, ekor=0.0, lirik=(0, 0), kedip=0.0, kaget=0.0, kepala=(0, 0, 0), kaki=None):
        u = lompat
        L = lambda a, b: V(a).lerp(V(b), u)
        pt, dd = L((-0.155, 0, -0.045), (-0.30, 0, -0.03)), V((0, 0, 0))
        tg = L((-0.085, 0, 0.045), (-0.15, 0, 0.045))
        q = np.linspace(0, 1, s.N)[:, None]
        c = 2 * tg - (pt + dd) / 2
        sp = lambda z: np.array([(M @ (V(((1 - a) ** 2 * pt.x + 2 * a * (1 - a) * c.x + a * a * dd.x, 0, (1 - a) ** 2 * pt.z + 2 * a * (1 - a) * c.z + a * a * dd.z + z)))) for a in np.linspace(-0.06, 1.10, s.N).tolist()])
        ax = np.array(M.to_3x3() @ V((0, 1, 0)))
        s.badan.atur(_pipa(sp(0), s.rb, 20, ax))
        s.perut.atur(_pipa(sp(-0.026), s.rb * 0.8, 20, ax))
        pg = [(0.015, 0.058, -0.03), (0.015, -0.058, -0.03), tuple(pt + V((0.02, 0.062, 0))), tuple(pt + V((0.02, -0.062, 0)))]
        tj = [L((0.055, 0.062, -0.168), (0.235, 0.070, -0.015)), L((0.055, -0.062, -0.168), (0.215, -0.085, -0.060)), L((-0.075, 0.088, -0.168), (-0.500, 0.075, -0.115)), L((-0.075, -0.088, -0.168), (-0.480, -0.080, -0.085))]
        for i in range(4):
            a, b = V(pg[i]), tj[i] + V((kaki or [(0, 0, 0)] * 4)[i])
            m = (a + b) / 2 + V((0.045 if i < 2 else 0.055, 0, 0.0)) * (1 - 0.8 * u)
            g = np.array([M @ ((1 - x) ** 2 * a + 2 * x * (1 - x) * (2 * m - (a + b) / 2) + x * x * b) for x in np.linspace(0, 1, s.N).tolist()])
            s.kaki[i].atur(_pipa(g, s.rk, 20, ax))
            s.telapak[i].matrix_world = M @ T(b) @ R((-20 if i < 2 else 65) * u, "Y")
        e = np.linspace(0, 1, s.N).tolist()
        g = np.array([M @ (pt + V((-0.05 - 0.36 * x * (0.55 + 0.45 * u), 0.10 * x * math.sin(ekor + 3.2 * x), 0.01 + (1 - u) * (0.30 * x ** 1.6) + u * (0.12 * x + 0.05 * math.sin(ekor + 4 * x) * x)))) for x in e])
        s.ekor.atur(_pipa(g, s.re, 20, ax))
        s.kp.matrix_world = M @ T(L((0.095, 0, 0.125), (0.150, 0, 0.075))) @ R(kepala[1], "Z") @ R(kepala[0] - 6 * u, "Y") @ R(kepala[2], "X")
        for y, (g, bg) in zip((-1, 1), s.mata):
            b = max(0.10, 1 - kedip)
            for o, r in zip(bg, (1, 1, 1 - 0.45 * kaget, 1)):
                o.o.scale = (1, r * (1 + 0.08 * kaget), r * b * (1 + 0.10 * kaget))
            bg[2].o.location = (0, lirik[0] * 0.010, lirik[1] * 0.008)
            bg[3].o.hide_render = b < 0.5
        s.mulut.matrix_basis = T((0.128, 0, -0.064)) @ Matrix.Scale(max(0.001, kaget), 4)

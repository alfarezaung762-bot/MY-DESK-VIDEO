"""Alat panggung untuk 3D Real Setup 1: kamera per potongan, kamera terbang panjang, jalan tanpa meluncur, molekul, hujan, gelap.

Diambil dari projects/konten/hentikan-waktu/blender/bersama.py yang sudah terbukti di video utuh.

    from panggung import *
    kam, pot, k = syuting(T0, T1, [(12.3, 34, 3.2, mata0, mata1, lihat0, lihat1, fokus, (guling0, guling1), "halus"), ...])
    J = Jalur((0, 0, 0), (2.0, 0, 3.0), (2.4, 0, 3.0, 180), (9, 0, 3.0, 180), p=.22)     # detik, x, y, arah saat diam
    def pada(t):
        v = t + T0; kam(v); gerak(o, J, v, wajah=rupa(v, (0, "senyum"), (2.1, "kaget")), kedip=kedip(v, .8, 1.9))
    pada.periksa = cek(T0, pot, [o], wajah=[(2.0, 4.0, o)])

Semua waktu ditulis dalam detik VIDEO, bukan detik adegan, supaya langsung cocok dengan waktu-kata.json.
"""
import math

import bpy
import numpy as np
from dasar import *
from latar_hidup import kembar, langkah, turun_pinggul
from tokoh_bulat import TokohBulat, campur


def nilai(x, v): return V(x(v)) if callable(x) else V(x)


def syuting(T0, T1, S, getar=(), goyang=.006, lensa=35, isi=6.0):
    """S: (mulai, lensa, bukaan, mata0, mata1, lihat0, lihat1, fokus, (guling0, guling1), cara). Waktu = detik video.
    cara: keluar (bawaan), halus, lurus, masuk. getar: (detik, kuat, lama)."""
    k = Kamera(lensa, 4); li = lampu((0, 0, 0), (0, 0, -1), 1, .9, "#FFF4E6")  # lampu isi lembut ikut kamera supaya wajah tidak separuh gelap
    def f(v):
        i = max(j for j, s in enumerate(S) if s[0] <= v + 1e-6 or j == 0); s = S[i]; b = S[i + 1][0] if i + 1 < len(S) else T1
        u = max(0, min(1, (v - s[0]) / (b - s[0]))); cara = s[9] if len(s) > 9 else "keluar"
        u = {"keluar": .72 * (1 - (1 - u) ** 2.2) + .28 * u, "halus": u * u * (3 - 2 * u), "lurus": u, "masuk": u ** 2.2}[cara]
        L = s[1] if isinstance(s[1], (int, float)) else s[1][0] + (s[1][1] - s[1][0]) * u
        c = k.o.data; c.lens, c.dof.aperture_fstop = L, s[2]
        m, l = nilai(s[3], v).lerp(nilai(s[4], v), u), nilai(s[5], v).lerp(nilai(s[6], v), u)
        a = goyang * 35 / L; o = V((math.sin(v * 1.7 + i) + .5 * math.sin(v * 3.1), math.sin(v * 1.3 + 2 * i), math.sin(v * 2.1 + i) * .8)) * a
        for t, q, lm in getar:
            if t <= v < t + lm: e = q * (1 - (v - t) / lm) ** 2; o += V((math.sin(v * 71), math.sin(v * 59 + 1), math.sin(v * 83 + 2))) * e
        g = s[8] if len(s) > 8 and s[8] else (0, 0)
        k.lihat(m + o * .6, l + o, nilai(s[7], v) if s[7] is not None else l, g[0] + (g[1] - g[0]) * u)
        fk = nilai(s[7], v) if s[7] is not None else l; j = min(3.2, max(.6, (fk - m).length)); li.data.energy = isi * j * j; pl = m + V((0, 0, .45 * j * .5)); li.matrix_world = T(pl) @ (fk - pl).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    return f, [s[0] - T0 for s in S[1:]], k


def cek(T0, pot, tokoh, wajah=(), sambung=(), lompat=(), boleh=(), muncul=(), abaikan=()):
    """Maksud adegan untuk periksa_frame.py, ditulis dalam detik video."""
    return dict(tokoh=list(tokoh), potong=pot, wajah=[(a - T0, b - T0, o) for a, b, o in wajah], sambung=[(n, A, B, a - T0, b - T0, j) for n, A, B, a, b, j in sambung],
                lompat=[(a - T0, b - T0) for a, b in lompat], boleh=[("tangan", "cangkir"), *boleh], muncul=["debu", "asap", "tali", "kopi", *muncul], abaikan=["debu", "hujan", "daun", "burung", "sayap", "kopi", "molekul", "lampu", *abaikan])


def kedip(v, *saat, lama=.11):
    return 1.0 if any(a < v < a + lama for a in saat) else 0.0


def rupa(v, *K, lama=.16):
    """Ekspresi menurut waktu: (detik, nama). Peralihannya halus."""
    w = K[0][1]
    for t, n in K[1:]:
        if v >= t: w = campur(w, n, halus(t, t + lama, v)) if v < t + lama else n
    return w


def berjalan(o, lok, arah, fase, laju=1.0, ayun=1.0, panjang=.2, **pose):
    """Langkah kaki penuh. fase dalam putaran langkah; jarak per putaran = 4 x panjang."""
    kk, kn, naik, ay = langkah(fase, 1.0, 0, panjang); M = T(lok) @ R(arah, "Z") @ Matrix.Scale(o.skala, 4)
    p = dict(kaki_kiri=kk, kaki_kanan=kn, miring=4 * laju, kiri=M @ V((.27, .17 * ay * ayun, .62 + .06 * abs(ay))), kanan=M @ V((-.27, -.17 * ay * ayun, .62 + .06 * abs(ay)))); p.update({a: b for a, b in pose.items() if b is not None})
    p["jongkok"] = p.get("jongkok", 0) + turun_pinggul(p["kaki_kiri"], p["kaki_kanan"]); o.atur(V(lok) + V((0, 0, naik * .5 * o.skala)), arah, **p)


class Jalur:
    """Lintasan berjalan tanpa telapak meluncur. titik: (detik, x, y[, arah saat diam]). Kaki selalu mulai dan berakhir rapat.
    Berputar dilakukan sambil melompat kecil supaya telapak tidak terseret."""
    def __init__(s, *titik, p=.22, tinggi=lambda x, y: 0.0, cara=None):
        s.t, s.p, s.h, s.cara, s.g = titik, p, tinggi, cara or {}, []
        a0 = next((q[3] for q in titik if len(q) > 3), 0)
        for i, (a, b) in enumerate(zip(titik, titik[1:])):
            L = math.hypot(b[1] - a[1], b[2] - a[2])
            if L > .03: ar = math.degrees(math.atan2(b[1] - a[1], -(b[2] - a[2])))
            else: ar = a[3] if len(a) > 3 else a0
            ar = a0 + (ar - a0 + 180) % 360 - 180; n = max(1, round(L / (2 * p))) if L > .03 else 0; s.g.append((a[0], b[0], V((a[1], a[2], 0)), V((b[1], b[2], 0)), L, n, ar)); a0 = ar
    def di(s, v):
        i = max([j for j, q in enumerate(s.g) if q[0] <= v] or [0]); a, b, A, B_, L, n, ar = s.g[i]; u = max(0, min(1, (v - a) / (b - a)))
        c = s.cara.get(i, "halus"); u = u * u * (3 - 2 * u) if c == "halus" else 1 - (1 - u) ** 2 if c == "rem" else u * u if c == "pacu" else u
        lp = A.lerp(B_, u); f = n * PI * u; pj = L / (2 * n) if n else 0; kk, kn, naik, ay = langkah(f / (2 * PI), 1, 0, pj) if n else ((0, 0, 0), (0, 0, 0), 0, 0)
        e = min(1, u * L / .08, (1 - u) * L / .08) if n else 0; ak = math.sqrt(e); kk, kn = (0, kk[1], kk[2] * ak), (0, kn[1], kn[2] * ak); lompat = 0  # akar: telapak tetap terangkat di langkah pertama dan terakhir
        lalu = s.g[i - 1][6] if i else ar; lm = min(.24, .06 + abs(ar - lalu) / 420)
        if v < a + lm and abs(ar - lalu) > 3: q = halus(a, a + lm, v); lompat = .055 * math.sin(PI * (v - a) / lm); ar = lalu + (ar - lalu) * q
        z = max(s.h(lp.x + d, lp.y + e2) for d in (-.42, -.2, 0, .2, .42) for e2 in (-.17, 0, .17)); z0 = s.h(lp.x, lp.y)
        s.maju = e; return lp + V((0, 0, z + .002)), ar, kk, kn, naik * e * .5 + lompat, ay * e


def gerak(o, J, v, kiri=None, kanan=None, ayun=1.0, miring=5, arah=0, naik=0, **k):
    """Gerakkan tokoh sepanjang Jalur. kiri/kanan: titik lokal (x, y, z) terhadap tokoh, atau None untuk ayunan biasa."""
    lp, ar, kk, kn, nk, ay = J.di(v); lok = lp + V((0, 0, nk + naik)); ar += arah; M = T(lok) @ R(ar, "Z") @ Matrix.Scale(o.skala, 4); e = min(1, abs(J.maju) * 1.0)
    a = V((.27 + .02 * e, .19 * ay * ayun, .48 + .16 * e)); b = V((-.27 - .02 * e, -.19 * ay * ayun, .48 + .16 * e))
    kk, kn = k.pop("kaki_kiri", kk), k.pop("kaki_kanan", kn); k["jongkok"] = k.get("jongkok", 0) + turun_pinggul(kk, kn)
    o.atur(lok, ar, miring=miring * e + k.pop("condong", 0), kiri=M @ (a if kiri is None else V(kiri)), kanan=M @ (b if kanan is None else V(kanan)), kaki_kiri=kk, kaki_kanan=kn, **k)
    return M


def loncat(v, t0, t1, a, b, tinggi=.07):
    """Pindah tempat dengan satu loncatan kecil: telapak tidak pernah bergeser di lantai. Kembalikan letak."""
    u = max(0, min(1, (v - t0) / (t1 - t0))); return V(a).lerp(V(b), halus(.16, .84, u)) + V((0, 0, tinggi * math.sin(PI * u)))


def tampak(g, ya):
    """Tampilkan atau sembunyikan sebuah Empty beserta isinya."""
    for o in g.children_recursive: o.hide_render = not ya


def campur_titik(a, b, u): return V(a).lerp(V(b), max(0, min(1, u)))


def _tepi_bola(r, seg=18):
    me = bpy.data.meshes.new("molekul_tepi"); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg * 2 // 3, radius=r); bm.to_mesh(me); bm.free(); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    from tokoh_bulat import _garis
    me.materials.append(_garis()); return me


class Butir:
    """Banyak bola kecil bergaris tepi. pasang=True: molekul udara dua atom (O2)."""
    def __init__(s, n, r=.03, warna="#4FC3F0", pasang=True, nyala=0.0, tepi=1.16, nama="molekul"):
        m = bahan(nama + warna, warna, .25, Coat_Weight=.6, **(dict(Emission_Color=warna, Emission_Strength=nyala) if nyala else {}))
        a = bola((0, 0, -60), r, m, seg=20); b = _tepi_bola(r * tepi); s.o = []; s.m = m; bpy.data.objects.remove(a) if False else None; a.hide_render = True; a.name = nama + "_asal"
        for i in range(n):
            g = []
            for k in ((-1, 1) if pasang else (0,)):
                for j, me in enumerate((a.data, b)):
                    o = kembar(me, nama); o.visible_shadow = j == 0
                    if j: o["tepi"] = True
                    g.append((o, T((k * r * .78, 0, 0))))
            s.o.append(g)
    def atur(s, i, p, putar=(0, 0, 0), skala=1.0):
        skala = float(skala); M = T(p) @ R(putar[0], "Z") @ R(putar[1], "Y") @ Matrix.Scale(max(skala, 1e-4), 4)
        for o, L in s.o[i]: o.matrix_world = M @ L; o.hide_render = bool(skala < .01)


def gelembung(nama="gelembung", warna="#BDEBFF"):
    """Bola udara tembus pandang: tengahnya bening, tepinya terlihat."""
    m = bpy.data.materials.new(nama); m.use_nodes = True if not m.node_tree else m.use_nodes; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new
    o, e, t, x, f, p = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader"), N("ShaderNodeLayerWeight"), N("ShaderNodeMath")
    e.inputs[0].default_value, e.inputs[1].default_value = (*hx(warna), 1), 1.1; f.inputs[0].default_value = .35; p.operation = "MULTIPLY"; p.inputs[1].default_value = .75; p.use_clamp = True
    L = nt.links.new; L(f.outputs["Facing"], p.inputs[0]); L(p.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"
    b = bola((0, 0, 0), 1.0, m, seg=48); b.visible_shadow = False; b.name = nama
    return b


class Hujan:
    """Tetes hujan yang menggantung. `sibak` menggeser tetes yang kena badan; `perbarui(w)` menjatuhkannya."""
    def __init__(s, kotak_=((-3.4, -4.5, .15), (3.4, 11, 4.4)), n=1500, benih=4, r=.0105, hindar=()):
        m = bahan("air-hujan", "#D9F1FF", .0, Transmission_Weight=.92, IOR=1.45, Emission_Color="#8FD3FF", Emission_Strength=.16, Coat_Weight=1.0)
        me = kapsul((0, 0, -50), (0, 0, -49.945), r, r * .35, m, 1, None, 12).data; g = np.random.default_rng(benih); s.a, s.b = np.array(kotak_[0], float), np.array(kotak_[1], float)
        s.p = g.uniform(s.a, s.b, (n, 3))
        for x, y, z, j in hindar: s.p[(np.hypot(s.p[:, 0] - x, s.p[:, 1] - y) < j) & (s.p[:, 2] < z)] = (0, 0, -9)  # jangan ada tetes di dalam badan patung
        s.k = g.uniform(.7, 1.45, n); s.o = [kembar(me, "hujan") for _ in range(n)]
        for o in s.o: o.visible_shadow = False
        for o, p, k in zip(s.o, s.p, s.k): o.matrix_world = T(p) @ Matrix.Scale(k, 4)
        s.lama, s.kam = set(), None
    def sibak(s, titik):
        """titik: [(x, y, zmaks, jari)] tegak, atau [(x, y, z, jari, 'bola')]."""
        titik = [*titik, (*s.kam.o.matrix_world.translation, .55, "b")] if s.kam else titik  # tetes tidak boleh menempel di lensa
        q = s.p.copy(); kena = np.zeros(len(q), bool)
        for t in titik:
            d = q - np.array(t[:3]) if len(t) > 4 else np.concatenate([q[:, :2] - np.array(t[:2]), np.zeros((len(q), 1))], 1); l = np.linalg.norm(d, axis=1) + 1e-6
            k = (l < t[3]) & (True if len(t) > 4 else q[:, 2] < t[2]); q[k] += (d / l[:, None] * (t[3] - l)[:, None])[k]; kena |= k
        k = set(np.nonzero(kena)[0].tolist())
        for i in k | s.lama: s.o[i].matrix_world = T(q[i]) @ Matrix.Scale(s.k[i], 4)
        s.lama = k
    def perbarui(s, w, laju=5.0):
        z = s.a[2] + (s.p[:, 2] - s.a[2] - laju * w) % (s.b[2] - s.a[2])
        if s.kam: c = np.array(s.kam.o.matrix_world.translation); q = np.stack([s.p[:, 0], s.p[:, 1], z], 1) - c; z = np.where((q ** 2).sum(1) < .9 ** 2, -9, z)  # tidak menempel di lensa
        for o, p, zz, k in zip(s.o, s.p, z.tolist(), s.k): o.matrix_world = T((p[0], p[1], zz)) @ Matrix.Diagonal((k, k, k * 2.4, 1))


def payung(M, warna="#F2C14E"):
    g = kosong("payung"); g.matrix_world = M; n, L = 8, []; bm = bmesh.new(); c = bm.verts.new((0, 0, .30)); br = []
    for q in (.35, .7, 1.0): br.append([bm.verts.new((.62 * q * (1 - .06 * abs(math.sin(i * PI / 6))) * math.cos(i * PI / 24), .62 * q * (1 - .06 * abs(math.sin(i * PI / 6))) * math.sin(i * PI / 24), .30 - .26 * q ** 2)) for i in range(48)])
    for i in range(48): bm.faces.new((c, br[0][i], br[0][(i + 1) % 48]))
    for a, b in zip(br, br[1:]):
        for i in range(48): bm.faces.new((a[i], b[i], b[(i + 1) % 48], a[(i + 1) % 48]))
    dari_bm("payung_kain", bm, bahan("payung" + warna, warna, .5, Subsurface_Weight=.1), induk=g); tabung((0, 0, -.62), (0, 0, .36), .011, bahan("logam", "#C9CED4", .25, Metallic=1.0), g, 12).name = "payung_batang"
    return g


class Jam:
    """Jam dinding dengan jarum detik yang berdetak menurut waktu dunia."""
    def __init__(s, M, r=.21):
        s.g = g = kosong("jam"); g.matrix_world = M @ Matrix.Scale(r / .19, 4); HT = bahan("jarum", "#22252B", .5)
        tabung((0, 0, -.02), (0, 0, .03), .19, bahan("bingkai-jam", "#E5483A", .3, Coat_Weight=.6), g, 56); tabung((0, 0, .03), (0, 0, .034), .165, bahan("muka-jam", "#FFFDF6", .6), g, 56, 0)
        for i in range(12): a = i * PI / 6; kotak((.14 * math.sin(a), .14 * math.cos(a), .038), (.011, .034 if i % 3 == 0 else .018, .006), HT, rot=-30 * i, induk=g, tumpul=0)
        s.j = [kosong("j", g) for _ in range(3)]
        for q, (w, l, z, m) in zip(s.j, ((.016, .095, .045, HT), (.012, .13, .050, HT), (.006, .155, .056, bahan("detik", "#E5382C", .4)))): kotak((0, l * .42, z), (w, l, .006), m, induk=q, tumpul=0)
        tabung((0, 0, .04), (0, 0, .062), .011, bahan("detik", "#E5382C", .4), g, 20, 0)
    def atur(s, w, getar=0.0, jam=6, menit=48):
        d = math.floor(w) + halus(0, .10, w % 1); s.j[2].rotation_euler.z = -math.radians(6 * (d + 41) + getar); s.j[1].rotation_euler.z = -math.radians(menit * 6 + w * .1); s.j[0].rotation_euler.z = -math.radians(jam * 30 + menit * .5)


def bingkai(p, w, h, warna, rot=0, isi=0):
    """Gambar berbingkai di dinding: bukit, matahari, atau ikan sederhana."""
    g = kosong("bingkai"); g.matrix_world = T(p) @ R(rot, "Z") @ R(90, "X"); kotak((0, 0, 0), (w + .06, h + .06, .03), bahan("bingkai-k", "#8A5A35", .5), induk=g); kotak((0, 0, .017), (w, h, .006), bahan("kertas" + warna, warna, .8), induk=g, tumpul=0)
    a, b = (("#F2A541", "#3E8F87"), ("#E9604F", "#2F5F9E"), ("#FFFDF6", "#E9857B"))[isi % 3]
    tabung((w * .16, h * .16, .021), (w * .16, h * .16, .023), min(w, h) * .19, bahan("g" + a, a, .8), g, 32, 0)
    for x, r in ((-.2, .30), (.16, .24)): o = tabung((x * w, -h * .5, .0235 + r * .004), (x * w, -h * .5, .0245 + r * .004), min(w, h) * (r + .16), bahan("g" + b, b, .8), g, 32, 0); o.scale = (1, 1, 1)
    kotak((0, -h * .5 - .045, .02), (w * 1.0, .09, .02), bahan("bingkai-k", "#8A5A35", .5), induk=g, tumpul=0)


class Cipratan:
    """Kopi cair dari metaball: lembaran melengkung yang tepinya pecah menjadi butir. putar: arah semburan (derajat)."""
    def __init__(s, putar=0, benih=5):
        m = bahan("kopi-cair", "#6E3A18", .06, "#4F260F", 9, Specular_IOR_Level=.6)
        g = np.random.default_rng(benih); s.mb = bpy.data.metaballs.new("kopi"); s.mb.resolution, s.mb.render_resolution, s.mb.threshold = .02, .0080, .45
        s.o = taut(bpy.data.objects.new("kopi", s.mb)); s.mb.materials.append(m); E = []; A, K = 27, 24
        for i in range(A):
            a = i / (A - 1); ta = math.radians(8 + 60 * a); pj = .80 + .17 * math.sin(a * 8.0) + .05 * math.sin(a * 19 + 1)
            for k in range(K):
                q = k / (K - 1); l = (.05 + .95 * q) * pj
                E.append(((math.cos(ta) * l * .92, .26 * (a - .6) * q + .035 * math.sin(a * 7 + q * 5), math.sin(ta) * l * .95), .0185 - .0052 * q + (.003 if k == K - 1 and i % 3 == 0 else 0), .03 * (1 - q)))
            if i % 3 == 0:
                for k in range(3): l = pj * (1.06 + .10 * k + g.uniform(0, .04)); E.append(((math.cos(ta) * l * .92 + g.normal(0, .02), .32 * (a - .35) + g.normal(0, .03), math.sin(ta) * l * .95 + g.normal(0, .02)), .0135 - .0026 * k, 0))
        for _ in range(16): ta, l = math.radians(g.uniform(-5, 80)), g.uniform(.6, 1.35); E.append(((math.cos(ta) * l, g.uniform(-.25, .3), math.sin(ta) * l), g.uniform(.006, .011), 0))
        P = R(putar, "Z").to_3x3(); s.d = [(P @ V(v), r, d) for v, r, d in E]; s.e = [s.mb.elements.new() for _ in E]
    def atur(s, asal, u, jatuh=0.0, lantai=.03):
        """u: 0 baru keluar, 1 bentuk penuh. jatuh: detik sejak waktu bergerak lagi (tetes jatuh sampai lantai)."""
        s.o.hide_render = u <= 0 or jatuh > .75
        for e, (v, r, d) in zip(s.e, s.d):
            x = max(0, u - d); p = V(asal) + v * x * .56 + V((0, 0, -.105 * x * x)); rr = r * 2.0 * min(1, x * 9 + .2)
            if jatuh: p += v * jatuh * .5 + V((0, 0, -4.9 * jatuh * jatuh)); rr *= 1 if p.z > lantai else max(.02, 1 - 5 * (jatuh - .2)); p.z = max(p.z, lantai)
            e.co, e.radius = p, max(.001, rr)


def cangkir(m, isi=True):
    g = kosong("cangkir"); bm = bmesh.new(); prof = [(.050, 0), (.060, .006), (.066, .06), (.069, .120), (.065, .124), (.061, .118), (.058, .02), (.02, .014)]; n = 48
    vs = [[bm.verts.new((r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z)) for i in range(n)] for r, z in prof]
    for a, b in zip(vs, vs[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(vs[-1]); bm.faces.new(vs[0][::-1]); dari_bm("cangkir_isi", bm, m, induk=g)
    tali([(.064 + .044 * math.sin(a), 0, .062 + .040 * math.cos(a)) for a in np.linspace(.15, PI - .15, 18)], .0105, m, induk=g).name = "cangkir_gagang"
    k = tabung((0, 0, .098), (0, 0, .101), .0600, bahan("kopi-atas", "#4A2410", .08, Specular_IOR_Level=.7), g, 40, 0); k.name = "cangkir_kopi"; g["kopi"] = k.name
    return g, k


class Redup:
    """Memadamkan seluruh dunia, menyisakan mata tokoh. u: 0 terang, 1 gelap."""
    def __init__(s, o):
        s.l = [(x.data, x.data.energy) for x in bpy.data.objects if x.type == "LIGHT"]; w = bpy.context.scene.world.node_tree; s.bg = next(n for n in w.nodes if n.type == "BACKGROUND"); s.k = s.bg.inputs[1].default_value; s.isi = s.l[-1][0]; s.m = []
        for q, w_ in ((o.putih, "#FFFFFF"), (o.kilau, "#FFFFFF")):
            m = q[0].j.o.data.materials[0].copy(); b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Emission Color"].default_value = (1, 1, 1, 1); s.m.append(b)
            for x in q: x.j.o.data.materials[0] = m
        s.air = [(b, b.inputs["Emission Strength"].default_value) for n_ in ("air-hujan",) if n_ in bpy.data.materials for b in bpy.data.materials[n_].node_tree.nodes if b.type == "BSDF_PRINCIPLED"]
        s.nyala = [(e, e.inputs[1].default_value) for mt in bpy.data.materials if mt.node_tree and mt.name.startswith(("debu", "asap")) for e in mt.node_tree.nodes if e.type == "EMISSION"]
    def atur(s, u, mata=1.0):
        t = (1 - u) ** 2
        for d, e in s.l[:-1]: d.energy = e * t
        s.isi.energy *= max(t, .012 * u); s.bg.inputs[1].default_value = s.k * max(t, .0006)
        for b in s.m: b.inputs["Emission Strength"].default_value = mata * u
        for b, e in s.air: b.inputs["Emission Strength"].default_value = e * t


def tirai_gelap(a, b, lapis=(.22, .30, .45, .985)):
    """Kotak gelap bertepi lembut: tempat yang tidak punya foton."""
    m = [bahan_nyala("gelap", "#020308", 1.0, q) for q in lapis]; g = []
    for i, q in enumerate(m): e = .12 - .038 * i; c = (V(a) + V(b)) / 2; s = V(b) - V(a) + V((2 * e, 2 * e, 2 * e)); o = kotak((c.x, c.y, max(c.z, s.z / 2 + .004)), s, q, tumpul=0); o.name = "gelap_kotak"; o.visible_shadow = False; g.append(o)
    return g


# ------------------------------------------------------------ gerak kamera panjang
class Lintasan:
    """Kurva mulus lewat titik (detik, nilai[, laju]) untuk kamera yang terbang panjang. Isian ketiga = laju di titik itu; nol = berhenti tanpa memantul.
    aman=True (bawaan): tidak pernah melewati titiknya. aman=False: lajunya rata-rata tetangga, lebih mengalir, tetapi bisa sedikit melewati titik."""

    def __init__(s, *q, aman=True):
        s.t = np.array([a[0] for a in q], float); s.p = np.array([np.atleast_1d(np.array(a[1], float)) for a in q]); h = np.diff(s.t); d = np.diff(s.p, axis=0) / h[:, None]; s.m = np.zeros_like(s.p)
        if aman: x = d[:-1] * d[1:]; s.m[1:-1] = np.where(x > 0, 2 * x / np.where(np.abs(d[:-1] + d[1:]) < 1e-9, 1, d[:-1] + d[1:]), 0)
        else: s.m[1:-1] = (d[:-1] * h[1:, None] + d[1:] * h[:-1, None]) / (h[:-1] + h[1:])[:, None]; s.m[0], s.m[-1] = d[0], d[-1]
        for i, a in enumerate(q):
            if len(a) > 2: s.m[i] = np.atleast_1d(np.array(a[2], float))

    def __call__(s, v):
        i = int(np.clip(np.searchsorted(s.t, v, "right") - 1, 0, len(s.t) - 2)); h = s.t[i + 1] - s.t[i]; u = min(1.0, max(0.0, (v - s.t[i]) / h))
        r = (2 * u ** 3 - 3 * u * u + 1) * s.p[i] + (u ** 3 - 2 * u * u + u) * h * s.m[i] + (3 * u * u - 2 * u ** 3) * s.p[i + 1] + (u ** 3 - u * u) * h * s.m[i + 1]
        return float(r[0]) if len(r) == 1 else V(r.tolist())


def arah_ke(tengok, angguk):
    """Arah pandang dari derajat: tengok 0 = ke +Y, positif ke kiri; angguk positif ke atas."""
    a, b = math.radians(tengok), math.radians(angguk); return V((-math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)))

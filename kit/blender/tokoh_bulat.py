"""3D Real Setup 1: tokoh 3D berkepala bulat besar dengan garis tepi hitam tebal, untuk dunia yang realistis.

Semua bagian adalah bentuk 3D sungguhan, jadi kamera bebas memutar 360 derajat. Wajah digambar sebagai
bentuk yang menempel di permukaan kepala, sehingga tajam di jarak berapa pun dan ekspresinya berubah halus.

    from tokoh_bulat import TokohBulat, campur
    o = TokohBulat("hero")
    o.atur((0, 0, 0), arah=10, wajah="senyum", lirik=(0.3, 0), kanan=(-0.2, -0.4, 1.0))
    o.atur(..., wajah=campur("senyum", "kaget", halus(9.7, 9.9, t)))

Menghadap -Y. arah > 0 menoleh ke +X. kiri/kanan = letak tangan (dunia); kaki_kiri/kaki_kanan = geser telapak (lokal).
Butuh dasar.py proyek di sys.path. Pemeriksaan otomatisnya ada di periksa_frame.py.
"""
import math

import bpy
import numpy as np
from dasar import PI, R, T, V, bahan, hx, kosong, taut
from mathutils import Matrix

WAJAH = {  # buka mata, besar pupil, miring alis, tinggi alis, lebar mulut, lengkung, menganga, bulat, pipi
    "datar": (1.0, 1.0, 0.0, 0.0, 0.044, 0.02, 0.0, 0.0, 0.0),
    "senyum": (0.96, 1.05, 0.05, 0.1, 0.068, 0.55, 0.0, 0.0, 0.7),
    "tawa": (0.80, 1.05, 0.1, 0.5, 0.090, 0.75, 0.85, 0.0, 1.0),
    "nikmat": (0.0, 1.0, 0.1, 0.35, 0.050, 0.6, 0.0, 0.0, 1.0),
    "kaget": (1.42, 0.60, 0.15, 1.25, 0.040, 0.0, 1.0, 1.0, 0.0),
    "bingung": (1.08, 0.85, 0.55, 0.55, 0.036, -0.25, 0.0, 0.0, 0.0),
    "kesal": (0.72, 0.9, -1.0, -0.4, 0.046, -0.6, 0.0, 0.0, 0.0),
    "sedih": (0.85, 1.0, 1.0, 0.2, 0.042, -0.6, 0.0, 0.0, 0.0),
    "ngeri": (1.35, 0.45, 0.8, 0.9, 0.072, -0.35, 0.45, 0.0, 0.0),
}


def campur(a, b, u):
    """Peralihan halus antara dua ekspresi (nama atau hasil campur sebelumnya)."""
    a, b = (np.array(WAJAH[x] if isinstance(x, str) else x, float) for x in (a, b))
    return a + (b - a) * max(0.0, min(1.0, u))


# ---------------------------------------------------------------- bahan
def _garis():
    m = bpy.data.materials.get("garis-tepi")
    if m:
        return m
    m = bpy.data.materials.new("garis-tepi")
    if not m.node_tree:
        m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o, x, t, e, g = (nt.nodes.new("ShaderNode" + n) for n in ("OutputMaterial", "MixShader", "BsdfTransparent", "Emission", "NewGeometry"))
    e.inputs[0].default_value = (*hx("#120E10"), 1)
    L = nt.links.new
    L(g.outputs["Backfacing"], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0])
    return m


def bahan_pola(nama, dasar, garis=None, jarak=0.05, tebal=0.3, jenis="garis", garis2=None, kasar=0.8, anyam=0.25):
    """Kain bermotif. Motif mengikuti atribut 'pola' (u, v dalam meter), jadi ikut meliuk bersama lengan dan kaki.
    jenis: garis, kotak, atau titik."""
    m = bpy.data.materials.get(nama)
    if m:
        return m
    m = bpy.data.materials.new(nama)
    if not m.node_tree:
        m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Roughness"].default_value, b.inputs["Sheen Weight"].default_value = kasar, 0.25
    a, s = N("ShaderNodeAttribute"), N("ShaderNodeSeparateXYZ")
    a.attribute_name = "pola"
    L(a.outputs["Vector"], s.inputs[0])

    def M(op, x, y=None):
        n = N("ShaderNodeMath")
        n.operation = op
        for i, q in enumerate((x, y)):
            if isinstance(q, (int, float)):
                n.inputs[i].default_value = q
            elif q is not None:
                L(q, n.inputs[i])
        return n.outputs[0]

    def pita(k, j, w):
        return M("LESS_THAN", M("ABSOLUTE", M("SUBTRACT", M("FRACT", M("DIVIDE", k, j)), 0.5)), w / 2)

    def warnai(c, f, w, kuat=1.0):
        x = N("ShaderNodeMix")
        x.data_type = "RGBA"
        L(M("MULTIPLY", f, kuat), x.inputs[0])
        if isinstance(c, tuple):
            x.inputs[6].default_value = c
        else:
            L(c, x.inputs[6])
        x.inputs[7].default_value = (*hx(w), 1)
        return x.outputs[2]

    u, v = s.outputs[0], s.outputs[1]
    c = (*hx(dasar), 1)
    if garis:
        if jenis == "titik":
            du, dv = (M("SUBTRACT", M("FRACT", M("DIVIDE", k, jarak)), 0.5) for k in (u, v))
            c = warnai(c, M("LESS_THAN", M("ADD", M("MULTIPLY", du, du), M("MULTIPLY", dv, dv)), (tebal / 2) ** 2), garis)
        else:
            c = warnai(c, pita(u, jarak, tebal), garis)
            if jenis == "kotak":
                c = warnai(c, pita(v, jarak, tebal), garis, 0.6)
                if garis2:
                    c = warnai(warnai(c, pita(u, jarak, 0.06), garis2), pita(v, jarak, 0.06), garis2)
        L(c, b.inputs["Base Color"])
    else:
        b.inputs["Base Color"].default_value = c
    w = [N("ShaderNodeTexWave") for _ in (0, 1)]  # serat kain halus
    for q, arah in zip(w, "XY"):
        q.bands_direction, q.inputs["Scale"].default_value = arah, 130
        L(a.outputs["Vector"], q.inputs["Vector"])
    bp = N("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = anyam, 0.002
    L(M("MULTIPLY", w[0].outputs["Fac"], w[1].outputs["Fac"]), bp.inputs["Height"]); L(bp.outputs[0], b.inputs["Normal"])
    return m


# ---------------------------------------------------------------- jala
class Jala:
    """Mesh dari kisi titik yang bisa diperbarui tiap frame, lengkap dengan garis tepi."""

    def __init__(s, nama, P, m, induk=None, tepi=0.0, pola=None, tutup=(True, True), putar=True, warna_tepi=None):
        a, b = P.shape[:2]
        s.bentuk = (a, b)
        kol = b if putar else b - 1
        muka = [(i * b + j, i * b + (j + 1) % b, (i + 1) * b + (j + 1) % b, (i + 1) * b + j) for i in range(a - 1) for j in range(kol)]
        if putar and tutup[0]:
            muka.append(tuple(range(b))[::-1])
        if putar and tutup[1]:
            muka.append(tuple((a - 1) * b + j for j in range(b)))
        me = bpy.data.meshes.new(nama)
        me.from_pydata(P.reshape(-1, 3).tolist(), [], muka)
        me.polygons.foreach_set("use_smooth", [True] * len(muka))
        me.materials.append(m)
        if pola is not None:
            at = me.attributes.new("pola", "FLOAT_VECTOR", "POINT")
            at.data.foreach_set("vector", np.concatenate([pola.reshape(-1, 2), np.zeros((a * b, 1))], 1).astype(np.float32).ravel())
        me.update()
        s.o = taut(bpy.data.objects.new(nama, me))
        s.o.parent = induk
        s.g = garis_tepi(s.o, tepi) if tepi else None

    def atur(s, P):
        s.o.data.vertices.foreach_set("co", np.asarray(P, np.float32).ravel())
        s.o.data.update()


def garis_tepi(o, tebal=0.013):
    """Garis tepi tebal: selubung sedikit lebih besar yang hanya terlihat sisi dalamnya. Tidak membuat bayangan."""
    g = taut(bpy.data.objects.new(o.name + "_tepi", o.data))
    g.parent, g.matrix_basis = o.parent, o.matrix_basis.copy()
    g.data.materials[0] = g.data.materials[0]
    for sl in g.material_slots:
        sl.link = "OBJECT"
        sl.material = _garis()
    d = g.modifiers.new("tebal", "DISPLACE")
    d.strength, d.mid_level = tebal, 0.0
    g.visible_shadow = False
    g["tepi"] = True
    return g


def _pipa(titik, jari, n=20, acuan=(0, 1, 0)):
    """Titik-titik pipa mengikuti garis; jari boleh berubah sepanjang garis."""
    p = np.asarray(titik, float)
    d = np.gradient(p, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    u = np.zeros_like(d)
    q = np.cross(d[0], acuan)
    if np.linalg.norm(q) < 0.1:
        q = np.cross(d[0], (1, 0, 0))
    u[0] = q / np.linalg.norm(q)
    for i in range(1, len(p)):  # bingkai yang tidak memuntir, supaya motif kain tidak ikut terpelintir
        q = u[i - 1] - d[i] * np.dot(u[i - 1], d[i])
        u[i] = q / (np.linalg.norm(q) + 1e-9)
    w = np.cross(d, u)
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    return p[:, None] + np.asarray(jari)[:, None, None] * (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None])


def _sendi(a, t, L1, L2, kutub):
    """Letak siku/lutut. Kembalikan (sendi, ujung, kurang) dengan kurang = meter yang tidak terjangkau."""
    a, t = V(a), V(t)
    d = t - a
    D, m = d.length, (L1 + L2) * 0.995
    kurang = max(0.0, D - m)
    if D > m:
        t, D = a + d * (m / D), m
    D = max(D, 0.02)
    x = d.normalized() if d.length > 1e-6 else V((0, 0, -1))
    k = V(kutub)
    k = k - x * k.dot(x)
    k = k.normalized() if k.length > 1e-5 else V((0, -1, 0))
    c = max(-1.0, min(1.0, (L1 * L1 + D * D - L2 * L2) / (2 * L1 * D)))
    return a + x * (L1 * c) + k * (L1 * math.sqrt(1 - c * c)), t, kurang


class _Tangan:
    """Tangan: bulatan polos yang sedikit lebih besar dari lengan, atau telapak dengan jempol dan jari yang bisa menggenggam.
    Sumbu lokal: X ke arah jempol, Y ke telapak (dibalik untuk tangan kanan), Z ke ujung jari."""
    BESAR = 1.20  # sengaja besar: tangan kecil terlihat seperti lengan buntung di layar HP
    JARI = ((0.040, 0.066), (0.0, 0.072), (-0.040, 0.060))  # letak ke samping, panjang; yang pertama telunjuk

    def __init__(s, n, sisi, x, gaya, m, tebal):
        s.x, s.gaya, s.g, s.pusat = x, gaya, None, kosong(n("letak_tangan_" + sisi))
        besar = gaya == "bulat"
        s.ukuran = 1.0 if besar else s.BESAR
        b = _bulat((0.071, 0.067, 0.072), 28, 20) if besar else _bulat((0.064, 0.038, 0.056), 26, 18, 0.88)
        b[..., 2] += 0.014 if besar else 0.008
        b[..., 1] *= x
        s.telapak = Jala(n("telapak_tangan_" + sisi), b if x > 0 else b[:, ::-1], m, s.pusat, tebal * 0.8)
        nol = np.zeros((11, 3))
        nol[:, 2] = np.linspace(0, 0.05, 11)
        s.jempol = None if besar else Jala(n("jempol_" + sisi), _pipa(nol, np.full(11, 0.02), 14), m, s.pusat, tebal * 0.7)
        s.jari = [Jala(n(f"jari_tangan_{sisi}_{i}"), _pipa(nol, np.full(11, 0.02), 14), m, s.pusat, tebal * 0.7) for i in range(3)]

    @staticmethod
    def _ruas(p0, arah, tekuk, panjang, r):
        """Satu jari: melengkung merata dari `arah` menuju telapak sebesar `tekuk` radian, ujungnya bulat."""
        q = np.linspace(0, 1, 11) ** 0.85
        d, y = np.asarray(arah, float) / np.linalg.norm(arah), np.array([0, 1.0, 0])
        y = y - d * (d @ y)
        y /= np.linalg.norm(y)
        a = tekuk * q
        v = d[None] * np.cos(a)[:, None] + y[None] * np.sin(a)[:, None]
        t = np.concatenate([np.zeros((1, 3)), np.cumsum((v[1:] + v[:-1]) / 2 * (np.diff(q) * panjang)[:, None], 0)])
        return np.asarray(p0, float) + t, r * np.sqrt(np.clip(1 - np.clip((q - 0.70) / 0.305, 0, 1) ** 2, 0.02, 1))

    def atur(s, M, genggam):
        s.pusat.matrix_world = M @ Matrix.Scale(s.ukuran, 4)
        if s.gaya == "bulat":
            genggam = max(1.0, genggam)  # tanpa menunjuk, jarinya tersembunyi di dalam bulatan
        if genggam == s.g:
            return
        s.g, buka, k = genggam, max(0.0, genggam - 1), min(1.0, genggam)  # di atas 1: mengepal dengan (genggam - 1) jari terbuka
        pasang = lambda j, p, r: j.atur(_pipa(p * (1, s.x, 1), r, 14))
        if s.gaya == "bulat":  # jari tumbuh keluar dari bulatan hanya saat menunjuk atau menghitung
            letak = (0.040, np.interp(buka, (2, 3), (-0.008, 0)), -0.040)  # telunjuk di sisi jempol: satu jari di tengah bisa disalahartikan
            for i, (j, sx) in enumerate(zip(s.jari, letak)):
                t = min(1.0, max(0.0, buka - i))
                c = min(1.0, t * 3)  # selagi tersembunyi, jarinya menciut ke tengah supaya tidak menyembul
                pasang(j, *s._ruas((sx * c, 0, 0.012), (sx * 9 * c, 0.04, 1.0), 0.12, 0.020 + 0.142 * t, 0.012 + 0.0145 * c))
            return
        for i, (j, (sx, L)) in enumerate(zip(s.jari, s.JARI)):
            u, t = k, min(1.0, max(0.0, buka - i))
            u = k * (1 - t)
            pasang(j, *s._ruas((sx, -0.004, 0.036), (sx * 3.2 * (1 - u), 0.10, 1.0), 0.25 + 2.75 * u - 0.2 * t, L * (1 + 0.15 * t), 0.0215))
        pasang(s.jempol, *s._ruas((0.046, 0.006, -0.012), (0.95 - 0.75 * k, 0.12 + 0.85 * k, 0.62), 0.25 + 1.1 * k, 0.064, 0.0215))


class TokohBulat:
    LENGAN, KAKI, TELAPAK = 0.255, 0.225, 0.062
    GAYA_TANGAN = "bola"  # "bulat" = bulatan warna kulit 1,3 kali lebar lengan (pilihan pemilik), "jari" = berjari, "sarung" = berjari dan bersarung putih, "bola" = bola gelap kecil yang lama
    GAYA_WAJAH = "kartun"  # "stikman" = kelopak datar, alis garis tebal, mata bulat bertitik saat kaget
    lentur = 0.72  # 0-1; dekat 1 = siku membulat, dipakai untuk lengan polos supaya garis tepi tidak menonjol di lipatan
    KEPALA = (0.275, 0.262, 0.290)

    def __init__(s, nama="tokoh", kulit="#F6DDC0", rambut="#1E1719", gaya_rambut="acak", baju=None, celana=None, alas="#C8382F", tangan="#2A2124", kerah=True, tebal=0.0125, skala=1.0, kurus=1.0, jenggot=False, kain="#E9857B"):
        s.nama, s.skala, s.tebal, s.kurus, s.kain = nama, skala, tebal, kurus, kain
        n = lambda x: f"tk_{nama}_{x}"
        sisi = lambda x: "kiri" if x > 0 else "kanan"
        baju = baju or bahan_pola("piyama", "#3E63B8", "#EAF0FA", 0.046, 0.26)
        celana = celana or baju
        K = bahan("kulit-" + kulit, kulit, 0.62, Subsurface_Weight=0.06)
        H, PU = bahan("tinta", "#120D0F", 0.9, Specular_IOR_Level=0.0), bahan("putih-mata", "#FFFFFF", 0.35)
        TG = bahan("tangan-" + tangan, tangan, 0.6)
        s.akar, s.badan, s.kepala, s.leher = (kosong(n(x)) for x in ("akar", "badan", "kepala", "leher"))
        s.badan.parent, s.leher.parent, s.kepala.parent = s.akar, s.badan, s.leher
        # badan: tong lembut, bagian bawahnya celana
        z = np.linspace(0, 1, 26)
        w = 0.198 * (1 - np.abs(2 * z - 0.86) ** 4.2 * np.where(z > 0.43, 0.42, 0.55)) ** 0.75
        s._w = lambda q: np.interp(q, z, w)
        a = np.linspace(0, 2 * PI, 56, endpoint=False)
        se = lambda x, p: np.sign(x) * np.abs(x) ** p
        P = lambda zz, ww: np.stack([np.outer(ww, se(np.cos(a), 0.88)), np.outer(ww * 0.76, se(np.sin(a), 0.88)), np.repeat((0.47 + 0.42 * zz)[:, None], len(a), 1)], -1)
        pol = lambda zz: np.stack([np.repeat((a * 0.185)[None], len(zz), 0), np.repeat((0.42 * zz)[:, None], len(a), 1)], -1)
        zb, zc = np.linspace(0.20, 1, 22), np.linspace(0, 0.235, 8)
        s.torso = Jala(n("torso"), P(zb, s._w(zb) + 0.006 * np.exp(-((zb - 0.2) * 22) ** 2)), baju, s.badan, tebal, pol(zb))
        s.pinggul = Jala(n("pinggul"), P(zc, s._w(zc) - 0.004), celana, s.badan, tebal, pol(zc))
        if kerah:
            KR = bahan_pola("kerah-" + baju.name, "#EAF0FA", kasar=0.8)
            for x in (-1, 1):
                q = [(0.012 * x, 0.99), (0.115 * x, 1.0), (0.125 * x, 0.90), (0.05 * x, 0.80)]
                s._tempel_dada(n("kerah"), q, KR, 0.016)
            s._tempel_dada(n("lis"), [(-0.004, 0.86), (0.004, 0.86), (0.004, 0.22), (-0.004, 0.22)], H, 0.006)
            for q in (0.70, 0.53, 0.36):
                s._tempel_dada(n("kancing"), [(0.011 * math.cos(b), q + 0.026 * math.sin(b)) for b in np.linspace(0, 2 * PI, 14, endpoint=False)], KR, 0.011)
            s._tempel_dada(n("saku"), [(0.055, 0.74), (0.13, 0.74), (0.13, 0.58), (0.0925, 0.545), (0.055, 0.58)], baju, 0.009, H)
        # kepala
        s.permukaan = lambda u, v, l=0.0: s._kulit(u, v, l)
        uu, vv = np.linspace(0, 2 * PI, 72, endpoint=False), np.linspace(-PI / 2 * 0.985, PI / 2 * 0.985, 40)
        U, W = np.meshgrid(uu, vv)
        s.bola_kepala = Jala(n("muka"), s._kulit(U, W), K, s.kepala, tebal * 1.12)
        for x in (-1, 1) if gaya_rambut != "jilbab" else ():  # telinga tertutup kerudung
            e = Jala(n("telinga"), _bulat((0.045, 0.030, 0.056)), K, s.kepala, tebal * 0.8)
            for o in (e.o, e.g):
                o.matrix_basis = T((x * 0.272, 0.012, -0.035)) @ R(-14 * x, "Y")
        s._rambut(n, bahan("rambut-" + rambut, rambut, 0.62, benjol=0.35, skala=34, regang=(1, 1, 0.2)), gaya_rambut, tebal)
        if jenggot:
            s._jenggot(n, bahan("rambut-" + rambut, rambut), tebal)
        # wajah: tiap bentuk punya jumlah titik tetap supaya bisa berubah halus
        L = lambda x, m, k: _Tempelan(n(x), m, s, k)
        PP, ML, GG, LD = bahan("pipi", "#EE9C86", 0.8), bahan("mulut", "#5B1A20", 0.6), PU, bahan("lidah", "#E2707A", 0.55)
        s.tinta_mata = [L("mata_garis", H, 0.0016) for _ in (0, 1)]
        s.putih = [L("mata_putih", PU, 0.0028) for _ in (0, 1)]
        s.pupil = [L("pupil", H, 0.0040) for _ in (0, 1)]
        s.kilau = [L("kilau", bahan("kilau-mata", "#FFFFFF", 0.3, Emission_Color="#FFFFFF", Emission_Strength=0.6), 0.0052) for _ in (0, 1)]
        s.alis = [L("alis", H, 0.0050) for _ in (0, 1)]
        s.pipi = [L("pipi", PP, 0.0012) for _ in (0, 1)]
        s.mulut, s.gigi, s.lidah, s.bibir = L("mulut", ML, 0.0022), L("gigi", GG, 0.0032), L("lidah", LD, 0.0030), L("bibir", H, 0.0014)
        s.gigi_garis = [L("gigi_garis", H, 0.0043) for _ in range(5)] if s.GAYA_WAJAH == "stikman" else []
        # anggota badan
        s.N = 22
        q = np.linspace(0, 1, s.N)
        ujung = np.where(q > 0.93, 0.055, 0.050)
        s.r_lengan = 0.058 * (1 - q) ** 0.6 * 0.18 + ujung * (1 - 0.0 * q)
        s.r_kaki = np.where(q > 0.92, 0.074, 0.066) + 0.006 * (1 - q)
        s.r_lengan, s.r_kaki = s.r_lengan * (0.45 + 0.55 * kurus), s.r_kaki * (0.45 + 0.55 * kurus)
        ang = np.linspace(0, 2 * PI, 20, endpoint=False)
        pl = lambda r, p: np.stack([np.repeat((ang * r)[None], s.N, 0), np.repeat((q * p)[:, None], 20, 1)], -1)
        nol = np.zeros((s.N, 3))
        nol[:, 2] = -q
        s.lengan = {x: Jala(n("lengan_" + sisi(x)), _pipa(nol, s.r_lengan), baju, None, tebal, pl(0.052, 0.5)) for x in (1, -1)}
        s.tungkai = {x: Jala(n("tungkai_" + sisi(x)), _pipa(nol, s.r_kaki), celana, None, tebal, pl(0.066, 0.42)) for x in (1, -1)}
        s.tangan, s.telapak, s.jari = {}, {}, {}
        AL, SL = bahan("sandal-" + alas, alas, 0.85, benjol=0.35, skala=60, Sheen_Weight=0.4), bahan("sol-rumah", "#F3E9DA", 0.7)
        for x in (1, -1):
            g = kosong(n("tangan_" + sisi(x)))
            if s.GAYA_TANGAN == "bola":
                Jala(n("telapak_tangan_" + sisi(x)), _bulat((0.047, 0.047, 0.052)), TG, g, tebal * 0.7)
                j = Jala(n("jempol_" + sisi(x)), _bulat((0.019, 0.019, 0.031)), TG, g, tebal * 0.6)
                for o in (j.o, j.g):
                    o.matrix_basis = T((-0.030 * x, -0.034, -0.004)) @ R(38, "X") @ R(20 * x, "Y")
            else:
                s.jari[x] = _Tangan(n, sisi(x), x, s.GAYA_TANGAN, bahan("sarung-tangan", "#FBFAF5", 0.75) if s.GAYA_TANGAN == "sarung" else K, tebal)
            s.tangan[x] = g
            f = kosong(n("telapak"))
            b = _bulat((0.074, 0.122, 0.074), pangkat=0.8)
            b[..., 2] = np.where(b[..., 2] < 0, b[..., 2] * 0.42, b[..., 2] * (0.72 + 0.35 * np.clip(-b[..., 1] / 0.122, -0.4, 1)))
            q1 = Jala(n("sandal_" + sisi(x)), b, AL, f, tebal)
            c = _bulat((0.079, 0.128, 0.017), pangkat=0.7)
            q2 = Jala(n("sol_" + sisi(x)), c, SL, f, tebal * 0.8)
            for o in (q1.o, q1.g):
                o.matrix_basis = T((0, -0.042, -s.TELAPAK + 0.046))
            for o in (q2.o, q2.g):
                o.matrix_basis = T((0, -0.042, -s.TELAPAK + 0.017))
            q1.o["telapak"] = q2.o["telapak"] = True
            s.telapak[x] = f
        s.kurang = {}
        s.atur()

    # ------------------------------------------------------------ bentuk
    def _kulit(s, u, v, l=0.0):
        """Titik di permukaan kepala. u = 0 di muka (-Y), v = lintang. l = jarak keluar."""
        rx, ry, rz = s.KEPALA
        c = np.abs(np.cos(v)) ** 0.93
        z = np.sign(np.sin(v)) * np.abs(np.sin(v)) ** 0.96
        g = 1 - 0.055 * np.clip(z, 0, 1) + 0.02 * np.clip(-z, 0, 1)  # rahang sedikit lebih penuh dari dahi
        return np.stack([(rx + l) * g * c * np.sin(u), -(ry + l) * g * c * np.cos(u), (rz + l) * z], -1)

    def muka(s, x, z, l=0.0):
        """Titik wajah dari koordinat datar (x ke +X, z ke atas, meter dari pusat kepala)."""
        rx, ry, rz = s.KEPALA
        x, z = np.asarray(x, float), np.asarray(z, float)
        q = np.clip(z / rz, -0.97, 0.97)
        v = np.arcsin(np.sign(q) * np.abs(q) ** (1 / 0.96))
        g = 1 - 0.055 * np.clip(q, 0, 1) + 0.02 * np.clip(-q, 0, 1)
        u = np.arcsin(np.clip(x / (rx * g * np.cos(v) ** 0.93), -0.97, 0.97))
        return s._kulit(u, v, l)

    def _tempel_dada(s, nama, titik, m, angkat, tepi=None):
        def pd(x, q, l):
            w = s._w(np.array([q]))[0]
            c = max(-0.98, min(0.98, x / w))
            y = -w * 0.76 * (1 - abs(c) ** (2 / 0.88)) ** (0.88 / 2)
            return (x, y - l, 0.47 + 0.42 * q)
        t = np.array(titik, float)
        c = t.mean(0)
        r = [np.array([pd(*(c + (p - c) * k), angkat * (1 if k < 0.99 else 0.25)) for p in t]) for k in (0.02, 0.5, 0.94, 1.0)]
        j = Jala(nama, np.stack(r), m, s.badan, 0.0055, np.stack([np.stack([c[0] + (t[:, 0] - c[0]) * k, 0.42 * (c[1] + (t[:, 1] - c[1]) * k)], -1) for k in (0.02, 0.5, 0.94, 1.0)]), tutup=(True, False))
        return j

    def _rambut(s, n, m, gaya, tebal):
        if gaya is None:
            return
        if gaya == "jilbab":
            return s._jilbab(n, tebal)
        if gaya in ("koma", "belah"):
            return s._rambut_remaja(n, m, gaya, tebal)
        u = np.linspace(0, 2 * PI, 120, endpoint=False)
        d = np.abs((u + PI) % (2 * PI) - PI)  # 0 di depan, PI di belakang
        panjang = {"acak": -0.42, "pendek": -0.28, "panjang": -0.95, "gondrong": -1.05, "kuncir": -0.30, "topi": -0.30}[gaya]
        garis = np.interp(d, [0, 0.55, 0.95, 1.25, 1.75, PI], [0.70, 0.62, 0.40, -0.06, -0.12, panjang])
        if gaya == "gondrong":
            garis = np.interp(d, [0, 0.45, 0.80, 1.0, 1.3, PI], [0.66, 0.58, 0.34, -0.42, -0.85, -1.05])
        garis = garis + 0.035 * np.sin(u * 11 + 1) * (d < 1.0) + 0.03 * np.sin(u * 17) * (d > 1.7)
        t = np.linspace(0, 1, 22)
        V_ = garis[None] + (PI / 2 * 0.985 - garis[None]) * t[:, None]
        tb = 0.040 * np.clip(t * 9, 0, 1)[:, None] ** 0.6 * (1 + 0.16 * np.sin(u * 19 + 3 * np.sin(u * 3)))[None] * (1 - 0.3 * t[:, None])
        P = s._kulit(np.repeat(u[None], len(t), 0), V_, tb + 0.002)
        s.rambut = [Jala(n("rambut"), P, m, s.kepala, tebal, tutup=(False, True))]
        if gaya == "acak":  # jambul bangun tidur
            for a, v, L, bk, r in ((-0.62, 0.80, 0.19, 0.55, 0.070), (-0.20, 0.86, 0.22, 0.45, 0.078), (0.24, 0.84, 0.20, 0.5, 0.074), (0.68, 0.78, 0.17, 0.4, 0.066), (-1.35, 0.85, 0.17, 0.3, 0.066), (1.35, 0.86, 0.17, -0.4, 0.066), (2.7, 0.75, 0.17, 0.4, 0.070), (-2.4, 0.70, 0.17, -0.4, 0.070), (0.4, 1.35, 0.24, 0.9, 0.066), (-1.9, 1.25, 0.20, -0.7, 0.062)):
                p0 = s._kulit(np.array(a), np.array(v), -0.012)
                ar = p0 / np.linalg.norm(p0)
                sm = np.array([math.cos(a), math.sin(a), 0]) * bk
                q = np.linspace(0, 1, 12)
                g = p0 + np.outer(q * L, ar) + np.outer(q ** 2 * L * 0.95, sm) + np.outer(q ** 2 * L * 0.35, (0, 0, -0.5 if v < 1.2 else 0.3))
                s.rambut.append(Jala(n("jambul"), _pipa(g, r * (1 - q ** 1.7) ** 0.8 + 0.002, 16), m, s.kepala, tebal * 0.85))

        helai = lambda t, r, nm="jambul", mt=None: s.rambut.append(Jala(n(nm), _pipa(np.array(t), r, 14), mt or m, s.kepala, tebal * 0.8))
        q = np.linspace(0, 1, 14)
        if gaya == "gondrong":  # helai kusut yang menjuntai sampai bahu, ditambah poni
            for i, a in enumerate((-2.9, -2.45, -2.0, -1.6, -1.22, 1.22, 1.6, 2.0, 2.45, 2.9)):
                p0 = s._kulit(np.array(a), np.array(-0.10), 0.004)
                L = 0.36 + 0.07 * math.sin(i * 2.3)
                kel = np.array([math.sin(a), -math.cos(a), 0]) * 0.055
                helai(p0 + np.outer(q, (0, 0, -L)) + np.outer(np.sin(q * PI) * 0.6 + q * 0.4, kel) + np.outer(np.sin(q * 7 + i) * 0.016, (1, 0.5, 0)), 0.060 * (1 - q ** 2.4) ** 0.8 + 0.004)
            for a, bk, L in ((-0.42, -0.10, 0.20), (-0.12, -0.05, 0.17), (0.20, 0.08, 0.19), (0.52, 0.12, 0.22)):
                x = a + bk * q * 2
                v = 0.95 - (L / 0.29) * 1.15 * q
                helai(s._kulit(x, v, 0.034 * np.sin(q * PI * 0.8 + 0.5)), 0.040 * (1 - q ** 1.8) ** 0.8 + 0.003)
            for a, v, bk in ((-0.9, 1.1, 0.7), (0.9, 1.15, -0.7), (2.6, 1.0, 0.8), (-2.5, 1.0, -0.6)):
                p0 = s._kulit(np.array(a), np.array(v), -0.012)
                helai(p0 + np.outer(q * 0.12, p0 / np.linalg.norm(p0)) + np.outer(q ** 2 * 0.13, np.array([math.cos(a), math.sin(a), -0.5]) * bk), 0.045 * (1 - q ** 1.7) ** 0.8 + 0.002)
        if gaya == "kuncir":
            PT = bahan("pita-rambut", "#E8475B", 0.5)
            Jala(n("jambul"), _bulat((0.055, 0.045, 0.055)), PT, s.kepala, tebal * 0.8).o.matrix_basis = T((0, 0.285, 0.10))
            helai(np.stack([0.02 * np.sin(q * 5), 0.29 + 0.16 * np.sin(q * 2.2), 0.10 - 0.42 * q ** 1.4], -1), 0.030 + 0.050 * np.sin(np.clip(q * 1.1, 0, 1) * PI) ** 0.7)
        if gaya == "topi":
            TP = bahan("topi-" + s.kain, s.kain, 0.75)
            tt = np.linspace(0, 1, 14)
            V2 = (0.30 + (PI / 2 * 0.985 - 0.30) * tt)[:, None] * np.ones((1, len(u)))
            s.rambut.append(Jala(n("rambut_topi"), s._kulit(np.repeat(u[None], 14, 0), V2, 0.058 * np.clip(tt * 14, 0.4, 1)[:, None]), TP, s.kepala, tebal, tutup=(False, True)))
            uu, lb = np.linspace(-1.05, 1.05, 30), np.linspace(0, 1, 5)
            dasar = s._kulit(uu, np.full(30, 0.33), 0.045)
            luar = dasar + np.stack([np.sin(uu) * 0.05, -0.17 * np.cos(uu) ** 0.8, 0 * uu - 0.012], -1)
            P1 = dasar[None] * (1 - lb[:, None, None]) + luar[None] * lb[:, None, None]
            s.rambut.append(Jala(n("rambut_lidah"), np.concatenate([P1, P1[::-1] - np.array([0, 0, 0.014])], 0).transpose(1, 0, 2), TP, s.kepala, tebal * 0.8))

    def _rambut_remaja(s, n, m, gaya, tebal):
        """Rambut remaja: samping dan tengkuk tipis, atas bervolume, tersusun dari helai pipih yang bertumpuk.
        koma = belah samping dengan ujung melengkung; belah = belah tengah."""
        u = np.linspace(0, 2 * PI, 180, endpoint=False)
        d = np.abs((u + PI) % (2 * PI) - PI)
        garis = np.interp(d, [0, 0.55, 0.95, 1.18, 1.36, 1.62, 1.95, PI], [0.86, 0.80, 0.58, 0.12, -0.20, 0.04, -0.06, -0.30]) + 0.014 * np.sin(u * 29) * (d > 1.7)
        t = np.linspace(0, 1, 34)
        V_ = garis[None] + (PI / 2 * 0.985 - garis[None]) * t[:, None]
        tb = np.interp(V_, [-0.45, 0.0, 0.30, 0.60, 0.95, 1.3, 1.6], [0.008, 0.012, 0.022, 0.056, 0.080, 0.092, 0.092]) * np.clip(t * 9, 0, 1)[:, None] ** 0.6 * (1 + 0.06 * np.sin(u * 21 + 3 * np.sin(u * 3)))[None]
        s.rambut = [Jala(n("rambut"), s._kulit(np.repeat(u[None], len(t), 0), V_, tb + 0.002), m, s.kepala, tebal, tutup=(False, True))]
        q, sd = np.linspace(0, 1, 24), np.linspace(0, 2 * PI, 16, endpoint=False)

        def helai(p0, p1, p2, w, h=0.030, runcing=2.0, ujung=None):  # lengkung mulus; pipih mengikuti permukaan kepala
            P = [np.asarray(x, float) for x in (p0, p1, p2)]
            g = np.outer((1 - q) ** 2, P[0]) + np.outer(2 * q * (1 - q), P[1]) + np.outer(q ** 2, P[2])
            if ujung is not None:  # ujungnya melengkung lagi, seperti koma
                g = g + np.outer(np.clip((q - 0.62) / 0.38, 0, 1) ** 2, ujung)
            dr = np.gradient(g, axis=0)
            dr /= np.linalg.norm(dr, axis=1, keepdims=True)
            N = g / np.linalg.norm(g, axis=1, keepdims=True)
            N -= dr * (N * dr).sum(1, keepdims=True)
            N /= np.linalg.norm(N, axis=1, keepdims=True)
            B = np.cross(N, dr)
            k = (np.clip(q * 4, 0, 1) ** 0.5 * 0.45 + 0.55) * (1 - q ** runcing) ** 0.8 + 0.02
            s.rambut.append(Jala(n("jambul"), g[:, None] + (w * k)[:, None, None] * B[:, None] * np.cos(sd)[None, :, None] + (h * k ** 0.7)[:, None, None] * N[:, None] * np.sin(sd)[None, :, None], m, s.kepala, tebal * 0.75))

        K = lambda a, v, l: s._kulit(np.array(float(a)), np.array(float(v)), l)
        M = lambda x, z, l: s.muka(x, z, l)
        # lapisan belakang dan samping: ujungnya sedikit terangkat supaya tidak seperti helm
        for a, v0, v1, w, l in ((3.05, 1.35, 0.16, 0.074, 0.062), (2.45, 1.30, 0.24, 0.070, 0.060), (-2.50, 1.30, 0.22, 0.070, 0.062), (1.95, 1.25, 0.42, 0.062, 0.040), (-1.95, 1.25, 0.40, 0.062, 0.040), (2.78, 1.05, -0.06, 0.056, 0.046), (-2.85, 1.05, -0.08, 0.056, 0.046), (-2.2, 1.0, 0.04, 0.052, 0.044), (2.15, 1.0, 0.06, 0.052, 0.044)):
            helai(K(a, v0, 0.070), K(a + 0.08, (v0 + v1) / 2 + 0.18, 0.135), K(a + 0.14, v1, l), w)
        if gaya == "koma":
            for x0, y0, x1, y1, z1, x2, z2, l, w, uj in ((0.02, 0.06, -0.24, -0.10, 0.40, -0.262, 0.045, 0.040, 0.060, (0.020, -0.010, -0.022)), (0.03, -0.02, -0.21, -0.20, 0.45, -0.222, 0.075, 0.046, 0.058, (0.030, -0.012, -0.020)), (0.05, -0.08, -0.13, -0.27, 0.48, -0.158, 0.112, 0.052, 0.078, (0.044, -0.014, -0.020)), (0.080, -0.12, -0.01, -0.33, 0.49, -0.060, 0.150, 0.054, 0.084, (0.050, -0.012, -0.014))):
                helai((x0, y0, 0.350), (x1, y1, z1), M(x2, z2, l), w, ujung=uj)
            for x0, y0, x1, y1, z1, x2, z2, l, w, uj in ((0.11, 0.04, 0.27, -0.08, 0.38, 0.262, 0.050, 0.036, 0.058, (-0.014, -0.008, -0.018)), (0.09, -0.07, 0.22, -0.22, 0.42, 0.205, 0.120, 0.044, 0.058, (-0.024, -0.010, -0.014))):
                helai((x0, y0, 0.342), (x1, y1, z1), M(x2, z2, l), w, ujung=uj)
        else:
            for x in (-1, 1):
                for x0, y0, x1, y1, z1, x2, z2, l, w, uj in ((0.05, 0.05, 0.27, -0.08, 0.37, 0.262, 0.062, 0.034, 0.056, (0.012, 0, 0.006)), (0.03, -0.03, 0.25, -0.19, 0.42, 0.232, 0.092, 0.044, 0.062, (0.018, -0.006, 0.006)), (0.014, -0.10, 0.150, -0.29, 0.46, 0.172, 0.132, 0.050, 0.064, (0.028, -0.008, 0.004))):
                    helai((x * x0, y0, 0.350 + 0.004 * x), (x * x1, y1, z1), M(x * x2, z2, l), w, ujung=(x * uj[0], uj[1], uj[2]))

    def _jilbab(s, n, tebal):
        """Kerudung: tudung kepala, penutup dagu, dan juntaian di bahu."""
        K = bahan("kerudung-" + s.kain, s.kain, 0.85, Sheen_Weight=0.4)
        u = np.linspace(0, 2 * PI, 96, endpoint=False)
        d = np.abs((u + PI) % (2 * PI) - PI)
        bawah = np.interp(d, [0, 0.45, 0.80, 0.98, 1.15, PI], [0.78, 0.70, 0.42, -0.05, -1.30, -1.30])
        t = np.linspace(0, 1, 20)
        V_ = bawah[None] + (PI / 2 * 0.985 - bawah[None]) * t[:, None]
        s.rambut = [Jala(n("rambut"), s._kulit(np.repeat(u[None], 20, 0), V_, 0.036 * np.clip(t * 8, 0.15, 1)[:, None] ** 0.6), K, s.kepala, tebal, tutup=(False, True))]
        u2 = np.linspace(-1.2, 1.2, 40)
        atas = np.interp(np.abs(u2), [0, 0.45, 0.80, 0.98, 1.2], [-0.80, -0.70, -0.40, 0.05, 0.1])
        V2 = atas[None] + (-1.45 - atas[None]) * t[:, None]
        s.rambut.append(Jala(n("rambut_dagu"), s._kulit(np.repeat(u2[None], 20, 0), V2, 0.034 * np.clip(t * 8, 0.15, 1)[:, None] ** 0.6), K, s.kepala, tebal, putar=False))
        z = np.linspace(0, 1, 12)
        r = 0.14 + 0.115 * z ** 0.8
        P = np.stack([np.outer(r, np.cos(u)) * (1 + 0.03 * np.sin(u * 9)), np.outer(r * 0.86, np.sin(u)) * (1 + 0.03 * np.sin(u * 9)), np.repeat((-0.225 - 0.17 * z)[:, None], 96, 1) - 0.05 * np.outer(z, np.maximum(0, -np.sin(u)))], -1)
        s.rambut.append(Jala(n("rambut_bahu"), P, K, s.leher, tebal, tutup=(False, False)))
        for o in (s.rambut[-1].o, s.rambut[-1].g):
            o.matrix_basis = T((0, 0.004, 0.272))

    def _jenggot(s, n, m, tebal):
        """Jenggot lebat dan kumis tipis; mulut tetap terlihat."""
        u, t = np.linspace(-1.22, 1.22, 60), np.linspace(0, 1, 16)
        atas = np.interp(np.abs(u), [0, 0.22, 0.42, 0.75, 1.22], [-0.66, -0.60, -0.40, -0.22, 0.05])
        P = s._kulit(np.repeat(u[None], 16, 0), atas[None] + (-1.38 - atas[None]) * t[:, None], 0.030 * np.sin(np.clip(t * 1.25 + 0.06, 0, 1) * PI / 2)[:, None] ** 0.6 * (1 + 0.18 * np.sin(u * 21))[None])
        P[..., 2] -= 0.055 * (t[:, None] ** 2) * (1 + 0.5 * np.sin(u * 13)[None]) * np.cos(np.clip(u, -1.2, 1.2))[None]
        s.janggut = Jala(n("jambul"), P, m, s.kepala, tebal * 0.8, putar=False)
        for x in (-1, 1):
            q = np.linspace(0, 1, 12)
            g = s.muka(x * (0.004 + 0.066 * q), -0.083 - 0.030 * q ** 2, 0.006)
            Jala(n("jambul"), _pipa(g, 0.012 * np.sin(np.clip(q * 0.85 + 0.15, 0, 1) * PI) ** 0.6 + 0.002, 10), m, s.kepala, tebal * 0.5)

    def tampil(s, ya=True):
        """Sembunyikan atau tampilkan seluruh tokoh. Panggil sebelum atur()."""
        if getattr(s, "_tampak", True) != ya:
            s._tampak = ya
            s._semua = getattr(s, "_semua", None) or [o for o in bpy.data.objects if o.name.startswith(f"tk_{s.nama}_") and o.type == "MESH"]
            for o in s._semua:
                o.hide_render = not ya
        return ya

    # ------------------------------------------------------------ gerak
    def atur(s, lok=(0, 0, 0), arah=0.0, miring=0.0, samping=0.0, jongkok=0.0, kepala=(0, 0, 0), kiri=None, kanan=None, kaki_kiri=None, kaki_kanan=None,
             wajah="datar", kedip=0.0, lirik=(0, 0), siku=(0.75, 0.55, -0.35), gepeng=0.0, putar_tangan=(0, 0), genggam=0.28):
        """miring: condong ke depan; jongkok: turun (m); kepala: (angguk, tengok, teleng) derajat; gepeng: +memendek, -memanjang.
        genggam: 0 terbuka, 1 mengepal, 2 menunjuk, 3 dan 4 = dua dan tiga jari terbuka; satu nilai atau (kiri, kanan).
        Untuk GAYA_TANGAN "bulat", nilai sampai 1 selalu bulatan polos dan jari baru keluar di atas 1."""
        A = T(lok) @ R(arah, "Z") @ Matrix.Scale(s.skala, 4)
        s.akar.matrix_world = A
        q = 1 - gepeng
        B = T((0, 0, 0.47 - jongkok)) @ R(miring, "X") @ R(samping, "Y") @ Matrix.Diagonal((s.kurus / math.sqrt(q), s.kurus / math.sqrt(q), q, 1)) @ T((0, 0, -0.47))
        s.badan.matrix_basis = B
        s.leher.matrix_basis = T((0, -0.004, 0.875)) @ Matrix.Diagonal((math.sqrt(q) / s.kurus, math.sqrt(q) / s.kurus, 1 / q, 1))
        s.kepala.matrix_basis = R(kepala[1], "Z") @ R(kepala[0], "X") @ R(kepala[2], "Y") @ T((0, 0, 0.272))
        W, A3 = A @ B, A.to_3x3()
        s.W, s.A, s.MK = W, A, W @ s.leher.matrix_basis @ s.kepala.matrix_basis
        k = s.skala
        for x, tuju, pt in ((1, kiri, putar_tangan[0]), (-1, kanan, putar_tangan[1])):
            bh = W @ V((0.150 * x, 0, 0.800))
            tj = V(tuju) if tuju is not None else W @ V((0.262 * x, -0.03, 0.42))
            e, h, s.kurang["tangan", x] = _sendi(bh, tj, s.LENGAN * k, s.LENGAN * k, W.to_3x3() @ V((siku[0] * x, siku[1], siku[2])))
            g = s._liku(bh, e, h)
            ar = (g[-1] - g[-4]) / np.linalg.norm(g[-1] - g[-4])
            g2 = g + (np.linspace(0, 1, s.N)[:, None] ** 3) * (-ar * 0.030 * k)
            s.lengan[x].atur(_pipa(g2, s.r_lengan * k, 20, A3 @ V((0, 1, 0))))
            M = V(ar).to_track_quat("Z", "Y").to_matrix().to_4x4() if abs(ar[2]) < 0.985 else R(arah, "Z") @ (R(180, "X") if ar[2] < 0 else Matrix())
            s.tangan[x].matrix_world = T(h) @ M @ R(pt, "Z") @ Matrix.Scale(k, 4)
            if s.jari:  # jempol ke depan saat lengan turun, ke atas saat ke depan, dan telapak ke depan saat diangkat
                d, sm = V(ar), A3.normalized() @ V((-1, 0, 0))
                j = sm.cross(d) + V((0, 0, 1)) * (d @ sm) ** 2 + sm * x * max(0.0, d.z) * 1.2
                j = (j - d * j.dot(d)).normalized()
                s.jari[x].atur(T(h) @ Matrix((j, d.cross(j), d)).transposed().to_4x4() @ R(pt, "Z") @ Matrix.Scale(k, 4), genggam[0 if x > 0 else 1] if isinstance(genggam, (tuple, list)) else genggam)
        for x, gs in ((1, kaki_kiri), (-1, kaki_kanan)):
            pg = W @ V((0.092 * x, 0, 0.50))
            gs = V(gs or (0, 0, 0))
            tj = A @ (V((0.105 * x, 0, s.TELAPAK)) + gs)
            l, m, s.kurang["kaki", x] = _sendi(pg, tj, s.KAKI * k, s.KAKI * k, A3 @ V((0.25 * x, -1, 0)))
            s.tungkai[x].atur(_pipa(s._liku(pg, l, m), s.r_kaki * k, 20, A3 @ V((0, 1, 0))))
            s.telapak[x].matrix_world = T(m) @ R(arah + 10 * x, "Z") @ R(-min(35, 160 * max(0, gs.z)) if gs.z > 0.01 else 0, "X") @ Matrix.Scale(k, 4)
        s._wajah(np.array(WAJAH[wajah] if isinstance(wajah, str) else wajah, float), kedip, lirik)

    def _liku(s, a, e, h):
        a, e, h = (np.array(p) for p in (a, e, h))
        c = 2 * e - (a + h) / 2
        q = np.linspace(0, 1, s.N)[:, None]
        lk = (1 - q) ** 2 * a + 2 * q * (1 - q) * c + q ** 2 * h
        lurus = np.where(q < 0.5, a + (e - a) * q * 2, e + (h - e) * (q * 2 - 1))
        return lk * s.lentur + lurus * (1 - s.lentur)

    def _wajah_stikman(s, w, kedip, lirik):
        """Wajah sederhana dan dewasa. Tenang: garis kelopak datar dengan setengah lingkaran hitam. Kaget: mata bulat bertitik kecil."""
        buka, pp, am, at, ml, lg, ng, bl, pi = w
        n = _Tempelan.N
        a, u = np.linspace(0, 2 * PI, n, endpoint=False), np.linspace(-1, 1, n // 2)
        us = np.sin(u * PI / 2)
        kd = kedip if isinstance(kedip, (tuple, list)) else (kedip, kedip)
        bulat = max(0.0, min(1.0, (buka - 1.12) / 0.20))
        for i, x in enumerate((1, -1)):
            b, cx, cz = buka * (1 - kd[i]), 0.072 * x, 0.028
            s.kilau[i].sembunyi()
            s.pipi[i].sembunyi()
            if bulat > 0 and b > 0.30:
                r = 0.061 * (0.70 + 0.30 * bulat)
                h, p = r * min(1.0, b / 1.1), 0.0105
                s.putih[i].atur(cx + r * np.cos(a), cz + h * np.sin(a))
                s.tinta_mata[i].atur(cx + (r + 0.0080) * np.cos(a), cz + (h + 0.0080) * np.sin(a))
                s.pupil[i].atur(cx + lirik[0] * (r - 0.018) * 0.75 + p * np.cos(a), cz + lirik[1] * max(0, h - 0.018) * 0.75 + p * np.sin(a))
                z0 = cz + 0.100 + 0.024 * at
            else:
                s.putih[i].sembunyi()
                zl, tutup = cz + 0.014 + 0.012 * lirik[1], b < 0.14
                lk = (0.015 if lg > 0.3 else -0.004) if tutup else 0.005 * max(0.0, lg)
                kel = lambda q: zl + lk * (1 - q * q) - 0.005 * am * q * x
                s.tinta_mata[i].pita(cx + 0.048 * u, kel(u), 0.0096)
                if tutup:
                    s.pupil[i].sembunyi()
                else:
                    q = lirik[0] * 0.34 + 0.63 * us
                    s.pupil[i].isi(cx + 0.048 * q, kel(q), kel(q) - 0.037 * min(1.0, b / 0.8) * np.sqrt(np.clip(1 - us * us, 0, 1)))
                z0 = cz + 0.076 + 0.026 * at
            s.alis[i].pita(cx + 0.048 * u, z0 + 0.003 * (1 - u * u) - 0.033 * am * u * x, 0.0106)
        cz = -0.112
        if ng > 0.06:
            x = ml * us
            atas = cz + lg * 0.022 * (us * us - 0.35) + bl * 0.026 * np.sqrt(np.clip(1 - us * us, 0, 1))
            bawah = atas - ng * (0.050 + bl * 0.028) * np.sqrt(np.clip(1 - us * us, 0, 1))
            if bl < 0.5 and lg < 0:  # meringis: kotak bergigi rapat
                bawah = atas - ng * 0.085 * np.clip(1 - us ** 8, 0, 1) ** 0.5
            s.mulut.isi(x, atas, bawah)
            s.bibir.isi(x * (1 + 0.0085 / ml), atas + 0.0082, bawah - 0.0086)
            sisip = lambda f: (x * f, np.interp(x * f, x, atas), np.interp(x * f, x, bawah))
            if bl < 0.5:
                xg, ag, bg = sisip(0.95)
                gb = np.minimum(ag - 0.0004, np.maximum(bg + 0.0008, ag - (0.020 if lg >= 0 else 0.2)))
                s.gigi.isi(xg, ag - 0.0004, gb)
                for g, f in zip(s.gigi_garis, (-0.62, -0.31, 0.0, 0.31, 0.62)):
                    t = np.linspace(np.interp(f * ml, xg, ag) - 0.0004, np.interp(f * ml, xg, gb), n // 2)
                    g.pita(np.full(n // 2, f * ml), t, 0.0015)
            else:
                for q in (s.gigi, *s.gigi_garis):
                    q.sembunyi()
            if lg < 0 and bl < 0.5:
                s.lidah.sembunyi()
            else:
                xl, al, bb = sisip(0.90)
                s.lidah.isi(xl, bb + 0.0012 + (al - bb) * 0.34 * np.clip(1 - (us * 0.90 / 0.66) ** 2, 0, 1), bb + 0.0012)
        else:
            for q in (s.mulut, s.gigi, s.lidah, *s.gigi_garis):
                q.sembunyi()
            s.bibir.pita(ml * u, cz + lg * 0.022 * (u * u - 0.35) + 0.008 * max(0.0, lg) * u, 0.0092)  # senyum miring sebelah

    def _wajah(s, w, kedip, lirik):
        if s.GAYA_WAJAH == "stikman":
            return s._wajah_stikman(w, kedip, lirik)
        buka, pp, am, at, ml, lg, ng, bl, pi = w
        n = _Tempelan.N
        a = np.linspace(0, 2 * PI, n, endpoint=False)
        buka0, kd = buka, kedip if isinstance(kedip, (tuple, list)) else (kedip, kedip)  # (kiri, kanan) untuk mengintip sebelah mata
        for i, x in enumerate((1, -1)):
            buka = buka0 * (1 - kd[i])
            cx, cz, rw, rh = 0.068 * x, 0.022, 0.050, 0.066
            b = max(buka, 0.0)
            if b > 0.12:
                h = rh * min(b, 1.0) + max(0, b - 1) * rh * 0.5
                lw = rw * (1 + max(0, b - 1) * 0.35)
                ex, ez = np.cos(a), np.sin(a)
                turun = np.where(ez > 0, 1 - 0.35 * max(0, 1 - b), 1)  # kelopak atas turun lebih dulu
                s.putih[i].atur(cx + lw * ex, cz + h * ez * turun)
                s.tinta_mata[i].atur(cx + (lw + 0.0065) * ex, cz + (h + 0.0065) * ez * turun)
                pr = 0.0315 * pp
                lx = cx - 0.010 * x + lirik[0] * (lw - pr) * 0.80
                lz = cz + lirik[1] * max(0, h - pr) * 0.8
                pz = np.clip(lz + pr * 1.18 * np.sin(a), cz - h * 0.985, cz + h * 0.985 * (1 - 0.35 * max(0, 1 - b)))
                s.pupil[i].atur(lx + pr * np.cos(a), pz)
                s.kilau[i].atur(lx + 0.011 * pp + 0.0085 * pp * np.cos(a), np.minimum(lz + 0.015 * pp + 0.0100 * pp * np.sin(a), cz + h * 0.95))
            else:
                for q in (s.putih, s.pupil, s.kilau):
                    q[i].sembunyi()
                u = np.linspace(-1, 1, n // 2)
                s.tinta_mata[i].pita(cx + 0.046 * u, cz - 0.012 + 0.016 * (1 - u * u) * (1 if lg > 0.3 else -0.7), 0.0055)
            u = np.linspace(-1, 1, n // 2)
            z0 = cz + 0.098 + 0.026 * at + (0.012 * max(0, buka - 1))
            s.alis[i].pita(cx + 0.044 * u, z0 + 0.007 * (1 - u * u) - 0.020 * am * u * x, 0.0115 * (1 - 0.45 * np.abs(u) ** 3))
            if pi > 0.02:
                s.pipi[i].atur(0.137 * x + 0.030 * np.cos(a), -0.066 + 0.018 * np.sin(a), pi)
            else:
                s.pipi[i].sembunyi()
        # mulut: tepi atas dan bawah; saat tertutup menjadi garis
        u = np.linspace(-1, 1, n // 2)
        if ng > 0.06:
            u = np.sin(u * PI / 2)  # titik lebih rapat di sudut mulut supaya lengkungnya mulus
        cz = -0.112
        atas = cz + lg * 0.022 * (u * u - 0.35) + bl * 0.026 * np.sqrt(np.clip(1 - u * u, 0, 1))
        bawah = atas - ng * (0.050 * np.sqrt(np.clip(1 - u * u, 0, 1)) + bl * 0.028 * np.sqrt(np.clip(1 - u * u, 0, 1)))
        x = ml * u
        if ng > 0.06:
            s.mulut.isi(x, atas, bawah)
            s.bibir.isi(x * (1 + 0.0065 / ml), atas + 0.0058, bawah - 0.0062)
            sisip = lambda f: (x * f, np.interp(x * f, x, atas), np.interp(x * f, x, bawah))
            if bl < 0.5 and lg > 0:
                xg, ag, bg = sisip(0.95)
                s.gigi.isi(xg, ag - 0.0004, np.minimum(ag - 0.0004, np.maximum(bg + 0.0008, ag - 0.017)))
            else:
                s.gigi.sembunyi()
            xl, al, bb = sisip(0.90)
            s.lidah.isi(xl, bb + 0.0012 + (al - bb) * 0.40 * np.clip(1 - (u * 0.90 / 0.78) ** 2, 0, 1), bb + 0.0012)
        else:
            for q in (s.mulut, s.gigi, s.lidah):
                q.sembunyi()
            s.bibir.pita(x, atas, 0.0066)

    def titik(s, p):
        """Titik lokal badan ke dunia (ikut condong)."""
        return s.W @ V(p)

    def depan_muka(s, l=0.0, z=0.0):
        """Titik di depan wajah, untuk fokus kamera dan pemeriksaan."""
        return s.MK @ V((0, -s.KEPALA[1] - l, z))


def _bulat(r, n=26, m=18, pangkat=1.0):
    v, u = np.linspace(-PI / 2 * 0.98, PI / 2 * 0.98, m), np.linspace(0, 2 * PI, n, endpoint=False)
    f = lambda x: np.sign(x) * np.abs(x) ** pangkat
    return np.stack([r[0] * np.outer(f(np.cos(v)), f(np.cos(u))), r[1] * np.outer(f(np.cos(v)), f(np.sin(u))), r[2] * np.repeat(f(np.sin(v))[:, None], n, 1)], -1)


class _Tempelan:
    """Bentuk datar yang menempel di kulit wajah. Jumlah titik tetap, jadi bisa berubah bentuk tiap frame."""
    N, LAPIS = 40, 5

    def __init__(s, nama, m, tokoh, angkat):
        s.t, s.l = tokoh, angkat
        s.j = Jala(nama, np.zeros((s.LAPIS, s.N, 3)) + np.linspace(0, 1e-4, s.LAPIS)[:, None, None], m, tokoh.kepala, tutup=(True, False))
        s.j.o.visible_shadow = False

    def atur(s, x, z, kuat=1.0):
        s.j.o.hide_render = False
        cx, cz = (x.min() + x.max()) / 2, (z.min() + z.max()) / 2
        k = np.linspace(0.02, 1, s.LAPIS)[:, None]
        s.j.atur(s.t.muka(cx + (x - cx) * k, cz + (z - cz) * k, s.l))

    def isi(s, x, atas, bawah):
        """Isi di antara dua garis (N/2 titik). Untuk bentuk cekung seperti senyum, yang rusak kalau diisi dari tengah."""
        s.j.o.hide_render = False
        k = np.array([0, 0.004, 0.34, 0.67, 1.0])[:, None]  # baris pertama hampir berimpit: arah permukaannya tidak bisa dipercaya
        P = s.t.muka(np.repeat(x[None], s.LAPIS, 0), atas[None] * (1 - k) + bawah[None] * k, s.l)
        s.j.atur(np.concatenate([P, P[:, ::-1]], 1))

    def pita(s, x, z, tebal):
        """Goresan: garis tengah (N/2 titik) dengan ketebalan."""
        s.j.o.hide_render = False
        d = np.stack([np.gradient(x), np.gradient(z)], -1)
        d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        tb = np.broadcast_to(tebal, x.shape) * np.sqrt(np.clip(1 - np.linspace(-1, 1, len(x)) ** 8, 0.05, 1))
        A = np.stack([x - d[:, 1] * tb, z + d[:, 0] * tb], -1)
        B = np.stack([x + d[:, 1] * tb, z - d[:, 0] * tb], -1)
        k = np.linspace(0, 1, s.LAPIS)[:, None, None]
        # lapisan bergerak dari satu sisi goresan ke sisi lain supaya lengkungannya tidak terisi
        P = A[None] * (1 - k) + B[None] * k
        P = np.concatenate([P, P[:, ::-1]], 1)
        s.j.atur(s.t.muka(P[..., 0], P[..., 1], s.l))

    def sembunyi(s):
        s.j.o.hide_render = True


def beku(o, nama=None, buang=True):
    """Jadikan tokoh pada posenya sekarang sebuah patung ringan: (mesh badan, mesh garis tepi).
    Pakai `patung()` untuk menaruhnya. Ratusan patung dari mesh yang sama tidak memberatkan."""
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    nama = nama or o.nama
    hasil = []
    semua = [x for x in bpy.data.objects if x.name.startswith(f"tk_{o.nama}_")]
    balik = o.A.inverted()
    for tepi in (False, True):
        tt, mk, pl, bh, daftar, n = [], [], [], [], [], 0
        for x in semua:
            if x.type != "MESH" or bool(x.get("tepi")) != tepi or x.hide_render:
                continue
            ev = x.evaluated_get(dg)
            me = ev.to_mesh()
            c = np.empty(len(me.vertices) * 3, np.float32)
            me.vertices.foreach_get("co", c)
            M = np.array(balik @ x.matrix_world)
            tt.append(c.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])
            a = me.attributes.get("pola")
            p = np.zeros(len(me.vertices) * 3, np.float32)
            if a:
                a.data.foreach_get("vector", p)
            pl.append(p)
            m = x.material_slots[0].material
            if m not in daftar:
                daftar.append(m)
            mk += [tuple(i + n for i in f.vertices) for f in me.polygons]
            bh += [daftar.index(m)] * len(me.polygons)
            n += len(me.vertices)
            ev.to_mesh_clear()
        me = bpy.data.meshes.new(nama + ("_tepi" if tepi else ""))
        me.from_pydata(np.concatenate(tt).tolist(), [], mk)
        for m in daftar:
            me.materials.append(m)
        me.polygons.foreach_set("material_index", bh)
        me.polygons.foreach_set("use_smooth", [True] * len(mk))
        me.attributes.new("pola", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", np.concatenate(pl))
        me.update()
        hasil.append(me)
    if buang:
        for x in semua:
            bpy.data.objects.remove(x)
    return tuple(hasil)


def patung(jala, M=Matrix(), nama="patung"):
    """Taruh hasil beku() di dunia. Kembalikan Empty yang bisa dipindah."""
    g = kosong(nama)
    g.matrix_world = M
    for i, me in enumerate(jala):
        x = taut(bpy.data.objects.new(nama + ("_tepi" if i else ""), me))
        x.parent = g
        if i:
            x.visible_shadow, x["tepi"] = False, True
    return g

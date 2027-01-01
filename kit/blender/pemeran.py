"""Semua pemeran 3D Real Setup 1, siap pakai: tokoh utama, sepuluh warga, dan dua kucing.

Gambarnya ada di .agents/skills/buat-video/karakter/pemeran-setup-1.md. Butuh dasar.py proyek di sys.path.

    from pemeran import hero, warga, kucing
    o = hero("hoodie", tulisan="2027")          # pakaian: piyama, hoodie, jaket, kaus. rambut: belah, koma
    ibu = warga("ibu"); w = warga("kantor-2")   # akhiran sesudah "-" membuat salinan bernama lain
    c = kucing("persia")                        # atau "putih" (bulat bergaris tepi)

Untuk kerumunan, bekukan: m = beku(warga("gadis")); patung(m, matriks). Ratusan orang tetap ringan.
Wajah bawaannya ala stikman, pilihan pemilik sejak 30 Desember 2026. Isi wajah="kartun" untuk mata besar yang lama.
Tangannya bulatan warna kulit, 1,3 kali lebar lengan. Tangan berjari tersimpan sebagai pilihan: isi pemeran.TANGAN = "jari"
atau "sarung" sebelum memanggil hero(), lalu o.atur(..., genggam=0..1 terbuka sampai mengepal, 2 menunjuk, 3 dan 4 = dua dan tiga jari).
"""
import math
import os

import bpy
import numpy as np
from dasar import PI, R, T, V, Rakit, bahan, bola, hx, kosong, tabung, tali, taut
from hewan_bulat import PUTIH, Kucing
from mathutils import Matrix
from tokoh_bulat import Jala, TokohBulat, _bulat, bahan_pola, garis_tepi

HURUF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "huruf", "roboto-bold.ttf")
KULIT_TERANG, KULIT_SAWO, KULIT_GELAP = "#F6DDC0", "#EFC9A4", "#DDAE82"
RAMBUT_HERO = "#2C2022"
TANGAN = "bulat"


def _kain(nama, warna, kasar=0.8):
    return bahan("kain-" + nama, warna, kasar)


def _tokoh(nama, wajah, **k):
    TokohBulat.GAYA_WAJAH, TokohBulat.GAYA_TANGAN = wajah, TANGAN  # dibaca saat tokoh dibuat dan setiap kali wajahnya digambar
    return TokohBulat(nama, **k)


# ------------------------------------------------------------ warga
def warga(nama, wajah="stikman", **k):
    """Nama: kantor, pelari, gadis, ibu, ibu2, kakek, pedagang, anak, gondrong. Kata kunci lain menimpa cirinya, misalnya kain="#7BB661"."""
    ciri = dict(
        kantor=lambda: dict(baju=_kain("putih", "#F4F6FA"), celana=_kain("abu", "#3B4658"), rambut="#241A17", gaya_rambut="pendek", alas="#3A2A22", tangan="#D9A982", kulit=KULIT_SAWO),
        pelari=lambda: dict(gaya_rambut="pendek", rambut="#2A1C16", baju=_kain("jingga", "#F28A3C"), celana=_kain("hitam", "#2B2F3A"), alas="#4C9BD6", tangan="#D9A982", kerah=False),
        gadis=lambda: dict(gaya_rambut="kuncir", rambut="#5A3420", baju=_kain("toska", "#48B4A8"), celana=_kain("krem", "#F1EDE2"), alas="#E9604F", tangan="#D9A982", kerah=False),
        ibu=lambda: dict(gaya_rambut="jilbab", kain="#E9857B", baju=_kain("dadu", "#F6D3C8"), celana=_kain("ungu", "#7A4E6E"), alas="#F2C14E", tangan="#D9A982", kerah=False),
        ibu2=lambda: dict(gaya_rambut="jilbab", kain="#4E86C6", baju=_kain("langit", "#BFD9F2"), celana=_kain("navy", "#2F3B66"), alas="#E9857B", tangan="#D9A982", kerah=False),
        kakek=lambda: dict(gaya_rambut="pendek", rambut="#E9E6E0", baju=bahan_pola("batik", "#9C5B32", "#F2D6A2", 0.05, 0.5, "titik"), celana=_kain("abu2", "#5C6470"), alas="#6B4A35", tangan="#C98F63", kulit="#E3B98F"),
        pedagang=lambda: dict(gaya_rambut="topi", kain="#D9573F", baju=bahan_pola("kaus-dagang", "#58B08A", "#EAF6EE", 0.08, 0.22), celana=_kain("coklat", "#6B4A35"), alas="#3A2A22", tangan="#C98F63", kulit=KULIT_GELAP, kerah=False),
        anak=lambda: dict(gaya_rambut="topi", kain="#2F7FD1", skala=0.78, baju=bahan_pola("kaus-anak", "#F2C14E", "#FFF6E0", 0.07, 0.4), celana=_kain("denim", "#3A5C8C"), alas="#58B08A", tangan="#D9A982", kerah=False),
        gondrong=lambda: dict(gaya_rambut="gondrong", jenggot=True, kurus=0.80, kulit="#F1D5B8"),
    )
    return _tokoh(nama, wajah, **{**ciri[nama.split("-")[0]](), **k})


# ------------------------------------------------------------ tokoh utama
def hero(pakaian="hoodie", nama="hero", rambut="belah", tulisan="", wajah="stikman", warna=None):
    """Tokoh utama. Kepala, badan, dan tangan selalu sama; hanya pakaian dan rambut yang berganti mengikuti cerita."""
    dasar = dict(gaya_rambut=rambut, rambut=RAMBUT_HERO if rambut in ("belah", "koma") else "#1E1719")
    emas = lambda: bahan("emas-baju", "#FFC83D", 0.28, Metallic=0.55, Coat_Weight=0.5, Emission_Color="#FFB52E", Emission_Strength=0.22)
    if pakaian == "piyama":
        return _tokoh(nama, wajah, **dasar)
    if pakaian == "kaus":
        w = warna or "#2F7FD1"
        o = _tokoh(nama, wajah, baju=bahan("kaus" + w, w, 0.85, Sheen_Weight=0.3), celana=_kain("jins", "#2E4470"), kerah=False, **dasar)
        _ganti(o, "lengan", _manset("lengan-kaus" + w, w, KULIT_TERANG, 0.42))
        if tulisan:
            _angka(o, tulisan, 0.60, 0.100, bahan("sablon", "#FBFAF5", 0.7))
    elif pakaian == "jaket":
        w = warna or "#1D2F6F"
        o = _tokoh(nama, wajah, baju=bahan_pola("jaket" + w, w, "#FFD15C", 0.058, 0.17, "titik"), celana=bahan("celana-gelap", "#2C3142", 0.85, Sheen_Weight=0.2), kerah=False, **dasar)
        EM, RB = emas(), bahan("rib-emas", "#E9A92B", 0.75)
        o._tempel_dada(f"tk_{nama}_kaus", [(-0.040, 0.975), (0, 0.975), (0.040, 0.975), (0.052, 0.60), (0.044, 0.235), (-0.044, 0.235), (-0.052, 0.60)], bahan("kaus-putih", "#FBFAF5", 0.85), 0.0125)
        for s in (-1, 1):
            o._tempel_dada(f"tk_{nama}_zip", [(s * 0.040, 0.99), (s * 0.053, 0.99), (s * 0.065, 0.60), (s * 0.057, 0.225), (s * 0.044, 0.225), (s * 0.052, 0.60)], EM, 0.017)
            o._tempel_dada(f"tk_{nama}_kerah", [(s * 0.030, 0.985), (s * 0.125, 0.985), (s * 0.118, 0.90), (s * 0.052, 0.87)], RB, 0.018)
            o._tempel_dada(f"tk_{nama}_saku", [(s * 0.085, 0.50), (s * 0.145, 0.46), (s * 0.140, 0.425), (s * 0.080, 0.465)], EM, 0.009)
        _ganti(o, "lengan", _manset("lengan-jaket" + w, w, "#E9A92B"))
        _sandal_jepit(o, "#E9A92B")
        if tulisan:
            _angka(o, tulisan, 0.62, 0.128, EM, True)
    else:
        w = warna or "#D2322F"
        gelap = "#%02X%02X%02X" % tuple(int(int(w[i:i + 2], 16) * 0.86) for i in (1, 3, 5))
        o = _tokoh(nama, wajah, baju=bahan("hoodie" + w, w, 0.85, Sheen_Weight=0.35), celana=bahan("jins-gelap", "#2E4470", 0.85, "#38517F", 40), kerah=False, **dasar)
        EM, TU, PT = emas(), bahan("tudung" + gelap, gelap, 0.88, Sheen_Weight=0.35), bahan("tali-putih", "#FBFAF5", 0.7)
        for j, M in ((Jala(f"tk_{nama}_tudung", _bulat((0.150, 0.088, 0.098)), TU, o.badan, 0.011), T((0, 0.118, 0.825))), (Jala(f"tk_{nama}_leher_tudung", _bulat((0.178, 0.150, 0.050)), TU, o.badan, 0.011), T((0, -0.006, 0.868)))):
            j.o.matrix_basis = j.g.matrix_basis = M
        for s in (-1, 1):
            p = [(s * 0.045, -0.156, 0.845), (s * 0.050, -0.170, 0.800), (s * 0.046, -0.172, 0.745)]
            tali(p, 0.006, PT, induk=o.badan).name = f"tk_{nama}_tali"
            tabung(p[-1], (p[-1][0], p[-1][1], 0.722), 0.0085, EM, o.badan, 12).name = f"tk_{nama}_ujung_tali"
        o._tempel_dada(f"tk_{nama}_saku", [(-0.075, 0.46), (0.075, 0.46), (0.120, 0.30), (0.120, 0.235), (-0.120, 0.235), (-0.120, 0.30)], TU, 0.011)
        _ganti(o, "lengan", _manset("lengan-hoodie" + w, w, "#F7F1E3"))
        _sandal_jepit(o, "#2F7FD1")
        if tulisan:
            _angka(o, tulisan, 0.605, 0.100, EM)
            _angka(o, tulisan, 0.50, 0.115, EM, True)
    o.lentur = 0.94  # lengan polos melengkung mulus; kalau kurang, garis tepinya muncul sebagai bintik di siku
    o.atur()
    return o


def _ganti(o, jenis, m):
    for x in (1, -1):
        getattr(o, jenis)[x].o.data.materials[0] = m


def _manset(nama, warna, ujung, mulai=0.80):
    """Bahan lengan dua warna: baju, lalu manset (atau kulit) mulai dari bagian `mulai` panjang lengan."""
    m = bahan(nama, warna, 0.8, Sheen_Weight=0.25)
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    at, sp, gt, mx = (nt.nodes.new(x) for x in ("ShaderNodeAttribute", "ShaderNodeSeparateXYZ", "ShaderNodeMath", "ShaderNodeMix"))
    at.attribute_name, gt.operation, gt.inputs[1].default_value, mx.data_type = "pola", "GREATER_THAN", mulai * 0.5, "RGBA"
    mx.inputs[6].default_value, mx.inputs[7].default_value = (*hx(warna), 1), (*hx(ujung), 1)
    L = nt.links.new
    L(at.outputs["Vector"], sp.inputs[0])
    L(sp.outputs[1], gt.inputs[0])
    L(gt.outputs[0], mx.inputs[0])
    L(mx.outputs[2], b.inputs["Base Color"])
    return m


def _angka(o, isi, q, ukuran, m, belakang=False, tebal=0.007):
    """Tulisan timbul yang mengikuti lengkung badan. q = tinggi di badan (0 pinggang, 1 leher)."""
    c = bpy.data.curves.new("angka", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.extrude, c.bevel_depth, c.resolution_u = isi, ukuran, "CENTER", "CENTER", tebal, 0.0012, 6
    c.font = bpy.data.fonts.load(HURUF, check_existing=True)
    t = bpy.data.objects.new("angka", c)
    bpy.context.scene.collection.objects.link(t)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(t)
    for v in me.vertices:
        x, z, l = v.co.x, v.co.y, v.co.z
        zz = q + z / 0.42
        w = o._w(np.array([zz]))[0] + 0.004
        k = max(-0.97, min(0.97, x / w))
        y = w * 0.76 * (1 - abs(k) ** (2 / 0.88)) ** (0.88 / 2) + tebal + l
        v.co = (-x, y, 0.47 + 0.42 * zz) if belakang else (x, -y, 0.47 + 0.42 * zz)
    me.materials.clear()
    me.materials.append(m)
    a = taut(bpy.data.objects.new(f"tk_{o.nama}_angka", me))
    a.parent = o.badan
    return a


def _sandal_jepit(o, warna="#2F7FD1", kulit=KULIT_TERANG):
    """Ganti sandal rumah dengan sandal jepit: kaki terlihat, sol putih, dan tali Y mengikuti punggung kaki."""
    K, T1, S1 = bahan("kulit-" + kulit, kulit, 0.62), bahan("tali-sandal" + warna, warna, 0.4, Coat_Weight=0.2), bahan("sol-jepit", "#F7F4EC", 0.6)
    for f in o.telapak.values():
        for c in f.children:
            tepi = c.name.endswith("_tepi")
            if "_sandal_" in c.name:
                c.matrix_basis = T((0, -0.046, -o.TELAPAK + 0.036)) @ Matrix.Diagonal((0.86, 0.97, 0.50, 1))
                if not tepi:
                    c.data.materials[0] = K
            if "_sol_" in c.name and not tepi:
                c.data.materials[0] = S1
        kaki = next(c for c in f.children if "_sandal_" in c.name and not c.name.endswith("_tepi"))
        X = np.array([kaki.matrix_basis @ v.co for v in kaki.data.vertices])
        atas = lambda x, y: max([c for a, b, c in X if (a - x) ** 2 + (b - y) ** 2 < 0.016 ** 2] or [0.03 - o.TELAPAK])
        for s in (-1, 1):
            q = [(s * 0.066 * u ** 0.75, -0.142 + 0.070 * u) for u in np.linspace(0, 1, 13)]
            tali([V((a, b, atas(a, b) + 0.004)) for a, b in q], 0.0105, T1, induk=f).name = f"tk_{o.nama}_tali"
        bola((0, -0.142, atas(0, -0.142) + 0.006), 0.0145, T1, induk=f, seg=14).name = f"tk_{o.nama}_simpul"


# ------------------------------------------------------------ kucing
def kucing(jenis="persia", nama=None, dengan_pita=True, rapat=1.0):
    """persia: bulu tebal sungguhan, mata biru, pita merah di dahi. putih: bulat bergaris tepi, lebih ringan."""
    if jenis == "putih":
        return Kucing(nama or "putih", **PUTIH)
    from kucing_bulu import KucingBulu
    c = KucingBulu(nama or "persia", rapat=rapat)
    if dengan_pita:
        pita(c)
    return c


def pita(k, warna="#E2202C"):
    """Pita di dahi kucing Persia: tali melingkari kepala dan simpul kupu-kupu di atas dahi."""
    kp, m = getattr(k, "kp", k), bahan("pita" + warna, warna, 0.42, Sheen_Weight=0.5, Coat_Weight=0.15)
    g = kosong("hw_pita", kp)
    g.matrix_basis = T((0.098, 0, 0.097)) @ R(-30, "Y")
    a = np.linspace(0, 2 * PI, 60, endpoint=False)
    P = np.stack([0.116 * np.cos(a) - 0.006, 0.140 * np.sin(a), 0.030 + 0.062 * np.cos(a)], -1)
    n, naik = P / np.linalg.norm(P * (1, 1, 0.2), axis=1, keepdims=True), np.array([-0.35, 0, 1.0]) / 1.06
    H = []

    def kain(nama, titik, induk, tebal, melingkar=False):
        r = Rakit()
        r.kisi(titik, (1, 1, 1), 0, melingkar)
        o, _ = r.jadi(nama, [m], induk)
        o.modifiers.new("tebal", "SOLIDIFY").thickness = tebal
        H.append(o)

    kain("hw_pita_tali", np.stack([P - 0.011 * naik, P + 0.004 * n * (1, 1, 0.2), P + 0.011 * naik], 1).transpose(1, 0, 2), kp, 0.005, True)
    q, e = np.linspace(0, 2 * PI, 40), np.linspace(0, 1, 10)
    for s in (-1, 1):
        y, z = s * (0.010 + 0.066 * np.sin(q / 2) ** 1.3), 0.030 * np.sin(q) * (0.35 + 0.65 * np.sin(q / 2) ** 2)
        kain("hw_pita_sayap", np.array([np.stack([x + 0.006 * np.sin(q / 2), y * (1 - 0.06 * abs(x) / 0.017), z * (1 - 0.10 * abs(x) / 0.017)], -1) for x in (-0.017, -0.009, 0, 0.009, 0.017)]), g, 0.006)
        c, w = np.stack([0.012 - 0.030 * e ** 1.5, s * (0.012 + 0.074 * e), -0.006 + 0.002 * e - 0.010 * np.sin(e * PI)], -1), (0.009 + 0.007 * e)[:, None] * np.array([0.10, -0.30 * s, 1.0])
        kain("hw_pita_ekor", np.stack([c - w, c, c + w], 1), g, 0.005)
    H.append(bola((0.008, 0, 0), 0.017, m, (0.8, 1, 1.05), g, 18))
    for o in H:
        garis_tepi(o, 0.0055)
    return g

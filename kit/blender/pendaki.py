"""Pendaki untuk 3D Real Setup 1: jaket gunung, tas ransel dengan tali dada dan peluit, serta sepatu bertali.

    from pendaki import pendaki_utama, teman
    o = pendaki_utama()           # jaket kuning, penutup leher batik, tas biru, tali sepatu merah
    w = teman(0..3)               # empat teman serombongan, siluet dan warnanya berbeda
"""
import bmesh
import pemeran
from bersama import *
from busana import bahan_batik
from pemeran import _ganti, _manset, _tokoh, KULIT_SAWO, KULIT_TERANG, RAMBUT_HERO
from tokoh_bulat import Jala, _bulat, _pipa, garis_tepi
MERAH = "#E22B2B"


def _parasut(w): return bahan("jaket-gunung" + w, w, .42, Coat_Weight=.25, Sheen_Weight=.2)


def _benda(o, nama, P, m, M, tepi=.010, tutup=(True, True)):
    j = Jala(f"tk_{o.nama}_{nama}", P, m, o.badan, tepi, tutup=tutup)
    for x in (j.o, j.g): x.matrix_basis = M
    return j


def ransel(o, warna="#2F6FD1", matras="#E8743B"):
    """Tas gunung di punggung, tali bahu, dan tali dada dengan gesper peluit."""
    W, G, TL = bahan("tas" + warna, warna, .7, Sheen_Weight=.3), bahan("tas-gelap", "#23304A", .75), bahan("tali-tas", "#1F2633", .7); n = o.nama
    _benda(o, "tas", _bulat((.168, .112, .225), 40, 28, .62), W, T((0, .255, .690))); _benda(o, "tas_tutup", _bulat((.160, .108, .062), 40, 18, .62), G, T((0, .250, .905)) @ R(8, "X")); _benda(o, "tas_saku", _bulat((.115, .046, .095), 32, 20, .62), G, T((0, .365, .625)))
    for s in (-1, 1): _benda(o, "tas_samping", _bulat((.040, .070, .110), 24, 18, .7), G, T((s * .178, .255, .60)))
    q = _pipa(np.array([(x, .270, .435) for x in np.linspace(-.215, .215, 15)]), np.array([.044, .058] + [.062] * 11 + [.058, .044]), 24); _benda(o, "matras", q, bahan("matras" + matras, matras, .8), Matrix())
    for s in (-1, 1): tabung((s * .11, .270, .372), (s * .11, .270, .500), .064, TL, o.badan, 24).name = f"tk_{n}_tas_ikat"; o._tempel_dada(f"tk_{n}_tas_bahu", [(s * .080, .995), (s * .128, .995), (s * .150, .70), (s * .146, .34), (s * .112, .34), (s * .112, .70)], TL, .020)
    o._tempel_dada(f"tk_{n}_tas_dada", [(-.118, .745), (.118, .745), (.118, .690), (-.118, .690)], TL, .024); o._tempel_dada(f"tk_{n}_gesper", [(-.030, .775), (.030, .775), (.030, .660), (-.030, .660)], bahan("peluit", "#FF7A1A", .35, Coat_Weight=.6), .034); o._tempel_dada(f"tk_{n}_gesper_lubang", [(-.010, .735), (.010, .735), (.010, .700), (-.010, .700)], bahan("lubang-peluit", "#5A2408", .6), .036)


def _sol_halus(X, dasar, n=44):
    """Cincin sol yang mengikuti jejak sepatu dari atas, tepinya membulat supaya garis hitamnya tidak berduri."""
    P = sorted({(round(p.x, 4), round(p.y, 4)) for p in X}); H = []
    for Q in (P, P[::-1]):
        h = []
        for q in Q:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (q[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) <= 0: h.pop()
            h.append(q)
        H += h[:-1]
    H = np.array(H + H[:1]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(H, axis=0), axis=1))]; u = np.linspace(0, s[-1], n, endpoint=False); C = np.stack([np.interp(u, s, H[:, i]) for i in (0, 1)], 1)
    for _ in range(3): C = (np.roll(C, 1, 0) + 2 * C + np.roll(C, -1, 0)) / 4
    m = C.mean(0); return np.array([np.c_[m + (C - m) * k, np.full(n, dasar + z)] for k, z in ((.90, .000), (.99, .004), (1.035, .013), (1.045, .024), (1.02, .033), (.93, .037))])


def _buka_alas(kaki, f):
    """Buang alas badan sepatu (tertutup sol). Tanpa ini garis tepinya mencuat seperti duri di ujung kaki."""
    me = kaki.data.copy(); b = bmesh.new(); b.from_mesh(me); b.normal_update(); bmesh.ops.delete(b, geom=[q for q in b.faces if q.normal.z < -.45], context="FACES"); b.to_mesh(me); b.free()
    for c in f.children:
        if c.name.startswith(kaki.name.split(".")[0]): c.data = me


def sepatu(o, warna="#7A4B2C", tali_=MERAH, simpul=True):
    """Sepatu gunung: badan kulit, sol gelap bergerigi, kerah empuk, dan tali bersilang."""
    KL, SL, KM, TA = bahan("sepatu" + warna, warna, .6, benjol=.25, skala=30), bahan("sol-gunung", "#2A2522", .85), bahan("kerah-sepatu", "#3B2A20", .9), bahan("tali-sepatu" + tali_, tali_, .55, Sheen_Weight=.3); o.punggung = {}
    for x, f in o.telapak.items():
        kaki = None
        for c in f.children:
            tepi = c.name.endswith("_tepi")
            if "_sandal_" in c.name:
                c.matrix_basis = T((0, -.078, -o.TELAPAK + .058)) @ Matrix.Diagonal((1.10, 1.34, 1.08, 1))
                if not tepi: c.data.materials[0] = KL; kaki = c
            if "_sol_" in c.name:
                c.matrix_basis = T((0, -.078, -o.TELAPAK + .018)) @ Matrix.Diagonal((1.0, 1.22, 1.0, 1)); c.hide_render = tepi
                if not tepi: c.data.materials[0] = SL
        _buka_alas(kaki, f); X = [kaki.matrix_basis @ v.co for v in kaki.data.vertices]; Jala(f"tk_{o.nama}_sol_gunung", _sol_halus(X, -o.TELAPAK + .001), SL, f, .009); X = np.array(X); atas = lambda a, b: max([q for u, w, q in X if (u - a) ** 2 + (w - b) ** 2 < .018 ** 2] or [.05 - o.TELAPAK]); o.punggung[x] = atas; u = np.linspace(0, 2 * PI, 40, endpoint=False); LH = Jala(f"tk_{o.nama}_leher_sepatu", np.array([[(r * math.cos(a), r * 1.02 * math.sin(a) + d, z) for a in u] for r, d, z in ((.080, -.012, -.020), (.084, -.006, .020), (.087, 0, .062), (.088, .002, .070), (.080, .002, .074))]), KL, f, .009, tutup=(False, False)); cincin((0, .002, .072), .081, .013, KM, f).name = f"tk_{o.nama}_kerah_sepatu"; bola((0, .002, .046), .076, bahan("kaus-kaki", "#20283A", .95), (1, 1, .42), f, 18).name = f"tk_{o.nama}_kaus_kaki"
        for i in range(4):
            y = -.098 - i * .026; w = .044 - .003 * i
            for s in (-1, 1): p = [V((s * w * (1 - 2 * u), y - .020 * u, atas(s * w * (1 - 2 * u), y - .020 * u) + .006)) for u in np.linspace(0, 1, 7)]; tali(p, .0062, TA, induk=f).name = f"tk_{o.nama}_tali_sepatu"
        if simpul:
            c = V((0, -.098, atas(0, -.098) + .014)); bola(c, .012, TA, (1.2, 1, .9), f, 14).name = f"tk_{o.nama}_simpul_sepatu"
            for s in (-1, 1): tali([c + V((s * (.004 + .040 * math.sin(u * PI) + .010 * u), .012 * math.sin(2 * PI * u) - .006, .020 * math.sin(u * PI))) for u in np.linspace(0, 1, 13)], .0058, TA, induk=f).name = f"tk_{o.nama}_tali_sepatu"; tali([c, c + V((s * .030, -.022, .0)), c + V((s * .046, -.040, -.022))], .0055, TA, induk=f).name = f"tk_{o.nama}_tali_sepatu"


def kupluk(o, warna="#C8443B", lis="#F3E3C2"):
    """Topi rajut dengan bola di puncaknya."""
    u = np.linspace(0, 2 * PI, 96, endpoint=False); t = np.linspace(0, 1, 18); V_ = (.34 + (PI / 2 * .985 - .34) * t)[:, None] * np.ones((1, 96)); m, L_ = bahan("kupluk" + warna, warna, .95, Sheen_Weight=.5), bahan("kupluk-lis" + lis, lis, .95, Sheen_Weight=.5); U = np.repeat(u[None], 18, 0); Jala(f"tk_{o.nama}_rambut_kupluk", o._kulit(U, V_, .056 * np.clip(t * 12, .4, 1)[:, None] * (1 + .10 * np.sin(u * 24))), m, o.kepala, o.tebal, tutup=(False, True)); z = np.linspace(0, 1, 7); Jala(f"tk_{o.nama}_rambut_lis", o._kulit(np.repeat(u[None], 7, 0), (.27 + .20 * z)[:, None] * np.ones((1, 96)), (.052 + .020 * np.sin(PI * z))[:, None] * (1 + .06 * np.sin(u * 32))), L_, o.kepala, o.tebal, tutup=(False, False)); q = bola((0, .01, .375), .066, L_, induk=o.kepala, seg=24); q.name = f"tk_{o.nama}_rambut_bola"; garis_tepi(q, .010)


def topi_rimba(o, warna="#A98B5B", pita="#5A3A22"):
    """Topi bertepi lebar untuk pendaki siang hari."""
    u = np.linspace(0, 2 * PI, 96, endpoint=False); m, PT = bahan("topi-rimba" + warna, warna, .85, Sheen_Weight=.3), bahan("pita-topi" + pita, pita, .8); L = [(.300, .205), (.440, .165), (.452, .172), (.445, .186), (.302, .232), (.296, .330), (.262, .388), (.150, .404), (.010, .402)]; P = np.array([[(r * math.cos(t), r * .95 * math.sin(t), z + (.030 * math.cos(2 * t) if r > .40 else 0)) for t in u] for r, z in L]); Jala(f"tk_{o.nama}_rambut_topi_rimba", P, m, o.kepala, o.tebal, tutup=(False, True)); Q = np.array([[(r * math.cos(t), r * .95 * math.sin(t), z) for t in u] for r, z in ((.303, .234), (.311, .240), (.309, .276), (.300, .280))]); Jala(f"tk_{o.nama}_rambut_pita_topi", Q, PT, o.kepala, .004, tutup=(False, False))


def penutup_leher(o, m):
    """Kain tabung (buff) di leher."""
    u = np.linspace(0, 2 * PI, 64, endpoint=False); z = np.linspace(0, 1, 9); r = .128 + .030 * np.sin(PI * z) ** .7; P = np.stack([np.outer(r, np.cos(u)) * (1 + .03 * np.sin(u * 7 + z[:, None] * 5)), np.outer(r * .92, np.sin(u)) * (1 + .03 * np.sin(u * 7 + z[:, None] * 5)), np.repeat((.845 + .070 * z)[:, None], 64, 1)], -1); pol = np.stack([np.repeat((u * .15)[None], 9, 0), np.repeat((z * .08)[:, None], 64, 1)], -1); Jala(f"tk_{o.nama}_buff", P, m, o.badan, .009, pol, tutup=(False, False))


def _celana_lapis(o, celana, lapis):
    """Celana gunung dengan lapisan di lutut dan pergelangan."""
    n = f"celana-lapis{celana}{lapis}"; m = bpy.data.materials.get(n)
    if not m:
        m = bahan(n, celana, .85); nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; b = next(q for q in nt.nodes if q.type == "BSDF_PRINCIPLED"); a, x, r, k = N("ShaderNodeAttribute"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB"), N("ShaderNodeMath"); a.attribute_name = "pola"; k.operation = "DIVIDE"; k.inputs[1].default_value = .42; L(a.outputs["Vector"], x.inputs[0]); L(x.outputs[1], k.inputs[0]); L(k.outputs[0], r.inputs[0]); e = r.color_ramp; e.interpolation = "CONSTANT"; e.elements[0].color = e.elements[1].color = (*hx(celana), 1); e.elements[1].position = .62; q = e.elements.new(.36); q.color = (*hx(lapis), 1); q = e.elements.new(.86); q.color = (*hx(lapis), 1); L(r.outputs[0], b.inputs["Base Color"])
    _ganti(o, "tungkai", m)


def perlengkapan(o, botol="#5AA9DA", tudung="#C98F12"):
    """Botol minum, karabiner, dan tudung jaket yang menggantung di belakang leher."""
    n = o.nama; BT, TB, LG = bahan("botol" + botol, botol, .2, Coat_Weight=1), bahan("tutup-botol", "#22242A", .5), bahan("karabiner", "#E24B3B", .3, Metallic=.7); tabung((.215, .262, .555), (.215, .262, .735), .036, BT, o.badan, 20, tumpul=.4).name = f"tk_{n}_botol"; tabung((.215, .262, .735), (.215, .262, .772), .022, TB, o.badan, 16).name = f"tk_{n}_botol_tutup"; q = cincin((-.205, .300, .560), .030, .0055, LG, o.badan, (1, .3, 0), 24); q.name = f"tk_{n}_karabiner"; q.scale = (1, 1.5, 1); _benda(o, "tudung", _bulat((.140, .070, .070), 32, 18), _parasut(tudung), T((0, .118, .872)), .009)


class Tongkat:
    """Tongkat gunung yang mengikuti tangan. atur(tangan, tanah): titik genggam dan titik ujung bawah."""

    def __init__(s, warna="#E8743B"):
        s.g = kosong("tk_tongkat"); LG, GP, W = bahan("tongkat-logam", "#9FA8B0", .3, Metallic=.8), bahan("tongkat-karet", "#1F2228", .8), bahan("tongkat" + warna, warna, .4)
        for a, b, r, m in ((0, .55, .009, LG), (.55, .90, .012, W), (.90, 1.06, .019, GP)): tabung((0, 0, a), (0, 0, b), r, m, s.g, 14).name = "tk_tongkat_batang"
        tabung((0, 0, .060), (0, 0, .068), .040, GP, s.g, 20).name = "tk_tongkat_piring"

    def atur(s, tangan, tanah): a, b = V(tanah), V(tangan); d = (b - a).normalized(); s.g.matrix_world = T(b - d * .98) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()


def _pendaki(nama, jaket, celana="#2E3440", tas="#2F6FD1", matras="#E8743B", kulit=KULIT_TERANG, sepatu_="#7A4B2C", tali_="#D9D2C0", lis="#20283A", pundak=None, lapis="#4A5266", buff=None, tudung=None, botol="#5AA9DA", **k):
    o = _tokoh(nama, "stikman", kerah=False, kulit=kulit, baju=_parasut(jaket), celana=bahan("celana-gunung" + celana, celana, .85), alas=sepatu_, **k); n = o.nama; LS = bahan("lis-jaket" + lis, lis, .6); o._tempel_dada(f"tk_{n}_zip", [(-.007, .985), (.007, .985), (.007, .235), (-.007, .235)], bahan("ritsleting", "#FBF3E0", .5), .011); [o._tempel_dada(f"tk_{n}_saku", [(s * .055, .48), (s * .105, .44), (s * .102, .405), (s * .052, .445)], LS, .010) for s in (-1, 1)]; 
    if pundak: P_ = _parasut(pundak); [o._tempel_dada(f"tk_{n}_pundak", [(s * .010, .992), (s * .150, .985), (s * .178, .80), (s * .012, .74)], P_, .007) for s in (-1, 1)]
    _ganti(o, "lengan", _manset(f"lengan-gunung{jaket}{pundak}", jaket, pundak or "#20283A", .82)); _celana_lapis(o, celana, lapis); ransel(o, tas, matras); perlengkapan(o, botol, tudung or pundak or jaket); sepatu(o, sepatu_, tali_)
    if buff: penutup_leher(o, buff)
    o.lentur = .94; o.atur(); return o


def pendaki_utama(nama="hero"):
    """Tokoh utama saat mendaki. Penutup lehernya batik parang, jadi masih orang yang sama."""
    return _pendaki(nama, "#F5B921", tas="#2F6FD1", tali_=MERAH, pundak="#D9861A", lapis="#1B1F2A", buff=bahan_batik("parang", .16, nama="batik-buff"), gaya_rambut="belah", rambut=RAMBUT_HERO)


def teman(i, nama=None):
    """Empat teman serombongan. Warna jaketnya jauh dari kuning supaya tokoh utama selalu menonjol."""
    C = (dict(jaket="#D9483B", pundak="#8A2A26", celana="#4A4F3A", lapis="#33382A", tas="#2E7D5B", matras="#F2C14E", gaya_rambut="pendek", rambut="#241A17", kulit=KULIT_SAWO), dict(jaket="#2FA38F", pundak="#1E6B60", celana="#3A3346", tas="#8C3B6B", matras="#5AA9DA", gaya_rambut="jilbab", kain="#F1E3C0"), dict(jaket="#5B5FC7", pundak="#383C8C", celana="#6B5A44", lapis="#4A3C2C", tas="#D98A2B", matras="#43A85B", gaya_rambut="pendek", rambut="#1C1416", kulit=KULIT_SAWO), dict(jaket="#E07A9A", pundak="#A34565", celana="#2E3A4F", tas="#3E6F8F", matras="#F28A3C", gaya_rambut="kuncir", rambut="#3A241A"))[i % 4]; o = _pendaki(nama or f"teman{i}", **C)
    if i % 4 == 0: kupluk(o, "#8A2F3A")
    if i % 4 == 2: kupluk(o, "#2B3A67", "#8FB3D9")
    if i % 4 == 3: topi_rimba(o)
    o.atur(); return o

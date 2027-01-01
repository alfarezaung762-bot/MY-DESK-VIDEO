"""Kucing Persia putih berbulu panjang untuk 3D Real Setup 1, dalam pose duduk.

Bulunya helai sungguhan (kurva rambut EEVEE), dibentuk per wilayah seperti kucing Persia: pendek di moncong,
mengembang di pipi, surai tebal di dada, dan lebat di ekor. Helai ditarik ke gumpalan supaya tidak tampak seperti
sikat. Mukanya menghadap +X, titik nol di lantai tepat di bawah badan. Tinggi sekitar 0,58 m.

  c = KucingBulu("tetangga")
  c.atur(T((x, y, z)) @ R(arah, "Z"), kepala=(0, 20, 5), lirik=(0, .2), ekor=.3, napas=t, angin=t)
"""
import bpy, math
import numpy as np
from dasar import *
from tokoh_bulat import Jala, _bulat, _pipa

ANGIN = np.array([0.55, 0.80, 0.10])


def _satuan(a): return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)


def _bahan_bulu(nama, pangkal, ujung):
    """Pangkal lebih gelap dan dingin, ujung putih: kedalaman bulu tetap terbaca tanpa cahaya mahal."""
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama)
    if not m.node_tree: m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); h, r = nt.nodes.new("ShaderNodeHairInfo"), nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*hx(pangkal), 1), (*hx(ujung), 1); r.color_ramp.elements[1].position = 0.80
    nt.links.new(h.outputs["Intercept"], r.inputs[0]); at, mx = nt.nodes.new("ShaderNodeAttribute"), nt.nodes.new("ShaderNodeMix"); at.attribute_name, mx.data_type, mx.blend_type = "teduh", "RGBA", "MULTIPLY"
    mx.inputs[0].default_value = 1; nt.links.new(r.outputs[0], mx.inputs[6]); nt.links.new(at.outputs["Color"], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs["Base Color"]); nt.links.new(mx.outputs[2], b.inputs["Emission Color"])
    b.inputs["Roughness"].default_value, b.inputs["Emission Strength"].default_value, b.inputs["Specular IOR Level"].default_value = 0.62, 0.12, 0.25
    return m


class Bulu:
    """Sekumpulan helai pada satu bagian yang kaku. akar, normal, alir (arah sisir), dan panjang sudah dalam ruang bagian itu."""
    K = 7

    def __init__(s, nama, akar, normal, alir, panjang, m, induk, g, gumpal=16, tarik=0.72, jatuh=0.55, tebal=0.00080, lantai=None, teduh=None):
        n, u = len(akar), np.linspace(0, 1, s.K); bawah = np.array([0, 0, -1.0])
        alir = _satuan(alir - normal * (alir * normal).sum(1, keepdims=True) * 0.85 + g.normal(0, 0.10, (n, 3))); L = panjang * g.uniform(0.78, 1.12, n)
        d0 = _satuan(0.62 * normal + 0.70 * alir + g.normal(0, 0.05, (n, 3))); d1 = _satuan(0.16 * normal + 0.80 * alir + jatuh * bawah)
        P = akar[:, None] + L[:, None, None] * (d0[:, None] * u[None, :, None] + (d1 - d0)[:, None] * (u[None, :, None] ** 2) * 0.62)
        pusat = g.choice(n, max(1, n // gumpal), replace=False); dekat = np.empty(n, int)
        for i in range(0, n, 2000): dekat[i:i + 2000] = pusat[((akar[i:i + 2000, None] - akar[pusat][None]) ** 2).sum(2).argmin(1)]
        P += (P[dekat] - P) * (tarik * g.uniform(0.6, 1.0, n)[:, None, None]) * (u[None, :, None] ** 1.35)
        sisi = _satuan(np.cross(normal, alir)); gel = np.sin(u[None] * g.uniform(2.5, 5.0, (n, 1)) + (akar[dekat] @ np.array([70.0, 90.0, 50.0]))[:, None])                       # gelombang searah per gumpalan
        P += sisi[:, None] * (gel * L[:, None] * 0.055 * u[None])[..., None]
        P += g.normal(0, 1, (n, 1, 3)) * (0.045 * L)[:, None, None] * (u[None, :, None] ** 2)
        if lantai is not None: P[..., 2] = np.maximum(P[..., 2], lantai)
        c = bpy.data.hair_curves.new(nama); c.add_curves([s.K] * n); c.set_types(type="POLY"); c.materials.append(m)
        s.P, s.w, s.f = P, (u ** 2)[None, :, None] * L[:, None, None], (akar @ np.array([9.0, 14.0, 6.0]))[:, None, None] + g.uniform(0, 0.8, (n, 1, 1))
        c.attributes["position"].data.foreach_set("vector", P.astype(np.float32).ravel())
        r = c.attributes.get("radius") or c.attributes.new("radius", "FLOAT", "POINT"); r.data.foreach_set("value", (tebal * (1 - 0.86 * u ** 1.6)[None] * g.uniform(0.75, 1.15, (n, 1))).astype(np.float32).ravel())
        # keteduhan dipanggang: beda tipis antar gumpalan, dan gelap lembut di bawah dagu
        td = (g.uniform(0.88, 1.0, n)[dekat] * g.uniform(0.94, 1.0, n))[:, None] * (0.88 + 0.12 * u)[None] * (1 if teduh is None else teduh[:, None]); w3 = np.stack([td ** 1.25, td ** 1.10, td, np.ones_like(td)], -1)
        c.attributes.new("teduh", "FLOAT_COLOR", "POINT").data.foreach_set("color", w3.astype(np.float32).ravel())
        s.c = c; s.o = taut(bpy.data.objects.new(nama, c)); s.o.parent = induk; s.o.visible_shadow = False; c.update_tag()  # bayangan dari kulit di bawahnya; bayangan tiap helai membuat bulu putih jadi abu-abu dan berkedip

    def goyang(s, t, kuat, arah):
        P = s.P + s.w * kuat * (0.55 * np.sin(2.1 * t + s.f) + 0.30 * np.sin(4.7 * t + 1.7 * s.f)) * arah
        s.c.attributes["position"].data.foreach_set("vector", P.astype(np.float32).ravel()); s.c.update_tag()


def _bola_acak(n, r, g):
    d = _satuan(g.normal(size=(n, 3))); return d * r, _satuan(d / r)


class KucingBulu:
    KP = (0.112, 0.130, 0.108)

    def __init__(s, nama="persia", mata="#3E9FEA", rapat=1.0, benih=3):
        g = np.random.default_rng(benih); s.nama = nama; n = lambda x: f"hw_{nama}_{x}"; J = lambda *a, **k: Jala(*a, **k)
        KL, M = bahan("kulit-kucing", "#F1F2F6", 0.9, Emission_Color="#F4F5FA", Emission_Strength=.10), _bahan_bulu("bulu-persia", "#C2CBDF", "#FFFFFF"); MH = _bahan_bulu("bulu-persia-muka", "#E6E9F0", "#FFFFFF")
        H, RZ = bahan("tinta", "#120D0F", 0.9, Specular_IOR_Level=0.0), bahan("dalam-telinga", "#F3B2A6", 0.8)
        s.akar, s.badan, s.kp, s.ekor = kosong(n("akar")), kosong(n("badan")), kosong(n("kepala")), kosong(n("ekor"))
        s.badan.parent = s.kp.parent = s.ekor.parent = s.akar; s.bulu = []
        def tambah(nm, akar, nr, alir, pj, m, induk, **k): s.bulu.append(Bulu(n("bulu_" + nm), akar, nr, alir, pj, m, induk, g, **k))
        q = lambda x: max(50, int(x * rapat))

        # ---- badan: telur tegak dari pinggul ke leher
        t = np.linspace(0, 1, 26); titik = np.stack([np.interp(t, [0, .35, .75, 1], [-.075, -.045, .030, .050]), 0 * t, np.interp(t, [0, .35, .75, 1], [.045, .165, .315, .395])], -1)
        jari = np.interp(t, [0, .10, .30, .55, .80, 1], [.075, .128, .140, .118, .098, .072]); G = _pipa(titik, jari, 40); J(n("badan"), G, KL, s.badan)
        nb = q(30000); u = g.choice(np.linspace(0, .999, 400), nb, p=(lambda w: w / w.sum())(np.interp(np.linspace(0, 1, 400), t, jari))) * 25; v = g.uniform(0, 40, nb)
        i, j, a, b = u.astype(int), v.astype(int) % 40, (u % 1)[:, None], (v % 1)[:, None]; j2 = (j + 1) % 40
        A = (G[i, j] * (1 - a) + G[i + 1, j] * a) * (1 - b) + (G[i, j2] * (1 - a) + G[i + 1, j2] * a) * b; C = titik[i] * (1 - a) + titik[i + 1] * a; N_ = _satuan(A - C)
        depan = np.clip(N_[:, 0], 0, 1); tinggi = u / 25; surai = np.clip((tinggi - .50) / .35, 0, 1) * (.35 + .65 * depan)
        alir = -_satuan(np.gradient(titik, axis=0))[i] + np.stack([.35 * surai, 0 * u, -.5 * surai], -1)
        tambah("badan", A, N_, alir, .066 + .022 * (1 - tinggi) + .070 * surai, M, s.badan, gumpal=30, tarik=.80, jatuh=.65, lantai=.004, teduh=1 - .20 * np.clip((A[:, 2] - .30) / .08, 0, 1))
        # surai tambahan di dada, seperti celemek
        ns = q(9000); y, z = g.uniform(-1, 1, ns), g.uniform(.245, .375, ns); r = np.interp(z, titik[:, 2], jari); x0 = np.interp(z, titik[:, 2], titik[:, 0]); sd = y * 1.25
        A = np.stack([x0 + r * np.cos(sd), r * np.sin(sd), z], -1); N_ = np.stack([np.cos(sd), np.sin(sd), 0 * sd], -1); tambah("surai", A, N_, np.stack([.25 * np.cos(sd), .80 * np.sin(sd), -1 + 0 * sd], -1), .125 + .060 * (1 - np.abs(y)), M, s.badan, gumpal=75, tarik=.95, jatuh=.70, lantai=.02, teduh=1 - .18 * np.clip((z - .32) / .06, 0, 1))
        # ---- paha, kaki, telapak
        for sg in (-1, 1):
            for nm, p, rr, k, pj, al in (("paha", (-.030, .092 * sg, .098), (.108, .062, .092), 7000, .064, (-.45, .25 * sg, -.8)), ("tapak_b", (.082, .112 * sg, .024), (.056, .032, .024), 1800, .013, (1, 0, -.1)), ("tapak_d", (.128, .045 * sg, .025), (.048, .036, .026), 2000, .012, (1, 0, -.1))):
                J(n(nm), _bulat(rr), KL, s.badan).o.matrix_basis = T(p); A, N_ = _bola_acak(q(k), np.array(rr), g); A = A + p; ok = A[:, 2] > .006; tambah(nm, A[ok], N_[ok], np.tile(al, (ok.sum(), 1)).astype(float), np.full(ok.sum(), pj), M, s.badan, gumpal=16, jatuh=.4, lantai=.003)
            w = np.linspace(0, 1, 14); tk = np.stack([.080 + .030 * w, (.052 - .007 * w) * sg, .255 - .225 * w], -1); G2 = _pipa(tk, .037 - .006 * w, 20); J(n("kaki"), G2, KL, s.badan)
            k = q(4600); i, j = g.integers(2, 14, k), g.integers(0, 20, k); A = G2[i, j] + g.normal(0, .003, (k, 3)); tambah("kaki", A, _satuan(G2[i, j] - tk[i]), np.tile((.1, 0, -1.0), (k, 1)), .020 + .034 * (1 - i / 13), M, s.badan, gumpal=16, jatuh=.5, lantai=.004)
        # ---- ekor: melingkar ke samping depan, bulunya seperti kemoceng
        w = np.linspace(0, 1, 26); te = np.stack([np.interp(w, [0, .25, .55, 1], [0, -.055, .060, .250]), np.interp(w, [0, .25, .55, 1], [0, -.085, -.165, -.135]), np.interp(w, [0, .25, .55, 1], [.012, -.004, -.010, .012])], -1)
        for _ in range(3): te[1:-1] = (te[:-2] + te[1:-1] * 2 + te[2:]) / 4
        G3 = _pipa(te, .030 * (1 - .35 * w ** 3), 18); J(n("ekor"), G3, KL, s.ekor); k = q(13000); i, j = g.integers(0, 26, k), g.integers(0, 18, k); arah = _satuan(np.gradient(te, axis=0))
        tambah("ekor", G3[i, j] + g.normal(0, .004, (k, 3)), _satuan(G3[i, j] - te[i]), arah[i] * 1.0, .050 + .040 * np.sin(PI * np.clip(w[i] * .85 + .12, 0, 1)), M, s.ekor, gumpal=22, jatuh=.25, lantai=-.048)
        k = q(1500); B, N2 = _bola_acak(k, np.array((.022, .022, .022)), g); ok = N2 @ arah[-1] > -.1; tambah("ujung_ekor", te[-1] + B[ok], N2[ok], np.tile(arah[-1], (ok.sum(), 1)), np.full(ok.sum(), .060), M, s.ekor, gumpal=22, jatuh=.1, lantai=-.048)

        # ---- kepala bulat, moncong pendek
        K = np.array(s.KP); J(n("muka"), _bulat(s.KP, 44, 30), KL, s.kp)
        for y in (-1, 1): J(n("pipi"), _bulat((.036, .037, .029)), KL, s.kp).o.matrix_basis = T((.092, .026 * y, -.036))
        J(n("dagu"), _bulat((.026, .030, .019)), KL, s.kp).o.matrix_basis = T((.090, 0, -.062))
        hd = np.array([.118, 0, -.008]); nh = q(34000); A, N_ = _bola_acak(nh, K, g); d = np.linalg.norm(A - hd, axis=1); mt = [np.array([.086, .053 * y, .014]) for y in (-1, 1)]; dm = np.minimum(*[np.linalg.norm(A - m_, axis=1) for m_ in mt])
        ok = (dm > .0385) & ~((d < .022)); A, N_, d, dm = A[ok], N_[ok], d[ok], dm[ok]; sy, bw = np.abs(A[:, 1]) / K[1], np.clip(-A[:, 2] / K[2], -1, 1)
        alir = _satuan(A - hd) + np.stack([0 * d, 0 * d, -.35 * np.clip(bw + .5, 0, 1)], -1); pj = .0075 + .034 * np.clip((d - .045) / .10, 0, 1) + .058 * np.clip(sy - .45, 0, 1) * np.clip(bw + .75, 0, 1.2) + .030 * np.clip(bw - .25, 0, 1); pj *= np.clip((dm - .036) / .05, .22, 1); pj = np.where((A[:, 2] > .062) & (A[:, 0] > -.02), np.minimum(pj, .017), pj)
        tambah("muka", A, N_, alir, pj, MH, s.kp, gumpal=15, tarik=.60, jatuh=.28, tebal=.00072)
        for y in (-1, 1):                                                                                  # moncong: bulu halus pendek
            B, N2 = _bola_acak(q(3200), np.array((.036, .037, .029)), g); B = B + (.092, .026 * y, -.036); ok = (B[:, 0] > .085) & (np.linalg.norm(B - (.128, 0, -.014), axis=1) > .017); tambah("moncong", B[ok], N2[ok], np.stack([-.6 + 0 * B[ok, 0], 1.2 * np.sign(B[ok, 1]), -.5 + 0 * B[ok, 0]], -1), np.full(ok.sum(), .0085), MH, s.kp, gumpal=10, tarik=.4, tebal=.0008)
        B, N2 = _bola_acak(q(1800), np.array((.026, .030, .019)), g); B = B + (.090, 0, -.062); ok = B[:, 0] > .080; tambah("dagu", B[ok], N2[ok], np.tile((-.2, 0, -1.0), (ok.sum(), 1)), np.full(ok.sum(), .014), MH, s.kp, gumpal=12, tebal=.0009)
        s.kuping = []
        for y in (-1, 1):
            e = kosong(n("kuping")); e.parent = s.kp; s.kuping.append((y, e)); z = np.linspace(0, 1, 10); ln = lambda r, x: _pipa(np.stack([x + 0 * z, 0 * z, z * .104], -1), r * (1 - z ** 2.2) ** .7 + .003, 18)
            for r, x, m in ((.048, 0, KL), (.033, .013, RZ)): j = J(n("telinga"), ln(r, x), m, e); j.o.matrix_basis = Matrix.Diagonal((.55, 1, 1, 1))
            k = q(3000); zz = g.uniform(0, .97, k); an = g.uniform(PI * .40, PI * 1.60, k); r = .048 * (1 - zz ** 2.2) ** .7 + .003; A = np.stack([.55 * r * np.cos(an), r * np.sin(an), zz * .104], -1); tambah("kuping", A, _satuan(np.stack([np.cos(an), np.sin(an) * .6, 0 * an], -1)), np.tile((-.1, .15 * y, 1.0), (k, 1)), .013 + .012 * (1 - zz), MH, e, gumpal=10, jatuh=0, tebal=.0009)
            k = q(900); A = np.stack([.018 + 0 * np.zeros(k), g.uniform(-.026, .026, k), g.uniform(.002, .030, k)], -1); tambah("jumbai", A, np.tile((1.0, 0, .3), (k, 1)), np.stack([.3 + 0 * A[:, 0], .5 * y + 0 * A[:, 0], .9 + 0 * A[:, 0]], -1), np.full(k, .052), MH, e, gumpal=22, tarik=.8, jatuh=-.1, tebal=.0009)
        # hidung merah bata bergaris gelap, senyum, kumis
        for nm, r, m, p in (("hidung_tepi", (.0105, .0170, .0125), H, (.1215, 0, -.0125)), ("hidung", (.0115, .0140, .0098), bahan("hidung-persia", "#D9705F", .35, Coat_Weight=.4), (.1235, 0, -.0120))): J(n(nm), _bulat(r), m, s.kp).o.matrix_basis = T(p)
        for y in (-1, 1):
            w = np.linspace(0, 1, 14); yy, zz = y * .030 * w, -.041 - .0125 * np.sin(PI * np.clip(w * 1.05, 0, 1)) + .012 * w ** 2; xx = .092 + .036 * np.sqrt(np.clip(1 - ((np.abs(yy) - .026) / .037) ** 2 - ((zz + .036) / .029) ** 2, .02, 1)) + .0065
            J(n("garis_senyum"), _pipa(np.stack([xx, yy, zz], -1), .0026 * (1 - .55 * w ** 3), 8), H, s.kp)
            for k, z in enumerate((-1, 0, 1, 2)):
                w = np.linspace(0, 1, 9); J(n("kumis"), _pipa(np.stack([.118 + .022 * w - .060 * w ** 2, y * (.040 + .150 * w), -.036 + (.022 * z - .008) * w - .026 * w ** 2], -1), .0013 * (1 - .8 * w) + .0002, 6), bahan("kumis", "#FFFFFF", .5), s.kp)
        J(n("garis_senyum"), _pipa(np.array([(.1285, 0, -.022), (.1275, 0, -.032), (.1255, 0, -.041)]), np.full(3, .0022), 8), H, s.kp)
        # mata bulat besar
        s.mata = []
        IR = bahan("iris-" + mata, mata, .15, Coat_Weight=1.0, Emission_Color=mata, Emission_Strength=.10)
        for y in (-1, 1):
            e = kosong(n("mata")); e.parent = s.kp; e.matrix_basis = T((.0835, .053 * y, .014)) @ R(25 * y, "Z") @ R(-3, "Y")
            bg = [J(n(x), _bulat(r), m, e) for x, r, m in (("mata_tepi", (.0215, .0385, .0405), H), ("mata_iris", (.0265, .0335, .0350), IR), ("mata_pupil", (.0295, .0165, .0225), H), ("mata_kilau", (.0060, .0075, .0085), bahan("kilau-mata", "#FFFFFF", .3, Emission_Color="#FFFFFF", Emission_Strength=.6)), ("mata_kilau2", (.0040, .0038, .0040), bahan("kilau-mata", "#FFFFFF")))]
            bg[3].o.location, bg[4].o.location = (.0265, .010, .0135), (.0275, -.010, -.0125); s.mata.append((e, bg))
        s.mulut = kosong(n("mulut")); s.mulut.parent = s.kp; J(n("mulut_isi"), _bulat((.013, .022, .021)), bahan("mulut", "#5B1A20", .6), s.mulut); J(n("lidah"), _bulat((.011, .013, .010)), bahan("lidah", "#E2707A", .55), s.mulut).o.matrix_basis = T((.004, 0, -.009))
        s.atur(Matrix())

    def atur(s, M, kepala=(0, 0, 0), lirik=(0, 0), kedip=0.0, kaget=0.0, tawa=0.0, ekor=0.0, napas=0.0, angin=None, kuping=(0, 0)):
        """kepala: (angguk, tengok, teleng) derajat; tawa 0-1 membuka mulut; angin: detik untuk goyangan bulu, None = diam."""
        s.akar.matrix_world = M; b = 1 + .010 * math.sin(napas * 2.3)
        s.badan.matrix_basis = Matrix.Diagonal((b, b, 1, 1)); s.ekor.matrix_basis = T((-.150, -.010, .052)) @ R(9 * math.sin(ekor * 1.7), "Z")
        s.kp.matrix_basis = T((.080, 0, .470 + .003 * math.sin(napas * 2.3))) @ R(kepala[1], "Z") @ R(kepala[0], "Y") @ R(kepala[2], "X") @ Matrix.Scale(1.17, 4)
        for (y, e), k in zip(s.kuping, kuping): e.matrix_basis = T((-.002, .074 * y, .072)) @ R(-24 * y + k * y, "X") @ R(-8, "Y")
        for e, bg in s.mata:
            v = max(.10, 1 - kedip) * (1 - .35 * tawa); bg[0].o.scale = (1, 1 + .06 * kaget, v * (1 + .06 * kaget)); bg[1].o.scale = (1, 1 + .06 * kaget, v * (1 + .06 * kaget)); bg[2].o.scale = (1, 1 + .25 * kaget, v * (1 + .12 * kaget))
            bg[2].o.location = (0, lirik[0] * .010, lirik[1] * .009)
            for o in bg[3:]: o.o.hide_render = v < .5
        s.mulut.matrix_basis = T((.1140, 0, -.054 - .006 * tawa)) @ Matrix.Diagonal((max(.001, tawa), max(.001, tawa), max(.001, tawa), 1))
        if angin is not None:
            for b_ in s.bulu: b_.goyang(angin, .16, ANGIN)

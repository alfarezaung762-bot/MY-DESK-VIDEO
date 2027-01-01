"""Detik 106,1 sampai 136,2: menggigil, pikiran kacau, berlapis baju dan sarung, lalu menunggu pagi."""
from barang import *
from barang import JAUH
from pendaki import _pendaki, MERAH
from hutan import _batang
from busana import bahan_batik, hero_batik
from pemeran import RAMBUT_HERO
from tokoh_bulat import Jala, bahan_pola
from adegan_e import KERJA, TR, _tempat_gubuk
AT = V((0, 3.02, .10)); MALAM = {**KERJA, "abaikan": [*KERJA["abaikan"], "daun", "bintang", "lapis"], "boleh": [*KERJA["boleh"], ("telapak_tangan", "celana"), ("lengan", "celana"), ("telapak_tangan", "kaki"), ("telapak_tangan", "kepala")]}


def malam_gubuk():
    """Gubuk jas hujan di malam hari. Kembalikan (gubuk, kabut, kabut rendah, lampu isi, lampu belakang)."""
    _tempat_gubuk(); cahaya_malam(); G = Gubuk(); TK = TiraiKabut(TR, .15, "#4A5F92"); KR = KabutRendah((1.6, 5.4, 7.2), warna="#7F95C4"); return G, TK, KR, lampu((-1.5, .2, 2.0), (0, 3, .8), 62, 1.3, "#B7C8FF"), lampu((1.9, 5.6, 2.6), (0, 3, .8), 80, 1.4, "#6F93FF")


def hero_sarung(nama="sarung"):
    """Tokoh utama yang kepala dan lehernya dibungkus sarung kotak."""
    o = _pendaki(nama, "#F5B921", tas="#2F6FD1", tali_=MERAH, pundak="#D9861A", lapis="#1B1F2A", buff=bahan_batik("parang", .16, nama="batik-buff"), gaya_rambut="jilbab", rambut=RAMBUT_HERO, kain="#7A2E3A"); m = bahan_pola("sarung-kotak", "#8A2F3D", "#F0D9A0", .085, .16, "kotak", "#2F5D50")
    for j in o.rambut:
        if not hasattr(j, "o"): continue
        me = j.o.data; X = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", X); X = X.reshape(-1, 3); a = me.attributes.get("pola") or me.attributes.new("pola", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", np.stack([np.arctan2(X[:, 0], -X[:, 1]) * .27, X[:, 2], 0 * X[:, 0]], 1).astype(np.float32).ravel()); me.materials[0] = m
    return o


class Lapisan:
    """Baju hangat yang dipakai berlapis: gelang kain tebal di badan, muncul satu per satu."""
    W = ("#2FA38F", "#D9483B", "#5B5FC7", "#43A85B")

    def __init__(s, o):
        s.q = []; a = np.linspace(0, 2 * PI, 49); b = np.linspace(0, 2 * PI, 20, endpoint=False)
        for i, w in enumerate(s.W):
            z, rx, ry, r = (.520, .640, .750, .845)[i], (.245, .250, .240, .212)[i], (.205, .210, .200, .176)[i], (.064, .066, .062, .054)[i]; P = np.array([[((rx + r * math.cos(q)) * math.cos(p), (ry + r * math.cos(q)) * math.sin(p), r * .92 * math.sin(q)) for q in b] for p in a]); e = kosong(f"lapis{i}", o.badan, (0, 0, z)); j = Jala(f"tk_{o.nama}_lapis{i}", P, bahan("lapis" + w, w, .95, Sheen_Weight=.6, benjol=.5, skala=60), e, .010, tutup=(False, False)); s.q.append((e, j.o, j.g))

    def atur(s, *u):
        for (e, a, b), k in zip(s.q, u): a.hide_render = b.hide_render = k <= .02; e.scale = [max(.02, k)] * 3


def bintang_(r=.05):
    b = bmesh.new(); W = [b.verts.new((r * (1 if i % 2 == 0 else .45) * math.sin(i * PI / 5), 0, r * (1 if i % 2 == 0 else .45) * math.cos(i * PI / 5))) for i in range(10)]; f = b.faces.new(W); q = bmesh.ops.extrude_face_region(b, geom=[f]); [setattr(v, "co", v.co + V((0, .012, 0))) for v in q["geom"] if isinstance(v, bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(b, faces=b.faces); return dari_bm("asap_bintang", b, bahan_nyala("bintang-pusing", "#FFE27A", 2.2, 1), Matrix(), False)


def gigil(T0=106.1, T1=118.25):
    """Menggigil hebat, tangan meleset dari ritsleting, lalu garis getarnya mendadak datar: tanda bahaya."""
    G, TK, KR, li, lb = malam_gubuk(); o = pendaki_utama(); NP = Napas(9, "#C9D8F2", .12); k = Kamera(30, 2.8); C1, C2 = 108.72, 110.92; n = 90; GM = bahan_nyala("garis-getar", "#6FE3FF", 2.6, 1); GB = bahan_nyala("garis-bahaya", "#FF4538", 3.0, 0); g1, g2 = tali([(0, 0, 0)] * n, .013, GM), tali([(0, 0, 0)] * n, .015, GB); [setattr(c, "name", "asap_garis") or setattr(c, "visible_shadow", False) for c in (g1, g2)]; al = lampu((0, 1.0, 1.6), (0, 3, .8), 0, 1.2, "#FF3B30"); DG = bahan_nyala("bintik-garis", "#FFFFFF", 5, 1); dt = bola((0, 0, 0), .026, DG, seg=14); dt.name = "asap_titik"
    kuat = lambda v: halus(105.9, 106.5, v) * (1 - halus(114.92, 115.08, v)); gel = lambda q: kuat(q) * (.6 * math.sin(q * 61) + .4 * math.sin(q * 97 + 1)) * (.75 + .25 * math.sin(q * 7))
    def pada(t):
        v = round(t + T0, 5); G.atur(v); TK.perbarui(v, 1.0); a = kuat(v); s = .0085 * a * math.sin(v * 92); A = AT + V((s, .004 * a * math.sin(v * 71), 0)); M = T(A); zp = C1 <= v < C2; em = halus(115.6, 117.0, v); ps = [109.12, 109.62, 110.12]
        pk = V((-.055, -.335, .535)) + V((.05 * math.sin(v * 31), 0, .022 * math.sin(v * 43))); ds = max(halus(p - .20, p, v) * (1 - halus(p + .05, p + .22, v)) for p in ps); kn = V((-.115, -.40, .47)).lerp(V((-.018 + .045 * (1 if int((v - 108.9) / .5) % 2 else -1), -.300, .555)), ds) + V((.012 * math.sin(v * 70), 0, .010 * math.sin(v * 83)))
        ki, ka = (V((.13, -.33, .42)), kn) if zp else (V((.045, -.275, .49 - .10 * em)), V((-.045, -.275, .535 - .13 * em)))
        duduk(o, A, 0, lutut=.27, turun=.008, miring=10 + 9 * em, kepala=(4 + 13 * em, 0, 3 * a * math.sin(v * 77) * .5 + 7 * em), wajah=rupa(v, (0, "ngeri"), (108.75, "sedih"), (110.95, "ngeri"), (115.05, "datar"), (116.0, "sedih")), kiri=M @ ki, kanan=M @ ka, kedip=1.0 if v > 116.9 and math.sin((v - 116.9) * 2.6) > -.2 else kedip(v, 107.3, 111.8, 113.6, 115.5), siku=(.9, .3, -.5)); NP.perbarui(v, o.MK.translation + V((0, -.27, -.10)), (0, -1, .12), k.o.matrix_world.translation, (106.35, 107.0, 107.65, 108.25, 111.2, 111.9, 112.6, 113.3, 114.0, 114.6, 116.4), .85, 1.4)
        gr = halus(111.1, 111.6, v) if v >= C2 else 0; by = halus(115.35, 115.7, v); X = np.linspace(-.60, .60, n); P = [V((x, 2.30, 1.66 + .115 * gel(v - (.60 - x) * 1.35) * (1 if x < -.6 + 1.2 * gr else 0))) for x in X]; m = max(2, int(n * gr)); P = [P[min(i, m - 1)] for i in range(n)]; atur_tali(g1, P); atur_tali(g2, P); atur_alfa(GB, by * (.65 + .35 * math.sin(v * 9))); g1.hide_render = gr <= 0 or by > .98; g2.hide_render = by <= 0; dt.hide_render = gr <= 0; dt.location = P[-1]; al.data.energy = 46 * halus(116.9, 117.3, v) * max(0, math.sin((v - 117.0) * 7)) ** 2
        if v < C1: u = (v - T0) / (C1 - T0); k.o.data.lens = 27 + 4 * u; k.lihat(V((-.55 + .3 * u, .20 + .35 * u, 1.0)), V((0, 3.0, .86)), A + V((0, 0, .9)), 0)
        elif zp: u = (v - C1) / (C2 - C1); k.o.data.lens = 31; k.lihat(V((.30, 1.52 + .06 * u, .78)), V((-.02, 2.80, .60)), V((0, 2.72, .60)), 3)
        else: u = halus(113.0, 118.2, v); k.o.data.lens = 28; k.lihat(V((.10, .16 + .22 * u, 1.10)), V((0, 3.0, 1.10 - .02 * u)), A + V((0, -.2, .95)), -1.5 * em)
        KR.perbarui(v, k.o.matrix_world.translation, 1.1)
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o], wajah=[(106.2, 108.6, o), (111.0, 118.0, o)], **MALAM); return pada, T1 - T0


def kacau(T0=118.25, T1=125.6):
    """Dunia berputar, lalu terasa panas palsu: jaket dilempar. Sekejap kemudian semuanya kembali biru dan dingin."""
    G, TK, KR, li, lb = malam_gubuk(); o = pendaki_utama(); o2 = hero_batik("gerah"); JK = Terpal("#F5B921", 16, "jaket", .10); BT = [bintang_(.050 + .012 * (i % 2)) for i in range(6)]; k = Kamera(29, 2.8); C1, C2 = 121.60, 124.88; pn = lampu((.9, .6, 2.3), (0, 3, .8), 0, 1.6, "#FF8438"); pb = lampu((-1.8, 4.9, 1.6), (0, 3, .8), 0, 1.4, "#FF9A3C"); NP = Napas(9, "#C9D8F2", .13); KG = [bola((0, 0, 0), .020, bahan("keringat", "#9FDCFF", .1, Emission_Color=(*hx("#9FDCFF"), 1), Emission_Strength=.4), (1, 1, 1.5), seg=10) for _ in range(6)]; [setattr(c, "name", "asap_keringat") for c in KG]; W = bpy.context.scene.world; mp = [n for n in W.node_tree.nodes if n.type == "MAPPING"]
    def pada(t):
        v = round(t + T0, 5); G.atur(v); TK.perbarui(v, 1.0); pus = v < C1; pan = C1 <= v < C2; bk = pan and v >= 123.62; li.data.energy, lb.data.energy = (62, 80) if not pan else (12, 18); pn.data.energy = 135 * pan * (1 + .06 * math.sin(v * 5)); pb.data.energy = 90 * pan
        for q in mp: q.inputs["Rotation"].default_value[1] = .16 * (v - T0) if pus else 0
        o.tampil(not bk); o2.tampil(bk); w = o2 if bk else o; u = (v - T0) / (C1 - T0)
        if not bk: o2.atur((44, -40, 0), 0)
        else: o.atur((44, -40, 0), 0)
        M = T(AT)
        if pus: duduk(o, AT, 0, lutut=.27, miring=8 + 3 * math.sin(v * 1.7), samping=6 * math.sin(v * 2.1), kepala=(4 + 7 * math.sin(v * 1.9), 12 * math.sin(v * 1.3), 15 * math.sin(v * 2.1 + .5)), wajah=rupa(v, (0, "sedih"), (118.9, "bingung"), (120.6, "ngeri")), lirik=(.8 * math.sin(v * 4.2), .5 * math.cos(v * 4.2)), kiri=M @ V((.24, -.20, .50)), kanan=M @ V((-.24, -.20, .50)), kedip=kedip(v, 119.6, 121.0))
        elif pan:
            kp = math.sin(v * 15); bu = halus(123.28, 123.56, v); lp = halus(123.62, 124.05, v); sen = rupa(v, (0, "bingung"), (121.8, "senyum"), (123.6, "tawa")); ki = V((.24, -.24, .44)).lerp(V((.05, -.33, .62)), bu); kn = V((-.31 + .05 * kp, -.32, .85 + .03 * kp)).lerp(V((-.05, -.33, .62)), bu)
            if bk: ki = V((.25, -.23, .44)); kn = V((-.05, -.33, .62)).lerp(V((-.43, -.14, .90)), halus(123.62, 123.85, v)).lerp(V((-.31 + .05 * kp, -.32, .85 + .03 * kp)), halus(124.15, 124.4, v))
            duduk(w, AT, 0, lutut=.30, miring=-3, kepala=(-5, 0, 6 * math.sin(v * 3)), wajah=sen, kiri=M @ ki, kanan=M @ kn, kedip=kedip(v, 122.5, 124.3))
        else: g_ = .0085 * math.sin(v * 92); duduk(o, AT + V((g_, 0, 0)), 0, lutut=.26, turun=.01, miring=12, kepala=(4, 0, 2 * math.sin(v * 77)), wajah="ngeri", kiri=M @ V((.045 + g_, -.275, .49)), kanan=M @ V((-.045 + g_, -.275, .535)))
        lp = min(1, max(0, (v - 123.66) / .55)); JK.o.hide_render = not (bk and lp < 1); q = AT + V((-.42 - 1.0 * lp, -.30 - .5 * lp, 1.0 + .75 * lp - 1.3 * lp * lp)); r_ = 2.4 * lp; X, Y = V((math.cos(r_), 0, math.sin(r_))), V((0, 1, 0)).lerp(V((-math.sin(r_), .4, math.cos(r_))), .6); JK.atur(q - X * .24 + Y * .22, q + X * .24 + Y * .22, q - X * .28 - Y * .26, q + X * .28 - Y * .26, .03, .09, v, .03)
        for i, c in enumerate(BT): a = v * 3.4 + i * 2 * PI / 6; h = o.MK.translation; c.hide_render = not pus or v < 118.75; c.matrix_world = T(h + V((.40 * math.cos(a), .30 * math.sin(a), .33 + .035 * math.sin(a * 2 + v * 2)))) @ R(math.degrees(v * 2 + i), "Y") @ Matrix.Scale(muncul(v, 118.75 + .06 * i, .3), 4)
        for i, c in enumerate(KG): u_ = (v * 1.5 + i / 6) % 1.0; h = w.MK.translation; sx = -1 if i % 2 else 1; c.hide_render = not pan; c.location = h + V((sx * (.24 + .16 * u_), -.20, .10 + .12 * u_ - .34 * u_ * u_)); c.scale = [max(.05, math.sin(PI * u_))] * 3
        if pus: k.o.data.lens = 27 + 3 * math.sin(v * 1.6); k.lihat(V((.22 * math.sin(v * 1.4), .55 + .25 * u, 1.05)), V((.05 * math.sin(v * 1.9), 3.0, .92)), AT + V((0, 0, .85)), 15 * math.sin((v - T0) * 1.7) * min(1, (v - T0) * 1.5))
        elif pan: u_ = (v - C1) / (C2 - C1); k.o.data.lens = 29; k.lihat(V((-.35 + .3 * u_, .55, .98)), V((-.10, 3.0, .92)), AT + V((0, 0, .85)), 4 - 6 * u_)
        else: k.o.data.lens = 38 - 5 * (v - C2) / (T1 - C2); k.lihat(V((.05, .85, .95)), V((0, 3.0, .96)), AT + V((0, 0, .85)), 0)
        NP.perbarui(v, o.MK.translation + V((0, -.27, -.10)), (0, -1, .12), k.o.matrix_world.translation, (124.98,) if v >= C2 else (118.6, 119.5, 120.4, 121.2) if pus else (), .9, 1.5); KR.perbarui(v, k.o.matrix_world.translation, 0 if pan else 1.1)
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o, o2], wajah=[(118.4, 121.5, o), (121.7, 123.5, o)], lompat=[(123.55, 123.70)], **MALAM); return pada, T1 - T0


def hangat(T0=125.6, T1=136.2):
    """Baju masuk satu per satu sampai badannya bulat, sarung membungkus kepala, lutut dipeluk, lalu bintang berputar sampai fajar."""
    G, TK, KR, li, lb = malam_gubuk(); o = pendaki_utama(); o2 = hero_sarung(); L1, L2 = Lapisan(o), Lapisan(o2); KN = Terpal("#8A2F3D", 18, "sarung", .05); k = Kamera(29, 2.8); C1, C2 = 129.10, 133.36; NP = Napas(9, "#C9D8F2", .11); W = bpy.context.scene.world; nt = W.node_tree; mp = [n for n in nt.nodes if n.type == "MAPPING"]; rp = next(n for n in nt.nodes if n.type == "VALTORGB"); bg = next(n for n in nt.nodes if n.type == "BACKGROUND"); w0 = [tuple(e.color) for e in rp.color_ramp.elements]; hg = lampu((.8, 1.0, 1.7), (0, 3, .7), 0, 1.0, "#FFC890"); BL = bola((0, 0, 0), 3.4, bahan_nyala("bulan", "#FFF7DE", 5, 1), seg=36); BL.name = "lampu_bulan"; HT = [q for q in bpy.data.objects if q.name.split(".")[0] in ("pohon_daun", "pohon_batang", "pohon_gubuk", "daun_kering", "asap_kabut")]; gg = np.random.default_rng(8); t_, b_ = Tumpukan(), Tumpukan(); [(lambda x, y, q: t_.taruh(bentuk_cemara(i % 3), (x, y, -.3), i, q, .75, _batang(b_, (x, y, -.3), .13, 8.4 * q, gg)))((-1) ** i * gg.uniform(3.2 if i < 14 else 0, 17), gg.uniform(9, 14) if i < 14 else gg.uniform(16, 26), gg.uniform(.45, .70)) for i in range(46)]; SL = [t_.jadi("pohon_siluet", bpy.data.materials["daun-hutan"], False), b_.jadi("pohon_siluet_batang", bpy.data.materials["batang-hutan"])]; ST = (126.42, 126.86, 127.34, 128.10); KL = [Terpal(w, 12, f"baju{i}", .08) for i, w in enumerate(Lapisan.W)]
    def pada(t):
        v = round(t + T0, 5); G.atur(v); TK.perbarui(v, 1.0); M = T(AT); sr = v >= 130.72; o.tampil(not sr); o2.tampil(sr); w = o2 if sr else o; pj = halus(133.3, 135.9, v); fj = halus(134.9, 136.1, v); (o if sr else o2).atur((44, -40, 0), 0)
        L1.atur(*[muncul(v, s, .30) if not sr else 0 for s in ST]); L2.atur(*[1 if sr else 0] * 4); hp = max([math.exp(-max(0, v - s) * 8) * (v > s) for s in ST] + [0]); ge = .006 * math.sin(v * 88) * (1 - halus(128.2, 129.6, v)); A = AT + V((ge, 0, .05 * hp))
        for i, (c, s) in enumerate(zip(KL, ST)): u = (v - s + .36) / .40; c.o.hide_render = not 0 < u < 1; u = min(1, max(0, u)); q = V((-1.25 if i % 2 else 1.25, 2.0, 1.9)).lerp(AT + V((0, -.12, .62)), u) + V((0, 0, .35 * math.sin(PI * u))); z = .20 * (1 - .55 * u); c.atur(q + V((-z, 0, z)), q + V((z, 0, z)), q + V((-z, 0, -z)), q + V((z, 0, -z)), .02, .10, v, .03)
        pl = halus(131.62, 132.15, v); rp_ = halus(132.45, 132.85, v); tr = halus(129.55, 129.9, v) * (1 - halus(130.9, 131.2, v)); bx = .012 * math.sin((v - 133) * 2.2) * rp_
        ki = V((.27, -.24, .47)).lerp(V((.41, -.13, .93)), tr).lerp(V((.075, -.445, .335)), pl); kn = V((-.27, -.24, .47)).lerp(V((-.41, -.13, .93)), tr).lerp(V((-.075, -.445, .335)), pl); up = [math.exp(-((v - s - .02) / .10) ** 2) for s in ST]; dr = .05 * sum(up)
        duduk(w, A, 0, lutut=.29 - .055 * pl - .02 * rp_, miring=7 + 9 * pl + 60 * bx, kepala=(5 + 8 * pl * (1 - .3 * rp_), 0, 4 * math.sin(v * 9) * (tr > .3)), wajah=rupa(v, (0, "ngeri"), (126.5, "bingung"), (128.2, "senyum"), (130.8, "senyum"), (132.9, "nikmat")), kiri=M @ (ki + V((dr, 0, dr))), kanan=M @ (kn + V((-dr, 0, dr))), kedip=kedip(v, 127.7, 129.3, 131.5) if v < 132.9 else 0, siku=(1.0, .2, -.4))
        u = min(1, max(0, (v - 129.95) / .77)); KN.o.hide_render = not 129.45 < v < 130.72; h = o.MK.translation; q = (h + V((0, -.34, -.30))).lerp(h + V((0, -.02, .40)), halus(0, .75, u)); b = .17 + .24 * u; KN.atur(q + V((-b, .22 * u, .02 - .22 * u)), q + V((b, .22 * u, .02 - .22 * u)), q + V((-b, -.26 * u, -.42 + .02 * u)), q + V((b, -.26 * u, -.42 + .02 * u)), -.12 * u, .04, v, .02)
        hg.data.energy = 20 * halus(128.0, 129.5, v) + 14 * rp_; li.data.energy = 62 - 14 * pj; lb.data.energy = 80
        for q in mp: q.inputs["Rotation"].default_value[1] = -1.25 * pj
        for e, a, b in zip(rp.color_ramp.elements, w0, ("#F2A56B", "#5C6FAE", "#22346E")): e.color = [x + (y - x) * fj for x, y in zip(a, (*hx(b), 1))]
        bg.inputs[1].default_value = 1.0 - .10 * fj; a = -.55 + 1.7 * pj; BL.hide_render = v < C2; BL.location = V((62 * math.sin(a - .35), 95, 16 + 40 * math.cos(a - .35)))
        if v < C1: u = (v - T0) / (C1 - T0); k.o.data.lens = 28; k.lihat(V((-.30 + .4 * u, .30 - .1 * hp, 1.0)), V((0, 3.0, .86)), AT + V((0, 0, .8)), 0)
        elif v < C2: u = (v - C1) / (C2 - C1); k.o.data.lens = 31 - 2 * halus(131.6, 132.8, v); k.lihat(V((.45 - .4 * u, .40, 1.02 - .1 * u)), V((0, 3.0, .90 - .14 * halus(131.6, 132.8, v))), AT + V((0, 0, .8)), 0)
        else: k.o.data.lens = 22; k.lihat(V((.25, -2.4 - .5 * pj, .60)), V((0, 3.0, 2.05)), AT + V((0, 0, .7)), 0)
        tampilkan(HT, v < C2); tampilkan(SL, v >= C2)
        k.o.data.dof.aperture_fstop = 2.8 if v < C2 else 9; NP.perbarui(v, w.MK.translation + V((0, -.27, -.10)), (0, -1, .12), k.o.matrix_world.translation, (125.8, 126.6, 128.6, 130.0, 131.4, 132.9), .9, 1.1); KR.perbarui(v if v < C2 else C2 + 6 * (v - C2), k.o.matrix_world.translation, 1.0)
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o, o2], wajah=[(125.8, 129.0, o), (131.0, 133.2, o2)], lompat=[(130.65, 130.80)], **MALAM); return pada, T1 - T0

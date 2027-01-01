"""Detik 82,6 sampai 106,1: butuh tempat berlindung, tenda dibawa teman, merakit jas hujan, dan alas daun."""
from barang import *
from hutan import _batang
from tangan import Isyarat
from adegan_a import AMAN
from adegan_c import _tanah_berlapis
TR = (9.5, 13, 17.5, 23, 30)
KERJA = {**AMAN, "abaikan": [*AMAN["abaikan"], "kain", "batu", "hp", "peluit"]}


def _tempat_gubuk(bebas=()): return lapang(23, ((0, 3.2, 2.1), (0, .6, 2.0), (0, -1.6, 1.8), (-2.6, 2.6, 1.6), (2.4, 3.6, 1.2), (-4.0, 2.6, 1.7), (-5.0, .9, 1.7), (-3.4, .6, 1.5), *bebas))


def alat(T0=82.6, T1=89.9):
    """Bayangan tenda yang diharapkan, tenda sebenarnya dipakai temannya sambil tertawa, dan yang tersisa hanya jas hujan lebar."""
    _tempat_gubuk(); cahaya_senja(); o = pendaki_utama(); W = [teman(i) for i in range(4)]; TK = TiraiKabut(TR, .17, "#A79BB4"); KR = KabutRendah((3.4, 4.8, 6.6), warna="#C6B8C6"); k = Kamera(30, 2.8); lm = lampu((-1.5, -1.6, 2.3), (0, 1.6, 1), 46, 1.4, "#FFD9B0"); C1, C2 = 84.62, 87.52; A = V((-.36, 1.55, .004)); SI = Isyarat("tunjuk_samping")
    GT = bahan_nyala("tenda-bayangan", "#EAF4FF", 1.6, 0); GR = [tali([V((.62 + a * .58, 2.1 + b, c)), V((.62 + d * .58, 2.1 + e, f))], .012, GT) for a, b, c, d, e, f in ((-1, -.5, 0, 1, -.5, 0), (-1, -.5, 0, 0, -.5, .98), (1, -.5, 0, 0, -.5, .98), (-1, .7, 0, 0, .7, .98), (1, .7, 0, 0, .7, .98), (0, -.5, .98, 0, .7, .98), (-1, -.5, 0, -1, .7, 0), (1, -.5, 0, 1, .7, 0))]; [setattr(c, "name", "asap_tenda") for c in GR]
    B = V((70, 0, 0)); r = Rakit(); X, Y = np.meshgrid(np.linspace(-9, 9, 40), np.linspace(-6, 12, 40), indexing="ij"); r.kisi(np.stack([X + B.x, Y, 0 * X], -1), (1, 1, 1)); r.jadi("tanah_kemah", [bahan_foto("polyhaven:dirt_floor", 2.3, warna="#5B5A38", campur=.55)]); tenda(B + V((-.92, 4.6, 0)), "#E4572E", 14); tenda(B + V((1.05, 4.9, 0)), "#2E86AB", -16); g = np.random.default_rng(3); t, b = Tumpukan(), Tumpukan()
    for i in range(16): x = (-1) ** i * g.uniform(2.6, 7); y = g.uniform(5.4, 11); L = _batang(b, (B.x + x, y, 0), .15, 7.6, g); t.taruh(bentuk_cemara(i % 3), (B.x + x, y, -.1), i, .9, .8, L)
    t.jadi("pohon_kemah", bpy.data.materials["daun-hutan"], False); b.jadi("pohon_kemah_batang", bpy.data.materials["batang-hutan"]); AP = titik_lampu_(B + V((0, 2.55, .35)), 26); KY = [tabung(B + V((.22 * math.cos(a), 2.6 + .22 * math.sin(a), .05)), B + V((-.05 * math.cos(a), 2.6 - .05 * math.sin(a), .16)), .035, bahan("kayu-bakar", "#5A3D28", .9), None, 10) for a in np.linspace(0, 2 * PI, 6)[:-1]]; [setattr(c, "name", "batang_kayu") for c in KY]; FM = [bahan_nyala(f"api{i}", w, e, .95) for i, (w, e) in enumerate((("#FF6A1A", 5), ("#FFA62B", 6), ("#FFE27A", 8)))]; FL = [tabung((0, 0, 0), (0, 0, h), r_, m, None, 14, 0, .004) for h, r_, m in ((.46, .15, FM[0]), (.34, .105, FM[1]), (.21, .06, FM[2]))]; [setattr(c, "name", "asap_api") for c in FL]
    KN = Terpal(nama="jas", n=26); POS = ((-1.14, 2.58, 58), (-.44, 3.42, 16), (.48, 3.42, -16), (1.18, 2.58, -58))
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1.0); AP.data.energy = (26 + 6 * math.sin(v * 17) + 4 * math.sin(v * 29)) * (C1 <= v < C2)
        for i, c in enumerate(FL): c.matrix_world = T(B + V((.012 * math.sin(v * 21 + i), 2.6, .07))) @ R(5 * math.sin(v * 13 + 2 * i), "Y") @ Matrix.Diagonal((1 + .10 * math.sin(v * 19 + i), 1, 1 + .22 * math.sin(v * 23 + 3 * i), 1))
        for i, w in enumerate(W):
            if not w.tampil(C1 <= v < C2): w.atur((40 + i, -40, 0), 0); continue
            x, y, a = POS[i]; p = B + V((x, y, 0)); M = T(p) @ R(a, "Z"); wv = halus(85.5 + .12 * i, 85.8 + .12 * i, v); sis = "kiri" if x > 0 else "kanan"; s_ = 1 if x > 0 else -1; h = {"kiri": M @ V((.22, -.36, .66)), "kanan": M @ V((-.22, -.36, .66))}
            if i in (0, 3): h[sis] = h[sis].lerp(M @ V((s_ * .42 + .07 * math.sin(v * 12 + i), -.10, 1.15)), wv)
            w.atur(p + V((0, 0, .02 * abs(math.sin(v * 6 + i)))), a, miring=3 + 3 * math.sin(v * 5 + i), kepala=(-4 + 5 * math.sin(v * 7 + 2 * i), 0, 4 * math.sin(v * 3 + i)), wajah="tawa", kedip=kedip(v, 85.2 + .3 * i, 86.6 + .2 * i), **h)
        if v < C1:
            n = halus(83.75, 84.0, v); P = T(A) @ R(14, "Z"); q = SI.pose(P @ Matrix.Diagonal((-1, 1, 1, 1)), n); q = dict(kiri=q["kanan"], kanan=q["kiri"], genggam=q["genggam"][::-1], siku=q["siku"]); o.atur(A, 14 + 8 * n, miring=2, kepala=(-3, 26 * n + 10 * math.sin((v - 82.6) * 3) * (1 - n), 0), wajah=rupa(v, (0, "bingung"), (83.8, "tawa")), kedip=kedip(v, 83.3), **q); atur_alfa(GT, .85 * halus(83.95, 84.25, v) * (.8 + .2 * math.sin(v * 9)) * (1 - halus(84.5, 84.6, v))); u = (v - T0) / (C1 - T0); k.o.data.lens = 27; k.lihat(V((.06, -1.85 + .2 * u, 1.10)), V((.06, 1.9, .90)), A + V((0, 0, 1)), 0); KN.o.hide_render = True
        elif v < C2: o.atur((44, -40, 0), 0); u = (v - C1) / (C2 - C1); k.o.data.lens = 22 + 2 * u; k.lihat(B + V((.35 - .5 * u, -1.35 + .3 * u, 1.35)), B + V((.02, 3.2, .92)), B + V((0, 2.9, 1)), 0); KN.o.hide_render = True
        else:
            A2 = V((0, 1.45, .004)); M = T(A2); a = halus(87.75, 88.05, v); up = halus(88.46, 88.90, v); bk = halus(88.28, 89.10, v); KN.o.hide_render = a < .35; kr, kn = M @ campur_titik(campur_titik(V((.26, .10, .66)), V((.10, -.30, .62)), a), V((.43, -.20, 1.10)), up), M @ campur_titik(campur_titik(V((-.26, .10, .66)), V((-.10, -.30, .62)), a), V((-.43, -.20, 1.10)), up); w = .06 + .94 * bk; pu = .5 * (kr + kn); kl = V((0, -.05 - .16 * (1 - bk), -.22 * (1 - bk))); L_, R_ = pu.lerp(kn, w) + kl, pu.lerp(kr, w) + kl; pj = .16 + 1.0 * bk; fl = .09 * math.sin((v - 88.6) * 9) * math.exp(-max(0, v - 88.7) * 2); KN.atur(L_ + V((-.16 * bk, 0, .03)), R_ + V((.16 * bk, 0, .03)), L_ + V((-.20 * bk, -.05 - .25 * fl, -pj)), R_ + V((.20 * bk, -.05 + .25 * fl, -pj)), .02, .05 + abs(fl), v, .012 + .03 * (1 - bk))
            o.atur(A2, 0, miring=8 * a * (1 - up) - 3 * up, kepala=(10 * a * (1 - up) - 3 * up, 0, 7 * halus(89.2, 89.4, v)), wajah=rupa(v, (0, "bingung"), (88.3, "kaget"), (89.2, "senyum")), kiri=kr, kanan=kn, genggam=.8, kedip=kedip(v, 88.05, 89.5)); u = halus(88.4, 89.3, v); k.o.data.lens = 28 - 3 * u; k.lihat(V((.05, -.95 - .55 * u, 1.05)), V((0, 1.45, .86)), o.MK.translation, 0)
        if v >= C1: atur_alfa(GT, 0)
        KR.perbarui(v, k.o.matrix_world.translation, .9 if v < C1 or v >= C2 else 0); lm.location = V((-1.5, -1.6, 2.3)) if v < C1 or v >= C2 else B + V((-1.5, -1.6, 2.3)); lm.data.energy = 46 if v < C1 or v >= C2 else 18
    pada.periksa = cek(T0, [C1 - T0, C2 - T0], [o, *W], wajah=[(82.7, 84.5, o), (84.8, 87.4, W[1])], **KERJA); return pada, T1 - T0


def titik_lampu_(p, e, w="#FF9A3C"):
    from malam import titik_lampu; q = titik_lampu(p, max(e, 13), w, .12); q.data.use_shadow = True; return q


def rakit(T0=89.9, T1=100.2):
    """Dua pohon, tali sepatu merah lepas dari sepatunya, ujung atas terikat, ujung bawah ditarik miring melawan angin, dua batu jatuh menindih."""
    _tempat_gubuk(); cahaya_senja(.70); G = Gubuk(daun=False); o = pendaki_utama(); TK = TiraiKabut(TR, .15, "#A79BB4"); KR = KabutRendah((5.4, 6.8, 8.4), warna="#C6B8C6"); k = Kamera(27, 4.5); lm = lampu((-1.7, -1.8, 2.8), (0, 2.6, 1), 80, 1.8, "#FFD9B0"); TL = [x for x in bpy.data.objects if x.name.startswith("tk_hero_tali_sepatu") or x.name.startswith("tk_hero_simpul")]; m = bahan("tali-lepas", "#E22B2B", .55, Sheen_Weight=.4); TS = [tali([(0, 0, 0)] * 13, .013, m) for _ in range(2)]; [setattr(c, "name", "tali_lepas") for c in TS]; HL = bahan_nyala("sorot-pohon", "#FFE27A", 2.2, 0); LK = [cincin((x, G.YP, 1.0), .20, .012, HL, seg=40) for x in (-G.XP, G.XP)]; [setattr(c, "name", "asap_sorot") for c in LK]
    AN = [bahan_nyala(f"angin{i}", "#EAF6FF", 1.3, 0) for i in range(8)]; AT = [tali([(0, 0, 0)] * 26, .013, q) for q in AN]; [setattr(c, "name", "asap_angin") or setattr(c, "visible_shadow", False) for c in AT]; g = np.random.default_rng(6); fa = g.uniform(0, 1, (8, 3)); DD = [bola((0, 0, 0), .06, bahan("debu-batu", "#A48C6C", .95), seg=10) for _ in range(16)]; [setattr(c, "name", "asap_debu") for c in DD]
    pr = [(6.9, .45), (5.6, .42), (4.75, .50), (4.05, 1.02), (3.3, 1.86), (2.5, 2.10), (1.4, 2.02), (.2, 1.90)]; ya, za = np.array([p[0] for p in pr]), np.array([p[1] for p in pr]); sy = lambda q: np.interp(q, np.linspace(0, 1, 8), ya); sz = lambda q: np.interp(q, np.linspace(0, 1, 8), za)
    PJ = Lintasan((89.9, (0, 1.30, 0)), (91.6, (0, 1.30, 0), (0, 0, 0)), (93.35, (0, 1.30, 0), (0, 0, 0)), (94.2, (0, 2.45, 0), (0, 0, 0)), (95.55, (0, 2.45, 0), (0, 0, 0)), (96.45, (-1.66, 3.05, 0)), (97.32, (-1.66, 4.75, 0), (0, 0, 0)), (100.2, (-1.62, 4.75, 0))); HD = Lintasan((89.9, 0), (93.02, 0), (93.86, 180), (95.40, 180), (95.80, 250), (96.20, 250), (96.80, 180), (97.05, 180), (97.52, 100), (100.2, 100))
    mt = Lintasan((89.9, (0, -2.15, 1.35)), (95.6, (0, -1.75, 1.45), (0, 0, 0)), (97.6, (-4.9, .75, 1.95), (0, 0, 0)), (100.2, (-4.65, 1.05, 1.85))); lt = Lintasan((89.9, (0, 2.6, .92)), (95.6, (0, 2.8, .98), (0, 0, 0)), (97.6, (-.25, 3.95, .78), (0, 0, 0)), (100.2, (-.25, 3.95, .76)))
    from gaya_jalan import Langkah; J, JR = Langkah("maju"), Langkah("lari")
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1.0); p = PJ(v) + V((0, 0, .004)); hd = HD(v); M = T(p) @ R(hd, "Z"); lps = halus(91.95, 92.45, v); ats = halus(94.12, 94.70, v); bwh = halus(96.80, 97.95, v); bt = (halus(99.12, 99.36, v), halus(99.45, 99.70, v)); jk = halus(91.75, 92.0, v) * (1 - halus(92.5, 92.8, v)); tr = halus(94.55, 94.8, v) * (1 - halus(95.4, 95.6, v)); tk = halus(97.1, 97.5, v)
        atur_alfa(HL, .9 * halus(90.5, 90.7, v) * (1 - halus(91.5, 91.8, v)) * (.6 + .4 * math.sin(v * 11))); d0 = M @ V((.34, -.22, .82)), M @ V((-.34, -.22, .82)); gl = halus(93.75, 94.0, v)
        a0, b0 = (M @ V((-.40, -.34, 1.05)), M @ V((.40, -.34, 1.05))) if v < 93.4 else (M @ V((.40, -.34, 1.05)), M @ V((-.40, -.34, 1.05))); G.t.o.hide_render = v < 93.42; G.atur(v, ats, bwh, bt, 0, (a0, b0), .012 + .03 * bwh)
        if G.t.o.hide_render: tampilkan([*G.r, *G.c], False)
        lari = max(0, (PJ(min(v + .02, 100.2)) - PJ(max(v - .02, 89.9))).length / .04); s = sum((PJ(q + .03) - PJ(q)).length for q in np.arange(89.9, v, .03)); kr, kn = d0
        if jk > 0: kr, kn = kr.lerp(M @ V((.14, -.30, .17)), jk), kn.lerp(M @ V((-.14, -.30, .17)), jk)
        ag = halus(92.45, 92.8, v) * (1 - halus(93.3, 93.5, v)); kr, kn = kr.lerp(M @ V((.40, -.30, .98)), ag), kn.lerp(M @ V((-.40, -.30, .98)), ag); up = halus(93.8, 94.2, v) * (1 - halus(95.5, 95.8, v)); kr, kn = kr.lerp(M @ V((.42, -.22, 1.12)), up), kn.lerp(M @ V((-.42, -.22, 1.12)), up); kr, kn = kr.lerp(M @ V((.12, -.41, .55)), tk), kn.lerp(M @ V((-.12, -.41, .60)), tk); bagi = dict(wajah=rupa(v, (0, "senyum"), (91.8, "datar"), (92.7, "senyum"), (97.0, "kesal"), (99.75, "tawa")), kedip=kedip(v, 90.7, 93.0, 98.4))
        if lari > .12: (J if v < 95 else JR).atur(o, p, hd, s, kiri=kr, kanan=kn, berhenti=1 - halus(.12, 1.0, lari), genggam=(.8, .8), miring=2 + 9 * tk * (1 - bt[1]), **bagi)
        else: n = halus(90.35, 90.6, v) * (1 - halus(91.4, 91.65, v)); q1, q2 = kr.lerp(M @ V((.58, -.16, .92)), n), kn.lerp(M @ V((-.58, -.16, .92)), n); o.atur(p, hd, jongkok=.17 * jk, miring=26 * jk + 2 + 9 * tk * (1 - bt[1]), kepala=(8 * jk - 4 * up, 24 * math.sin((v - 90.4) * 5) * n, 0), kiri=q1, kanan=q2, genggam=(.8, .8) if n < .5 else (2, 2), **bagi)
        lp_ = v > 92.02; tampilkan(TL, not lp_)
        for i, c in enumerate(TS): x = -1 if i else 1; h = kn if i else kr; f = p + R(hd, "Z") @ V((.09 * x, -.16, .10)); c.hide_render = not 92.02 < v < 94.3; e = f.lerp(h + V((.02 * x, -.03, -.36)), lps); atur_tali(c, [h.lerp(e, q) + V((.035 * math.sin(q * 6 + v * 5) * lps, 0, -.02 * math.sin(PI * q))) for q in np.linspace(0, 1, 13)])
        for i, (c, q) in enumerate(zip(AT, AN)):
            aw = halus(98.0, 98.35, v); u = (v * .62 + fa[i, 0]) % 1.0; h0 = max(0, u - .30); qs = np.linspace(h0, u, 26); x = (-.95 + 1.9 * i / 7); on = np.clip((qs - .18) / .2, 0, 1); atur_tali(c, [(x + .05 * math.sin(w * 9 + i), float(sy(w)), float(sz(w)) - .22 * (i % 3) * (1 - float(np.clip((w - .28) / .2, 0, 1))) + .06 * (i % 2)) for w in qs]); atur_alfa(q, .75 * aw * min(1, u * 5) * min(1, (1 - u) * 5)); c.hide_render = aw <= 0
        for i, c in enumerate(DD): z0 = 99.36 if i < 8 else 99.70; u = min(1, max(0, (v - z0) / .55)); a = 2 * PI * (i % 8) / 8; x = -1.02 if i < 8 else 1.02; c.hide_render = not 0 < u < 1; c.location = (x + (.12 + .34 * u ** .6) * math.cos(a), G.YB - .04 + (.12 + .30 * u ** .6) * math.sin(a), .05 + .10 * u); c.scale = [max(.01, (1 - u) * (1 + 1.6 * u))] * 3
        gt = .012 * (math.exp(-max(0, v - 99.36) * 9) * (v > 99.36) + math.exp(-max(0, v - 99.70) * 9) * (v > 99.70)); m_ = mt(v); k.o.data.lens = 27 - 3 * halus(95.8, 97.4, v); k.lihat(m_ + V((0, 0, gt * math.sin(v * 90))), lt(v), V((0, 2.6, 1)) if v < 95.8 else V((0, 3.6, .8)), 0); lm.location = V((-1.7, -1.8, 2.8)).lerp(V((-3.6, .6, 2.9)), halus(95.8, 97.4, v)); lm.rotation_euler = (V((0, 3.0, .8)) - lm.location).to_track_quat("-Z", "Y").to_euler(); KR.perbarui(v, m_, .6)
    pada.periksa = cek(T0, [], [o], wajah=[(90.0, 91.6, o)], **{**KERJA, "boleh": [*KERJA["boleh"], ("telapak_tangan", "sandal"), ("telapak_tangan", "sol"), ("telapak_tangan", "celana"), ("lengan", "celana"), ("telapak_tangan", "kaki")]}); return pada, T1 - T0


def alas(T0=100.2, T1=106.1):
    """Potongan tanah dari samping: daun kering menumpuk, lalu diperlihatkan apa jadinya tanpa alas: panas badan tersedot tanah dingin."""
    cahaya_senja(.78); hutan(benih=23, y0=3.0, y1=40, bebas=((0, 4, 2.4), (0, 6, 2))).jalur.hide_render = True; x = np.linspace(-4, 4, 60); _tanah_berlapis(x, 0 * x + .015 * np.sin(x * 3), -3.2, -.55, 5.0); o = pendaki_utama(); TK = TiraiKabut(TR, .15, "#A79BB4"); k = Kamera(30, 7); lm = lampu((-1.8, -3.2, 2.6), (0, .2, .5), 110, 1.8, "#FFE2C2"); g = np.random.default_rng(12); DK = bahan("daun-kering", "#FFFFFF", .8, titik=True); LP = []
    for j in range(6):
        t = Tumpukan()
        for i in range(60): xx = g.uniform(-.98, .98); t.taruh(bentuk_serasah(40 + i % 3), (xx, g.uniform(-.40, .75), .030 + .042 * j * (1 - (abs(xx) / 1.05) ** 4)), g.uniform(0, 6), g.uniform(.30, .55), g.uniform(.85, 1.2), (g.uniform(-.12, .12), g.uniform(-.12, .12)))
        LP.append(t.jadi(f"daun_lapis{j}", DK, False))
    DG = [bahan_nyala(f"dingin{i}", "#3E8BFF", .9, 0) for i in range(3)]; DB = [kotak((0, -.60 - .002 * i, -.32 - .34 * i), (2.5 - .4 * i, .004, .62 + .3 * i), m, tumpul=0) for i, m in enumerate(DG)]; [setattr(c, "name", "asap_dingin") or setattr(c, "visible_shadow", False) for c in DB]
    PM = [bahan_nyala(f"panah{i}", "#FF4A2E", 2.0, 0) for i in range(7)]; PN = []
    for i, m in enumerate(PM): e = kosong(f"panah{i}"); PN.append((e, m, [tabung((0, 0, 0), (0, 0, -.26), .022, m, e, 14, 0), tabung((0, 0, -.24), (0, 0, -.40), .058, m, e, 18, 0, .003)])); [setattr(c, "name", "asap_panah") or setattr(c, "visible_shadow", False) for c in PN[-1][2]]
    HT = bahan_nyala("hangat-badan", "#FF8A3C", 1.2, 0); HB = bola((0, .02, .62), .50, HT, (1.0, .10, 1.12), seg=36); HB.name = "asap_hangat"; HB.visible_shadow = False
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, .9); ang = halus(103.45, 103.85, v) * (1 - halus(105.25, 105.5, v)); gg = .007 * math.sin(v * 85) * ang
        for j, c in enumerate(LP): u = min(1, max(0, (v - 101.05 - .27 * j) / .42)); jt = 1 - (1 - u) ** 2 if u < 1 else 1; c.hide_render = u <= 0; c.location = (0, 0, 1.5 * (1 - jt) + (.0 if j else 0) + 1.15 * ang * (1 + .06 * j)); c.scale = (1, 1, 1)
        tb = .20 * halus(101.3, 102.75, v) * (1 - ang); lom = .10 * math.sin(PI * min(1, max(0, (v - 102.72) / .36))); A = V((gg, .08, tb * .92 + lom)); dk = halus(102.72, 103.05, v); an = halus(100.75, 101.0, v) * (1 - dk); M = T(A) @ R(-12, "Z")
        if dk < .02: o.atur(V((-.70, 1.02, .03)).lerp(V((-.70, 1.02, .03)), 0), 24, miring=8 * an, kepala=(8 * an, 0, 0), wajah="senyum", kiri=T((-.70, 1.02, .03)) @ R(24, "Z") @ V((.24, -.40 - .05 * math.sin(v * 12) * an, .70 + .10 * math.sin(v * 12) * an)).lerp(V((.20, -.28, .36)), halus(102.25, 102.72, v)), kanan=T((-.70, 1.02, .03)) @ R(24, "Z") @ V((-.20, -.42 + .05 * math.sin(v * 12) * an, .66 - .10 * math.sin(v * 12) * an)).lerp(V((-.20, -.28, .36)), halus(102.25, 102.72, v)), kedip=kedip(v, 101.7))
        else: q = V((-.70, 1.02, .03)).lerp(A, dk) + V((0, 0, .22 * math.sin(PI * dk))); M = T(q) @ R(-12 * dk + 24 * (1 - dk), "Z"); o.atur(q, -12 * dk + 24 * (1 - dk), jongkok=.225 * dk, miring=5 + 5 * ang, kepala=(5 * ang, 0, 0), wajah=rupa(v, (0, "senyum"), (103.6, "ngeri"), (105.4, "senyum")), kiri=M @ campur_titik(V((.20, -.28, .36)), V((.05, -.27, .50)), ang), kanan=M @ campur_titik(V((-.20, -.28, .36)), V((-.05, -.27, .54)), ang), kaki_kiri=(.105, -.31 * dk, 0), kaki_kanan=(-.105, -.31 * dk, 0), kedip=kedip(v, 103.3, 105.7))
        for i, m in enumerate(DG): atur_alfa(m, (.20 + .26 * ang) * halus(103.2, 103.6, v) * (1, .7, .45)[i])
        atur_alfa(HT, .0 * halus(103.3, 103.7, v) * (1 - .55 * ang)); on = halus(103.4, 103.6, v)
        for i, (e, m, _) in enumerate(PN): cp = 1.0 if ang > .5 else .55; u = (v * cp + i * .37) % 1.0; xx = (-.54 + .18 * i); e.matrix_world = T((xx, -.64, .20 - .02 * abs(i - 3) - (.95 if ang > .5 else .10) * u)) @ Matrix.Scale(1.15 if ang > .5 else .52, 4); atur_alfa(m, .95 * on * min(1, u * 5) * min(1, (1 - u) * 4) * (1 if ang > .5 else .75))
        u = halus(102.9, 103.8, v); k.o.data.lens = 28 + 2 * u; k.lihat(V((-.35 + .35 * u, -4.35, .95 - .35 * u)), V((-.35 + .35 * u, 0, .60 - .22 * u)), V((0, -.4, .4)), 0)
    pada.periksa = cek(T0, [], [o], wajah=[(103.2, 106.0, o)], **{**KERJA, "abaikan": [*KERJA["abaikan"], "daun", "tanah", "kaki"]}); return pada, T1 - T0

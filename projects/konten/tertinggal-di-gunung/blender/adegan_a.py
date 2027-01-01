"""Detik 0 sampai 6,2: tali sepatu merah di depan lensa, rombongan lewat, kabut menelan mereka, lalu wajah kaget di jalur kosong."""
from hutan import *
from pendaki import pendaki_utama, teman, MERAH
from gaya_jalan import Langkah
AMAN = dict(boleh=[("telapak_tangan", "torso"), ("lengan", "torso"), ("tangan", "sandal"), ("tangan", "sol"), ("tangan", "tali"), ("tas", "torso"), ("tas", "lengan"), ("matras", "torso"), ("botol", "lengan")], muncul=["debu", "asap", "tali", "tk_teman"], abaikan=["debu", "asap", "lampu", "tali", "pohon", "daun", "batu", "tanah"])


def _simpul(warna=MERAH):
    """Pita besar tali sepatu yang ditarik sampai kencang. atur(K, a, b, u): simpul, dua ujung di tangan, 0 longgar sampai 1 kencang."""
    m = bahan("tali-besar", warna, .55, Sheen_Weight=.4, benjol=.35, skala=60); q = [tali([(0, 0, 0)] * 17, .0098, m) for _ in range(4)]; [setattr(o, "name", "tali_simpul") for o in q]; b = bola((0, 0, 0), .0205, m, (1.25, 1, .95), seg=22); b.name = "tali_simpul_tengah"; UJ = [tabung((0, 0, 0), (0, 0, .020), .0098, bahan("ujung-tali", "#F6EFDF", .3), seg=12) for _ in range(2)]; [setattr(o, "name", "tali_ujung") for o in UJ]
    def atur(K, a, c, u, v):
        b.location = K; w = .118 - .048 * u; h = .092 - .040 * u
        for i, s in enumerate((-1, 1)):
            atur_tali(q[i], [K + V((s * (w * math.sin(t * PI) ** .9 + .004), .030 * math.sin(2 * PI * t) * (1 - .4 * u) - .095 * math.sin(t * PI) * (s < 0), h * math.sin(t * PI) * (1.1 - .5 * t) + .003 * math.sin(v * 9 + 6 * t))) for t in np.linspace(0, 1, 17)]); e = V((a, c)[i]); L = [K.lerp(e, t) - V((0, 0, (.055 * (1 - u) + .006) * math.sin(PI * t))) for t in np.linspace(0, 1, 17)]; atur_tali(q[2 + i], L); d = (L[-1] - L[-3]).normalized(); UJ[i].matrix_world = T(e + d * .010) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    return atur


def hook(T0=0.0, T1=6.2):
    """Pembuka: tali sepatu raksasa, rombongan ditelan kabut, wajah kaget."""
    h = hutan(bebas=((-.1, 0, 1.15), (.5, -1.2, .9), (0, 1.8, .5))); cahaya_hutan(); o = pendaki_utama(); TM = [teman(i) for i in range(4)]; J = [Langkah("maju") for _ in TM]; TK = TiraiKabut((9.5, 13, 17.5, 23, 30, 38, -7, -11, -16), .17); GK = GumpalKabut(34, "#D3DEDF"); KR = KabutRendah((1.5, 2.6, 3.9, 5.4, 7.2), 16); SM = _simpul(); PD = PakisDekat(((-.98, -.55, .95), (1.02, -.35, .85), (-1.15, 1.35, 1.1), (1.25, 2.1, 1.0))); berkas_cahaya(((-1.4, 4.2), (1.5, 6.6), (-.7, 10.0)), alfa=.085); DB = Debu(((-2, -1.5, .1), (2, 6, 2.4)), 60)
    lh = lampu((1.6, -2.2, 1.6), (0, -.2, .4), 26, .9, "#FFF0D8"); lw = lampu((.5, 3.2, 1.9), (-.1, 0, 1.15), 0, 1.0, "#EAF3F6"); A = V((-.12, 0, .004)); AR = 16; k = Kamera(30, 2.2); C0, C1, C2 = 1.92, 3.74, 5.20; f1, f2 = GK.f[:, 0], GK.f[:, 1]
    ma = Lintasan((0, (.05, -.66, .045)), (.55, (.05, -.68, .050), (0, 0, 0)), (1.92, (.10, -1.02, .110))); mb = Lintasan((1.92, (-.36, -1.72, .84)), (2.85, (-.58, -1.78, .98), (0, 0, 0)), (3.74, (-.52, -1.64, 1.00))); li_ = Lintasan((0, (.0, 0, .040)), (1.92, (.015, 0, .085))); lb = Lintasan((1.92, (.0, -.14, .66)), (2.85, (-.07, -.14, .80)), (3.74, (-.06, -.12, .84))); ls = Lintasan((0, 34), (1.90, 31), (1.92, 26), (2.85, 30), (3.74, 34)); gl = Lintasan((0, 6), (1.90, 0), (1.92, -4), (2.85, 0), (3.74, 0))
    yt = lambda i, v: 1.05 + 1.02 * i + 1.12 * v
    def letak(i, v): u = halus(3.80 + .60 * (i / GK.n), 4.75 + .55 * (i / GK.n), v); s = 1 if i % 2 else -1; return (s * (5.6 * (1 - u) + 1.05 * abs(f1[i]) * u) + .10 * math.sin(v + i), 3.4 + 5.2 * (.5 + .5 * f2[i]) - 1.1 * halus(4.6, 6.2, v) + (.9 if v >= C2 else 0), .55 + .75 * (.5 + .5 * GK.f[i, 2]))
    def alfa(i, v): return .30 * halus(3.85 + .6 * (i / GK.n), 4.60 + .55 * (i / GK.n), v) * (1 - .55 * halus(5.1, 6.0, v))
    def pada(t):
        v = round(t + T0, 5); TK.perbarui(v, 1 + .5 * halus(3.6, 5.2, v)); PD.perbarui(v); DB.perbarui(v)
        for i, w in enumerate(TM):
            if not w.tampil(v < 5.0): w.atur((40 + i, -40, 0), 0); continue
            y = yt(i, v); p = V((jalur_x(y) + (.47, -.40, .10, -.62)[i], y, .004)); hd = 180 + math.degrees(math.atan2(jalur_x(y + .3) - jalur_x(y), .3)) * -1; J[i].atur(w, p, hd, y, fase=.23 * i, wajah="senyum", kepala=(-4 + 2 * math.sin(v * 3 + i), 6 * math.sin(v * 1.1 + 2 * i), 0))
        if v < C1:
            dk = v < C0; ar = 66 if dk else AR; u = halus(.20, 1.50, v); M = T(A) @ R(ar, "Z"); nl = halus(2.86, 3.42, v); F1 = T(M @ V((.117, -.175, o.TELAPAK))) @ R(ar + 10, "Z"); tg = .5 + .5 * math.sin(v * 17); tr = .010 * tg * (v < 1.6)
            kk, kn = (.012, -.175, 0), (-.030, .135, .0); K = F1 @ V((0, -.128, o.punggung[1](0, -.128) + .046)); ha, hb = K + V((.165 + .075 * u, -.060, .100 + .040 * u + tr)), K + V((-.150 - .070 * u, -.170, .095 + .040 * u + tr)); lp = 0 if dk else halus(1.86, 2.35, v); kr, kn_ = campur_titik(ha, M @ V((.25, -.42, .36)), lp), campur_titik(hb, M @ V((-.26, -.42, .31)), lp)
            o.atur(A, ar, jongkok=.185, miring=33 - 17 * lp, kepala=(12 - 16 * lp - 4 * nl, -64 * nl, 4 * nl), wajah=rupa(v, (0, "datar"), (1.9, "senyum"), (3.35, "bingung")), lirik=(-.5 * nl, -.5 * (1 - lp)), kiri=kr, kanan=kn_, kaki_kiri=kk, kaki_kanan=kn, genggam=.8, siku=(.9, .5, .1), kedip=kedip(v, 2.45)); ka, kb = (ha, hb) if dk else (campur_titik(ha, K + V((.115, -.055, -.040)), lp), campur_titik(hb, K + V((-.115, -.055, -.040)), lp)); SM(K, ka, kb, u, v)
            k.o.data.lens, k.o.data.dof.aperture_fstop = ls(v), 3.4 if dk else 2.6; k.lihat(K + V(ma(v)) if dk else mb(v), K + V(li_(v)) if dk else lb(v), K if dk else o.depan_muka(), gl(v)); lh.data.energy, lw.data.energy = 26, 0
        else:
            SM(V((0, 0, -9)), V((0, 0, -9)), V((.1, 0, -9)), 1, v); M = T(A) @ R(180, "Z"); kg = halus(4.75, 4.95, v); an = halus(3.80, 4.05, v)
            o.atur(A, 180, miring=3 - 6 * kg, kepala=(-2 - 6 * kg, 7 * math.sin(v * 2.4) * (1 - kg), 5 * kg), wajah=rupa(v, (0, "bingung"), (4.72, "kaget"), lama=.08), kiri=M @ campur_titik(V((.30, -.14, .60)), V((.36, -.24, .92)), max(an, kg)), kanan=M @ campur_titik(V((-.30, -.14, .60)), V((-.36, -.22, .90)), kg), genggam=.3, kedip=kedip(v, 4.3))
            if v < C2: u = (v - C1) / (C2 - C1); k.o.data.lens = 27 + 5 * u; k.o.data.dof.aperture_fstop = 3.4; m = V((.46, -2.10, 1.50)).lerp(V((.36, -1.72, 1.46)), u); k.lihat(m, V((.02, 6.5, .92)), V((.1, yt(1, v), .9)) if v < 4.75 else o.MK.translation, 2 - 3 * u)
            else: u = 1 - (1 - (v - C2) / (T1 - C2)) ** 2.2; k.o.data.lens = 31 + 13 * u; k.o.data.dof.aperture_fstop = 2.8; k.lihat(V((.10, 2.05, 1.02)).lerp(V((-.05, 1.62, 1.12)), u), V((-.12, 0, 1.10)).lerp(V((-.12, 0, 1.15)), u), o.depan_muka(), 0 + 5 * u)
            lh.data.energy, lw.data.energy = 6, 34 * (v >= C2) + 5
        GK.perbarui(v, k.o.matrix_world.translation, letak, alfa); KR.perbarui(v, k.o.matrix_world.translation, 1.15 + .65 * halus(.3, 3.7, v) + .9 * halus(3.7, 5.0, v))
    pada.periksa = cek(T0, [C0 - T0, C1 - T0, C2 - T0], [o, *TM], wajah=[(2.9, 3.7, o), (5.3, 6.15, o)], **AMAN); return pada, T1 - T0

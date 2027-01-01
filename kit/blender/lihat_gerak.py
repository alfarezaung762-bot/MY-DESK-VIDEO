"""Lembar contoh 3D Real Setup 1: gaya jalan, isyarat tangan, dan pendaki.

    blender -b --factory-startup -P kit/blender/lihat_gerak.py -- <jenis> diam <keluaran.png> <L> <T> <sampel> <detik,...>
Jenis: jalan_<gaya> (detik 0,5 sampai 7,5 = delapan fase satu putaran), tangan_<isyarat> (detik 0,5 santai sampai 4,5 penuh),
pendaki (0,5 depan, 1,5 belakang, 2,5 samping), hutan (0,5 jalur, 1,5 serendah tanah), tunjuk_benda (0,5 sampai 4,5)."""
import os, sys
A = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); sys.path.insert(0, os.path.join(A, "kit/blender"))
from hutan import *
from pendaki import pendaki_utama, teman, Tongkat
from gaya_jalan import GAYA, Langkah
from tangan import ISYARAT, Isyarat, tunjuk
from dasar import jalankan


def rata():
    langit("#A9CBE8", "#E4EEF7", None, .9); matahari(2.6, "#FFF6E6", (50, 0, 32), 6); bpy.context.scene["terang"] = .10; kotak((0, 0, -.05), (120, 120, .1), bahan("alas-lembar", "#D5E3EE", .9), tumpul=0).name = "lantai"


def _garis():
    """Garis tanah tiap 20 cm supaya terlihat telapak yang diam dan tubuh yang maju."""
    for i in range(-16, 17): kotak((i * .20, 0, .0008), (.012, 1.5, .0016), bahan("garis-lembar", "#9DB6CC" if i % 5 else "#5F86A8", .9), tumpul=0); kotak((0, i * .20, .0007), (6.4, .006 if i % 5 else .012, .0014), bahan("garis-lembar2", "#B4C8DA", .9), tumpul=0)


def buat_jalan(gaya):
    def f(T0=0.0, T1=8.0):
        rata(); _garis(); o = pendaki_utama(); J = Langkah(gaya); k = Kamera(40, 11); lampu((-2.2, -3.4, 2.8), (0, 0, .7), 120, 2, "#FFFFFF"); sm = gaya.startswith("samping"); hd = 0 if sm or gaya == "mundur" else 58
        if gaya == "mundur": hd = -50
        def pada(t):
            i = int(t); s = J.putaran * i / 8; p = J.arah(hd) * (s - J.putaran * .5); J.atur(o, p, hd, s, wajah=dict(mundur="ngeri", lelah="sedih", mengendap="bingung", lari="tawa").get(gaya, "senyum")); k.o.data.lens = 29 if gaya == "lari" else 36; k.lihat(V((0, -3.5, 1.12)), V((0, 0, .72)), V((0, 0, .8)), 0)
        return pada, T1 - T0
    return f


def buat_tangan(nama):
    def f(T0=0.0, T1=5.0):
        rata(); o = pendaki_utama(); S_ = Isyarat(nama); k = Kamera(40, 11); lampu((-2.0, -3.4, 2.6), (0, 0, .9), 120, 2, "#FFFFFF"); hd = dict(tunjuk_depan=-42, tunjuk_bawah=-34, tunjuk_diri=-14).get(nama, 0)
        def pada(t): u = (0, .45, .72, .86, 1.0)[min(4, int(t))]; P = T((0, 0, 0)) @ R(hd, "Z"); o.atur((0, 0, 0), hd, wajah=dict(tunjuk_diri="bingung", tunjuk_dua_arah="bingung", tunjuk_atas="kaget").get(nama, "senyum"), kepala=(-10 if nama == "tunjuk_atas" else 0, 0, 0), **S_.pose(P, u)); k.o.data.lens = 35 if nama == "tunjuk_dua_arah" else 44; k.lihat(V((-.12, -3.3, 1.12)), V((0 if nama == "tunjuk_dua_arah" else -.10, 0, .86)), V((0, 0, .9)), 0)
        return pada, T1 - T0
    return f


def tunjuk_benda(T0=0.0, T1=5.0):
    """Uji tunjuk(): bola merah di lima tempat, telunjuk harus mengarah ke bolanya."""
    rata(); o = pendaki_utama(); b = bola((0, 0, 0), .07, bahan("sasaran", "#E5383B", .4)); k = Kamera(40, 11); lampu((-2.0, -3.4, 2.6), (0, 0, .9), 120, 2, "#FFFFFF"); Q = ((-.85, -.25, 1.55), (-1.0, -.2, .95), (-.85, -.3, .25), (-.35, -1.0, .85), (-.25, -.9, .12))
    def pada(t): q = V(Q[min(4, int(t))]); hd = -30; P = T((0, 0, 0)) @ R(hd, "Z"); b.location = q; o.atur((0, 0, 0), hd, wajah="senyum", kepala=(10 if q.z < .5 else -8 if q.z > 1.3 else 0, -18, 0), lirik=(.3, 0), **tunjuk(P, "kanan", q)); k.o.data.lens = 36; k.lihat(V((-.25, -3.3, 1.12)), V((-.25, 0, .82)), V((0, 0, .9)), 0)
    return pada, T1 - T0


def pendaki(T0=0.0, T1=3.0):
    rata(); W = [pendaki_utama()] + [teman(i) for i in range(4)]; TG = Tongkat(); k = Kamera(40, 11); lampu((-2.6, -5, 3.4), (0, 0, .8), 260, 2.6, "#FFF6EA")
    def pada(t):
        a = (18, 180, 90)[min(2, int(t))]
        for i, w in enumerate(W): p = V(((i - 2) * .92, 0, 0)); M = T(p) @ R(a, "Z"); tk = i == 3; kn = M @ V((-.36, -.26, .78)) if tk else M @ V((-.30, -.14, .60)); w.atur(p, a, wajah=("senyum", "tawa", "senyum", "datar", "tawa")[i], kiri=M @ V((.30, -.14, .60)), kanan=kn, genggam=.8 if tk else .3); tk and TG.atur(kn, M @ V((-.44, -.36, 0)))
        k.o.data.lens = 38; k.lihat(V((0, -5.0, 1.15)), V((0, 0, .72)), V((0, 0, .8)), 0)
    return pada, T1 - T0


def hutan_(T0=0.0, T1=2.0):
    hutan(); cahaya_hutan(); TK = TiraiKabut((9.5, 13, 17.5, 23, 30, 38), .17); berkas_cahaya(((-1.4, 4.2), (1.5, 6.6), (-.7, 10.0)), alfa=.085); k = Kamera(26, 8); PD = PakisDekat(((-.9, -1.2, 1.0), (1.0, -.7, .9)))
    def pada(t):
        TK.perbarui(t); PD.perbarui(t)
        if t < 1: k.o.data.lens = 25; k.lihat(V((.15, -3.2, 1.35)), V((.1, 8, 1.55)), V((0, 3, 1)), 0)
        else: k.o.data.lens = 24; k.lihat(V((.55, -1.9, .30)), V((-.1, 6, 1.15)), V((0, 2.5, .5)), 0)
    return pada, T1 - T0


A_ = {f"jalan_{g}": buat_jalan(g) for g in GAYA}; A_.update({f"tangan_{n}": buat_tangan(n) for n in ISYARAT}); A_.update(pendaki=pendaki, hutan=hutan_, tunjuk_benda=tunjuk_benda)
if __name__ == "__main__": jalankan(A_)

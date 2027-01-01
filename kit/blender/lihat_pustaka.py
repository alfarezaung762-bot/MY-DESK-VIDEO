"""Membuat gambar pustaka aset 3D Real Setup 1. Ulangi setiap kali ada tokoh, rumah, atau benda baru.

    tools/blender/blender.exe -b --factory-startup -P kit/blender/lihat_pustaka.py -- <jenis> diam <keluaran.png> <lebar> <tinggi> <sampel> <detik,...>
Jenis: khas (busana khas; detik 0 depan, 1 lari, 2 belakang, 3 samping), rumah (detik 0 dan 1), rumah_salju, kamar (0 ranjang, 1 jendela, 2 dinding belakang), jalan (0 siang, sudut mata orang), benda (0,5 dan 1,5), banner, kota, kota_salju,
cahaya_<suasana> (misalnya cahaya_senja, cahaya_malam_kampung; daftarnya SUASANA di cahaya.py).
"""
import os
import sys
A = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); sys.path.insert(0, os.path.join(A, "kit/blender"))
from jalan import *
from busana import KHAS, khas, hero_batik
from kampung import JENIS, banner, gapura, rumah_warga
from kendaraan import Motor, mobil
from malam import panggangan
from tempat import Sepeda
from cahaya import SUASANA, nyala, siang, suasana
from dasar import jalankan
HT = lambda: bahan("label-pustaka", "#16202C", .7)


def label(isi, p, u=.10): return tulisan(isi, p, u, HT(), (90, 0, 0), .002, None, HURUF)


def rata(warna="#C9DDEE", tanah="#D5E3EE"):
    """Latar polos terang tanpa salju."""
    pagi("#A9CBE8", "#E4EEF7", .85, 2.4, "#FFF6E6"); kotak((0, 0, -.05), (200, 200, .1), bahan("alas-pustaka" + tanah, tanah, .9), tumpul=0).name = "lantai"


def f_khas(T0=0.0, T1=4.0):
    rata(); N = ("hero", *KHAS); W = [hero_batik()] + [khas(n) for n in KHAS]; k = Kamera(40, 11); lampu((-2.5, -5, 3.4), (0, 0, .8), 260, 2.6, "#FFF6EA")
    for i, n in enumerate(N): label("hero_batik()" if n == "hero" else f'khas("{n}")', ((i - 2.5) * .84, -.58, .06), .072)
    def pada(t):
        for i, w in enumerate(W):
            p, a = V(((i - 2.5) * .84, 0, 0)), (0, -35, 180, 90)[min(3, int(t))]; M = T(p) @ R(a, "Z") @ Matrix.Scale(w.skala, 4); e = ("senyum", "senyum", "tawa", "senyum", "senyum", "tawa")[i]
            if int(t) == 1: lari(w, p, a, t * 1.7 + i * .13, 3.0, .1, wajah="tawa", kiri=M @ V((.40, -.12, 1.09)), kanan=M @ V((-.40, -.12, 1.09)))
            else: w.atur(p, a, wajah=e, kiri=M @ V((.30, -.14, .60)), kanan=M @ V((-.30, -.14, .60)), genggam=.3)
        k.o.data.lens = 38; k.lihat(V((0, -5.4, 1.15)), V((0, 0, .74)), V((0, 0, .8)), 0)
    return pada, T1 - T0


def f_rumah(T0=0.0, T1=2.0, salju_=False):
    rata(tanah="#EAF1F8" if salju_ else "#B9D08E"); k = Kamera(40, 9); lampu((-6, -14, 9), (0, 0, 1.5), 900, 5, "#FFF6E6"); lampu((-6, 46, 9), (0, 60, 1.5), 900, 5, "#FFF6E6")
    for i, j in enumerate(JENIS): x, y = (i % 3 - 1) * 6.3, (i // 3) * 60; rumah_warga(j, (x, y, 0), 4.6, 0, i, i); label(f'rumah_warga("{j}")', (x, y - 2.6, .30), .34)
    if salju_: bertutup(tebal=.17); salju_ragam(selimut, bahan_salju()); selimuti(1, ("alas-pustaka", "label"))
    def pada(t): r = 60 * (t >= 1); k.o.data.lens = 35; k.lihat(V((0, r - 17.5, 4.2)), V((0, r, 2.0)), V((0, r, 2)), 0)
    return pada, T1 - T0


def f_rumah_salju(T0=0.0, T1=2.0): return f_rumah(T0, T1, True)


def f_kamar(T0=0.0, T1=3.0):
    h = rumahku(luar=False, salju_=False); pagi("#A9CBE8", "#E4EEF7", .9, 2.6, "#FFF1DC"); h.jari(0); k = Kamera(22, 9); lampu((.5, -1.0, 2.5), (-.5, .8, .8), 42, 1.4, "#FFE9CC"); lampu((JX, 2.6, 1.7), (JX, 0, .8), 40, 1.2, "#DCEBFF"); lampu((.8, 1.2, 2.4), (.3, -1.9, 1.4), 26, 1.2, "#FFE9CC")
    def pada(t): i = min(2, int(t)); k.o.data.lens = (17, 20, 17)[i]; m, l = ((V((1.15, -1.45, 1.55)), V((-1.0, 1.2, .95))), (V((.45, -1.45, 1.45)), V((.35, 1.9, 1.40))), (V((-1.0, 1.35, 1.65)), V((.9, -1.9, 1.20))))[i]; k.lihat(m, l, l, 0)
    return pada, T1 - T0


def f_jalan(T0=0.0, T1=1.0):
    jalan(tebal=0); cuaca(next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN"), 0); k = Kamera(24, 9); m = lampu((-1.5, -5, 4), (0, 8, 1.5), 400, 4, "#FFF6E6")
    def pada(t): k.lihat(V((.2, -5.4, 1.75)), V((.1, 14, 1.75)), V((0, 8, 1.5)), 0)
    return pada, T1 - T0


def f_banner(T0=0.0, T1=1.0):
    rata(); banner(T((-.85, 0, 1.12)), .9); banner(T((.55, 0, 1.12)), .62, bingkai=True); gapura((0, 4.2, 0), lebar=5.6); label("banner(M, .9)", (-.85, -.3, .06), .09); label("banner(M, .62, bingkai=True)", (.55, -.3, .06), .09); label("gapura(p)", (0, 3.6, .10), .16); k = Kamera(34, 11); lampu((-1.5, -4, 3), (0, 0, 1), 160, 2, "#FFF6E6")
    def pada(t): k.lihat(V((0, -5.4, 1.75)), V((0, 1, 1.36)), V((0, 0, 1.1)), 0)
    return pada, T1 - T0


def f_benda(T0=0.0, T1=2.0):
    """Baris 1: kendaraan dan pedagang. Baris 2 (detik 1): benda kecil dan halaman."""
    rata(); k = Kamera(40, 11); lampu((-4, -9, 6), (0, 0, 1), 700, 4, "#FFF6E6"); lampu((-3, 34, 5), (0, 40, 1), 420, 3, "#FFF6E6"); nm = []
    s = Sepeda(); s.parkir((-4.6, 0, 0), 60); nm.append(("Sepeda()", -4.6, 0)); mt = muat("grab3d:scooter", tinggi=1.05, putar=60); mt.location = (-2.9, 0, 0); nm.append(('muat("grab3d:scooter")', -2.9, 0)); g, _ = mobil(.5, salju_=False); g.matrix_world = T((-.3, .4, 0)) @ R(62, "Z") @ Matrix.Scale(1, 4); nm.append(("mobil(rona)", -.3, 0)); c = muat("grab3d:street-snack-cart", tinggi=2.0); c.location = (2.7, 0, 0); nm.append(('muat("grab3d:street-snack-cart")', 2.7, 0)); q = pohon_mangga((5.2, .6, 0), 3.0, salju_=False); nm.append(("pohon_mangga(p)", 5.2, 0))
    y = 40; b = baskom(); b.matrix_world = T((-2.4, y, 0)); nm.append(("baskom()", -2.4, y)); cp = boneka(V((-1.15, y, 0)), 12); cp(1.315); nm.append(("boneka(p)", -1.15, y)); panggangan((.15, y, 0)); nm.append(("panggangan(p)", .15, y)); payung(T((1.35, y, 1.15))); nm.append(("payung(M)", 1.35, y)); r = muat("grab3d:ramen-bowl", lebar=.55); r.location = (2.45, y, 0); nm.append(('muat("grab3d:ramen-bowl")', 2.45, y))
    for n, x, yy in nm: label(n, (x, yy - (1.5 if yy == 0 else .75), .06), .15 if yy == 0 else .075)
    def pada(t): a = t < 1; k.o.data.lens = 36 if a else 36; k.lihat(V((.2, -12.5, 2.6)) if a else V((0, y - 5.6, 1.25)), V((.2, 0, 1.15)) if a else V((0, y, .72)), V((0, 0 if a else y, 1)), 0)
    return pada, T1 - T0


def f_kota(T0=0.0, T1=1.0, salju_=False):
    """Satu kota dari udara, dari kota_udara.py."""
    from kota_udara import gabung, kota_udara, langit_terang, pudar_jauh
    pagi() if salju_ else siang(); kota_udara("BEKASI", salju=salju_, pohon=gabung(pohon_mangga((0, 0, 0), 5.0, 0, 8, 8, salju_)))
    if salju_: langit_terang(1.42, "#F7EADB", "#7FA9D8"); pudar_jauh(70, 560, .76, "#F7EADB", 1.0)
    else: pudar_jauh(90, 620, .62, "#DCEBF8", 1.0)
    k = Kamera(30, 11)
    def pada(t): k.lihat(V((0, 16, 29)), V((0, 100, 7)), V((0, 90, 4)), 0)
    return pada, T1 - T0


def f_kota_salju(T0=0.0, T1=1.0): return f_kota(T0, T1, True)


ISI = {"siang cerah": 6, "mendung bersalju": 1.6, "hutan berkabut": 3, "senja": 7, "malam hutan": 10, "malam kampung": 2.4, "dalam rumah": 6, "diagram": 1.6}


def f_cahaya(nama="siang cerah", T0=0.0, T1=1.0):
    """Satu suasana dari cahaya.py dengan cahaya isi yang biasa dipakai, supaya bisa dibandingkan. Dalam rumah dipotret di dapur, yang lain di halaman."""
    dlm = nama == "dalam rumah"; latar = None
    if dlm: from kota_siang import ruang; latar = ruang()                                                     # ruang() sudah memanggil dalam_rumah()
    else: suasana(nama)
    o, w = hero_batik(), khas("kebaya"); q, x, y = (.60, -.36, -1.2) if dlm else (1.0, 0, -1.2)
    tulisan(nama, (x, y, .115 * q), .14 * q, nyala("label-cahaya", "#FFFFFF", 1.1), (90, 0, 0), .002, None, HURUF); kotak((x, y + .02, .115 * q), (1.5 * q, .012, .21 * q), bahan("papan-label", "#141B26", .7), tumpul=.02 * q)
    if not dlm and nama != "diagram": kotak((0, 20, -.05), (160, 160, .1), bahan("alas-cahaya", "#8C9A72", .95), tumpul=0).name = "lantai"; rumah_warga("joglo", (-2.3, 6.4, 0), 4.6, 10, 0, 1); rumah_warga("kampung", (3.2, 7.6, 0), 4.4, -12, 1, 2)
    if nama == "malam kampung": lampu((-1.5, -2.6, 2.3), (0, 0, .9), 75, .7, "#FFC27A"); lampu((1.7, 2.2, 2.4), (0, 0, 1), 60, .8, "#5B8CFF")      # malam selalu ditambah hangat dari depan dan biru dari belakang
    M = (-.05, -4.3, 1.15) if dlm else (.1, -4.9, 1.15); kam, _, k = syuting(T0, T1, [(T0, (35, 35), 7, M, M, (.02, 0, .78), (.02, 0, .78), lambda v: V((0, 0, .9)), (0, 0))], isi=ISI[nama])
    def pada(t):
        kam(t + T0); o.atur((-.50, -.30, 0) if dlm else (-.42, 0, 0), 10, wajah="senyum"); w.atur((.24, .25, 0) if dlm else (.46, .35, 0), -10, wajah="tawa")
        if latar: latar(t + 1.0)
    return pada, T1 - T0


ADEGAN = {k[2:]: v for k, v in list(globals().items()) if k.startswith("f_") and k != "f_cahaya"}
ADEGAN.update({"cahaya_" + n.replace(" ", "_"): (lambda n=n: f_cahaya(n)) for n in SUASANA})
jalankan(ADEGAN)

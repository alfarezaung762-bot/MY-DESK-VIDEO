"""Penghuni latar: hal-hal kecil yang membuat tempat terasa ditinggali, bukan panggung kosong.

Semua digerakkan oleh waktu dunia `w`, bukan waktu video `t`. Kalau w berhenti, seluruh latar ikut membeku;
kalau w melambat, latar ikut gerak lambat. Butuh dasar.py proyek di sys.path (kelas Tokoh ada di makhluk.py).

    from latar_hidup import Burung, Debu, Asap, Tirai, Pejalan, Daun, waktu_dunia
    hidup = [Burung(...), Debu(...), Asap(...)]
    def pada(t):
        for h in hidup: h.perbarui(t)

Takaran: tiap adegan luar minimal 3 jenis di 3 kedalaman berbeda, dan satu di antaranya melintasi layar.
"""
import math
import random

import bpy
from dasar import PI, R, T, V, atur_alfa, atur_tali, bahan, bahan_nyala, bola, bmesh, dari_bm, geser_titik, halus, np, taut, tali
from mathutils import Matrix


def waktu_dunia(t, kunci_laju):
    """Waktu dunia dari daftar (detik, laju): 1 normal, 0.15 gerak lambat, 0 berhenti. Laju berubah mulus."""
    w = kunci_laju[0][0] if t > kunci_laju[0][0] else t
    for (a, la), (b, lb) in zip(kunci_laju, kunci_laju[1:]):
        if t <= a:
            return w
        u = min(1.0, (t - a) / (b - a))
        w += (b - a) * (la * u + (lb - la) * (u ** 3 - u ** 4 / 2))  # integral dari peralihan halus
    a, la = kunci_laju[-1]
    return w + max(0.0, t - a) * la


def kembar(mesh, nama="kembar"):
    """Salinan ringan: memakai mesh yang sama, jadi ratusan pun tidak memberatkan RAM."""
    return taut(bpy.data.objects.new(nama, mesh))


def _bidang(titik, muka, m, nama):
    me = bpy.data.meshes.new(nama)
    me.from_pydata(titik, [], muka)
    me.materials.append(m)
    return me


class Burung:
    """Kawanan burung yang melintas sambil mengepak. arah = kecepatan (m/detik)."""

    def __init__(s, pusat, arah, n=7, sebar=(1.6, 1.2, 0.7), ukuran=0.22, warna="#4A4F58", benih=3):
        g = random.Random(benih)
        s.arah, s.pusat, s.u = V(arah), V(pusat), ukuran
        m = bahan("burung" + warna, warna, 0.7)
        s.ekor = []
        for _ in range(n):
            b = bola((0, 0, 0), 0.13, m, (0.42, 1.25, 0.42), None, 12)
            sy = [kembar(_bidang([(0, -0.10, 0), (0, 0.12, 0), (0.34, 0.05, 0), (0.62, 0.16, 0), (0.36, -0.08, 0)], [(0, 1, 2, 4), (4, 2, 3)], m, "sayap"), "sayap") for _ in (0, 1)]
            s.ekor.append((b, sy, V([g.uniform(-a, a) for a in sebar]), g.uniform(0, 6), g.uniform(2.6, 3.6)))

    def perbarui(s, w):
        H = (-s.arah).to_track_quat("Y", "Z").to_matrix().to_4x4()
        for b, sy, o, f, k in s.ekor:
            p = s.pusat + s.arah * w + o + V((0, 0, 0.05 * math.sin(w * k + f)))
            M = T(p) @ H @ Matrix.Scale(s.u / 0.22, 4)
            b.matrix_world = M @ Matrix.Diagonal((0.42, 1.25, 0.42, 1))
            a = 38 * math.sin(w * k * 2 * PI / 1.6 + f) + 8
            sy[0].matrix_world = M @ R(-a, "Y")
            sy[1].matrix_world = M @ Matrix.Diagonal((-1, 1, 1, 1)) @ R(-a, "Y")


class Debu:
    """Butir debu di dalam sinar matahari. Memberi rasa udara, terutama di dalam ruangan."""

    def __init__(s, kotak, n=60, r=0.0035, warna="#FFF3D6", kuat=1.6, benih=5):
        g = np.random.default_rng(benih)
        a, b = np.array(kotak[0], float), np.array(kotak[1], float)
        s.a, s.l, s.p, s.f = a, b - a, g.uniform(0, 1, (n, 3)), g.uniform(0, 6, (n, 3))
        me = bola((0, 0, -50), r, bahan_nyala("debu", warna, kuat), seg=8).data
        s.o = [kembar(me, "debu") for _ in range(n)]
        s.k = g.uniform(0.5, 1.6, n)

    def perbarui(s, w):
        p = s.p + np.stack([0.012 * w + 0.02 * np.sin(w * 0.5 + s.f[:, 0]), 0.02 * np.sin(w * 0.4 + s.f[:, 1]), -0.008 * w + 0.02 * np.sin(w * 0.6 + s.f[:, 2])], -1)
        p = s.a + (p % 1.0) * s.l
        for o, q, k in zip(s.o, p, s.k):
            o.matrix_world = T(q) @ Matrix.Scale(k, 4)


class Asap:
    """Uap kopi, asap warung, atau cerobong: pita lembut yang naik dan meliuk."""

    def __init__(s, pusat, tinggi=0.35, lebar=0.03, n=3, alfa=0.16, warna="#FFFFFF", laju=0.8, induk=None):
        s.p, s.h, s.l, s.v, s.alfa = V(pusat), tinggi, lebar, laju, alfa
        s.m = [bahan_nyala("asap", warna, 0.9, alfa) for _ in range(n)]
        s.o = [tali([(0, 0, i * 0.01) for i in range(16)], lebar, m) for m in s.m]
        for o in s.o:
            o.visible_shadow = False
            for i, q in enumerate(o.data.splines[0].points):
                q.radius = 0.25 + 1.1 * math.sin(PI * min(1, (i + 1) / 16)) ** 0.8

    def perbarui(s, w, pusat=None, kuat=1.0):
        p = V(pusat) if pusat is not None else s.p
        for k, o in enumerate(s.o):
            f = k * 2.1
            atur_tali(o, [p + V((s.l * (0.4 + 2.2 * u) * math.sin(5 * u - w * 2.2 * s.v + f), s.l * 1.2 * u * math.cos(4 * u - w * 1.7 * s.v + f), s.h * u * (0.8 + 0.2 * math.sin(f + w * 0.6)))) for u in (i / 15 for i in range(16))])
            atur_alfa(s.m[k], s.alfa * kuat * (0.75 + 0.25 * math.sin(w * 1.3 + f)))


class Tirai:
    """Tirai atau jemuran yang tertiup angin. p = pojok kiri atas, menggantung ke bawah."""

    def __init__(s, p, lebar, tinggi, m, sumbu=(1, 0, 0), kuat=0.05, lipat=5, fase=0.0):
        s.nx, s.nz, s.k, s.lp, s.f = 26, 12, kuat, lipat, fase
        u, v = np.meshgrid(np.linspace(0, 1, s.nx), np.linspace(0, 1, s.nz))
        s.u, s.v, s.p, s.L, s.H = u.ravel(), v.ravel(), np.array(p, float), lebar, tinggi
        s.x = np.array(V(sumbu).normalized())
        s.n = np.cross(s.x, (0, 0, 1.0))
        muka = [(j * s.nx + i, j * s.nx + i + 1, (j + 1) * s.nx + i + 1, (j + 1) * s.nx + i) for j in range(s.nz - 1) for i in range(s.nx - 1)]
        me = _bidang(np.zeros((s.nx * s.nz, 3)).tolist(), muka, m, "tirai")
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        s.o = kembar(me, "tirai")
        s.perbarui(0)

    def perbarui(s, w):
        d = 0.022 * np.sin(s.u * s.lp * 2 * PI) + s.k * s.v ** 1.5 * (0.6 + 0.4 * np.sin(w * 0.9 + s.f)) * (1 + np.sin(w * 1.8 + s.f + s.u * 3))
        P = s.p + np.outer(s.u * s.L, s.x) + np.outer(d, s.n) + np.outer(-s.v * s.H, (0, 0, 1.0))
        geser_titik(s.o, P)


class Daun:
    """Daun atau kertas yang melayang jatuh melintasi tempat."""

    def __init__(s, kotak, n=24, ukuran=0.05, warna=("#D9A13B", "#8DB04A", "#C46A35"), angin=(0.35, 0.05), benih=9):
        g = np.random.default_rng(benih)
        s.a = np.array(kotak[0], float)
        s.l, s.p, s.f, s.angin = np.array(kotak[1], float) - s.a, g.uniform(0, 1, (n, 3)), g.uniform(0, 6, (n, 3)), angin
        me = [_bidang([(-0.5, 0, 0), (0, 0.32, 0.06), (0.6, 0, 0), (0, -0.32, 0.06)], [(0, 1, 2), (0, 2, 3)], bahan("daun-lepas" + x, x, 0.6), "daun") for x in warna]
        s.o = [kembar(me[i % len(me)], "daun") for i in range(n)]
        s.u = ukuran * g.uniform(0.7, 1.3, n)

    def perbarui(s, w):
        q = s.p + np.stack([s.angin[0] * w / s.l[0] + 0.03 * np.sin(w * 1.7 + s.f[:, 0]), np.full(len(s.p), s.angin[1] * w / s.l[1]), -0.28 * w / s.l[2] + 0 * s.f[:, 0]], -1)
        for o, p, f, u in zip(s.o, s.a + (q % 1.0) * s.l, s.f, s.u):
            o.matrix_world = T(p) @ R(math.degrees(f[0] + 1.6 * w), "Z") @ R(50 * math.sin(2.3 * w + f[1]), "X") @ R(40 * math.sin(1.9 * w + f[2]), "Y") @ Matrix.Scale(u, 4)


def langkah(w, laju=1.0, fase=0.0, panjang=0.2):
    """Kaki dan tangan bergantian. Kembalikan (kaki_kiri, kaki_kanan, naik, ayun) untuk Tokoh.atur."""
    a = 2 * PI * (w * laju + fase)

    def kaki(f):  # saat menapak telapak mundur lurus terhadap badan, jadi diam terhadap lantai (jarak per putaran = 4 x panjang)
        f = (f + PI / 2) % (2 * PI) - PI / 2
        return (0, -panjang * math.sin(f), 0.11 * math.sqrt(max(0.0, math.cos(f)))) if f <= PI / 2 else (0, panjang * (2 * (f - PI / 2) / PI - 1), 0.0)
    return kaki(a), kaki(a + PI), 0.018 * abs(math.cos(a)), math.sin(a)


def turun_pinggul(kaki_kiri, kaki_kanan):
    """Berapa pinggul harus turun supaya kedua telapak TokohBulat terjangkau pada langkah lebar (isi ke jongkok)."""
    n = 0.0
    for k in (kaki_kiri, kaki_kanan):
        n = max(n, 0.442 - k[2] - math.sqrt(max(0.0, 0.442 ** 2 - k[1] ** 2 - k[0] ** 2)))
    return n


class Pejalan:
    """Warga yang berjalan di latar. Kecepatan tubuh dicocokkan dengan langkah supaya telapak tidak meluncur."""

    def __init__(s, tokoh, mulai, arah, laju=1.0, fase=0.0, **pose):
        s.o, s.p, s.a, s.v, s.f, s.pose = tokoh, V(mulai), arah, laju, fase, pose

    def perbarui(s, w):
        kk, kn, naik, ay = langkah(w, s.v, s.f)
        r = math.radians(s.a)
        p = s.p + V((math.sin(r), -math.cos(r), 0)) * (0.8 * s.v * w)
        M = T(p) @ R(s.a, "Z")
        pose = dict(kaki_kiri=kk, kaki_kanan=kn, miring=4, kiri=M @ V((0.27, 0.16 * ay, 0.80)), kanan=M @ V((-0.27, -0.16 * ay, 0.80)), mulut="senyum")
        pose.update(s.pose)
        s.o.atur(p + V((0, 0, naik * 0.5)), arah=s.a, **pose)

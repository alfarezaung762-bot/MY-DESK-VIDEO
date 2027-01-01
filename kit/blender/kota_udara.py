"""Kota Indonesia dilihat dari udara untuk 3D Real Setup 1: perumahan padat, ruko, alun-alun berhuruf raksasa, masjid agung, kereta layang, dan gedung.

    from kota_udara import kota_udara, pudar_jauh, SaljuSekitar
    K = kota_udara("BEKASI", salju=True)      # bangun sesudah selimuti(), bahannya sudah bersalju sendiri
    pudar_jauh(70, 520, .80, "#D5DFEA", .74)  # paling akhir: makin jauh makin menyatu dengan langit
    K.perbarui(v)                             # kereta berjalan, bendera berkibar, warga melompat kecil
Kamera datang dari -Y dan melihat ke +Y. Kotanya mulai di y = 30; hurufnya di (0, 104), paling bagus dilihat dari (0, 32, 22).
Ribuan rumah digabung menjadi beberapa jala besar, jadi prosesor hampir tidak bekerja tiap frame. salju=False untuk kota yang cerah.
Dibuat 1 Januari 2027 untuk indonesia-hujan-salju, setelah pemilik menilai pembukaan jendelanya "yang ditunjukkan hanya halamannya".
"""
import math
import random

import bmesh
import bpy
import numpy as np
from dasar import PI, V, bahan, bola, hx, kosong, kotak, tabung, taut, tulisan
from cahaya import langit_terang, pudar_jauh
from pemeran import HURUF

W = lambda s: np.array(hx(s))
PUTIH, DINDING = W("#EAF1FA"), [W(x) for x in ("#F3D9A6", "#C9D6E6", "#E8C3B0", "#BFD8C2", "#D8C6E0", "#F2B8A0", "#A9D3D8", "#F6E08E", "#F4EDE0", "#E9A98A")]
GENTENG, PAPAN = [W(x) for x in ("#B5532F", "#8E4A2E", "#C76A3C", "#3F7A5A", "#3E6F9A", "#7E4430")], [W(x) for x in ("#E5382C", "#F2C14E", "#2F7FD1", "#43A85B", "#D9417A", "#F28A3C", "#8C5BC2")]
KISI = np.array([0, .03, .08, .16, .24, .32, .41, .5, .59, .68, .76, .84, .92, .97, 1.0])  # rapat supaya jurai atap limas tidak menembus salju
KISI_TIPIS = np.array([0, .04, .13, .32, .5, .68, .87, .96, 1.0]); KISI_JAUH = np.array([0, .10, .5, .90, 1.0])


class Jala:
    """Penampung segi empat berwarna. letak(...) memilih kerangka lokal; semua bentuk sesudahnya ikut kerangka itu."""

    def __init__(s): s.v, s.c, s.f, s.m, s.n = [], [], [], [], 0; s.letak(0, 0)

    def letak(s, x, y, z=0.0, putar=0.0): a = math.radians(putar); s.k = np.array([[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]]); s.p = np.array([x, y, z], float)

    def tambah(s, P, F, warna, b=0):
        P = np.asarray(P, float).reshape(-1, 3) @ s.k + s.p; C = np.asarray(warna, float); s.v.append(P); s.c.append(np.broadcast_to(C if C.ndim > 1 else C[None], (len(P), 3))); F = np.asarray(F, int); s.f.append(F + s.n); s.m.append(np.full(len(F), b)); s.n += len(P)

    def balok(s, p, u, warna, b=0, atas=None):
        """Kotak berpusat di p. atas: warna permukaan atasnya (misalnya salju)."""
        x, y, z = p; a, d, h = u[0] / 2, u[1] / 2, u[2] / 2; Q = [(x - a, y - d, z - h), (x + a, y - d, z - h), (x + a, y + d, z - h), (x - a, y + d, z - h), (x - a, y - d, z + h), (x + a, y - d, z + h), (x + a, y + d, z + h), (x - a, y + d, z + h)]; F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        s.tambah(Q, F + ([] if atas is not None else [(4, 5, 6, 7)]), warna, b)
        if atas is not None: s.tambah(Q[4:], [(0, 1, 2, 3)], atas, b)

    def papan(s, p, w, h, warna, b=0, sisi=0):
        """Bidang tegak berpusat di p. sisi: 0 depan (-Y), 1 kanan (+X), 2 belakang, 3 kiri."""
        c, d = ((1, 0), (0, 1), (-1, 0), (0, -1))[sisi]; x, y, z = p; s.tambah([(x - c * w / 2, y - d * w / 2, z - h / 2), (x + c * w / 2, y + d * w / 2, z - h / 2), (x + c * w / 2, y + d * w / 2, z + h / 2), (x - c * w / 2, y - d * w / 2, z + h / 2)], [(0, 1, 2, 3)], warna, b)

    def kisi(s, P, warna, b=0, melingkar=False):
        a, n = P.shape[:2]; i, j = np.meshgrid(np.arange(a - 1), np.arange(n if melingkar else n - 1), indexing="ij"); k = (j + 1) % n; F = np.stack([i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j], -1).reshape(-1, 4); w = np.asarray(warna, float); s.tambah(P.reshape(-1, 3), F, w.reshape(-1, 3) if w.ndim > 1 else w, b)

    def pipa(s, titik, r, warna, b=0, n=7):
        titik = np.asarray(titik, float); r = np.broadcast_to(np.asarray(r, float), (len(titik),)); g = np.gradient(titik, axis=0); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9; u = np.cross(g, (0.0, 0, 1) if abs(g[0][2]) < .9 else (1.0, 0, 0)); u /= np.linalg.norm(u, axis=1, keepdims=True) + 1e-9; w = np.cross(g, u); a = np.linspace(0, 2 * PI, n, endpoint=False)
        s.kisi(titik[:, None] + r[:, None, None] * (u[:, None] * np.cos(a)[None, :, None] + w[:, None] * np.sin(a)[None, :, None]), warna, b, True)

    def selimut(s, ex, ey, f, tebal, fase=0.0, b=0, pusat=(0, 0), jauh=False, warna=None, rapat=False):
        """Salju montok di atas permukaan setinggi f(x, y); tepinya membulat dan sedikit menggantung. ex, ey: setengah lebar dan dalam."""
        q = (KISI_JAUH if jauh else KISI if rapat else KISI_TIPIS) * 2 - 1; X, Y = np.meshgrid(q * ex, q * ey, indexing="ij"); t = np.minimum(ex - np.abs(X), ey - np.abs(Y)); u = np.sqrt(np.clip(1 - (1 - np.clip(t / (tebal * 1.5), 0, 1)) ** 2, 0, 1)); Z = f(X, Y) + tebal * u * (1 + .20 * np.sin(X * 1.25 + fase) * np.cos(Y * 1.1 + 2 * fase)) - .06 * (1 - u)
        s.kisi(np.stack([pusat[0] + X * (1 + .07 / ex), pusat[1] + Y * (1 + .07 / ey), Z], -1), PUTIH if warna is None else warna, b)

    def jadi(s, nama, bahan_, mulus=False):
        if not s.v: return None                                                                                # kosong, misalnya lapisan salju di kota tanpa salju
        P, C = np.concatenate(s.v), np.concatenate(s.c); me = bpy.data.meshes.new(nama); lt = np.concatenate([np.full(len(f), f.shape[1]) for f in s.f]); li = np.concatenate([f.ravel() for f in s.f]); me.vertices.add(len(P)); me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.loops.add(len(li)); me.loops.foreach_set("vertex_index", li.astype(np.int32)); me.polygons.add(len(lt)); me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(lt)[:-1]]).astype(np.int32))
        [me.materials.append(m) for m in bahan_]; me.polygons.foreach_set("material_index", np.concatenate(s.m).astype(np.int32)); me.polygons.foreach_set("use_smooth", np.full(len(lt), mulus)); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.concatenate([C, np.ones((len(C), 1))], 1).astype(np.float32).ravel()); me.update(); me.validate(); o = taut(bpy.data.objects.new(nama, me)); return o


# ------------------------------------------------------------ bahan
def _bahan():
    """0 warna per titik, 1 kaca gelap, 2 jendela menyala, 3 lampu merah, 4 lampu putih."""
    return [bahan("kota-warna", "#FFFFFF", .85, titik=True), bahan("kota-kaca", "#33475B", .22, Coat_Weight=.4), bahan("kota-nyala", "#FFC777", .5, Emission_Color="#FFC06A", Emission_Strength=1.9), bahan("kota-merah", "#FF3B2A", .5, Emission_Color="#FF2A1E", Emission_Strength=4.0), bahan("kota-putih", "#FFF3D6", .5, Emission_Color="#FFF1C9", Emission_Strength=4.0)]


def _bahan_salju(): return [bahan("kota-salju", "#FFFFFF", .68, titik=True, Emission_Color="#BFD6F2", Emission_Strength=.05)]


# ------------------------------------------------------------ bangunan
def _atap(jenis, ex, ey, h, naik):
    """Tinggi atap di (x, y): pelana, limas, atau dak."""
    if jenis == "dak": return lambda X, Y: np.full_like(np.asarray(X, float), h)
    if jenis == "limas": return lambda X, Y: h + naik * np.minimum(ey - np.abs(Y), ex - np.abs(X)) / ey
    return lambda X, Y: h + naik * (ey - np.abs(Y)) / ey


def rumah(J, S, x, y, putar, w, d, lantai, jenis, dinding, genteng, rn, rinci=True, salju=True, jauh=False):
    """Satu rumah di jala J, saljunya di jala S. Mukanya ke -Y sebelum diputar."""
    h = 2.9 * lantai + rn.uniform(-.1, .25); J.letak(x, y, 0, putar); S.letak(x, y, 0, putar); J.balok((0, 0, h / 2), (w, d, h), dinding); lis = np.minimum(dinding * 1.25 + .05, 1)
    lebih = .12 if jenis == "dak" else .42; ex, ey, naik = w / 2 + lebih, d / 2 + lebih, 0 if jenis == "dak" else (d / 2 + lebih) * rn.uniform(.50, .62); z0 = h if jenis == "dak" else h - lebih * naik / ey; f = _atap(jenis, ex, ey, z0, naik)
    if jenis == "dak": J.balok((0, 0, h + .02), (2 * ex, 2 * ey, .24), lis, atas=PUTIH if salju else W("#CFCBC2")); f = _atap("dak", ex, ey, h + .14, 0)
    else:
        rx = ex - ey if jenis == "limas" else ex; zr = z0 + naik; A = [(-ex, -ey, z0), (ex, -ey, z0), (rx, 0, zr), (-rx, 0, zr), (ex, ey, z0), (-ex, ey, z0)]; B = [(p[0], p[1], p[2] - .16) for p in A]; J.tambah(A + B, [(0, 1, 2, 3), (4, 5, 3, 2), (0, 6, 7, 1), (4, 10, 11, 5)] + ([(1, 7, 10, 4), (5, 11, 6, 0)] if jenis == "limas" else [(1, 7, 8, 2), (2, 8, 10, 4), (5, 11, 9, 3), (3, 9, 6, 0)]), genteng)
        if jenis == "limas": J.tambah([A[1], A[4], A[2], A[5], A[0], A[3]], [(0, 1, 2), (3, 4, 5)], genteng)
        else: J.tambah([(s * w / 2, k * d / 2, h) for s in (-1, 1) for k in (-1, 1)] + [(-w / 2, 0, zr - .15), (w / 2, 0, zr - .15)], [(0, 1, 4), (3, 2, 5)], dinding)
    if salju: q = 0 if jenis == "dak" else .20; S.selimut(ex - q, ey - q, f, .42 if jenis == "limas" else .34, rn.uniform(0, 6), jauh=jauh, rapat=jenis == "limas")  # genteng paling tepi tetap terlihat
    if jauh:
        for sisi, l, q in ((0, w, d / 2), (2, w, d / 2)):
            for k in (-.25, .25): J.papan((k * l, -(q + .05) if sisi == 0 else q + .05, h * .5), l * .26, 1.1, (1, 1, 1), rn.choice((1, 1, 2)), sisi)
        return h
    e = d / 2; KU = W("#6B4229")
    for t in range(lantai):                                                                                 # jendela dan pintu tiap lantai
        z = 1.5 + 2.9 * t
        for sisi, l in ((0, w), (2, w), (1, d), (3, d)):
            for k in (-.27, .27):
                if t == 0 and sisi == 0 and k < 0: J.papan((k * w, -e - .05, 1.08), .98, 2.14, KU); J.papan((k * w, -e - .09, 1.05), .82, 2.0, PAPAN[rn.randrange(7)] * .55); continue
                if sisi in (1, 3) and rn.random() < .4: continue
                q = {0: (k * l, -e, z), 2: (k * l, e, z), 1: (w / 2, k * l, z), 3: (-w / 2, k * l, z)}[sisi]; n = ((0, -1), (1, 0), (0, 1), (-1, 0))[sisi]; J.papan((q[0] + n[0] * .04, q[1] + n[1] * .04, z), 1.32, 1.22, lis, 0, sisi); J.papan((q[0] + n[0] * .08, q[1] + n[1] * .08, z), 1.12, 1.02, (1, 1, 1), 2 if rn.random() < .42 else 1, sisi)
                J.papan((q[0] + n[0] * .11, q[1] + n[1] * .11, z), .07, 1.02, lis, 0, sisi)
    if rinci:                                                                                               # teras, pagar, dan toren
        zt = 2.62; J.balok((0, -e - .75, zt), (w * .96, 1.55, .12), genteng, atas=PUTIH if salju else genteng); [J.balok((k * w * .44, -e - 1.35, zt / 2), (.16, .16, zt), lis) for k in (-1, 1)]; pg = dinding * rn.uniform(.55, .85)
        for a, b in ((-w / 2 - .5, -.9), (.9, w / 2 + .5)): J.balok(((a + b) / 2, -e - 2.7, .48), (b - a, .16, .96), pg)
        if salju: S.selimut(w * .48 + .05, .82, lambda X, Y: np.full_like(X, zt + .06), .24, rn.uniform(0, 6), pusat=(0, -e - .75), jauh=True); [S.selimut((b - a) / 2 + .04, .13, lambda X, Y: np.full_like(X, .96), .15, 1, pusat=((a + b) / 2, -e - 2.7), jauh=True) for a, b in ((-w / 2 - .5, -.9), (.9, w / 2 + .5))]
        if jenis == "dak":
            q, r, z = rn.uniform(-.25, .25) * w, .55, h + .14; a = np.linspace(0, 2 * PI, 12, endpoint=False); wt = W(rn.choice(("#F28A3C", "#2F7FD1"))); J.pipa([(q, d * .2, z), (q, d * .2, z + 1.45)], r, wt, n=12); Sx = np.array([[(q + k * r * 1.06 * c, d * .2 + k * r * 1.06 * s_, z + 1.45 + .34 * math.sqrt(1 - k * k)) for c, s_ in zip(np.cos(a), np.sin(a))] for k in (1, .9, .6, .02)]); (S if salju else J).kisi(Sx, PUTIH if salju else wt, 0, True)
    return h


def ruko(J, S, x, y, putar, warna, rn, w=4.6, d=10.0, lantai=3, salju=True):
    """Rumah toko berlantai tiga dengan papan nama berwarna, mukanya ke -Y sebelum diputar."""
    h = 3.3 * lantai; J.letak(x, y, 0, putar); S.letak(x, y, 0, putar); J.balok((0, 0, h / 2), (w - .04, d, h), warna); J.balok((0, 0, h + .3), (w, d + .2, .6), np.minimum(warna * 1.2, 1), atas=PUTIH if salju else W("#C9C5BC")); e = d / 2; J.papan((0, -e - .06, 1.45), w - .7, 2.7, W("#8C97A2")); [J.papan((0, -e - .08, .5 + .42 * i), w - .7, .05, W("#6C7681")) for i in range(6)]
    p = PAPAN[rn.randrange(7)]; J.balok((0, -e - .30, 3.45), (w - .3, .5, 1.15), p, atas=PUTIH if salju else p); J.papan((0, -e - .57, 3.45), w - 1.3, .34, W("#FFFFFF") if p[0] + p[1] < 1.3 else W("#22242A"))
    for t in range(1, lantai):
        for k in (-.25, .25): J.papan((k * w, -e - .05, 3.3 * t + 1.75), 1.5, 1.6, np.minimum(warna * 1.3, 1)); J.papan((k * w, -e - .09, 3.3 * t + 1.75), 1.28, 1.38, (1, 1, 1), 2 if rn.random() < .4 else 1)
        for sisi, sx in ((1, w / 2), (3, -w / 2)): [J.papan((sx * 1.01, q * d, 3.3 * t + 1.7), 1.1, 1.1, (1, 1, 1), 1, sisi) for q in (-.28, .05, .32)]
    if salju: S.selimut(w / 2, e + .1, lambda X, Y: np.full_like(X, h + .6), .36, rn.uniform(0, 6)); S.selimut(w / 2 - .15, .26, lambda X, Y: np.full_like(X, 4.02), .22, 1, pusat=(0, -e - .30), jauh=True)


def gedung(J, x, y, w, d, h, warna, rn, salju=True):
    """Gedung jauh berjendela banyak, sebagian menyala."""
    J.letak(x, y); J.balok((0, 0, h / 2), (w, d, h), warna); J.balok((0, 0, h + .5), (w + .5, d + .5, 1.0), warna * .9, atas=PUTIH if salju else warna); J.balok((w * .18, 0, h + 2.2), (w * .3, d * .4, 2.6), warna * .85, atas=PUTIH if salju else warna); n, m = max(3, int(w / 2.7)), max(3, int(h / 3.2))
    for i in range(n):
        for j in range(m): J.papan((-w / 2 + (i + .5) * w / n, -d / 2 - .08, 2.2 + (j + .4) * (h - 2) / m), w / n * .62, 1.55, (1, 1, 1), 2 if rn.random() < .25 else 1)


# ------------------------------------------------------------ tumbuhan
def pohon_gumpal(J, x, y, tinggi, rn, salju=True):
    """Pohon rindang dari kejauhan: gumpalan daun bergerigi, puncaknya bersalju."""
    J.letak(x, y); hj = W(rn.choice(("#2F6B36", "#3F7F3B", "#265A33", "#4A7A3A"))) * .8; J.pipa([(0, 0, -.1), (.05 * tinggi, 0, tinggi * .5)], (.05 * tinggi, .03 * tinggi), W("#5E4632"), n=6); th, ph = np.linspace(.04, PI - .04, 13), np.linspace(0, 2 * PI, 20, endpoint=False)
    for i in range(5):
        a = 2.4 * i + rn.uniform(-.4, .4); q = tinggi * (.24 if i else 0); r = tinggi * rn.uniform(.22, .28) * (1.12 if not i else 1); c = np.array([q * math.cos(a), q * math.sin(a), tinggi * (.76 if not i else rn.uniform(.52, .64))]); N = np.stack([np.outer(np.sin(th), np.cos(ph)), np.outer(np.sin(th), np.sin(ph)), np.outer(np.cos(th), np.ones_like(ph))], -1); g = 1 + .16 * np.sin(N[..., 0] * 9 + i) * np.cos(N[..., 1] * 8 + 2 * i) + .10 * np.sin(N[..., 2] * 13 + i)
        s = np.clip((N[..., 2] + .22 * np.sin(N[..., 0] * 7 + N[..., 1] * 5 + i) - .12) / .10, 0, 1)[..., None] * salju; J.kisi(c + N * (r * g)[..., None] * (1, 1, .82), hj * (.75 + .35 * (N[..., 2:] + 1) / 2) * (1 - s) + PUTIH * s, 0, True)


def kelapa(J, x, y, tinggi, rn, salju=True):
    """Pohon kelapa: pelepahnya melengkung, dan salju menumpuk di punggung daunnya."""
    J.letak(x, y, 0, rn.uniform(0, 360)); m = np.linspace(0, 1, 7); B = np.stack([.13 * tinggi * m ** 2, 0 * m, tinggi * m], -1); J.pipa(B, .20 - .09 * m, W("#8B7458"), n=7); hj, p = W("#3C7A3A"), B[-1]; u = np.linspace(0, 1, 9)
    for i in range(13):
        a = 2.4 * i; L, tr = tinggi * rn.uniform(.36, .43), rn.uniform(.5, 1.0); C = np.stack([L * u * math.cos(a) * (1 - .15 * u), L * u * math.sin(a) * (1 - .15 * u), L * (.42 * (1.2 - tr) + .35) * np.sin(PI * u * .55) - L * tr * .85 * u ** 2.2], -1) + p; n = np.array([-math.sin(a), math.cos(a), 0]); lb = (.085 * L * np.sin(PI * np.clip(u * .92 + .08, 0, 1)) ** .7 + .01)[:, None]; g = np.where(np.arange(9) % 2, 1.0, .72)[:, None]
        G = np.stack([C + n * lb * 2.1 * g - (0, 0, .10 * L), C + n * lb, C + (0, 0, .03 * L), C - n * lb, C - n * lb * 2.1 * g - (0, 0, .10 * L)], 1); K = np.stack([np.tile(q, (9, 1)) for q in ((hj * .8, PUTIH * .97, PUTIH, PUTIH * .97, hj * .8) if salju else (hj * .7, hj, hj * 1.2, hj, hj * .7))], 1); J.kisi(G, K)
    [J.pipa([p + (.2 * math.cos(q), .2 * math.sin(q), -.12), p + (.24 * math.cos(q), .24 * math.sin(q), -.42)], (.13, .10), W("#7A9A3C"), n=6) for q in (0, 2.1, 4.2)]


# ------------------------------------------------------------ kendaraan dan orang
def mobil_kecil(J, S, x, y, putar, warna, angkot=False, salju=True):
    """Mobil atau angkot sederhana untuk dilihat dari atas. Depannya ke -Y."""
    J.letak(x, y, 0, putar); S.letak(x, y, 0, putar); G = W("#1E242B"); [J.balok((sx * .78, sy * 1.32, .32), (.24, .64, .64), G) for sx in (-1, 1) for sy in (-1, 1)]
    if angkot: J.balok((0, 0, 1.12), (1.72, 4.1, 1.45), warna); J.balok((0, .05, 1.42), (1.76, 3.5, .50), G); J.balok((0, -2.07, 1.42), (1.45, .06, .52), G); zt, ey = 1.85, 2.0
    else: J.balok((0, 0, .72), (1.74, 4.2, .62), warna); J.balok((0, .22, 1.24), (1.50, 2.2, .52), G); J.balok((0, .22, 1.52), (1.44, 1.9, .06), warna); zt, ey = 1.55, .95
    for sx in (-1, 1): J.papan((sx * .62, -2.13, .80), .34, .20, (1, 1, 1), 4); J.papan((sx * .62, 2.13, .84), .34, .20, (1, 1, 1), 3, 2)
    if salju: S.selimut(.74 if not angkot else .82, ey, lambda X, Y: np.full_like(X, zt), .22, x, pusat=(0, 0 if angkot else .22), jauh=True)
    if salju and not angkot: S.selimut(.74, .48, lambda X, Y: np.full_like(X, 1.03), .13, x, pusat=(0, -1.52), jauh=True)


def orang_kecil(J, x, y, rn, z=0.0, t=1.55):
    """Warga kecil berkepala bulat, untuk mengisi alun-alun dari kejauhan."""
    J.letak(x, y, z, rn.uniform(-60, 60)); b, k = PAPAN[rn.randrange(7)], W(rn.choice(("#F1D5B8", "#D9A578", "#F6DDC0"))); th, ph = np.linspace(.05, PI - .05, 7), np.linspace(0, 2 * PI, 10, endpoint=False); N = np.stack([np.outer(np.sin(th), np.cos(ph)), np.outer(np.sin(th), np.sin(ph)), np.outer(np.cos(th), np.ones_like(ph))], -1); [J.pipa([(s * .09 * t, 0, 0), (s * .09 * t, 0, .32 * t)], .06 * t, W("#2C3142"), n=6) for s in (-1, 1)]
    J.pipa([(0, 0, .28 * t), (0, 0, .42 * t), (0, 0, .62 * t)], (.15 * t, .15 * t, .10 * t), b, n=8); a = rn.random() < .5; [J.pipa([(s * .11 * t, 0, .56 * t), (s * .30 * t, -.04 * t, (.80 if a else .36) * t)], .045 * t, b, n=6) for s in (-1, 1)]; hr = W("#2A2024") if rn.random() < .6 else PAPAN[rn.randrange(7)]; s = np.clip((N[..., 2:] + .35 * N[..., 1:2] - .10) / .15, 0, 1); J.kisi(np.array([0, 0, .80 * t]) + N * .20 * t, k * (1 - s) + hr * s, 0, True)


# ------------------------------------------------------------ penanda kota
def huruf_kota(isi, p, ukuran=9.4, warna="#E5382C", salju=True):
    """Huruf raksasa nama kota di atas alas beton, puncaknya bersalju. Kembalikan lebar hurufnya."""
    m = bahan("kota-huruf", warna, .38, Coat_Weight=.35, Emission_Color=warna, Emission_Strength=.22); P = V(p); c = tulisan(isi, P + V((0, 0, 1.2 + ukuran * .36)), ukuran, m, (90, 0, 0), .55, None, HURUF); c.name = "kota_huruf"; c.data.bevel_depth, c.data.bevel_resolution = .05, 1; bpy.context.view_layer.update(); w = c.dimensions.x
    if salju:                                                                                               # salinan putih yang naik sedikit: tiap tepi atas huruf jadi bertudung salju
        q = tulisan(isi, P + V((0, .06, 1.2 + ukuran * .36 + .42)), ukuran, bahan("kota-salju-huruf", "#EAF1FA", .7, Emission_Color="#BFD6F2", Emission_Strength=.05), (90, 0, 0), .52, None, HURUF); q.name = "kota_huruf_salju"; q.data.bevel_depth, q.data.bevel_resolution = .10, 2
    J, S = Jala(), Jala(); J.letak(P.x, P.y); S.letak(P.x, P.y); J.balok((0, 0, .6), (w + 3, 3.4, 1.2), W("#9AA3AD")); J.balok((0, -1.75, .6), (w + 3.2, .12, .5), W("#2F7FD1")); [J.balok((k * (w / 2 + 2.6), -.2, .8), (1.5, 1.5, 1.6), W("#C9785A")) for k in (-1, 1)]
    if salju: S.selimut(w / 2 + 1.5, 1.7, lambda X, Y: np.full_like(X, 1.2), .34, 1); [S.selimut(.8, .8, lambda X, Y: np.full_like(X, 1.6), .5, k, pusat=(k * (w / 2 + 2.6), -.2)) for k in (-1, 1)]; S.jadi("kota_alas_salju", _bahan_salju(), True)
    J.jadi("kota_alas", _bahan()); return w


def _tudung(p, r, atas=.42, benih=0, pipih=1.0):
    """Salju di puncak kubah: tutup bola yang tepinya bergelombang halus dan montok."""
    n, m = 60, 16; ph = np.linspace(0, 2 * PI, n, endpoint=False); u = np.linspace(0, 1, m)[:, None]; tepi = math.acos(atas) + .10 * np.sin(3 * ph + benih) + .07 * np.sin(7 * ph + 2.3 * benih) + .04 * np.sin(13 * ph + benih); th = u * tepi[None]; q = r * (1.0 + .075 * np.sqrt(np.clip(1 - u ** 6, 0, 1)) * (1 + .15 * np.sin(4 * ph[None] + 5 * th)))
    J = Jala(); J.letak(*V(p)); J.kisi(np.stack([q * np.sin(th) * np.cos(ph)[None], q * np.sin(th) * np.sin(ph)[None], q * np.cos(th) * pipih], -1), PUTIH, 0, True); return J.jadi("kota_salju_kubah", _bahan_salju(), True)


def masjid(p, k=1.0, kubah="#2FA39A", salju=True):
    """Masjid agung: kubah besar, empat kubah kecil, empat menara, dan deretan jendela lengkung."""
    P = V(p); D, L, KB, EM, GL = bahan("kota-masjid", "#F6F1E4", .7), bahan("kota-masjid-lis", "#D9C9A0", .6), bahan("kota-kubah", kubah, .30, Coat_Weight=.6), bahan("kota-emas", "#E9B949", .3, Metallic=.8), bahan("kota-nyala", "#FFC777", .5, Emission_Color="#FFC06A", Emission_Strength=1.9); sj = bahan("kota-salju-huruf", "#EAF1FA", .7, Emission_Color="#BFD6F2", Emission_Strength=.05); N = lambda o: (setattr(o, "name", "kota_masjid"), o)[1]; q = lambda x, y, z: P + V((x, y, z)) * k
    N(kotak(q(0, 0, 4), V((24, 22, 8)) * k, D, tumpul=0)); N(kotak(q(0, 0, 8.2), V((25, 23, .7)) * k, L, tumpul=0)); N(kotak(q(0, 0, 10), V((15, 15, 3.4)) * k, D, tumpul=0)); N(tabung(q(0, 0, 11.6), q(0, 0, 13.8), 6.9 * k, L, seg=48)); N(bola(q(0, 0, 14.6), 7.2 * k, KB, (1, 1, 1.02), seg=56)); N(tabung(q(0, 0, 21.8), q(0, 0, 25.2), .16 * k, EM, seg=10)); N(bola(q(0, 0, 22.6), .45 * k, EM, seg=14)); N(bola(q(0, 0, 23.6), .30 * k, EM, seg=14))
    for i in range(7): x = -9.6 + 3.2 * i; N(kotak(q(x, -11.06, 3.1), V((1.7, .2, 3.6)) * k, GL, tumpul=0)); o = N(tabung(q(x, -11.16, 4.9), q(x, -10.9, 4.9), .85 * k, GL, seg=24, tumpul=0))
    for a in (-1, 1):
        for b in (-1, 1):
            N(tabung(q(a * 9.6, b * 8.6, 8.4), q(a * 9.6, b * 8.6, 9.8), 1.7 * k, L, seg=24)); N(bola(q(a * 9.6, b * 8.6, 10.2), 1.9 * k, KB, seg=28)); M = lambda z: q(a * 15.5, b * 13.5, z); N(tabung(M(0), M(24), 1.35 * k, D, seg=20, r2=1.05 * k)); [N(tabung(M(z), M(z + .7), 1.9 * k, L, seg=24)) for z in (11, 19)]; N(tabung(M(24), M(27), .85 * k, D, seg=16)); N(bola(M(27.4), 1.25 * k, KB, (1, 1, 1.25), seg=24)); N(tabung(M(28.6), M(30.6), .09 * k, EM, seg=8))
            if salju: _tudung(q(a * 9.6, b * 8.6, 10.2), 1.9 * k, .25, a + 2 * b); _tudung(M(27.4), 1.25 * k, .2, a - b, 1.25); [N(tabung(M(z + .7), M(z + .95), 1.95 * k, sj, seg=24, tumpul=.3)) for z in (11, 19)]
    if salju: _tudung(q(0, 0, 14.6), 7.2 * k, .30, 3, 1.02); N(kotak(q(0, 0, 8.72), V((25.2, 23.2, .5)) * k, sj, tumpul=.18)); N(kotak(q(0, 0, 11.86), V((15.2, 15.2, .4)) * k, sj, tumpul=.15))


class KeretaLayang:
    """Jalur kereta layang melintang (searah X) dengan rangkaian kereta yang berjalan pelan."""

    def __init__(s, y, z=9.0, x0=-190, x1=190, gerbong=6, salju=True, warna="#E5382C"):
        J, S = Jala(), Jala(); B = W("#B9BEC4")
        for x in np.arange(x0, x1 + 1, 19.0): J.letak(x, y); J.balok((0, 0, z / 2), (1.7, 1.9, z), B); J.balok((0, 0, z - .7), (2.4, 7.4, 1.4), B * .95)
        J.letak((x0 + x1) / 2, y); S.letak((x0 + x1) / 2, y); L = x1 - x0; J.balok((0, 0, z + .5), (L, 8.6, 1.0), B * 1.05, atas=PUTIH if salju else B); [J.balok((0, k * 4.2, z + 1.4), (L, .25, 1.0), B * 1.1, atas=PUTIH if salju else B) for k in (-1, 1)]; J.jadi("kota_layang", _bahan())
        K, Q = Jala(), Jala(); pj = 15.0; m, H = W(warna), W("#F4F5F7")
        for i in range(gerbong):
            K.letak(i * (pj + .7), 0); Q.letak(i * (pj + .7), 0); K.balok((0, 0, 2.05), (pj, 2.9, 3.0), H); K.balok((0, 0, .95), (pj + .02, 2.94, .55), m); K.balok((0, 0, 3.35), (pj + .02, 2.94, .22), m)
            for sisi, q in ((0, -1.49), (2, 1.49)): K.papan((0, q, 2.35), pj - 1.0, 1.05, W("#22303E"), 0, sisi); [K.papan((-pj / 2 + 1.6 + 2.35 * j, q * 1.012, 2.35), 1.75, .88, (1, 1, 1), 2 if (i + j) % 3 else 1, sisi) for j in range(6)]
            if salju: Q.selimut(pj / 2, 1.42, lambda X, Y: np.full_like(X, 3.55), .32, i)
        s.g = kosong("kota_kereta"); a = K.jadi("kota_kereta_badan", _bahan()); a.parent = s.g
        if salju: b = Q.jadi("kota_kereta_salju", _bahan_salju(), True); b.parent = s.g
        s.y, s.z = y - 2.0, z + 1.0

    def atur(s, x): s.g.location = (x, s.y, s.z)


class Bendera:
    """Bendera merah putih yang berkibar di tiang tinggi."""

    def __init__(s, p, tinggi=17.0, lebar=6.0):
        s.p, s.t, s.w = V(p), tinggi, lebar; o = tabung(s.p, s.p + V((0, 0, tinggi)), .13, bahan("kota-tiang", "#C9CED4", .35), seg=10); o.name = "kota_tiang"; n = 18; s.u = np.linspace(0, 1, n); s.q = np.array([0, .5, .5, 1.0]); me = bpy.data.meshes.new("kota_bendera"); me.from_pydata(np.zeros((n * 4, 3)).tolist(), [], [(4 * i + j, 4 * (i + 1) + j, 4 * (i + 1) + j + 1, 4 * i + j + 1) for i in range(n - 1) for j in (0, 2)]); me.materials.append(bahan("kota-bendera-merah", "#E0242A", .7)); me.materials.append(bahan("kota-bendera-putih", "#FFFFFF", .7)); me.polygons.foreach_set("material_index", [k for _ in range(n - 1) for k in (0, 1)]); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); s.o = taut(bpy.data.objects.new("kota_bendera", me)); s.perbarui(0)

    def perbarui(s, v):
        U, Q = np.meshgrid(s.u, s.q, indexing="ij"); f = 5.5 * U - 5.2 * v; X = s.p.x + .12 + s.w * U * .95; Y = s.p.y + .55 * U ** .8 * np.sin(f) + .12 * Q; Z = s.p.z + s.t - .15 - s.w * .62 * Q - .5 * U ** 1.4 + .16 * U * np.sin(f * .8 + 1); s.o.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).astype(np.float32).ravel()); s.o.data.update()


# ------------------------------------------------------------ seluruh kota
def gabung(g, nama="kota_pohon_asli"):
    """Satukan semua isi sebuah Empty menjadi satu jala, supaya bisa dikembarkan banyak tanpa memberatkan. Empty aslinya dihapus."""
    bpy.context.view_layer.update(); bm = bmesh.new(); me = bpy.data.meshes.new(nama); K = g.matrix_world.inverted()
    for c in [q for q in g.children_recursive if q.type == "MESH"]:
        a, b = len(bm.verts), len(bm.faces); bm.from_mesh(c.data); bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table(); bmesh.ops.transform(bm, matrix=K @ c.matrix_world, verts=bm.verts[a:]); m = len(me.materials); [me.materials.append(q) for q in c.data.materials]
        for f in bm.faces[b:]: f.material_index += m
    bm.to_mesh(me); bm.free(); [bpy.data.objects.remove(q) for q in [*g.children_recursive, g]]; return me


def kota_udara(nama="BEKASI", salju=True, pohon=None, benih=11, y_mulai=35.6, y_huruf=104.0, y_ujung=430.0, lebar=lambda y: 17 + .44 * max(0, y - 8)):
    """Bangun seluruh kota. lebar(y): setengah lebar yang terlihat kamera di jarak y, supaya yang di luar layar tidak dibuat.
    pohon: jala dari gabung(...) setinggi sekitar 5 m untuk pohon yang dekat kamera; tanpa itu dipakai pohon gumpal."""
    rn = random.Random(benih); g = np.random.default_rng(benih); J, S, H, JJ, SJ = Jala(), Jala(), Jala(), Jala(), Jala(); k = type("Kota", (), {})(); YA, YZ = y_huruf - 12, y_huruf + 20; TB = PUTIH if salju else W("#8FA56B"); AS = W("#C3D0DF") if salju else W("#6E737A"); jejak = W("#93A7BD") if salju else W("#8A8F95")
    # tanah: petak besar yang warnanya sedikit bergelombang
    X, Y = np.meshgrid(np.linspace(-330, 330, 111), np.linspace(26, 760, 123), indexing="ij"); n = .5 + .5 * np.sin(X * .11 + 1.7 * np.sin(Y * .05)) * np.cos(Y * .09 + X * .03); JT = Jala(); JT.kisi(np.stack([X, Y, np.full_like(X, .060)], -1), TB * (.90 + .10 * n[..., None])); JT.jadi("kota_tanah", _bahan_salju() if salju else _bahan(), True)
    def tanam(x, y, t):
        if pohon and y < 98: q = bpy.data.objects.new("kota_pohon_dekat", pohon); taut(q); q.location, q.rotation_euler.z = (x, y, 0), rn.uniform(0, 6.3); q.scale = [t / 5.0] * 3
        else: pohon_gumpal(H, x, y, t, rn, salju)
    def pita(x0, x1, y0, y1, w, z): J.letak(0, 0); J.tambah([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], w)
    # di depan alun-alun hanya gang sempit; jalan rayanya mulai di belakang alun-alun sampai cakrawala
    pita(-1.5, 1.5, 40, YA - 7, AS * 1.16, .078); [pita(x - .10, x + .10, 40, YA - 7, jejak, .090) for x in (-.55, .55)]
    for y0, y1 in ((YZ, y_ujung + 60),):
        pita(-4.4, 4.4, y0, y1, AS * 1.10, .085); [pita(x - .17, x + .17, y0, y1, jejak, .095) for x in (-3.0, -1.5, 1.5, 3.0)]; [J.balok((x, (y0 + y1) / 2, .16), (.45, y1 - y0, .26), W("#D8D2C4"), atas=PUTIH if salju else None) for x in (-4.7, 4.7)]
    pita(-150, 150, 41.2, 44.8, AS * 1.16, .080); [pita(-150, 150, y, y + .22, jejak, .092) for y in (42.2, 43.5)]; pita(-150, 150, YA - 7, YA, AS * 1.10, .080); [pita(-150, 150, YA - 7 + q, YA - 6.65 + q, jejak, .092) for q in (1.0, 2.2, 4.4, 5.6)]
    # alun-alun: lantai batu, huruf, tiang bendera, warga
    J.letak(0, y_huruf + 4); J.balok((0, 0, .16), (58, 30, .24), W("#C9B8A2"), atas=TB * .97); [J.balok((sx * 21, sy * 9, .55), (9, 5, .75), W("#8FA0AE"), atas=PUTIH if salju else W("#5E8F4A")) for sx in (-1, 1) for sy in (-1, 1)]; huruf_kota(nama, (0, y_huruf, .28), salju=salju); k.bendera = Bendera((0, y_huruf + 9, .2), 21, 7.5)
    k.warga = []
    for i in range(3):
        O = Jala()
        for _ in range(26): orang_kecil(O, rn.uniform(-24, 24), y_huruf - rn.uniform(3.6, 10.5), rn, .28, rn.uniform(1.6, 2.1))
        k.warga.append(O.jadi(f"kota_warga{i}", _bahan(), True))
    # ruko berjajar di kiri dan kanan alun-alun, mukanya ke kamera
    for s in (-1, 1):
        for i in range(8): ruko(J, S, s * (33.5 + 4.62 * i), y_huruf + 5, 0, DINDING[rn.randrange(10)], rn, 4.6, 10, rn.choice((2, 3, 3)), salju)
    # perumahan: gang sejajar X, dua baris rumah saling membelakangi
    bar, y, lalu = 0, y_mulai, [0, 0]
    while y < y_ujung:
        jauh, rinci = y > 175, y < 118; L = lebar(y); ph = 180 if bar % 2 == 0 else 0; x = -L - rn.uniform(0, 5); w0 = 6.0 if not jauh else 7.2
        if y > YA - 6 and y < YZ + 2: x_dalam = 72
        elif y < 40: x_dalam = -9
        elif y < YA: x_dalam = 1.9
        else: x_dalam = 7.5
        while x < L:
            w = rn.uniform(5.0, 6.3) * (1.12 if jauh else 1); cx = x + w / 2; x += w + rn.uniform(.5, 1.5)
            if abs(cx) < x_dalam + w / 2 or (abs(cx + 27) < 19 and 134 < y < 168) or (abs(cx - 37) < 18 and 140 < y < 172) or 178 < y < 192: continue
            if rn.random() < .10: tanam(cx, y, rn.uniform(5, 8)); continue
            t = rn.choice(("pelana", "pelana", "dak") if jauh else ("pelana", "pelana", "limas", "limas", "dak")); lt = 2 if t == "dak" or rn.random() < .30 else 1; wd = rn.choice([q for q in range(10) if q not in lalu]); lalu = [lalu[1], wd]; rumah(JJ if jauh else J, SJ if jauh else S, cx, y + rn.uniform(-.35, .35), ph + rn.uniform(-2, 2), w, rn.uniform(5.6, 6.6), lt, t, DINDING[wd], GENTENG[rn.randrange(6)], rn, rinci, salju, jauh)
            if ph == 0 and rn.random() < .22 and not jauh: tanam(cx + rn.uniform(-2, 2), y - 5.0, rn.uniform(3.2, 4.4))
            elif not jauh and rn.random() < .10: kelapa(H, cx + w * .62, y + 3.6 * (1 if ph else -1), rn.uniform(8, 11.5), rn, salju)
        if ph == 0 and y > 60 and not YA - 9 < y - 8 < YZ + 2: pita(-L - 8, L + 8, y - 9.0, y - 5.9, AS * 1.16, .072); [pita(-L - 8, L + 8, y - q, y - q + .2, jejak, .086) for q in (8.2, 6.9)]
        y += (14.9 if bar == 0 else 14.6 if bar % 2 == 0 else 7.0) * (1.05 if jauh else 1); bar += 1
    # pohon peneduh jalan raya, kelapa di alun-alun, lampu jalan
    for y in np.arange(YZ + 6, 250, 9.0):
        for s in (-1, 1): pohon_gumpal(H, s * 6.4, y, rn.uniform(4, 6), rn, salju)
    [kelapa(H, x, y_huruf + 4 + dy, rn.uniform(9, 11), rn, salju) for x, dy in ((-27, -9), (-25, 9), (27, -9), (25, 9), (-14, 12), (14, 12))]; J.letak(0, 0)
    for y in np.arange(YZ + 4, y_ujung, 15.0):
        for s in (-1, 1): J.pipa([(s * 5.0, y, .2), (s * 5.0, y, 6.4), (s * 4.6, y, 6.9), (s * 3.2, y, 7.0)], .07, W("#8B8E92"), n=6); J.balok((s * 3.1, y, 6.95), (.8, .3, .14), (1, 1, 1), 2)
    # kendaraan yang terjebak
    CT = [W(x) for x in ("#E5382C", "#F2C14E", "#2F7FD1", "#FFFFFF", "#3A4450", "#43A85B", "#F28A3C", "#8FD3E8")]
    for lajur, ph, y0 in ((-2.25, 0, YZ + 6), (2.25, 180, YZ + 9)):
        y = y0
        while y < 330:
            mobil_kecil(J, S, lajur + rn.uniform(-.25, .25), y, ph + rn.uniform(-9, 9), CT[rn.randrange(8)], rn.random() < .24, salju)
            y += rn.uniform(8, 21)
    for i in range(9): mobil_kecil(J, S, -44 + 11 * i + rn.uniform(-3, 3), rn.choice((YA - 5.2, YA - 1.8)), rn.choice((90, -90)) + rn.uniform(-8, 8), CT[rn.randrange(8)], rn.random() < .3, salju)
    masjid((-27, 151, 0), .86, salju=salju); k.kereta = KeretaLayang(185, 9.0, salju=salju)
    # gedung di cakrawala
    GD = [W(x) for x in ("#C9785A", "#8FA6C4", "#D9CDB8", "#A9B8C9", "#B98A78", "#9FB7A8", "#C2B4CC")]; gedung(JJ, 37, 156, 26, 20, 15, W("#E9DCC6"), rn, salju); gedung(JJ, 43, 162, 13, 12, 38, W("#8FA6C4"), rn, salju)
    for i in range(46):
        y = 212 + 250 * (i / 46) ** .9 + rn.uniform(-8, 8); L = lebar(y); x = rn.uniform(-L, L)
        if abs(x) < 13: x += math.copysign(16, x)
        gedung(JJ, x, y, rn.uniform(12, 22), rn.uniform(11, 17), rn.uniform(18, 46) * (1.35 if rn.random() < .22 else 1), GD[rn.randrange(7)], rn, salju)
    J.jadi("kota_dekat", _bahan()); S.jadi("kota_dekat_salju", _bahan_salju(), True); JJ.jadi("kota_jauh", _bahan()); SJ.jadi("kota_jauh_salju", _bahan_salju(), True); H.jadi("kota_pohon", _bahan(), True)

    def perbarui(v, x_kereta=None):
        """x_kereta: letak ujung kereta; bawaannya berjalan pelan ke kanan."""
        k.bendera.perbarui(v); k.kereta.atur(-120 + 9.0 * v if x_kereta is None else x_kereta)
        for i, o in enumerate(k.warga): o.location.z = .16 * abs(math.sin(v * 4.6 + i * 1.1))
    k.perbarui = perbarui; return k


# ------------------------------------------------------------ udara


class SaljuSekitar:
    """Butir salju yang selalu mengelilingi kamera tetapi diam terhadap dunia, jadi cocok untuk kamera yang terbang jauh."""

    def __init__(s, luas=(18, 26, 15), n=2600, besar=(.009, .024), laju=1.15, angin=(.45, .10), benih=5, dekat=1.3, nama="debu_salju_terbang", bulat=2):
        g = np.random.default_rng(benih); s.l, s.n, s.v, s.w, s.dk = np.array(luas, float), n, laju, angin, dekat; s.p, s.f, s.r = g.uniform(0, 1, (n, 3)) * s.l, g.uniform(0, 6.28, (n, 3)), g.uniform(*besar, n); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=bulat, radius=1); bm.verts.ensure_lookup_table(); s.b = np.array([q.co[:] for q in bm.verts]); F = [tuple(q.index for q in f.verts) for f in bm.faces]; bm.free(); K = len(s.b)
        me = bpy.data.meshes.new(nama); me.from_pydata(np.zeros((n * K, 3)).tolist(), [], [tuple(K * i + k for k in f) for i in range(n) for f in F]); me.polygons.foreach_set("use_smooth", [True] * (n * len(F))); me.materials.append(bahan("salju-butir", "#FFFFFF", .8, Emission_Color="#EAF3FF", Emission_Strength=.55)); s.o = taut(bpy.data.objects.new(nama, me)); s.o.visible_shadow = False

    def perbarui(s, v, mata, z_dasar=.05, luar=None):
        """luar(P) -> bool: butir yang boleh terlihat, misalnya supaya salju tidak turun di dalam kamar."""
        c = np.array(mata, float); P = s.p + np.stack([s.w[0] * v + .10 * np.sin(1.7 * v + s.f[:, 1]), s.w[1] * v + .10 * np.sin(1.3 * v + s.f[:, 2]), -s.v * v * (.75 + .5 * s.f[:, 0] / 6.28)], -1); P = c + (P - c + s.l / 2) % s.l - s.l / 2; h = (np.linalg.norm(P - c, axis=1) > s.dk) & (P[:, 2] > z_dasar)
        if luar is not None: h &= luar(P)
        s.o.data.vertices.foreach_set("co", (P[:, None] + s.b[None] * (s.r * h)[:, None, None]).astype(np.float32).ravel()); s.o.data.update()

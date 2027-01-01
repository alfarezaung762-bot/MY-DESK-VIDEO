"""Isi bersama semua adegan malam tahun baru: kamera, warga, dan alat umum (salinan dari hentikan-waktu)."""
import os, random, sys
D = os.path.dirname(os.path.abspath(__file__)); AKAR = os.path.abspath(os.path.join(D, "../../../.."))
sys.path[:0] = [D, os.path.join(AKAR, "kit/blender")]
from dasar import *
from tokoh_bulat import TokohBulat, bahan_pola, beku, campur, patung
from hewan_bulat import PUTIH, Kucing
from aset import bahan_foto, langit_foto, muat
from latar_hidup import Asap, Burung, Daun, Debu, kembar, langkah, turun_pinggul, waktu_dunia
HURUF = os.path.join(AKAR, "projects/konten/mancing-tiga-tempat/assets/fonts/roboto-bold.ttf")


# ------------------------------------------------------------ kamera
def nilai(x, v): return V(x(v)) if callable(x) else V(x)


def syuting(T0, T1, S, getar=(), goyang=.006, lensa=35, isi=6.0):
    """S: (mulai, lensa, bukaan, mata0, mata1, lihat0, lihat1, fokus, (guling0, guling1), cara). Waktu = detik video.
    cara: keluar (bawaan), halus, lurus, masuk. getar: (detik, kuat, lama)."""
    k = Kamera(lensa, 4); li = lampu((0, 0, 0), (0, 0, -1), 1, .9, "#FFF4E6")  # lampu isi lembut ikut kamera supaya wajah tidak separuh gelap
    def f(v):
        i = max(j for j, s in enumerate(S) if s[0] <= v + 1e-6 or j == 0); s = S[i]; b = S[i + 1][0] if i + 1 < len(S) else T1
        u = max(0, min(1, (v - s[0]) / (b - s[0]))); cara = s[9] if len(s) > 9 else "keluar"
        u = {"keluar": .72 * (1 - (1 - u) ** 2.2) + .28 * u, "halus": u * u * (3 - 2 * u), "lurus": u, "masuk": u ** 2.2}[cara]
        L = s[1] if isinstance(s[1], (int, float)) else s[1][0] + (s[1][1] - s[1][0]) * u
        c = k.o.data; c.lens, c.dof.aperture_fstop = L, s[2]
        m, l = nilai(s[3], v).lerp(nilai(s[4], v), u), nilai(s[5], v).lerp(nilai(s[6], v), u)
        a = goyang * 35 / L; o = V((math.sin(v * 1.7 + i) + .5 * math.sin(v * 3.1), math.sin(v * 1.3 + 2 * i), math.sin(v * 2.1 + i) * .8)) * a
        for t, q, lm in getar:
            if t <= v < t + lm: e = q * (1 - (v - t) / lm) ** 2; o += V((math.sin(v * 71), math.sin(v * 59 + 1), math.sin(v * 83 + 2))) * e
        g = s[8] if len(s) > 8 and s[8] else (0, 0)
        k.lihat(m + o * .6, l + o, nilai(s[7], v) if s[7] is not None else l, g[0] + (g[1] - g[0]) * u)
        fk = nilai(s[7], v) if s[7] is not None else l; j = min(3.2, max(.6, (fk - m).length)); li.data.energy = isi * j * j; pl = m + V((0, 0, .45 * j * .5)); li.matrix_world = T(pl) @ (fk - pl).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    return f, [s[0] - T0 for s in S[1:]], k


def cek(T0, pot, tokoh, wajah=(), sambung=(), lompat=(), boleh=(), muncul=(), abaikan=()):
    """Maksud adegan untuk periksa_frame.py, ditulis dalam detik video."""
    return dict(tokoh=list(tokoh), potong=pot, wajah=[(a - T0, b - T0, o) for a, b, o in wajah], sambung=[(n, A, B, a - T0, b - T0, j) for n, A, B, a, b, j in sambung],
                lompat=[(a - T0, b - T0) for a, b in lompat], boleh=[("tangan", "cangkir"), *boleh], muncul=["debu", "asap", "tali", "kopi", *muncul], abaikan=["debu", "hujan", "daun", "burung", "sayap", "kopi", "molekul", "lampu", *abaikan])


def kedip(v, *saat, lama=.11):
    return 1.0 if any(a < v < a + lama for a in saat) else 0.0


def rupa(v, *K, lama=.16):
    """Ekspresi menurut waktu: (detik, nama). Peralihannya halus."""
    w = K[0][1]
    for t, n in K[1:]:
        if v >= t: w = campur(w, n, halus(t, t + lama, v)) if v < t + lama else n
    return w


# ------------------------------------------------------------ tokoh
def hero(nama="hero", **k): return TokohBulat(nama, **k)
def gondrong(nama="gondrong"): return TokohBulat(nama, gaya_rambut="gondrong", jenggot=True, kurus=.80, kulit="#F1D5B8")


def putih(): return Kucing("putih", **PUTIH)


def berjalan(o, lok, arah, fase, laju=1.0, ayun=1.0, panjang=.2, **pose):
    """Langkah kaki penuh. fase dalam putaran langkah; jarak per putaran = 4 x panjang."""
    kk, kn, naik, ay = langkah(fase, 1.0, 0, panjang); M = T(lok) @ R(arah, "Z") @ Matrix.Scale(o.skala, 4)
    p = dict(kaki_kiri=kk, kaki_kanan=kn, miring=4 * laju, kiri=M @ V((.27, .17 * ay * ayun, .62 + .06 * abs(ay))), kanan=M @ V((-.27, -.17 * ay * ayun, .62 + .06 * abs(ay)))); p.update({a: b for a, b in pose.items() if b is not None})
    p["jongkok"] = p.get("jongkok", 0) + turun_pinggul(p["kaki_kiri"], p["kaki_kanan"]); o.atur(V(lok) + V((0, 0, naik * .5 * o.skala)), arah, **p)


def tanah_kota(x, y): return .11 if abs(x) > 2.54 else .0


class Jalur:
    """Lintasan berjalan tanpa telapak meluncur. titik: (detik, x, y[, arah saat diam]). Kaki selalu mulai dan berakhir rapat.
    Berputar dilakukan sambil melompat kecil supaya telapak tidak terseret."""
    def __init__(s, *titik, p=.22, tinggi=lambda x, y: 0.0, cara=None):
        s.t, s.p, s.h, s.cara, s.g = titik, p, tinggi, cara or {}, []
        a0 = next((q[3] for q in titik if len(q) > 3), 0)
        for i, (a, b) in enumerate(zip(titik, titik[1:])):
            L = math.hypot(b[1] - a[1], b[2] - a[2])
            if L > .03: ar = math.degrees(math.atan2(b[1] - a[1], -(b[2] - a[2])))
            else: ar = a[3] if len(a) > 3 else a0
            ar = a0 + (ar - a0 + 180) % 360 - 180; n = max(1, round(L / (2 * p))) if L > .03 else 0; s.g.append((a[0], b[0], V((a[1], a[2], 0)), V((b[1], b[2], 0)), L, n, ar)); a0 = ar
    def di(s, v):
        i = max([j for j, q in enumerate(s.g) if q[0] <= v] or [0]); a, b, A, B_, L, n, ar = s.g[i]; u = max(0, min(1, (v - a) / (b - a)))
        c = s.cara.get(i, "halus"); u = u * u * (3 - 2 * u) if c == "halus" else 1 - (1 - u) ** 2 if c == "rem" else u * u if c == "pacu" else u
        lp = A.lerp(B_, u); f = n * PI * u; pj = L / (2 * n) if n else 0; kk, kn, naik, ay = langkah(f / (2 * PI), 1, 0, pj) if n else ((0, 0, 0), (0, 0, 0), 0, 0)
        e = min(1, u * L / .08, (1 - u) * L / .08) if n else 0; ak = math.sqrt(e); kk, kn = (0, kk[1], kk[2] * ak), (0, kn[1], kn[2] * ak); lompat = 0  # akar: telapak tetap terangkat di langkah pertama dan terakhir
        lalu = s.g[i - 1][6] if i else ar; lm = min(.24, .06 + abs(ar - lalu) / 420)
        if v < a + lm and abs(ar - lalu) > 3: q = halus(a, a + lm, v); lompat = .055 * math.sin(PI * (v - a) / lm); ar = lalu + (ar - lalu) * q
        z = max(s.h(lp.x + d, lp.y + e2) for d in (-.42, -.2, 0, .2, .42) for e2 in (-.17, 0, .17)); z0 = s.h(lp.x, lp.y)
        s.maju = e; return lp + V((0, 0, z + .002)), ar, kk, kn, naik * e * .5 + lompat, ay * e


def gerak(o, J, v, kiri=None, kanan=None, ayun=1.0, miring=5, arah=0, naik=0, **k):
    """Gerakkan tokoh sepanjang Jalur. kiri/kanan: titik lokal (x, y, z) terhadap tokoh, atau None untuk ayunan biasa."""
    lp, ar, kk, kn, nk, ay = J.di(v); lok = lp + V((0, 0, nk + naik)); ar += arah; M = T(lok) @ R(ar, "Z") @ Matrix.Scale(o.skala, 4); e = min(1, abs(J.maju) * 1.0)
    a = V((.27 + .02 * e, .19 * ay * ayun, .48 + .16 * e)); b = V((-.27 - .02 * e, -.19 * ay * ayun, .48 + .16 * e))
    kk, kn = k.pop("kaki_kiri", kk), k.pop("kaki_kanan", kn); k["jongkok"] = k.get("jongkok", 0) + turun_pinggul(kk, kn)
    o.atur(lok, ar, miring=miring * e + k.pop("condong", 0), kiri=M @ (a if kiri is None else V(kiri)), kanan=M @ (b if kanan is None else V(kanan)), kaki_kiri=kk, kaki_kanan=kn, **k)
    return M


def loncat(v, t0, t1, a, b, tinggi=.07):
    """Pindah tempat dengan satu loncatan kecil: telapak tidak pernah bergeser di lantai. Kembalikan letak."""
    u = max(0, min(1, (v - t0) / (t1 - t0))); return V(a).lerp(V(b), halus(.16, .84, u)) + V((0, 0, tinggi * math.sin(PI * u)))


def tampak(g, ya):
    """Tampilkan atau sembunyikan sebuah Empty beserta isinya."""
    for o in g.children_recursive: o.hide_render = not ya


def campur_titik(a, b, u): return V(a).lerp(V(b), max(0, min(1, u)))


# ------------------------------------------------------------ benda
def cangkir(m, isi=True):
    g = kosong("cangkir"); bm = bmesh.new(); prof = [(.050, 0), (.060, .006), (.066, .06), (.069, .120), (.065, .124), (.061, .118), (.058, .02), (.02, .014)]; n = 48
    vs = [[bm.verts.new((r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z)) for i in range(n)] for r, z in prof]
    for a, b in zip(vs, vs[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(vs[-1]); bm.faces.new(vs[0][::-1]); dari_bm("cangkir_isi", bm, m, induk=g)
    tali([(.064 + .044 * math.sin(a), 0, .062 + .040 * math.cos(a)) for a in np.linspace(.15, PI - .15, 18)], .0105, m, induk=g).name = "cangkir_gagang"
    k = tabung((0, 0, .098), (0, 0, .101), .0600, bahan("kopi-atas", "#4A2410", .08, Specular_IOR_Level=.7), g, 40, 0); k.name = "cangkir_kopi"; g["kopi"] = k.name
    return g, k


class Cipratan:
    """Kopi cair dari metaball: lembaran melengkung yang tepinya pecah menjadi butir. putar: arah semburan (derajat)."""
    def __init__(s, putar=0, benih=5):
        m = bahan("kopi-cair", "#6E3A18", .06, "#4F260F", 9, Specular_IOR_Level=.6)
        g = np.random.default_rng(benih); s.mb = bpy.data.metaballs.new("kopi"); s.mb.resolution, s.mb.render_resolution, s.mb.threshold = .02, .0080, .45
        s.o = taut(bpy.data.objects.new("kopi", s.mb)); s.mb.materials.append(m); E = []; A, K = 27, 24
        for i in range(A):
            a = i / (A - 1); ta = math.radians(8 + 60 * a); pj = .80 + .17 * math.sin(a * 8.0) + .05 * math.sin(a * 19 + 1)
            for k in range(K):
                q = k / (K - 1); l = (.05 + .95 * q) * pj
                E.append(((math.cos(ta) * l * .92, .26 * (a - .6) * q + .035 * math.sin(a * 7 + q * 5), math.sin(ta) * l * .95), .0185 - .0052 * q + (.003 if k == K - 1 and i % 3 == 0 else 0), .03 * (1 - q)))
            if i % 3 == 0:
                for k in range(3): l = pj * (1.06 + .10 * k + g.uniform(0, .04)); E.append(((math.cos(ta) * l * .92 + g.normal(0, .02), .32 * (a - .35) + g.normal(0, .03), math.sin(ta) * l * .95 + g.normal(0, .02)), .0135 - .0026 * k, 0))
        for _ in range(16): ta, l = math.radians(g.uniform(-5, 80)), g.uniform(.6, 1.35); E.append(((math.cos(ta) * l, g.uniform(-.25, .3), math.sin(ta) * l), g.uniform(.006, .011), 0))
        P = R(putar, "Z").to_3x3(); s.d = [(P @ V(v), r, d) for v, r, d in E]; s.e = [s.mb.elements.new() for _ in E]
    def atur(s, asal, u, jatuh=0.0, lantai=.03):
        """u: 0 baru keluar, 1 bentuk penuh. jatuh: detik sejak waktu bergerak lagi (tetes jatuh sampai lantai)."""
        s.o.hide_render = u <= 0 or jatuh > .75
        for e, (v, r, d) in zip(s.e, s.d):
            x = max(0, u - d); p = V(asal) + v * x * .56 + V((0, 0, -.105 * x * x)); rr = r * 2.0 * min(1, x * 9 + .2)
            if jatuh: p += v * jatuh * .5 + V((0, 0, -4.9 * jatuh * jatuh)); rr *= 1 if p.z > lantai else max(.02, 1 - 5 * (jatuh - .2)); p.z = max(p.z, lantai)
            e.co, e.radius = p, max(.001, rr)


class Jam:
    """Jam dinding dengan jarum detik yang berdetak menurut waktu dunia."""
    def __init__(s, M, r=.21):
        s.g = g = kosong("jam"); g.matrix_world = M @ Matrix.Scale(r / .19, 4); HT = bahan("jarum", "#22252B", .5)
        tabung((0, 0, -.02), (0, 0, .03), .19, bahan("bingkai-jam", "#E5483A", .3, Coat_Weight=.6), g, 56); tabung((0, 0, .03), (0, 0, .034), .165, bahan("muka-jam", "#FFFDF6", .6), g, 56, 0)
        for i in range(12): a = i * PI / 6; kotak((.14 * math.sin(a), .14 * math.cos(a), .038), (.011, .034 if i % 3 == 0 else .018, .006), HT, rot=-30 * i, induk=g, tumpul=0)
        s.j = [kosong("j", g) for _ in range(3)]
        for q, (w, l, z, m) in zip(s.j, ((.016, .095, .045, HT), (.012, .13, .050, HT), (.006, .155, .056, bahan("detik", "#E5382C", .4)))): kotak((0, l * .42, z), (w, l, .006), m, induk=q, tumpul=0)
        tabung((0, 0, .04), (0, 0, .062), .011, bahan("detik", "#E5382C", .4), g, 20, 0)
    def atur(s, w, getar=0.0, jam=6, menit=48):
        d = math.floor(w) + halus(0, .10, w % 1); s.j[2].rotation_euler.z = -math.radians(6 * (d + 41) + getar); s.j[1].rotation_euler.z = -math.radians(menit * 6 + w * .1); s.j[0].rotation_euler.z = -math.radians(jam * 30 + menit * .5)


def bingkai(p, w, h, warna, rot=0, isi=0):
    """Gambar berbingkai di dinding: bukit, matahari, atau ikan sederhana."""
    g = kosong("bingkai"); g.matrix_world = T(p) @ R(rot, "Z") @ R(90, "X"); kotak((0, 0, 0), (w + .06, h + .06, .03), bahan("bingkai-k", "#8A5A35", .5), induk=g); kotak((0, 0, .017), (w, h, .006), bahan("kertas" + warna, warna, .8), induk=g, tumpul=0)
    a, b = (("#F2A541", "#3E8F87"), ("#E9604F", "#2F5F9E"), ("#FFFDF6", "#E9857B"))[isi % 3]
    tabung((w * .16, h * .16, .021), (w * .16, h * .16, .023), min(w, h) * .19, bahan("g" + a, a, .8), g, 32, 0)
    for x, r in ((-.2, .30), (.16, .24)): o = tabung((x * w, -h * .5, .0235 + r * .004), (x * w, -h * .5, .0245 + r * .004), min(w, h) * (r + .16), bahan("g" + b, b, .8), g, 32, 0); o.scale = (1, 1, 1)
    kotak((0, -h * .5 - .045, .02), (w * 1.0, .09, .02), bahan("bingkai-k", "#8A5A35", .5), induk=g, tumpul=0)


LANTAI, KARPET = .009, .021


def ruang(beku_=False):
    """Dapur pagi. Kembalikan fungsi latar(w, v)."""
    langit_foto("polyhaven:garden_nook", .9, 200, "1k")
    for p, u in (((1.98, -1.5, 1.4), (.06, 7, 3)), ((-1.98, -3.4, 1.4), (.06, 3, 3))): kotak(p, u, bahan("dinding-krem", "#F7EBD3", .9), tumpul=0).name = "dinding"
    d = muat("grab3d:kitchen", tinggi=2.95); d.location.z = -.211
    for o in d.children: o.name = "ruang_" + o.name
    kotak((0, -1.2, -.022), (9, 9, .03), bahan("lantai-ubin", "#F3EFE4", .16, Coat_Weight=.5)).name = "lantai"
    A, B = bahan("ubin-a", "#5FB3AE", .14, "#57A9A4", 3, Coat_Weight=.6), bahan("ubin-b", "#F6F1E4", .14, "#EDE6D6", 3, Coat_Weight=.6); r = {0: Rakit(), 1: Rakit()}; u = .42
    for i in range(-9, 9):
        for j in range(-12, 5): x, y, g = i * u, j * u, .006; r[(i + j) % 2].tambah([(x + g, y + g, .008), (x + u - g, y + g, .008), (x + u - g, y + u - g, .008), (x + g, y + u - g, .008)], [(0, 1, 2, 3)], (1, 1, 1))
    for k, m in ((0, A), (1, B)): r[k].jadi("ubin", [m], mulus=False)
    PL = bahan("plafon", "#FBF6EA", .9); kotak((0, -1, 2.86), (8, 8, .06), PL, tumpul=0).visible_shadow = False
    KY = bahan("balok", "#D9AE78", .6, "#C4935B", 4, .08, (1, 9, 9))
    for y in (1.2, .1, -1.0): o = kotak((0, y, 2.74), (7, .16, .18), KY); o.visible_shadow = False
    P = lambda a, l, **k: (lambda o: (setattr(o, "location", l), o)[1])(muat(a, **k))
    kotak((-.02, -.55, .013), (1.5, .95, .012), bahan_foto("polyhaven:quatrefoil_jacquard_fabric", .5, warna="#E9A23B", campur=.55), tumpul=.005).name = "karpet"
    tn = [P("polyhaven:potted_plant_02", (-.95, 1.52, .84), tinggi=.52), P("polyhaven:potted_plant_04", (.28, 1.62, 1.47), tinggi=.2)]
    lamp = P("polyhaven:modern_ceiling_lamp_01", (.55, -.35, 2.02), tinggi=.8)
    bingkai((1.94, -.9, 1.62), .42, .52, "#BFE3EE", -90, 0); bingkai((1.94, -1.6, 1.78), .34, .34, "#F6D9A8", -90, 1); bingkai((1.94, -1.62, 1.28), .30, .38, "#D9EBD0", -90, 2); bingkai((1.94, -.2, 1.7), .3, .4, "#F9D7CF", -90, 1)
    jam = Jam(T((.18, 1.775, 2.36)) @ R(90, "X"), .19)
    matahari(5.0, "#FFE2B4", (56, 0, -46), 1.2)
    for x in (-.62, 0, .62): o = kotak((-3.9 + x * .7, -3.4 - x * .7, 3.0), (.07, .07, 3.0), PL, rot=45); o.visible_camera = False
    o = kotak((-3.9, -3.4, 2.9), (1.8, .07, .07), PL, rot=-45); o.visible_camera = False
    lampu((-2.2, -2.9, 2.5), (0, 0, 1), 105, 3.2, "#FFF3E2"); lampu((2.4, -1.8, 2.3), (0, .2, 1), 46, 2.6, "#D6EAFF"); lampu((.3, 1.45, 2.4), (0, -.1, 1.1), 42, 1.6, "#FFF6E4")
    bpy.context.scene["terang"] = .55
    db, uap = Debu(((-1.6, -.75, .5), (1.6, 1.2, 2.5)), 60, .0026, kuat=1.3), Asap((.80, 1.40, 1.12), .55, .035, 3, .22)
    def latar(w, v=0.0, getar=0.0):
        db.perbarui(w); uap.perbarui(w); jam.atur(w, getar)
        for i, g in enumerate(tn): g.rotation_euler = (.025 * math.sin(w * 1.3 + i), .03 * math.sin(w * 1.1 + 2 * i), 0)
        lamp.rotation_euler = (.02 * math.sin(w * 1.5), .03 * math.sin(w * 1.2), 0)
    latar.jam = jam
    return latar


# ------------------------------------------------------------ kota
def rumah_hero(x, y):
    """Muka rumah tokoh: pintunya hijau seperti pintu dapur, dan terbuka."""
    g = kosong("rumah"); g.matrix_world = T((x, y, 0)) @ R(90, "Z"); K = lambda p, s, m, **k: kotak(p, s, m, induk=g, **k)
    M, PT = bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna="#F4C95D", campur=.75), bahan("lis-putih", "#FFFBF0", .6)
    K((-1.45, 1.5, 1.6), (1.9, 3, 3.2), M); K((1.45, 1.5, 1.6), (1.9, 3, 3.2), M); K((0, 1.5, 2.75), (1.0, 3, .9), M); K((0, 2.9, 1.2), (1.0, .1, 2.4), bahan("gelap-dalam", "#6B4A35", .9))
    K((0, 1.5, 3.28), (5.0, 3.3, .16), PT); K((0, -.35, 2.52), (1.7, .9, .08), bahan("atap-kecil", "#D9573F", .6), rot=12, sumbu="X")
    for s in (-1, 1): K((s * .53, -.02, 1.15), (.08, .12, 2.34), PT); K((s * 1.5, -.03, 1.45), (.95, .08, 1.05), PT); K((s * 1.5, -.07, 1.45), (.80, .05, .90), bahan("kaca-biru", "#8FD0EE", .08, Coat_Weight=.8)); K((s * 1.5, -.10, 1.45), (.05, .05, .9), PT); K((s * 1.5, -.16, .86), (1.05, .26, .16), bahan("pot-kayu", "#A8673B", .7))
    for s in (-1, 1):
        for i in range(7): o = bola((s * 1.5 + (i - 3) * .14, -.17, .99 + .03 * (i % 2)), .075, bahan(("bunga-a", "bunga-b")[i % 2], ("#EE6C7B", "#7CC16A")[i % 2], .7), induk=g, seg=14)
    p = kosong("pintu", g); p.matrix_basis = T((-.49, .0, 0)) @ R(100, "Z"); kotak((.48, 0, 1.13), (.94, .06, 2.2), bahan("pintu-hijau", "#57B894", .4), induk=p); bola((.86, -.06, 1.05), .035, bahan("gagang-emas", "#E9B949", .25, Metallic=.8), induk=p)
    K((0, -.42, .04), (1.3, .7, .18), bahan("teras", "#D8CDBB", .8)); kotak((0, -.45, .137), (.8, .42, .02), bahan("keset", "#8A5A35", .95), induk=g)
    return g


def kota(jauh=True, hujan_=1500, benih=4, pohon=True):
    """Jalan kota pagi hari yang ramai. Jalannya memanjang ke +Y; trotoar setinggi 0,11 m."""
    langit_foto("polyhaven:kloofendal_48d_partly_cloudy_puresky", .85, 200, "2k")
    AS, BT = bahan_foto("polyhaven:asphalt_02", 2.6, warna="#7F8892", campur=.35), bahan_foto("polyhaven:brick_pavement_02", 1.8, warna="#E3C9A8", campur=.45)
    kotak((0, 12, -.05), (5.2, 60, .1), AS, tumpul=0).name = "aspal"
    for s in (-1, 1): kotak((s * 4.6, 12, .03), (3.8, 60, .16), BT, tumpul=.02).name = "trotoar"; kotak((s * 2.62, 12, .035), (.16, 60, .17), bahan("kerb", "#F4EFE2", .7), tumpul=.02).name = "tepi_trotoar"
    kotak((0, 12, -.12), (70, 80, .1), bahan("tanah", "#A9C77F", .9), tumpul=0).name = "tanah"
    MK = bahan("marka", "#FBF8EE", .6)
    for i in range(18): kotak((0, -10 + i * 2.6, .003), (.13, 1.25, .010), MK, tumpul=0).name = "marka"
    for i in range(7): kotak((-2.1 + i * .7, 9.0, .009), (.38, 2.2, .010), MK, tumpul=0).name = "zebra"
    def deret(sisi, y, isi):
        for a, t in isi:
            o = muat("grab3d:" + a, tinggi=t, putar=90 * sisi); lx, ly, _ = o["ukuran"]; o.location = (-sisi * (4.35 + lx / 2), y + ly / 2, .09); y += ly + .25
            for c in o.children: c.name = "gedung_" + c.name
        return y
    rumah_hero(-4.5, -2.6)
    deret(1, .15, [("flower-shop", 5.2), ("cafe-building", 5.8), ("noodle-shop-front", 6.0), ("corner-shop", 7.2), ("mixed-use-building", 9)]); deret(1, -11.0, [("cafe-building", 5.4)])
    deret(-1, -9.5, [("mixed-use-building", 8.2), ("konbini-shop-front", 4.4), ("corner-shop", 7.4), ("flower-shop", 5.6), ("apartment-building", 10), ("cafe-building", 6.4)])
    o = muat("grab3d:apartment-building", tinggi=12); o.location = (0, 36, 0); o = muat("grab3d:apartment-building", tinggi=11, putar=180); o.location = (1, -19, 0); o = muat("grab3d:mixed-use-building", tinggi=9, putar=180); o.location = (-9.5, -18, 0); o = muat("grab3d:mixed-use-building", tinggi=9); o.location = (-10, 38, 0); o = muat("grab3d:mixed-use-building", tinggi=10); o.location = (11, 38, 0)
    def taruh(a, p, putar=0, nm="benda", **k):
        o = muat(a, putar=putar, **k); o.location = p
        for c in o.children: c.name = nm + "_" + c.name
        return o
    if pohon:
        for y in (1.2, 7.4, 13.6, 20): taruh("grab3d:bush", (3.15, y, .08), y * 40, "pohon", tinggi=2.9)
        for y in (4.2, 11.6, 18): taruh("grab3d:bush", (-3.5, y, .08), y * 60, "pohon", tinggi=2.3)
    for y in (-1.2, 5.8, 13): taruh("polyhaven:street_lamp_01", (2.95, y, .11), 0, "tiang", tinggi=3.6)
    taruh("grab3d:traffic-light", (-2.95, 7.6, .11), 0, "tiang", tinggi=2.6); taruh("grab3d:fire-hydrant", (2.98, 3.2, .11), -90, "hidran", tinggi=.62)
    taruh("grab3d:1960s-compact-car", (1.35, 7.2, .008), 0, "mobil", tinggi=1.25); taruh("grab3d:food-truck", (1.45, 15.5, .008), 0, "mobil", tinggi=2.3); taruh("grab3d:1960s-compact-car", (-1.35, 19, .008), 180, "mobil", tinggi=1.25)
    taruh("grab3d:motorcycle", (-1.25, 11.8, .008), 180, "motor", tinggi=1.0); taruh("grab3d:bicycle", (-3.35, 2.9, .11), 75, "sepeda", tinggi=.95)
    taruh("grab3d:street-snack-cart", (3.45, -.2, .11), -90, "gerobak", tinggi=2.05)
    matahari(4.6, "#FFEBC8", (52, 0, 40), 1.4); lampu((-3, -5, 4), (0, 3, 1), 90, 4, "#E2F0FF")
    bpy.context.scene["terang"] = .30
    return taruh


BJ = lambda n, w, k=.8: bahan("kain-" + n, w, k)


def warga(nama, **k):
    """Delapan warga, belum dibekukan."""
    P = dict(
        kantor=dict(baju=BJ("putih", "#F4F6FA"), celana=BJ("abu", "#3B4658"), rambut="#241A17", gaya_rambut="pendek", alas="#3A2A22", tangan="#D9A982", kulit="#EFC9A4"),
        ibu=dict(gaya_rambut="jilbab", kain="#E9857B", baju=BJ("dadu", "#F6D3C8"), celana=BJ("ungu", "#7A4E6E"), alas="#F2C14E", tangan="#D9A982", kerah=False),
        anak=dict(gaya_rambut="topi", kain="#2F7FD1", skala=.78, baju=bahan_pola("kaus-anak", "#F2C14E", "#FFF6E0", .07, .4), celana=BJ("denim", "#3A5C8C"), alas="#58B08A", tangan="#D9A982", kerah=False),
        pedagang=dict(gaya_rambut="topi", kain="#D9573F", baju=bahan_pola("kaus-dagang", "#58B08A", "#EAF6EE", .08, .22), celana=BJ("coklat", "#6B4A35"), alas="#3A2A22", tangan="#C98F63", kulit="#DDAE82", kerah=False),
        gadis=dict(gaya_rambut="kuncir", rambut="#5A3420", baju=BJ("toska", "#48B4A8"), celana=BJ("krem", "#F1EDE2"), alas="#E9604F", tangan="#D9A982", kerah=False),
        kakek=dict(gaya_rambut="pendek", rambut="#E9E6E0", baju=bahan_pola("batik", "#9C5B32", "#F2D6A2", .05, .5, "titik"), celana=BJ("abu2", "#5C6470"), alas="#6B4A35", tangan="#C98F63", kulit="#E3B98F"),
        pelari=dict(gaya_rambut="pendek", rambut="#2A1C16", baju=BJ("jingga", "#F28A3C"), celana=BJ("hitam", "#2B2F3A"), alas="#4C9BD6", tangan="#D9A982", kerah=False),
        ibu2=dict(gaya_rambut="jilbab", kain="#4E86C6", baju=BJ("langit", "#BFD9F2"), celana=BJ("navy", "#2F3B66"), alas="#E9857B", tangan="#D9A982", kerah=False))
    return TokohBulat(nama, **{**P[nama.split("-")[0]], **k})


def payung(M, warna="#F2C14E"):
    g = kosong("payung"); g.matrix_world = M; n, L = 8, []; bm = bmesh.new(); c = bm.verts.new((0, 0, .30)); br = []
    for q in (.35, .7, 1.0): br.append([bm.verts.new((.62 * q * (1 - .06 * abs(math.sin(i * PI / 6))) * math.cos(i * PI / 24), .62 * q * (1 - .06 * abs(math.sin(i * PI / 6))) * math.sin(i * PI / 24), .30 - .26 * q ** 2)) for i in range(48)])
    for i in range(48): bm.faces.new((c, br[0][i], br[0][(i + 1) % 48]))
    for a, b in zip(br, br[1:]):
        for i in range(48): bm.faces.new((a[i], b[i], b[(i + 1) % 48], a[(i + 1) % 48]))
    dari_bm("payung_kain", bm, bahan("payung" + warna, warna, .5, Subsurface_Weight=.1), induk=g); tabung((0, 0, -.62), (0, 0, .36), .011, bahan("logam", "#C9CED4", .25, Metallic=1.0), g, 12).name = "payung_batang"
    return g


def patung_kota(taruh):
    """Warga yang membeku di tengah kegiatannya. Kembalikan daftar (nama, mesh, matriks)."""
    H = []
    def jadi(o, M=None):
        bpy.context.view_layer.update(); A = o.A.copy(); m = beku(o); H.append((o.nama, m, A)); patung(m, A, "warga_" + o.nama); return A
    global KANTOR
    o = warga("kantor"); berjalan(o, (-1.0, 3.2, .008), 172, .20, 2.6, panjang=.24, wajah="ngeri", kanan=T((-1.0, 3.2, 0)) @ R(172, "Z") @ V((-.32, -.05, .52))); KANTOR = (o, o.MK.copy()); A = jadi(o); g = kosong("tas"); g.matrix_world = A @ T((-.33, -.05, .36)) @ R(14, "X"); kotak((0, 0, 0), (.09, .36, .25), bahan("tas", "#7A4A2A", .5), induk=g).name = "tas_isi"; cincin((0, 0, .14), .05, .010, bahan("tas", "#7A4A2A"), g, (1, 0, 0))
    o = warga("ibu"); P = T((-3.55, 1.0, .11)) @ R(12, "Z"); berjalan(o, P.translation, 12, .1, .8, wajah="senyum", kanan=P @ V((-.20, -.27, .98))); jadi(o); payung(P @ T((-.20, -.29, 1.62)) @ R(5, "Y"))
    o = warga("anak"); P = T((.55, 3.4, .42)) @ R(-25, "Z"); o.atur(P.translation, -25, wajah="tawa", kiri=P @ V((.30, -.16, 1.10)), kanan=P @ V((-.14, -.24, 1.16)), kaki_kiri=(0, .16, .10), kaki_kanan=(.02, -.12, .16), kepala=(-10, 0, 0)); jadi(o); b = bola(P @ V((.12, -.34, 1.42)), .13, bahan("bola", "#E5382C", .3, Coat_Weight=.6)); b.name = "bola_main"; cincin(b.location, .131, .012, bahan("putih-k", "#FFFDF6", .5), normal=(.4, .2, 1))
    o = warga("pedagang"); P = T((3.75, -1.15, .11)) @ R(-160, "Z"); o.atur(P.translation, -160, miring=6, wajah="senyum", kiri=P @ V((.20, -.34, .86)), kanan=P @ V((-.18, -.36, .84))); jadi(o)
    o = warga("gadis"); P = T((3.35, 4.7, .11)) @ R(-35, "Z"); o.atur(P.translation, -35, wajah="tawa", kanan=P @ V((-.22, -.36, 1.10)), samping=3, kepala=(0, 0, 8)); jadi(o); kotak(P @ V((-.22, -.40, 1.17)), (.085, .012, .16), bahan("hp-warga", "#2B2B30", .3), rot=-35).name = "hp_warga"
    o = warga("kakek"); P = T((-3.4, 6.2, .11)) @ R(25, "Z"); berjalan(o, P.translation, 25, .3, 1.4, .5, panjang=.12, wajah="datar", kanan=P @ V((-.27, -.24, .62))); jadi(o); tabung(P @ V((-.28, -.27, .01)), P @ V((-.27, -.25, .66)), .014, bahan("tongkat", "#7A4A2A", .5)).name = "tongkat"
    o = warga("pelari"); berjalan(o, (.4, 11.2, .06), -12, .02, 3, panjang=.26, wajah="senyum"); jadi(o)
    o = warga("ibu2"); berjalan(o, (-1.6, 9.0, .009), 88, .35, 1, wajah="datar"); jadi(o)
    return H


class Hujan:
    """Tetes hujan yang menggantung. `sibak` menggeser tetes yang kena badan; `perbarui(w)` menjatuhkannya."""
    def __init__(s, kotak_=((-3.4, -4.5, .15), (3.4, 11, 4.4)), n=1500, benih=4, r=.0105, hindar=()):
        m = bahan("air-hujan", "#D9F1FF", .0, Transmission_Weight=.92, IOR=1.45, Emission_Color="#8FD3FF", Emission_Strength=.16, Coat_Weight=1.0)
        me = kapsul((0, 0, -50), (0, 0, -49.945), r, r * .35, m, 1, None, 12).data; g = np.random.default_rng(benih); s.a, s.b = np.array(kotak_[0], float), np.array(kotak_[1], float)
        s.p = g.uniform(s.a, s.b, (n, 3))
        for x, y, z, j in hindar: s.p[(np.hypot(s.p[:, 0] - x, s.p[:, 1] - y) < j) & (s.p[:, 2] < z)] = (0, 0, -9)  # jangan ada tetes di dalam badan patung
        s.k = g.uniform(.7, 1.45, n); s.o = [kembar(me, "hujan") for _ in range(n)]
        for o in s.o: o.visible_shadow = False
        for o, p, k in zip(s.o, s.p, s.k): o.matrix_world = T(p) @ Matrix.Scale(k, 4)
        s.lama, s.kam = set(), None
    def sibak(s, titik):
        """titik: [(x, y, zmaks, jari)] tegak, atau [(x, y, z, jari, 'bola')]."""
        titik = [*titik, (*s.kam.o.matrix_world.translation, .55, "b")] if s.kam else titik  # tetes tidak boleh menempel di lensa
        q = s.p.copy(); kena = np.zeros(len(q), bool)
        for t in titik:
            d = q - np.array(t[:3]) if len(t) > 4 else np.concatenate([q[:, :2] - np.array(t[:2]), np.zeros((len(q), 1))], 1); l = np.linalg.norm(d, axis=1) + 1e-6
            k = (l < t[3]) & (True if len(t) > 4 else q[:, 2] < t[2]); q[k] += (d / l[:, None] * (t[3] - l)[:, None])[k]; kena |= k
        k = set(np.nonzero(kena)[0].tolist())
        for i in k | s.lama: s.o[i].matrix_world = T(q[i]) @ Matrix.Scale(s.k[i], 4)
        s.lama = k
    def perbarui(s, w, laju=5.0):
        z = s.a[2] + (s.p[:, 2] - s.a[2] - laju * w) % (s.b[2] - s.a[2])
        if s.kam: c = np.array(s.kam.o.matrix_world.translation); q = np.stack([s.p[:, 0], s.p[:, 1], z], 1) - c; z = np.where((q ** 2).sum(1) < .9 ** 2, -9, z)  # tidak menempel di lensa
        for o, p, zz, k in zip(s.o, s.p, z.tolist(), s.k): o.matrix_world = T((p[0], p[1], zz)) @ Matrix.Diagonal((k, k, k * 2.4, 1))


# ------------------------------------------------------------ molekul dan foton
def _tepi_bola(r, seg=18):
    me = bpy.data.meshes.new("molekul_tepi"); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg * 2 // 3, radius=r); bm.to_mesh(me); bm.free(); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    from tokoh_bulat import _garis
    me.materials.append(_garis()); return me


class Butir:
    """Banyak bola kecil bergaris tepi. pasang=True: molekul udara dua atom (O2)."""
    def __init__(s, n, r=.03, warna="#4FC3F0", pasang=True, nyala=0.0, tepi=1.16, nama="molekul"):
        m = bahan(nama + warna, warna, .25, Coat_Weight=.6, **(dict(Emission_Color=warna, Emission_Strength=nyala) if nyala else {}))
        a = bola((0, 0, -60), r, m, seg=20); b = _tepi_bola(r * tepi); s.o = []; s.m = m; bpy.data.objects.remove(a) if False else None; a.hide_render = True; a.name = nama + "_asal"
        for i in range(n):
            g = []
            for k in ((-1, 1) if pasang else (0,)):
                for j, me in enumerate((a.data, b)):
                    o = kembar(me, nama); o.visible_shadow = j == 0
                    if j: o["tepi"] = True
                    g.append((o, T((k * r * .78, 0, 0))))
            s.o.append(g)
    def atur(s, i, p, putar=(0, 0, 0), skala=1.0):
        skala = float(skala); M = T(p) @ R(putar[0], "Z") @ R(putar[1], "Y") @ Matrix.Scale(max(skala, 1e-4), 4)
        for o, L in s.o[i]: o.matrix_world = M @ L; o.hide_render = bool(skala < .01)


def gelembung(nama="gelembung", warna="#BDEBFF"):
    """Bola udara tembus pandang: tengahnya bening, tepinya terlihat."""
    m = bpy.data.materials.new(nama); m.use_nodes = True if not m.node_tree else m.use_nodes; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new
    o, e, t, x, f, p = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader"), N("ShaderNodeLayerWeight"), N("ShaderNodeMath")
    e.inputs[0].default_value, e.inputs[1].default_value = (*hx(warna), 1), 1.1; f.inputs[0].default_value = .35; p.operation = "MULTIPLY"; p.inputs[1].default_value = .75; p.use_clamp = True
    L = nt.links.new; L(f.outputs["Facing"], p.inputs[0]); L(p.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"
    b = bola((0, 0, 0), 1.0, m, seg=48); b.visible_shadow = False; b.name = nama
    return b

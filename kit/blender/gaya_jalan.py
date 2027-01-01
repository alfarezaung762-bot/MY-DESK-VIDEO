"""Cara berjalan untuk TokohBulat (3D Real Setup 1): maju, mundur, menyamping, menanjak, menurun, mengendap, lelah, dan lari.

    from gaya_jalan import Langkah
    J = Langkah("mundur")                                  # satu objek per tokoh dan gaya
    p = titik_awal + J.arah(arah) * jarak                  # letak tokoh sesudah menempuh `jarak` meter
    J.atur(o, p, arah, jarak, wajah="ngeri")               # kaki, badan, dan tangan mengikuti jarak

Kuncinya: pose dihitung dari JARAK yang ditempuh, bukan dari waktu. Jadi telapak yang menapak diam di tanah,
berapa pun lajunya, dan tokoh yang berhenti otomatis berhenti melangkah.
arah = ke mana tokoh MENGHADAP. Mundur dan menyamping bergerak ke arah lain tanpa memutar badan.
"""
import math

from dasar import PI, R, T, V
from mathutils import Matrix

# gerak: arah tempuh lokal (derajat dari depan, + ke kiri tokoh). L: panjang jangkauan satu telapak (m). h: tinggi angkat.
# napak: bagian siklus saat telapak menempel. condong: + ke depan. ayun: kuat ayunan tangan. pantul: naik turun badan.
GAYA = {
    "maju": dict(gerak=0, L=.36, h=.085, napak=.58, condong=4, ayun=1.0, pantul=.016),
    "mundur": dict(gerak=180, L=.22, h=.060, napak=.64, condong=-7, ayun=.35, pantul=.010, tangan="jaga", kepala=(4, 38, 0)),
    "samping_kiri": dict(gerak=90, L=.20, h=.060, napak=.62, condong=5, ayun=.0, pantul=.012, tangan="lebar", kepala=(2, 34, 0), jongkok=.030),
    "samping_kanan": dict(gerak=-90, L=.20, h=.060, napak=.62, condong=5, ayun=.0, pantul=.012, tangan="lebar", kepala=(2, -34, 0), jongkok=.030),
    "menanjak": dict(gerak=0, L=.28, h=.150, napak=.66, condong=17, ayun=.8, pantul=.024, kepala=(-12, 0, 0), jongkok=.015),
    "menurun": dict(gerak=0, L=.24, h=.075, napak=.66, condong=-8, ayun=.5, pantul=.022, tangan="jaga", kepala=(16, 0, 0), jongkok=.040),
    "mengendap": dict(gerak=0, L=.26, h=.150, napak=.70, condong=19, ayun=.0, pantul=.006, tangan="cakar", kepala=(-15, 0, 0), jongkok=.070),
    "lelah": dict(gerak=0, L=.20, h=.028, napak=.70, condong=20, ayun=.30, pantul=.012, tangan="lunglai", kepala=(20, 0, 7), jongkok=.020),
    "lari": dict(gerak=0, L=.52, h=.170, napak=.42, condong=14, ayun=1.7, pantul=.055, tangan="lari"),
}


class Langkah:
    def __init__(s, gaya="maju", ukuran=1.0): s.nama, s.g, s.k = gaya, GAYA[gaya], ukuran; s.putaran = s.g["L"] / s.g["napak"] * ukuran  # meter per satu putaran (dua langkah)

    def arah(s, hadap):
        """Vektor satuan ke mana tubuh bergerak kalau tokoh menghadap `hadap` derajat."""
        return R(hadap + s.g["gerak"], "Z") @ V((0, -1, 0))

    def pas(s, jarak, skala=1.0):
        """Bulatkan `jarak` ke tempat berhenti terdekat: satu telapak tepat di bawah pinggul, telapak lain sedang lewat. Dengan begitu kaki tidak meluncur saat berhenti:

            L = J.pas(1.5); jarak = L * halus(mulai, akhir, v); J.atur(o, p, arah, jarak, berhenti=halus(akhir - .15, akhir + .05, v))"""
        p = s.putaran * skala; n = s.g["napak"] / 2; return (round((jarak / p - n) * 2) / 2 + n) * p

    def kaki(s, f):
        """Letak satu telapak terhadap pinggul pada fase f (0-1): menempel dulu, lalu terangkat dan melangkah."""
        g = s.g; f %= 1.0; n = g["napak"]; a = math.radians(g["gerak"]); d = V((math.sin(a), -math.cos(a), 0)); L = g["L"]
        if f < n: return d * (L * (.5 - f / n)), 0.0, 0.0
        u = (f - n) / (1 - n); h = u * u * (3 - 2 * u); return d * (L * (h - .5)), g["h"] * math.sin(PI * u) ** .85, math.sin(PI * u)

    def atur(s, o, lok, hadap, jarak, fase=0.0, kiri=None, kanan=None, kepala=None, naik=0.0, berhenti=0.0, tangan_ke=None, **k):
        """kiri dan kanan boleh diisi titik dunia sendiri. Mengembalikan matriks badan.

        berhenti 0-1: kaki, condong, dan pantulan kembali ke sikap berdiri. Isi 0 -> 1 sebelum berganti ke o.atur (dan 1 -> 0 saat mulai jalan),
        supaya telapak tidak melompat. tangan_ke = (kiri, kanan) titik lokal: tangan ikut bergeser ke sana sebesar `berhenti`."""
        g = s.g; f = jarak / (s.putaran * o.skala) + fase; A, za, _ = s.kaki(f); B, zb, _ = s.kaki(f + .5); w = 2 * PI * f; h1 = 1 - berhenti; A, B, za, zb = A * h1, B * h1, za * h1, zb * h1; turun = g.get("jongkok", 0) * h1 + max(.442 - z - math.sqrt(max(0, .442 ** 2 - q.x ** 2 - q.y ** 2)) for q, z in ((A, za), (B, zb))); pt = g["pantul"] * abs(math.cos(w)) if s.nama != "lari" else g["pantul"] * abs(math.sin(w + .6)); pt *= h1
        p = V(lok) + V((0, 0, pt * o.skala + naik)); M = T(p) @ R(hadap, "Z") @ Matrix.Scale(o.skala, 4); y = math.sin(w - .5) * g["ayun"]; tg = g.get("tangan"); gt = .012 * math.sin(w * 2)
        if tg == "lebar": a, b = V((.43, -.12, .80 + gt)), V((-.43, -.12, .80 - gt))
        elif tg == "jaga": a, b = V((.35, -.20 + .05 * y, .72 + gt)), V((-.35, -.20 - .05 * y, .72 - gt))
        elif tg == "cakar": a, b = V((.17, -.40, .84 + .02 * math.sin(w))), V((-.17, -.40, .84 - .02 * math.sin(w)))
        elif tg == "lunglai": a, b = V((.22, -.24 + .06 * y, .42)), V((-.22, -.24 - .06 * y, .42))
        elif tg == "lari": a, b = V((.31, -.12 + .17 * y, .72 - .07 * y)), V((-.31, -.12 - .17 * y, .72 + .07 * y))
        else: a, b = V((.27, .17 * y, .60 + .05 * abs(y))), V((-.27, -.17 * y, .60 + .05 * abs(y)))
        if tangan_ke: a, b = a.lerp(V(tangan_ke[0]), berhenti), b.lerp(V(tangan_ke[1]), berhenti)
        kp = kepala if kepala is not None else tuple(q + e for q, e in zip(g.get("kepala", (0, 0, 0)), (1.5 * math.sin(2 * w), 0, 0)))
        if kepala is None and berhenti: kp = tuple(q * h1 for q in kp)
        o.atur(p, hadap, miring=g["condong"] * h1 + k.pop("miring", 0), samping=k.pop("samping", 0) + h1 * (2.2 * math.sin(w) if g["gerak"] in (0, 180) else 4 * math.copysign(1, g["gerak"])), jongkok=turun + k.pop("jongkok", 0), kepala=kp, kiri=kiri if kiri is not None else M @ a, kanan=kanan if kanan is not None else M @ b, kaki_kiri=(A.x, A.y, za), kaki_kanan=(B.x, B.y, zb), genggam=k.pop("genggam", .3), **k); return M

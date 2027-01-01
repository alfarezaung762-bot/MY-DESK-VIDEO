"""Tangan yang menunjuk, mengacung, menghitung, dan mencolek untuk TokohBulat (3D Real Setup 1).

    from tangan import Isyarat, ISYARAT
    S = Isyarat("tunjuk_depan")
    o.atur(..., **S.pose(P, u))            # P: matriks badan (letak dan arah tokoh), u: 0 santai sampai 1 penuh
    o.atur(..., **tunjuk(P, "kanan", titik_dunia, u))      # telunjuk mengarah ke benda mana pun

Tangan bawaannya bulatan polos. Jari HANYA keluar saat menunjuk atau menghitung, lalu masuk lagi (pilihan pemilik).
Jari tumbuh searah lengan bawah. Jadi ke mana jari menunjuk ditentukan oleh letak TANGAN terhadap BAHU, bukan oleh putaran tangan.
"""
from dasar import V, halus

SANTAI = {"kiri": (.30, -.14, .60), "kanan": (-.30, -.14, .60)}
# letak tangan lokal (x + = kiri tokoh, y - = depan, z tinggi), genggam: 1 bulat, 2 telunjuk, 3 dua jari, 4 tiga jari; siku: arah siku
ISYARAT = {
    "tunjuk_atas": dict(kanan=(-.41, -.12, 1.17), jari=(1, 2), siku=(.2, .3, -1.0), pakai="langit, ide, 'tunggu dulu'"),
    "tunjuk_depan": dict(kanan=(-.23, -.46, .80), jari=(1, 2), siku=(.6, .0, .8), pakai="menunjuk penonton di kata 'kamu'"),
    "tunjuk_samping": dict(kanan=(-.60, -.14, .84), jari=(1, 2), siku=(.1, 1.0, .1), pakai="benda di sebelahnya"),
    "tunjuk_bawah": dict(kanan=(-.40, -.20, .46), jari=(1, 2), siku=(.6, 1.0, .2), pakai="kaki, jejak, benda di tanah"),
    "acung_satu": dict(kanan=(-.44, -.22, .98), jari=(1, 2), siku=(.3, .1, -1.0), pakai="hitungan satu"),
    "acung_dua": dict(kanan=(-.44, -.22, .98), jari=(1, 3), siku=(.3, .1, -1.0), pakai="hitungan dua"),
    "acung_tiga": dict(kanan=(-.44, -.22, .98), jari=(1, 4), siku=(.3, .1, -1.0), pakai="hitungan tiga, tiga tiupan peluit"),
    "tunjuk_diri": dict(kanan=(-.03, -.24, .74), jari=(1, 2), siku=(1.0, -.1, -.1), pakai="'aku?', merasa bersalah"),
    "tunjuk_dua_arah": dict(kiri=(.60, -.14, .84), kanan=(-.60, -.14, .84), jari=(2, 2), siku=(.1, 1.0, .1), pakai="bingung memilih, jalan bercabang"),
}


class Isyarat:
    def __init__(s, nama): s.d = ISYARAT[nama]

    def pose(s, P, u=1.0):
        """Jari baru keluar sesudah tangan hampir sampai (u > 0,6), dan masuk dulu sebelum tangan turun."""
        h = {}; g = []
        for i, n in enumerate(("kiri", "kanan")): a, b = V(SANTAI[n]), V(s.d.get(n, SANTAI[n])); e = halus(0, .85, u); q = a.lerp(b, e); q.y -= .10 * e * (1 - e) * 4 * (n in s.d); h[n] = P @ q; g.append(.3 + (s.d["jari"][i] - .3) * halus(.60, 1.0, u) if s.d["jari"][i] > 1 else .3)
        return dict(**h, genggam=tuple(g), siku=s.d["siku"])


def tunjuk(P, sisi, sasaran, u=1.0, jauh=.485):
    """Arahkan telunjuk ke titik dunia. jauh: jarak tangan dari bahu (paling jauh 0,50)."""
    x = 1 if sisi == "kiri" else -1; k = P.to_scale().x; B = P @ V((.150 * x, 0, .800)); d = (V(sasaran) - B).normalized(); lain = "kanan" if sisi == "kiri" else "kiri"; e = halus(0, .85, u); g = .3 + 1.7 * halus(.60, 1.0, u); return {sisi: (P @ V(SANTAI[sisi])).lerp(B + d * jauh * k, e), lain: P @ V(SANTAI[lain]), "genggam": (g, .3) if sisi == "kiri" else (.3, g), "siku": (.5, .3, .8)}

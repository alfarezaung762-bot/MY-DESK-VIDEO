"""Adegan contoh. Ganti isinya; susunannya sama untuk semua adegan."""
from jalan import *                       # kampung. Gunung: from hutan import *. Kota dan dapur: from kota_siang import *. Malam: from tempat import *
from gaya_jalan import Langkah
AMAN = dict(boleh=[("telapak_tangan", "torso"), ("lengan", "torso")], abaikan=["debu", "asap", "lampu", "tali", "pohon", "kembang", "rumah", "gedung"])  # yang memang boleh bersentuhan


def contoh(T0=0.0, T1=4.0):
    """Tokoh utama berjalan di gang, disapa tetangga, lalu berhenti dan kaget melihat ke atas."""
    h = jalan(tebal=0); cuaca(h.ml, 0); o = hero(); w = orang("kebaya"); J = Langkah("maju"); L = J.pas(1.5); BR = Burung((-9, 16, 6.5), (4.2, .6, .1), 7); W0 = V((.85, 7.0, .035)); MW = T(W0) @ R(-6, "Z") @ Matrix.Scale(w.skala, 4)
    S = [(0.0, (26, 29), 4, (.55, -3.1, .75), (.35, -2.7, .80), (0, .6, .95), (0, .4, 1.0), lambda v: o.depan_muka(), (0, 0), "halus"),          # detik, lensa, bukaan, kamera, lihat, fokus, miring, cara
         (2.3, (33, 37), 2.8, (.05, -1.80, 1.12), (.02, -1.60, 1.13), (0, -.1, 1.13), (0, -.1, 1.14), lambda v: o.depan_muka(), (0, 4))]
    kam, potong, k = syuting(T0, T1, S, isi=6)

    def pada(t):
        v = round(t + T0, 5); jarak = L * halus(-.6, 2.0, v); kaget = halus(2.35, 2.5, v)               # semua dihitung dari waktu, tanpa ingatan dari frame sebelumnya
        J.atur(o, (0, L - .3 - jarak, .035), 0, jarak, berhenti=halus(1.85, 2.05, v), wajah=rupa(v, (0, "senyum"), (2.35, "kaget"), lama=.12), kepala=(-10 * kaget, 0, 0), kedip=kedip(v, .9, 1.7))
        w.atur(W0, -6, wajah="senyum", kepala=(0, 8 * math.sin(v), 0), kiri=MW @ V((.40, -.12, 1.09 + .05 * math.sin(v * 7))), genggam=.2, kedip=kedip(v, 1.3)); BR.perbarui(v); kam(v)
    pada.periksa = cek(T0, potong, [o, w], wajah=[(2.5, 3.9, o)], **AMAN); return pada, T1 - T0

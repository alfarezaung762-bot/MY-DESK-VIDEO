"""Lembar periksa: melihat tokoh, ikan, dan umpan tanpa adegan. Pakai seperti adegan.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from makhluk import *


def _studio():
    langit("#DCEBF3", "#F4F8FA", None, 0.9)
    matahari(3.6)
    kotak((0, 0, -0.55), (60, 60, 1), bahan("lantai", "#D7E3E6", 0.9), tumpul=0)


def ikan():
    _studio()
    k = Kamera(50)
    daftar = [Ikan(j, 1.0) for j in ("nila", "gabus", "kakap", "kerapu", "tuna", "teri")]

    def pada(t):
        for i, f in enumerate(daftar):
            f.taruh((0, 0, 2.75 - i * 0.52), (1, 0.0, 0))
            f.renang(t)
        k.lihat((0.25, -7.6, 1.6), (0, 0, 1.45))
    return pada, 2


def tokoh():
    _studio()
    k = Kamera(42)
    a = Tokoh()
    b = Tokoh("#2F7FD1", "#4A4038", "#E6E2D8", pelampung=True)
    p = Pancing("panjang", 2.6)

    def pada(t):
        a.atur((-0.55, 0, -0.05), 12, kepala=(4, -10, 0), kiri=(-0.2, -0.45, 1.05), kanan=(-0.75, -0.42, 1.2), mulut="tawa", alis=0.8)
        b.atur((0.6, 0.1, -0.05), -18, miring=6, kiri=(0.75, -0.38, 1.12), kanan=(0.62, -0.42, 0.95), mulut="sedih", alis=-0.8)
        p.atur((0.6, -0.42, 0.72), (0.12, -0.12, 1), (0.5, -0.1, -0.3), t * 6)
        k.lihat((0, -5.2, 1.5), (0.05, 0, 1.05))
    return pada, 2


def umpan():
    _studio()
    k = Kamera(60)
    kail(3.0).location = (-0.5, 0, 1.55)
    pemberat(4.0).location = (-0.05, 0, 1.55)
    g = kail(3.0)
    g.location = (0.42, 0, 1.55)
    c = Cacing(induk=g)
    j = Jangkrik(0.42)
    j.g.location, j.g.rotation_euler = (-0.35, 0, 0.93), (0, 0, 2.6)
    u = Udang(0.42)
    u.g.location = (0.4, 0, 0.95)
    cu = Cumi(0.55)
    cu.g.location, cu.g.rotation_euler = (-0.25, 0, 0.42), (0.3, 0, 0.35)
    r = Ril(2.2)
    s = sandal(ukuran=1.3)
    s.location, s.rotation_euler = (0.5, 0, 0.42), (1.35, 0.2, 0.2)
    botol().location = (0.18, 0.1, 0.0)
    kresek().location = (-0.62, 0.1, 0.28)

    def pada(t):
        c.atur(t)
        j.atur(t)
        cu.atur(t)
        r.atur(T((0.62, 0.1, 1.38)) @ R(35, "Z") @ R(12, "X"), t * 5)
        k.lihat((0, -4.6, 1.0), (0, 0, 0.86))
    return pada, 2


jalankan({"ikan": ikan, "tokoh": tokoh, "umpan": umpan})

"""Pose tidur untuk TokohBulat: badan direbahkan, kaki telanjang berjari, dan selimut yang mengikuti bentuk badan.

    from tidur import Selimut, rebahkan
    LT = T((x, y, z)) @ R(-80, "X") @ T((0, 0, -.47))     # poros di pinggul; kepala ke arah +Y, muka ke atas
    o.atur((0, 0, 0), 0, ..., kedip=1); rebahkan(o, LT)   # kedip=1 = mata terpejam
    rebahkan(o, None)                                     # wajib dipanggil saat ia berdiri lagi, supaya lengan dan sandalnya kembali
"""
import bpy
import numpy as np
from dasar import T, V, bahan, bola
from mathutils import Matrix, noise
from tokoh_bulat import Jala, garis_tepi


def rebahkan(o, L, kulit="#F6DDC0"):
    """Panggil sesudah atur(). L memutar seluruh tubuh yang berdiri di titik nol; L=None mengembalikan ke posisi berdiri."""
    if not hasattr(o, "_akar"):
        o._akar = [q for q in bpy.data.objects if q.name.startswith(f"tk_{o.nama}_") and q.parent is None]
        o._alas = [q for f in o.telapak.values() for q in f.children if any(w in q.name for w in ("_sol_", "_tali", "_simpul"))]
        K, o._jari_kaki = bahan("kulit-" + kulit, kulit, .62), []
        for x, f in o.telapak.items():  # jari kaki: jempol di sisi dalam
            for i in range(5):
                q = bola((-x * (.050 - .026 * i), -.150 + .007 * abs(i - 1.2), -.028 - .002 * i), .0235 - .0026 * i if i else .030, K, (1, 1.15, 1), f, 16); q.name = f"tk_{o.nama}_jarikaki"; o._jari_kaki += [q, garis_tepi(q, .0065)]
    for q in o._akar:
        if q.type == "MESH": q.matrix_world = L or Matrix()
        elif L: q.matrix_world = L @ (T((0, 0, -.030)) if "telapak" in q.name and "tangan" not in q.name else Matrix()) @ q.matrix_world
    for q in o._alas: q.hide_render = bool(L)
    for q in o._jari_kaki: q.hide_render = not L
    if L: o.MK = L @ o.MK


class Selimut:
    """Selimut yang terlalu pendek, jadi kakinya menyembul. x: tengah badan; y0 sampai y1: ujung kaki sampai dada; alas: tinggi kasur."""

    def __init__(s, bahan_, x=-1.52, y0=.50, y1=1.075, alas=.55, setengah=.655):
        s.x, s.y0, s.y1, s.alas, s.st = x, y0, y1, alas, setengah; s.X, s.Y = np.meshgrid(np.linspace(x - 1.0, x + 1.0, 84), np.linspace(y0, y1, 44), indexing="ij")
        s.j = Jala("selimut_tidur", np.stack([s.X, s.Y, 0 * s.X], -1), bahan_, None, .011, np.stack([s.X, s.Y], -1), tutup=(False, False), putar=False); s.K = np.array([[noise.noise(V((a * 5, b * 7, 2))) for b in s.Y[0]] for a in s.X[:, 0]])

    def atur(s, v, ada=1.0, gigil=1.0):
        """ada: 1 = ada badan di bawahnya, mendekati 0 = selimut kempis setelah ditinggal. gigil: kuat getarannya."""
        d = np.abs(s.X - s.x); f = np.interp(s.Y, (s.y0, s.y0 + .16, s.y0 + .34, s.y1), (0, .25, 1, 1)); w = .17 + .05 * f; atas = s.alas + .15 + (s.Y - s.y0 - .25) * .176 + .075 + .085 * f + .022; u = np.clip((d - w * .62) / (w * 1.15), 0, 1); u = u * u * (3 - 2 * u); dasar = s.alas + .012
        z = dasar + (atas - dasar) * (1 - u) * ada + .012 * s.K + .0035 * gigil * np.sin(v * 58 + 9 * s.Y) * (1 - u) * ada; sisi = np.clip(d - s.st, 0, 1); x = np.clip(s.X, s.x - s.st, s.x + s.st) + np.sign(s.X - s.x) * (.018 * np.sin(s.Y * 21 + 1) * np.clip(sisi * 6, 0, 1) + .012); s.j.atur(np.stack([x, s.Y, z - sisi * .92], -1))

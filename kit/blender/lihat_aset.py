"""Melihat bentuk aset sebelum dipakai, supaya tidak salah pilih atau salah arah hadap.

blender -b --factory-startup -P kit/blender/lihat_aset.py -- hasil.png aset1 aset2 ...
Tiap aset difoto dari depan (kamera di -Y) pada tinggi yang sama."""
import os, sys
K = os.path.dirname(os.path.abspath(__file__)); A = os.path.abspath(os.path.join(K, "../.."))
sys.path.insert(0, K)
from dasar import *
from aset import muat
a = sys.argv[sys.argv.index("--") + 1:]; kel, daftar = os.path.abspath(a[0]), a[1:]
mulai(); langit("#BFD6E6", "#F4F7F9", None, 1.0); matahari(3.5, "#FFF6E8", (50, 0, 35))
n = len(daftar); kol = min(6, n); bar = -(-n // kol)
for i, x in enumerate(daftar):
    X, Z = (i % kol) * 1.35, -(i // kol) * 1.45
    try:
        o = muat(x, tinggi=1.0); u = max(o["ukuran"][0], o["ukuran"][1])
        if u > 1.2: o.scale = (1.2 / u,) * 3
        o.location = (X, 0, Z)
    except SystemExit as e: print("GAGAL", x, e)
    tulisan(x.split(":")[1][:22], (X, -.6, Z - .13), .1, bahan("t", "#222222"))
c = bpy.data.cameras.new("k"); c.type = "ORTHO"; c.ortho_scale = max(kol * 1.35, bar * 1.45) + .1; k = taut(bpy.data.objects.new("k", c)); bpy.context.scene.camera = k
p = V(((kol - 1) * 1.35 / 2, 0, .42 - (bar - 1) * 1.45 / 2)); k.matrix_world = T(p + V((0, -9, 2.4))) @ (V((0, 9, -2.4))).to_track_quat("-Z", "Y").to_matrix().to_4x4()
siapkan(kol * 220, bar * 236, 16); bpy.context.scene.render.filepath = kel; bpy.ops.render.render(write_still=True); print("LIHAT", kel)

"""Mencoba pose dan angle pembuka tanpa membangun adegan berulang kali: blender -b --factory-startup -P lihat_pembuka.py -- <folder> <L> <T> <sampel> <uji>"""
import os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import dasar, pembuka
from dasar import *
a = sys.argv[sys.argv.index("--") + 1:]; F, W, H, N, UJI = a[0], int(a[1]), int(a[2]), int(a[3]), a[4]
os.makedirs(F, exist_ok=True); mulai(); pada, durasi = pembuka.buka(); siapkan(W, H, N); sc = bpy.context.scene; n = 0
def foto(t):
    global n
    n += 1; pada(t); bpy.context.view_layer.update(); pada(t); sc.render.filepath = os.path.join(F, f"g-{n:02d}.png"); bpy.ops.render.render(write_still=True)
if UJI == "tunjuk":
    for p, k in (((-.13, -.49, .69), (.8, .5, -.35)), ((-.20, -.49, .74), (.8, .5, -.35)), ((-.30, -.47, .74), (.8, .5, -.35)), ((-.36, -.45, .80), (.8, .5, -.35)), ((-.24, -.49, .66), (.8, .2, -.8)), ((-.32, -.47, .86), (.8, .2, -.8))):
        pembuka.TUNJUK.update(p=p, siku=k); foto(3.62)
else:
    for t in UJI.split(","): foto(float(t))
print("SELESAI", n)

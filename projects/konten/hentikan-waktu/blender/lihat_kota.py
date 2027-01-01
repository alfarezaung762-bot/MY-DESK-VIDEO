import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bersama import *
mulai(); tr = kota(); H = patung_kota(tr); hj = Hujan(hindar=[(*A.translation.xy, 1.75, .42) for _, _, A in H]); k = Kamera(24, 5.6); siapkan(540, 960, 16)
a = sys.argv[sys.argv.index("--") + 1:]; bpy.context.scene.render.use_motion_blur = False
for i, (m, t, l) in enumerate((((.3, -4.6, 1.25), (0, 4, 1.4), 24), ((2.0, -3.2, 1.5), (-4.6, -2.3, 1.35), 24), ((-1.4, .6, 1.1), (3.2, 4.8, 1.1), 30), ((-1.2, 5.6, 1.5), (1.2, -6, 1.7), 24))):
    k.o.data.lens = l; k.lihat(m, t); bpy.context.scene.render.filepath = os.path.join(AKAR, "explore/umum/uji-hentikan-waktu", f"kota{i}.png"); bpy.ops.render.render(write_still=True)
print("SELESAI", len(bpy.data.objects))

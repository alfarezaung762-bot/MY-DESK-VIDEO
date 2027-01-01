"""Bungkus kode satu proyek 3D Real Setup 1 menjadi renders/paket.zip untuk dirender di Colab.

    uv run --no-project python tools/colab/paket.py projects/konten/tertinggal-di-gunung [polyhaven/dirt_floor ...]

Sesudah nama proyek boleh ditulis aset foto yang dipakai (folder di explore/cache/aset/). Naskah, suara, dan kunci tidak ikut dibungkus.
"""
import glob, os, sys, zipfile

A = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); os.chdir(A); P = sys.argv[1].replace("\\", "/").rstrip("/"); L = glob.glob("kit/blender/*.py") + glob.glob("kit/blender/batik/*.png") + glob.glob("kit/blender/huruf/*") + glob.glob("kit/assets/fonts/*") + glob.glob("kit/assets/banner/*") + ["kit/aset/cari_aset.py", "tools/colab/penuh.py", f"{P}/jadwal.json"] + glob.glob(f"{P}/blender/**/*.py", recursive=True) + glob.glob("projects/konten/mancing-tiga-tempat/assets/fonts/*.ttf")
for a in sys.argv[2:]:
    f = [x for x in glob.glob(f"explore/cache/aset/{a}/**/*", recursive=True) if os.path.isfile(x)]
    if not f: sys.exit(f"Aset {a} tidak ada di explore/cache/aset/")
    L += f
os.makedirs(f"{P}/renders", exist_ok=True); o = f"{P}/renders/paket.zip"
with zipfile.ZipFile(o, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(set(L)): z.write(f, f.replace("\\", "/"))
print(len(set(L)), "berkas,", round(os.path.getsize(o) / 1e6, 1), "MB:", o)

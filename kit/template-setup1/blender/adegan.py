"""Semua adegan di folder ini. blender -b --factory-startup -P adegan.py -- <id> diam|gerak ... (lihat dasar.jalankan)

Berkas adegan_*.py dibaca otomatis. Alatnya ada di kit/blender/; yang hanya dipakai video ini boleh ditaruh di folder ini."""
import glob, importlib, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.abspath(os.path.join(D, "../../../../kit/blender"))]
from dasar import jalankan
ADEGAN = {}
for b in sorted(glob.glob(os.path.join(D, "adegan_*.py"))):
    x = importlib.import_module(os.path.basename(b)[:-3])
    ADEGAN.update({k: f for k, f in vars(x).items() if callable(f) and getattr(f, "__defaults__", None) and len(f.__defaults__) == 2 and f.__code__.co_varnames[:2] == ("T0", "T1")})
if __name__ == "__main__": jalankan(ADEGAN)

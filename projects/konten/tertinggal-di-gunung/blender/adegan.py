"""Semua adegan. blender -b --factory-startup -P adegan.py -- <id> diam|gerak ... (lihat dasar.jalankan)"""
import importlib, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(1, os.path.abspath(os.path.join(D, "../../../../kit/blender")))
from dasar import jalankan
ADEGAN = {}
for m in ("adegan_a", "adegan_b", "adegan_c", "adegan_d", "adegan_e", "adegan_f", "adegan_g"):
    x = importlib.import_module(m)
    ADEGAN.update({k: f for k, f in vars(x).items() if callable(f) and getattr(f, "__defaults__", None) and len(f.__defaults__) == 2 and f.__code__.co_varnames[:2] == ("T0", "T1")})
if __name__ == "__main__": jalankan(ADEGAN)

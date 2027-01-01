"""Semua adegan. blender -b --factory-startup -P adegan.py -- <id> diam|gerak ... (lihat dasar.jalankan)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
from dasar import jalankan
ADEGAN = {}
for m in ("adegan_a", "adegan_b", "adegan_c", "adegan_d"):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + ".py")):
        x = importlib.import_module(m)
        ADEGAN.update({k: f for k, f in vars(x).items() if callable(f) and getattr(f, "__defaults__", None) and len(f.__defaults__) == 2 and f.__code__.co_varnames[:2] == ("T0", "T1")})
if __name__ == "__main__": jalankan(ADEGAN)

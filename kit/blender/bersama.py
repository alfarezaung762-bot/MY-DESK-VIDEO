"""Satu impor untuk semua alat adegan 3D Real Setup 1.

    from bersama import *        # dasar, cahaya, tokoh, aset, kamera, gerak, latar hidup

Modul tempat sudah membawanya: cukup `from jalan import *` (kampung), `from hutan import *` (gunung), `from kota_siang import *`, atau `from tempat import *` (malam).
"""
import os, random, sys
KIT = os.path.dirname(os.path.abspath(__file__)); AKAR = os.path.abspath(os.path.join(KIT, "../.."))
if KIT not in sys.path: sys.path.append(KIT)
D = next((os.path.abspath(p) for p in sys.path if p and os.path.exists(os.path.join(p, "adegan.py"))), KIT)  # folder blender/ milik proyek yang sedang dijalankan
from dasar import *
from tokoh_bulat import TokohBulat, bahan_pola, beku, campur, patung
from hewan_bulat import PUTIH, Kucing
from aset import bahan_foto, langit_foto, muat
from latar_hidup import Asap, Burung, Daun, Debu, kembar, langkah, turun_pinggul, waktu_dunia
from panggung import *
from cahaya import *
from pemeran import HURUF, hero, kucing, warga
TokohBulat.GAYA_WAJAH, TokohBulat.GAYA_TANGAN = "stikman", os.environ.get("TANGAN", "bulat")  # pilihan pemilik: wajah ala stikman, tangan bulatan warna kulit

"""Dispatcher utama 37 adegan Terdampar 24 Jam di Hutan Amazon (175.00 dtk, 5.250 frame @ 30 fps)."""
import os, sys
DIR = os.path.dirname(os.path.abspath(__file__))
if DIR not in sys.path:
    sys.path.insert(0, DIR)
from dasar import jalankan
from adegan_p1 import ADEGAN_P1
from adegan_p2 import ADEGAN_P2
from adegan_p3 import ADEGAN_P3

ADEGAN = {}
ADEGAN.update(ADEGAN_P1)
ADEGAN.update(ADEGAN_P2)
ADEGAN.update(ADEGAN_P3)

if __name__ == "__main__":
    jalankan(ADEGAN)

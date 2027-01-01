"""Baju tokoh untuk cerita kampung: hero() berbatik, orang() memilih warga biasa atau berbusana khas menurut namanya."""
import pemeran
from bersama import *
from busana import KHAS, bahan_batik, hero_batik, khas
MOTIF = "parang"


def hero(pakaian="batik", nama="hero", rambut="belah", motif=None, beku=False):
    """Tokoh utama. pakaian: batik (bawaan), hoodie, jaket, kaus, atau piyama. beku=True: rambut bersalju dan es kecil di telinga."""
    o = hero_batik(nama, rambut, motif or MOTIF) if pakaian == "batik" else pemeran.hero(pakaian, nama, rambut)
    if beku: beku_muka(o)
    return o


def warga(nama, **k):
    """Warga seperti biasa, tetapi batik hanya dipakai tokoh utama supaya ia mudah dikenali."""
    if nama.startswith("kakek"): k.setdefault("baju", bahan("koko-hijau", "#4F8A6B", .8, Sheen_Weight=.2))
    return pemeran.warga(nama, **k)


def orang(nama, **k):
    """Warga biasa atau warga berbusana khas (kebaya, peci, lurik, sekolah), tergantung namanya."""
    return khas(nama, **k) if nama.split("-")[0] in KHAS else warga(nama, **k)


def beku_muka(o):
    """Rambut berselimut salju tipis dan es kecil menggantung di telinga."""
    from salju import bahan_es, bahan_salju
    A, B_, C = o.KEPALA; n = f"tk_{o.nama}_beku"
    for x, y, z, r, u in ((-.13, -.06, .345, .105, (1.15, 1.0, .42)), (.12, -.07, .345, .095, (1.2, 1.0, .42)), (0, .07, .36, .13, (1.2, 1.0, .36)), (-.235, -.02, .265, .06, (.8, 1.1, .55)), (.23, -.02, .265, .06, (.8, 1.1, .55))): bola((x, y, z), r, bahan_salju(), u, o.kepala, 20).name = n
    for s in (-1, 1):
        for d, l in ((-.018, .085), (.016, .125), (.045, .06)): p = V((s * (A + .012), d - .01, -.075)); tabung(p, p - V((0, 0, l)), .014, bahan("es-telinga", "#BFE6FA", .06, Coat_Weight=1, Emission_Color="#58B8F2", Emission_Strength=.2), o.kepala, 10, tumpul=0, r2=.001).name = n

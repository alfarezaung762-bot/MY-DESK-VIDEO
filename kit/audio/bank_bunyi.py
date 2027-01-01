# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Bank bunyi 3D Real Setup 1: rekaman CC0 dan bunyi buatan dari video yang sudah jadi, ditambah cara memasangnya.

    from bank_bunyi import *
    p = mulai(__file__, "naskah-final/<folder>/suara-final.mp3")     # panjangnya dibaca dari jadwal.json
    p.latar(0, 6.2, angin(8, .3), "tempat", "angin di celah jendela")
    e(0.02, hentak(.7), "bintang", 0, "pembuka")                     # detik, klip, peran, kiri-kanan, nama
    sampai(1.62, wus("b"), "utama", 0, "kamera melesat")             # puncaknya jatuh di detik 1,62
    potong(2.3, 5.1)                                                 # wus halus di tiap pindah gambar
    selesai()                                                        # menulis assets/suara.wav

Peran: bintang, utama, pendukung, halus. Tingkat latar: ramai, tempat, sunyi. Kapan memakai apa: .agents/skills/buat-video/suara/kapan-pakai-sfx.md
Bunyi baru yang bisa dipakai lagi ditambahkan di sini beserta satu baris keterangannya, lalu jalankan node kit/pustaka.mjs.
Rekaman dari Robj1925/free-sfx-library (CC0), diunduh sekali ke explore/cache. Sisanya dibuat dari kode, jadi bebas hak cipta."""
import json
import math
import os
import re
import sys
import urllib.parse
import urllib.request

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mixer_sfx import load_stereo
from suara_jelas import SR, Panggung, ekor

R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
C = os.path.join(R, "explore/cache/free-sfx/berkas"); RAW = "https://raw.githubusercontent.com/Robj1925/free-sfx-library/main/sounds/"; os.makedirs(C, exist_ok=True)
PF, SK, SO, LV = "plinkfx/", "sfx-kit/", "soundkit/sfx/", "lavender-cc0-sounds/"; LK, BG = LV + "100-CC0-SFX/", LV + "25-CC0-bang-sfx/"
PI, _buf, _p = math.pi, {}, None
g = np.random.default_rng(7)


# ------------------------------------------------------------ memulai dan menyelesaikan
def mulai(berkas, narasi, durasi=None):
    """Membuka panggung bunyi sebuah proyek. berkas: __file__ dari suara.py. narasi: letaknya dari akar repo."""
    global _p, _d
    _d = os.path.dirname(os.path.abspath(berkas)); durasi = durasi or json.load(open(os.path.join(_d, "jadwal.json"), encoding="utf8"))["durasi"]
    _p = Panggung(os.path.join(R, narasi), durasi); return _p


def e(*q, **k):
    """Satu bunyi: e(detik, klip, peran, kiri-kanan -1 sampai 1, nama). geser_db mengeraskan atau memelankannya."""
    return _p.efek(*q, **k)


def jaga_kata(sisa=5.0, paling=10.0):
    """Kecilkan efek dan latar hanya selama kata yang tertutup, sampai kata itu minimal `sisa` dB lebih keras di pita bicara."""
    p = _p; K = json.loads(re.search(r"\[.*\]", open(os.path.join(_d, "kata.js"), encoding="utf8").read(), re.S)[0]); pt = lambda x: pita(x.mean(1), 300, 4000); G = np.zeros(p.n); dk = lambda db: 10 ** (db * p.bicara / 20); V, E = pt(p.vo), pt(p.ef * dk(-3.0) + p.lt * dk(-4.0)); n = 0
    for k in K:
        i, j = int(k["a"] * SR), int(k["z"] * SR); r = 10 * np.log10(((V[i:j] ** 2).mean() + 1e-12) / ((E[i:j] ** 2).mean() + 1e-12))
        if r < sisa: G[max(0, i - int(.03 * SR)):j] = np.minimum(G[max(0, i - int(.03 * SR)):j], -min(paling, sisa - r)); n += 1
    w = np.hanning(int(.07 * SR)); G = np.convolve(G, w / w.sum(), "same"); m = (10 ** (G / 20)).astype(np.float32)[:, None]; p.ef *= m; p.lt *= m; print("kata yang dijaga:", n)


def selesai(jaga=2):
    """Menjaga kata narator, mencampur, mengukur, lalu menulis assets/suara.wav. jaga=0 kalau tidak ada narator."""
    for _ in range(jaga): jaga_kata()
    print(_p.jadi(os.path.join(_d, "assets/suara.wav")))


# ------------------------------------------------------------ bahan
def a(path, rate=1.0, potong=None):
    """Klip dari perpustakaan CC0. Cari namanya dengan kit/audio/cari_sfx.py."""
    k = (path, rate, potong)
    if k not in _buf:
        f = os.path.join(C, path.replace("/", "__").replace(" ", "_"))
        if not os.path.exists(f): urllib.request.urlretrieve(RAW + urllib.parse.quote(path), f + ".part"); os.replace(f + ".part", f)
        _buf[k] = load_stereo(f, rate=rate, trim=potong)
    return _buf[k].copy()


def wkt(d):
    """Sumbu waktu sepanjang d detik."""
    return np.arange(int(SR * d)) / SR


def st(x):
    """Mono menjadi stereo."""
    return np.stack([x, x], 1).astype(np.float32)


def pita(x, lo, hi):
    """Saring: hanya sisakan nada antara lo dan hi Hz."""
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))


def bising(d, lo, hi):
    """Desau acak di antara dua nada, bahan dasar angin, air, dan gesekan."""
    x = pita(g.normal(size=int(SR * d)), lo, hi); return x / np.abs(x).max()


# ------------------------------------------------------------ rekaman CC0 siap pakai
def pop(i=0):
    """Gelembung pecah: mata terbelalak, label muncul, menghitung. i menaikkan nadanya."""
    return a(SO + "bubble-pop-ui-tap.wav", 1 + .08 * i)


def wus(k="s"):
    """Kain atau angin lewat. s pendek, c cepat, b besar untuk kamera melesat, p pindah gambar."""
    return a({"s": SO + "bright-cloth-swish.wav", "c": SO + "fast-cloth-whoosh.wav", "b": SO + "sliding-trailer-whoosh.wav", "p": SK + "swishes-and-zips/swish-medium.wav"}[k])


def gedebuk(r=1.0):
    """Mendarat atau menghantam tanah. r di bawah 1 = lebih berat."""
    return a(PF + "world/thud-3.wav", r)


def tetes(r=1.0):
    """Satu tetes air."""
    return a(PF + "nature/rain-drop-2.wav", r)


def burung(i):
    """Kicau burung, i = 1 sampai 4."""
    return a(PF + f"nature/bird-chirp-{i}.wav")


def eong(r=1.0):
    """Kucing mengeong. r di atas 1 = lebih kecil dan lucu."""
    return a(PF + "creature/cat-meow-2.wav", r)


# ------------------------------------------------------------ tokoh
def napas(d, naik):
    """Tarikan (naik=True) atau embusan napas."""
    t = wkt(d); u = t / d; e = np.sin(PI * u) ** 1.2; return st((bising(d, 700, 3800 if naik else 2300) * (.5 + .5 * (u if naik else 1 - u))) * e)


def teriak(d, r=1.0):
    """Teriakan "aaa" buatan. r mengatur tinggi suaranya."""
    t = wkt(d); f = 330 * r * (1 + .06 * np.sin(2 * PI * 6 * t)); return st(pita(sum(np.sin(2 * PI * np.cumsum(f * k) / SR) / k for k in (1, 2, 3, 4)), 250, 1400) * np.minimum(1, t * 30))


def dengkur(d):
    """Orang atau kucing mendengkur."""
    t = wkt(d); return st(pita(np.sign(np.sin(2 * PI * 25 * t)) * (.6 + .4 * np.sin(2 * PI * .9 * t)), 120, 900) + .15 * bising(d, 200, 1500) * (.5 + .5 * np.sin(2 * PI * 25 * t)))


def kerucuk(d=.75):
    """Perut keroncongan."""
    t = wkt(d); f = 78 + 26 * np.sin(2 * PI * 2.6 * t) + 16 * np.sin(2 * PI * 7.3 * t); return st(np.tanh(2.5 * np.sin(2 * PI * np.cumsum(f) / SR) * (.55 + .45 * np.sin(2 * PI * 17 * t))) * np.sin(PI * t / d) ** .7 + .25 * bising(d, 200, 1200) * np.sin(PI * t / d))


def gigi(d=.6):
    """Gigi gemeretuk kedinginan."""
    t = wkt(d); return st(sum(np.where(t >= t0, np.exp(-(t - t0) * 260) * np.sin(2 * PI * 2300 * (t - t0)), 0) for t0 in np.arange(0, d - .03, .062)) * 1.0 + 0)


def detak_jantung():
    """Satu detak jantung, dug-dug."""
    t = wkt(.5); return st(np.sin(2 * PI * 52 * t) * np.exp(-t * 16) + .7 * np.sin(2 * PI * 47 * np.maximum(0, t - .20)) * np.exp(-np.maximum(0, t - .20) * 18) * (t > .20))


def seret(d=.45):
    """Kaki atau sandal diseret, berhenti mendadak."""
    t = wkt(d); return st(bising(d, 900, 5200) * (1 - t / d) ** 1.3 * (1 + .5 * np.sin(2 * PI * 47 * t)))


def kriuk():
    """Gigitan renyah: jagung bakar, kerupuk."""
    q = np.random.default_rng(3); x = np.zeros(int(.30 * SR)); [x.__setitem__(slice(s, s + 500), x[s:s + 500] + q.normal(size=500) * np.exp(-np.arange(500) / 90) * q.uniform(.4, 1)) for s in q.integers(0, len(x) - 500, 16)]; return st(x)


def massa(d, riang=.3, benih=1, tinggi=1.0):
    """Riuh orang banyak: puluhan suara vokal acak. riang 0 = bergumam, 1 = bersorak."""
    q = np.random.default_rng(benih); t = wkt(d); L, K = np.zeros(len(t)), np.zeros(len(t))
    for i in range(46):
        f0 = tinggi * q.choice((120, 150, 210, 240, 290)) * q.uniform(.9, 1.12) * (1 + .35 * riang); lm = q.uniform(.25, .7) if riang < .6 else q.uniform(.7, 1.7); s = int(q.uniform(0, max(.01, d - lm)) * SR); n = int(lm * SR); u = np.arange(n) / SR; f = f0 * (1 + (.22 if riang > .6 else .06) * np.sin(PI * u / lm) + .015 * np.sin(2 * PI * 5.5 * u)); ph = 2 * PI * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .9 for k in range(1, 9)); F = q.choice((520, 700, 850)); x = pita(x, F * .55, F * 2.6) * np.sin(PI * u / lm) ** .6; pn = q.uniform(0, 1); n = min(n, len(t) - s); L[s:s + n] += x[:n] * (1 - pn); K[s:s + n] += x[:n] * pn
    b = bising(d, 500, 4200) * (.10 + .30 * riang); y = np.stack([L, K], 1); y = y / np.abs(y).max() + b[:, None]; return (y * np.minimum(1, np.minimum(t, d - t) * 6)[:, None]).astype(np.float32)


def hitungan(i):
    """Ribuan orang meneriakkan satu suku kata bersama, misalnya hitung mundur."""
    q = np.random.default_rng(40 + i); d = .62; t = wkt(d); x = np.zeros(len(t))
    for _ in range(38): f = q.choice((130, 165, 220, 262, 310)) * q.uniform(.94, 1.06); s = int(q.uniform(0, .05) * SR); u = t[: len(t) - s]; y = sum(np.sin(2 * PI * f * k * (1 - .06 * u) * u) / k for k in range(1, 8)); x[s:] += y * np.sin(PI * np.minimum(1, u / d)) ** .5
    return st(pita(x, 350, 2300) + 0) * .9


# ------------------------------------------------------------ rumah dan benda
def detik(nada=2100, d=.07):
    """Satu detak jam dinding."""
    t = wkt(d); return st(np.sin(2 * PI * nada * t) * np.exp(-t * 90) + .6 * bising(d, 1500, 7000) * np.exp(-t * 160) + .5 * np.sin(2 * PI * 420 * t) * np.exp(-t * 60))


def ting(f=1760, d=1.1, k=5):
    """Denting bening. f nadanya, d panjangnya."""
    t = wkt(d); return st(sum(np.sin(2 * PI * f * m * t) / m * np.exp(-t * (k + 3 * m)) for m in (1, 2.02, 3.01)))


def cetrek():
    """Sakelar atau pemantik kompor."""
    t = wkt(.16); return st(bising(.16, 1800, 9000) * (np.exp(-t * 130) + .8 * np.exp(-np.abs(t - .055) * 260)) + .5 * np.sin(2 * PI * 900 * t) * np.exp(-t * 90))


def cekrek():
    """Kamera memotret."""
    t = wkt(.22); return st(bising(.22, 1500, 9000) * (np.exp(-t * 150) + .9 * np.exp(-np.abs(t - .09) * 260)) + .5 * np.sin(2 * PI * 1300 * t) * np.exp(-t * 110))


def logam(d=.8):
    """Benda logam jatuh atau terpukul."""
    t = wkt(d); return st(sum(k * np.sin(2 * PI * f * t) * np.exp(-t * q) for f, k, q in ((618, 1, 6), (1134, .8, 7), (1987, .6, 9), (2874, .5, 12), (4213, .35, 16))) + .7 * bising(d, 1500, 9000) * np.exp(-t * 70))


def derit(d=.5):
    """Derit tinggi: engsel, sepeda tua, rem."""
    t = wkt(d); f = 1500 + 500 * np.sin(PI * t / d) + 40 * np.sin(2 * PI * 38 * t); return st(np.tanh(3 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.sin(PI * t / d) ** .5 * (.7 + .3 * np.sin(2 * PI * 38 * t)))


def kriet(d=.8, f0=95):
    """Kayu berderit: gesekan tersendat yang nadanya merayap naik."""
    q = np.random.default_rng(int(f0)); t = wkt(d); f = f0 * (1 + .55 * (t / d) ** 1.4 + .05 * np.sin(2 * PI * 5 * t)); ph = np.cumsum(f) / SR; x = (np.mod(ph, 1) < .10).astype(float) * q.uniform(.7, 1, len(t)); y = sum(k * np.convolve(x, np.sin(2 * PI * r * wkt(.02)) * np.exp(-wkt(.02) * 190), "same") for r, k in ((620, 1), (1130, .7), (1850, .45))); return st(y / np.abs(y).max() * np.sin(PI * t / d) ** .5)


def tarik(d=.42, f0=240):
    """Ritsleting, tali, atau kain ditarik."""
    t = wkt(d); u = t / d; f = f0 * (1 + .55 * u); gr = np.sin(2 * PI * np.cumsum(38 + 60 * u) / SR) > .55; return st((bising(d, 500, 4200) * (.35 + .65 * gr) + .5 * np.sin(2 * PI * np.cumsum(f) / SR) * gr) * np.sin(PI * u) ** .6)


def api(d):
    """Nyala api kecil yang terus berdesis."""
    t = wkt(d); return st(bising(d, 90, 1500) * (.75 + .25 * np.sin(2 * PI * 9 * t) * np.sin(2 * PI * 3.1 * t)))


def bara(d):
    """Arang membara dengan letupan kecil."""
    q = np.random.default_rng(9); x = .16 * bising(d, 120, 1200)
    for t0 in q.uniform(0, d - .05, int(6 * d)): n = int(.03 * SR); s = int(t0 * SR); x[s:s + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 210) * q.uniform(.2, .9)
    return st(x)


def siram(d=1.6):
    """Air disiram ke bara: desis besar yang menipis."""
    t = wkt(d); return st(bising(d, 1200, 9500) * np.exp(-t * 2.1) * np.minimum(1, t * 30) * (.8 + .2 * np.sin(2 * PI * 19 * t)))


def desis(d):
    """Desis halus panjang: air mendidih, gas, hujan tipis."""
    return st(bising(d, 2600, 9000) * (.8 + .2 * np.sin(2 * PI * 1.7 * wkt(d))))


def pasir(d):
    """Pasir mengalir, misalnya jam pasir."""
    return st(bising(d, 2500, 11000) * (.8 + .2 * np.sin(2 * PI * 6 * wkt(d))))


def setrum(d=.5):
    """Korsleting listrik."""
    q = np.random.default_rng(4); t = wkt(d); return st(np.tanh(3 * np.sign(np.sin(2 * PI * 100 * t)) * bising(d, 900, 9000)) * (q.random(len(t)) > .1) * np.exp(-t * 6) + .4 * np.sin(2 * PI * 100 * t) * np.exp(-t * 7))


def mati(d=.9):
    """Listrik padam: dengung yang turun lalu hilang."""
    t = wkt(d); f = 420 * np.exp(-t * 3.4) + 40; return st(np.tanh(2 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.exp(-t * 2.2) * np.minimum(1, t * 80))


def nada_telepon(k, d=.13):
    """Tombol telepon ditekan. k "1" atau "5"."""
    t = wkt(d); a_, b_ = {"1": (697, 1209), "5": (770, 1336)}[k]; return st((np.sin(2 * PI * a_ * t) + np.sin(2 * PI * b_ * t)) * np.minimum(1, t * 200) * np.minimum(1, (d - t) * 200))


def putus(d=.5):
    """Nada sibuk, sambungan gagal."""
    t = wkt(d); return st(np.sign(np.sin(2 * PI * 480 * t)) * .4 * ((t % .25) < .12) * np.minimum(1, (d - t) * 60))


def terompet(f=392, d=.55):
    """Terompet kertas."""
    t = wkt(d); fr = f * (1 + .03 * np.sin(2 * PI * 23 * t) * np.exp(-t * 3)); return st(pita(sum(np.sin(2 * PI * k * np.cumsum(fr) / SR) / k ** .6 for k in range(1, 12)), 300, 4200) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 25))


def bel(d=.9):
    """Bel sepeda."""
    t = wkt(d); return st(sum(np.sin(2 * PI * f * t) * np.exp(-t * k) for f, k in ((2350, 5), (3520, 7), (5870, 10))) * (1 - .5 * (np.sin(2 * PI * 14 * t) > .2) * (t < .35)))


# ------------------------------------------------------------ kendaraan
def mesin(d, f=62):
    """Mesin motor atau mobil menyala. f di atas 62 = lebih kencang."""
    t = wkt(d); g_ = np.mod(np.cumsum(np.full(len(t), f) * (1 + .03 * np.sin(2 * PI * 3 * t))) / SR, 1); return st(pita(np.exp(-g_ * 9) - .3, 50, 1500) + .12 * bising(d, 300, 2200))


def klakson(f=430, d=.35):
    """Klakson. f mengatur tingginya."""
    t = wkt(d); return st(pita(sum(np.sign(np.sin(2 * PI * f * k * t)) for k in (1, 1.26)), 250, 3600) * np.minimum(1, t * 60) * np.minimum(1, (d - t) * 40))


def selip(d=.7):
    """Ban selip di aspal licin."""
    t = wkt(d); f = 1250 - 500 * t / d + 60 * np.sin(2 * PI * 31 * t); return st(.6 * np.tanh(2 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.sin(PI * t / d) ** .6 + .7 * bising(d, 1800, 8500) * (1 - t / d) ** .6)


def rantai(d):
    """Rantai sepeda dikayuh."""
    t = wkt(d); return st(bising(d, 1500, 6500) * (.25 + .75 * np.clip(np.sin(2 * PI * 13 * t), 0, 1) ** 6) + .35 * bising(d, 200, 900))


# ------------------------------------------------------------ alam dan hewan
def angin(d, siul=.3, benih=2):
    """Angin dingin yang naik turun, dengan siulan tipis di celah."""
    t = wkt(d); q = np.random.default_rng(benih); m = .55 + .3 * np.sin(2 * PI * t / d * 3 + 1) + .15 * np.sin(2 * PI * t / d * 7); x = pita(q.normal(size=len(t)), 160, 900); x /= np.abs(x).max(); f = 620 + 130 * np.sin(2 * PI * t / d * 2) + 40 * np.sin(2 * PI * t / d * 9); w = np.sin(2 * PI * np.cumsum(f) / SR) * (.5 + .5 * pita(q.normal(size=len(t)), 1, 9)); return st(x * m + siul * .35 * w * m ** 2)


def deru(d, benih=6):
    """Deru besar: angin kencang atau air terjun."""
    q = np.random.default_rng(benih); t = wkt(d); x = pita(q.normal(size=len(t)), 45, 1500); y = pita(q.normal(size=len(t)), 1500, 8000); return st(x / np.abs(x).max() + .35 * y / np.abs(y).max())


def sungai(d, benih=4):
    """Air sungai mengalir di batu."""
    q = np.random.default_rng(benih); t = wkt(d); x = pita(q.normal(size=len(t)), 350, 3800); y = pita(q.normal(size=len(t)), 900, 2200); m = pita(np.abs(q.normal(size=len(t))), .1, 9); m = m / (np.abs(m).max() + 1e-9); return st(x / np.abs(x).max() * .7 + y / np.abs(y).max() * (.35 + .65 * np.abs(m)))


def jangkrik(d, benih=5):
    """Jangkrik hutan yang rapat."""
    q = np.random.default_rng(benih); t = wkt(d); y = np.zeros(len(t)); [y.__iadd__(k * np.sin(2 * PI * f * t) * (np.sin(2 * PI * r * t + p) > .2) * (np.sin(2 * PI * (r / 17) * t + p) > -.3)) for f, r, p, k in ((4300, 29, 0, 1), (4720, 33, 2, .7), (3900, 24, 4, .5))]; return st(pita(y, 2500, 7000))


def jangkrik_kampung(d):
    """Jangkrik kampung yang berselang-seling."""
    t = wkt(d); x = np.zeros(len(t))
    for f, r, ph, k in ((4350, 2.1, 0, .6), (4720, 1.7, .4, .45), (3980, 1.3, .9, .4)): x += k * np.sin(2 * PI * f * t) * np.clip(np.sin(2 * PI * 31 * t + ph), 0, 1) * (np.sin(2 * PI * r * t + ph) > -.15)
    return st(pita(x, 2500, 7000) + .05 * bising(d, 300, 2500))


def daun_(d=.20, benih=0):
    """Gemeresik daun. benih mengubah bunyinya."""
    q = np.random.default_rng(60 + benih); t = wkt(d); x = pita(q.normal(size=len(t)), 1800, 9500) * (q.random(len(t)) > .985); x = pita(x, 1500, 10000); x /= np.abs(x).max() + 1e-9; return st(x * np.sin(PI * t / d) ** .5 + .25 * bising(d, 2500, 9000) * np.exp(-t * 18))


def tanah(i=0):
    """Satu langkah di tanah. i mengubah bunyinya."""
    q = np.random.default_rng(30 + i); t = wkt(.17); x = pita(q.normal(size=len(t)), 110, 1500); return st(x / np.abs(x).max() * np.exp(-t * 40) + .6 * np.sin(2 * PI * (84 + 6 * (i % 3)) * t) * np.exp(-t * 46))


def geram(d=1.1):
    """Geraman rendah binatang besar."""
    t = wkt(d); f = 62 + 14 * np.sin(2 * PI * 1.3 * t); return st(np.tanh(2.6 * np.sin(2 * PI * np.cumsum(f) / SR) * (.5 + .5 * np.sin(2 * PI * 23 * t))) * np.sin(PI * t / d) + .3 * bising(d, 200, 900) * np.sin(PI * t / d))


def kepak(d=.9, laju=13):
    """Burung terbang mendadak."""
    t = wkt(d); return st(bising(d, 500, 3800) * np.maximum(0, np.sin(2 * PI * laju * t)) ** 2 * (1 - t / d) ** .7)


def gemuruh(d):
    """Gemuruh rendah yang menegangkan, misalnya guntur jauh."""
    t = wkt(d); return st(np.sin(2 * PI * 55 * t) * .5 + .4 * np.sin(2 * PI * 82.6 * t + np.sin(t)) + .25 * bising(d, 200, 700))


# ------------------------------------------------------------ salju dan es
def derak(i=0, d=.17):
    """Satu langkah di salju: butiran yang remuk."""
    q = np.random.default_rng(60 + i); t = wkt(d); x = np.zeros(len(t))
    for t0 in np.sort(q.beta(1.6, 2.4, 34)) * (d - .02): n = int(.011 * SR); s_ = int(t0 * SR); x[s_:s_ + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 420) * q.uniform(.3, 1)
    return st(pita(x, 500, 5200) + .25 * bising(d, 200, 900) * np.sin(PI * t / d))


def es_tumbuh(d=1.1, n=90, benih=5):
    """Kristal es menjalar: letupan kecil bernada kaca yang makin rapat."""
    q = np.random.default_rng(benih); t = wkt(d + .4); x = .10 * np.concatenate([bising(d, 3000, 12000) * (wkt(d) / d), np.zeros(len(t) - int(SR * d))])[: len(t)]
    for t0 in np.sort(q.beta(1.7, 1.1, n)) * d: m = int(.09 * SR); s_ = int(t0 * SR); u = np.arange(m) / SR; f = q.uniform(2200, 7200); k = (np.sin(2 * PI * f * u) * np.exp(-u * 70) + .8 * q.normal(size=m) * np.exp(-u * 500)) * q.uniform(.25, 1); x[s_:s_ + m] += k[: len(x[s_:s_ + m])]
    return st(x)


def retak(i=0):
    """Es, kaca, atau kayu retak. i mengubah bunyinya."""
    q = np.random.default_rng(80 + i); t = wkt(.35); return st((q.normal(size=len(t)) * np.exp(-t * 95) + .7 * np.sin(2 * PI * (1900 - 2600 * t) * t) * np.exp(-t * 26) + .5 * np.sin(2 * PI * 210 * t) * np.exp(-t * 30)))


def bruk(d=1.0, berat=1.0):
    """Tumpukan berat ambruk: atap, salju, dahan."""
    q = np.random.default_rng(12); t = wkt(d); f = 42 + 70 * np.exp(-t * 16); b = pita(q.normal(size=len(t)), 90, 2600); b /= np.abs(b).max(); return st(np.tanh(2.2 * berat * np.sin(2 * PI * np.cumsum(f) / SR) * np.exp(-t * 7)) + .7 * b * np.exp(-t * 8) + .25 * bising(d, 2500, 9000) * np.exp(-np.abs(t - .16) * 9))


# ------------------------------------------------------------ gunung dan pertolongan
def peluit(d=.30, f=2950):
    """Tiupan peluit kacang yang bergetar."""
    t = wkt(d); tr = .62 + .38 * np.sign(np.sin(2 * PI * 34 * t)); fr = f * (1 + .012 * np.sin(2 * PI * 34 * t)); return st((np.sin(2 * PI * np.cumsum(fr) / SR) + .35 * np.sin(2 * PI * np.cumsum(fr * 1.5) / SR) + .16 * bising(d, 2200, 5200)) * tr * np.minimum(1, t * 90) * np.minimum(1, (d - t) * 40))


def gema(x, n=3, jeda=.30, k=.42):
    """Bunyi apa pun dipantulkan gunung: n gema berjarak jeda detik."""
    y = np.zeros((len(x) + int(n * jeda * SR), 2), np.float32); [y.__setitem__(slice(int(q * jeda * SR), int(q * jeda * SR) + len(x)), y[int(q * jeda * SR):int(q * jeda * SR) + len(x)] + x * k ** q) for q in range(n + 1)]; return y


# ------------------------------------------------------------ pesta dan kembang api
def ledak(dekat=1.0, d=2.6, i=0):
    """Ledakan di langit. dekat 0 = gemuruh jauh yang redup, 1 = tepat di atas kepala dengan gemeretak."""
    q = np.random.default_rng(100 + i); t = wkt(d); f = 34 + (46 + 18 * dekat) * np.exp(-t * 9); dn = np.sin(2 * PI * np.cumsum(f) / SR) * np.exp(-t * (3.2 - .6 * dekat)) * np.minimum(1, t * (60 + 500 * dekat))
    b = pita(q.normal(size=len(t)), 40, 320 + 5200 * dekat ** 1.6); b /= np.abs(b).max(); b *= np.exp(-t * (4.5 + 5 * dekat)) * np.minimum(1, t * (40 + 900 * dekat)); gm = pita(q.normal(size=len(t)), 30, 170); gm /= np.abs(gm).max(); gm *= np.exp(-t * 1.5) * np.minimum(1, t * 7)
    x = dn + (.35 + .55 * dekat) * b + .55 * gm
    if dekat > .55:                                                                                         # gemeretak bunga api yang jatuh
        for t0 in np.sort(q.uniform(.35, min(d - .1, 1.9), int(70 * dekat))): n = int(.012 * SR); s = int(t0 * SR); x[s:s + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 420) * .16 * dekat * (1 - (t0 - .35) / 1.9)
    y = np.stack([x, np.concatenate([np.zeros(int(.011 * SR)), x[:-int(.011 * SR)]])], 1); r = int(.19 * SR); z = y.copy(); z[r:] += .34 * y[:-r]; z[2 * r:] += .16 * y[:-2 * r]; return (np.tanh(1.25 * z / np.abs(z).max()) * np.linspace(1, 0, len(z))[:, None] ** .15).astype(np.float32)


def desis_kawat(d):
    """Kembang api kawat yang menyala."""
    q = np.random.default_rng(5); t = wkt(d); x = .45 * bising(d, 3500, 13000) * (.8 + .2 * np.sin(2 * PI * 11 * t))
    for t0 in q.uniform(0, d - .02, int(95 * d)): n = int(.007 * SR); s = int(t0 * SR); x[s:s + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 700) * q.uniform(.3, 1)
    return st(x / np.abs(x).max())


def pancuran(d):
    """Kembang api air mancur."""
    t = wkt(d); return st(.7 * bising(d, 900, 9000) * (.85 + .15 * np.sin(2 * PI * 7 * t)) + .3 * bising(d, 120, 700) + .35 * desis_kawat(d)[:, 0])


def siulan(i, d=.78):
    """Kembang api melesat naik: siulan menanjak lalu menipis sebelum ledakan."""
    t = wkt(d); u = t / d; f = (900 + 90 * (i % 4)) * (1 + 1.35 * u ** .7) + 14 * np.sin(2 * PI * 21 * t); x = np.sin(2 * PI * np.cumsum(f) / SR) + .25 * np.sin(4 * PI * np.cumsum(f) / SR)
    return st((.55 * x + .8 * bising(d, 2200, 9000)) * np.minimum(1, t * 14) * (1 - u) ** .55 * (.45 + .55 * np.sin(PI * u)))


# ------------------------------------------------------------ penegas dan kejutan
def hentak(d=.60):
    """Hentakan bas pendek: pembuka video dan kejutan."""
    t = wkt(d); f = 40 + 150 * np.exp(-t * 13); return st(np.tanh(2.6 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.exp(-t * 5.5) + .45 * bising(d, 200, 2600) * np.exp(-t * 16))


def gemerlap(d=2.2, n=34):
    """Denting acak berhamburan: indah, ajaib, lega."""
    q = np.random.default_rng(21); y = np.zeros((int(SR * (d + 1)), 2), np.float32)
    for i, t0 in enumerate(np.sort(q.uniform(0, d, n))): k = ting(1568 * 2 ** (q.choice((0, 2, 4, 7, 9, 12, 14)) / 12), .7, 7) * (1 - .8 * t0 / d); s_ = int(t0 * SR); g_ = q.uniform(.15, .85); y[s_:s_ + len(k)] += k * np.array([math.sqrt(1 - g_), math.sqrt(g_)], np.float32) * 1.4
    return y


def kilat(f=1):
    """Kilatan cahaya atau benda berkilau."""
    t = wkt(.55); return st(bising(.55, 2500, 12000) * np.exp(-t * 11) * .5 + np.sin(2 * PI * np.cumsum(2600 * f * np.exp(-t * 3)) / SR) * np.exp(-t * 9) * .5)


def cincin_naik(n=5, f=784):
    """Nada naik berurutan: berhasil, gratis, ketemu."""
    y = np.zeros((int(SR * (n * .07 + .7)), 2), np.float32); [y.__setitem__(slice(int(i * .07 * SR), int(i * .07 * SR) + int(.6 * SR)), y[int(i * .07 * SR):int(i * .07 * SR) + int(.6 * SR)] + ting(f * 2 ** ((0, 2, 4, 7, 9, 12)[i] / 12), .6, 7)[: int(.6 * SR)]) for i in range(n)]; return y


def dengung(d, f=110):
    """Dengung misterius yang mengambang."""
    t = wkt(d); return st(np.sin(2 * PI * f * t + 2.2 * np.sin(2 * PI * .9 * t)) + .5 * np.sin(2 * PI * f * 1.503 * t + 1.7 * np.sin(2 * PI * .7 * t)))


def dengung_drone(d):
    """Dengung kawanan drone."""
    t = wkt(d); return st(sum(np.sign(np.sin(2 * PI * f * t + np.sin(2 * PI * .7 * t + i))) * .2 for i, f in enumerate((186, 191, 223, 279, 283))) + .2 * bising(d, 300, 2400))


def dengung_drone_jauh(d):
    """Dengung drone dari jauh."""
    x = dengung_drone(d)[:, 0]; return st(pita(x, 150, 1500))


def tukik(d=1.40):
    """Kamera menukik dari langit: angin makin cepat, berputar kiri kanan."""
    t = wkt(d); u = t / d; x = 1.0 * bising(d, 150, 600) * u ** .5 + .9 * bising(d, 600, 2200) * u ** 1.2 + .8 * bising(d, 2200, 7500) * u ** 2.6; x *= (1 + .28 * np.sin(2 * PI * np.cumsum(8 + 16 * u) / SR)) * np.minimum(1, (d - t) * 28); g_ = .5 + .42 * np.sin(2 * PI * 1.7 * t); return np.stack([x * np.sqrt(1 - g_), x * np.sqrt(g_)], 1).astype(np.float32)


def gelombang(d=.34):
    """Satu gelombang suara merambat, untuk diagram."""
    t = wkt(d); return st(np.sin(2 * PI * 96 * t) * np.sin(PI * t / d) ** 1.4 + .3 * np.sin(2 * PI * 192 * t) * np.sin(PI * t / d))


def desing():
    """Cahaya atau peluru melesat."""
    t = wkt(.30); return st(np.sin(2 * PI * np.cumsum(900 + 5200 * (t / .30) ** 2) / SR) * np.sin(PI * t / .30) ** .7 + .4 * bising(.30, 4000, 12000) * np.sin(PI * t / .30))


# ------------------------------------------------------------ pemasang: langsung menaruh bunyi di detiknya
def potong(*ts):
    """Wus halus 0,1 detik sebelum tiap pindah gambar: potong(12.3, 14.42)."""
    for t in ts: e(t - .10, wus("p"), "halus", 0, "pindah gambar")


def sampai(t, k, *r, **o):
    """Seperti e(), tetapi PUNCAK bunyinya yang jatuh di detik t. Untuk wus panjang dan riser."""
    return e(t, k, *r, mendarat=len(k) / SR, **o)


def kaki(t0, t1, n, jenis="batu", peran="utama"):
    """n langkah di batu atau kayu dari detik t0 sampai t1."""
    for i, t in enumerate(np.linspace(t0, t1, n)): e(float(t), a(PF + f"footstep/step-{'stone' if jenis == 'batu' else 'wood'}-{i % 4 + 1}.wav", .92 + .05 * (i % 3)), peran, (-.12, .12)[i % 2], "langkah")


def jejak_(t0, t1, n, peran="pendukung", g_=0):
    """n langkah di salju dari detik t0 sampai t1."""
    return [e(float(t), derak(i), peran, g_ + (.12, -.12)[i % 2], "langkah salju") for i, t in enumerate(np.linspace(t0, t1, n))]


def langkah_(t0, t1, n, peran="utama", g_=0):
    """n langkah di tanah dari detik t0 sampai t1."""
    return [e(float(t), tanah(i), peran, g_ + (.10, -.10)[i % 2], "langkah di tanah") for i, t in enumerate(np.linspace(t0, t1, n))]


def burung_(*q):
    """Beberapa kicau: burung_((detik, kiri-kanan), ...)."""
    return [e(t, burung(i % 4 + 1), "pendukung", g_, "burung") for i, (t, g_) in enumerate(q)]


def boom(t, dekat, peran="bintang", i=0, geser=0):
    """Satu ledakan kembang api di detik t. dekat 0 sampai 1."""
    e(t, ledak(dekat, 2.8, i), peran, geser, f"BOOM {dekat}")


def tawa_kucing(t0, n=6):
    """Kucing terkekeh mulai detik t0."""
    for i in range(n): e(t0 + .20 * i, eong(1.75 + .12 * (i % 3))[: int(.17 * SR)], "bintang" if i % 2 == 0 else "utama", .1, "kucing terkekeh")

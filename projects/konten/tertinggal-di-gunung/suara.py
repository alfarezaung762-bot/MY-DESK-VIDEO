# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara dan suasana: uv run suara.py -> assets/suara.wav (sudah tercampur narasi, sekitar -14,5 LUFS).

Dunianya hutan pegunungan: burung dan angin di siang hari, jangkrik di malam hari, sungai jauh yang menggoda, dan peluit.
Rekaman CC0 dari Robj1925/free-sfx-library, sisanya dibuat dari kode."""
import math, os, sys, urllib.parse, urllib.request
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(D, "../../..")); sys.path.insert(0, os.path.join(R, "kit/audio"))
from mixer_sfx import load_stereo
from suara_jelas import SR, Panggung, ekor
C = os.path.join(R, "explore/cache/free-sfx/berkas"); RAW = "https://raw.githubusercontent.com/Robj1925/free-sfx-library/main/sounds/"; os.makedirs(C, exist_ok=True)
PF, SK, SO, LV = "plinkfx/", "sfx-kit/", "soundkit/sfx/", "lavender-cc0-sounds/"
_buf = {}


def a(path, rate=1.0, potong=None):
    """Klip dari perpustakaan CC0; diunduh sekali lalu disimpan di explore/cache."""
    k = (path, rate, potong)
    if k not in _buf:
        f = os.path.join(C, path.replace("/", "__").replace(" ", "_"))
        if not os.path.exists(f): urllib.request.urlretrieve(RAW + urllib.parse.quote(path), f + ".part"); os.replace(f + ".part", f)
        _buf[k] = load_stereo(f, rate=rate, trim=potong)
    return _buf[k].copy()


g = np.random.default_rng(7); wkt = lambda d: np.arange(int(SR * d)) / SR; st = lambda x: np.stack([x, x], 1).astype(np.float32)
def pita(x, lo, hi): X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def bising(d, lo, hi): x = pita(g.normal(size=int(SR * d)), lo, hi); return x / np.abs(x).max()
def detik(nada=2100, d=.07): t = wkt(d); return st(np.sin(2 * PI * nada * t) * np.exp(-t * 90) + .6 * bising(d, 1500, 7000) * np.exp(-t * 160) + .5 * np.sin(2 * PI * 420 * t) * np.exp(-t * 60))
def ting(f=1760, d=1.1, k=5): t = wkt(d); return st(sum(np.sin(2 * PI * f * m * t) / m * np.exp(-t * (k + 3 * m)) for m in (1, 2.02, 3.01)))
def napas(d, naik): t = wkt(d); u = t / d; e = np.sin(PI * u) ** 1.2; return st((bising(d, 700, 3800 if naik else 2300) * (.5 + .5 * (u if naik else 1 - u))) * e)
def seret(d=.45): t = wkt(d); return st(bising(d, 900, 5200) * (1 - t / d) ** 1.3 * (1 + .5 * np.sin(2 * PI * 47 * t)))
def kerucuk(d=.75): t = wkt(d); f = 78 + 26 * np.sin(2 * PI * 2.6 * t) + 16 * np.sin(2 * PI * 7.3 * t); return st(np.tanh(2.5 * np.sin(2 * PI * np.cumsum(f) / SR) * (.55 + .45 * np.sin(2 * PI * 17 * t))) * np.sin(PI * t / d) ** .7 + .25 * bising(d, 200, 1200) * np.sin(PI * t / d))
def cetrek(): t = wkt(.16); return st(bising(.16, 1800, 9000) * (np.exp(-t * 130) + .8 * np.exp(-np.abs(t - .055) * 260)) + .5 * np.sin(2 * PI * 900 * t) * np.exp(-t * 90))
def api(d): t = wkt(d); return st(bising(d, 90, 1500) * (.75 + .25 * np.sin(2 * PI * 9 * t) * np.sin(2 * PI * 3.1 * t)))
def gemuruh(d): t = wkt(d); return st(np.sin(2 * PI * 55 * t) * .5 + .4 * np.sin(2 * PI * 82.6 * t + np.sin(t)) + .25 * bising(d, 200, 700))
def dengkur(d): t = wkt(d); return st(pita(np.sign(np.sin(2 * PI * 25 * t)) * (.6 + .4 * np.sin(2 * PI * .9 * t)), 120, 900) + .15 * bising(d, 200, 1500) * (.5 + .5 * np.sin(2 * PI * 25 * t)))
def pasir(d): return st(bising(d, 2500, 11000) * (.8 + .2 * np.sin(2 * PI * 6 * wkt(d))))
def eong(r=1.0): return a(PF + "creature/cat-meow-2.wav", r)
PI = math.pi

LK = LV + "100-CC0-SFX/"; BG = LV + "25-CC0-bang-sfx/"
p = Panggung(os.path.join(R, "naskah-final/008-tertinggal-di-gunung/suara-final.mp3"), 172.15); e = p.efek
pop = lambda i=0: a(SO + "bubble-pop-ui-tap.wav", 1 + .08 * i)
wus = lambda k="s": a({"s": SO + "bright-cloth-swish.wav", "c": SO + "fast-cloth-whoosh.wav", "b": SO + "sliding-trailer-whoosh.wav", "p": SK + "swishes-and-zips/swish-medium.wav"}[k])
def kaki(t0, t1, n, jenis="batu", peran="utama"):
    for i, t in enumerate(np.linspace(t0, t1, n)): e(float(t), a(PF + f"footstep/step-{'stone' if jenis == 'batu' else 'wood'}-{i % 4 + 1}.wav", .92 + .05 * (i % 3)), peran, (-.12, .12)[i % 2], "langkah")
def potong(*ts):
    for t in ts: e(t - .10, wus("p"), "halus", 0, "pindah gambar")




# ------------------------------------------------------------ bunyi buatan (dari video malam tahun baru)
def massa(d, riang=.3, benih=1, tinggi=1.0):
    """Riuh orang banyak: puluhan suara vokal acak. riang 0 = bergumam, 1 = bersorak."""
    q = np.random.default_rng(benih); t = wkt(d); L, K = np.zeros(len(t)), np.zeros(len(t))
    for i in range(46):
        f0 = tinggi * q.choice((120, 150, 210, 240, 290)) * q.uniform(.9, 1.12) * (1 + .35 * riang); lm = q.uniform(.25, .7) if riang < .6 else q.uniform(.7, 1.7); s = int(q.uniform(0, max(.01, d - lm)) * SR); n = int(lm * SR); u = np.arange(n) / SR; f = f0 * (1 + (.22 if riang > .6 else .06) * np.sin(PI * u / lm) + .015 * np.sin(2 * PI * 5.5 * u)); ph = 2 * PI * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .9 for k in range(1, 9)); F = q.choice((520, 700, 850)); x = pita(x, F * .55, F * 2.6) * np.sin(PI * u / lm) ** .6; pn = q.uniform(0, 1); n = min(n, len(t) - s); L[s:s + n] += x[:n] * (1 - pn); K[s:s + n] += x[:n] * pn
    b = bising(d, 500, 4200) * (.10 + .30 * riang); y = np.stack([L, K], 1); y = y / np.abs(y).max() + b[:, None]; return (y * np.minimum(1, np.minimum(t, d - t) * 6)[:, None]).astype(np.float32)
def derit(d=.5): t = wkt(d); f = 1500 + 500 * np.sin(PI * t / d) + 40 * np.sin(2 * PI * 38 * t); return st(np.tanh(3 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.sin(PI * t / d) ** .5 * (.7 + .3 * np.sin(2 * PI * 38 * t)))
def siram(d=1.6): t = wkt(d); return st(bising(d, 1200, 9500) * np.exp(-t * 2.1) * np.minimum(1, t * 30) * (.8 + .2 * np.sin(2 * PI * 19 * t)))
def terompet(f=392, d=.55): t = wkt(d); fr = f * (1 + .03 * np.sin(2 * PI * 23 * t) * np.exp(-t * 3)); return st(pita(sum(np.sin(2 * PI * k * np.cumsum(fr) / SR) / k ** .6 for k in range(1, 12)), 300, 4200) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 25))
def hentak(d=.60): t = wkt(d); f = 40 + 150 * np.exp(-t * 13); return st(np.tanh(2.6 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.exp(-t * 5.5) + .45 * bising(d, 200, 2600) * np.exp(-t * 16))
def logam(d=.8): t = wkt(d); return st(sum(k * np.sin(2 * PI * f * t) * np.exp(-t * q) for f, k, q in ((618, 1, 6), (1134, .8, 7), (1987, .6, 9), (2874, .5, 12), (4213, .35, 16))) + .7 * bising(d, 1500, 9000) * np.exp(-t * 70))
def gemerlap(d=2.2, n=34):
    q = np.random.default_rng(21); y = np.zeros((int(SR * (d + 1)), 2), np.float32)
    for i, t0 in enumerate(np.sort(q.uniform(0, d, n))): k = ting(1568 * 2 ** (q.choice((0, 2, 4, 7, 9, 12, 14)) / 12), .7, 7) * (1 - .8 * t0 / d); s_ = int(t0 * SR); g_ = q.uniform(.15, .85); y[s_:s_ + len(k)] += k * np.array([math.sqrt(1 - g_), math.sqrt(g_)], np.float32) * 1.4
    return y
def kilat(f=1): t = wkt(.55); return st(bising(.55, 2500, 12000) * np.exp(-t * 11) * .5 + np.sin(2 * PI * np.cumsum(2600 * f * np.exp(-t * 3)) / SR) * np.exp(-t * 9) * .5)


# ------------------------------------------------------------ bunyi musim dingin
def angin(d, siul=.3, benih=2):
    """Angin dingin yang naik turun, dengan siulan tipis di celah."""
    t = wkt(d); q = np.random.default_rng(benih); m = .55 + .3 * np.sin(2 * PI * t / d * 3 + 1) + .15 * np.sin(2 * PI * t / d * 7); x = pita(q.normal(size=len(t)), 160, 900); x /= np.abs(x).max(); f = 620 + 130 * np.sin(2 * PI * t / d * 2) + 40 * np.sin(2 * PI * t / d * 9); w = np.sin(2 * PI * np.cumsum(f) / SR) * (.5 + .5 * pita(q.normal(size=len(t)), 1, 9)); return st(x * m + siul * .35 * w * m ** 2)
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
def gigi(d=.6): t = wkt(d); return st(sum(np.where(t >= t0, np.exp(-(t - t0) * 260) * np.sin(2 * PI * 2300 * (t - t0)), 0) for t0 in np.arange(0, d - .03, .062)) * 1.0 + 0)
def retak(i=0): q = np.random.default_rng(80 + i); t = wkt(.35); return st((q.normal(size=len(t)) * np.exp(-t * 95) + .7 * np.sin(2 * PI * (1900 - 2600 * t) * t) * np.exp(-t * 26) + .5 * np.sin(2 * PI * 210 * t) * np.exp(-t * 30)))
def bruk(d=1.0, berat=1.0): q = np.random.default_rng(12); t = wkt(d); f = 42 + 70 * np.exp(-t * 16); b = pita(q.normal(size=len(t)), 90, 2600); b /= np.abs(b).max(); return st(np.tanh(2.2 * berat * np.sin(2 * PI * np.cumsum(f) / SR) * np.exp(-t * 7)) + .7 * b * np.exp(-t * 8) + .25 * bising(d, 2500, 9000) * np.exp(-np.abs(t - .16) * 9))
def kriet(d=.8, f0=95):
    """Kayu berderit: gesekan tersendat yang nadanya merayap naik."""
    q = np.random.default_rng(int(f0)); t = wkt(d); f = f0 * (1 + .55 * (t / d) ** 1.4 + .05 * np.sin(2 * PI * 5 * t)); ph = np.cumsum(f) / SR; x = (np.mod(ph, 1) < .10).astype(float) * q.uniform(.7, 1, len(t)); y = sum(k * np.convolve(x, np.sin(2 * PI * r * wkt(.02)) * np.exp(-wkt(.02) * 190), "same") for r, k in ((620, 1), (1130, .7), (1850, .45))); return st(y / np.abs(y).max() * np.sin(PI * t / d) ** .5)
def setrum(d=.5): q = np.random.default_rng(4); t = wkt(d); return st(np.tanh(3 * np.sign(np.sin(2 * PI * 100 * t)) * bising(d, 900, 9000)) * (q.random(len(t)) > .1) * np.exp(-t * 6) + .4 * np.sin(2 * PI * 100 * t) * np.exp(-t * 7))
def mati(d=.9): t = wkt(d); f = 420 * np.exp(-t * 3.4) + 40; return st(np.tanh(2 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.exp(-t * 2.2) * np.minimum(1, t * 80))
def mesin(d, f=62): t = wkt(d); g_ = np.mod(np.cumsum(np.full(len(t), f) * (1 + .03 * np.sin(2 * PI * 3 * t))) / SR, 1); return st(pita(np.exp(-g_ * 9) - .3, 50, 1500) + .12 * bising(d, 300, 2200))
def klakson(f=430, d=.35): t = wkt(d); return st(pita(sum(np.sign(np.sin(2 * PI * f * k * t)) for k in (1, 1.26)), 250, 3600) * np.minimum(1, t * 60) * np.minimum(1, (d - t) * 40))
def selip(d=.7): t = wkt(d); f = 1250 - 500 * t / d + 60 * np.sin(2 * PI * 31 * t); return st(.6 * np.tanh(2 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.sin(PI * t / d) ** .6 + .7 * bising(d, 1800, 8500) * (1 - t / d) ** .6)
def desis(d): return st(bising(d, 2600, 9000) * (.8 + .2 * np.sin(2 * PI * 1.7 * wkt(d))))
def cekrek(): t = wkt(.22); return st(bising(.22, 1500, 9000) * (np.exp(-t * 150) + .9 * np.exp(-np.abs(t - .09) * 260)) + .5 * np.sin(2 * PI * 1300 * t) * np.exp(-t * 110))
def cincin_naik(n=5, f=784): y = np.zeros((int(SR * (n * .07 + .7)), 2), np.float32); [y.__setitem__(slice(int(i * .07 * SR), int(i * .07 * SR) + int(.6 * SR)), y[int(i * .07 * SR):int(i * .07 * SR) + int(.6 * SR)] + ting(f * 2 ** ((0, 2, 4, 7, 9, 12)[i] / 12), .6, 7)[: int(.6 * SR)]) for i in range(n)]; return y
sampai = lambda t, k, *r, **o: e(t, k, *r, mendarat=len(k) / SR, **o); jejak_ = lambda t0, t1, n, peran="pendukung", g_=0: [e(float(t), derak(i), peran, g_ + (.12, -.12)[i % 2], "langkah salju") for i, t in enumerate(np.linspace(t0, t1, n))]
gedebuk = lambda r=1.0: a(PF + "world/thud-3.wav", r); tetes = lambda r=1.0: a(PF + "nature/rain-drop-2.wav", r); burung = lambda i: a(PF + f"nature/bird-chirp-{i}.wav")

# ------------------------------------------------------------ bunyi khas gunung
def peluit(d=.30, f=2950): t = wkt(d); tr = .62 + .38 * np.sign(np.sin(2 * PI * 34 * t)); fr = f * (1 + .012 * np.sin(2 * PI * 34 * t)); return st((np.sin(2 * PI * np.cumsum(fr) / SR) + .35 * np.sin(2 * PI * np.cumsum(fr * 1.5) / SR) + .16 * bising(d, 2200, 5200)) * tr * np.minimum(1, t * 90) * np.minimum(1, (d - t) * 40))
def gema(x, n=3, jeda=.30, k=.42): y = np.zeros((len(x) + int(n * jeda * SR), 2), np.float32); [y.__setitem__(slice(int(q * jeda * SR), int(q * jeda * SR) + len(x)), y[int(q * jeda * SR):int(q * jeda * SR) + len(x)] + x * k ** q) for q in range(n + 1)]; return y
def sungai(d, benih=4): q = np.random.default_rng(benih); t = wkt(d); x = pita(q.normal(size=len(t)), 350, 3800); y = pita(q.normal(size=len(t)), 900, 2200); m = pita(np.abs(q.normal(size=len(t))), .1, 9); m = m / (np.abs(m).max() + 1e-9); return st(x / np.abs(x).max() * .7 + y / np.abs(y).max() * (.35 + .65 * np.abs(m)))
def deru(d, benih=6): q = np.random.default_rng(benih); t = wkt(d); x = pita(q.normal(size=len(t)), 45, 1500); y = pita(q.normal(size=len(t)), 1500, 8000); return st(x / np.abs(x).max() + .35 * y / np.abs(y).max())
def jangkrik(d, benih=5): q = np.random.default_rng(benih); t = wkt(d); y = np.zeros(len(t)); [y.__iadd__(k * np.sin(2 * PI * f * t) * (np.sin(2 * PI * r * t + p) > .2) * (np.sin(2 * PI * (r / 17) * t + p) > -.3)) for f, r, p, k in ((4300, 29, 0, 1), (4720, 33, 2, .7), (3900, 24, 4, .5))]; return st(pita(y, 2500, 7000))
def tarik(d=.42, f0=240): t = wkt(d); u = t / d; f = f0 * (1 + .55 * u); gr = np.sin(2 * PI * np.cumsum(38 + 60 * u) / SR) > .55; return st((bising(d, 500, 4200) * (.35 + .65 * gr) + .5 * np.sin(2 * PI * np.cumsum(f) / SR) * gr) * np.sin(PI * u) ** .6)
def nada_telepon(k, d=.13): t = wkt(d); a_, b_ = {"1": (697, 1209), "5": (770, 1336)}[k]; return st((np.sin(2 * PI * a_ * t) + np.sin(2 * PI * b_ * t)) * np.minimum(1, t * 200) * np.minimum(1, (d - t) * 200))
def putus(d=.5): t = wkt(d); return st(np.sign(np.sin(2 * PI * 480 * t)) * .4 * ((t % .25) < .12) * np.minimum(1, (d - t) * 60))
def daun_(d=.20, benih=0): q = np.random.default_rng(60 + benih); t = wkt(d); x = pita(q.normal(size=len(t)), 1800, 9500) * (q.random(len(t)) > .985); x = pita(x, 1500, 10000); x /= np.abs(x).max() + 1e-9; return st(x * np.sin(PI * t / d) ** .5 + .25 * bising(d, 2500, 9000) * np.exp(-t * 18))
def tanah(i=0): q = np.random.default_rng(30 + i); t = wkt(.17); x = pita(q.normal(size=len(t)), 110, 1500); return st(x / np.abs(x).max() * np.exp(-t * 40) + .6 * np.sin(2 * PI * (84 + 6 * (i % 3)) * t) * np.exp(-t * 46))
def geram(d=1.1): t = wkt(d); f = 62 + 14 * np.sin(2 * PI * 1.3 * t); return st(np.tanh(2.6 * np.sin(2 * PI * np.cumsum(f) / SR) * (.5 + .5 * np.sin(2 * PI * 23 * t))) * np.sin(PI * t / d) + .3 * bising(d, 200, 900) * np.sin(PI * t / d))
def kepak(d=.9, laju=13): t = wkt(d); return st(bising(d, 500, 3800) * np.maximum(0, np.sin(2 * PI * laju * t)) ** 2 * (1 - t / d) ** .7)
def dengung(d, f=110): t = wkt(d); return st(np.sin(2 * PI * f * t + 2.2 * np.sin(2 * PI * .9 * t)) + .5 * np.sin(2 * PI * f * 1.503 * t + 1.7 * np.sin(2 * PI * .7 * t)))
def detak_jantung(): t = wkt(.5); return st(np.sin(2 * PI * 52 * t) * np.exp(-t * 16) + .7 * np.sin(2 * PI * 47 * np.maximum(0, t - .20)) * np.exp(-np.maximum(0, t - .20) * 18) * (t > .20))
langkah_ = lambda t0, t1, n, peran="utama", g_=0: [e(float(t), tanah(i), peran, g_ + (.10, -.10)[i % 2], "langkah di tanah") for i, t in enumerate(np.linspace(t0, t1, n))]
burung_ = lambda *q: [e(t, burung(i % 4 + 1), "pendukung", g_, "burung") for i, (t, g_) in enumerate(q)]

# --- 0-6,2 pembuka: tali ditarik, langkah rombongan menjauh, kabut menelan, senyap
p.latar(0, 4.7, angin(5, .12, 3), "tempat", "angin pegunungan", tepi=.05); burung_((.55, -.5), (2.3, .5), (3.2, -.4)); [e(t, tarik(d, f), k, 0, "tali ditarik") for t, d, f, k in ((.02, .42, 230, "bintang"), (.62, .42, 265, "utama"), (1.12, .5, 300, "bintang"))]; e(1.72, a(PF + "ui/tap-3.wav", .8), "utama", 0, "simpul kencang"); [e(float(t), tanah(i) * float(1 - .8 * i / 16), "utama" if i < 6 else "pendukung", (.35, .15, .45)[i % 3], "langkah rombongan menjauh") for i, t in enumerate(np.linspace(.12, 4.55, 17))]
potong(1.92); e(2.95, wus("s"), "pendukung", .2, "menoleh"); sampai(4.72, a(SO + "sliding-trailer-whoosh.wav", .8), "bintang", 0, "kabut menyapu"); e(4.82, hentak(.7), "bintang", 0, "wajah kaget"); e(4.86, pop(3), "utama", 0, "mata terbelalak"); p.latar(4.8, 6.2, angin(2, .5, 5), "sunyi", "tinggal angin", tepi=.1)
# --- 6,2-16,9 kenangan, sendirian, buntu
p.latar(6.2, 9.78, angin(4, .1, 7), "sunyi", "siang tenang", tepi=.1); burung_((6.4, .5), (7.7, -.4), (9.0, .4)); e(7.05, massa(.9, 1, 3, .9), "utama", -.3, "temannya tertawa"); e(8.40, wus("s"), "utama", -.3, "menunjuk jalan"); e(8.72, pop(2), "pendukung", -.2, "lima menit lagi"); langkah_(6.4, 9.6, 9, "pendukung", .2)
e(9.78, a(SO + "epic-descending-riser.wav", 1.5), "bintang", 0, "semua lenyap"); p.latar(9.86, 13.3, angin(4, .45, 9), "tempat", "angin sepi", geser_db=1, tepi=.08); e(10.62, pop(3), "utama", 0, "sadar sendirian"); e(11.08, wus("s"), "utama", 0, "berbalik"); e(11.50, tanah(3), "utama", 0, "mendarat"); e(12.15, a(SO + "two-tone-hint-chime.wav"), "pendukung", 0, "kiri atau kanan")
potong(13.3); e(13.9, wus("s"), "utama", -.3, "lengan terulur"); e(14.12, pop(1), "bintang", -.3, "asal pilih kiri"); potong(14.62); langkah_(14.66, 15.8, 7, "utama"); [e(t, daun_(.2, i), "pendukung", g_, "daun tersenggol") for i, (t, g_) in enumerate(((14.9, -.4), (15.3, .4), (15.65, -.3)))]; potong(15.88); e(16.18, daun_(.32, 7), "bintang", 0, "mentok semak"); e(16.22, kepak(.8), "utama", .3, "burung kabur"); e(16.5, a(PF + "world/thud-2.wav", 1.2), "pendukung", 0, "buntu")
# --- 16,9-29 berteriak, sungai, tahan
e(17.06, napas(.16, True), "pendukung", 0, "ambil napas"); e(17.22, gema(massa(.55, 1, 11, .72), 4, .34, .5), "bintang", 0, "teriakan bergema"); [e(t, wus("s"), "pendukung", g_, "gelombang suara") for t, g_ in ((17.30, -.3), (17.62, .3))]; p.latar(18.42, 21.8, angin(4, .6, 13), "tempat", "yang menjawab cuma angin", geser_db=3, tepi=.12); [e(t, daun_(.25, 20 + i), "pendukung", g_, "daun terbang") for i, (t, g_) in enumerate(((18.8, -.5), (19.4, .3), (19.8, .6)))]; e(20.42, wus("s"), "pendukung", .3, "menoleh"); p.latar(20.55, 24.62, sungai(5), "tempat", "sungai dari lembah", geser_db=2, tepi=.4); e(20.86, pop(2), "utama", .3, "mendengar sungai")
langkah_(22.0, 24.5, 8, "utama", .1); p.latar(21.8, 24.6, angin(3, .1, 15), "sunyi", "angin", tepi=.2); e(24.98, selip(.35), "bintang", .1, "terpeleset di tepi"); e(25.04, tarik(.35, 190), "utama", 0, "ditahan tasnya"); e(25.08, pop(3), "utama"); e(25.46, a(PF + "world/thud-3.wav", 1.1), "bintang", 0, "TAHAN"); potong(26.14); p.latar(26.14, 27.9, sungai(3, 8), "tempat", "sungai kecil", geser_db=3, tepi=.1); langkah_(26.2, 27.95, 6, "pendukung"); sampai(28.2, wus("b"), "utama", 0, "kamera turun ke jurang"); p.latar(27.6, 29.0, deru(2), "tempat", "air terjun", geser_db=6, tepi=.25); e(28.56, hentak(.5), "utama", 0, "air terjun")
# --- 29-45,3 berhenti dan lingkaran pencarian
langkah_(29.05, 32.95, 15, "utama"); p.latar(29.0, 33.05, angin(5, .35, 17), "tempat", "gelisah", tepi=.05); [e(t, wus("s"), "pendukung", g_, "berbalik arah") for t, g_ in ((29.75, .3), (30.5, -.3), (31.2, .3), (31.9, -.3))]; e(33.10, gedebuk(1.2), "bintang", 0, "BERHENTI"); e(33.98, tanah(9), "utama", 0, "duduk"); burung_((34.3, .5), (36.3, -.5)); p.latar(33.3, 36.9, angin(4, .05, 19), "sunyi", "tenang", tepi=.3); e(34.62, napas(.9, True), "bintang", 0, "tarik napas"); e(35.52, napas(.85, False), "utama", 0, "buang napas"); [e(t, detik(1500), "utama", 0, "jari menggeleng") for t in (35.96, 36.2, 36.44)]
potong(36.9); langkah_(37.2, 40.7, 13, "pendukung"); [e(37.6 + .62 * i, ting(660 * 2 ** (i / 12), .5, 7), "utama" if i % 2 == 0 else "pendukung", 0, "lingkaran makin luas") for i in range(6)]; e(41.02, a(SO + "sparkle-1.wav"), "bintang", 0, "kembali ke jalur"); langkah_(41.2, 44.4, 10, "pendukung", -.2); e(43.98, massa(.8, 1, 23, 1.0), "utama", -.2, "pendaki lain menyapa"); e(44.1, pop(2), "utama", 0, "melambai"); burung_((42.0, .5), (43.2, -.5)); p.latar(36.9, 45.3, angin(9, .05, 21), "sunyi", "angin", tepi=.3)
# --- 45,3-61,8 telepon
p.latar(45.3, 59.2, angin(14, .08, 25), "sunyi", "hutan berkabut", tepi=.2); e(45.86, pop(1), "utama", 0, "punya ide"); e(46.99, ting(1568, .7), "bintang", 0, "penanda lokasi muncul"); potong(48.15); e(48.4, a(PF + "ui/tap-1.wav"), "pendukung", 0, "layar menyala"); [e(t, nada_telepon(k), "bintang", 0, "menekan " + k) for t, k in ((49.60, "1"), (49.84, "1"), (50.10, "5"))]; e(51.30, a(PF + "ui/tap-2.wav"), "utama", 0, "panggil"); [e(t, a(PF + "ui/tap-3.wav", .8 - .08 * i), "utama", .3, "garis sinyal padam") for i, t in enumerate((53.25, 53.55, 53.85))]; e(54.10, putus(.55), "bintang", 0, "sinyal hilang")
potong(54.85); e(56.32, terompet(196, .45), "bintang", 0, "sepuluh persen"); [e(t, detik(980), "utama", 0, "baterai berkedip") for t in (56.75, 57.2)]; e(58.02, mati(.5), "utama", 0, "layar dimatikan"); e(58.5, wus("s"), "utama", 0, "masuk saku"); e(59.18, gemerlap(.9, 14), "utama", 0, "tempat terbuka"); p.latar(59.2, 61.8, angin(3, .02, 27), "sunyi", "padang", tepi=.2); burung_((59.5, .5), (60.9, -.4)); [e(60.05 + .22 * i, ting(784 * 2 ** ((0, 4, 7, 12)[i] / 12), .5, 7), "bintang" if i == 3 else "utama", .3, "garis sinyal naik") for i in range(4)]
# --- 61,8-72,9 peluit
p.latar(61.8, 72.9, angin(11, .08, 29), "sunyi", "hutan", tepi=.2); e(62.46, pop(3), "utama", 0, "teringat"); sampai(64.1, wus("b"), "utama", 0, "kamera ke dada"); [e(64.55 + .22 * i, a(SO + "sparkle-1.wav", 1.2 + .1 * i), "utama" if i % 2 == 0 else "halus", 0, "gesper berkilau") for i in range(3)]; e(66.60, a(PF + "ui/tap-3.wav", 1.3), "bintang", 0, "peluit dilepas"); e(67.50, cincin_naik(4), "utama", 0, "ternyata ada"); potong(68.02)
for i, t in enumerate((68.50, 68.84, 69.18, 70.60, 70.94, 71.28)): e(t, gema(peluit(.26), 3, .36, .40), "bintang" if i % 3 != 1 else "utama", 0, "tiupan peluit")
e(68.78, kepak(1.1), "utama", -.4, "burung beterbangan"); e(69.72, napas(.5, True), "utama", 0, "ambil napas")
# --- 72,9-82,6 gelap dan dingin
p.latar(72.9, 76.5, angin(4, .15, 31), "tempat", "sore", tepi=.2); burung_((73.1, .5), (74.0, -.5)); p.latar(75.6, 82.6, jangkrik(7), "tempat", "jangkrik malam", geser_db=0, tepi=.8); e(76.44, a(SO + "epic-descending-riser.wav", .9), "utama", 0, "hari menggelap"); potong(77.12); e(77.5, geram(1.3), "bintang", -.3, "geraman palsu"); [e(t, daun_(.25, 40 + i), "utama", -.3, "semak bergerak") for i, t in enumerate((77.35, 78.3))]; e(79.04, pop(4), "utama", -.2, "ternyata kunang-kunang"); e(79.10, gemerlap(.7, 10), "pendukung", 0, "terbang"); potong(79.7); e(79.78, dengung(.9, 98) * np.linspace(0, 1, int(.9 * SR))[:, None], "bintang", .3, "sosok putih"); e(80.6, wus("c"), "utama", .3, "ternyata kain"); potong(81.10); [e(t, napas(.7, False), k, 0, "napas mengembun") for t, k in ((81.14, "bintang"), (81.95, "utama"))]; e(81.52, gigi(.5), "utama", 0, "gigi gemeretuk")
# --- 82,6-89,9 tenda dan jas hujan
p.latar(82.6, 84.62, jangkrik(3, 8), "sunyi", "jangkrik", tepi=.2); e(83.80, wus("s"), "utama", 0, "menunjuk"); e(83.96, gemerlap(.8, 12), "bintang", .3, "bayangan tenda"); potong(84.62); p.latar(84.62, 87.52, api(3), "tempat", "api unggun", geser_db=4, tepi=.08); [e(t, massa(.8, 1, 50 + i, .95), k, g_, "tertawa di kemah") for i, (t, k, g_) in enumerate(((84.75, "bintang", -.3), (85.7, "utama", .3), (86.9, "pendukung", 0)))]; potong(87.52); p.latar(87.52, 89.9, angin(3, .2, 33), "sunyi", "angin", tepi=.1); e(87.85, a(PF + "ui/page-turn-1.wav"), "utama", 0, "merogoh tas"); e(88.40, wus("c"), "utama", 0, "ditarik"); e(88.78, a(SO + "fast-cloth-whoosh.wav", .8), "bintang", 0, "jas hujan mengembang"); e(89.24, pop(1), "utama")
# --- 89,9-106,1 merakit
p.latar(89.9, 106.1, jangkrik(17, 9), "sunyi", "senja", tepi=.4); [e(t, ting(f, .5, 7), k, g_, "dua pohon") for t, f, k, g_ in ((90.54, 880, "utama", -.4), (90.76, 1109, "bintang", .4))]; e(91.8, wus("s"), "pendukung", 0, "jongkok"); [e(t, tarik(.36, f), k, 0, "tali sepatu dilepas") for t, f, k in ((92.04, 280, "bintang"), (92.5, 330, "utama"))]; e(93.42, wus("c"), "utama", 0, "jas hujan dibentang"); langkah_(93.5, 94.05, 4, "pendukung"); [e(t, tarik(.40, f), k, g_, "ikatan dikencangkan") for t, f, k, g_ in ((94.42, 220, "bintang", -.4), (95.0, 240, "utama", .4))]; e(95.52, a(PF + "ui/tap-3.wav", .8), "utama", 0, "terikat")
langkah_(96.05, 96.95, 6, "pendukung", -.2); sampai(97.4, wus("b"), "utama", 0, "kamera memutar"); e(96.98, tarik(.7, 170), "bintang", 0, "kain ditarik miring"); p.latar(97.9, 100.2, angin(3, .7, 35), "tempat", "angin terhadang", geser_db=5, tepi=.2); [e(t, gedebuk(r), "bintang", g_, "batu menindih") for t, r, g_ in ((99.36, 1.0, -.1), (99.70, .85, .2))]
potong(100.2); [e(101.42 + .27 * i, daun_(.34, 60 + i), "bintang" if i in (0, 4) else "utama", (-.2, .2)[i % 2], "daun ditumpuk") for i in range(6)]; e(102.72, wus("s"), "pendukung", 0, "melompat"); e(103.06, daun_(.4, 70), "utama", 0, "duduk di atas daun"); e(103.46, a(SO + "fast-cloth-whoosh.wav", 1.2), "utama", 0, "alas diangkat"); e(103.62, dengung(1.5, 82), "utama", 0, "panas tersedot"); [e(103.7 + .28 * i, st(np.sin(2 * PI * np.cumsum(620 - 380 * wkt(.22) / .22) / SR) * np.exp(-wkt(.22) * 9)), "pendukung", (-.3, .3)[i % 2], "panah panas turun") for i in range(5)]; e(105.46, daun_(.4, 80), "bintang", 0, "alas kembali"); e(105.7, ting(1175, .6), "utama", 0, "lebih hangat")
# --- 106,1-125,6 menggigil dan kacau
p.latar(106.1, 121.6, jangkrik(16, 11), "sunyi", "tengah malam", tepi=.4); p.latar(106.1, 118.25, angin(13, .4, 37), "sunyi", "angin dingin", geser_db=3, tepi=.3); [e(t, gigi(d), k, 0, "gigi gemeretuk") for t, d, k in ((106.4, .6, "utama"), (107.55, .7, "bintang"), (108.5, .5, "pendukung"), (111.2, .6, "utama"), (112.95, .6, "utama"), (114.2, .6, "bintang"))]; [e(t, a(PF + "ui/tap-3.wav", 1.5), k, .1, "ritsleting meleset") for t, k in ((109.12, "bintang"), (109.62, "utama"), (110.12, "bintang"))]; potong(108.72, 110.92); e(111.2, st(np.sin(2 * PI * 740 * wkt(.5)) * np.exp(-wkt(.5) * 6)), "pendukung", 0, "garis getar muncul"); e(115.04, st(np.sin(2 * PI * 880 * wkt(1.6)) * np.minimum(1, (1.6 - wkt(1.6)) * 3)), "bintang", 0, "garisnya datar"); [e(t, detak_jantung(), k, 0, "jantung melambat") for t, k in ((115.9, "utama"), (116.75, "pendukung"))]; [e(t, terompet(330, .28), k, 0, "tanda bahaya") for t, k in ((117.15, "utama"), (117.6, "bintang"), (118.0, "utama"))]
p.latar(118.25, 121.6, dengung(4, 92), "tempat", "dunia berputar", geser_db=4, tepi=.2); e(118.78, gemerlap(1.2, 16), "utama", 0, "bintang pusing"); [e(t, wus("b"), "pendukung", g_, "oleng") for t, g_ in ((119.4, -.5), (120.4, .5))]; e(121.58, a(SO + "glassy-tension-riser.wav"), "utama", 0, "mendadak panas"); p.latar(121.6, 124.88, api(4), "tempat", "panas palsu", geser_db=4, tepi=.05); [e(121.9 + .42 * i, wus("s"), "pendukung", (-.2, .2)[i % 2], "kipas-kipas") for i in range(3)]; e(123.60, wus("c"), "bintang", 0, "jaket dilempar"); e(124.88, bruk(.8, .7), "bintang", 0, "kembali dingin"); e(124.96, gigi(.5), "utama", 0, "menggigil lagi"); p.latar(124.9, 133.3, jangkrik(9, 12), "sunyi", "malam", tepi=.1)
# --- 125,6-146 hangat sampai pagi
[e(t - .10, wus("s"), "pendukung", g_, "baju melayang") for t, g_ in ((126.42, .5), (126.86, -.5), (127.34, .5), (128.10, -.5))]; [e(t, pop(i), "bintang" if i in (0, 3) else "utama", 0, "satu lapis lagi") for i, t in enumerate((126.42, 126.86, 127.34, 128.10))]; e(129.6, wus("c"), "utama", 0, "sarung diangkat"); e(130.72, pop(2), "bintang", 0, "kepala tertutup"); e(131.7, a(SO + "bright-cloth-swish.wav", .9), "utama", 0, "memeluk lutut"); e(132.8, napas(.8, False), "utama", 0, "lega"); potong(133.36); p.latar(133.36, 136.2, jangkrik(3, 14) , "tempat", "malam berlalu", geser_db=2, tepi=.2); e(133.5, a(SO + "sliding-trailer-whoosh.wav", .6), "utama", 0, "bintang berputar"); burung_((135.3, -.5), (135.7, .5), (136.0, 0))
p.latar(136.2, 140.3, angin(5, .05, 41), "sunyi", "pagi", tepi=.2); burung_((136.5, .5), (137.2, -.5), (138.1, .3), (139.4, -.3), (141.2, .5), (143.6, -.5)); sampai(139.0, a(SO + "sliding-trailer-whoosh.wav", .7), "utama", 0, "kabut tersapu"); e(138.62, wus("c"), "bintang", 0, "sarung dilempar"); e(138.98, tanah(2), "utama", 0, "berdiri"); e(139.1, massa(.6, 1, 61, .8), "utama", 0, "menggeliat"); sampai(142.4, wus("b"), "utama", 0, "padang terbuka"); e(141.0, gemerlap(1.5, 18), "pendukung", 0, "lautan awan"); langkah_(140.4, 142.8, 7, "pendukung"); p.latar(140.3, 155.9, angin(16, .03, 43), "sunyi", "angin padang", tepi=.3); e(143.52, a(PF + "ui/tap-1.wav"), "utama", 0, "telepon menyala"); e(144.88, cincin_naik(5, 988), "bintang", 0, "satu garis sinyal")
# --- 146-155,9 dibalas
e(146.56, a(PF + "ui/tap-2.wav"), "utama", 0, "kirim lokasi"); e(146.98, a(PF + "ui/tap-3.wav", 1.2), "bintang", 0, "terkirim"); e(147.06, a(SO + "fast-cloth-whoosh.wav", 1.2), "utama", 0, "penanda melesat"); e(147.9, ting(2093, .7), "pendukung", 0, "sampai"); potong(148.05)
for i, t in enumerate((148.72, 149.06, 149.40, 150.42, 150.76)): e(t, gema(peluit(.26), 3, .36, .38), "bintang" if i in (0, 2, 4) else "utama", 0, "tiupan peluit")
e(151.18, wus("p"), "utama", -.4, "kamera menoleh"); [e(t, gema(peluit(.26, 2600), 2, .30, .35), "bintang" if i in (0, 2, 4) else "utama", -.4, "peluit balasan") for i, t in enumerate((151.36, 151.70, 152.04, 152.70, 153.02))]; e(152.5, pop(2), "utama", -.3, "temannya muncul"); potong(153.38); langkah_(153.4, 154.6, 11, "utama", -.2); e(153.9, massa(1.4, 1, 71, 1.0), "utama", 0, "temannya bersorak"); e(154.94, pop(3), "bintang", 0, "melongo")
# --- 155,9-172,15 ternyata dan penutup
potong(155.9); langkah_(156.1, 159.8, 13, "pendukung", -.3); burung_((156.3, .5), (159.2, -.5)); [e(157.62 + .13 * i, ting(880 * 2 ** ((0, 2, 4, 5, 7, 9, 11, 12, 14)[i] / 12), .35, 9), "utama" if i in (0, 4, 8) else "pendukung", -.05 * i, "jejak langkah") for i in range(9)]; e(158.95, a(LV + "bb - Slide Whistle (Aug 2021)/Flutter Drop.wav"), "bintang", 0, "ternyata dekat"); p.latar(155.9, 160.0, angin(5, .04, 45), "sunyi", "hutan", tepi=.2)
potong(160.02); p.latar(160.02, 163.6, sungai(4, 15), "tempat", "sungai deras", geser_db=5, tepi=.12); w = deru(6, 9); w *= np.interp(np.arange(len(w)) / SR, [0, 2.2, 3.4, 6], [.08, .45, 1, .85])[:, None].astype(np.float32); p.latar(160.4, 166.0, w, "tempat", "gemuruh air terjun", geser_db=9, tepi=.3); sampai(163.7, a(SO + "sliding-trailer-whoosh.wav", .6), "bintang", 0, "menukik"); e(163.5, hentak(.9), "bintang", 0, "jurang"); e(165.0, gemerlap(1.0, 12), "pendukung", 0, "pelangi")
potong(166.0); p.latar(166.0, 172.15, angin(7, .03, 47), "sunyi", "padang", tepi=.3); burung_((166.3, .5), (167.4, -.5)); e(167.7, wus("s"), "pendukung", 0, "melirik curiga"); [e(t, pop(i), "bintang" if i in (0, 3) else "utama", g_, "saling tunjuk") for i, (t, g_) in enumerate(((168.50, -.4), (168.78, -.2), (169.06, .2), (169.34, .4)))]; e(169.7, massa(.7, 1, 81, .95), "pendukung", 0, "protes"); e(170.42, wus("p"), "utama", 0, "mendekat"); [e(t, a(PF + "ui/tap-2.wav", 1.1), k, 0, "menunjuk komentar") for t, k in ((170.98, "bintang"), (171.45, "utama"))]


def jaga_kata(sisa=5.0, paling=10.0):
    """Kecilkan efek dan latar hanya selama kata yang tertutup, sampai kata itu minimal `sisa` dB lebih keras di pita bicara."""
    import json, re
    K = json.loads(re.search(r"\[.*\]", open(os.path.join(D, "kata.js"), encoding="utf8").read(), re.S)[0]); pt = lambda x: pita(x.mean(1), 300, 4000); G = np.zeros(p.n); dk = lambda db: 10 ** (db * p.bicara / 20); V, E = pt(p.vo), pt(p.ef * dk(-3.0) + p.lt * dk(-4.0)); n = 0
    for k in K:
        i, j = int(k["a"] * SR), int(k["z"] * SR); r = 10 * np.log10(((V[i:j] ** 2).mean() + 1e-12) / ((E[i:j] ** 2).mean() + 1e-12))
        if r < sisa: G[max(0, i - int(.03 * SR)):j] = np.minimum(G[max(0, i - int(.03 * SR)):j], -min(paling, sisa - r)); n += 1
    w = np.hanning(int(.07 * SR)); G = np.convolve(G, w / w.sum(), "same"); m = (10 ** (G / 20)).astype(np.float32)[:, None]; p.ef *= m; p.lt *= m; print("kata yang dijaga:", n)


for _ in range(2): jaga_kata()
print(p.jadi(os.path.join(D, "assets/suara.wav")))

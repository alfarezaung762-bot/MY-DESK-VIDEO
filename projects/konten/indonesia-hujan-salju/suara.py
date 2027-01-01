# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara dan suasana: uv run suara.py -> assets/suara.wav (sudah tercampur narasi, sekitar -14,5 LUFS).

Dunianya dingin: angin tipis, langkah berderak di salju, es yang tumbuh, lalu tetes lelehan saat matahari kembali.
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
p = Panggung(os.path.join(R, "naskah-final/007-indonesia-hujan-salju/suara-final.mp3"), 135.0); e = p.efek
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

# --- 0-6,6 kamar: tidur menggigil, es tumbuh di kasur, terbangun kaget, lari membuka jendela
p.latar(0, 4.24, angin(5, .5), "tempat", "angin di celah jendela", geser_db=1, tepi=.03); e(0, retak(1), "bintang", 0, "es menusuk di kasur"); e(.02, es_tumbuh(1.05), "utama", 0, "es menjalar", geser_db=2); [e(t, retak(i + 2), k, g_, "pecahan es menusuk") for i, (t, k, g_) in enumerate(((.24, "utama", -.4), (.46, "utama", .4), (.70, "pendukung", -.2)))]
e(.30, gigi(.6), "utama", 0, "gigi gemeretuk saat tidur"); sampai(1.62, wus("b"), "utama", 0, "kamera melayang di atas selimut"); e(1.62, gigi(.45), "bintang", 0, "gigi gemeretuk"); e(1.32, napas(.6, False), "utama", 0, "napas berasap"); e(2.14, pop(4), "bintang", 0, "mata terbelalak"); e(2.18, napas(.5, True), "utama", 0, "tersentak bangun"); e(2.62, wus("c"), "utama", -.2, "selimut dibuka"); e(2.80, gedebuk(1.2), "pendukung", -.2, "turun dari kasur"); e(3.12, gedebuk(1.5), "pendukung", 0, "sampai di jendela"); e(3.0, es_tumbuh(1.0, 60, 9), "utama", -.2, "kaca berembun beku")
e(4.18, a(PF + "mechanic/door-open-4.wav"), "utama", 0, "jendela dibuka"); e(4.27, bruk(.7, .5), "bintang", 0, "jendela terhempas"); e(4.29, siram(1.3), "utama", 0, "salju menyembur masuk"); p.latar(4.27, 12.3, angin(6, .25, 7), "tempat", "luar yang bersalju", geser_db=1, tepi=.06); e(4.52, pop(3), "utama", 0, "mata membelalak"); e(4.85, gemerlap(1.8, 22), "pendukung", 0, "kemilau salju")
# --- 6,6-18,55 halaman dan sentuhan pertama
# terbangan keluar jendela sampai satu Bekasi terlihat: puncak wus jatuh tepat saat kamera menembus kusen (7,44)
q_ = a(SO + "sliding-trailer-whoosh.wav", .8); e(7.44, q_, "bintang", 0, "melesat keluar jendela", mendarat=float(np.abs(q_).max(1).argmax()) / SR); e(6.68, wus("s"), "pendukung", 0, "kamera mendekat"); e(7.46, siram(1.1), "utama", 0, "salju menyembur"); e(7.56, massa(.6, .9, 21, 1.5), "pendukung", 0, "tetangga heboh"); e(8.02, wus("c"), "utama", 0, "naik ke atas genteng"); e(8.38, derak(3, .3), "pendukung", .3, "salju di genteng"); e(9.02, retak(6), "pendukung", .4, "tritisan es")
e(9.24, wus("s"), "pendukung", -.4, "lewat pohon mangga"); e(9.62, derak(6, .35), "utama", -.3, "salju di dahan mangga"); sampai(10.42, a(SO + "glassy-reverse-sweep.wav"), "utama", 0, "naik menuju pemandangan kota"); e(10.42, hentak(.8), "bintang", 0, "satu Bekasi putih"); e(10.46, gemerlap(1.9, 32), "utama", 0, "kota berkilau"); e(10.50, pop(2), "pendukung", 0, "label")
p.latar(9.9, 12.3, massa(4, .55, 25, 1.25), "sunyi", "warga di alun-alun", geser_db=2, tepi=.45); [e(t, klakson(f, d), "halus", g_, "klakson jauh") for t, f, d, g_ in ((11.28, 392, .22, .5), (11.98, 494, .16, -.4))]; e(11.62, ting(1568, 1.0), "pendukung", .2, "kilau terakhir")
potong(12.3, 14.42, 17.38); p.latar(12.3, 18.55, angin(6, .15, 7), "sunyi", "angin", geser_db=2, tepi=.1); e(13.05, derak(1, .24), "bintang", .1, "jari mencolek salju"); e(13.6, wus("s"), "pendukung", 0, "jari diangkat"); e(14.44, a(SO + "two-tone-hint-chime.wav"), "utama", 0, "tunggu"); e(15.02, a(PF + "world/thud-2.wav", 1.1), "bintang", 0, "INI SALJU"); e(15.62, pop(1), "utama"); e(16.42, a(SO + "two-tone-hint-chime.wav", .8), "pendukung", 0, "kok bisa"); e(17.40, a(PF + "jump/spring-2.wav", .8), "utama", 0, "di Bekasi pula"); e(17.88, pop(0), "utama")
# --- 18,55-32 fakta dan suhu jatuh
potong(18.55, 21.62, 24.86); e(18.6, wus("b"), "utama", 0, "bola dunia berputar"); p.latar(18.6, 20.1, st(bising(3, 300, 1500)), "sunyi", "putaran", tepi=.2); e(20.05, a(PF + "world/thud-3.wav", 1.6), "bintang", 0, "pin menancap"); e(20.45, desis(.7), "utama", 0, "garis khatulistiwa menyala"); e(20.55, cincin_naik(5), "utama"); e(21.7, ting(1175, 1.2), "pendukung", 0, "gunung"); e(23.42, pop(1), "utama", 0, "Puncak Jaya")
e(25.0, a(PF + "jump/spring-1.wav"), "utama", -.2, "melompat"); e(25.36, wus("s"), "utama", -.1, "payung dibuka"); [e(t, tetes(r), k, .1, "es menetes") for t, r, k in ((25.15, 1, "utama"), (25.42, 1.2, "pendukung"), (25.70, .95, "utama"), (25.95, 1.3, "pendukung"), (26.18, 1.1, "utama"))]; sampai(26.98, desis(.9) * np.linspace(0, 1, int(SR * .9))[:, None], "utama", .4, "matahari memanas"); e(27.0, siram(.5), "pendukung", 0, "mendesis")
potong(27.4); [e(t, burung(i + 1), "pendukung", g_, "burung") for i, (t, g_) in enumerate(((27.6, -.5), (28.5, .5), (29.2, -.3)))]; e(28.2, a(SO + "glassy-tension-riser.wav"), "halus", 0, "tegang"); e(29.84, a(LV + "bb - Slide Whistle (Aug 2021)/Flutter Drop.wav"), "bintang", 0, "suhu anjlok"); e(30.1, angin(1.9, .4, 3) * np.linspace(.2, 1, int(SR * 1.9))[:, None], "utama", 0, "angin menyapu"); e(30.45, es_tumbuh(1.0, 100, 12), "utama", 0, "kampung membeku"); e(31.28, bruk(.8, .8), "bintang", 0, "minus tiga"); e(31.3, gigi(.55), "utama", 0, "gigi")
# --- 32-46,1 warga heboh
potong(33.62, 35.62, 36.95); p.latar(32.0, 37.9, massa(6, .85, 3, 1.35), "tempat", "warga heboh", geser_db=2, tepi=.08); jejak_(32.05, 33.55, 11, "utama"); jejak_(33.66, 35.55, 14, "utama"); e(32.08, massa(1.1, 1, 8, 1.4), "utama", 0, "sorak"); e(34.1, wus("s"), "utama", 0, "jaket parasut"); e(34.92, a(PF + "ui/page-turn-1.wav"), "pendukung", 0, "sandal"); [e(t, a(PF + "footstep/step-wood-2.wav", 1.5), "pendukung", 0, "jepret sandal") for t in (34.95, 35.2, 35.45)]
e(36.0, wus("p"), "pendukung", 0, "caping turun"); e(36.54, gedebuk(1.3), "bintang", 0, "caping mendarat"); e(36.6, massa(.5, 1, 9, 1.6), "utama", 0, "anak bersorak"); e(37.38, cekrek(), "bintang", 0, "cekrek"); e(37.66, cekrek(), "utama", .1, "cekrek")
potong(37.9, 41.02); p.latar(37.9, 42.95, massa(7, .3, 5), "tempat", "obrolan antrean", geser_db=2, tepi=.1); p.latar(37.9, 42.95, a(LV + "40-cc0-water-splash-slime-sfx/loop_bubbles_1.ogg"), "sunyi", "kuah mendidih", geser_db=4, tepi=.1); [e(t, a(SO + "glass-3.wav", 1.8 + .15 * (i % 2)), "utama" if i % 3 == 0 else "pendukung", .4, "sendok mangkuk") for i, t in enumerate((38.05, 38.25, 38.45, 38.95, 39.1))]; e(39.5, wus("b"), "utama", 0, "kamera naik"); e(41.05, siram(1.2), "utama", 0, "uap panas"); e(41.55, pop(2), "bintang", 0, "mangkuk"); e(42.3, napas(.5, True), "pendukung", 0, "menghirup kuah")
potong(42.95, 44.55); jejak_(43.0, 44.5, 12, "pendukung", -.2); p.latar(42.95, 44.55, st(bising(3, 500, 4200)), "tempat", "baskom meluncur", geser_db=5, tepi=.04); e(43.05, massa(1.3, 1, 15, 1.5), "utama", 0, "teriak senang"); e(44.6, a(SO + "sparkle-1.wav"), "bintang", 0, "kacamata hitam"); e(44.95, terompet(523, .25), "halus", 0); p.latar(44.55, 46.1, massa(4, .4, 16, 1.3), "sunyi", "santai", geser_db=2, tepi=.05); e(45.2, wus("s"), "pendukung", 0, "melambai"); e(45.3, cincin_naik(5, 988), "utama", 0, "gratis")
# --- 46,1-52 tanda bahaya
p.latar(46.1, 52.0, angin(6, .4, 17), "tempat", "angin mengencang", geser_db=2, tepi=.1); e(46.36, a(SO + "epic-descending-riser.wav", 1.3), "bintang", 0, "TAPI"); e(46.74, a(PF + "ui/tap-1.wav", .8), "utama", 0, "jari teracung"); potong(47.72, 50.25); [e(t, massa(.6, .9, 20 + i, 1.5), "pendukung", g_, "warga masih gembira") for i, (t, g_) in enumerate(((47.8, -.3), (48.9, .3)))]; jejak_(47.95, 50.0, 7)
[e(t, setrum(.16), "utama", .4, "lampu berkedip") for t in (50.36, 50.52, 51.22)]; e(50.64, derak(4, .3), "utama", .5, "salju meluncur"); e(50.98, bruk(1.0), "bintang", .4, "salju atap jatuh"); e(51.06, pop(3), "utama", 0, "terkejut")
# --- 52-60,3 jalan licin
p.latar(52.0, 60.3, angin(6, .2, 19), "sunyi", "angin", geser_db=1, tepi=.1); [e(t, selip(.32), k, .3, "sandal selip") for t, k in ((52.1, "bintang"), (52.75, "utama"), (53.4, "pendukung"))]; e(52.2, selip(1.7), "utama", -.4, "mobil berputar"); e(53.62, klakson(410, .4), "pendukung", -.4, "klakson"); e(53.9, ting(2637, .8), "utama", 0, "sebening kaca")
potong(54.4, 57.3, 59.2); p.latar(54.4, 57.3, mesin(3, 74), "tempat", "ban berputar", geser_db=2, tepi=.05); p.latar(54.4, 56.5, st(bising(3, 2200, 8000)), "sunyi", "serpih es", geser_db=4, tepi=.05); [e(t, selip(.5), "utama", -.3, "ban selip") for t in (54.55, 55.4)]; e(56.55, bruk(.6, .7), "bintang", .4, "ban salju mendarat"); e(56.72, logam(.5), "utama", .4, "paku ban"); [e(56.8 + .09 * i, retak(i), "pendukung", .4, "paku menggigit es") for i in range(6)]
p.latar(57.3, 58.3, mesin(2, 88), "tempat", "motor", geser_db=4, tepi=.05); e(57.9, selip(.35), "utama", 0, "ban goyang"); e(58.18, selip(.9), "bintang", 0, "SREEET"); e(58.42, logam(.7), "utama", .4, "motor rebah"); e(58.46, gedebuk(.9), "utama", 0, "terduduk"); e(58.6, st(np.sin(2 * PI * np.cumsum(900 - 500 * wkt(.6)) / SR) * np.sin(PI * wkt(.6) / .6)), "pendukung", 0, "meluncur berputar")
[e(t, klakson(f, d), k, g_, "klakson") for t, f, d, k, g_ in ((59.24, 392, .30, "bintang", -.4), (59.50, 523, .18, "utama", .4), (59.70, 440, .34, "utama", -.2), (59.98, 587, .22, "pendukung", .5))]; p.latar(59.2, 60.3, mesin(2, 46), "tempat", "mesin menunggu", geser_db=2, tepi=.05)
# --- 60,3-65,7 kabel dan listrik padam
p.latar(60.3, 65.08, angin(6, .5, 23), "tempat", "badai", geser_db=3, tepi=.1); e(60.6, es_tumbuh(1.9, 90, 31), "utama", 0, "es membungkus kabel"); [e(t, kriet(d, f), k, g_, "tiang berderit") for t, d, f, k, g_ in ((61.35, .8, 62, "bintang", -.2), (62.2, .6, 74, "utama", .2))]; potong(62.95); [e(t, setrum(d), k, -.5, "gardu memercik") for t, d, k in ((63.05, .5, "bintang"), (63.32, .4, "utama"), (63.58, .3, "utama"))]
[e(63.30 + 1.72 * (i / 12) ** .9, a(PF + "ui/tap-3.wav", .7), "utama" if i % 3 == 0 else "pendukung", (-.4, .4)[i % 2], "lampu padam") for i in range(13)]; e(65.06, mati(), "bintang", 0, "gelap"); [e(t, pop(4), "pendukung", 0, "mata berkedip") for t in (65.34, 65.52)]
# --- 65,7-71,1 plafon
e(65.74, a(PF + "ui/tap-2.wav", .8), "bintang", 0, "senter menyala"); p.latar(65.7, 71.1, angin(6, .35, 29), "sunyi", "angin di atap", geser_db=3, tepi=.1); potong(66.82, 70.18); [e(t, kriet(d, f), k, g_, "plafon berderit") for t, d, f, k, g_ in ((66.95, .7, 70, "utama", .1), (67.90, 1.0, 58, "bintang", 0), (68.85, .7, 82, "utama", .2), (69.6, .8, 66, "bintang", 0))]; [e(t, a(PF + "alert/heartbeat-2.wav"), "utama", 0, "jantung") for t in (68.5, 69.1, 69.95)]
[e(67.3 + .42 * i, st(bising(.18, 2500, 8000) * np.exp(-wkt(.18) * 16)), "halus", .1, "debu jatuh") for i in range(6)]; e(70.22, retak(3), "bintang", .2, "plafon pecah"); e(70.60, bruk(1.0), "bintang", .3, "BRUK"); e(70.34, pop(3), "utama", 0, "kaget")
# --- 71,1-83,6 salju basah dan atap
potong(71.1); [e(t, tetes(r), "pendukung", .4, "menetes") for t, r in ((71.4, 1), (71.85, 1.15), (72.3, .9), (74.0, 1.1), (74.5, .95))]; e(71.25, derak(5, .3), "utama", -.4, "salju kering"); e(71.98, a(PF + "world/splash-1.wav"), "utama", .4, "salju basah"); e(72.72, kriet(.5, 88), "utama", 0, "pikulan melengkung"); e(73.20, gedebuk(.8), "bintang", .4, "ember jatuh berat"); e(73.24, a(PF + "world/splash-2.wav"), "utama", .4, "air muncrat"); e(73.0, napas(.5, True), "pendukung", 0, "terbebani")
potong(75.1, 78.52, 81.66); p.latar(75.1, 78.52, a(PF + "nature/rain-loop-2.wav"), "tempat", "hujan di genteng", geser_db=3, tepi=.15); [e(t, wus("p"), "utama", g_, "air mengalir turun") for t, g_ in ((77.5, -.4), (77.65, .4))]; p.latar(78.52, 83.6, angin(6, .3, 37), "tempat", "salju menumpuk", geser_db=0, tepi=.15); [e(t, derak(i, .35), "pendukung", (-.3, .3)[i % 2], "salju bertambah") for i, t in enumerate((78.8, 79.4, 80.0))]
e(79.5, a(PF + "jump/spring-1.wav"), "utama", 0, "bangun dari sofa"); e(79.95, gedebuk(1.5), "pendukung", 0, "menahan balok"); [e(t, kriet(d, f), k, 0, "balok melengkung") for t, d, f, k in ((80.5, .7, 72, "utama"), (81.55, .9, 60, "bintang"), (82.3, .45, 86, "utama"))]; e(82.74, retak(7), "bintang", 0, "balok patah"); e(82.80, bruk(1.2, 1.3), "bintang", 0, "atap ambruk"); e(82.95, derak(8, .4), "utama", 0, "salju berhamburan")
# --- 83,6-96,8 sawah
potong(83.6, 87.68, 89.62); p.latar(83.6, 89.7, st(bising(5, 700, 5200) * (.5 + .5 * np.sin(2 * PI * .5 * wkt(5)) ** 2)), "sunyi", "padi bergesek", geser_db=3, tepi=.2); [e(t, burung(i % 4 + 1), "pendukung" if i % 2 else "utama", (-.5, .5)[i % 2], "burung") for i, t in enumerate((83.75, 84.7, 85.9, 86.9, 88.3))]; p.latar(83.6, 89.7, a(LV + "40-cc0-water-splash-slime-sfx/loop_water_01.ogg"), "sunyi", "air sawah", geser_db=0, tepi=.2); e(87.78, cincin_naik(4), "utama", 0, "suhu ideal")
e(89.74, angin(1.6, .5, 41) * np.linspace(.3, 1, int(SR * 1.6))[:, None], "utama", 0, "dingin menyapu"); e(89.85, es_tumbuh(1.05, 130, 43), "bintang", 0, "sawah membeku"); e(90.3, bruk(.7, .6), "utama", 0, "nol derajat"); potong(91.0, 93.2); p.latar(91.0, 93.2, a(LV + "40-cc0-water-splash-slime-sfx/loop_bubbles_1.ogg"), "tempat", "di dalam sel", geser_db=0, tepi=.1); [e(91.2 + .13 * i, retak(i), "utama" if i % 2 == 0 else "pendukung", (-.4, .4, 0)[i % 3], "kristal tumbuh") for i in range(6)]; [e(t, a(PF + f"creature/slime-blob-{i + 1}.wav"), "bintang" if i == 0 else "utama", g_, "sel pecah") for i, (t, g_) in enumerate(((91.95, 0), (92.2, -.3), (92.5, .3)))]
p.latar(93.2, 96.8, angin(5, .5, 47), "tempat", "sawah beku", geser_db=1, tepi=.15); e(93.45, a(SO + "epic-descending-riser.wav", 1.5), "utama", 0, "sedih"); potong(94.02, 95.55); [e(94.35 + .13 * i + .64, gedebuk(1.5 + .1 * (i % 3)), "utama" if i % 3 == 0 else "pendukung", .3, "mangga jatuh") for i in range(9)]; e(95.65, a(PF + "world/thud-2.wav", .7), "bintang", 0, "gagal panen")
# --- 96,8-107,2 rumah dingin dan arang
potong(96.8, 100.02, 102.36); p.latar(96.8, 103.55, angin(6, .6, 53), "tempat", "angin masuk", geser_db=1, tepi=.1); [e(t, gigi(.55), k, 0, "gigi gemeretuk") for t, k in ((97.05, "utama"), (98.35, "utama"), (99.45, "bintang"))]; [e(t, napas(.7, False), "pendukung", 0, "napas") for t in (97.6, 98.9)]; [e(t, angin(1.0, .9, 55 + i) * np.sin(PI * wkt(1.0))[:, None], "utama", g_, "angin lewat ventilasi") for i, (t, g_) in enumerate(((100.1, -.3), (100.95, .3), (101.6, 0)))]
[e(102.5 + .30 * i, kriet(.16, 120), "utama", .1, "kipas membeku") for i in range(3)]; e(102.95, a(LV + "bb - Slide Whistle (Aug 2021)/Flutter Drop.wav"), "utama", 0, "cuma kipas")
potong(103.55); p.latar(103.55, 107.2, desis(4), "sunyi", "gas merayap", geser_db=4, tepi=.2); e(104.24, a(SK + "notifications/notification-failure-thud.wav"), "bintang", 0, "SILANG"); e(104.26, gedebuk(.8), "utama"); [e(t, wus("p"), "pendukung", 0, "menggeleng") for t in (104.6, 104.95)]; [e(t, a(PF + "alert/heartbeat-1.wav"), "utama", 0, "bahaya") for t in (105.4, 106.0, 106.6)]; e(105.86, a(SO + "glassy-tension-riser.wav", 1.2), "utama", 0, "gas beracun")
# --- 107,2-116,5 mencair
p.latar(107.2, 110.4, angin(5, .3, 61), "tempat", "angin terakhir", geser_db=0, tepi=.4); sampai(110.30, a(SO + "glassy-reverse-sweep.wav"), "utama", 0, "awan membelah"); e(110.30, gemerlap(1.8, 26), "utama", 0, "cahaya matahari"); e(110.32, hentak(.7), "bintang", 0, "matahari muncul"); potong(111.02, 112.62, 114.55); p.latar(110.6, 122.0, a(PF + "nature/bird-chirp-2.wav"), "sunyi", "burung", geser_db=-2, tepi=.6); e(111.5, massa(1.0, 1, 63, 1.35), "bintang", 0, "sorak lega")
[e(111.2 + .23 * i, tetes(.9 + .1 * (i % 4)), "pendukung", (-.4, .4, 0)[i % 3], "genteng menetes") for i in range(14)]; e(112.64, derak(9, .4), "utama", 0, "salju meluncur"); e(113.0, bruk(1.0), "bintang", 0, "salju genteng jatuh"); [e(t, a(PF + f"creature/slime-blob-{i}.wav"), "bintang", g_, "sandal ke lumpur") for t, i, g_ in ((115.02, 1, -.1), (115.60, 3, .1))]; e(115.04, a(PF + "world/splash-1.wav"), "utama", 0, "lumpur muncrat"); e(116.0, a(PF + "creature/slime-blob-4.wav"), "pendukung", 0, "becek")
# --- 116,5-129 jemuran
potong(116.5, 119.95, 121.85, 123.02, 124.1, 127.12); [e(float(t), a(PF + f"creature/slime-blob-{i % 4 + 1}.wav", 1.5), "pendukung", 0, "langkah becek") for i, t in enumerate(np.linspace(116.7, 118.3, 6))]; [e(t, burung(i % 4 + 1), "utama" if i == 0 else "pendukung", g_, "burung pagi") for i, (t, g_) in enumerate(((116.6, .5), (117.7, -.5), (119.2, .4)))]; e(118.5, gedebuk(1.2), "utama", .2, "ember ditaruh"); e(118.75, wus("s"), "utama", 0, "meregangkan badan"); e(120.72, wus("s"), "utama", 0, "baju dikibas"); [e(t, a(PF + "ui/tap-2.wav", 1.2), "bintang", g_, "jepitan") for t, g_ in ((121.32, -.1), (121.48, .1))]
e(121.98, massa(.55, 1, 70, 1.7)[: int(.5 * SR)], "bintang", .3, "tetangga berteriak"); e(122.05, pop(2), "utama", .3, "menunjuk"); e(122.98, wus("b"), "utama", 0, "mendongak"); e(123.1, a(BG + "cannon_01.ogg", .5), "bintang", 0, "guntur jauh"); p.latar(122.6, 129.0, angin(6, .5, 71), "tempat", "angin datang lagi", geser_db=2, tepi=.6); e(124.22, a(PF + "world/thud-2.wav", 1.0), "bintang", 0, "melongo"); e(124.3, pop(3), "utama")
e(125.12, wus("c"), "bintang", 0, "menyambar baju"); e(125.27, a(PF + "ui/tap-3.wav", 1.4), "utama", 0, "jepitan lepas"); [e(125.66 + .155 * i, a(PF + f"creature/slime-blob-{i % 4 + 1}.wav", 1.6), "utama", (-.1, .1)[i % 2], "lari di lumpur") for i in range(9)]; e(127.3, napas(.7, False), "utama", 0, "menghela napas"); e(127.86, a(PF + "ui/tap-1.wav", .7), "pendukung"); e(128.5, cincin_naik(3), "pendukung", 0, "panas lebih enak")
# --- 129-135 penutup
potong(129.0, 131.95); p.latar(129.0, 135.0, angin(6, .15, 81), "sunyi", "salju turun", geser_db=2, tepi=.3); e(130.1, gemerlap(1.2, 14), "pendukung", 0, "butir salju turun"); e(131.24, ting(2093, .7), "bintang", 0, "mendarat di hidung"); e(131.32, pop(3), "utama"); e(132.1, wus("s"), "utama", 0, "menunjuk penonton"); e(132.2, pop(1), "bintang", 0, "kamu bakal ngapain"); e(133.95, massa(.95, 1, 90, 1.35), "utama", 0, "warga melambai"); e(134.08, pop(2), "utama", 0, "komentar"); e(134.55, a(SO + "glockenspiel-success-chime.wav"), "pendukung", 0, "penutup")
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

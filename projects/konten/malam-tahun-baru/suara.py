# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara dan suasana: uv run suara.py -> assets/suara.wav (sudah tercampur narasi, sekitar -14,5 LUFS).

Gagasannya mengikuti pelajaran videonya: kilatan yang jauh tidak langsung berbunyi. Ledakannya baru terdengar 3 detik,
lalu 2, lalu 1, dan di alun-alun bersamaan dengan cahayanya. Makin dekat, ledakannya makin berat dan jernih.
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
p = Panggung(os.path.join(R, "naskah-final/006-malam-tahun-baru-2027/suara-final.mp3"), 152.6); e = p.efek
pop = lambda i=0: a(SO + "bubble-pop-ui-tap.wav", 1 + .08 * i)
wus = lambda k="s": a({"s": SO + "bright-cloth-swish.wav", "c": SO + "fast-cloth-whoosh.wav", "b": SO + "sliding-trailer-whoosh.wav", "p": SK + "swishes-and-zips/swish-medium.wav"}[k])
def kaki(t0, t1, n, jenis="batu", peran="utama"):
    for i, t in enumerate(np.linspace(t0, t1, n)): e(float(t), a(PF + f"footstep/step-{'stone' if jenis == 'batu' else 'wood'}-{i % 4 + 1}.wav", .92 + .05 * (i % 3)), peran, (-.12, .12)[i % 2], "langkah")
def potong(*ts):
    for t in ts: e(t - .10, wus("p"), "halus", 0, "pindah gambar")


# ------------------------------------------------------------ bunyi buatan
def ledak(dekat=1.0, d=2.6, i=0):
    """Ledakan di langit. dekat 0 = gemuruh jauh yang redup, 1 = tepat di atas kepala dengan gemeretak."""
    q = np.random.default_rng(100 + i); t = wkt(d); f = 34 + (46 + 18 * dekat) * np.exp(-t * 9); dn = np.sin(2 * PI * np.cumsum(f) / SR) * np.exp(-t * (3.2 - .6 * dekat)) * np.minimum(1, t * (60 + 500 * dekat))
    b = pita(q.normal(size=len(t)), 40, 320 + 5200 * dekat ** 1.6); b /= np.abs(b).max(); b *= np.exp(-t * (4.5 + 5 * dekat)) * np.minimum(1, t * (40 + 900 * dekat)); gm = pita(q.normal(size=len(t)), 30, 170); gm /= np.abs(gm).max(); gm *= np.exp(-t * 1.5) * np.minimum(1, t * 7)
    x = dn + (.35 + .55 * dekat) * b + .55 * gm
    if dekat > .55:                                                                                         # gemeretak bunga api yang jatuh
        for t0 in np.sort(q.uniform(.35, min(d - .1, 1.9), int(70 * dekat))): n = int(.012 * SR); s = int(t0 * SR); x[s:s + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 420) * .16 * dekat * (1 - (t0 - .35) / 1.9)
    y = np.stack([x, np.concatenate([np.zeros(int(.011 * SR)), x[:-int(.011 * SR)]])], 1); r = int(.19 * SR); z = y.copy(); z[r:] += .34 * y[:-r]; z[2 * r:] += .16 * y[:-2 * r]; return (np.tanh(1.25 * z / np.abs(z).max()) * np.linspace(1, 0, len(z))[:, None] ** .15).astype(np.float32)


def jangkrik(d):
    t = wkt(d); x = np.zeros(len(t))
    for f, r, ph, k in ((4350, 2.1, 0, .6), (4720, 1.7, .4, .45), (3980, 1.3, .9, .4)): x += k * np.sin(2 * PI * f * t) * np.clip(np.sin(2 * PI * 31 * t + ph), 0, 1) * (np.sin(2 * PI * r * t + ph) > -.15)
    return st(pita(x, 2500, 7000) + .05 * bising(d, 300, 2500))


def desis_kawat(d):
    q = np.random.default_rng(5); t = wkt(d); x = .45 * bising(d, 3500, 13000) * (.8 + .2 * np.sin(2 * PI * 11 * t))
    for t0 in q.uniform(0, d - .02, int(95 * d)): n = int(.007 * SR); s = int(t0 * SR); x[s:s + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 700) * q.uniform(.3, 1)
    return st(x / np.abs(x).max())


def pancuran(d): t = wkt(d); return st(.7 * bising(d, 900, 9000) * (.85 + .15 * np.sin(2 * PI * 7 * t)) + .3 * bising(d, 120, 700) + .35 * desis_kawat(d)[:, 0])
def bara(d):
    q = np.random.default_rng(9); x = .16 * bising(d, 120, 1200)
    for t0 in q.uniform(0, d - .05, int(6 * d)): n = int(.03 * SR); s = int(t0 * SR); x[s:s + n] += q.normal(size=n) * np.exp(-np.arange(n) / SR * 210) * q.uniform(.2, .9)
    return st(x)


def massa(d, riang=.3, benih=1, tinggi=1.0):
    """Riuh orang banyak: puluhan suara vokal acak. riang 0 = bergumam, 1 = bersorak."""
    q = np.random.default_rng(benih); t = wkt(d); L, K = np.zeros(len(t)), np.zeros(len(t))
    for i in range(46):
        f0 = tinggi * q.choice((120, 150, 210, 240, 290)) * q.uniform(.9, 1.12) * (1 + .35 * riang); lm = q.uniform(.25, .7) if riang < .6 else q.uniform(.7, 1.7); s = int(q.uniform(0, max(.01, d - lm)) * SR); n = int(lm * SR); u = np.arange(n) / SR; f = f0 * (1 + (.22 if riang > .6 else .06) * np.sin(PI * u / lm) + .015 * np.sin(2 * PI * 5.5 * u)); ph = 2 * PI * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k ** .9 for k in range(1, 9)); F = q.choice((520, 700, 850)); x = pita(x, F * .55, F * 2.6) * np.sin(PI * u / lm) ** .6; pn = q.uniform(0, 1); n = min(n, len(t) - s); L[s:s + n] += x[:n] * (1 - pn); K[s:s + n] += x[:n] * pn
    b = bising(d, 500, 4200) * (.10 + .30 * riang); y = np.stack([L, K], 1); y = y / np.abs(y).max() + b[:, None]; return (y * np.minimum(1, np.minimum(t, d - t) * 6)[:, None]).astype(np.float32)


def hitungan(i):                                                                                             # ribuan orang meneriakkan satu suku kata bersama
    q = np.random.default_rng(40 + i); d = .62; t = wkt(d); x = np.zeros(len(t))
    for _ in range(38): f = q.choice((130, 165, 220, 262, 310)) * q.uniform(.94, 1.06); s = int(q.uniform(0, .05) * SR); u = t[: len(t) - s]; y = sum(np.sin(2 * PI * f * k * (1 - .06 * u) * u) / k for k in range(1, 8)); x[s:] += y * np.sin(PI * np.minimum(1, u / d)) ** .5
    return st(pita(x, 350, 2300) + 0) * .9


def bel(d=.9): t = wkt(d); return st(sum(np.sin(2 * PI * f * t) * np.exp(-t * k) for f, k in ((2350, 5), (3520, 7), (5870, 10))) * (1 - .5 * (np.sin(2 * PI * 14 * t) > .2) * (t < .35)))
def rantai(d): t = wkt(d); return st(bising(d, 1500, 6500) * (.25 + .75 * np.clip(np.sin(2 * PI * 13 * t), 0, 1) ** 6) + .35 * bising(d, 200, 900))
def derit(d=.5): t = wkt(d); f = 1500 + 500 * np.sin(PI * t / d) + 40 * np.sin(2 * PI * 38 * t); return st(np.tanh(3 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.sin(PI * t / d) ** .5 * (.7 + .3 * np.sin(2 * PI * 38 * t)))
def kilat(f=1): t = wkt(.55); return st(bising(.55, 2500, 12000) * np.exp(-t * 11) * .5 + np.sin(2 * PI * np.cumsum(2600 * f * np.exp(-t * 3)) / SR) * np.exp(-t * 9) * .5)
def dengung(d): t = wkt(d); return st(sum(np.sign(np.sin(2 * PI * f * t + np.sin(2 * PI * .7 * t + i))) * .2 for i, f in enumerate((186, 191, 223, 279, 283))) + .2 * bising(d, 300, 2400))
def dengung_halus(d): x = dengung(d)[:, 0]; return st(pita(x, 150, 1500))
def terompet(f=392, d=.55): t = wkt(d); fr = f * (1 + .03 * np.sin(2 * PI * 23 * t) * np.exp(-t * 3)); return st(pita(sum(np.sin(2 * PI * k * np.cumsum(fr) / SR) / k ** .6 for k in range(1, 12)), 300, 4200) * np.minimum(1, t * 40) * np.minimum(1, (d - t) * 25))
def siram(d=1.6): t = wkt(d); return st(bising(d, 1200, 9500) * np.exp(-t * 2.1) * np.minimum(1, t * 30) * (.8 + .2 * np.sin(2 * PI * 19 * t)))
def kriuk(): q = np.random.default_rng(3); x = np.zeros(int(.30 * SR)); [x.__setitem__(slice(s, s + 500), x[s:s + 500] + q.normal(size=500) * np.exp(-np.arange(500) / 90) * q.uniform(.4, 1)) for s in q.integers(0, len(x) - 500, 16)]; return st(x)
def siulan(i, d=.78):                                                                                         # garis cahaya melesat naik: siulan yang menanjak lalu menipis sebelum ledakan
    t = wkt(d); u = t / d; f = (900 + 90 * (i % 4)) * (1 + 1.35 * u ** .7) + 14 * np.sin(2 * PI * 21 * t); x = np.sin(2 * PI * np.cumsum(f) / SR) + .25 * np.sin(4 * PI * np.cumsum(f) / SR)
    return st((.55 * x + .8 * bising(d, 2200, 9000)) * np.minimum(1, t * 14) * (1 - u) ** .55 * (.45 + .55 * np.sin(PI * u)))
def tawa_kucing(t0, n=6):
    for i in range(n): e(t0 + .20 * i, eong(1.75 + .12 * (i % 3))[: int(.17 * SR)], "bintang" if i % 2 == 0 else "utama", .1, "kucing terkekeh")
def boom(t, dekat, peran="bintang", i=0, geser=0): e(t, ledak(dekat, 2.8, i), peran, geser, f"BOOM {dekat}")


# --- 0-9,2 pembuka: satu terbangan tanpa potongan
def tukik(d=1.40):                                                                                            # angin kamera yang menukik: makin cepat, makin tinggi, berputar kiri kanan
    t = wkt(d); u = t / d; x = 1.0 * bising(d, 150, 600) * u ** .5 + .9 * bising(d, 600, 2200) * u ** 1.2 + .8 * bising(d, 2200, 7500) * u ** 2.6; x *= (1 + .28 * np.sin(2 * PI * np.cumsum(8 + 16 * u) / SR)) * np.minimum(1, (d - t) * 28); g_ = .5 + .42 * np.sin(2 * PI * 1.7 * t); return np.stack([x * np.sqrt(1 - g_), x * np.sqrt(g_)], 1).astype(np.float32)
def hentak(d=.60): t = wkt(d); f = 40 + 150 * np.exp(-t * 13); return st(np.tanh(2.6 * np.sin(2 * PI * np.cumsum(f) / SR)) * np.exp(-t * 5.5) + .45 * bising(d, 200, 2600) * np.exp(-t * 16))
def logam(d=.8): t = wkt(d); return st(sum(k * np.sin(2 * PI * f * t) * np.exp(-t * q) for f, k, q in ((618, 1, 6), (1134, .8, 7), (1987, .6, 9), (2874, .5, 12), (4213, .35, 16))) + .7 * bising(d, 1500, 9000) * np.exp(-t * 70))
def gemerlap(d=2.2, n=34):
    q = np.random.default_rng(21); y = np.zeros((int(SR * (d + 1)), 2), np.float32)
    for i, t0 in enumerate(np.sort(q.uniform(0, d, n))): k = ting(1568 * 2 ** (q.choice((0, 2, 4, 7, 9, 12, 14)) / 12), .7, 7) * (1 - .8 * t0 / d); s_ = int(t0 * SR); g_ = q.uniform(.15, .85); y[s_:s_ + len(k)] += k * np.array([math.sqrt(1 - g_), math.sqrt(g_)], np.float32) * 1.4
    return y
sampai = lambda t, k, *r, **o: e(t, k, *r, mendarat=len(k) / SR, **o)
# di tengah pesta: ledakan dekat langsung terdengar, lalu menjauh saat kamera menukik ke kampung
p.latar(0, 2.1, massa(4, .95, 21), "tempat", "alun-alun bersorak", geser_db=2, tepi=.06); [boom(t, d, k, 80 + i, s) for i, (t, d, k, s) in enumerate(((.02, 1.0, "utama", 0), (.44, .9, "pendukung", -.5), (.68, .9, "pendukung", .5), (.99, 1.0, "utama", -.2), (1.24, .95, "pendukung", .3)))]
e(.57, logam(), "utama", .55, "angka 6 lepas dari gantungannya"); e(.66, derit(.45), "pendukung", .55, "angka 6 berayun"); sampai(1.45, a(SO + "glassy-reverse-sweep.wav"), "utama", 0, "ditarik ke lubang angka nol"); e(1.45, hentak(), "bintang", 0, "menembus angka nol"); e(1.47, tukik(), "utama", 0, "menukik ke kampung", geser_db=1)
[e(t - .05, wus("p"), "pendukung", g_, "lewat di bawah lampu gantung") for t, g_ in ((2.16, -.6), (2.31, .6), (2.48, -.6), (2.69, .6))]; [e(t, massa(.55, 1, 31 + i, 1.55), "utama", g_, "tetangga bersorak") for i, (t, g_) in enumerate(((2.12, -.6), (2.38, .6)))]
e(2.78, seret(.26), "utama", 0, "kamera mengerem"); e(2.89, a(PF + "world/thud-3.wav", 1.2), "bintang", 0, "berhenti di depan wajah"); e(2.93, pop(3), "utama", 0, "terkejut"); e(2.96, a(SO + "bright-cloth-swish.wav"), "pendukung", 0, "kertas warna tersapu"); p.latar(3.0, 23.4, jangkrik(6), "sunyi", "jangkrik", tepi=.3)
e(3.29, wus("c"), "utama", 0, "menunjuk penonton"); e(3.44, pop(1), "utama", 0, "kamu"); e(4.02, pop(2), "bintang", 0, "satu jari"); e(4.46, a(PF + "world/thud-2.wav", 1.3), "utama", 0, "misi"); e(4.50, a(SO + "sparkle-1.wav"), "pendukung"); e(4.95, wus("b"), "utama", 0, "kamera memutar ke punggung"); e(5.40, wus("s"), "pendukung", .2, "menunjuk langit")
sampai(6.70, siulan(1, .95), "halus", 0, "garis cahaya melesat naik"); e(6.70, kilat(1.15), "bintang", 0, "langit pecah jadi emas"); e(6.72, hentak(.8), "utama", 0, "dada bergetar"); e(6.86, gemerlap(), "pendukung", 0, "hujan emas"); e(6.95, massa(1.2, 1, 33, 1.2), "utama", 0, "tetangga takjub")
potong(7.74); e(7.70, cetrek(), "bintang", -.3, "kertas warna menyembur"); e(7.76, cetrek(), "utama", .3); e(7.84, massa(1.5, 1, 34, 1.3), "pendukung", 0, "bersorak"); [boom(t, .6, k, 86 + i, s) for i, (t, k, s) in enumerate(((7.92, "pendukung", 0), (8.24, "halus", -.4), (8.50, "halus", .4), (8.78, "halus", 0)))]; e(8.86, terompet(523, .30), "utama", .3, "terompet tahun baru"); boom(9.72, .3, "halus", 90)
# --- jagung
potong(9.15, 11.72); p.latar(9.15, 14.05, bara(4), "tempat", "bara", geser_db=2); e(9.75, wus("s"), "pendukung", 0, "jagung diangkat"); e(10.52, a(PF + "world/thud-3.wav", 1.3), "utama", 0, "jagung ditaruh"); e(10.56, siram(1.3), "bintang", 0, "mendesis"); e(11.95, a(SO + "two-tone-hint-chime.wav", .8), "utama", 0, "awas"); [e(12.28 + .21 * i, wus("p"), "pendukung", (-.2, .2)[i % 2], "telunjuk") for i in range(4)]; e(13.3, pop(1), "utama", 0, "senyum")
# --- kembang api kawat
potong(14.05, 15.86, 18.12, 21.02); p.latar(14.05, 23.4, bara(4), "sunyi", "bara"); e(14.18, wus("c"), "utama", -.2, "tangan maju"); e(14.72, siram(.5), "bintang", -.2, "kawat berkilau"); p.latar(14.8, 20.2, desis_kawat(3), "tempat", "desis kawat", geser_db=5, tepi=.08); e(16.0, a(SO + "sparkle-1.wav", 1.1), "utama", -.2); e(18.4, a(PF + "magic/sparkle-2.wav"), "utama", .1); e(20.12, siram(.35), "bintang", -.2, "habis"); e(20.42, pop(3), "utama", 0, "puk")
for t in (21.15, 21.62, 22.5): q = wkt(.42); e(t, st(np.sin(2 * PI * 4300 * q) * (np.sin(2 * PI * 30 * q) > 0) * np.sin(PI * q / .42)), "pendukung", .3, "jangkrik canggung")
e(22.05, wus("p"), "utama", 0, "menatap kawat hangus")
# --- gang
potong(23.45, 26.12, 27.55, 29.0); p.latar(23.45, 29.0, massa(5, .75, 3, 1.5), "tempat", "anak-anak bersorak", geser_db=0, tepi=.1); p.latar(23.45, 29.0, pancuran(3), "sunyi", "air mancur jauh"); e(23.72, wus("c"), "utama", 0, "menoleh"); e(24.98, a(PF + "jump/spring-2.wav"), "utama", 0, "loncat senang"); e(26.28, a(PF + "footstep/step-wood-1.wav"), "pendukung"); e(26.62, bel(), "bintang", .2, "bel sepeda"); p.latar(26.95, 29.0, rantai(2), "tempat", "kayuhan", geser_db=3, tepi=.1); e(27.02, wus("s"), "utama", .2, "meluncur")
p.latar(29.0, 40.1, pancuran(4), "tempat", "air mancur cahaya", geser_db=3, tepi=.1); p.latar(29.0, 40.1, massa(6, .8, 4, 1.5), "sunyi", "anak-anak", geser_db=2, tepi=.1); e(29.02, siram(1.2), "bintang", 0, "menyembur"); e(29.27, pop(1), "utama"); [e(t, massa(.7, 1, 10 + i, 1.6), "utama", s, "sorak anak") for i, (t, s) in enumerate(((29.6, -.4), (30.6, .4)))]; e(37.0, massa(.7, 1, 12, 1.6), "halus", 0, "sorak anak")
potong(31.8, 34.55, 36.85); e(32.35, eong(1.1), "bintang", .1, "meong"); e(33.95, pop(2), "utama", 0, "mata bulat"); e(34.7, a(SO + "sparkle-1.wav"), "utama", 0, "pantulan di mata"); e(36.0, wus("s"), "pendukung", 0, "pita tertiup"); [e(37.95 + .285 * i, wus("p"), "pendukung", (-.2, .2)[i % 2], "menggeleng") for i in range(3)]; e(39.05, a(SO + "two-tone-hint-chime.wav", 1.1), "utama", 0, "menatap langit")
# --- kilatan pertama: cahaya dulu, suara belakangan
potong(40.1, 42.55, 45.05); p.latar(40.1, 50.5, jangkrik(6), "sunyi", "jangkrik", geser_db=-1, tepi=.2); e(40.28, kilat(.8), "bintang", 0, "kilatan merah"); e(40.5, a(SO + "glassy-tension-riser.wav"), "pendukung", 0, "tegang", mendarat=0); e(43.4, a(SO + "sparkle-1.wav", .8), "utama"); e(44.95, kilat(.85), "utama", 0, "kilatan kedua"); [e(t, a(PF + "ui/tap-1.wav", .8), "utama", 0, "hitungan") for t in (45.16, 45.82, 46.72)]
boom(48.50, .42, "bintang", 1); e(48.52, wus("c"), "utama", 0, "tersentak"); e(48.72, eong(1.3), "pendukung", .5, "kucing kaget"); e(49.1, a(SO + "two-tone-hint-chime.wav", .8), "pendukung", 0, "kok telat"); [e(49.45 + .16 * i, st(bising(.08, 1500, 6000) * np.sin(PI * wkt(.08) / .08)), "pendukung", -.2, "garuk kepala") for i in range(5)]
# --- balkon
potong(50.5, 53.12, 55.40, 58.62); p.latar(50.5, 59.7, jangkrik(6), "sunyi", "jangkrik", tepi=.2); e(50.52, a(PF + "mechanic/door-open-4.wav"), "utama", 0, "pintu balkon"); kaki(50.65, 51.7, 6, "kayu"); e(52.2, a(PF + "world/thud-3.wav", 1.5), "pendukung", 0, "pegang pagar"); e(53.36, kilat(1.05), "bintang", .1, "kilatan hijau"); e(55.25, kilat(1.1), "utama", 0, "kilatan hijau lagi"); [e(t, a(PF + "ui/tap-1.wav", .8 + .08 * i), "bintang", 0, "hitungan") for i, t in enumerate((55.50, 56.40, 57.44))]
boom(58.18, .45, "bintang", 2); e(58.20, wus("c"), "pendukung"); e(58.74, a(PF + "alert/ding-correct-1.wav"), "pendukung", 0, "sama persis")
# --- cahaya lawan suara
def gelombang(d=.34): t = wkt(d); return st(np.sin(2 * PI * 96 * t) * np.sin(PI * t / d) ** 1.4 + .3 * np.sin(2 * PI * 192 * t) * np.sin(PI * t / d))
def desing(): t = wkt(.30); return st(np.sin(2 * PI * np.cumsum(900 + 5200 * (t / .30) ** 2) / SR) * np.sin(PI * t / .30) ** .7 + .4 * bising(.30, 4000, 12000) * np.sin(PI * t / .30))
potong(59.75, 63.88, 66.02); e(60.15, ledak(.6, 1.2, 7), "utama", 0, "ledakan kecil"); [e(60.42 + .34 * i, gelombang(), "utama", .3, "suara merambat") for i in range(5)]; e(60.40, ting(1760, 1.4), "utama", -.3, "cahaya berangkat"); e(62.08, desing(), "bintang", 0, "cahaya melesat"); e(62.28, ting(2637, .9), "utama"); [e(62.45 + .36 * i, gelombang(), "pendukung", .2, "suara masih jauh") for i in range(4)]
[(e(t, desing(), "bintang", 0, "cahaya sampai"), e(t + .12, ting(2349, .7), "utama")) for t in (64.0, 64.80)]; e(66.28, ledak(.6, 1.0, 8), "utama"); e(66.38, desing(), "pendukung"); [e(66.55 + .33 * i, gelombang(), "utama", 0, "suara merambat") for i in range(9)]; [e(t, a(SK + f"tones/tone-ding-{n}.wav"), "bintang", .3, "detik ke-" + str(i + 1)) for i, (t, n) in enumerate(((67.44, "mid"), (68.43, "mid"), (69.42, "high")))]; boom(69.44, .45, "utama", 9)
potong(69.8); e(69.85, a(SO + "sliding-trailer-whoosh.wav", .8), "utama", 0, "naik ke atas kota"); [e(t, pop(i), "bintang", s, "label peta") for i, (t, s) in enumerate(((70.4, -.3), (71.6, .3), (72.75, 0)))]; [e(71.92 + .042 * i, ting(1200 + 45 * i, .12), "pendukung", -.3 + .025 * i, "titik jalur") for i in range(23)]; [boom(t, .10, "halus", 12 + i) for i, t in enumerate((70.4, 71.4, 72.3, 73.1, 73.8))]; e(73.1, a(PF + "magic/sparkle-2.wav"), "utama", 0, "petunjuk")
# --- perjalanan: jeda makin pendek, ledakan makin dekat
potong(74.7, 76.15, 77.3); p.latar(74.7, 85.8, rantai(3), "tempat", "kayuhan", geser_db=1, tepi=.08); p.latar(74.7, 80.4, st(bising(4, 150, 1100)), "sunyi", "angin", geser_db=2, tepi=.1); e(74.78, wus("s"), "utama", 0, "berangkat"); e(76.25, bel(), "utama", .2, "bel"); [boom(t, .25, "halus", 20 + i) for i, t in enumerate((75.4, 76.5))]
p.latar(77.3, 80.4, a(LV + "40-cc0-water-splash-slime-sfx/loop_water_01.ogg"), "tempat", "sungai", tepi=.1); [e(t, a(PF + f"footstep/step-wood-{i % 4 + 1}.wav", .8), "halus", 0, "papan jembatan") for i, t in enumerate(np.arange(77.5, 80.3, .37).tolist())]; e(77.95, kilat(.9), "bintang", 0, "kilatan"); boom(79.98, .62, "bintang", 22)
potong(80.45, 82.15, 84.12); p.latar(80.45, 85.9, massa(6, .35, 6), "tempat", "ramai pasar", tepi=.1); e(80.78, kilat(1.0), "bintang", 0, "kilatan"); boom(81.75, .72, "bintang", 23); [(e(b - g_, kilat(1.1), "pendukung"), boom(b, .74 + .05 * i, "bintang" if i % 2 == 0 else "utama", 24 + i)) for i, (b, g_) in enumerate(((83.0, .45), (83.75, .35), (84.45, .27), (85.15, .20)))]; [e(t, a(PF + "alert/heartbeat-1.wav"), "pendukung", 0, "dada bergetar") for t in (84.1, 84.8, 85.5)]
# --- alun-alun
potong(85.9, 88.1, 90.02); p.latar(85.9, 101.05, massa(8, .3, 7), "tempat", "ribuan orang", geser_db=1, tepi=.2); e(86.72, napas(.5, True), "utama", 0, "terkesima"); e(86.8, pop(2), "utama"); e(88.05, a(SO + "sliding-trailer-whoosh.wav", .6), "bintang", 0, "naik di atas kerumunan"); [boom(t, .55, "halus", 30 + i) for i, t in enumerate((86.4, 87.8, 89.3, 91.2, 93.0, 94.4))]
[e(t, a(SO + "glass-3.wav", 1.9 + .1 * (i % 2)), "utama", .2, "sendok kuah") for i, t in enumerate((90.12, 90.42, 90.72))]; p.latar(90.02, 91.95, a(LV + "40-cc0-water-splash-slime-sfx/loop_bubbles_1.ogg"), "sunyi", "kuah mendidih", geser_db=3, tepi=.05); e(90.97, a(SO + "glass-3.wav", 1.2), "bintang", .2, "sendok berhenti")
potong(92.0, 95.22); e(92.05, wus("c"), "utama", 0, "melihat jam"); [e(float(t), detik(1900, .08), "bintang" if i % 2 else "utama", 0, "detik jam") for i, t in enumerate(np.arange(92.4, 95.3, 1.0 / 2))]; e(93.4, ting(988, 1.0), "utama", 0, "23.59"); [e(t, a(PF + "alert/heartbeat-2.wav"), "bintang", 0, "jantung") for t in (95.45, 95.85, 96.25, 96.6)]
potong(96.75); naik = a(SO + "epic-descending-riser.wav", 1.0)[::-1].copy(); e(101.10, naik, "utama", 0, "menegang", mendarat=len(naik) / SR)
for i, t in enumerate((98.36, 99.26, 100.26)): e(t, hitungan(i), "bintang", 0, "TIGA DUA SATU"); e(t, a(BG + f"cannon_0{i + 1}.ogg"), "utama", 0, "dentum hitungan")
# --- langit mekar
p.latar(101.05, 111.3, massa(8, 1.0, 8), "tempat", "sorak", geser_db=2, tepi=.1); potong(103.34, 108.18); boom(101.18, 1.0, "bintang", 40); e(101.3, massa(1.8, 1, 9), "utama", 0, "sorak meledak"); [boom(t + .05, 1.0, k, 41 + i, s) for i, (t, k, s) in enumerate(((102.1, "utama", .3), (103.42, "bintang", -.4), (104.16, "bintang", .4), (104.96, "bintang", -.3), (105.58, "bintang", .3), (106.25, "utama", 0), (106.7, "utama", -.4), (107.1, "utama", .4), (107.5, "utama", -.2), (107.85, "utama", .2)))]
[(e(t - .05, kilat(1.1), "pendukung"), boom(t, 1.0, "bintang", 55 + i)) for i, t in enumerate((108.62, 109.57, 110.49))]
[e(t - .80, siulan(i), "pendukung", g, "cahaya melesat naik") for i, (t, g) in enumerate(((102.1, .3), (103.42, -.4), (104.16, .4), (104.96, -.3), (105.58, .3), (108.55, 0), (109.5, -.2), (110.42, .2)))]
# --- drone
potong(111.2, 112.72, 116.62, 118.45); p.latar(111.3, 118.5, massa(8, .3, 11), "sunyi", "orang terpukau", geser_db=2, tepi=.3); e(111.5, a(SO + "two-tone-hint-chime.wav", .9), "utama", 0, "tunggu dulu"); p.latar(112.4, 119.6, dengung_halus(5), "tempat", "dengung drone", geser_db=2, tepi=.6); [e(112.7 + .13 * i, ting(660 * 2 ** ((0, 2, 4, 7, 9)[i % 5] / 12 + i // 5 / 1.6), .5), "pendukung", (-.5, .5)[i % 2], "drone naik") for i in range(24)]; e(115.5, a(SO + "glassy-reverse-sweep.wav"), "utama", 0, "menyusun"); [e(116.78 + .26 * i, ting((784, 988, 1175, 1568)[i], 1.6), "pendukung", -.45 + .3 * i, "2-0-2-7", geser_db=-2) for i in range(4)]; e(117.75, massa(1.5, 1, 12), "utama", 0, "wah"); [e(118.62 + .07 * i, detik(2500, .03), "pendukung", 0, "merinding") for i in range(9)]
# --- histeris
potong(119.6, 123.32, 126.58); p.latar(119.6, 126.55, massa(7, 1.0, 13), "tempat", "histeris", geser_db=3, tepi=.1); [e(t, terompet(f), k, s, "terompet") for t, f, k, s in ((119.75, 392, "bintang", -.4), (120.5, 494, "utama", .5), (121.4, 440, "utama", -.5), (122.3, 523, "halus", .4), (124.6, 392, "pendukung", .5))]; [boom(t, .9, "utama" if i % 2 else "pendukung", 60 + i, s) for i, (t, s) in enumerate(((119.9, -.3), (120.9, .4), (121.9, 0), (122.8, -.4), (124.2, .3), (125.3, -.2), (126.2, .3)))]
e(123.45, a(PF + "jump/spring-1.wav"), "utama", 0, "berkacak pinggang"); e(125.72, a(PF + "alert/ding-correct-1.wav"), "bintang", 0, "misi selesai"); p.latar(126.6, 130.3, massa(5, .3, 14), "sunyi", "ramai memudar", tepi=.05); [e(127.32 + .1 * i, pop(i), "utama", .2, "gelembung") for i in range(2)]; e(127.55, pop(3), "utama", .2, "jagung terbayang"); e(127.62, ting(1175, .8), "utama")
e(128.93, a(PF + "world/thud-2.wav", .6), "bintang", 0, "SADAR"); e(128.95, a(SO + "epic-descending-riser.wav", 1.4), "utama", 0, "jagungku"); [e(129.25 + .3 * i, a(PF + "alert/heartbeat-3.wav"), "utama") for i in range(3)]
# --- pulang
potong(130.35, 131.55, 132.7); p.latar(130.35, 132.68, rantai(2) * 1.0, "tempat", "kayuhan ngebut", geser_db=6, tepi=.05); p.latar(130.35, 132.68, st(bising(3, 200, 1800)), "tempat", "angin", geser_db=2, tepi=.05); e(130.42, wus("b"), "utama", 0, "ngebut"); [e(t, derit(d), "bintang", 0, "sepeda berderit") for t, d in ((131.55, .28), (131.95, .42), (132.38, .24))]
p.latar(132.7, 152.6, jangkrik(6), "sunyi", "jangkrik", tepi=.2); e(132.72, siram(1.8), "utama", .3, "arang disiram"); kaki(132.85, 133.65, 5); e(133.78, seret(.25), "utama", 0, "berhenti"); potong(134.32); [e(t, a(PF + "nature/rain-drop-2.wav"), "pendukung", .3, "tetes ember") for t in (134.6, 135.2, 135.8)]; e(134.75, pop(1), "utama", .2, "Ibu tersenyum")
potong(136.1, 138.95, 141.05); e(136.3, wus("s"), "utama", 0, "jagung diangkat"); e(136.92, kriuk(), "bintang", 0, "kriuk gosong"); e(137.35, a(PF + "world/thud-2.wav", .7), "utama", 0, "gosong total"); e(137.92, a(LV + "bb - Slide Whistle (Aug 2021)/Flutter Drop.wav"), "bintang", 0, "kecewa"); e(139.02, eong(1.15), "utama", .1); tawa_kucing(139.55); tawa_kucing(141.15, 5); [boom(t, .3, "halus", 70 + i) for i, t in enumerate((136.8, 139.4, 140.9))]
# --- penutup
potong(142.6, 145.25, 148.15, 150.88); [boom(t, .7, k, 75 + i, s) for i, (t, k, s) in enumerate(((142.85, "bintang", .1), (143.6, "utama", -.3), (144.3, "utama", .4), (144.85, "utama", 0), (147.3, "halus", .3), (149.1, "halus", -.3), (150.9, "pendukung", 0)))]; e(143.02, a(PF + "magic/sparkle-3.wav"), "utama", 0, "selamat tahun baru"); e(143.55, terompet(523, .7), "utama", -.3, "terompet"); p.latar(142.6, 145.2, massa(3, .8, 15), "sunyi", "sorak jauh", tepi=.2)
[e(145.5 + .35 * i, wus("p"), "pendukung", (-.2, .2)[i % 2], "melambai") for i in range(4)]; e(146.95, eong(1.2), "pendukung", .4, "meong"); e(148.25, wus("s"), "utama", 0, "menunjuk penonton"); e(148.36, pop(1), "bintang", 0, "nonton di mana"); e(150.98, a(PF + "jump/spring-2.wav"), "halus", 0, "loncat"); e(151.05, pop(2), "pendukung", 0, "komentar"); e(151.6, eong(1.5), "utama", .4, "meong penutup"); e(151.75, a(PF + "magic/sparkle-1.wav"), "utama")
print(p.jadi(os.path.join(D, "assets/suara.wav")))

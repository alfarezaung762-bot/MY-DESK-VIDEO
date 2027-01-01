# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara dan suasana: uv run suara.py -> assets/suara.wav (sudah tercampur narasi, sekitar -14,5 LUFS).

Gagasannya mengikuti cerita: dunia ramai -> detik 12,3 semua suasana putus sekaligus -> hanya dengung beku dan bunyi
tokoh -> detik 63 hening total -> detik 157 seluruh dunia kembali berbunyi. Semua rekaman CC0 (Robj1925/free-sfx-library),
sisanya dibuat dari kode."""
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

p = Panggung(os.path.join(R, "naskah-final/005-hentikan-waktu-juan/suara-final.mp3"), 170.9); e = p.efek
pop = lambda i=0: a(SK + "pops-and-bubbles/pop-medium-bubble.wav") if False else a(SO + "bubble-pop-ui-tap.wav", 1 + .08 * i)
wus = lambda k="s": a({"s": SO + "bright-cloth-swish.wav", "c": SO + "fast-cloth-whoosh.wav", "b": SO + "sliding-trailer-whoosh.wav", "p": SK + "swishes-and-zips/swish-medium.wav"}[k])
def kaki(t0, t1, n, jenis="batu", peran="utama"):
    for i, t in enumerate(np.linspace(t0, t1, n)): e(t, a(PF + f"footstep/step-{'stone' if jenis == 'batu' else 'wood'}-{i % 4 + 1}.wav", .92 + .05 * (i % 3)), peran, (-.12, .12)[i % 2], "langkah")
def potong(*ts):
    for t in ts: e(t - .10, wus("p"), "halus", 0, "pindah gambar")

# --- 0-12,3 dapur hidup
kota = a("redeclipse-ambience/city_16.ogg"); beku = a(LV + "BB_2HTC Samples Vol 4/Pads/2022-10-19 Frozen Shores - Mystery Pad.wav"); sepi = a(LV + "BB_2HTC Samples Vol 4/Pads/2022-10-12 Petrified Wood - Fading To Infinity.wav")
p.latar(0, 12.3, kota, "sunyi", "luar rumah", tepi=.05); p.latar(0, 12.3, st(bising(3.0, 1500, 6000)), "sunyi", "ketel mendesis", geser_db=-3, tepi=.05)
for i, t in enumerate((.35, 1.0, 1.9, 3.3, 4.25, 5.2, 6.6, 8.0)): e(t, a(PF + f"nature/bird-chirp-{i % 4 + 1}.wav"), "halus", (.6, -.5, .3)[i % 3], "burung pagi")
for t in np.arange(.5, 9.4, 1.0): e(float(t), detik(), "pendukung" if t < 7 else "halus", .3, "detik jam")
e(1.15, eong(1.15), "utama", -.5, "kucing mengintai"); e(2.62, a(SK + "everyday-props/props-mug-down.wav") if False else a(SO + "glass-3.wav"), "utama", 0, "cangkir"); e(3.35, napas(.75, True), "pendukung", 0, "mencium kopi"); potong(2.35, 4.35)
e(5.9, napas(.5, True), "utama", 0, "menyeruput"); e(6.32, ekor(a(SO + "glassy-tension-riser.wav"), 1.0), "pendukung", 0, "tegang", mendarat=0)
e(7.12, a(SO + "vinyl-rewind.wav") if False else a(PF + "alert/heartbeat-2.wav"), "bintang", 0, "deg"); [e(7.35 + .13 * i, a(LV + "kenney_impactsounds/Audio/footstep_concrete_000.ogg") if False else st(bising(.05, 900, 4000) * np.exp(-wkt(.05) * 60)), "halus", -.4, "cakar menggaruk") for i in range(6)]
e(8.18, eong(1.0), "bintang", -.45, "EONG"); e(8.30, wus("c"), "utama", -.3, "melompat"); e(9.45, a(PF + "world/thud-2.wav"), "bintang", 0, "tabrakan"); e(9.47, a(SO + "glass-3.wav", .8), "utama", .1, "cangkir terpukul"); e(9.55, a(PF + "world/splash-2.wav", .62), "utama", .2, "kopi menyembur pelan")
e(9.75, a(SO + "sliding-trailer-whoosh.wav", .6), "utama", 0, "waktu melambat")
for t, r in ((10.15, .8), (10.95, .68), (11.75, .58)): e(t, detik(1500 * r), "utama", .2, "detik melambat")
e(12.30, a(SO + "epic-descending-riser.wav", 1.6), "pendukung", 0, "waktu berhenti", mendarat=None); e(12.34, detik(1100, .12), "bintang", 0, "detik terakhir"); [e(12.62 + .22 * i, detik(900, .05), "pendukung", 0, "jarum tersendat") for i in range(4)]
# --- 12,4-157 dunia beku
p.latar(12.5, 57.6, beku, "sunyi", "dengung beku", geser_db=1); p.latar(66.3, 104.2, beku, "sunyi", "dengung beku"); p.latar(104.2, 131.2, sepi, "sunyi", "sepi", geser_db=1); p.latar(131.3, 156.0, beku, "sunyi", "dengung beku")
e(13.7, a(SO + "glassy-reverse-sweep.wav", .7), "pendukung", 0, "kamera memutar"); [e(t, st(bising(.03, 1800, 6000) * np.exp(-wkt(.03) * 120)), "pendukung", 0, "kedip") for t in (14.5, 15.6, 16.6, 17.9, 18.75)]
e(14.0, wus("p"), "halus", -.4); e(15.0, wus("p"), "halus", .4); e(17.72, a(PF + "jump/spring-2.wav", 1.1), "utama", 0, "terkejut mundur"); e(18.08, a(PF + "footstep/step-wood-1.wav"), "utama", 0, "mendarat"); e(19.5, a(SO + "two-tone-hint-chime.wav"), "utama", 0, "bingung"); [e(19.95 + .14 * i, st(bising(.07, 1500, 6000) * np.sin(PI * wkt(.07) / .07)), "pendukung", .3, "menggaruk kepala") for i in range(5)]
e(21.93, ting(1320), "bintang", 0, "sentuh butir kopi"); e(21.95, a(PF + "nature/rain-drop-2.wav", .7), "utama", 0, "riak"); e(22.35, ting(990, .8), "pendukung", 0); [e(24.15 + .35 * i, wus("p"), "pendukung", (-.4, .1)[i % 2], "lambaian tangan") for i in range(2)]; potong(21.2, 23.72)
# jalan
e(27.28, a(PF + "mechanic/door-open-4.wav"), "utama", -.3, "pintu"); kaki(27.35, 28.35, 6); e(28.45, seret(), "bintang", 0, "rem mendadak"); e(28.62, a(SO + "two-tone-hint-chime.wav", .8), "utama"); e(28.95, a(PF + "jump/spring-1.wav"), "pendukung", 0, "berputar"); e(29.35, a(SO + "sliding-trailer-whoosh.wav"), "utama", 0, "kota terbuka"); kaki(29.6, 31.25, 8, peran="pendukung"); [e(t, ting(f, .7), "halus", s, "denting hujan") for t, f, s in ((29.9, 2093, -.5), (30.5, 2349, .5), (31.0, 1760, -.2))]
e(32.02, ting(2093, 1.2), "bintang", .2, "sentuh tetes hujan"); e(32.25, ting(2637, 1.0), "utama", .3); e(32.6, ting(1568, 1.0), "pendukung", .1); e(33.75, wus("p"), "pendukung"); [e(35.45 + 1.9 * i / 2, napas(.8, i % 2 == 0), "utama", 0, "napas") for i in range(3)]; e(36.5, a(SO + "two-tone-hint-chime.wav", 1.15), "pendukung")
[e(38.5 + .32 * i, ting((2093, 2637, 1760, 2349)[i % 4], .5), "halus", (-.6, .5)[i % 2], "molekul diam") for i in range(6)]; e(40.62, a(SK + "bubbles/bubble-3.wav") if False else a(PF + "creature/slime-blob-2.wav", .8), "bintang", 0, "gelembung"); e(40.66, a(SO + "sparkle-1.wav"), "utama")
[(e(40.72 + 2.3 * i, napas(1.05, True), "bintang", 0, "tarik napas"), e(41.88 + 2.3 * i, napas(1.0, False), "utama", 0, "buang napas")) for i in range(2)]; e(43.05, pop(), "utama", 0, "paru-paru"); potong(43.0, 45.2)
e(46.45, a(SK + "tones/tone-ding-high.wav"), "utama", 0, "ide nakal"); [e(46.95 + .11 * i, st(bising(.09, 1200, 5000) * np.sin(PI * wkt(.09) / .09)), "pendukung", 0, "gosok tangan") for i in range(6)]
kaki(47.7, 50.0, 9); [e(t, ting(f, .6), "pendukung", s, "tetes tersibak") for t, f, s in ((48.0, 1976, -.4), (48.35, 2349, .4), (48.75, 2093, -.3), (49.1, 2637, .3), (49.5, 1760, -.2), (49.8, 2349, .3))]; potong(47.62); e(50.4, a(SK + "writing-and-drawing/writing-marker-draw.wav", 1.5), "bintang", 0, "spidol"); e(51.05, pop(1), "utama", 0, "kumis jadi")
e(51.36, wus("c"), "utama", 0, "di atap mobil"); e(51.6, a(SK + "bounce-spin-zoom/move-spring.wav"), "pendukung"); e(52.25, wus("s"), "pendukung"); e(52.84, a(PF + "jump/spring-3.wav"), "bintang", 0, "melompat"); e(53.0, a(PF + "magic/sparkle-1.wav"), "utama"); e(53.56, a(PF + "world/thud-1.wav"), "utama", 0, "mendarat")
# suara membisu: teriakan putus
def teriak(d, r=1.0): t = wkt(d); f = 330 * r * (1 + .06 * np.sin(2 * PI * 6 * t)); return st(pita(sum(np.sin(2 * PI * np.cumsum(f * k) / SR) / k for k in (1, 2, 3, 4)), 250, 1400) * np.minimum(1, t * 30))
for t in (54.28, 55.22): e(t, teriak(.30) * np.exp(-wkt(.30) * 9)[:, None].astype(np.float32), "utama", 0, "teriakan putus"); e(t + .10, a(SO + "power-down-sweep.wav") if False else a(SO + "glassy-reverse-sweep.wav", .5), "halus")
e(56.3, a(PF + "ui/tap-1.wav"), "utama", 0, "ketuk telinga"); e(56.75, a(PF + "ui/tap-2.wav"), "utama")
p.latar(57.7, 60.45, st(bising(3, 300, 3000)), "sunyi", "udara biasa", tepi=.1); [e(57.98 + .35 * i, teriak(.30, 1 + .1 * (i % 2)), "utama", -.4, "suara merambat") for i in range(7)]; [e(58.85 + .35 * i, teriak(.22, 1 + .1 * (i % 2)), "halus", .5, "sampai di telinga") for i in range(5)]; e(59.05, a(PF + "alert/ding-correct-1.wav"), "utama", .4, "terdengar")
e(60.52, a(SO + "glassy-reverse-sweep.wav"), "bintang", 0, "molekul membeku"); [e(60.6 + .07 * i, ting(2600 - 130 * i, .35), "pendukung", -.5 + .1 * i, "es") for i in range(9)]; e(61.0, teriak(.16), "halus", -.5, "suara tertahan"); e(61.9, a(PF + "world/thud-3.wav", .7), "pendukung", -.3)
# 63,1-66,2 hening total, dengan sengaja
kaki(66.45, 69.75, 7); e(69.92, a(SO + "epic-descending-riser.wav", 2.2), "bintang", 0, "lampu dunia padam"); e(70.32, a(PF + "world/thud-2.wav", .55), "utama"); [e(t, st(bising(.035, 1500, 5000) * np.exp(-wkt(.035) * 90)), "utama", 0, "kedip di gelap") for t in (70.95, 71.2, 72.1)]; e(71.5, a(PF + "alert/heartbeat-1.wav"), "utama"); e(72.3, a(PF + "alert/heartbeat-1.wav"), "utama")
[e(72.75 + .15 * i, st(bising(.10, 900, 3500) * np.sin(PI * wkt(.10) / .10)), "utama", 0, "menggosok mata") for i in range(6)]; kaki(74.45, 75.1, 3); e(74.24, a(SO + "sliding-trailer-whoosh.wav", 1.3), "utama", 0, "terang lagi"); e(75.45, a(SO + "two-tone-hint-chime.wav"), "utama"); e(76.12, wus("s"), "utama", 0, "kepala masuk gelap"); e(76.6, wus("c"), "utama", 0, "keluar lagi")
potong(76.9); [e(77.2 + .24 * i, ting(1568 * 2 ** ((0, 4, 7, 12)[i % 4] / 12), .4), "halus", (-.5, 0, .5)[i % 3], "foton") for i in range(15)]; e(78.75, a(PF + "magic/sparkle-2.wav"), "utama", 0, "foton masuk mata"); e(79.4, a(PF + "alert/ding-correct-2.wav") if False else a(SK + "tones/tone-ding-mid.wav"), "utama", 0, "gambar jadi")
e(81.2, a(SO + "glassy-reverse-sweep.wav", .8), "bintang", 0, "foton berhenti"); e(81.75, a(SO + "epic-descending-riser.wav", 2.8), "utama", 0, "gambar padam"); kaki(83.15, 84.85, 4, peran="pendukung"); e(84.22, a(PF + "world/thud-2.wav", .55), "utama", 0, "masuk daerah gelap"); [e(t, st(bising(.035, 1500, 5000) * np.exp(-wkt(.035) * 90)), "pendukung", 0, "kedip") for t in (85.2, 85.4, 86.0)]
# lapar, ponsel, kompor
e(86.72, kerucuk(.85), "bintang", 0, "perut keroncongan"); e(87.8, a(SO + "fast-cloth-swish.wav"), "utama", 0, "ambil ponsel"); e(88.55, a(PF + "ui/tap-1.wav"), "utama"); [e(89.05 + .7 * i, a(PF + "ui/tap-2.wav"), "bintang", 0, "ketuk layar") for i in range(2)]; e(89.9, a(SK + "notifications/notification-failure-thud.wav"), "utama", 0, "layar macet"); potong(90.4)
[e(90.98 + .21 * i, a(PF + "ui/tap-3.wav"), "utama", 0, "ketuk-ketuk") for i in range(3)]; e(91.2, a(SK + "notifications/notification-failure-thud.wav", .85), "pendukung", 0, "internet mati"); e(91.5, a(PF + "horror/chains-rattle-2.wav", 1.6, .45), "pendukung", 0, "ponsel digoyang")
[(e(t, cetrek(), "bintang", .2, "cetrek kompor"), e(t + .07, st(bising(.12, 3000, 10000) * np.exp(-wkt(.12) * 40)), "utama", 0, "percikan")) for t in (92.72, 93.38, 93.84)]; e(94.35, a(SO + "two-tone-hint-chime.wav", .8), "utama"); potong(94.86)
e(95.36, cetrek(), "utama", .2, "cetrek"); e(96.12, st(bising(.6, 150, 1800) * np.sin(PI * wkt(.6) / .6) ** .6), "bintang", 0, "api menyala"); p.latar(96.2, 99.9, api(3.0), "tempat", "api", geser_db=2, tepi=.15); [e(97.6 + .16 * i, pop(i % 4), "halus", (-.5, .5)[i % 2], "oksigen masuk") for i in range(6)]; e(98.7, a(SO + "sliding-trailer-whoosh.wav", 1.4), "pendukung", 0, "panas naik")
e(99.88, a(SO + "glassy-reverse-sweep.wav"), "bintang", 0, "beku"); e(100.05, cetrek(), "utama", .2, "cetrek"); [e(100.35 + .1 * i, ting(2400 - 150 * i, .35), "halus", 0, "es") for i in range(6)]; e(101.9, wus("p"), "pendukung")
[e(t, a(PF + "pickup/eat-2.wav", .8), "bintang", 0, "gigit ayam beku") for t in (102.62, 103.45)]; [e(102.8 + .075 * i, detik(2600, .03), "pendukung", 0, "gigi gemeletuk") for i in range(12)]
# tiga bulan kemudian
e(104.2, a(SO + "epic-descending-riser.wav", 1.2), "utama", 0, "tiga bulan"); e(104.55, a(PF + "world/thud-1.wav", .6), "bintang"); e(106.35, napas(.9, False), "utama", 0, "menghela napas"); [e(107.52 + .52 * i, a(PF + f"pickup/coin-soft-{i % 4 + 1}.wav", .9 + .04 * i), "bintang" if i % 2 == 0 else "utama", -.3 + .08 * i, "koin digantung") for i in range(6)]; e(110.2, napas(1.0, False), "utama", 0, "menghela napas")
e(111.05, a(SO + "sliding-trailer-whoosh.wav", .7), "utama", 0, "naik tinggi"); p.latar(111.2, 116.3, st(bising(4, 150, 900) * (.6 + .4 * np.sin(2 * PI * .3 * wkt(4)))), "tempat", "angin kosong", tepi=.8); e(114.15, a(PF + "alert/heartbeat-1.wav", .8), "utama"); e(115.5, a(PF + "alert/heartbeat-1.wav", .8), "utama")
for t in (117.75, 118.95, 119.35):  # jangkrik canggung
    q = wkt(.42); e(t, st(np.sin(2 * PI * 4300 * q) * (np.sin(2 * PI * 30 * q) > 0) * np.sin(PI * q / .42)), "pendukung", .3, "jangkrik")
e(120.15, a(SK + "tones/tone-ding-high.wav"), "utama", 0, "ting puas")
# kaca toko
kaki(121.2, 123.15, 5, peran="utama"); e(123.55, seret(.22), "utama", 0, "berhenti kaku"); e(123.95, a(PF + "jump/spring-1.wav", .8), "pendukung"); e(124.25, a(SO + "glassy-tension-riser.wav"), "pendukung", 0, "ada yang aneh"); [e(125.3 + .24 * i, wus("p"), "pendukung", -.3, "melambai") for i in range(4)]; e(126.4, ting(880, 1.2, 3), "utama", 0, "bayangan"); [e(127.75 + .3 * i, a(PF + "ui/page-turn-1.wav"), "pendukung", 0, "rambut kusut") for i in range(2)]; e(128.75, napas(.7, False), "utama", 0, "lemah")
e(129.6, a(SO + "cinematic-slam-big.wav") if False else a(PF + "world/thud-2.wav", .5), "bintang", 0, "ITU KAMU"); e(129.58, wus("c"), "utama"); e(130.4, a(PF + "alert/heartbeat-3.wav"), "utama")
[e(131.5 + .5 * i, detik(900, .05), "pendukung", .3, "jam tersendat") for i in range(4)]; [e(131.75 + .42 * i, a(PF + f"creature/slime-blob-{i % 4 + 1}.wav", 1.1 + .05 * (i % 3)), "utama", (-.4, .3, 0)[i % 3], "sel membelah") for i in range(8)]; p.latar(135.25, 137.8, pasir(2.6), "tempat", "pasir umur", geser_db=5, tepi=.1); [e(135.4 + .4 * i, detik(1900 + 90 * i), "utama", 0, "umur berjalan") for i in range(6)]; potong(133.35, 135.28)
kaki(137.85, 140.0, 9); [e(t, ting(f, .5), "halus", s, "tetes") for t, f, s in ((138.3, 1976, -.4), (138.9, 2349, .4), (139.5, 2093, -.3))]; e(140.0, a(PF + "mechanic/door-open-4.wav", 1.2), "utama", -.4, "pintu"); kaki(140.15, 140.7, 3, "kayu"); e(141.0, wus("p"), "pendukung", -.3); e(141.35, wus("p"), "pendukung", .3); kaki(142.0, 142.4, 2, "kayu", "pendukung"); e(143.1, pop(-1), "pendukung", 0, "tangan rapat")
[e(144.0 + .5 * i, detik(700, .08), "halus", 0, "detik yang tidak datang") for i in range(3)]; e(145.25, a(SO + "two-tone-hint-chime.wav"), "utama", 0, "mengintip"); e(146.35, a(LV + "bb - Slide Whistle (Aug 2021)/Flutter Drop.wav"), "utama", 0, "sia-sia")
# gunting dan bantal
e(148.15, eong(.9) * .5, "halus", -.4, "ingat kucing"); e(149.55, a(PF + "alert/heartbeat-2.wav"), "bintang", 0, "sadar"); e(150.3, wus("s"), "pendukung"); [e(150.6 + .07 * i, ting(1200 + 60 * i, .15), "pendukung", 0, "garis jatuh") for i in range(12)]; e(151.6, a(LV + "Micro Pack - Kitchen Knives/Small Knife - Unsheath 1.wav"), "bintang", 0, "tajam"); e(152.72, ting(2960, 1.0), "utama", 0, "kilau"); e(152.4, a(PF + "alert/heartbeat-3.wav"), "utama")
e(153.6, wus("c"), "utama", 0, "tangan menyambar"); e(153.88, a(SK + "everyday-props/props-scissors.wav"), "bintang", 0, "gunting diambil"); e(154.42, wus("s"), "utama", 0, "bantal"); e(154.94, a(PF + "world/thud-3.wav", .75), "bintang", 0, "puk"); [e(155.1 + .22 * i, a(PF + "footstep/step-sand-2.wav") if False else st(bising(.09, 200, 1500) * np.exp(-wkt(.09) * 45)), "utama", 0, "tepuk bantal") for i in range(2)]
# dunia kembali
[e(156.2 + .1 * i, detik(1200, .04), "pendukung", 0, "jarum bergetar") for i in range(4)]; e(156.62, detik(), "bintang", 0, "TIK"); e(157.02, a(SO + "reverse-reverbed-breath-whoosh.wav"), "pendukung", 0, "dunia menarik napas", mendarat=.9); e(156.95, detik(), "utama")
p.latar(157.0, 170.9, kota, "tempat", "kota hidup", tepi=.05); p.latar(157.0, 159.6, a(PF + "nature/rain-loop-2.wav"), "tempat", "hujan", tepi=.05); p.latar(165.45, 169.58, a(PF + "nature/rain-loop-2.wav"), "sunyi", "hujan", tepi=.03)
e(157.05, eong(1.1), "utama", -.4, "kucing jatuh"); e(157.38, a(PF + "world/thud-3.wav", .8), "bintang", -.3, "mendarat di bantal"); e(157.40, a(PF + "world/splash-1.wav"), "utama", .4, "kopi tumpah"); e(157.43, a(SO + "glass-3.wav", .7), "utama", .3, "cangkir jatuh"); e(157.75, pop(2), "pendukung")
[e(t, a(PF + f"nature/bird-chirp-{i % 4 + 1}.wav"), "pendukung", (.6, -.5, .2)[i % 3], "burung lagi") for i, t in enumerate((158.15, 158.7, 159.3, 160.9, 162.8, 165.8, 166.9, 168.2))]; kaki(158.1, 159.5, 6, peran="pendukung"); [e(t, a(PF + "world/thud-1.wav", 1.7), "pendukung", .4, "bola") for t in (158.55, 159.5)]
for t in np.arange(159.7, 165.3, 1.0): e(float(t), detik(), "halus", .3, "detik jam")
e(160.16, a(SO + "cute-pop-up-zip.wav"), "bintang", 0, "kembali normal"); e(160.2, a(PF + "magic/sparkle-3.wav"), "utama"); [e(t, a(PF + "jump/spring-2.wav", 1.2), "utama", 0, "loncat senang") for t in (160.36, 160.74)]; e(161.9, eong(1.25), "utama", 0, "eong manja"); p.latar(161.6, 165.4, dengkur(2.2), "tempat", "dengkur", geser_db=4); [e(163.4 + .28 * i, pop(i), "pendukung", (-.3, .3)[i % 2], "hati") for i in range(6)]; e(163.2, a(SO + "glockenspiel-success-chime.wav"), "utama", 0, "akhir bahagia")
# penutup
potong(165.45); e(166.0, wus("p"), "pendukung"); e(167.05, wus("s"), "utama", 0, "menunjuk penonton"); e(167.25, pop(1), "utama"); e(168.75, a(SO + "two-tone-hint-chime.wav"), "pendukung"); e(169.57, a(SO + "roomy-finger-snap.wav"), "bintang", 0, "JENTIK"); e(169.62, a(SO + "glassy-reverse-sweep.wav", .8), "utama", 0, "dunia berhenti lagi")
p.lt[int(169.60 * SR):] = 0  # suasana kota putus bersama jentikan
p.latar(169.7, 170.9, beku, "sunyi", "dengung beku", tepi=.2)
print(p.jadi(os.path.join(D, "assets/suara.wav")))

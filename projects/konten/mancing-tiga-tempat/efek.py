# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara buatan sendiri (tanpa rekaman orang lain): uv run efek.py -> assets/sfx.wav"""
import os, wave
import numpy as np
F, D = 48000, 83.0
g = np.random.default_rng(1)
out = np.zeros(int(F * D))
wkt = lambda d: np.arange(int(F * d)) / F
def pita(x, a, b):
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / F)
    return np.fft.irfft(X * (1 / (1 + (a / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / b) ** 4)), len(x))
def norm(x): return x / (np.abs(x).max() + 1e-9)
def bising(d, a, b): return norm(pita(g.normal(size=int(F * d)), a, b))
def taruh(x, t, k):
    i = int(t * F); n = min(len(x), len(out) - i)
    if n > 0: out[i:i + n] += x[:n] * k
def pop(f=620): t = wkt(.16); return np.sin(2 * np.pi * (f * t + 900 * t ** 2)) * np.exp(-t * 34)
def plop(): t = wkt(.3); return norm(np.sin(2 * np.pi * (300 * t + 1100 * t ** 2)) * np.exp(-t * 16) + .3 * bising(.3, 500, 4000) * np.exp(-t * 30))
def cebur(d=1.1): t = wkt(d); return norm(bising(d, 350, 6500) * np.exp(-t * 4.2) * np.minimum(1, t * 60) + .7 * bising(d, 60, 420) * np.exp(-t * 7))
def wus(d=.42): t = wkt(d); u = t / d; return norm(bising(d, 350, 1600) * (1 - u) + bising(d, 900, 5200) * u) * np.sin(np.pi * u) ** 2
def ting(f=1320, d=.9): t = wkt(d); return norm(sum(np.sin(2 * np.pi * f * k * t) / k * np.exp(-t * (4 + 2 * k)) for k in (1, 2, 3.01)))
def ombak(d): t = wkt(d); return bising(d, 120, 2400) * (.35 + .65 * np.sin(np.pi * t / 4.2) ** 2)
def alas(t0, t1, x, k, tepi=.5):
    n = len(x); r = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (F * tepi)); taruh(x * r, t0, k)
alas(0, 18.45, bising(18.45, 250, 1500), .022); alas(23.3, 29.55, bising(6.25, 250, 1500), .02)
for a, b in ((29.55, 30.9), (35.25, 47.9), (53.1, 57.1)): alas(a, b, ombak(b - a), .075, .35)
for a, b in ((19.6, 23.3), (30.9, 35.25), (47.9, 53.1), (60.75, 70.25)): alas(a, b, bising(b - a, 40, 260), .07)
t = wkt(3.65); alas(57.1, 60.75, norm(np.sign(np.sin(2 * np.pi * 31 * t)) * .5 + bising(3.65, 60, 500)) * (.7 + .3 * np.sin(2 * np.pi * 15.5 * t)), .055); alas(57.1, 60.75, ombak(3.65), .07); alas(70.25, 73.75, ombak(3.5), .06)
for s in np.arange(25.1, 28.5, .42):  # jangkrik
    q = wkt(.2); taruh(np.sin(2 * np.pi * 4300 * q) * (np.sin(2 * np.pi * 32 * q) > 0) * np.sin(np.pi * q / .2), s, .035)
for s in np.arange(41.35, 42.9, .062): q = wkt(.02); taruh(np.sin(2 * np.pi * 2600 * q) * np.exp(-q * 260), s, .10)  # ril
for s in (.15, 8.0, 18.45, 19.6, 29.55, 30.9, 35.25, 38.6, 41.25, 42.98, 47.9, 53.1, 57.1, 60.75, 65.65, 70.25, 73.75, 77.1): taruh(wus(), max(0, s - .12), .13)
taruh(wus(.6), 44.3, .3)
for s in (20.32, 22.38): taruh(wus(.3), s, .24)  # gabus menyambar
for s in (20.55, 22.6): taruh(plop(), s, .34)
for s, k in ((1.1, .28), (35.87, .28), (25.0, .2)): taruh(plop(), s, k)
for s, k, d in ((5.0, .2, .9), (6.5, .14, .7), (15.72, .32, 1.2), (28.5, .42, 1.3), (37.2, .16, 1.2), (46.65, .16, 1.0), (69.6, .22, .8), (70.8, .32, 1.3)): taruh(cebur(d), s, k)
for s in (5.95, 6.72, 9.95, 10.5, 12.42, 13.06, 13.84, 16.7, 20.2, 22.6, 25.2, 31.9, 40.3, 41.86, 43.45, 45.05, 45.58, 46.1, 46.63, 50.4, 58.75, 63.0, 67.4, 72.5, 78.1, 80.7): taruh(pop(), s, .2)
for s, k in ((17.32, .13), (33.82, .15), (51.9, .13), (76.3, .2)): taruh(ting(), s, k); taruh(ting(1760, .8), s + .09, k * .8)
for i in range(14): taruh(ting(1500 + 45 * i, .2), 75.45 + i * .06, .05)  # hitungan uang
out = np.tanh(out * 1.1) * .9
os.makedirs("assets", exist_ok=True)
with wave.open("assets/sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(F); w.writeframes((out * 32767).astype(np.int16).tobytes())
print("sfx puncak", round(float(np.abs(out).max()), 2))

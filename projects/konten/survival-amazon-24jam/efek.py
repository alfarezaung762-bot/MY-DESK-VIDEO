# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara buatan sendiri untuk Terdampar 24 Jam di Hutan Amazon — Full (0 - 175.0 dtk): uv run efek.py -> assets/sfx.wav"""
import os, wave
import numpy as np

F, D = 48000, 175.0
g = np.random.default_rng(2100)
out = np.zeros(int(F * D))
wkt = lambda d: np.arange(int(F * d)) / F


def pita(x, a, b):
    X, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / F)
    return np.fft.irfft(X * (1 / (1 + (a / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / b) ** 4)), len(x))


def norm(x):
    return x / (np.abs(x).max() + 1e-9)


def bising(d, a, b):
    return norm(pita(g.normal(size=int(F * d)), a, b))


def taruh(x, t, k):
    i = int(t * F)
    n = min(len(x), len(out) - i)
    if n > 0 and i >= 0:
        out[i:i + n] += x[:n] * k


def alas(t0, t1, x, k, tepi=0.45):
    n = len(x)
    r = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (F * tepi))
    taruh(x * r, t0, k)


def pop(f=640):
    t = wkt(0.14)
    return np.sin(2 * np.pi * (f * t + 850 * t ** 2)) * np.exp(-t * 36)


def wus(d=0.38):
    t = wkt(d)
    u = t / d
    return norm(bising(d, 300, 1400) * (1 - u) + bising(d, 900, 4800) * u) * np.sin(np.pi * u) ** 2


def dengung_scifi(d):
    t = wkt(d)
    return norm(np.sin(2 * np.pi * 62 * t) * 0.55 + np.sin(2 * np.pi * 124 * t) * 0.25 + bising(d, 160, 720) * 0.2)


def teleport_portal():
    t = wkt(1.45)
    sweep = np.sin(2 * np.pi * (140 + 1850 * (t ** 1.8)) * t) * np.sin(np.pi * t / 1.45) ** 1.2
    boom = np.sin(2 * np.pi * 78 * np.exp(-t * 4.0) * t) * np.exp(-t * 4.8)
    return norm(sweep * 0.7 + boom * 0.55 + bising(1.45, 500, 4200) * np.exp(-t * 2.5) * 0.45)


def klik_tombol():
    t = wkt(0.09)
    return norm(np.sin(2 * np.pi * 1200 * t) * np.exp(-t * 70) + 0.5 * bising(0.09, 1500, 5200) * np.exp(-t * 80))


def alarm_merah():
    t = wkt(0.55)
    return norm((np.sin(2 * np.pi * 420 * t) + 0.5 * np.sin(2 * np.pi * 630 * t)) * (np.sin(2 * np.pi * 6 * t) > 0) * np.exp(-t * 2.2))


def ding_hijau():
    t = wkt(0.75)
    return norm(np.sin(2 * np.pi * 880 * t) * np.exp(-t * 6.0) + 0.65 * np.sin(2 * np.pi * 1318.5 * t) * np.exp(-t * 4.5))


def banting_pintu():
    t = wkt(0.65)
    return norm(np.sin(2 * np.pi * 82 * np.exp(-t * 5.0) * t) * np.exp(-t * 5.8) + 0.5 * bising(0.65, 90, 900) * np.exp(-t * 8.0))


def rimba(d):
    t = wkt(d)
    burung = np.sin(2 * np.pi * (2400 + 380 * np.sin(2 * np.pi * 7.5 * t)) * t) * (np.sin(2 * np.pi * 0.55 * t) > 0.92)
    return norm(bising(d, 180, 1450) * 0.65 + burung * 0.25)


def malam_jangkrik(d):
    t = wkt(d)
    cr = np.sin(2 * np.pi * 4200 * t) * (np.sin(2 * np.pi * 14 * t) > 0.2) * (np.sin(2 * np.pi * 1.1 * t) > 0.15)
    return norm(bising(d, 120, 650) * 0.55 + cr * 0.32)


def sungai_air(d):
    return norm(bising(d, 220, 2200) * 0.8 + bising(d, 60, 220) * 0.4)


def tetes_air():
    t = wkt(0.14)
    return norm(np.sin(2 * np.pi * (680 + 920 * t) * t) * np.exp(-t * 28))


def hujan_deras(d):
    return norm(bising(d, 420, 6800) * 0.72 + bising(d, 90, 400) * 0.38)


def guntur():
    t = wkt(2.2)
    return norm(bising(2.2, 42, 340) * np.exp(-t * 1.45) * (1 - np.exp(-t * 14)))


def bawah_air(d):
    t = wkt(d)
    bub = np.sin(2 * np.pi * (320 + 480 * np.sin(2 * np.pi * 3.5 * t)) * t) * (np.sin(2 * np.pi * 4.2 * t) > 0.7)
    return norm(bising(d, 45, 320) * 0.85 + bub * 0.25)


def dengung_nyamuk(d):
    t = wkt(d)
    f = 640 + 55 * np.sin(2 * np.pi * 2.1 * t)
    return norm(np.sin(2 * np.pi * f * t) * 0.7 + np.sin(2 * np.pi * 2 * f * t) * 0.25)


def kocok_sepatu():
    t = wkt(0.18)
    return norm(bising(0.18, 160, 1200) * np.exp(-t * 22))


def suara_kapibara_lucu():
    t = wkt(0.28)
    return norm(np.sin(2 * np.pi * (420 - 110 * t) * t) * np.sin(np.pi * t / 0.28) ** 1.4)


def komedi_tutup():
    t = wkt(0.55)
    return norm(np.sin(2 * np.pi * 523.25 * t) * np.exp(-t * 8) + np.sin(2 * np.pi * 659.25 * (t - 0.12) * (t > 0.12)) * np.exp(-np.maximum(0, t - 0.12) * 7))


def ping_laser(f=1480):
    t = wkt(0.24)
    return norm(np.sin(2 * np.pi * f * t) * np.exp(-t * 16) + 0.4 * np.sin(2 * np.pi * (f * 1.5) * t) * np.exp(-t * 22))


def langkah(n, t0, jeda=0.22, k=0.14):
    for i in range(n):
        taruh(bising(0.08, 120, 750) * np.exp(-wkt(0.08) * 35), t0 + i * jeda, k)


# Suasana latar halus per babak (aman di bawah narator!)
alas(0.00, 19.00, dengung_scifi(19.00), 0.025, 0.5)       # panggung pagi awal
alas(19.00, 88.00, rimba(69.00), 0.030, 0.6)              # hutan Amazon pagi
alas(58.50, 62.10, sungai_air(3.60), 0.048, 0.3)          # sungai bakteri
alas(88.00, 102.30, hujan_deras(14.30), 0.046, 0.5)       # hujan deras
alas(102.30, 105.30, bawah_air(3.00), 0.055, 0.3)         # bawah air piranha
alas(105.30, 126.00, malam_jangkrik(20.70), 0.032, 0.6)   # malam Amazon
alas(126.00, 156.80, rimba(30.80), 0.030, 0.6)            # fajar & pagi
alas(156.80, 175.00, dengung_scifi(18.20), 0.024, 0.6)    # panggung akhir sepi

# Whoosh tipis tiap pergantian adegan utama
for s in (5.60, 9.50, 14.00, 19.00, 23.50, 26.20, 30.00, 34.80, 40.30, 43.50, 50.50,
          54.80, 58.50, 62.10, 67.90, 72.00, 76.20, 80.10, 83.20, 88.00, 92.50, 99.00,
          102.30, 105.30, 109.20, 115.80, 122.20, 126.00, 130.10, 134.80, 139.70, 145.40,
          150.30, 156.80, 163.60, 169.20):
    taruh(wus(0.32), max(0, s - 0.10), 0.095)

# Momen kunci sepanjang 175 detik
taruh(pop(720), 9.75, 0.11)
taruh(klik_tombol(), 15.42, 0.28)
taruh(teleport_portal(), 15.65, 0.34)
taruh(bising(0.45, 280, 1600) * np.sin(np.pi * wkt(0.45) / 0.45), 17.55, 0.18)
taruh(klik_tombol(), 27.15, 0.24)
taruh(alarm_merah(), 29.18, 0.22)
taruh(banting_pintu(), 32.95, 0.38)
langkah(10, 35.40, 0.23, 0.13)
taruh(pop(460), 39.25, 0.22)
taruh(wus(0.75), 43.55, 0.16)
for i in range(6):
    taruh(ping_laser(1320 + i * 95), 44.80 + i * 0.55, 0.09)
taruh(pop(540), 50.85, 0.12)

for i in range(7):
    taruh(tetes_air(), 63.10 + i * 0.62, 0.12)
taruh(pop(380), 73.25, 0.16)                # semut peluru muncul
taruh(alarm_merah(), 76.50, 0.14)           # nyeri 24 jam
taruh(guntur(), 86.80, 0.26)                # mendung -> hujan deras
taruh(pop(420), 91.20, 0.14)                # lupakan api unggun
taruh(pop(560), 102.60, 0.14)               # mitos piranha
alas(109.50, 115.60, dengung_nyamuk(6.10), 0.055, 0.35)   # dengung nyamuk 4mm
for i in range(5):
    taruh(kocok_sepatu(), 130.35 + i * 0.55, 0.20)
taruh(pop(320), 134.95, 0.18)               # laba-laba Brasil!
taruh(ding_hijau(), 140.00, 0.30)           # layar hijau siap pulang!
taruh(suara_kapibara_lucu(), 150.70, 0.22)  # kapibara santai muncul!
taruh(teleport_portal(), 155.35, 0.34)      # pulang!
taruh(pop(500), 165.80, 0.16)               # kapsul teleportasi
taruh(komedi_tutup(), 168.85, 0.20)         # haha seru ya

out = np.tanh(out * 1.08) * 0.85
os.makedirs("assets", exist_ok=True)
with wave.open("assets/sfx.wav", "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(F)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print("sfx_amazon_full puncak:", round(float(np.abs(out).max()), 2), "durasi:", D)

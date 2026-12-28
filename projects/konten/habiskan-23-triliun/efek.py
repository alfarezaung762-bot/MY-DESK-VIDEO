# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara buatan sendiri untuk Habiskan Rp23 Triliun — Full (0 - 177.0 dtk): uv run efek.py -> assets/sfx.wav"""
import os, wave
import numpy as np

F, D = 48000, 177.0
g = np.random.default_rng(23)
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


def wus(d=0.40):
    t = wkt(d)
    u = t / d
    return norm(bising(d, 320, 1500) * (1 - u) + bising(d, 900, 4800) * u) * np.sin(np.pi * u) ** 2


def kertas(d=0.28):
    t = wkt(d)
    return norm(bising(d, 1600, 6800)) * np.sin(np.pi * t / d) ** 1.4


def dentum():
    t = wkt(0.75)
    return norm(np.sin(2 * np.pi * (88 * np.exp(-t * 4.5) * t)) * np.exp(-t * 5.2) + 0.35 * bising(0.75, 45, 220) * np.exp(-t * 6.5))


def ting(f=1380, d=0.75):
    t = wkt(d)
    return norm(sum(np.sin(2 * np.pi * f * k * t) / k * np.exp(-t * (4.5 + 2 * k)) for k in (1, 2, 3.01)))


def ping_hp():
    t = wkt(0.32)
    return norm(np.sin(2 * np.pi * 1120 * t) * np.exp(-t * 14) + 0.7 * np.sin(2 * np.pi * 1680 * t) * np.exp(-t * 18))


def ombak(d):
    t = wkt(d)
    return bising(d, 110, 2100) * (0.38 + 0.62 * np.sin(np.pi * t / 3.8) ** 2)


def jangkrik(d):
    t = wkt(d)
    pulse = (np.sin(2 * np.pi * 1.6 * t) > 0.25).astype(float)
    return norm(np.sin(2 * np.pi * 4200 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * t)) * pulse)


def klik_saklar():
    t = wkt(0.10)
    return norm(bising(0.10, 1200, 5200) * np.exp(-t * 65) + 0.6 * np.sin(2 * np.pi * 920 * t) * np.exp(-t * 55))


def detak(f=1100):
    t = wkt(0.06)
    return norm(np.sin(2 * np.pi * f * t) * np.exp(-t * 80) + 0.4 * bising(0.06, 1800, 5000) * np.exp(-t * 95))


def gemuruh_roket(d):
    t = wkt(d)
    env = np.minimum(1.0, t / 0.8) * np.minimum(1.0, (d - t) / 0.7)
    return norm(bising(d, 40, 320) * 0.75 + bising(d, 320, 1400) * 0.35) * env


def chord_bebas():
    t = wkt(1.4)
    return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 2.1) for f in (523.25, 659.25, 783.99, 1046.5)))


def langkah(n, t0, jeda=0.22, k=0.14):
    for i in range(n):
        taruh(bising(0.08, 120, 750) * np.exp(-wkt(0.08) * 35), t0 + i * jeda, k)


def hitung_ticks(n, t0, step, f0=1400, df=35, k=0.042):
    for i in range(n):
        taruh(ting(f0 + df * i, 0.14), t0 + i * step, k)


# ===== BAGIAN 1 (0.00 - 65.10 dtk) =====
alas(0.0, 15.45, bising(15.45, 90, 420), 0.025)
alas(15.45, 23.65, bising(8.20, 220, 1400), 0.032)
alas(23.65, 30.25, bising(6.60, 80, 360), 0.026)
alas(30.25, 37.45, bising(7.20, 120, 950), 0.030)
alas(37.45, 43.00, norm(bising(5.55, 65, 260) + 0.25 * np.sign(np.sin(2 * np.pi * 48 * wkt(5.55)))), 0.050)
alas(43.00, 49.45, bising(6.45, 160, 950), 0.024)
alas(49.45, 61.60, ombak(12.15), 0.058, 0.5)
alas(61.60, 65.10, bising(3.50, 75, 480), 0.048, 0.35)

# ===== BAGIAN 2 & 3 (65.10 - 177.00 dtk) =====
alas(65.10, 71.20, jangkrik(6.10), 0.014, 0.6)             # malam desa pelosok sepi
alas(71.20, 76.70, bising(5.50, 120, 560), 0.022, 0.5)     # angin bukit PLTS
alas(76.70, 81.60, bising(4.90, 240, 1450), 0.032, 0.45)   # warga desa bersorak
alas(81.60, 88.90, bising(7.30, 80, 380), 0.028, 0.4)      # ruangan uang lagi
alas(88.90, 96.70, bising(7.80, 260, 1600), 0.036, 0.5)    # sorak stadion megah
alas(96.70, 103.00, bising(6.30, 180, 1200), 0.028, 0.45)  # kawasan RS + sekolah
alas(103.00, 109.30, bising(6.30, 75, 360), 0.032, 0.4)    # hening tegang + hari 29
alas(109.30, 114.40, bising(5.10, 90, 460), 0.030, 0.4)    # malam peluncuran
alas(114.40, 119.90, bising(5.50, 180, 980), 0.020, 0.6)   # dengung orbit tenang
alas(119.90, 129.95, bising(10.05, 70, 320), 0.032, 0.5)   # hari 30 tegang
alas(129.95, 135.60, bising(5.65, 230, 1450), 0.030, 0.45) # distribusi sembako
alas(135.60, 143.55, bising(7.95, 120, 780), 0.024, 0.45)  # sore lega -> malam kaget
alas(143.55, 154.20, bising(10.65, 85, 520), 0.036, 0.5)   # angin malam sepi 23:40
alas(154.20, 177.00, jangkrik(22.80), 0.012, 0.8)          # malam hangat angkringan
alas(154.20, 177.00, bising(22.80, 110, 620), 0.022, 0.9)  # angin malam damai

# Whoosh tipis di semua 27 pergantian adegan
for s in (4.0, 9.65, 15.45, 23.65, 30.25, 37.45, 43.0, 49.45, 55.6, 61.6,
          65.1, 71.2, 76.7, 81.6, 88.9, 96.7, 103.0, 105.55, 109.3, 114.4,
          119.9, 129.95, 135.6, 143.55, 151.9, 154.2, 164.8):
    taruh(wus(0.34), max(0, s - 0.12), 0.10)

# Momen kunci Bagian 1
taruh(kertas(0.32), 4.15, 0.22)
taruh(dentum(), 8.80, 0.42)
taruh(pop(480), 10.65, 0.20)
langkah(6, 13.05, 0.24, 0.16)
taruh(ting(1320, 0.6), 17.85, 0.11)
hitung_ticks(12, 23.85, 0.08, 1500, 40, 0.045)
taruh(ping_hp(), 32.15, 0.16)
hitung_ticks(8, 43.45, 0.09, 1400, 30, 0.038)
hitung_ticks(10, 59.40, 0.08, 1450, 35, 0.042)
taruh(dentum(), 61.75, 0.28)

# Momen kunci Bagian 2 & 3
taruh(klik_saklar(), 73.05, 0.24)            # hero pencet saklar PLTS
taruh(ting(880, 0.85), 73.25, 0.11)          # listrik menyala!
hitung_ticks(12, 76.85, 0.08, 1480, 38, 0.044)
taruh(dentum(), 85.10, 0.26)                 # kaget sisa hampir 10 T!
hitung_ticks(10, 92.55, 0.08, 1420, 36, 0.042)
hitung_ticks(10, 100.05, 0.08, 1460, 36, 0.042)
taruh(dentum(), 105.70, 0.24)                # hari 29 panik!
langkah(10, 105.85, 0.28, 0.11)              # mondar-mandir
taruh(gemuruh_roket(4.1), 110.50, 0.34)      # nyala mesin roket bakso!
hitung_ticks(8, 112.55, 0.09, 1520, 42, 0.042)
taruh(ting(1046, 1.15), 114.65, 0.10)        # bakso masuk orbit!
for i in range(18):                          # detak jam tegang hari 30
    taruh(detak(1150 if i % 2 == 0 else 920), 120.20 + i * 0.50, 0.14)
taruh(dentum(), 127.55, 0.44)                # jeruji penjara membanting!
hitung_ticks(10, 135.80, 0.08, 1600, 45, 0.045)
taruh(chord_bebas(), 136.05, 0.10)           # napas lega sementara
taruh(dentum(), 139.65, 0.38)                # twist: masih sisa Rp20.000!
langkah(28, 143.75, 0.26, 0.14)              # lari di jalan malam sepi
for i in range(4):
    taruh(detak(1280 if i % 2 == 0 else 980), 152.00 + i * 0.45, 0.16)
taruh(wus(0.95), 155.85, 0.14)               # sorot lampu mobil lewat
taruh(kertas(0.32), 162.10, 0.24)            # surat robek!
taruh(chord_bebas(), 162.25, 0.18)           # 00:00 BEBAS!

# Pop halus tiap label muncul
for s in (0.35, 5.95, 10.65, 17.8, 21.3, 37.6, 40.9, 52.2, 55.6, 61.75,
          71.4, 76.9, 85.0, 91.2, 97.6, 105.7, 111.5, 120.2, 131.0, 140.4,
          145.0, 154.6, 162.2, 172.9):
    taruh(pop(680), s, 0.10)

out = np.tanh(out * 1.08) * 0.85
os.makedirs("assets", exist_ok=True)
with wave.open("assets/sfx.wav", "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(F)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print("sfx_full puncak:", round(float(np.abs(out).max()), 2), "durasi:", D)

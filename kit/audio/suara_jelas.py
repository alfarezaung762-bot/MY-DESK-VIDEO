# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Efek suara yang pasti terdengar: samakan volume tiap klip dulu, baru taruh menurut perannya.

Masalah yang dipecahkan: `gain_db` di mixer_sfx.py dihitung dari volume asli berkas. Berkas CC0 volumenya
sangat berbeda, jadi "-11 dB" pada berkas pelan menjadi bisu. Di survival-amazon v6, 78 dari 196 efek
lebih dari 14 dB di bawah narator. Di sini volume dinyatakan terhadap NARATOR, bukan terhadap berkas.

    from suara_jelas import Panggung
    p = Panggung("suara-final.mp3", durasi=83)
    p.efek(12.4, klip, "bintang", pan=0.2, nama="kail masuk air")
    p.latar(0, 18, klip_angin, "tempat", nama="sungai pagi")
    p.jadi("suara.wav")          # mencampur, mengukur, dan mencetak efek yang masih tidak terdengar

Memeriksa campuran yang sudah ada (stem harus berisi efek saja):
    uv run kit/audio/suara_jelas.py cek <narator> <efek.wav> <cue-sheet.md>
"""
import math
import re
import sys

import numpy as np

from mixer_sfx import SR_DEFAULT as SR, load_stereo, measure_lufs, place_loop_bed, write_wav_stereo

# Tinggi suara terhadap narator (dB). Satu momen hanya punya satu "bintang".
PERAN = {
    "bintang": 0.0,      # bunyi yang sedang diceritakan: cebur, petir, pintu terkunci
    "utama": -5.0,       # aksi yang terlihat di layar: langkah, ambil, geser
    "pendukung": -9.0,   # penegas potongan atau label: whoosh, pop
    "halus": -13.0,      # tekstur kecil: daun, tetes, klik berulang
}
LATAR = {"ramai": -15.0, "tempat": -19.0, "sunyi": -25.0}  # hujan/pasar, suasana biasa, sengaja sepi


def _db(x):
    return 20 * math.log10(max(float(x), 1e-7))


def _saring_hp(x):
    """Buang di bawah 180 Hz: speaker HP tidak membunyikannya, jadi jangan dihitung sebagai terdengar."""
    n = len(x)
    if n < 8:
        return x
    f = np.fft.rfftfreq(n, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, axis=0) * (1 / (1 + (180 / np.maximum(f, 1)) ** 4))[:, None], n, axis=0)


def keras_klip(x, jendela=0.1):
    """RMS terkeras per 0,1 detik (dB), seperti didengar dari speaker HP."""
    if not len(x):
        return -99.0
    y = (_saring_hp(x) ** 2).mean(1)
    h = min(len(y), int(SR * jendela))
    c = np.concatenate([[0], np.cumsum(y)])
    return 10 * math.log10(max((c[h:] - c[:-h]).max() / h, 1e-12))


def ekor(klip, detik):
    """Ambil bagian AKHIR sebuah riser. Memotong bagian awalnya membuang puncaknya, jadi terdengar kosong."""
    return klip[-int(detik * SR):]


class Panggung:
    def __init__(self, narator, durasi):
        self.n, self.durasi = int(durasi * SR), durasi
        v = load_stereo(narator)
        self.vo = np.zeros((self.n, 2), np.float32)
        m = min(self.n, len(v))
        self.vo[:m] = v[:m]
        self.ef, self.lt, self.cue = np.zeros_like(self.vo), np.zeros_like(self.vo), []
        h = SR // 100
        k = self.n // h
        e = np.sqrt((self.vo[: k * h] ** 2).mean(1).reshape(k, h).mean(1))
        self.acuan = _db(np.median(e[e > 10 ** (-35 / 20)]))  # kerasnya narator saat bicara
        # Selubung bicara 0..1 untuk ducking: turun cepat (30 ms), naik lagi pelan (220 ms).
        b, s = np.zeros(k), 0.0
        for i, a in enumerate((e > 10 ** ((self.acuan - 14) / 20)).astype(float)):
            s += (a - s) * (0.30 if a > s else 0.045)
            b[i] = s
        self.bicara = np.interp(np.arange(self.n), np.arange(k) * h, b).astype(np.float32)[:, None]

    def efek(self, t, klip, peran="utama", pan=0.0, nama="", mendarat=None, geser_db=0.0):
        """`mendarat`: detik di dalam klip yang harus jatuh tepat di t (puncak riser = panjang klip)."""
        tuju = self.acuan + PERAN[peran] + geser_db
        g = min(tuju - keras_klip(klip), 30.0)
        x = klip * 10 ** (g / 20)
        puncak = float(np.abs(x).max()) if len(x) else 0
        if puncak > 0.8:  # bunyi sangat pendek: jinakkan puncaknya, jangan pelankan seluruhnya
            x = np.tanh(x / 0.8) * 0.8
        s = (pan + 1) * math.pi / 4
        x = x * np.array([math.cos(s), math.sin(s)], np.float32) * math.sqrt(2)
        f = min(len(x) // 2, int(0.006 * SR))
        if f:
            x[:f] *= np.linspace(0, 1, f)[:, None]
            x[-f:] *= np.linspace(1, 0, f)[:, None]
        i = int((t - (mendarat or 0)) * SR)
        if i < 0:
            x, i = x[-i:], 0
        m = min(len(x), self.n - i)
        if m > 0:
            self.ef[i : i + m] += x[:m]
        self.cue.append((t, peran, nama))

    def latar(self, t0, t1, klip, tingkat="tempat", nama="", geser_db=0.0, tepi=0.5):
        x = np.zeros_like(self.vo)
        rata = 10 * math.log10(max(float((_saring_hp(klip) ** 2).mean()), 1e-12))
        place_loop_bed(x, klip, t0, t1, gain_db=self.acuan + LATAR[tingkat] + geser_db - rata, edge_fade=tepi)
        self.lt += x

    def jadi(self, keluar, duck_efek=-3.0, duck_latar=-4.0, sasaran=-14.5):
        """Ducking di sini persis sebesar angkanya. Saat narator diam, latar kembali naik."""
        d = lambda db: 10 ** (db * self.bicara / 20)
        self.ef_akhir = self.ef * d(duck_efek)
        x = self.vo + self.ef_akhir + self.lt * d(duck_latar)
        g = 1.0
        for _ in range(3):  # limiter lunak mengubah volume sedikit, jadi ukur lalu sesuaikan
            y = x * g
            y = np.where(np.abs(y) > 0.6, np.sign(y) * (0.6 + 0.26 * np.tanh((np.abs(y) - 0.6) / 0.26)), y)
            write_wav_stereo(keluar, y.astype(np.float32))
            lufs, puncak, teks = measure_lufs(keluar)
            if abs(lufs - sasaran) < 0.3:
                break
            g *= 10 ** ((sasaran - lufs) / 20)
        lapor(self.vo, self.ef_akhir, self.cue)
        return teks


def lapor(vo, ef, cue):
    h = SR // 10
    k = min(len(vo), len(ef)) // h
    e = lambda x: 10 * np.log10((_saring_hp(x[: k * h]) ** 2).mean(1).reshape(k, h).mean(1) + 1e-10)
    V, E = e(vo), e(ef)
    r = []
    for t, peran, nama in cue:
        a = max(0, int(t * 10) - 3)
        if a < k:
            r.append((E[a : a + 8].max() - max(float(np.median(V[a : a + 8])), -40), t, peran, nama))
    if not r:
        return print("tidak ada efek")
    d = np.array([x[0] for x in r])
    print(f"{len(r)} efek | tertutup narator (< -14 dB): {(d < -14).sum()} | terdengar: {((d >= -14) & (d < -4)).sum()} | jelas (> -4 dB): {(d >= -4).sum()}")
    for x in sorted(r)[:8]:
        if x[0] < -14:
            print(f"  TERTUTUP {x[0]:.0f} dB  detik {x[1]:.2f}  {x[3]}")
    isi = sorted(x[1] for x in r)
    kosong = [(a, b) for a, b in zip([0, *isi], [*isi, k / 10]) if b - a > 4]
    print("tanpa efek lebih dari 4 detik:", ", ".join(f"{a:.1f}-{b:.1f}" for a, b in kosong) or "tidak ada")


if __name__ == "__main__":
    if len(sys.argv) != 5 or sys.argv[1] != "cek":
        sys.exit(__doc__)
    teks = open(sys.argv[4], encoding="utf-8").read()
    cue = [(float(m[1]), "", m[3].strip() + " " + m[2]) for m in re.finditer(r"\| SFX \| ([\d.]+) \| `([^`]+)` \|[^|]+\|[^|]+\| ([^|]*)\|", teks)]
    lapor(load_stereo(sys.argv[2]), load_stereo(sys.argv[3]), cue)

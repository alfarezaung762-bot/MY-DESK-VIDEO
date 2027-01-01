# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Merapikan suara narasi: gabungkan bagian, percepat sedikit, tebalkan, lalu samakan volumenya.

Pakai (dari akar repo):
  uv run --python 3.12 kit/audio/olah_narasi.py <keluaran.mp3> <bagian1.wav> [bagian2.wav ...] [--tempo 1.10] [--jeda 0.35] [--lufs -14] [--angkat 4:5.75-6.25:5 ...]

- tempo : 1.00-1.15. Tinggi nada tidak berubah. Di atas 1.15 mulai terdengar terburu-buru.
- jeda  : hening antar bagian (detik). Hening bawaan di ujung tiap bagian dipotong dulu.
- lufs  : -14 sama dengan suara video sebelumnya.
- rapat : pendekkan hening antar kalimat tanpa mengubah cara bicaranya. 0.3 = sisakan 30% dari hening yang lebih dari 0,2 detik.
- biarkan: <bagian ke->:<mulai>-<selesai>, detik di berkas aslinya, yang jedanya tidak disentuh, misalnya hitungan "satu, dua, tiga".
- polos : tanpa penebal dan perata suara. Pakai kalau rekaman aslinya sudah enak didengar.
- imbang: <bagian ke->:<dB>, kalau satu bagian terdengar lebih keras atau pelan dari yang lain.
- angkat: keraskan satu kata yang terdengar berbisik. Tulis <bagian ke->:<mulai>-<selesai>:<dB>, detik di berkas aslinya.
"""
import argparse, re, subprocess, tempfile
from pathlib import Path
import numpy as np

SR = 48000
RANTAI = ("highpass=f=70,"
          "equalizer=f=170:t=q:w=1.0:g=2.5,"      # badan suara, supaya terdengar lebih besar
          "equalizer=f=3200:t=q:w=1.2:g=2.5,"     # kejelasan kata di speaker HP
          "acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=3dB")   # kata pelan ikut terdengar


def ff(*a, masuk=None):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", *a], input=masuk, capture_output=True, check=True)


def baca(f, saring=None):
    a = ["-i", str(f)] + (["-af", saring] if saring else [])
    return np.frombuffer(ff(*a, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-").stdout, np.float32)


def pangkas(x, sisa=.06):
    r = np.abs(x) > np.abs(x).max() * .012
    a, b = np.argmax(r), len(x) - np.argmax(r[::-1])
    k = int(sisa * SR)
    return x[max(0, a - k):b + k]


def rapatkan(x, faktor, biarkan, dasar=.2, ambang=-38):
    """Potong bagian tengah tiap hening; sambungannya dilebur 10 ms supaya tidak berbunyi klik."""
    h = SR // 200; n = len(x) // h
    e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)); sepi = e < np.abs(x).max() * 10 ** (ambang / 20)
    hasil, awal, i, c = [], 0, 0, SR // 100
    while i < n:
        j = i
        while j < n and sepi[j]: j += 1
        d = (j - i) * h / SR
        if d > dasar and i > 0 and j < n and not any(a <= i * h / SR <= b for a, b in biarkan):
            sisa = dasar + (d - dasar) * faktor; tengah = int(sisa * SR / 2); a, b = i * h + tengah, j * h - tengah
            y = x[awal:a + c].copy(); y[-c:] = y[-c:] * np.linspace(1, 0, c) + x[b - c:b] * np.linspace(0, 1, c)
            hasil.append(y); awal = b
        i = max(j, i + 1)
    return np.concatenate(hasil + [x[awal:]]).astype(np.float32)


def lufs(f):
    e = ff("-i", str(f), "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-").stderr.decode(errors="ignore")
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+)", e)[-1])


p = argparse.ArgumentParser()
p.add_argument("keluaran"); p.add_argument("bagian", nargs="+")
p.add_argument("--tempo", type=float, default=1.10); p.add_argument("--jeda", type=float, default=.35); p.add_argument("--lufs", type=float, default=-14)
p.add_argument("--angkat", nargs="*", default=[])
p.add_argument("--rapat", type=float, default=1); p.add_argument("--biarkan", nargs="*", default=[]); p.add_argument("--polos", action="store_true")
p.add_argument("--imbang", nargs="*", default=[])
k = p.parse_args()
imbang = {int(a.split(":")[0]): 10 ** (float(a.split(":")[1]) / 20) for a in k.imbang}
assert 0.9 <= k.tempo <= 1.2, "tempo di luar 0,9-1,2 merusak suara"

potong = []
for i, f in enumerate(k.bagian):
    x = baca(f).copy()
    for a in k.angkat:
        n, w, db = a.split(":"); m, s = (int(float(v) * SR) for v in w.split("-"))
        if int(n) == i + 1:                             # naik-turun 40 ms supaya tidak terdengar melompat
            r = int(.04 * SR); g = np.interp(np.arange(len(x)), [m - r, m, s, s + r], [1, 10 ** (float(db) / 20), 10 ** (float(db) / 20), 1])
            x = x * g.astype(np.float32)
    if k.rapat < 1:
        x = rapatkan(x, k.rapat, [tuple(map(float, b.split(":")[-1].split("-"))) for b in k.biarkan if int(b.split(":")[0] if ":" in b else 1) == i + 1])
    x = pangkas(x)
    rms = np.sqrt((x[np.abs(x) > .02] ** 2).mean())
    potong += ([np.zeros(int(SR * k.jeda * k.tempo), np.float32)] if i else []) + [x * min(.12 / rms, .95 / np.abs(x).max()) * imbang.get(i + 1, 1)]
with tempfile.TemporaryDirectory() as t:
    a, b = Path(t, "a.wav"), Path(t, "b.wav")
    ff("-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", ",".join(([f"atempo={k.tempo}"] if k.tempo != 1 else []) + ["highpass=f=60" if k.polos else RANTAI]), "-c:a", "pcm_f32le", str(a), masuk=np.concatenate(potong).astype(np.float32).tobytes())
    naik = k.lufs - lufs(a)[0]
    for _ in range(4):                                  # pembatas puncak menurunkan volume, jadi diukur lalu dikoreksi
        ff("-i", str(a), "-af", f"volume={naik:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled", "-c:a", "pcm_f32le", str(b))
        s = k.lufs - lufs(b)[0]
        if abs(s) < .15: break
        naik += s
    ff("-i", str(b), "-b:a", "192k", k.keluaran)
i, pk = lufs(k.keluaran)
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", k.keluaran], capture_output=True, text=True).stdout)
print(f"{Path(k.keluaran).name}: {d:.1f} dtk | {i} LUFS | puncak {pk} dBFS" + ("  << LEBIH DARI 3 MENIT" if d > 180 else ""))

# /// script
# requires-python = ">=3.11"
# dependencies = ["faster-whisper>=1.1"]
# ///
"""Mencari waktu tiap kata dari berkas suara, lalu mencocokkannya ke naskah asli.

Pakai (dari akar repo):
  uv run scripts/waktu-kata.py <suara.mp3> <naskah.md> <keluaran.json>

Naskah diambil dari blok ```text pertama. Tulisan di keluaran selalu dari naskah, hanya waktunya yang dari
suara, jadi caption tidak ikut salah dengar. Model diunduh sekali (sekitar 480 MB) dan berjalan lokal.
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

suara, naskah, keluaran = sys.argv[1:4]
teks = re.search(r"```text\r?\n(.*?)```", Path(naskah).read_text(encoding="utf-8"), re.S).group(1)
teks = re.sub(r"\[[^\]]*\]", " ", teks)  # buang tag suara
paragraf = [p.split() for p in re.split(r"\r?\n\s*\r?\n", teks.strip()) if p.strip()]
asli = [(k, i) for i, p in enumerate(paragraf) for k in p]
bersih = lambda s: re.sub(r"[^\w]", "", s.lower())

model = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6)
# suara dibuka dengan FFmpeg, supaya tidak bergantung pada versi PyAV
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", suara, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                     capture_output=True, check=True).stdout
hasil, info = model.transcribe(np.frombuffer(pcm, np.float32), language="id", word_timestamps=True, beam_size=5,
                               condition_on_previous_text=False)  # tanpa contekan naskah: contekan membuat kalimat pertama terlewat
dengar = [(w.word.strip(), w.start, w.end) for s in hasil for w in s.words]

a, b = [bersih(k) for k, _ in asli], [bersih(k) for k, _, _ in dengar]
waktu = [None] * len(asli)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == "equal":
        for i, j in zip(range(i1, i2), range(j1, j2)):
            waktu[i] = (dengar[j][1], dengar[j][2])
    elif op == "replace":  # salah dengar: bagi rentang waktunya menurut panjang kata
        mulai, selesai = dengar[j1][1], dengar[j2 - 1][2]
        panjang = [max(1, len(k)) for k in a[i1:i2]]
        t = mulai
        for i, p in zip(range(i1, i2), panjang):
            d = (selesai - mulai) * p / sum(panjang)
            waktu[i] = (t, t + d)
            t += d
cocok = sum(w is not None for w in waktu)
for i, w in enumerate(waktu):  # kata yang tidak terdengar: sisipkan di antara tetangganya
    if w is None:
        kiri = next((waktu[k][1] for k in range(i - 1, -1, -1) if waktu[k]), 0.0)
        kanan = next((waktu[k][0] for k in range(i + 1, len(waktu)) if waktu[k]), info.duration)
        waktu[i] = (kiri, min(kanan, kiri + 0.25))

kata = [{"kata": k, "paragraf": p, "mulai": round(w[0], 3), "selesai": round(w[1], 3)} for (k, p), w in zip(asli, waktu)]
Path(keluaran).write_text(json.dumps({"durasi": round(info.duration, 3), "kata": kata}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(asli)} kata di naskah, {len(dengar)} kata terdengar, {cocok} dapat waktu; durasi {info.duration:.2f} detik")

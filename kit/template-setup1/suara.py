# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Bunyi video ini: uv run suara.py -> assets/suara.wav (sudah tercampur narasi, sekitar -14,5 LUFS).

Bunyinya diambil dari kit/audio/bank_bunyi.py; mencarinya: node kit/pustaka.mjs cari <kata>. Di sini cukup tulis APA yang berbunyi dan KAPAN.
Kapan memakai apa: .agents/skills/buat-video/suara/kapan-pakai-sfx.md. Bunyi baru yang bisa dipakai lagi ditambahkan ke bank, bukan di sini."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../kit/audio"))
from bank_bunyi import *

p = mulai(__file__, "{{NARASI}}")
# e(detik, klip, peran, kiri-kanan, nama). Peran: bintang, utama, pendukung, halus. sampai(...) = puncaknya jatuh di detik itu. potong(...) = pindah gambar.
# p.latar(mulai, akhir, klip, tingkat, nama): suasana dari awal sampai akhir adegan. Tingkat: ramai, tempat, sunyi.

# ------------------------------------------------------------ pembuka (jangan mulai dari hening)
p.latar(0, {{DURASI}}, angin(8, .12, 3), "sunyi", "angin", tepi=.3)
e(0.02, hentak(.7), "bintang", 0, "pembuka")
burung_((.6, -.5), (2.1, .4))

selesai()

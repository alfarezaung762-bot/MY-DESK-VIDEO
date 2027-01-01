# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Mixer SFX 4-lapis stereo & mastering VO Sidechain Ducking untuk video pendek/panjang.

Arsitektur:
1. Voice-Over (VO) tengah (center), sumber pemicu sidechain.
2. Ambience Bed stereo (seamless equal-power crossfade loop), merunduk halus saat VO bicara.
3. Action Foley & Diegetic SFX stereo (panning posisi layar + variasi pitch ±4-6%).
4. Retention Transitions & Accents (whoosh/riser/impact mendarat 2-4 frame sebelum cut).

Target broadcast akhir: -14.0 s.d. -15.2 LUFS, True Peak <= -1.0 dBFS.
"""
import math
import os
import re
import subprocess
import wave
import numpy as np

SR_DEFAULT = 48000


def load_stereo(path, sr=SR_DEFAULT, rate=1.0, trim=None):
    """Dekode file audio apa pun (24-bit WAV, MP3, OGG, mono/stereo) lewat ffmpeg menjadi float32 (N, 2)."""
    cmd = ["ffmpeg", "-v", "error", "-i", str(path)]
    if trim is not None and trim > 0:
        cmd += ["-t", f"{float(trim):.4f}"]
    if abs(rate - 1.0) > 1e-4:
        af = f"aresample={sr},asetrate={int(round(sr * rate))},aresample={sr}"
        cmd += ["-af", af]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(sr), "pipe:1"]
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"ffmpeg gagal membaca {path}: {err}")
    arr = np.frombuffer(proc.stdout, dtype=np.float32)
    if arr.size == 0:
        return np.zeros((0, 2), dtype=np.float32)
    return arr.reshape(-1, 2).copy()


def pan_gains(pan):
    """Constant-power stereo panning untuk pan in [-1.0 (kiri), +1.0 (kanan)]."""
    p = max(-1.0, min(1.0, float(pan)))
    theta = (p + 1.0) * (math.pi / 4.0)
    return math.cos(theta), math.sin(theta)


def _apply_fades(seg, fade_in, fade_out, sr):
    n = seg.shape[0]
    if n <= 0:
        return seg
    fi = min(n, max(0, int(round(fade_in * sr))))
    fo = min(n, max(0, int(round(fade_out * sr))))
    if fi > 1:
        seg[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
    if fo > 1:
        seg[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]
    return seg


def place_event(buf, clip, t_start, gain_db=0.0, pan=0.0, fade_in=0.005, fade_out=0.02, sr=SR_DEFAULT):
    """Tempatkan satu klip stereo ke `buf` pada `t_start` detik dengan gain dB, pan, dan fade."""
    if clip.shape[0] == 0:
        return
    seg = clip.copy()
    gain = float(10.0 ** (float(gain_db) / 20.0))
    seg = _apply_fades(seg, fade_in, fade_out, sr)

    gL, gR = pan_gains(pan)
    # Normalisasi agar pan=0.0 mempertahankan volume asli (cos(pi/4) = 0.7071 -> * sqrt(2) = 1.0)
    sqrt2 = math.sqrt(2.0)
    seg[:, 0] *= gain * gL * sqrt2
    seg[:, 1] *= gain * gR * sqrt2

    i0 = int(round(t_start * sr))
    if i0 < 0:
        seg = seg[-i0:]
        i0 = 0
    if i0 >= buf.shape[0] or seg.shape[0] == 0:
        return
    n = min(seg.shape[0], buf.shape[0] - i0)
    buf[i0:i0 + n] += seg[:n]


def place_loop_bed(buf, clip, t0, t1, gain_db=-24.0, crossfade=0.35, edge_fade=0.55, sr=SR_DEFAULT):
    """Buat loop stereo mulus (equal-power crossfade di tiap sambungan) pada rentang [t0, t1]."""
    target_n = int(round((t1 - t0) * sr))
    if target_n <= 0 or clip.shape[0] == 0:
        return
    cl = clip.shape[0]
    xf = min(int(round(crossfade * sr)), max(1, cl // 3))

    if cl >= target_n:
        bed = clip[:target_n].copy()
    else:
        step = cl - xf
        bed = np.zeros((target_n + xf, 2), dtype=np.float32)
        u = np.linspace(0.0, math.pi / 2.0, xf, dtype=np.float32)
        w_in = np.sin(u)[:, None]
        w_out = np.cos(u)[:, None]
        pos = 0
        first = True
        while pos < target_n:
            chunk = clip.copy()
            if not first and xf > 1:
                ov = min(xf, bed.shape[0] - pos)
                bed[pos:pos + ov] = bed[pos:pos + ov] * w_out[:ov] + chunk[:ov] * w_in[:ov]
                rest = min(cl - ov, bed.shape[0] - (pos + ov))
                if rest > 0:
                    bed[pos + ov:pos + ov + rest] = chunk[ov:ov + rest]
            else:
                copy_n = min(cl, bed.shape[0] - pos)
                bed[pos:pos + copy_n] = chunk[:copy_n]
            pos += step
            first = False
        bed = bed[:target_n]

    bed = _apply_fades(bed, edge_fade, edge_fade, sr)
    gain = float(10.0 ** (float(gain_db) / 20.0))
    bed *= gain

    i0 = max(0, int(round(t0 * sr)))
    n = min(bed.shape[0], buf.shape[0] - i0)
    if n > 0:
        buf[i0:i0 + n] += bed[:n]


def write_wav_stereo(path, arr, sr=SR_DEFAULT):
    """Tulis numpy (N, 2) float32 menjadi WAV stereo 16-bit PCM dengan soft-limit aman."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    x = np.asarray(arr, dtype=np.float32)
    peak = float(np.abs(x).max()) if x.size else 0.0
    if peak > 0.95:
        x = np.tanh(x / 0.95) * 0.95
    x = np.clip(x, -1.0, 1.0)
    pcm = (x * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def stem_rms_db(arr):
    if arr.size == 0:
        return -99.0
    rms = float(np.sqrt(np.mean(np.square(arr, dtype=np.float64))))
    return -99.0 if rms <= 1e-10 else 20.0 * math.log10(rms)


def measure_lufs(path):
    """Ukur integrated LUFS dan true peak (dBFS) memakai ffmpeg ebur128."""
    proc = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    txt = (proc.stderr or "") + "\n" + (proc.stdout or "")
    tail = txt[txt.rfind("Summary"):] if "Summary" in txt else txt
    m_i = re.search(r"I:\s+(-?\d+(?:\.\d+)?)\s+LUFS", tail)
    m_p = re.search(r"Peak:\s+(-?\d+(?:\.\d+)?)\s+dBFS", tail)
    lufs = float(m_i.group(1)) if m_i else -24.0
    peak = float(m_p.group(1)) if m_p else 0.0
    return lufs, peak, f"I: {lufs:.1f} LUFS, Peak: {peak:.1f} dBFS"


def master_with_vo(
    vo_path,
    sfx_events_path,
    ambience_path,
    out_wav_path,
    durasi,
    duck_amb_db=-7.0,
    duck_sfx_db=-3.5,
    target_lufs=-14.5,
    sr=SR_DEFAULT,
):
    """Campur VO + Ambience Bed + SFX Events dengan Sidechain Ducking & normalisasi LUFS broadcast."""
    os.makedirs(os.path.dirname(os.path.abspath(out_wav_path)), exist_ok=True)
    tmp_wav = str(out_wav_path) + ".pre.wav"
    dur = float(durasi)
    fade_st = max(0.0, dur - 0.15)

    # Terjemahkan dB ducking kasar ke rasio sidechain yang alami
    amb_ratio = max(2.0, min(10.0, abs(float(duck_amb_db)) * 0.85))
    sfx_ratio = max(1.5, min(5.0, max(1.5, abs(float(duck_sfx_db)) * 0.65)))

    fc = (
        f"[0:a]aresample={sr},aformat=channel_layouts=stereo,highpass=f=75,volume=1.0,"
        f"atrim=0:{dur:.4f},asetpts=PTS-STARTPTS,asplit=3[vo_mix][vo_sc1][vo_sc2];"
        f"[1:a]aresample={sr},aformat=channel_layouts=stereo,"
        f"atrim=0:{dur:.4f},asetpts=PTS-STARTPTS[amb_raw];"
        f"[amb_raw][vo_sc1]sidechaincompress=threshold=0.025:ratio={amb_ratio:.2f}:attack=15:release=260:makeup=1[amb_duck];"
        f"[2:a]aresample={sr},aformat=channel_layouts=stereo,"
        f"atrim=0:{dur:.4f},asetpts=PTS-STARTPTS[sfx_raw];"
        f"[sfx_raw][vo_sc2]sidechaincompress=threshold=0.04:ratio={sfx_ratio:.2f}:attack=10:release=160:makeup=1[sfx_duck];"
        f"[vo_mix][amb_duck][sfx_duck]amix=inputs=3:duration=first:normalize=0,"
        f"alimiter=limit=0.89:attack=3:release=40:level=disabled,"
        f"afade=t=out:st={fade_st:.3f}:d=0.15,apad=whole_dur={dur:.4f},atrim=0:{dur:.4f}[out]"
    )
    cmd = [
        "ffmpeg", "-v", "error", "-y",
        "-i", str(vo_path),
        "-i", str(ambience_path),
        "-i", str(sfx_events_path),
        "-filter_complex", fc,
        "-map", "[out]",
        "-ar", str(sr), "-ac", "2", "-c:a", "pcm_s16le",
        tmp_wav,
    ]
    r = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"Mix sidechain gagal: {r.stderr.strip()}")

    lufs, peak, summary = measure_lufs(tmp_wav)
    if abs(lufs - target_lufs) > 0.8:
        trim_db = max(-6.0, min(8.0, target_lufs - lufs))
        r2 = subprocess.run(
            [
                "ffmpeg", "-v", "error", "-y", "-i", tmp_wav,
                "-af", f"volume={trim_db:.2f}dB,alimiter=limit=0.89:attack=3:release=40:level=disabled",
                "-ar", str(sr), "-ac", "2", "-c:a", "pcm_s16le",
                str(out_wav_path),
            ],
            capture_output=True, encoding="utf-8", errors="replace",
        )
        if r2.returncode != 0:
            raise RuntimeError(f"Trim LUFS gagal: {r2.stderr.strip()}")
        os.remove(tmp_wav)
        lufs, peak, summary = measure_lufs(out_wav_path)
    else:
        os.replace(tmp_wav, out_wav_path)

    return summary

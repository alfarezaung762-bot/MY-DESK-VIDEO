"""Helper rig kamera sinematik Blender Python (daur ulang lintas proyek).

Disarikan dari:
- waylow/add_camera_rigs     : arsitektur fisik Dolly, Crane/Jib, Orbit & Dolly-Zoom (Vertigo)
- shrimbly/blockout          : 8 kurva easing & getaran bermotivasi (shudder) tanpa merusak Aim
- AustinZ21/cinematic-skills : disiplin 22 gerakan kamera terstruktur & daftar periksa sutradara
- smixs/visual-skills        : prinsip dramaturgi dulu ("Apa yang berubah?") baru kamera bergerak

Aturan emas anti-goyang:
- Bawaan SEMUA shot = stabil (getar=None / jenis="none").
- Getaran HANYA boleh dipakai untuk 4 momen bermotivasi: "impact", "panic", "dizzy", "rumble".
- Getaran rotasi selalu digabung ke `guling` SEBELUM `kam.lihat(...)` agar tidak ditimpa Track/Aim.
"""
import math
from mathutils import Vector

V = Vector
BATAS_2D_DEG = 35.0
_JENIS_GETAR = ("none", "impact", "panic", "dizzy", "rumble")


def kurva(u, jenis="smooth"):
    """Hitung 8 kurva easing dari progres u terpotong ke [0.0, 1.0]."""
    u = max(0.0, min(1.0, float(u)))
    if jenis == "linear":
        return u
    if jenis == "smooth":
        return u * u * (3.0 - 2.0 * u)
    if jenis == "ease_in":
        return u * u * u
    if jenis == "ease_out":
        return 1.0 - (1.0 - u) ** 3
    if jenis == "ease_in_out":
        return 4.0 * u * u * u if u < 0.5 else 1.0 - ((-2.0 * u + 2.0) ** 3) / 2.0
    if jenis == "snap":
        return 1.0 - (1.0 - u) ** 5
    if jenis == "anticipate":
        c1 = 1.70158
        return max(-0.18, min(1.0, (c1 + 1.0) * (u ** 3) - c1 * (u ** 2)))
    if jenis == "overshoot":
        c1 = 1.70158
        return max(0.0, min(1.18, 1.0 + (c1 + 1.0) * ((u - 1.0) ** 3) + c1 * ((u - 1.0) ** 2)))
    raise ValueError(f"Jenis kurva tidak dikenal: {jenis!r}")


def _smooth01(a, b, x):
    if b <= a:
        return 1.0 if x >= b else 0.0
    u = max(0.0, min(1.0, (x - a) / (b - a)))
    return u * u * (3.0 - 2.0 * u)


def getar_bermotivasi(t, jenis="none", t_mulai=0.0, amp=None, dur=None, freq=None):
    """Kembalikan (Vector_offset_pos, offset_guling_deg) khusus momen bermotivasi.

    jenis yang diizinkan:
    - "none"   : (0, 0, 0), 0.0  [BAWAAN untuk semua shot umum]
    - "impact" : sentakan pendek meluruh (ledakan, pintu dibanting, berhenti mendadak)
    - "panic"  : gemetar cemas terkendali saat tokoh panik ekstrem
    - "dizzy"  : oleng pelan disorientasi (kepala pusing, pingsan, linglung)
    - "rumble" : getaran frekuensi rendah berat (mesin, gempa, kendaraan besar)
    """
    if jenis not in _JENIS_GETAR:
        raise ValueError(f"Jenis getar tidak dikenal: {jenis!r}. Pilihan: {_JENIS_GETAR}")
    if jenis == "none":
        return V((0.0, 0.0, 0.0)), 0.0

    dt = t - t_mulai
    if dt < 0.0:
        return V((0.0, 0.0, 0.0)), 0.0

    if jenis == "impact":
        d = 0.45 if dur is None else max(0.05, float(dur))
        if dt > d:
            return V((0.0, 0.0, 0.0)), 0.0
        a = 0.028 if amp is None else float(amp)
        f = 26.0 if freq is None else float(freq)
        env = math.exp(-dt * (3.6 / d)) * max(0.0, 1.0 - dt / d)
        pos = V((
            a * env * math.sin(dt * f),
            0.0,
            a * 0.80 * env * math.cos(dt * f * 0.87),
        ))
        roll = 1.2 * (a / 0.028) * env * math.sin(dt * f * 0.70)
        return pos, roll

    # Jendela aktif dengan ramp-in/out halus 0.12s untuk panic / dizzy / rumble
    env = _smooth01(0.0, 0.12, dt)
    if dur is not None:
        d = max(0.15, float(dur))
        if dt > d:
            return V((0.0, 0.0, 0.0)), 0.0
        env *= 1.0 - _smooth01(max(0.0, d - 0.12), d, dt)

    if jenis == "panic":
        a = 0.0085 if amp is None else float(amp)
        f = 14.0 if freq is None else float(freq)
        pos = V((
            a * env * math.sin(dt * f),
            0.0,
            a * 0.72 * env * math.cos(dt * f * 0.83),
        ))
        roll = 0.75 * env * math.sin(dt * f * 0.55)
        return pos, roll

    if jenis == "dizzy":
        a = 0.020 if amp is None else float(amp)
        f = 2.6 if freq is None else float(freq)
        pos = V((
            a * env * math.sin(dt * f),
            0.0,
            a * 0.65 * env * math.sin(dt * f * 1.45),
        ))
        roll = 3.8 * env * math.sin(dt * f * 0.85)
        return pos, roll

    # "rumble": dominan sumbu Z
    a = 0.014 if amp is None else float(amp)
    f = 22.0 if freq is None else float(freq)
    pos = V((
        a * 0.35 * env * math.sin(dt * f * 0.77),
        0.0,
        a * env * math.cos(dt * f),
    ))
    roll = 0.40 * env * math.sin(dt * f * 0.61)
    return pos, roll


def _terapkan_getar(t, getar):
    if getar is None:
        return V((0.0, 0.0, 0.0)), 0.0
    if isinstance(getar, dict):
        return getar_bermotivasi(t, **getar)
    raise TypeError("Parameter `getar` harus None atau dict argumen getar_bermotivasi().")


def _set_lensa_dof(kam, lens, fstop):
    kam.o.data.lens = lens
    if fstop is not None and kam.o.data.dof.use_dof:
        kam.o.data.dof.aperture_fstop = fstop


def _clamp_2d(deg):
    return max(-BATAS_2D_DEG, min(BATAS_2D_DEG, float(deg)))


def _progres(t, t0, t1, ease):
    return kurva((t - t0) / max(1e-6, t1 - t0), ease)


def tembak(
    kam, t, t0, t1,
    mata0, mata1, trg0, trg1,
    lens0=30.0, lens1=None,
    fstop=3.0,
    guling0=0.0, guling1=None,
    ease="ease_out",
    fokus=None,
    getar=None,
):
    """Gerak dolly / pan / push-in / whip-pan linear-to-target yang stabil (bawaan tanpa goyang)."""
    u = _progres(t, t0, t1, ease)
    l1 = lens0 if lens1 is None else lens1
    g1 = guling0 if guling1 is None else guling1
    _set_lensa_dof(kam, lens0 + (l1 - lens0) * u, fstop)
    sh_pos, sh_roll = _terapkan_getar(t, getar)
    m = V(mata0).lerp(V(mata1), u) + sh_pos
    tg = V(trg0).lerp(V(trg1), u)
    fk = tg if fokus is None else V(fokus)
    kam.lihat(m, tg, fokus=fk, guling=guling0 + (g1 - guling0) * u + sh_roll)


def crane(
    kam, t, t0, t1,
    pivot,
    panjang0, elev0, azim0,
    panjang1=None, elev1=None, azim1=None,
    trg0=None, trg1=None,
    lens0=28.0, lens1=None,
    fstop=3.0,
    guling0=0.0, guling1=None,
    ease="ease_in_out",
    fokus=None,
    batas_2d=False,
    getar=None,
):
    """Rig Crane / Jib fisik (pivot + panjang lengan + elevasi + azimut).

    Konvensi Blender menghadap -Y:
    - azim = 0°   -> tepat di depan (-Y)
    - azim > 0°   -> geser ke kanan (+X)
    - azim < 0°   -> geser ke kiri (-X)
    - elev > 0°   -> naik di atas pivot.z
    - elev < 0°   -> low-angle di bawah pivot.z
    """
    u = _progres(t, t0, t1, ease)
    p1 = panjang0 if panjang1 is None else panjang1
    e1 = elev0 if elev1 is None else elev1
    a0 = _clamp_2d(azim0) if batas_2d else float(azim0)
    a1_raw = azim0 if azim1 is None else azim1
    a1 = _clamp_2d(a1_raw) if batas_2d else float(a1_raw)
    l1 = lens0 if lens1 is None else lens1
    g1 = guling0 if guling1 is None else guling1

    pj = panjang0 + (p1 - panjang0) * u
    el = math.radians(elev0 + (e1 - elev0) * u)
    az = math.radians(a0 + (a1 - a0) * u)
    hor = pj * math.cos(el)
    pv = V(pivot)

    _set_lensa_dof(kam, lens0 + (l1 - lens0) * u, fstop)
    sh_pos, sh_roll = _terapkan_getar(t, getar)
    m = pv + V((hor * math.sin(az), -hor * math.cos(az), pj * math.sin(el))) + sh_pos
    ta = pv if trg0 is None else V(trg0)
    tb = ta if trg1 is None else V(trg1)
    tg = ta.lerp(tb, u)
    fk = tg if fokus is None else V(fokus)
    kam.lihat(m, tg, fokus=fk, guling=guling0 + (g1 - guling0) * u + sh_roll)


def orbit_aman(
    kam, t, t0, t1,
    pusat,
    radius0, sudut0, sudut1,
    z0, z1=None,
    radius1=None,
    trg_z=None,
    lens0=28.0, lens1=None,
    fstop=3.0,
    guling0=0.0, guling1=None,
    ease="ease_in_out",
    batas_2d=True,
    fokus=None,
    getar=None,
):
    """Orbit melingkar mengelilingi pusat; batas_2d=True mengunci azimut aman ±35° untuk sprite 2D."""
    u = _progres(t, t0, t1, ease)
    s0 = _clamp_2d(sudut0) if batas_2d else float(sudut0)
    s1 = _clamp_2d(sudut1) if batas_2d else float(sudut1)
    r1 = radius0 if radius1 is None else radius1
    zc1 = z0 if z1 is None else z1
    l1 = lens0 if lens1 is None else lens1
    g1 = guling0 if guling1 is None else guling1

    ps = V(pusat)
    rad = radius0 + (r1 - radius0) * u
    az = math.radians(s0 + (s1 - s0) * u)
    zc = z0 + (zc1 - z0) * u

    _set_lensa_dof(kam, lens0 + (l1 - lens0) * u, fstop)
    sh_pos, sh_roll = _terapkan_getar(t, getar)
    m = V((ps.x + rad * math.sin(az), ps.y - rad * math.cos(az), zc)) + sh_pos
    tg = V((ps.x, ps.y, ps.z if trg_z is None else trg_z))
    fk = tg if fokus is None else V(fokus)
    kam.lihat(m, tg, fokus=fk, guling=guling0 + (g1 - guling0) * u + sh_roll)


def dolly_zoom(
    kam, t, t0, t1,
    target,
    jarak0, jarak1,
    lens0=32.0,
    z_mata=None,
    x_offset=0.0,
    fstop=3.2,
    guling0=0.0, guling1=None,
    ease="ease_in_out",
    getar=None,
):
    """Hitchcock / Vertigo Dolly-Zoom: subjek tetap seukuran sambil perspektif latar berubah drastis."""
    u = _progres(t, t0, t1, ease)
    tg = V(target)
    j0 = max(0.2, float(jarak0))
    j = max(0.2, j0 + (float(jarak1) - j0) * u)
    lens = max(14.0, min(120.0, float(lens0) * (j / j0)))
    g1 = guling0 if guling1 is None else guling1

    _set_lensa_dof(kam, lens, fstop)
    sh_pos, sh_roll = _terapkan_getar(t, getar)
    zm = tg.z if z_mata is None else float(z_mata)
    m = V((tg.x + float(x_offset), tg.y - j, zm)) + sh_pos
    kam.lihat(m, tg, fokus=tg, guling=guling0 + (g1 - guling0) * u + sh_roll)


def potong_shot(t, daftar_shot):
    """Panggil shot aktif dari daftar [(t0, t1, fn), ...]; jatuh ke shot terakhir jika t >= t1 akhir."""
    if not daftar_shot:
        raise ValueError("daftar_shot tidak boleh kosong.")
    for _, t1, fn in daftar_shot:
        if t < t1:
            return fn(t)
    return daftar_shot[-1][2](t)

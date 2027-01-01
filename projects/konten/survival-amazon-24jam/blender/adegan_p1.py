"""Babak 1 (a1..c4, 12 adegan, 1.644 frame = 54.80 dtk) — v3 Master Quality.
- Panggung bebas Z-fighting + foreground crowd-POV (a1)
- Close-up insert tangan menekan tombol remote + reaksi penonton cheer->kaget TEPAT saat kilat (a4)
"""
import math, random
import dasar
from dasar import *
from rig_2d import Tokoh2D, ayun_jalan, ayun_bahu, kedip_otomatis, taruh_inst, bidang_cetak, buat_mesh_kanopi_aerial
from adegan_bersama import anim_debu, kapsul_waktu, panggung_terbuka, hutan_amazon


# ---------------------------------------------------------------- a1 (0.00 - 5.60s, 168f): DRAMATIC 3-SHOT VIRAL HOOK!
def a1():
    crowd, debu = panggung_terbuka("cheer", fg_crowd=True)
    kapsul_waktu((0.0, 1.75, 0.0), layar_mode="siap")
    ring_scan = cincin((0.0, 1.75, 0.50), 0.92, 0.022, bahan_nyala("scan-cyan", "#38F2FF", 12.0), None, (0, 0, 1), 36)
    ring_scan.visible_shadow = False
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.14)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.14)
    kam = Kamera(lensa=34, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.060 * abs(math.sin(t * 3.5 + ph))
            o.rotation_euler[1] = math.radians(3.8 * math.sin(t * 2.6 + ph))

        # Cincin energi pemindai cyan menyapu naik-turun di kapsul waktu!
        ring_scan.location[2] = 0.48 + 1.98 * (0.5 - 0.5 * math.cos(t * 2.2))
        rs = 1.0 + 0.035 * math.sin(t * 8.0)
        ring_scan.scale = (rs, rs, 1.0)

        if t < 1.55:
            # SHOT 1: Extreme Low-Angle Dutch-Tilt Push-In ke Profesor gila + remote penuh tanpa terpotong!
            u1 = halus(0.0, 1.55, t)
            prof.atur(
                lok=(-1.15, 0.42, 0.0), arah=8, ekspresi="licik", kedip=kedip_otomatis(t, 0.9),
                bahu_r=86 + 10 * math.sin(t * 6.0), siku_r=72,
                bahu_l=-126, siku_l=-26,
                kepala=6 * math.sin(t * 4.2), napas=0.016 * math.sin(t * 3.6),
            )
            hero.atur(lok=(1.15, 0.28, 0.0), arah=-8, ekspresi="senyum", bahu_r=18, siku_r=16, bahu_l=-18, siku_l=-16)
            sh = V((0.014 * math.sin(t * 21.0), 0.0, 0.011 * math.cos(t * 17.0)))
            kam.o.data.lens = 28.0 + 4.0 * u1
            kam.o.data.dof.aperture_fstop = 3.8
            kam.lihat(
                V((-1.72, -3.15, 1.08)).lerp(V((-1.42, -2.55, 1.38)), u1) + sh,
                V((-1.26, 0.44, 1.34)).lerp(V((-1.30, 0.44, 1.36)), u1),
                fokus=(-1.22, 0.42, 1.36),
                guling=-6.0 * (1.0 - 0.55 * u1),
            )
        elif t < 3.25:
            # SHOT 2: Low-Angle Hero Orbit & Crane Sweep naik menyusuri kapsul waktu cyan!
            u2 = halus(1.55, 3.25, t)
            prof.atur(
                lok=(-1.15, 0.42, 0.0), arah=8, ekspresi="licik",
                bahu_r=36, siku_r=28, bahu_l=-118, siku_l=-24,
            )
            hero.atur(lok=(1.15, 0.28, 0.0), arah=-8, ekspresi="senyum", bahu_r=18, siku_r=16, bahu_l=-18, siku_l=-16)
            kam.o.data.lens = 24.0 + 4.0 * u2
            kam.o.data.dof.aperture_fstop = 2.8
            kam.lihat(
                V((1.55, -2.25, 0.78)).lerp(V((-0.95, -3.65, 1.92)), u2),
                V((0.0, 1.75, 1.45)).lerp(V((0.0, 1.75, 2.08)), u2),
                fokus=(0.0, 1.75, 1.65),
                guling=4.5 * (1.0 - u2),
            )
        else:
            # SHOT 3: Dynamic Crowd-POV Swoop & Push-In ke Hero yang antusias!
            u3 = halus(3.25, 5.60, t)
            prof.atur(
                lok=(-1.15, 0.42, 0.0), arah=8, ekspresi="senang", kedip=kedip_otomatis(t, 0.8),
                bahu_r=ayun_bahu(t, 3.25, 5.5, 34, 88, 0.35, 0.35, 6.0, 2.2), siku_r=28,
                bahu_l=-142, siku_l=-22, kepala=5 * math.sin(t * 2.5),
            )
            hero.atur(
                lok=(1.15, 0.28, 0.0), arah=-8, ekspresi="senang" if t > 4.1 else "senyum",
                kedip=kedip_otomatis(t, 1.4),
                bahu_r=22 + 26 * halus(4.0, 5.4, t), siku_r=16,
                bahu_l=-18, siku_l=-16, napas=0.022 * abs(math.sin(t * 4.0)),
            )
            kam.o.data.lens = 26.0 + 9.0 * u3
            kam.o.data.dof.aperture_fstop = 3.0
            kam.lihat(
                V((-2.10, -6.35, 1.78)).lerp(V((0.82, -3.55, 1.52)), u3),
                V((-0.35, 1.25, 1.62)).lerp(V((0.92, 0.35, 1.34)), u3),
                fokus=V((0.0, 0.85, 1.45)).lerp(V((1.15, 0.28, 1.38)), u3),
                guling=0.0,
            )

    return perbarui, 168 / 30


# ---------------------------------------------------------------- a2 (5.60 - 9.50s, 117f): LATERAL 3/4 + EXCITED CROWD
def a2():
    crowd, debu = panggung_terbuka("cheer", fg_crowd=True)
    _, pintu, _, _, _, _ = kapsul_waktu((0.0, 1.75, 0.0), layar_mode="siap")
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.14)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.14)
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        for o, bz, ph in crowd:
            o.location[2] = bz + 0.065 * abs(math.sin(t * 3.6 + ph))
            o.rotation_euler[1] = math.radians(4.2 * math.sin(t * 2.8 + ph))
        buka = halus(0.95, 1.95, t)
        pintu.location[0] = -1.08 * buka
        prof.atur(lok=(-1.18, 0.55, 0.0), arah=8, ekspresi="senang", kedip=kedip_otomatis(t, 0.5),
                  bahu_r=28, siku_r=22, bahu_l=-92, siku_l=-28)
        if t < 1.80:
            hero.atur(
                lok=(1.05, 0.28, 0.0), arah=-6, ekspresi="senang",
                bahu_r=ayun_bahu(t, 0.1, 1.75, 22, 152, 0.35, 0.3, 6.0, 2.2), siku_r=18,
                bahu_l=-18, siku_l=-16,
            )
        else:
            uw = halus(1.80, 3.65, t)
            gw = ayun_jalan(t - 1.80, freq=2.8, amp=22.0)
            hero.atur(lok=(1.05 - 1.05 * uw, 0.28 + 1.24 * uw, 0.362 * halus(3.0, 3.65, t)), arah=0, hadapan="belakang", **gw)
        u = halus(0.0, 3.90, t)
        kam.lihat(V((1.45, -6.95, 1.48)).lerp(V((0.65, -6.05, 1.56)), u), V((0.05, 1.55, 1.65)).lerp(V((0.0, 1.72, 1.68)), u), fokus=(0.0, 0.95, 1.48))

    return perbarui, 117 / 30


# ---------------------------------------------------------------- a3 (9.50 - 14.00s, 135f): HERO INSIDE HOLLOW POD & CLOSES EYES
def a3():
    _, debu = panggung_terbuka("cheer")
    _, pintu, _, _, _, _ = kapsul_waktu((0.0, 1.75, 0.0), layar_mode="siap")
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.14)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    holo = bidang_cetak("holo-5m", "layar_5menit.png", 0.88, 0.36, p=(-0.56, 0.25, 2.30), nyala=1.14, murni=True)
    holo.visible_shadow = False
    kam = Kamera(lensa=28, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        tutup = halus(2.2, 3.6, t)
        pintu.location[0] = -1.08 * (1.0 - tutup)
        uh = halus(0.45, 0.95, t)
        holo.scale = (uh, uh, uh)
        holo.location[2] = 2.30 + 0.04 * math.sin(t * 2.8)
        prof.atur(
            lok=(-0.98, 0.52, 0.0), arah=10, ekspresi="licik", kedip=kedip_otomatis(t, 1.2),
            bahu_r=28, siku_r=30, bahu_l=ayun_bahu(t, 0.2, 4.3, -24, -108, 0.4, 0.4, 6.0, 1.8), siku_l=-32,
            kepala=-5, napas=0.012 * math.sin(t * 2.2),
        )
        tutup_mata = t >= 3.25 or kedip_otomatis(t, 0.6)
        hero.atur(
            lok=(0.0, 1.62, 0.362), arah=0, ekspresi="senyum", kedip=tutup_mata,
            bahu_r=14, siku_r=14, bahu_l=-14, siku_l=-14,
            kepala=5 * math.sin(t * 2.2) if t < 3.25 else -3, napas=0.010 * math.sin(t * 2.1),
        )
        u = halus(0.0, 4.50, t)
        kam.lihat(V((-0.38, -5.85, 1.78)).lerp(V((-0.24, -5.15, 1.74)), u), V((-0.22, 1.38, 1.78)).lerp(V((-0.14, 1.48, 1.78)), u), fokus=(0.0, 1.55, 1.58))

    return perbarui, 135 / 30


# ---------------------------------------------------------------- a4 (14.00 - 19.00s, 150f): INSERT TOMBOL + REAKSI PENONTON CHEER->KAGET!
def a4():
    c_cheer, c_kaget, debu = panggung_terbuka(dua_crowd=True, fg_crowd=True)
    pod, pintu, l_siap, l_merah, l_hijau, _ = kapsul_waktu((0.0, 1.75, 0.0), layar_mode="siap")
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.14)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    MF = bahan_nyala("flash-portal", "#B8F8FF", 16.0)
    flash = bola((0.0, 1.65, 1.55), 0.1, MF, seg=18)
    flash.visible_shadow = False
    MB = bahan_nyala("btn-glow", "#FF3B30", 14.0)
    btn_glow = bola((0.0, -0.025, 0.026), 0.052, MB, induk=prof.prop_r, seg=12)
    btn_glow.visible_shadow = False
    kam = Kamera(lensa=32, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        pintu.location[0] = 0.0
        hilang = t >= 2.25
        # Swap reaksi penonton TEPAT saat kapsul menghilang!
        for o, bz, ph in c_cheer:
            o.hide_render = hilang
            o.location[2] = bz + 0.05 * abs(math.sin(t * 3.4 + ph))
        for o, bz, ph in c_kaget:
            o.hide_render = not hilang
            loncat = 0.24 * math.sin(math.pi * min(1.0, max(0.0, (t - 2.25) / 0.52))) if hilang else 0.0
            o.location[2] = bz + loncat + 0.04 * abs(math.sin(t * 5.0 + ph))

        pod.hide_render = hilang
        for c in pod.children_recursive:
            c.hide_render = hilang
        l_merah.hide_render = True
        l_hijau.hide_render = True

        if 1.45 <= t <= 2.65:
            uf = math.sin(math.pi * (t - 1.45) / 1.20)
            flash.hide_render = False
            sc = 0.2 + 2.8 * uf
            flash.scale = (sc, sc, sc)
        else:
            flash.hide_render = True

        # Kilau tombol remote tepat saat ditekan (t=1.05-1.60s)
        btn_glow.hide_render = not (1.05 <= t <= 1.60)

        sh = 0.032 * math.sin(t * 42.0) * math.exp(-max(0, t - 2.15) * 4.5) if t > 1.8 else 0.0
        prof.atur(
            lok=(-1.12, 0.45, 0.0), arah=8, ekspresi="kaget" if t > 2.4 else "licik",
            bahu_r=ayun_bahu(t, 0.20, 1.68, 36, 88, 0.30, 0.25, 4.0, 2.2),
            siku_r=ayun_bahu(t, 0.20, 1.68, 22, 76, 0.30, 0.25, 2.0, 2.0),
            bahu_l=-24 if t < 2.25 else -128, siku_l=-22 if t < 2.25 else -32,
        )
        hero.atur(lok=(0.0, 1.62, 0.362), arah=0, ekspresi="senyum", kedip=True,
                  bahu_r=14, siku_r=12, bahu_l=-14, siku_l=-12)
        if hilang:
            hero.akar.hide_render = True
            for c in hero.akar.children_recursive:
                c.hide_render = True

        if t < 1.55:
            # Close-up insert: wajah Profesor + tangan mengangkat remote & tombol merah menyala!
            kam.o.data.lens = 34
            ui = halus(0.0, 1.55, t)
            kam.lihat(V((-1.38, -2.55, 1.38)).lerp(V((-1.34, -2.20, 1.32)), ui), V((-1.32, 0.43, 1.28)), fokus=(-1.35, 0.43, 1.26))
        else:
            # Whip pullback ke panggung lebar untuk ledakan teleportasi & reaksi penonton!
            kam.o.data.lens = 26
            u = halus(1.55, 5.00, t)
            kam.lihat(V((0.0, -6.95, 1.82)).lerp(V((0.0, -9.05, 2.22)), u) + V((sh, 0, sh * 0.7)), V((0.0, 1.55, 1.78)), fokus=(0.0, 0.85, 1.5))

    return perbarui, 150 / 30


# ---------------------------------------------------------------- b1 (19.00 - 23.50s, 135f)
def b1():
    debu = hutan_amazon("pagi")
    _, pintu, _, _, _, _ = kapsul_waktu((-0.25, 1.85, 0.0), layar_mode="siap")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    kam = Kamera(lensa=27, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        buka = halus(0.25, 1.15, t)
        pintu.location[0] = -1.08 * buka
        if t < 2.2:
            uw = halus(0.65, 2.2, t)
            gw = ayun_jalan(t - 0.65, freq=2.4, amp=20.0)
            z_h = 0.362 * (1.0 - halus(0.65, 1.45, t))
            hero.atur(lok=(-0.25 + 0.65 * uw, 1.68 - 1.38 * uw, z_h), arah=0, hadapan="depan", ekspresi="senyum" if t < 1.35 else "kaget", **gw)
        else:
            hero.atur(
                lok=(0.40, 0.30, 0.0), arah=-4, hadapan="depan", ekspresi="kaget",
                kedip=kedip_otomatis(t, 0.9),
                bahu_r=ayun_bahu(t, 2.2, 4.4, 18, 96, 0.4, 0.35, 5.0, 2.0), siku_r=30,
                bahu_l=ayun_bahu(t, 2.2, 4.4, -18, -96, 0.4, 0.35, 5.0, 2.0), siku_l=-30,
                kepala=10 * math.sin(t * 2.6),
            )
        u = halus(0.0, 4.50, t)
        kam.lihat(V((0.20, -4.95, 1.62)).lerp(V((-0.35, -6.15, 1.78)), u), V((-0.05, 1.55, 1.65)).lerp(V((0.15, 1.15, 1.68)), u), fokus=(0.25, 0.45, 1.45))

    return perbarui, 135 / 30


# ---------------------------------------------------------------- b1b (23.50 - 26.20s, 81f)
def b1b():
    debu = hutan_amazon("pagi")
    kapsul_waktu((-0.45, 1.95, 0.0), layar_mode="siap")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.18)
    kam = Kamera(lensa=24, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(lok=(0.45, 0.35, 0.0), arah=0, hadapan="belakang",
                  bahu_r=118, siku_r=34, bahu_l=-118, siku_l=-34, kepala=6 * math.sin(t * 2.2))
        u = halus(0.0, 2.70, t)
        kam.lihat(V((0.85, -5.85, 0.88)).lerp(V((-0.45, -8.35, 3.10)), u), V((0.0, 2.2, 2.15)).lerp(V((0.0, 4.4, 3.35)), u), fokus=(0.25, 0.95, 1.65))

    return perbarui, 81 / 30


# ---------------------------------------------------------------- b2 (26.20 - 30.00s, 114f)
def b2():
    debu = hutan_amazon("pagi")
    _, pintu, l_siap, l_merah, _, _ = kapsul_waktu((-0.55, 1.75, 0.0), layar_mode="siap")
    pintu.location[0] = -1.08
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    lamp_m = lampu((0.55, 0.45, 2.15), (-0.1, 1.1, 1.4), 0.0, 2.4, "#FF2E2E")
    kam = Kamera(lensa=30, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        merah = t >= 2.90
        l_siap.hide_render = merah
        l_merah.hide_render = not merah
        lamp_m.data.energy = 320.0 * (0.7 + 0.3 * math.sin(t * 10.0)) if merah else 0.0
        hero.atur(
            lok=(0.76, 0.35, 0.0), arah=-12, hadapan="depan",
            ekspresi="panik", kedip=kedip_otomatis(t, 0.7),
            bahu_r=ayun_bahu(t, 0.2, 2.8, 22, 112, 0.25, 0.25, 14.0, 4.8), siku_r=38,
            bahu_l=-22, siku_l=-20, kepala=6 * math.sin(t * 5.2),
        )
        u = halus(0.0, 3.80, t)
        kam.lihat(V((1.85, -4.45, 1.62)).lerp(V((1.15, -4.95, 1.72)), u), V((0.05, 1.35, 1.72)), fokus=(0.35, 0.75, 1.55))

    return perbarui, 114 / 30


# ---------------------------------------------------------------- b2b (30.00 - 34.80s, 144f)
def b2b():
    debu = hutan_amazon("pagi")
    _, pintu, _, _, _, _ = kapsul_waktu((-0.55, 1.75, 0.0), layar_mode="merah")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    lamp_m = lampu((0.45, 0.35, 2.25), (-0.3, 1.1, 1.5), 340.0, 2.4, "#FF2E2E")
    kam = Kamera(lensa=32, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        lamp_m.data.energy = 320.0 * (0.72 + 0.28 * math.sin(t * 9.0))
        tutup = halus(2.75, 3.15, t)
        pintu.location[0] = -1.08 * (1.0 - tutup)
        sh = 0.032 * math.sin(t * 42.0) * math.exp(-max(0, t - 3.15) * 4.0) if t > 3.05 else 0.0
        hero.atur(
            lok=(0.78, 0.32, 0.0), arah=-8, hadapan="depan", ekspresi="panik",
            bahu_r=132, siku_r=56, bahu_l=-132, siku_l=-56, kepala=5 * math.sin(t * 5.0),
        )
        u = halus(0.0, 4.80, t)
        kam.lihat(V((-0.10, -5.25, 1.85)).lerp(V((0.05, -5.95, 1.95)), u) + V((sh, 0, sh * 0.7)), V((-0.12, 1.48, 2.02)).lerp(V((0.02, 1.45, 1.88)), u), fokus=(-0.25, 1.15, 1.95))

    return perbarui, 144 / 30


# ---------------------------------------------------------------- c1 (34.80 - 40.30s, 165f)
def c1():
    debu = hutan_amazon("pagi")
    kapsul_waktu((-1.55, 2.25, 0.0), layar_mode="merah")
    stop = bidang_cetak("sp-stop", "tanda_stop.png", 1.12, 1.12, p=(0.48, 0.45, 2.52), nyala=1.08, transparan=True)
    stop.visible_shadow = False
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    kam = Kamera(lensa=27, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        berhenti = t >= 4.25
        us = halus(4.25, 4.65, t)
        stop.hide_render = not berhenti
        stop.scale = (us, us, us)
        if not berhenti:
            u_r = halus(0.0, 4.25, t)
            gw = ayun_jalan(t, freq=3.6, amp=28.0)
            hero.atur(lok=(-0.35 + 1.15 * u_r, 0.45, 0.0), arah=0, hadapan="samping", ekspresi="panik", **gw)
        else:
            hero.atur(lok=(0.80, 0.45, 0.0), arah=-6, hadapan="depan", ekspresi="kaget",
                      bahu_r=38, siku_r=34, bahu_l=-38, siku_l=-34, kepala=-8)
        u = halus(0.0, 5.50, t)
        kam.lihat(V((-0.45, -6.35, 1.68)).lerp(V((0.35, -7.05, 1.78)), u), V((0.0, 1.25, 1.65)).lerp(V((0.15, 1.15, 1.72)), u), fokus=(0.45, 0.50, 1.48))

    return perbarui, 165 / 30


# ---------------------------------------------------------------- c2 (40.30 - 43.50s, 96f)
def c2():
    debu = hutan_amazon("pagi")
    kapsul_waktu((0.0, 2.35, 0.0), layar_mode="merah")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        uw = halus(0.0, 1.9, t)
        if t < 1.9:
            gw = ayun_jalan(t, freq=2.4, amp=18.0)
            hero.atur(lok=(0.75 - 0.75 * uw, 0.35 + 0.35 * uw, 0.0), arah=0, hadapan="belakang", **gw)
        else:
            hero.atur(lok=(0.0, 0.70, 0.0), arah=0, hadapan="belakang",
                      bahu_r=16, siku_r=16, bahu_l=-16, siku_l=-16, napas=0.012 * math.sin(t * 2.0))
        u = halus(0.0, 3.20, t)
        kam.lihat(V((0.50, -4.65, 1.72)).lerp(V((0.15, -5.45, 1.98)), u), V((0.0, 1.65, 1.62)).lerp(V((0.0, 2.05, 1.78)), u), fokus=(0.0, 0.85, 1.50))

    return perbarui, 96 / 30


# ---------------------------------------------------------------- c3 (43.50 - 50.50s, 210f): AERIAL TOP-DOWN
def _buat_kabut_lembut(nama="amz-mist-soft", skala=0.045, max_alfa=0.22):
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*hx("#ECF4F0"), 1.0)
    em.inputs["Strength"].default_value = 0.90
    mx = nt.nodes.new("ShaderNodeMixShader")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = skala
    nz.inputs["Detail"].default_value = 6.0
    nz.inputs["Roughness"].default_value = 0.64
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[0].color = 0.56, (0.0, 0.0, 0.0, 1.0)
    rp.color_ramp.elements[1].position, rp.color_ramp.elements[1].color = 0.85, (max_alfa, max_alfa, max_alfa, 1.0)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"])
    nt.links.new(rp.outputs["Color"], mx.inputs["Fac"])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    m.surface_render_method = "BLENDED"
    return m


def c3():
    dasar._BAHAN.clear()
    langit_fisik(elevasi_deg=16.0, putar_deg=65.0, kuat=0.10, udara=1.25, ozon=1.9, awan=(0.50, 0.80))
    LANTAI = bahan("amz-base-hi", "#0F2612", 0.94, "#244F1E", 42.0, 0.35, ao=0.58, kasar_var=0.16)
    SUNGAI = bahan("amz-river-hi", "#5A4730", 0.14, "#443422", 8.0, 0.06, Coat_Weight=0.92, ao=0.0, kasar_var=0.08)
    MIST_LO = _buat_kabut_lembut("amz-cloud-lo", skala=0.055, max_alfa=0.18)
    MIST_HI = _buat_kabut_lembut("amz-cloud-hi", skala=0.038, max_alfa=0.24)
    LASER = bahan_nyala("laser-ukur", "#FFD23F", 10.5)
    PIN = bahan_nyala("pin-merah", "#FF2E2E", 10.5)
    POD_DOT = bahan_nyala("pod-dot", "#E6F2FF", 6.5)

    kotak((0, 0, -0.5), (180, 220, 0.5), LANTAI, tumpul=0)
    probe_pantul_planar("refl-sungai", (0.0, 0.0, 0.12), (70.0, 95.0, 1.0), 1.0)

    pts_utama = [(14.0 * math.sin((-90 + i * (186 / 79)) * 0.055) + 4.5 * math.cos((-90 + i * (186 / 79)) * 0.12) - 3.0, -90 + i * (186 / 79), 0.08) for i in range(80)]
    tali(pts_utama, 1.45, SUNGAI)
    sx0l = 14.0 * math.sin(24 * 0.055) + 4.5 * math.cos(24 * 0.12) - 3.0
    tali([(sx0l - (i / 27) * 30.0 + 3.2 * math.sin((i / 27) * 7.5), 24 + i * 2.1 + 2.4 * math.cos((i / 27) * 6.0), 0.07) for i in range(28)], 0.65, SUNGAI, kecil=0.45)
    sx0r = 14.0 * math.sin(-18 * 0.055) + 4.5 * math.cos(-18 * 0.12) - 3.0
    tali([(sx0r + (i / 25) * 32.0 + 3.0 * math.sin((i / 25) * 7.0), -18 - i * 1.9 + 2.2 * math.sin((i / 25) * 5.0), 0.07) for i in range(26)], 0.58, SUNGAI, kecil=0.42)

    me_kn = buat_mesh_kanopi_aerial()
    rng = random.Random(404)
    k = 0
    for gx in range(-44, 48, 4):
        for gy in range(-72, 78, 4):
            sx_riv = 14.0 * math.sin(gy * 0.055) + 4.5 * math.cos(gy * 0.12) - 3.0
            if abs(gx - sx_riv) < 2.65:
                continue
            skip_trib = False
            if 22 <= gy <= 84 and gx < sx_riv:
                tu = max(0.0, min(1.0, (gy - 24.0) / 56.7))
                if abs(gx - (sx0l - tu * 30.0 + 3.2 * math.sin(tu * 7.5))) < 1.9:
                    skip_trib = True
            if -68 <= gy <= -16 and gx > sx_riv:
                tu = max(0.0, min(1.0, (-18.0 - gy) / 47.5))
                if abs(gx - (sx0r + tu * 32.0 + 3.0 * math.sin(tu * 7.0))) < 1.8:
                    skip_trib = True
            if skip_trib:
                continue
            sc = rng.uniform(1.12, 1.65)
            taruh_inst(f"kna_{k}", me_kn, (gx + rng.uniform(-1.35, 1.35), gy + rng.uniform(-1.35, 1.35) + (1.8 if (gx // 4) % 2 == 0 else 0.0), 0.0), rng.uniform(0, 360), (sc, sc, sc * 0.88))
            k += 1

    cloud_lo = kotak((0.0, 0.0, 16.0), (160.0, 200.0, 0.02), MIST_LO, tumpul=0)
    cloud_hi = kotak((0.0, 0.0, 24.0), (160.0, 200.0, 0.02), MIST_HI, tumpul=0)
    cloud_lo.visible_shadow = cloud_hi.visible_shadow = False

    px_pin, py_pin = 3.5, -4.0
    pod_dot = bola((px_pin, py_pin, 6.5), 0.55, POD_DOT, (1.0, 1.0, 0.6), seg=16)
    cincin_pin = cincin((px_pin, py_pin, 6.5), 1.45, 0.20, PIN, None, (0, 0, 1), 32)
    lbl_kamu = bidang_cetak("pin-kamu", "label_kamu_sini.png", 7.6, 2.34, p=(px_pin, py_pin - 3.6, 6.8), rot=(-90, 0, 0), nyala=1.18, murni=True)
    for o in (pod_dot, cincin_pin, lbl_kamu):
        o.visible_shadow = False

    z_hud = 26.0
    hud_grp = kosong("hud-aerial", None, (0.0, 0.0, z_hud))
    bar_h = kotak((0.0, 5.2, 0.0), (11.6, 0.28, 0.12), LASER, induk=hud_grp, tumpul=0)
    tick_hl = kotak((-5.8, 5.2, 0.0), (0.28, 1.6, 0.12), LASER, induk=hud_grp, tumpul=0)
    tick_hr = kotak((5.8, 5.2, 0.0), (0.28, 1.6, 0.12), LASER, induk=hud_grp, tumpul=0)
    bar_v = kotak((5.8, 0.0, 0.0), (0.28, 19.6, 0.12), LASER, induk=hud_grp, tumpul=0)
    lbl_ukur = bidang_cetak("lbl-ukur", "label_amazon_ukur.png", 12.2, 3.44, p=(0.0, 9.8, 0.35), rot=(-90, 0, 0), nyala=1.15, murni=True, induk=hud_grp)
    for o in (bar_h, tick_hl, tick_hr, bar_v, lbl_ukur):
        o.visible_shadow = False

    matahari(9.8, "#FFD98E", (66, 0, 65), 1.4)
    pasang_atmosfer(
        kuat_bloom=0.34, batas=1.08, ukuran=0.44,
        lift=(0.95, 0.99, 1.04, 1.0), gamma=(1.01, 1.00, 0.99, 1.0), gain=(1.08, 1.02, 0.92, 1.0),
        mist_mulai=60.0, mist_dalam=170.0, mist_warna="#D8E8EE", mist_kuat=0.12,
    )
    kam = Kamera(lensa=32, bukaan=8.0)

    def perbarui(t):
        cloud_lo.location[0] = 4.5 * math.sin(t * 0.22)
        cloud_hi.location[0] = -6.0 * math.sin(t * 0.16)
        u = halus(0.0, 7.00, t)
        z_cam = 56.0 + 76.0 * u
        kam.lihat(V((0.0, -2.5 * (1.0 - 0.6 * u), z_cam)), V((0.0, 0.8, 0.0)), fokus=(0.0, 0.0, 10.0))
        k_cam = (z_cam - z_hud) / 36.0
        hud_grp.scale = (k_cam, k_cam, 1.0)
        sp = 1.0 + 0.30 * abs(math.sin(t * 4.5))
        cincin_pin.scale = (sp, sp, 1.0)
        ul = halus(0.35, 2.15, t)
        show_l = ul > 0.05
        for o in (bar_h, tick_hl, tick_hr, bar_v):
            o.hide_render = not show_l
        if show_l:
            bar_h.scale = (ul, 1.0, 1.0)
            tick_hl.location[0] = -5.8 * ul
            tick_hr.location[0] = 5.8 * ul
            bar_v.scale = (1.0, ul, 1.0)
        uu = halus(1.15, 1.85, t)
        lbl_ukur.hide_render = uu < 0.04
        if uu >= 0.04:
            lbl_ukur.scale = (uu, uu, 1.0)

    return perbarui, 210 / 30


# ---------------------------------------------------------------- c4 (50.50 - 54.80s, 129f)
def c4():
    debu = hutan_amazon("pagi")
    kapsul_waktu((-1.15, 1.95, 0.0), layar_mode="merah")
    papan = bidang_cetak("sp-noburu", "tanda_no_buru.png", 1.72, 0.55, p=(0.48, 1.15, 2.48), nyala=1.06, murni=True)
    papan.visible_shadow = False
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("tongkat", 1.0), nyala=0.20)
    kam = Kamera(lensa=28, bukaan=2.5)

    def perbarui(t):
        anim_debu(debu, t)
        up = halus(0.25, 0.75, t)
        papan.scale = (up, up, up)
        hero.atur(
            lok=(0.72, 0.45, 0.0), arah=-6, ekspresi="mikir" if t < 1.8 else "senyum",
            kedip=kedip_otomatis(t, 0.8),
            bahu_r=ayun_bahu(t, 0.3, 3.8, 62, 18, 0.45, 0.4, 4.0, 1.2), siku_r=26,
            bahu_l=-22, siku_l=-24, kepala=8 * math.sin(t * 2.2),
            napas=0.014 * math.sin(t * 2.1),
        )
        hero.prop_r.hide_render = False
        u = halus(0.0, 4.30, t)
        kam.lihat(V((-0.85, -5.75, 1.65)).lerp(V((0.08, -6.55, 1.78)), u), V((0.08, 1.35, 1.66)).lerp(V((0.05, 1.42, 1.72)), u), fokus=(0.45, 0.55, 1.50))

    return perbarui, 129 / 30


ADEGAN_P1 = {
    "a1": a1, "a2": a2, "a3": a3, "a4": a4,
    "b1": b1, "b1b": b1b, "b2": b2, "b2b": b2b,
    "c1": c1, "c2": c2, "c3": c3, "c4": c4,
}

"""Babak 2 (d1a..f4, 16 adegan, 2.136 frame = 71.20 dtk) — Survival Hutan Amazon (Air, Semut Peluru, Hujan, Gubuk, Piranha, Nyamuk 4mm, Malam)."""
import math, random
import dasar
from dasar import *
from rig_2d import (
    Tokoh2D, ayun_jalan, ayun_bahu, kedip_otomatis, bidang_cetak,
    buat_semut_peluru, buat_piranha, buat_nyamuk_amazon, buat_gubuk_daun, buat_hujan, anim_hujan,
)
from adegan_bersama import anim_debu, kapsul_waktu, hutan_amazon


# ---------------------------------------------------------------- d1a (54.80 - 58.50s, 111f)
def d1a():
    debu = hutan_amazon("pagi")
    kapsul_waktu((-1.35, 2.15, 0.0), layar_mode="merah")
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("tongkat", 1.0), nyala=0.20)
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(
            lok=(0.52, 0.45, 0.0), arah=-8, ekspresi="senyum" if t > 1.8 else "mikir",
            kedip=kedip_otomatis(t, 0.5),
            bahu_r=ayun_bahu(t, 0.4, 3.5, 24, 108, 0.4, 0.4, 6.0, 1.8), siku_r=28,
            bahu_l=-22, siku_l=-24, kepala=6 * math.sin(t * 2.0), napas=0.013 * math.sin(t * 2.2),
        )
        hero.prop_r.hide_render = False
        u = halus(0.0, 3.70, t)
        kam.lihat(V((-1.10, -5.25, 1.56)).lerp(V((-0.35, -4.65, 1.62)), u), V((0.35, 0.65, 1.48)), fokus=(0.45, 0.50, 1.45))

    return perbarui, 111 / 30


# ---------------------------------------------------------------- d1b (58.50 - 62.10s, 108f): SUNGAI BERBAKTERI
def d1b():
    debu = hutan_amazon("pagi")
    AIR = bahan("air-sungai-kotor", "#4E5634", 0.08, "#384022", 10.0, 0.14, Coat_Weight=0.95, ao=0.0, kasar_var=0.08)
    BUB = bahan_nyala("gelembung-bakteri", "#A8E03A", 2.8, 0.85)
    kotak((0.0, 2.2, 0.015), (9.5, 4.4, 0.06), AIR, tumpul=0)
    probe_pantul_planar("refl-bakteri", (0.0, 2.0, 0.05), (9.5, 4.4, 1.0), 0.35)
    gelembung = []
    rng = random.Random(311)
    for i in range(18):
        bx, by = rng.uniform(-1.8, 1.8), rng.uniform(0.6, 3.2)
        br = rng.uniform(0.04, 0.10)
        b_o = bola((bx, by, 0.04), br, BUB, seg=10)
        b_o.visible_shadow = False
        gelembung.append((b_o, bx, by, rng.uniform(0, 6.28), br))
    papan = bidang_cetak("sp-bak", "tanda_bakteri.png", 1.88, 0.57, p=(0.15, 2.45, 2.02), nyala=1.10, murni=True)
    papan.visible_shadow = False
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    kam = Kamera(lensa=26, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        for o, bx, by, ph, br in gelembung:
            s = 0.7 + 0.5 * abs(math.sin(t * 2.6 + ph))
            o.scale = (s, s, s)
            o.location[2] = 0.03 + 0.08 * ((t * 0.45 + ph) % 1.0)
        up = halus(0.35, 0.85, t)
        papan.scale = (up, up, up)
        hero.atur(lok=(-0.78, 0.10, 0.0), arah=14, ekspresi="kaget",
                  bahu_r=36, siku_r=34, bahu_l=-102, siku_l=-44, kepala=-6)
        u = halus(0.0, 3.60, t)
        kam.lihat(V((0.35, -5.25, 1.12)).lerp(V((0.05, -4.85, 1.35)), u), V((-0.15, 1.75, 1.05)).lerp(V((-0.10, 1.95, 1.15)), u), fokus=(0.0, 1.65, 0.95))

    return perbarui, 108 / 30


# ---------------------------------------------------------------- d2 (62.10 - 67.90s, 174f): CORONG DAUN TADAH HUJAN
def d2():
    debu = hutan_amazon("pagi")
    tetes = buat_hujan(42, ((-1.4, 1.4), (-0.6, 1.4), (1.1, 4.6)), miring=4.0, benih=22)
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("corong", 1.12), nyala=0.20)
    kam = Kamera(lensa=30, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        anim_hujan(tetes, t, z_min=1.25, z_max=4.6, kec=5.2)
        hero.atur(
            lok=(0.05, 0.55, 0.0), arah=-4, ekspresi="senang" if t > 2.6 else "senyum",
            kedip=kedip_otomatis(t, 0.6),
            bahu_r=ayun_bahu(t, 0.3, 5.5, 42, 118, 0.45, 0.45, 5.0, 1.6), siku_r=38,
            bahu_l=-24, siku_l=-26, kepala=6 * math.sin(t * 1.8), napas=0.014 * math.sin(t * 2.1),
        )
        hero.prop_r.hide_render = False
        u = halus(0.0, 5.80, t)
        kam.lihat(V((-0.95, -4.45, 1.54)).lerp(V((0.75, -3.95, 1.66)), u), V((0.05, 0.55, 1.48)), fokus=(0.05, 0.55, 1.45))

    return perbarui, 174 / 30


# ---------------------------------------------------------------- d3 (67.90 - 72.00s, 123f): CEK PANGKAL POHON PAKAI RANTING (CLEAR CORRIDOR!)
def d3():
    debu = hutan_amazon("pagi")
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("tongkat", 1.15), nyala=0.22)
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        if t < 1.6:
            uw = halus(0.0, 1.6, t)
            gw = ayun_jalan(t, freq=2.2, amp=16.0)
            hero.atur(lok=(0.95 - 0.85 * uw, 0.45, 0.0), arah=-8, hadapan="samping", balik_x=True, ekspresi="mikir", **gw)
        else:
            hero.atur(
                lok=(0.10, 0.45, 0.0), arah=-12, hadapan="depan", ekspresi="kaget" if t > 3.1 else "mikir",
                bahu_r=ayun_bahu(t, 1.7, 4.0, 38, 88, 0.25, 0.25, 10.0, 4.2), siku_r=28,
                bahu_l=-24, siku_l=-26, condong=-8 * halus(1.7, 2.5, t), kepala=-8,
            )
        hero.prop_r.hide_render = False
        u = halus(0.0, 4.10, t)
        kam.lihat(V((0.85, -4.65, 1.48)).lerp(V((0.15, -4.15, 1.32)), u), V((-0.15, 0.75, 1.12)).lerp(V((-0.25, 0.65, 0.92)), u), fokus=(0.0, 0.50, 1.05))

    return perbarui, 123 / 30


# ---------------------------------------------------------------- d4a (72.00 - 76.20s, 126f): MAKRO SEMUT PELURU (BEBAS HALANGAN!)
def d4a():
    debu = hutan_amazon("pagi")
    LOG = bahan("ant-log", "#4A321F", 0.88, "#2F1E12", 14.0, 0.36, ao=0.60, lumut_atas="#3F6122")
    tabung((-1.4, 0.65, 0.14), (1.4, 0.65, 0.14), 0.18, LOG, None, 12, 0.04, r2=0.16)
    ant, kaki_l = buat_semut_peluru((0.0, 0.55, 0.31), skala=1.32, rot_z=-18)
    ant2, _ = buat_semut_peluru((-0.58, 0.62, 0.31), skala=0.95, rot_z=-36)
    lampu((0.65, -0.95, 1.35), (0.0, 0.55, 0.38), 95, 1.8, "#FFE6BA")
    kam = Kamera(lensa=48, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        u = halus(0.0, 4.20, t)
        ant.location[0] = -0.14 + 0.24 * u
        ant.rotation_euler[2] = math.radians(-18 + 10 * math.sin(t * 2.4))
        for kp, side, yi in kaki_l:
            kp.rotation_euler[0] = math.radians(16 * math.sin(t * 14.0 + yi * 2.1 + (0 if side > 0 else math.pi)))
        ant2.location[0] = -0.62 + 0.20 * u
        kam.lihat(V((0.45, -1.25, 0.92)).lerp(V((-0.25, -1.05, 0.82)), u), V((0.0, 0.55, 0.42)), fokus=(0.0, 0.55, 0.42))

    return perbarui, 126 / 30


# ---------------------------------------------------------------- d4b (76.20 - 80.10s, 117f): SENGATAN 24 JAM (BEBAS HALANGAN!)
def d4b():
    debu = hutan_amazon("pagi")
    LOG = bahan("ant-log", "#4A321F", 0.88, "#2F1E12", 14.0, 0.36, ao=0.60, lumut_atas="#3F6122")
    tabung((-1.4, 0.65, 0.14), (1.4, 0.65, 0.14), 0.18, LOG, None, 12, 0.04, r2=0.16)
    ant, kaki_l = buat_semut_peluru((0.0, 0.52, 0.31), skala=1.42, rot_z=-8)
    papan = bidang_cetak("sp-semut", "tanda_semut_24jam.png", 0.90, 0.285, p=(0.0, 0.92, 1.12), nyala=1.18, murni=True)
    papan.visible_shadow = False
    lampu((0.65, -0.95, 1.55), (0.0, 0.55, 0.45), 105, 1.8, "#FFE6BA")
    kam = Kamera(lensa=44, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        up = halus(0.25, 0.72, t)
        papan.scale = (up, up, up)
        ant.rotation_euler[0] = math.radians(14 + 6 * math.sin(t * 8.0))
        for kp, side, yi in kaki_l:
            kp.rotation_euler[0] = math.radians(18 * math.sin(t * 18.0 + yi * 2.0))
        u = halus(0.0, 3.90, t)
        kam.lihat(V((-0.18, -2.05, 0.94)).lerp(V((0.18, -2.35, 1.08)), u), V((0.0, 0.62, 0.68)), fokus=(0.0, 0.55, 0.50))

    return perbarui, 117 / 30


# ---------------------------------------------------------------- d5 (80.10 - 83.20s, 93f): AMAN BERSANDAR
def d5():
    debu = hutan_amazon("pagi")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20)
    kam = Kamera(lensa=27, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(
            lok=(0.35, 0.55, 0.0), arah=-6, ekspresi="senyum", kedip=kedip_otomatis(t, 0.4),
            bahu_r=ayun_bahu(t, 0.2, 2.2, 118, 22, 0.35, 0.45, 4.0, 1.5), siku_r=38,
            bahu_l=-22, siku_l=-20, napas=0.016 * math.sin(t * 2.0),
        )
        u = halus(0.0, 3.10, t)
        kam.lihat(V((0.85, -5.25, 1.52)).lerp(V((0.15, -4.55, 1.58)), u), V((0.35, 0.55, 1.48)), fokus=(0.35, 0.55, 1.45))

    return perbarui, 93 / 30


# ---------------------------------------------------------------- e1 (83.20 - 88.00s, 144f): JAM 15:00 CAHAYA MEREDUP
def e1():
    debu = hutan_amazon("mendung")
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_l=("jam15", 1.15), nyala=0.22)
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(
            lok=(-0.15, 0.45, 0.0), arah=8, ekspresi="kaget" if t > 2.4 else "mikir",
            kedip=kedip_otomatis(t, 0.6),
            bahu_r=18, siku_r=18,
            bahu_l=ayun_bahu(t, 0.2, 4.4, -24, -108, 0.4, 0.4, 4.0, 1.4), siku_l=-44,
            kepala=8 * math.sin(t * 1.9),
        )
        hero.prop_l.hide_render = False
        u = halus(0.0, 4.80, t)
        kam.lihat(V((0.85, -4.85, 1.62)).lerp(V((-0.45, -5.85, 1.82)), u), V((-0.10, 0.65, 1.52)), fokus=(-0.15, 0.50, 1.50))

    return perbarui, 144 / 30


# ---------------------------------------------------------------- e2 (88.00 - 92.50s, 135f): HUJAN DERAS & LUPAKAN API
def e2():
    debu = hutan_amazon("mendung")
    tetes = buat_hujan(98, ((-4.5, 4.5), (-2.2, 7.2), (0.1, 6.2)), miring=11.0, benih=41)
    papan = bidang_cetak("sp-noapi", "tanda_no_api.png", 1.18, 1.18, p=(-1.05, 1.15, 2.15), nyala=1.15, transparan=True)
    papan.visible_shadow = False
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=26, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        anim_hujan(tetes, t, kec=9.8)
        up = halus(2.85, 3.35, t)
        papan.hide_render = up < 0.04
        papan.scale = (up, up, up)
        hero.atur(
            lok=(0.55, 0.45, 0.0), arah=-8, ekspresi="panik",
            bahu_r=126, siku_r=52, bahu_l=-126, siku_l=-52,
            kepala=10 * math.sin(t * 4.5), napas=0.018 * math.sin(t * 3.8),
        )
        u = halus(0.0, 4.50, t)
        kam.lihat(V((-0.65, -5.85, 1.58)).lerp(V((0.35, -6.45, 1.68)), u), V((-0.05, 0.85, 1.58)), fokus=(0.45, 0.55, 1.48))

    return perbarui, 135 / 30


# ---------------------------------------------------------------- e3 (92.50 - 99.00s, 195f): BANGUN GUBUK DAUN PALEM & ALAS RANTING
def e3():
    debu = hutan_amazon("mendung")
    tetes = buat_hujan(92, ((-4.5, 4.5), (-2.2, 7.2), (0.1, 6.2)), miring=11.0, benih=43)
    _, alas_l, daun_l, _ = buat_gubuk_daun((0.25, 1.45, 0.0), skala=1.08, rot_z=-8)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=27, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        anim_hujan(tetes, t, kec=9.6)
        for i, (lf, tul) in enumerate(daun_l):
            s = muncul(t, 0.35 + i * 0.20, 0.36)
            lf.scale = (1.18 * s, 1.65 * s, 0.08 * s)
            tul.scale = (s, s, s)
        for i, br in enumerate(alas_l):
            s = muncul(t, 3.30 + i * 0.22, 0.32)
            br.hide_render = s < 0.05
        hero.atur(
            lok=(-1.35, 0.65, 0.0), arah=14, ekspresi="senyum" if t > 4.2 else "mikir",
            bahu_r=ayun_bahu(t, 0.2, 6.2, 32, 118, 0.35, 0.35, 18.0, 3.4), siku_r=36,
            bahu_l=ayun_bahu(t, 0.2, 6.2, -32, -108, 0.35, 0.35, 16.0, 3.1), siku_l=-32,
            napas=0.020 * abs(math.sin(t * 3.5)),
        )
        u = halus(0.0, 6.50, t)
        kam.lihat(V((-2.15, -5.25, 1.68)).lerp(V((1.35, -5.65, 1.72)), u), V((-0.15, 1.25, 1.28)), fokus=(0.15, 1.35, 1.15))

    return perbarui, 195 / 30


# ---------------------------------------------------------------- e4a (99.00 - 102.30s, 99f): TEDUH DI BAWAH GUBUK
def e4a():
    debu = hutan_amazon("mendung")
    tetes = buat_hujan(96, ((-4.5, 4.5), (-2.5, 7.2), (0.1, 6.2)), miring=11.0, benih=44)
    buat_gubuk_daun((0.0, 1.25, 0.0), skala=1.12, rot_z=0)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=29, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        anim_hujan(tetes, t, kec=9.8)
        hero.atur(lok=(0.0, 0.92, 0.20), arah=0, ekspresi="senyum", kedip=kedip_otomatis(t, 0.5),
                  bahu_r=28, siku_r=64, bahu_l=-28, siku_l=-64, napas=0.012 * math.sin(t * 2.2))
        u = halus(0.0, 3.30, t)
        kam.lihat(V((0.65, -3.95, 1.32)).lerp(V((-0.35, -4.45, 1.38)), u), V((0.0, 1.05, 1.28)), fokus=(0.0, 0.92, 1.25))

    return perbarui, 99 / 30


# ---------------------------------------------------------------- e4b (102.30 - 105.30s, 90f): BAWAH AIR PIRANHA
def e4b():
    dasar._BAHAN.clear()
    langit(atas="#0A3A4A", bawah="#082430", awan=None, kuat=0.65)
    kabut_air(warna="#12687D", rapat=0.085, akhir=24, kotak_=((-12, -4, -6), (12, 18, 6)))
    p1, e1_p = buat_piranha((-0.95, 1.95, 0.15), skala=0.92, rot_z=-86)
    p2, e2_p = buat_piranha((1.15, 3.15, -0.35), skala=0.82, rot_z=92)
    p3, e3_p = buat_piranha((-0.15, 4.15, 0.65), skala=0.72, rot_z=-82)
    papan = bidang_cetak("sp-piranha", "tanda_mitos_piranha.png", 1.56, 0.46, p=(0.0, 2.65, 1.25), nyala=1.18, murni=True)
    papan.visible_shadow = False
    matahari(8.5, "#9CEEFF", (22, 0, 25), 4.0)
    lampu((0.0, -2.4, 0.8), (0.0, 2.0, -0.1), 280, 4.0, "#FFE4B8")
    pasang_atmosfer(kuat_bloom=0.28, batas=1.05, ukuran=0.45, lift=(0.90, 0.98, 1.05, 1.0), gamma=(0.98, 1.02, 1.02, 1.0), gain=(0.92, 1.04, 1.12, 1.0))
    kam = Kamera(lensa=29, bukaan=2.6)

    def perbarui(t):
        u = halus(0.0, 3.00, t)
        p1.location[0] = -1.65 + 2.85 * u
        p2.location[0] = 1.75 - 2.95 * u
        p3.location[0] = -1.25 + 2.45 * u
        e1_p.rotation_euler[2] = math.radians(24 * math.sin(t * 14.0))
        e2_p.rotation_euler[2] = math.radians(26 * math.sin(t * 15.0 + 1.2))
        e3_p.rotation_euler[2] = math.radians(22 * math.sin(t * 13.0 + 2.4))
        up = halus(0.25, 0.72, t)
        papan.scale = (up, up, up)
        kam.lihat(V((0.0, -4.15, 0.25)), V((0.0, 2.35, 0.35)), fokus=(0.0, 2.15, 0.2))

    return perbarui, 90 / 30


# ---------------------------------------------------------------- f1 (105.30 - 109.20s, 117f): MALAM TIBA
def f1():
    debu = hutan_amazon("malam")
    buat_gubuk_daun((0.0, 1.35, 0.0), skala=1.08, rot_z=0)
    kapsul_waktu((-2.15, 2.55, 0.0), layar_mode="merah")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=26, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(lok=(0.0, 1.25, 0.22), arah=0, ekspresi="panik",
                  bahu_r=28, siku_r=64, bahu_l=-28, siku_l=-64, kepala=9 * math.sin(t * 2.5))
        u = halus(0.0, 3.90, t)
        kam.lihat(V((1.85, -6.55, 3.85)).lerp(V((0.45, -4.85, 1.85)), u), V((-0.25, 1.45, 1.25)), fokus=(0.0, 1.25, 1.25))

    return perbarui, 117 / 30


# ---------------------------------------------------------------- f2 (109.20 - 115.80s, 198f): MAKRO NYAMUK AMAZON 4MM!
def f2():
    debu = hutan_amazon("malam")
    ny, sayap = buat_nyamuk_amazon((0.0, 0.55, 1.65), skala=1.05, rot_z=24)
    papan = bidang_cetak("sp-ny", "tanda_nyamuk_4mm.png", 1.15, 0.35, p=(0.0, 1.32, 2.48), nyala=1.22, murni=True)
    papan.visible_shadow = False
    lampu((0.9, -1.2, 2.4), (0.0, 0.55, 1.65), 180, 1.6, "#C8E4FF")
    lampu((-0.9, -0.8, 1.4), (0.0, 0.55, 1.65), 120, 1.4, "#FFE6B0")
    kam = Kamera(lensa=44, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        ny.location[2] = 1.66 + 0.08 * math.sin(t * 5.2)
        ny.location[0] = 0.05 * math.sin(t * 2.8)
        ny.rotation_euler[1] = math.radians(6 * math.sin(t * 3.1))
        for sw, side in sayap:
            sw.rotation_euler[1] = math.radians(side * 38 * math.sin(t * 52.0))
        up = halus(1.65, 2.15, t)
        papan.hide_render = up < 0.04
        papan.scale = (up, up, up)
        u = halus(0.0, 6.60, t)
        kam.lihat(V((-1.35, -2.05, 1.88)).lerp(V((1.15, -2.15, 1.98)), u), V((0.0, 0.55, 1.76)), fokus=(0.0, 0.55, 1.68))

    return perbarui, 198 / 30


# ---------------------------------------------------------------- f3 (115.80 - 122.20s, 192f): SELIMUT DAUN BERLAPIS TEBAL
def f3():
    debu = hutan_amazon("malam")
    _, _, _, sel_objs = buat_gubuk_daun((0.0, 1.25, 0.0), skala=1.10, rot_z=0, selimut=True)
    lampu((0.5, -0.4, 1.8), (0.0, 1.1, 1.1), 160, 2.2, "#FFDCA8")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.28)
    kam = Kamera(lensa=29, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        for i, sf in enumerate(sel_objs):
            s = muncul(t, 0.8 + i * 0.48, 0.40)
            sf.scale = (1.6 * s, 1.15 * s, 0.32 * s)
        hero.atur(lok=(0.0, 0.92, 0.20), arah=0, ekspresi="senyum" if t > 3.6 else "mikir",
                  kedip=kedip_otomatis(t, 0.7), bahu_r=36, siku_r=52, bahu_l=-36, siku_l=-52, napas=0.012 * math.sin(t * 2.0))
        u = halus(0.0, 6.40, t)
        kam.lihat(V((-0.85, -3.95, 1.32)).lerp(V((0.45, -3.65, 1.28)), u), V((0.0, 1.05, 1.18)), fokus=(0.0, 0.95, 1.15))

    return perbarui, 192 / 30


# ---------------------------------------------------------------- f4 (122.20 - 126.00s, 114f): OLES LUMPUR TEBAL
def f4():
    debu = hutan_amazon("malam")
    buat_gubuk_daun((0.0, 1.25, 0.0), skala=1.10, rot_z=0, selimut=True)
    lampu((0.4, -0.5, 1.9), (0.0, 1.0, 1.25), 185, 2.2, "#FFDCA8")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.30, kotor=True)
    kam = Kamera(lensa=32, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(
            lok=(0.0, 0.92, 0.20), arah=0, ekspresi="senyum" if t > 2.2 else "kedip",
            bahu_r=ayun_bahu(t, 0.2, 2.5, 42, 118, 0.35, 0.35, 14.0, 3.6), siku_r=48,
            bahu_l=-34, siku_l=-52, napas=0.012 * math.sin(t * 1.9),
        )
        u = halus(0.0, 3.80, t)
        kam.lihat(V((0.45, -3.45, 1.44)).lerp(V((0.05, -3.05, 1.48)), u), V((0.0, 0.95, 1.38)), fokus=(0.0, 0.92, 1.38))

    return perbarui, 114 / 30


ADEGAN_P2 = {
    "d1a": d1a, "d1b": d1b, "d2": d2, "d3": d3, "d4a": d4a, "d4b": d4b, "d5": d5,
    "e1": e1, "e2": e2, "e3": e3, "e4a": e4a, "e4b": e4b,
    "f1": f1, "f2": f2, "f3": f3, "f4": f4,
}

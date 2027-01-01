"""Babak 3 (g1..i3, 9 adegan, 1.470 frame = 49.00 dtk) — v3 Master Quality.
- g2a: kocok sepatu merah sampai laba-laba 3D BENAR-BENAR JATUH keluar ke tanah!
- g2b: makro laba-laba bangkit dari rendah ke pose defensif kaki V belang hitam-krem!
- h2: kapibara 100% TERSEMBUNYI di balik 3 lapis semak rapat -> daun lepas beterbangan -> keluar melangkah 4-kaki!
- i1..i3: panggung akhir sepi bebas Z-fighting!
"""
import math, random
import dasar
from dasar import *
from rig_2d import (
    Tokoh2D, ayun_jalan, ayun_bahu, kedip_otomatis, bidang_cetak,
    buat_labalaba_brasil, buat_kapibara, buat_gubuk_daun,
    buat_mesh_heliconia_detail, buat_mesh_semak_rimba, buat_mesh_pakis_detail,
    taruh_inst, buat_daun_rontok, anim_daun_rontok,
)
from adegan_bersama import anim_debu, kapsul_waktu, panggung_terbuka, hutan_amazon


# ---------------------------------------------------------------- g1 (126.00 - 130.10s, 123f)
def g1():
    debu = hutan_amazon("fajar")
    buat_gubuk_daun((-0.65, 1.45, 0.0), skala=1.08, rot_z=8, selimut=True)
    spt = bidang_cetak("spt-tanah", "prop_sepatu_merah.png", 0.56, 0.40, p=(0.95, 0.45, 0.22), nyala=0.22, transparan=True)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22, kotor=True)
    kam = Kamera(lensa=27, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        spt.rotation_euler[1] = math.radians(-8)
        hero.atur(lok=(-0.25, 0.65, 0.0), arah=14, ekspresi="kaget" if t > 2.2 else "senyum",
                  kedip=kedip_otomatis(t, 0.6), bahu_r=24, siku_r=22, bahu_l=-68, siku_l=-32, kepala=-8)
        u = halus(0.0, 4.10, t)
        kam.lihat(V((-1.35, -5.25, 1.48)).lerp(V((0.65, -4.45, 1.24)), u), V((0.15, 0.75, 0.96)), fokus=(0.45, 0.55, 0.75))

    return perbarui, 123 / 30


# ---------------------------------------------------------------- g2a (130.10 - 134.80s, 141f): KOCOK SEPATU -> LABA-LABA JATUH!
def g2a():
    debu = hutan_amazon("fajar")
    sp, thor, pivs = buat_labalaba_brasil((-0.25, 0.42, 1.15), skala=0.52, rot_z=12)
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("sepatu_merah", 1.22), nyala=0.22, kotor=True)
    kam = Kamera(lensa=29, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        lompat = halus(2.95, 3.65, t)
        hero.atur(
            lok=(0.05 + 0.35 * lompat, 0.45, 0.14 * math.sin(math.pi * min(1.0, max(0.0, (t - 2.95) / 0.55))) if t > 2.95 else 0.0),
            arah=-6, ekspresi="kaget" if t > 2.4 else "mikir",
            bahu_r=ayun_bahu(t, 0.2, 2.9, 52, 118, 0.25, 0.25, 22.0, 4.8), siku_r=42,
            bahu_l=-24 - 92 * lompat, siku_l=-24, rot_prop_r=155.0 + 26 * math.sin(t * 16.0),
        )
        hero.prop_r.hide_render = False
        # Laba-laba jatuh keluar dari mulut sepatu pada t=2.70s!
        muncul_sp = t >= 2.65
        sp.hide_render = not muncul_sp
        for c in sp.children_recursive:
            c.hide_render = not muncul_sp
        if muncul_sp:
            dt = min(1.0, (t - 2.65) / 0.58)
            z_sp = max(0.04, 1.18 - 1.25 * dt * dt)
            sp.location = (-0.28 - 0.18 * dt, 0.38, z_sp)
            thor.rotation_euler[0] = math.radians(-16 - 26 * halus(3.25, 4.4, t))
            for piv, side, li in pivs:
                piv.rotation_euler[0] = math.radians(14 * math.sin(t * 12.0 + li))
        u = halus(0.0, 4.70, t)
        kam.lihat(V((1.15, -4.35, 1.48)).lerp(V((-0.45, -3.95, 1.28)), u), V((0.0, 0.45, 1.28)).lerp(V((-0.18, 0.42, 0.78)), halus(2.5, 4.5, t)), fokus=(-0.08, 0.42, 1.05))

    return perbarui, 141 / 30


# ---------------------------------------------------------------- g2b (134.80 - 139.70s, 147f): LABA-LABA BANGKIT KE POSE DEFENSIF V-LEG!
def g2b():
    debu = hutan_amazon("fajar")
    sp, thor, pivs = buat_labalaba_brasil((0.05, 0.55, 0.00), skala=1.18, rot_z=12)
    spt = bidang_cetak("spt-bg", "prop_sepatu_merah.png", 1.15, 0.81, p=(-0.58, 1.45, 0.42), nyala=0.18, transparan=True)
    spt.rotation_euler[1] = math.radians(-16)
    lampu((0.65, -0.85, 1.45), (0.05, 0.55, 0.25), 115, 1.8, "#FFE8C8")
    kam = Kamera(lensa=46, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        bangkit = halus(0.55, 2.25, t)
        sp.location[1] = 0.72 - 0.17 * bangkit
        sp.rotation_euler[2] = math.radians(12 + 8 * math.sin(t * 2.2))
        # Bangkit dari pose rendah (-8°) ke pose defensif mendongak penuh (-46°)!
        thor.rotation_euler[0] = math.radians(-8.0 - 38.0 * bangkit)
        for piv, side, li in pivs:
            piv.rotation_euler[0] = math.radians(-18.0 * (1.0 - bangkit) + 12 * math.sin(t * 6.5 + li * 1.4 + (0 if side > 0 else 1.1)))
        u = halus(0.0, 4.90, t)
        kam.lihat(V((-0.42, -1.95, 0.72)).lerp(V((0.42, -1.68, 0.62)), u), V((0.02, 0.58, 0.36)), fokus=(0.05, 0.55, 0.32))

    return perbarui, 147 / 30


# ---------------------------------------------------------------- h1 (139.70 - 145.40s, 171f)
def h1():
    debu = hutan_amazon("pagi")
    _, pintu, _, _, _, _ = kapsul_waktu((0.0, 1.85, 0.0), layar_mode="hijau")
    lamp_h = lampu((0.0, 0.55, 2.55), (0.0, 1.75, 1.5), 240.0, 2.2, "#4ADE80")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22, kotor=True)
    kam = Kamera(lensa=27, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        lamp_h.data.energy = 220.0 * (0.78 + 0.22 * math.sin(t * 6.0))
        buka = halus(1.1, 2.2, t)
        pintu.location[0] = -1.08 * buka
        if t < 3.4:
            hero.atur(lok=(0.95, 0.35, 0.0), arah=-8, ekspresi="senang",
                      bahu_r=ayun_bahu(t, 0.4, 3.2, 22, 152, 0.35, 0.3, 12.0, 3.2), siku_r=18,
                      bahu_l=ayun_bahu(t, 0.4, 3.2, -22, -148, 0.35, 0.3, 12.0, 3.2), siku_l=-18,
                      napas=0.045 * abs(math.sin(t * 4.5)))
        else:
            uw = halus(3.4, 5.4, t)
            gw = ayun_jalan(t - 3.4, freq=3.2, amp=24.0)
            hero.atur(lok=(0.95 - 0.95 * uw, 0.35 + 1.38 * uw, 0.362 * halus(4.6, 5.3, t)), arah=0, hadapan="belakang", **gw)
        u = halus(0.0, 5.70, t)
        kam.lihat(V((-0.65, -5.85, 1.72)).lerp(V((0.45, -5.25, 1.66)), u), V((0.0, 1.55, 1.75)), fokus=(0.25, 1.05, 1.55))

    return perbarui, 171 / 30


# ---------------------------------------------------------------- h2 (145.40 - 150.30s, 147f): KAPIBARA 100% TERSEMBUNYI -> DAUN RONTOK -> MELANGKAH 4 KAKI!
def h2():
    debu = hutan_amazon("pagi")
    me_hel = buat_mesh_heliconia_detail()
    me_sm = buat_mesh_semak_rimba()
    me_pk = buat_mesh_pakis_detail()
    # 6 lapis semak tebal menutupi 100% ruang belakang pada awal adegan!
    sm_l = taruh_inst("sm_goyang_l", me_hel, (-0.42, 0.62, 0.0), 10, (1.18, 1.18, 1.08))
    sm_r = taruh_inst("sm_goyang_r", me_hel, (0.42, 0.62, 0.0), -14, (1.18, 1.18, 1.08))
    sm_cl = taruh_inst("sm_depan_l", me_sm, (-0.28, 0.42, 0.0), 22, (0.85, 0.85, 0.88))
    sm_cr = taruh_inst("sm_depan_r", me_sm, (0.28, 0.42, 0.0), -25, (0.85, 0.85, 0.88))
    taruh_inst("sm_pk_l", me_pk, (-0.82, 0.82, 0.0), 32, (1.05, 1.05, 1.0))
    taruh_inst("sm_pk_r", me_pk, (0.82, 0.82, 0.0), -32, (1.05, 1.05, 1.0))
    daun_r = buat_daun_rontok(14, (0.0, 0.58, 1.05), benih=91)
    kapi, kep, kaki_pivs, telinga_pivs = buat_kapibara((0.0, 1.85, 0.0), skala=1.06, rot_z=0)
    kam = Kamera(lensa=32, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        anim_daun_rontok(daun_r, t, mulai=0.35)
        goy = math.sin(t * 16.0) * (1.0 - halus(2.6, 3.8, t))
        buka_s = halus(2.15, 3.45, t)
        sm_l.location[0] = -0.42 - 0.52 * buka_s
        sm_r.location[0] = 0.42 + 0.52 * buka_s
        sm_cl.location[0] = -0.28 - 0.58 * buka_s
        sm_cr.location[0] = 0.28 + 0.58 * buka_s
        sm_l.rotation_euler[1] = math.radians(-16 * goy)
        sm_r.rotation_euler[1] = math.radians(16 * goy)
        sm_cl.rotation_euler[1] = math.radians(-12 * goy)
        sm_cr.rotation_euler[1] = math.radians(12 * goy)

        um = halus(2.35, 4.55, t)
        kapi.location[1] = 1.85 - 1.72 * um
        berjalan = 2.35 <= t <= 4.55
        kapi.location[2] = 0.028 * abs(math.sin(t * 8.5)) if berjalan else 0.0
        for pf, ph in kaki_pivs:
            pf.rotation_euler[0] = math.radians(24 * math.sin(t * 8.5 + ph)) if berjalan else 0.0
        for tp, side in telinga_pivs:
            tp.rotation_euler[1] = math.radians(side * 12 * math.sin(t * 7.2))
        kep.rotation_euler[2] = math.radians(8 * math.sin(t * 2.0))
        u = halus(0.0, 4.90, t)
        kam.lihat(V((-0.65, -3.55, 1.05)).lerp(V((0.42, -2.95, 0.88)), u), V((0.0, 0.55, 0.62)), fokus=(0.0, 0.45, 0.55))

    return perbarui, 147 / 30


# ---------------------------------------------------------------- h3 (150.30 - 156.80s, 195f)
def h3():
    debu = hutan_amazon("pagi")
    pod, pintu, l_siap, l_merah, l_hijau, _ = kapsul_waktu((-0.58, 1.85, 0.0), layar_mode="hijau")
    kapi, kep, kaki_pivs, telinga_pivs = buat_kapibara((1.02, 0.68, 0.0), skala=1.05, rot_z=-26)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22, kotor=True)
    MF = bahan_nyala("flash-kembali", "#9EF8FF", 16.0)
    flash = bola((-0.58, 1.75, 1.55), 0.1, MF, seg=18)
    flash.visible_shadow = False
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        kep.rotation_euler[2] = math.radians(6 * math.sin(t * 1.8))
        for tp, side in telinga_pivs:
            tp.rotation_euler[1] = math.radians(side * 10 * math.sin(t * 5.2))
        pintu.location[0] = -1.08 * (1.0 - halus(3.8, 4.5, t))
        hilang = t >= 5.55
        pod.hide_render = hilang
        for c in pod.children_recursive:
            c.hide_render = hilang
        l_siap.hide_render = True
        l_merah.hide_render = True
        if 4.95 <= t <= 6.05:
            uf = math.sin(math.pi * (t - 4.95) / 1.10)
            flash.hide_render = False
            sc = 0.2 + 2.8 * uf
            flash.scale = (sc, sc, sc)
        else:
            flash.hide_render = True
        hero.atur(
            lok=(-0.58, 1.70, 0.362), arah=0, ekspresi="senang",
            kedip=kedip_otomatis(t, 0.4),
            bahu_r=ayun_bahu(t, 4.2, 5.2, 22, 108, 0.25, 0.25, 4.0, 2.0), siku_r=30,
            bahu_l=-22, siku_l=-22,
        )
        if hilang:
            hero.akar.hide_render = True
            for c in hero.akar.children_recursive:
                c.hide_render = True
        u = halus(0.0, 6.50, t)
        kam.lihat(V((0.85, -5.15, 1.52)).lerp(V((0.25, -5.95, 1.68)), u), V((0.15, 1.25, 1.32)), fokus=(0.15, 1.15, 1.22))

    return perbarui, 195 / 30


# ---------------------------------------------------------------- i1 (156.80 - 163.60s, 204f): PANGGUNG SEPI BEBAS Z-FIGHTING!
def i1():
    _, debu = panggung_terbuka("cheer", sepi=True)
    pod, pintu, l_siap, l_merah, l_hijau, _ = kapsul_waktu((0.0, 1.75, 0.0), layar_mode="hijau")
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.16)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20, kotor=True)
    MF = bahan_nyala("flash-tiba", "#9EF8FF", 16.0)
    flash = bola((0.0, 1.65, 1.55), 0.1, MF, seg=18)
    flash.visible_shadow = False
    kam = Kamera(lensa=27, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        muncul_p = t >= 0.35
        pod.hide_render = not muncul_p
        for c in pod.children_recursive:
            c.hide_render = not muncul_p
        l_siap.hide_render = True
        l_merah.hide_render = True
        if t <= 0.95:
            uf = math.sin(math.pi * t / 0.95)
            flash.hide_render = False
            sc = 0.2 + 2.8 * uf
            flash.scale = (sc, sc, sc)
        else:
            flash.hide_render = True
        pintu.location[0] = -1.08 * halus(1.6, 2.6, t)
        if t < 3.6:
            uw = halus(2.2, 3.6, t)
            gw = ayun_jalan(t - 2.2, freq=2.2, amp=18.0) if t > 2.2 else {}
            hero.atur(lok=(0.0 + 0.85 * uw, 1.65 - 1.32 * uw, 0.362 * (1.0 - halus(2.2, 2.9, t))), arah=0, ekspresi="senyum", **gw)
        else:
            hero.atur(lok=(0.85, 0.33, 0.0), arah=-8, ekspresi="mikir",
                      bahu_r=28, siku_r=30, bahu_l=-38, siku_l=-34, kepala=-6)
        prof.atur(lok=(-1.12, 0.42, 0.0), arah=10, ekspresi="kaget" if t > 2.8 else "senang",
                  bahu_r=24 if t < 2.8 else 128, siku_r=28, bahu_l=-24 if t < 2.8 else -128, siku_l=-28)
        u = halus(0.0, 6.80, t)
        kam.lihat(V((0.0, -7.85, 2.02)).lerp(V((-0.35, -6.55, 1.78)), u), V((0.0, 1.48, 1.74)), fokus=(0.0, 0.55, 1.50))

    return perbarui, 204 / 30


# ---------------------------------------------------------------- i2 (163.60 - 169.20s, 168f)
def i2():
    _, debu = panggung_terbuka("cheer", sepi=True)
    kapsul_waktu((0.0, 1.75, 0.0), layar_mode="hijau")
    papan = bidang_cetak("sp-tele", "tanda_teleportasi.png", 1.72, 0.49, p=(0.0, 0.72, 2.38), nyala=1.18, murni=True)
    papan.visible_shadow = False
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.16)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20, kotor=True)
    kam = Kamera(lensa=30, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        up = halus(2.85, 3.35, t)
        papan.hide_render = up < 0.04
        papan.scale = (up, up, up)
        hero.atur(lok=(0.88, 0.35, 0.0), arah=-10, ekspresi="panik" if t < 3.4 else "senyum",
                  bahu_r=ayun_bahu(t, 0.3, 4.8, 34, 118, 0.35, 0.35, 10.0, 2.4), siku_r=28,
                  bahu_l=-92, siku_l=-32, kepala=6 * math.sin(t * 2.5))
        prof.atur(lok=(-1.05, 0.42, 0.0), arah=10, ekspresi="kaget" if t < 3.4 else "licik",
                  bahu_r=38, siku_r=28, bahu_l=-124, siku_l=-44, kepala=-6)
        u = halus(0.0, 5.60, t)
        kam.lihat(V((0.55, -5.85, 1.72)).lerp(V((-0.25, -5.25, 1.78)), u), V((0.0, 0.95, 1.72)), fokus=(0.0, 0.55, 1.55))

    return perbarui, 168 / 30


# ---------------------------------------------------------------- i3 (169.20 - 175.00s, 174f)
def i3():
    _, debu = panggung_terbuka("cheer", sepi=True)
    kapsul_waktu((0.0, 1.75, 0.0), layar_mode="hijau")
    prof = Tokoh2D("prof", "profesor", prop_r=("remote", 1.0), nyala=0.16)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.20, kotor=True)
    kam = Kamera(lensa=26, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(
            lok=(1.02, 0.32, 0.0), arah=-6, ekspresi="senang", kedip=kedip_otomatis(t, 0.5),
            bahu_r=ayun_bahu(t, 0.2, 5.5, 118, 148, 0.35, 0.35, 16.0, 2.8), siku_r=18,
            bahu_l=-20, siku_l=-20, napas=0.018 * abs(math.sin(t * 2.6)),
        )
        prof.atur(
            lok=(-1.02, 0.38, 0.0), arah=6, ekspresi="senang", kedip=kedip_otomatis(t, 1.2),
            bahu_r=26, siku_r=26,
            bahu_l=ayun_bahu(t, 0.2, 5.5, -118, -148, 0.35, 0.35, 16.0, 2.5), siku_l=-18,
            napas=0.018 * abs(math.sin(t * 2.4)),
        )
        u = halus(0.0, 5.80, t)
        kam.lihat(V((0.0, -6.55, 1.78)).lerp(V((0.0, -9.25, 2.38)), u), V((0.0, 1.48, 1.72)), fokus=(0.0, 0.55, 1.50))

    return perbarui, 174 / 30


ADEGAN_P3 = {
    "g1": g1, "g2a": g2a, "g2b": g2b,
    "h1": h1, "h2": h2, "h3": h3,
    "i1": i1, "i2": i2, "i3": i3,
}

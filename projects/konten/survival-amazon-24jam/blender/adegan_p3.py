"""Babak 3 (g1..i3, 9 adegan, 1.470 frame = 49.00 dtk) — Fajar, Laba-laba Brasil, Layar Hijau, Kapibara & Ending Panggung Sepi."""
import math, random
import dasar
from dasar import *
from rig_2d import (
    Tokoh2D, ayun_jalan, ayun_bahu, kedip_otomatis, bidang_cetak,
    buat_labalaba_brasil, buat_kapibara, buat_gubuk_daun, buat_mesh_heliconia_detail, taruh_inst,
)
from adegan_bersama import anim_debu, kapsul_waktu, panggung_terbuka, hutan_amazon


# ---------------------------------------------------------------- g1 (126.00 - 130.10s, 123f): FAJAR & SEPATU DILEPAS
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


# ---------------------------------------------------------------- g2a (130.10 - 134.80s, 141f): KOCOK SEPATU DULU
def g2a():
    debu = hutan_amazon("fajar")
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("sepatu_merah", 1.22), nyala=0.22, kotor=True)
    kam = Kamera(lensa=30, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(
            lok=(0.05, 0.45, 0.0), arah=-6, ekspresi="kaget" if t > 2.4 else "mikir",
            bahu_r=ayun_bahu(t, 0.2, 4.4, 52, 118, 0.25, 0.25, 22.0, 4.6), siku_r=42,
            bahu_l=-24, siku_l=-24, rot_prop_r=155.0 + 24 * math.sin(t * 16.0),
        )
        hero.prop_r.hide_render = False
        u = halus(0.0, 4.70, t)
        kam.lihat(V((1.15, -4.15, 1.48)).lerp(V((-0.45, -3.75, 1.56)), u), V((0.0, 0.45, 1.38)), fokus=(0.05, 0.45, 1.38))

    return perbarui, 141 / 30


# ---------------------------------------------------------------- g2b (134.80 - 139.70s, 147f): MAKRO LABA-LABA PENGEMBARA BRASIL!
def g2b():
    debu = hutan_amazon("fajar")
    sp, pivs = buat_labalaba_brasil((0.05, 0.55, 0.02), skala=1.18, rot_z=12)
    spt = bidang_cetak("spt-bg", "prop_sepatu_merah.png", 1.15, 0.81, p=(-0.58, 1.45, 0.42), nyala=0.18, transparan=True)
    spt.rotation_euler[1] = math.radians(-16)
    lampu((0.65, -0.85, 1.45), (0.05, 0.55, 0.25), 115, 1.8, "#FFE8C8")
    kam = Kamera(lensa=46, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        sp.rotation_euler[2] = math.radians(12 + 8 * math.sin(t * 2.2))
        for piv, side, li in pivs:
            piv.rotation_euler[0] = math.radians(12 * math.sin(t * 6.5 + li * 1.4 + (0 if side > 0 else 1.1)))
        u = halus(0.0, 4.90, t)
        kam.lihat(V((-0.42, -1.95, 0.72)).lerp(V((0.42, -1.68, 0.62)), u), V((0.02, 0.58, 0.36)), fokus=(0.05, 0.55, 0.32))

    return perbarui, 147 / 30


# ---------------------------------------------------------------- h1 (139.70 - 145.40s, 171f): LAYAR HIJAU & MASUK KAPSUL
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
            hero.atur(lok=(0.95 - 0.95 * uw, 0.35 + 1.38 * uw, 0.35 * halus(4.6, 5.3, t)), arah=0, hadapan="belakang", **gw)
        u = halus(0.0, 5.70, t)
        kam.lihat(V((-0.65, -5.85, 1.72)).lerp(V((0.45, -5.25, 1.66)), u), V((0.0, 1.55, 1.75)), fokus=(0.25, 1.05, 1.55))

    return perbarui, 171 / 30


# ---------------------------------------------------------------- h2 (145.40 - 150.30s, 147f): DEDAUNAN BERGOYANG -> KAPIBARA MUNCUL!
def h2():
    debu = hutan_amazon("pagi")
    me_hel = buat_mesh_heliconia_detail()
    semak_l = taruh_inst("sm_goyang_l", me_hel, (-0.52, 0.72, 0.0), 12, (1.12, 1.12, 1.05))
    semak_r = taruh_inst("sm_goyang_r", me_hel, (0.52, 0.72, 0.0), -18, (1.12, 1.12, 1.05))
    kapi, kep = buat_kapibara((0.0, 1.55, 0.0), skala=1.08, rot_z=0)
    kam = Kamera(lensa=34, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        goy = math.sin(t * 14.0) * (1.0 - halus(3.4, 4.6, t))
        semak_l.rotation_euler[1] = math.radians(-14 * goy)
        semak_r.rotation_euler[1] = math.radians(14 * goy)
        um = halus(2.2, 4.3, t)
        kapi.location[1] = 1.55 - 1.38 * um
        kapi.location[2] = 0.025 * abs(math.sin(t * 7.5)) * (1.0 - halus(4.3, 4.8, t))
        kep.rotation_euler[2] = math.radians(8 * math.sin(t * 2.0))
        u = halus(0.0, 4.90, t)
        kam.lihat(V((-0.65, -3.55, 1.05)).lerp(V((0.42, -2.95, 0.88)), u), V((0.0, 0.55, 0.62)), fokus=(0.0, 0.45, 0.55))

    return perbarui, 147 / 30


# ---------------------------------------------------------------- h3 (150.30 - 156.80s, 195f): FYUH, LEGA & PULANG!
def h3():
    debu = hutan_amazon("pagi")
    pod, pintu, l_siap, l_merah, l_hijau, _ = kapsul_waktu((-0.58, 1.85, 0.0), layar_mode="hijau")
    kapi, kep = buat_kapibara((1.02, 0.68, 0.0), skala=1.05, rot_z=-26)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22, kotor=True)
    MF = bahan_nyala("flash-kembali", "#9EF8FF", 16.0)
    flash = bola((-0.58, 1.75, 1.55), 0.1, MF, seg=18)
    flash.visible_shadow = False
    kam = Kamera(lensa=28, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        kep.rotation_euler[2] = math.radians(6 * math.sin(t * 1.8))
        pintu.location[0] = -1.08 * (1.0 - halus(3.8, 4.5, t))
        hilang = t >= 5.55
        pod.hide_render = hilang
        for c in pod.children_recursive:
            c.hide_render = hilang
        l_siap.hide_render = True
        l_merah.hide_render = True
        hero.akar.hide_render = hilang
        for c in hero.akar.children_recursive:
            c.hide_render = hilang
        if 4.95 <= t <= 6.05:
            uf = math.sin(math.pi * (t - 4.95) / 1.10)
            flash.hide_render = False
            sc = 0.2 + 2.8 * uf
            flash.scale = (sc, sc, sc)
        else:
            flash.hide_render = True
        hero.atur(
            lok=(-0.58, 1.70, 0.35), arah=0, ekspresi="senang",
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


# ---------------------------------------------------------------- i1 (156.80 - 163.60s, 204f): PANGGUNG SEPI, PROFESOR KAGET!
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
            hero.atur(lok=(0.0 + 0.85 * uw, 1.65 - 1.32 * uw, 0.35 * (1.0 - halus(2.2, 2.9, t))), arah=0, ekspresi="senyum", **gw)
        else:
            hero.atur(lok=(0.85, 0.33, 0.0), arah=-8, ekspresi="mikir",
                      bahu_r=28, siku_r=30, bahu_l=-38, siku_l=-34, kepala=-6)
        prof.atur(lok=(-1.12, 0.42, 0.0), arah=10, ekspresi="kaget" if t > 2.8 else "senang",
                  bahu_r=24 if t < 2.8 else 128, siku_r=28, bahu_l=-24 if t < 2.8 else -128, siku_l=-28)
        u = halus(0.0, 6.80, t)
        kam.lihat(V((0.0, -7.85, 2.02)).lerp(V((-0.35, -6.55, 1.78)), u), V((0.0, 1.48, 1.74)), fokus=(0.0, 0.55, 1.50))

    return perbarui, 204 / 30


# ---------------------------------------------------------------- i2 (163.60 - 169.20s, 168f): KAPSUL TELEPORTASI!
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


# ---------------------------------------------------------------- i3 (169.20 - 175.00s, 174f): ENDING CERAH & CTA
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

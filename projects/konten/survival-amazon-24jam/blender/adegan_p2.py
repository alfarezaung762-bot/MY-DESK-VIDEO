"""Babak 2 (d1a..f4, 16 adegan, 2.136 frame = 71.20 dtk) — v3 Master Quality.
Semua proses fisik nyata diperlihatkan bertahap:
- d2: petik & lipat daun datar 3D jadi corong + air hujan terisi + minum!
- d3: dekati pohon banir raksasa nyata -> tusuk celah akar -> semut peluru keluar!
- d4a/d4b: semut peluru berjalan tripod 6-kaki di atas dahan/akar berlumut melengkung!
- d5: punggung benar-benar bersandar pada batang pohon berlumut!
- e4b: piranha berenang MAJU (forward dot product > 0: +90° untuk +X, -90° untuk -X)!
- f2: nyamuk mendarat & menembus kain flanel -> kulit (cutaway cross-section + riak merah)!
- f3: 12 daun 3D membungkus seluruh tubuh dari kaki ke bahu!
- f4: wajah bersih -> sendok lumpur -> oles pipi kiri -> pipi kanan -> dahi bertahap!
"""
import math, random
import dasar
from dasar import *
from rig_2d import (
    Tokoh2D, ayun_jalan, ayun_bahu, kedip_otomatis, bidang_cetak, taruh_inst,
    buat_mesh_heliconia_detail,
    buat_semut_peluru, buat_piranha, buat_nyamuk_amazon, buat_gubuk_daun,
    buat_hujan, anim_hujan, buat_daun_corong_3d, update_daun_corong,
    buat_lapis_kulit_kain, buat_kepompong_daun_tidur, buat_lumpur_wajah,
)
from adegan_bersama import anim_debu, kapsul_waktu, hutan_amazon, pohon_banir


def _r_dahan(u):
    return 0.16 * (1.0 - 0.22 * u)


def _kurva_dahan(u):
    """Posisi (x, y, z) dan sudut yaw/pitch sepanjang akar/dahan melengkung di tengah clearing."""
    x = -1.25 + 2.55 * u
    y = 0.66 - 0.14 * math.sin(u * math.pi)
    z = 0.14 + 0.24 * math.sin(u * math.pi)
    dx = 2.55
    dy = -0.14 * math.pi * math.cos(u * math.pi)
    dz = 0.24 * math.pi * math.cos(u * math.pi)
    # Semut mesh menghadap -Y -> yaw = atan2(dx, -dy)
    yaw = math.degrees(math.atan2(dx, -dy))
    pitch = math.degrees(math.atan2(dz, math.hypot(dx, dy)))
    return V((x, y, z)), yaw, pitch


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


# ---------------------------------------------------------------- d1b (58.50 - 62.10s, 108f): SUNGAI BERBAKTERI (NO Z-FIGHTING!)
def d1b():
    debu = hutan_amazon("pagi")
    AIR = bahan("air-sungai-kotor", "#4E5634", 0.08, "#384022", 10.0, 0.14, Coat_Weight=0.95, ao=0.0, kasar_var=0.08)
    BUB = bahan_nyala("gelembung-bakteri", "#A8E03A", 2.8, 0.85)
    kotak((0.0, 2.2, 0.035), (9.5, 4.4, 0.07), AIR, tumpul=0)  # top = +0.07 (7 cm di atas lantai!)
    probe_pantul_planar("refl-bakteri", (0.0, 2.0, 0.085), (9.5, 4.4, 1.0), 0.35)
    gelembung = []
    rng = random.Random(311)
    for i in range(18):
        bx, by = rng.uniform(-1.8, 1.8), rng.uniform(0.6, 3.2)
        br = rng.uniform(0.04, 0.10)
        b_o = bola((bx, by, 0.08), br, BUB, seg=10)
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
            o.location[2] = 0.075 + 0.08 * ((t * 0.45 + ph) % 1.0)
        up = halus(0.35, 0.85, t)
        papan.scale = (up, up, up)
        hero.atur(lok=(-0.78, 0.10, 0.0), arah=14, ekspresi="kaget",
                  bahu_r=36, siku_r=34, bahu_l=-102, siku_l=-44, kepala=-6)
        u = halus(0.0, 3.60, t)
        kam.lihat(V((0.35, -5.25, 1.12)).lerp(V((0.05, -4.85, 1.35)), u), V((-0.15, 1.75, 1.05)).lerp(V((-0.10, 1.95, 1.15)), u), fokus=(0.0, 1.65, 0.95))

    return perbarui, 108 / 30


# ---------------------------------------------------------------- d2 (62.10 - 67.90s, 174f): PETIK HELICONIA -> GULUNG CORONG 3D -> ISI AIR -> MINUM!
def d2():
    debu = hutan_amazon("pagi")
    tetes = buat_hujan(52, ((-1.0, 1.0), (-0.4, 1.0), (1.15, 4.6)), miring=4.0, benih=22)
    taruh_inst("hel_petik", buat_mesh_heliconia_detail(), (0.98, 0.72, 0.0), -18, (1.05, 1.05, 1.05))
    daun_g, me_daun, air_in = buat_daun_corong_3d((0.78, 0.62, 0.96), skala=1.0)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=30, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        anim_hujan(tetes, t, z_min=1.05, z_max=4.6, kec=5.2)

        # Fase 1 (0.0-1.35): petik daun datar lebar dari rumpun Heliconia kanan
        # Fase 2 (1.35-3.25): bawa ke depan dada & GULUNG parametrik bmesh 0->1 jadi corong kerucut berongga!
        # Fase 3 (3.25-4.75): tadah hujan dari atas -> air cyan naik di dalam mulut bundar corong!
        # Fase 4 (4.75-5.80): angkat corong ke mulut sambil tersenyum lega!
        u_petik = halus(0.30, 1.35, t)
        u_roll = halus(1.35, 3.00, t)
        u_isi = halus(2.85, 4.05, t)
        u_minum = halus(4.75, 5.55, t)

        p_daun = V((0.76, 0.56, 0.88)).lerp(V((0.0, 0.24, 0.82)), u_petik)
        p_daun = p_daun.lerp(V((0.0, 0.24, 0.92)), u_isi * 0.4)
        p_daun = p_daun.lerp(V((0.0, 0.24, 1.16)), u_minum)
        daun_g.location = p_daun
        # rot_x POSITIF memiringkan mulut atas corong KE ARAH KAMERA (-Y) agar lubang berongga & air terlihat jelas!
        daun_g.rotation_euler = (
            math.radians(28.0 * u_roll + 12.0 * u_minum),
            math.radians(-16.0 * (1.0 - u_petik)),
            0.0,
        )
        update_daun_corong(me_daun, air_in, u_roll, u_isi)

        if t < 1.35:
            hero.atur(
                lok=(0.0, 0.56, 0.0), arah=-4, ekspresi="mikir",
                bahu_r=18, siku_r=14,
                bahu_l=ayun_bahu(t, 0.05, 1.3, -24, -104, 0.32, 0.32, 4.0, 1.5), siku_l=-22,
                kepala=-10 * u_petik,
            )
        elif t < 3.25:
            goy = 4.0 * math.sin(t * 7.0)
            hero.atur(
                lok=(0.0, 0.56, 0.0), arah=0, ekspresi="mikir",
                bahu_r=-10 - 24 * u_roll + goy, siku_r=-44 - 38 * u_roll,
                bahu_l=10 + 24 * u_roll - goy, siku_l=44 + 38 * u_roll,
                kepala=-8,
            )
        else:
            hero.atur(
                lok=(0.0, 0.56, 0.0), arah=0, ekspresi="senang" if t > 4.6 else "senyum",
                kedip=kedip_otomatis(t, 0.6),
                bahu_r=-34 - 22 * u_minum, siku_r=-82 - 18 * u_minum,
                bahu_l=34 + 22 * u_minum, siku_l=82 + 18 * u_minum,
                kepala=10 * u_minum,
            )

        if t < 1.35:
            kam.o.data.lens = 28
            kam.lihat(V((-0.55, -4.45, 1.52)).lerp(V((-0.12, -3.75, 1.58)), u_petik), V((0.24, 0.55, 1.24)), fokus=(0.20, 0.50, 1.18))
        elif t < 3.25:
            # High-angle close-up (~22° turun) agar gulungan corong 3D terlihat berongga nyata!
            kam.o.data.lens = 34
            kam.lihat(V((-0.24, -2.55, 1.78)).lerp(V((0.18, -2.28, 1.74)), u_roll), V((0.0, 0.30, 1.12)), fokus=(0.0, 0.25, 1.08))
        else:
            kam.o.data.lens = 32
            kam.lihat(V((0.18, -2.32, 1.76)).lerp(V((-0.16, -2.95, 1.66)), u_minum), V((0.0, 0.30, 1.18 + 0.14 * u_minum)), fokus=(0.0, 0.26, 1.18))

    return perbarui, 174 / 30


# ---------------------------------------------------------------- d3 (67.90 - 72.00s, 123f): POHON BANIR NYATA + TUSUK AKAR + SEMUT KELUAR!
def d3():
    debu = hutan_amazon("pagi")
    pohon_banir((-0.98, 0.92, 0.0), skala=0.86, benih=77)
    ant1, k1 = buat_semut_peluru((-0.58, 0.62, 0.05), skala=0.42, rot_z=52)
    ant2, k2 = buat_semut_peluru((-0.48, 0.72, 0.05), skala=0.38, rot_z=75)
    puft_m = bahan_nyala("debu-tusuk", "#C8B08A", 0.55, 0.65)
    pufts = [bola((-0.50, 0.62, 0.14), 0.055, puft_m, seg=8) for _ in range(5)]
    for p in pufts:
        p.visible_shadow = False
    hero = Tokoh2D("hero", "hero", alas="sepatu", prop_r=("tongkat", 1.18), nyala=0.22)
    kam = Kamera(lensa=28, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        if t < 1.35:
            uw = halus(0.0, 1.35, t)
            gw = ayun_jalan(t, freq=2.2, amp=16.0)
            hero.atur(lok=(0.88 - 0.72 * uw, 0.48, 0.0), arah=-8, hadapan="samping", balik_x=True, ekspresi="mikir", **gw)
            for p in pufts:
                p.hide_render = True
            ant1.hide_render = ant2.hide_render = True
            for c in list(ant1.children_recursive) + list(ant2.children_recursive):
                c.hide_render = True
        else:
            tusuk = halus(1.95, 4.05, t)
            goy_t = 12.0 * math.sin((t - 1.95) * 14.0) * (t > 1.95)
            hero.atur(
                lok=(0.16, 0.48, 0.0), arah=-12, hadapan="depan",
                ekspresi="kaget" if t > 2.8 else "mikir",
                bahu_r=64 + goy_t, siku_r=22,
                bahu_l=-24, siku_l=-26,
                condong=-10 * halus(1.8, 2.4, t), kepala=-12,
                rot_prop_r=-38.0,
            )
            muncul_s = t > 2.25
            ant1.hide_render = ant2.hide_render = not muncul_s
            for c in list(ant1.children_recursive) + list(ant2.children_recursive):
                c.hide_render = not muncul_s
            if muncul_s:
                us = halus(2.25, 4.05, t)
                ant1.location = (-0.58 + 0.34 * us, 0.62 - 0.22 * us, 0.05)
                ant2.location = (-0.48 + 0.42 * us, 0.72 - 0.18 * us, 0.05)
                for kp, side, yi in k1 + k2:
                    kp.rotation_euler[0] = math.radians(16 * math.sin(t * 16.0 + yi * 2.0))
            for i, p in enumerate(pufts):
                dt = (t - 2.15 - i * 0.18)
                p.hide_render = not (0.0 < dt < 0.9)
                if 0.0 < dt < 0.9:
                    p.location = (-0.50 + 0.16 * (i - 2) * dt, 0.56 - 0.10 * dt, 0.12 + 0.35 * dt)
                    sc = 0.6 + 1.2 * dt
                    p.scale = (sc, sc, sc)
        hero.prop_r.hide_render = False
        u = halus(0.0, 4.10, t)
        kam.lihat(V((0.65, -4.95, 1.48)).lerp(V((0.10, -3.95, 1.22)), u), V((-0.38, 0.78, 1.05)).lerp(V((-0.42, 0.68, 0.78)), u), fokus=(-0.25, 0.62, 0.85))

    return perbarui, 123 / 30


# ---------------------------------------------------------------- d4a (72.00 - 76.20s, 126f): SEMUT PELURU BERJALAN DI AKAR MELENGKUNG!
def _bangun_dahan_lumut():
    BARK = bahan("dahan-lumut", "#4A321F", 0.88, "#2F1E12", 14.0, 0.36, ao=0.60, lumut_atas="#3F6122")
    MOSS = bahan("lumut-dahan", "#3C6220", 0.90, "#274014", 16.0, 0.30, ao=0.55)
    pts = [tuple(_kurva_dahan(i / 18)[0]) for i in range(19)]
    tali(pts, 0.16, BARK, kecil=0.78)
    for u_m in (0.18, 0.42, 0.66, 0.85):
        pm, _, _ = _kurva_dahan(u_m)
        bola(pm + V((0, 0, 0.11)), 0.14, MOSS, (1.4, 0.85, 0.42), seg=10)


def d4a():
    debu = hutan_amazon("pagi")
    _bangun_dahan_lumut()
    skalas = (0.76, 0.70, 0.64)
    u_starts = (0.08, 0.42, 0.74)
    speeds = (0.28, 0.28, 0.20)
    ants = [buat_semut_peluru((0, 0, 0), skala=s) for s in skalas]
    lampu((0.65, -0.95, 1.35), (0.0, 0.55, 0.42), 105, 1.8, "#FFE6BA")
    kam = Kamera(lensa=44, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        for idx, (ant, kaki_l) in enumerate(ants):
            u_a = max(0.04, min(0.96, u_starts[idx] + (t / 4.20) * speeds[idx]))
            pos, yaw, pitch = _kurva_dahan(u_a)
            ant.location = pos + V((0, 0, _r_dahan(u_a) - 0.024 * skalas[idx]))
            ant.rotation_euler = (math.radians(pitch), 0.0, math.radians(yaw))
            for kp, side, yi in kaki_l:
                # Tripod 6-kaki bergantian!
                ph = 0.0 if ((side > 0 and yi % 2 == 0) or (side < 0 and yi % 2 == 1)) else math.pi
                kp.rotation_euler[0] = math.radians(18 * math.sin(t * 15.0 + ph + idx))
        u = halus(0.0, 4.20, t)
        kam.lihat(V((-0.45, -1.78, 0.96)).lerp(V((0.42, -1.58, 0.90)), u), V((0.0, 0.56, 0.48)).lerp(V((0.18, 0.56, 0.46)), u), fokus=(0.08, 0.55, 0.46))

    return perbarui, 126 / 30


# ---------------------------------------------------------------- d4b (76.20 - 80.10s, 117f): SENGATAN 24 JAM DI ATAS DAHAN
def d4b():
    debu = hutan_amazon("pagi")
    _bangun_dahan_lumut()
    ant, kaki_l = buat_semut_peluru((0.0, 0.52, 0.44), skala=1.18, rot_z=-8)
    papan = bidang_cetak("sp-semut", "tanda_semut_24jam.png", 0.90, 0.285, p=(0.0, 0.92, 1.12), nyala=1.18, murni=True)
    papan.visible_shadow = False
    lampu((0.65, -0.95, 1.55), (0.0, 0.55, 0.48), 110, 1.8, "#FFE6BA")
    kam = Kamera(lensa=44, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        up = halus(0.25, 0.72, t)
        papan.scale = (up, up, up)
        pos, _, _ = _kurva_dahan(0.50)
        ant.location = pos + V((0, -0.02, _r_dahan(0.50) - 0.024 * 1.18))
        ant.rotation_euler[0] = math.radians(16 + 7 * math.sin(t * 9.0))
        for kp, side, yi in kaki_l:
            kp.rotation_euler[0] = math.radians(20 * math.sin(t * 18.0 + yi * 2.0))
        u = halus(0.0, 3.90, t)
        kam.lihat(V((-0.18, -2.05, 0.96)).lerp(V((0.18, -2.35, 1.08)), u), V((0.0, 0.62, 0.70)), fokus=(0.0, 0.55, 0.52))

    return perbarui, 117 / 30


# ---------------------------------------------------------------- d5 (80.10 - 83.20s, 93f): BENAR-BENAR BERSANDAR DI BATANG POHON UTUH (KAKI 100% TERLIHAT)!
def d5():
    debu = hutan_amazon("pagi")
    pohon_banir((1.08, 0.96, 0.0), skala=0.82, benih=88, rot_z=36)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=28, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        u_sandar = halus(0.45, 1.25, t)
        hero.atur(
            lok=(0.14 + 0.22 * u_sandar, 0.18, 0.0), arah=-4,
            ekspresi="senyum", kedip=kedip_otomatis(t, 0.4),
            bahu_r=22, siku_r=18, bahu_l=-22, siku_l=-18,
            condong=14.0 * u_sandar,
            napas=0.014 * math.sin(t * 2.0),
        )
        u = halus(0.0, 3.10, t)
        kam.lihat(V((-0.68, -4.35, 1.48)).lerp(V((-0.26, -3.95, 1.48)), u), V((0.48, 0.68, 1.20)), fokus=(0.38, 0.18, 1.15))

    return perbarui, 93 / 30


# ---------------------------------------------------------------- e1 (83.20 - 88.00s, 144f)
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


# ---------------------------------------------------------------- e2 (88.00 - 92.50s, 135f)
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


# ---------------------------------------------------------------- e3 (92.50 - 99.00s, 195f): BANGUN GUBUK BERTAHAP (DIPUJI PEMILIK!)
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


# ---------------------------------------------------------------- e4a (99.00 - 102.30s, 99f)
def e4a():
    debu = hutan_amazon("mendung")
    tetes = buat_hujan(96, ((-4.5, 4.5), (-2.5, 7.2), (0.1, 6.2)), miring=11.0, benih=44)
    buat_gubuk_daun((0.0, 1.25, 0.0), skala=1.12, rot_z=0)
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.22)
    kam = Kamera(lensa=29, bukaan=2.2)

    def perbarui(t):
        anim_debu(debu, t)
        anim_hujan(tetes, t, kec=9.8)
        hero.atur(lok=(0.0, 0.92, 0.242), arah=0, ekspresi="senyum", kedip=kedip_otomatis(t, 0.5),
                  bahu_r=28, siku_r=64, bahu_l=-28, siku_l=-64, napas=0.012 * math.sin(t * 2.2))
        u = halus(0.0, 3.30, t)
        kam.lihat(V((0.65, -3.95, 1.32)).lerp(V((-0.35, -4.45, 1.38)), u), V((0.0, 1.05, 1.28)), fokus=(0.0, 0.92, 1.25))

    return perbarui, 99 / 30


# ---------------------------------------------------------------- e4b (102.30 - 105.30s, 90f): PIRANHA BERENANG MAJU (FORWARD DOT > 0)!
def e4b():
    dasar._BAHAN.clear()
    langit(atas="#0A3A4A", bawah="#082430", awan=None, kuat=0.65)
    kabut_air(warna="#12687D", rapat=0.085, akhir=24, kotak_=((-12, -4, -6), (12, 18, 6)))
    # Mesh menghadap -Y: rot_z=+90° menghadap +X (gerak kiri->kanan), rot_z=-90° menghadap -X (gerak kanan->kiri)!
    p1, e1_p = buat_piranha((-1.55, 1.85, 0.12), skala=0.94, rot_z=88)
    p2, e2_p = buat_piranha((1.65, 3.05, -0.35), skala=0.84, rot_z=-88)
    p3, e3_p = buat_piranha((-1.25, 4.10, 0.60), skala=0.72, rot_z=84)
    # Rumput air bergoyang & gelembung bawah air
    RW = bahan("rumput-air", "#235C36", 0.72, "#38854C", 10.0, 0.16, ao=0.4)
    weeds = [kapsul((wx, 3.6, -1.6), (wx + 0.18, 3.55, -0.1), 0.05, 0.015, RW, pipih=0.35, seg=8) for wx in (-1.4, -0.9, 0.85, 1.35)]
    BUB = bahan_nyala("bub-air", "#CFF6FF", 2.0, 0.65)
    bubs = [bola((-0.8 + i * 0.28, 2.5, -1.2), 0.045, BUB, seg=8) for i in range(7)]
    for b in bubs:
        b.visible_shadow = False

    papan = bidang_cetak("sp-piranha", "tanda_mitos_piranha.png", 1.56, 0.46, p=(0.0, 2.65, 1.25), nyala=1.18, murni=True)
    papan.visible_shadow = False
    matahari(8.5, "#9CEEFF", (22, 0, 25), 4.0)
    lampu((0.0, -2.4, 0.8), (0.0, 2.0, -0.1), 280, 4.0, "#FFE4B8")
    pasang_atmosfer(kuat_bloom=0.28, batas=1.05, ukuran=0.45, lift=(0.90, 0.98, 1.05, 1.0), gamma=(0.98, 1.02, 1.02, 1.0), gain=(0.92, 1.04, 1.12, 1.0))
    kam = Kamera(lensa=29, bukaan=2.6)

    def perbarui(t):
        u = halus(0.0, 3.00, t)
        p1.location = (-1.65 + 3.05 * u, 1.85, 0.12 + 0.09 * math.sin(t * 4.2))
        p2.location = (1.75 - 3.15 * u, 3.05, -0.35 + 0.08 * math.sin(t * 3.8 + 1.1))
        p3.location = (-1.25 + 2.45 * u, 4.10, 0.60 + 0.07 * math.sin(t * 4.5 + 2.2))
        e1_p.rotation_euler[2] = math.radians(24 * math.sin(t * 14.0))
        e2_p.rotation_euler[2] = math.radians(26 * math.sin(t * 15.0 + 1.2))
        e3_p.rotation_euler[2] = math.radians(22 * math.sin(t * 13.0 + 2.4))
        for wi, wo in enumerate(weeds):
            wo.rotation_euler[1] = math.radians(9 * math.sin(t * 2.2 + wi))
        for bi, bo in enumerate(bubs):
            bo.location[2] = -1.2 + ((t * 0.95 + bi * 0.37) % 2.9)
        up = halus(0.25, 0.72, t)
        papan.scale = (up, up, up)
        kam.lihat(V((0.0, -4.15, 0.25)), V((0.0, 2.35, 0.35)), fokus=(0.0, 2.15, 0.2))

    return perbarui, 90 / 30


# ---------------------------------------------------------------- f1 (105.30 - 109.20s, 117f)
def f1():
    debu = hutan_amazon("malam")
    buat_gubuk_daun((0.0, 1.35, 0.0), skala=1.08, rot_z=0)
    kapsul_waktu((-2.15, 2.55, 0.0), layar_mode="merah")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.26)
    kam = Kamera(lensa=26, bukaan=2.4)

    def perbarui(t):
        anim_debu(debu, t)
        hero.atur(lok=(0.0, 0.98, 0.233), arah=0, ekspresi="panik",
                  bahu_r=28, siku_r=64, bahu_l=-28, siku_l=-64, kepala=9 * math.sin(t * 2.5))
        u = halus(0.0, 3.90, t)
        kam.lihat(V((1.85, -6.55, 3.85)).lerp(V((0.45, -4.85, 1.85)), u), V((-0.25, 1.45, 1.25)), fokus=(0.0, 1.25, 1.25))

    return perbarui, 117 / 30


# ---------------------------------------------------------------- f2 (109.20 - 115.80s, 198f): NYAMUK TERBANG -> MENDARAT -> BELALAI TEMBUS KAIN & KULIT!
def f2():
    debu = hutan_amazon("malam")
    _, riak, titik = buat_lapis_kulit_kain((0.0, 0.55, 1.12), skala=0.92)
    ny, sayap = buat_nyamuk_amazon((-1.35, 0.55, 2.02), skala=0.92, rot_z=88)
    papan = bidang_cetak("sp-ny", "tanda_nyamuk_4mm.png", 0.80, 0.24, p=(0.14, 0.42, 0.64), nyala=1.22, murni=True)
    papan.visible_shadow = False
    lampu((1.2, -1.6, 2.3), (0.0, 0.55, 1.25), 220, 1.8, "#C8E4FF")
    lampu((-0.9, -1.3, 1.2), (0.15, 0.55, 1.12), 165, 1.6, "#FFE6B0")
    kam = Kamera(lensa=31, bukaan=2.8)

    def perbarui(t):
        anim_debu(debu, t)
        # Fase 1 (0.0-2.35): terbang melengkung jelas masuk dari kiri-atas -> mendarat kokoh di platform kain kiri!
        u_fly = halus(0.0, 2.35, t)
        # Fase 2 (2.45-4.20): sayap mereda, menunduk & tusuk lurus lewat muka irisan cutaway terbuka!
        u_tusuk = halus(2.45, 4.20, t)

        bob = 0.065 * math.sin(t * 7.5) * (1.0 - u_fly)
        px = -1.35 + 1.01 * u_fly  # -1.35 -> -0.34
        pz = 2.02 * (1.0 - u_fly) + 1.46 * u_fly + bob - 0.02 * u_tusuk  # -> 1.44
        ny.location = (px, 0.550, pz)
        ny.rotation_euler = (math.radians(32.0 * u_tusuk), 0.0, math.radians(88.0))
        amp_sw = 44.0 * (1.0 - 0.88 * halus(2.2, 2.85, t))
        for sw, side in sayap:
            sw.rotation_euler[1] = math.radians(side * amp_sw * math.sin(t * 52.0))

        tembus = t >= 3.65
        riak.hide_render = not tembus
        titik.hide_render = not tembus
        if tembus:
            sr = 0.65 + 1.55 * ((t - 3.65) % 0.85)
            riak.scale = (sr, sr, sr)

        up = halus(3.05, 3.55, t)
        papan.hide_render = up < 0.04
        papan.scale = (up, up, up)

        u_cam = halus(0.0, 4.40, t)
        kam.o.data.lens = 31.0 + 11.0 * u_cam
        kam.lihat(
            V((-0.35, -3.15, 1.68)).lerp(V((0.22, -2.35, 1.18)), u_cam),
            V((-0.18, 0.55, 1.48)).lerp(V((0.12, 0.55, 1.10)), u_cam),
            fokus=(0.12, 0.55, 1.14),
        )

    return perbarui, 198 / 30


# ---------------------------------------------------------------- f3 (115.80 - 122.20s, 192f): BARING HORIZONTAL -> KEPOMPONG DAUN PISANG!
def f3():
    debu = hutan_amazon("malam")
    buat_gubuk_daun((0.0, 1.25, 0.0), skala=1.10, rot_z=0)
    _, daun_pivs = buat_kepompong_daun_tidur((0.0, 1.02, 0.238), skala=1.0)
    ny_kecil, sayap_k = buat_nyamuk_amazon((-0.75, 0.45, 1.35), skala=0.35, rot_z=75)
    lampu((0.45, -0.8, 1.85), (0.0, 1.02, 0.65), 210, 2.2, "#FFDCA8")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.28)
    kam = Kamera(lensa=29, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        # Fase 1 (0.0-1.55): Hero merebahkan badan telentang mendatar di atas bantal & alas ranting!
        u_baring = halus(0.15, 1.55, t)
        hx_ = 0.0 + 0.84 * u_baring
        hz_ = 0.238 + 0.122 * u_baring
        hero.atur(
            lok=(hx_, 1.02, hz_), arah=0, ekspresi="senyum" if t > 3.6 else "mikir",
            kedip=kedip_otomatis(t, 0.7),
            bahu_r=8, siku_r=8, bahu_l=-8, siku_l=-8,
            napas=0.010 * math.sin(t * 2.0),
        )
        hero.akar.rotation_euler = (0.0, math.radians(-84.0 * u_baring), 0.0)
        hero.bay.hide_render = u_baring > 0.25
        hero.bahu_l.location = (0.162, 0.08, 0.342)
        hero.bahu_r.location = (-0.162, 0.04, 0.342)
        for c in hero.bahu_l.children_recursive:
            c.hide_render = u_baring > 0.45

        # Fase 2 (1.55-4.95): 7 lembar daun pisang lengkung terlipat satu per satu dari kaki -> dagu!
        for i, pv in enumerate(daun_pivs):
            ui = muncul(t, 1.55 + i * 0.42, 0.42)
            pv.scale = (ui, ui, ui)
            pv.rotation_euler[0] = math.radians(-95.0 * (1.0 - ui))
            pv.hide_render = ui < 0.05

        # Fase 3 (4.70-6.40): nyamuk kecil menukik & memantul gagal menggigit kepompong daun!
        if t < 4.70:
            ny_kecil.hide_render = True
            for c in ny_kecil.children_recursive:
                c.hide_render = True
        else:
            ny_kecil.hide_render = False
            for c in ny_kecil.children_recursive:
                c.hide_render = False
            dt = t - 4.70
            pantul = abs(math.sin(dt * 5.0)) * 0.45
            ny_kecil.location = (-0.35 + 0.45 * min(1.0, dt) - max(0, dt - 0.8) * 1.2, 0.62, 0.72 + pantul)
            for sw, side in sayap_k:
                sw.rotation_euler[1] = math.radians(side * 42 * math.sin(t * 52.0))

        u = halus(0.0, 6.40, t)
        kam.lihat(V((-0.55, -3.75, 1.48)).lerp(V((0.28, -3.25, 1.24)), u), V((0.05, 1.02, 0.62)), fokus=(0.05, 1.02, 0.56))

    return perbarui, 192 / 30


# ---------------------------------------------------------------- f4 (122.20 - 126.00s, 114f): DALAM KEPOMPONG: SENDOK LUMPUR -> OLES WAJAH -> TIDUR PULAS!
def f4():
    debu = hutan_amazon("malam")
    buat_gubuk_daun((0.0, 1.25, 0.0), skala=1.10, rot_z=0)
    buat_kepompong_daun_tidur((0.0, 1.02, 0.238), skala=1.0)
    lampu((0.35, -0.75, 1.85), (-0.2, 1.0, 0.62), 220, 2.2, "#FFDCA8")
    hero = Tokoh2D("hero", "hero", alas="sepatu", nyala=0.30, kotor=False)
    _, mud_tangan, b_l, b_r, b_d = buat_lumpur_wajah(hero, (-0.82, 0.72, 0.26))
    kam = Kamera(lensa=32, bukaan=2.6)

    def perbarui(t):
        anim_debu(debu, t)
        # 0.0-0.85: celup tangan kanan ke gundukan lumpur di samping bantal
        # 0.85-1.50: oles pipi kiri | 1.50-2.05: oles pipi kanan | 2.05-2.65: oles dahi
        # 2.65-3.80: tarik tangan masuk kepompong, pejamkan mata & tidur pulas!
        if t < 0.85:
            br, sr = 142, -6
        elif t < 1.50:
            br, sr = 146 + 6 * math.sin((t - 0.85) * 9.0), 86
        elif t < 2.05:
            br, sr = 136 + 6 * math.sin((t - 1.50) * 9.0), 98
        elif t < 2.65:
            br, sr = 158 + 5 * math.sin((t - 2.05) * 9.0), 54
        else:
            br, sr = 6, 6

        tidur = t >= 2.65
        hero.atur(
            lok=(0.82, 1.02, 0.36), arah=0, ekspresi="senyum" if tidur else "mikir",
            kedip=True if tidur else kedip_otomatis(t, 0.9),
            bahu_r=br, siku_r=sr, bahu_l=-6, siku_l=-6,
            napas=0.010 * math.sin(t * 1.6),
        )
        hero.akar.rotation_euler = (0.0, math.radians(-84.0), 0.0)
        hero.bay.hide_render = True
        # Lengan kiri rapi tersembunyi di dalam kepompong; lengan kanan di depan kerah hanya saat mengoles lumpur!
        hero.bahu_l.location = (0.162, 0.08, 0.342)
        for c in hero.bahu_l.children_recursive:
            c.hide_render = True
        hero.bahu_r.location = (-0.162, 0.04 if tidur else -0.22, 0.342)
        mud_tangan.hide_render = not (0.55 <= t <= 2.68)
        b_l.hide_render = t < 1.25
        b_r.hide_render = t < 1.85
        b_d.hide_render = t < 2.45

        u = halus(0.0, 3.80, t)
        kam.lihat(V((-0.35, -3.15, 1.18)).lerp(V((-0.25, -2.55, 1.05)), u), V((-0.15, 0.98, 0.56)), fokus=(-0.25, 0.98, 0.52))

    return perbarui, 114 / 30


ADEGAN_P2 = {
    "d1a": d1a, "d1b": d1b, "d2": d2, "d3": d3, "d4a": d4a, "d4b": d4b, "d5": d5,
    "e1": e1, "e2": e2, "e3": e3, "e4a": e4a, "e4b": e4b,
    "f1": f1, "f2": f2, "f3": f3, "f4": f4,
}

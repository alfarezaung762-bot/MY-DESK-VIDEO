"""Aset bersama Blender 5.2 EEVEE untuk Terdampar 24 Jam di Hutan Amazon (v3 Master Quality).
- Anti Z-fighting ketat (selisih >= 2-4 cm pada setiap lapisan lantai sejajar!)
- Kapsul mesin waktu BERONGGA 220° via bmesh (interior terlihat jelas di balik pintu kaca bening!)
- Panggung terbuka luar ruangan pagi (+ foreground crowd-POV, mode dua_crowd untuk reaksi real-time, mode sepi untuk ending)
- Hutan Amazon PBR 5-lapis (mode: pagi, mendung, malam, fajar)
"""
import os, sys, math, random
import bpy, bmesh
from mathutils import Vector
DIR = os.path.dirname(os.path.abspath(__file__))
if DIR not in sys.path:
    sys.path.insert(0, DIR)
import dasar
from dasar import *
from rig_2d import (
    taruh_inst, sebar_kerumunan, bidang_cetak,
    bahan_tanah_serasah, gedung_modern, rumput_depan_dof,
    buat_mesh_semak_rimba, buat_mesh_pakis_detail,
    buat_mesh_heliconia_detail, buat_mesh_mahkota_rimba, buat_mesh_sulur_daun,
    buat_mesh_pohon_taman,
)


def anim_debu(debu, t):
    for o, bz, ph in debu:
        o.location[2] = bz + 0.14 * math.sin(t * 0.9 + ph)


def buat_kaca(nama="kaca-kapsul", warna=(0.68, 0.92, 1.0, 1.0), alfa=0.07):
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    bs = nt.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = warna
    bs.inputs["Alpha"].default_value = alfa
    bs.inputs["Roughness"].default_value = 0.02
    if "Specular IOR Level" in bs.inputs:
        bs.inputs["Specular IOR Level"].default_value = 0.18
    m.surface_render_method = "BLENDED"
    return m


def _buat_cangkang_berongga(nama, r_in, r_out, z0, z1, deg_mulai, deg_akhir, seg, mat, induk=None):
    bm = bmesh.new()
    rings_in_b, rings_in_t, rings_out_b, rings_out_t = [], [], [], []
    for i in range(seg + 1):
        a = math.radians(deg_mulai + (deg_akhir - deg_mulai) * (i / seg))
        ca, sa = math.cos(a), math.sin(a)
        rings_in_b.append(bm.verts.new((r_in * ca, r_in * sa, z0)))
        rings_in_t.append(bm.verts.new((r_in * ca, r_in * sa, z1)))
        rings_out_b.append(bm.verts.new((r_out * ca, r_out * sa, z0)))
        rings_out_t.append(bm.verts.new((r_out * ca, r_out * sa, z1)))
    for i in range(seg):
        bm.faces.new((rings_out_b[i], rings_out_b[i + 1], rings_out_t[i + 1], rings_out_t[i]))
        bm.faces.new((rings_in_b[i + 1], rings_in_b[i], rings_in_t[i], rings_in_t[i + 1]))
        bm.faces.new((rings_out_t[i], rings_out_t[i + 1], rings_in_t[i + 1], rings_in_t[i]))
        bm.faces.new((rings_in_b[i], rings_in_b[i + 1], rings_out_b[i + 1], rings_out_b[i]))
    bm.faces.new((rings_in_b[0], rings_out_b[0], rings_out_t[0], rings_in_t[0]))
    bm.faces.new((rings_out_b[-1], rings_in_b[-1], rings_in_t[-1], rings_out_t[-1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return dari_bm(nama, bm, mat, induk=induk, mulus=True)


def kapsul_waktu(lok=(0.0, 1.75, 0.0), layar_mode="siap"):
    """Kapsul mesin waktu BERONGGA 220° (anti Z-fighting: setiap lapisan lantai berselisih >= 1,5 cm)."""
    PERAK = bahan("pod-perak", "#D4DEE8", 0.22, "#B0BECE", 10.0, 0.07, Metallic=0.76, Coat_Weight=0.80, ao=0.45, kasar_var=0.11, fresnel=0.28)
    DALAM = bahan("pod-dalam", "#18283B", 0.36, "#101B29", 12.0, 0.08, Metallic=0.68, ao=0.52, kasar_var=0.14)
    GUN = bahan("pod-gun", "#1F2A36", 0.34, "#141C24", 10.0, 0.12, Metallic=0.82, ao=0.52, kasar_var=0.14, fresnel=0.22)
    CYAN = bahan_nyala("pod-cyan", "#00E5FF", 7.8)
    RED = bahan_nyala("pod-red", "#FF2A2A", 9.5)
    GREEN = bahan_nyala("pod-green", "#22C55E", 9.0)
    WARM_INT = bahan_nyala("pod-int-warm", "#9AE8FF", 2.4)
    KACA = buat_kaca("pod-kaca", (0.68, 0.92, 1.0, 1.0), 0.07)

    aksen = RED if layar_mode == "merah" else (GREEN if layar_mode == "hijau" else CYAN)

    g = kosong("kapsul-waktu", None, lok)
    # Dasar pijakan terpisah bersih: base z=0.01..0.17 | pod step z=0.18..0.335 | lantai dalam z=0.348..0.362 | ring z=0.368
    tabung((0, 0, 0.01), (0, 0, 0.17), 1.02, GUN, g, 32, 0.02)
    cincin((0, 0, 0.188), 0.96, 0.040, aksen, g, (0, 0, 1), 32)
    tabung((0, 0, 0.18), (0, 0, 0.335), 0.86, PERAK, g, 32, 0.02)
    tabung((0, 0.02, 0.348), (0, 0.02, 0.362), 0.58, DALAM, g, 28, 0.0)
    cincin((0, 0.02, 0.368), 0.56, 0.020, aksen, g, (0, 0, 1), 28)

    _buat_cangkang_berongga("pod-shell-luar", 0.64, 0.78, 0.345, 2.52, -20.0, 200.0, 28, PERAK, induk=g)
    _buat_cangkang_berongga("pod-shell-dalam", 0.61, 0.642, 0.38, 2.46, -14.0, 194.0, 24, DALAM, induk=g)

    for deg in (25, 65, 115, 155):
        ar = math.radians(deg)
        rx, ry = 0.592 * math.cos(ar), 0.592 * math.sin(ar)
        tabung((rx, ry, 0.42), (rx, ry, 2.38), 0.018, WARM_INT if layar_mode == "siap" else aksen, g, 8, 0)
    for rz in (0.95, 1.55, 2.15):
        pts = [(0.602 * math.cos(math.radians(d)), 0.602 * math.sin(math.radians(d)), rz) for d in range(-12, 193, 12)]
        tali(pts, 0.016, GUN, induk=g)
    kons = kotak((0.46, 0.24, 1.24), (0.14, 0.28, 0.34), GUN, induk=g, tumpul=0.01)
    kons.rotation_euler = (0.0, 0.0, math.radians(-28))
    btn = bola((0.42, 0.16, 1.28), 0.032, aksen, (0.8, 0.8, 0.8), induk=g, seg=10)
    btn.visible_shadow = False

    tabung((0, 0.04, 2.53), (0, 0.04, 2.60), 0.82, GUN, g, 32, 0.01)
    bola((0, 0.04, 2.66), 0.80, PERAK, (1.0, 0.98, 0.34), induk=g, seg=24)
    cincin((0, 0.04, 2.62), 0.79, 0.042, aksen, g, (0, 0, 1), 32)

    for sx in (-0.64, 0.64):
        kotak((sx, -0.46, 1.44), (0.12, 0.26, 2.14), GUN, induk=g, tumpul=0.02)
        kotak((sx, -0.60, 1.44), (0.042, 0.04, 1.96), aksen, induk=g, tumpul=0)
    kotak((0, -0.46, 2.48), (1.42, 0.26, 0.16), GUN, induk=g, tumpul=0.02)

    pintu = kosong("pintu-kapsul", g, (0.0, -0.58, 1.40))
    pk = kotak((0, 0, 0), (1.14, 0.025, 2.04), KACA, induk=pintu, tumpul=0)
    pk.visible_shadow = False
    for px in (-0.57, 0.57):
        kotak((px, 0, 0), (0.065, 0.065, 2.08), GUN, induk=pintu, tumpul=0)
    kotak((0, 0, 1.02), (1.18, 0.065, 0.065), GUN, induk=pintu, tumpul=0)
    kotak((0, 0, -1.02), (1.18, 0.065, 0.065), GUN, induk=pintu, tumpul=0)

    kotak((0, -0.46, 2.76), (0.44, 0.12, 0.32), GUN, induk=g, tumpul=0.01)
    l_siap = bidang_cetak("ly-siap", "layar_siap.png", 1.42, 0.71, p=(0.0, -0.60, 3.22), nyala=1.08, murni=True, induk=g)
    l_merah = bidang_cetak("ly-merah", "layar_merah_24jam.png", 1.42, 0.71, p=(0.0, -0.60, 3.22), nyala=1.22, murni=True, induk=g)
    l_hijau = bidang_cetak("ly-hijau", "layar_hijau_pulang.png", 1.42, 0.71, p=(0.0, -0.60, 3.22), nyala=1.18, murni=True, induk=g)
    for lo in (l_siap, l_merah, l_hijau):
        lo.visible_shadow = False
    l_siap.hide_render = (layar_mode != "siap")
    l_merah.hide_render = (layar_mode != "merah")
    l_hijau.hide_render = (layar_mode != "hijau")
    return g, pintu, l_siap, l_merah, l_hijau, aksen


def _bendera_segitiga(p1, p2, jumlah=12):
    warna = ("#FFD23F", "#FF4D4D", "#00C2FF", "#2ED47A")
    mats = [bahan(f"bnd-{i}", w, 0.62, ao=0.25, kasar_var=0.14) for i, w in enumerate(warna)]
    TALI_M = bahan("tali-bnd", "#2A3240", 0.7)
    p1v, p2v = V(p1), V(p2)
    pts = []
    for i in range(jumlah + 1):
        u = i / jumlah
        pt = p1v.lerp(p2v, u)
        pt.z -= 0.28 * math.sin(u * math.pi)
        pts.append(pt)
    tali([tuple(p) for p in pts], 0.014, TALI_M)
    for i in range(jumlah):
        a, b = pts[i], pts[i + 1]
        mid = (a + b) * 0.5
        bm = bmesh.new()
        v1 = bm.verts.new(tuple(a.lerp(b, 0.10)))
        v2 = bm.verts.new(tuple(a.lerp(b, 0.90)))
        v3 = bm.verts.new((mid.x, mid.y, mid.z - 0.34))
        bm.faces.new((v1, v2, v3))
        dari_bm(f"pennant_{i}", bm, mats[i % len(mats)], mulus=False)


def _tiang_lampu_plaza(p_list):
    BESI = bahan("lp-plaza-b", "#2E3742", 0.36, "#1E252D", 8.0, 0.10, Metallic=0.80, ao=0.50, kasar_var=0.14)
    LAMP = bahan_nyala("lp-plaza-l", "#FFF0C8", 3.5)
    for x, y in p_list:
        tabung((x, y, -0.55), (x, y, 4.45), 0.08, BESI, None, 12, 0, r2=0.055)
        kotak((x, y, 4.48), (0.85, 0.12, 0.09), BESI, tumpul=0.01)
        bola((x - 0.34, y, 4.38), 0.12, LAMP, (1.2, 1.0, 0.65), seg=10)
        bola((x + 0.34, y, 4.38), 0.12, LAMP, (1.2, 1.0, 0.65), seg=10)
    for (x1, y1), (x2, y2) in zip(p_list, p_list[1:]):
        xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
        tali([(x1, y1, 4.28), (xm, ym, 3.72), (x2, y2, 4.28)], 0.015, BESI)


def panggung_terbuka(crowd_mode="cheer", sepi=False, dua_crowd=False, fg_crowd=False):
    """Panggung terbuka luar ruangan pagi (ZERO Z-fighting: RUMPUT top -0.58 | PLAZA top -0.55 | SKIRT top -0.04 | DECK top 0.00)."""
    dasar._BAHAN.clear()
    langit_fisik(elevasi_deg=15.0, putar_deg=52.0, kuat=0.11, udara=1.25, ozon=2.1, awan=(0.52, 0.76))

    RUMPUT = bahan("taman-rumput", "#3E7A30", 0.88, "#2F5E24", 22.0, 0.24, ao=0.52, kasar_var=0.20)
    PLAZA = bahan("taman-plaza", "#BFC8D2", 0.56, "#9EA8B3", 14.0, 0.14, ao=0.55, kasar_var=0.20)
    DECK = bahan("stage-deck", "#DCE3EB", 0.44, "#C2CBD6", 12.0, 0.08, Coat_Weight=0.26, ao=0.50, kasar_var=0.16)
    SKIRT = bahan("stage-skirt", "#135F82", 0.48, "#0E4863", 8.0, 0.10, ao=0.52, kasar_var=0.16)
    GOLD = bahan("stage-gold", "#F2BE32", 0.30, Metallic=0.35, ao=0.35, kasar_var=0.12)
    STEEL = bahan("stage-truss", "#C4CFD9", 0.28, Metallic=0.86, ao=0.42, kasar_var=0.12)
    AWAN = bahan_nyala("awan-siang", "#FFFFFF", 1.15, 0.82)

    # Anti Z-fighting ketat >= 3 cm antar semua lapisan sejajar!
    kotak((0, 12.0, -0.65), (96, 86, 0.14), RUMPUT, tumpul=0)      # top = -0.58
    kotak((0, 4.0, -0.565), (30, 20, 0.03), PLAZA, tumpul=0)       # bot = -0.58? No, bot=-0.58 top=-0.55 (offset 3 cm dari rumput!)

    kotak((0, 1.35, -0.295), (6.8, 4.4, 0.51), SKIRT, tumpul=0.03) # bot = -0.55, top = -0.04 (4 cm di bawah DECK!)
    kotak((0, 1.35, -0.02), (6.95, 4.55, 0.04), DECK, tumpul=0.015) # bot = -0.04, top = 0.00!
    kotak((0, -0.90, -0.06), (6.95, 0.06, 0.08), GOLD, tumpul=0)
    kotak((0, -0.90, -0.50), (6.95, 0.06, 0.08), GOLD, tumpul=0)
    for sx in (-2.6, 2.6):
        kotak((sx, -1.14, -0.22), (1.1, 0.42, 0.18), DECK, tumpul=0.01)
        kotak((sx, -1.46, -0.40), (1.1, 0.42, 0.18), DECK, tumpul=0.01)

    for sx in (-3.1, 3.1):
        tabung((sx, 2.85, -0.55), (sx, 2.85, 5.15), 0.11, STEEL, None, 12, 0)
        tabung((sx + (0.28 if sx < 0 else -0.28), 2.85, -0.55), (sx + (0.28 if sx < 0 else -0.28), 2.85, 5.15), 0.06, STEEL, None, 10, 0)
    tabung((-3.25, 2.85, 5.08), (3.25, 2.85, 5.08), 0.11, STEEL, None, 12, 0)
    sp = bidang_cetak("sp-panggung", "spanduk_panggung.png", 4.55, 1.04, p=(0.0, 2.70, 4.18), nyala=0.92, murni=True)
    sp.visible_shadow = False
    _bendera_segitiga((-3.05, 2.62, 5.26), (3.05, 2.62, 5.26), jumlah=12)

    me_pt = buat_mesh_pohon_taman()
    rng_t = random.Random(310)
    pos_pohon = [
        (-8.2, 6.2, 1.05), (-6.2, 8.8, 1.18), (-3.8, 9.6, 1.08), (-1.2, 11.2, 1.15),
        (1.6, 10.6, 1.12), (4.2, 9.2, 1.22), (6.8, 8.0, 1.10), (8.6, 5.8, 1.04),
        (-10.5, 11.5, 1.32), (-5.2, 13.8, 1.28), (0.2, 14.2, 1.35), (5.5, 13.2, 1.26),
        (10.8, 11.0, 1.30), (-7.8, 2.8, 0.95), (8.0, 2.8, 0.98),
    ]
    for i, (px, py, sc) in enumerate(pos_pohon):
        taruh_inst(f"pt_{i}", me_pt, (px, py, -0.55), rng_t.uniform(0, 360), (sc, sc, sc))

    me_sm = buat_mesh_semak_rimba()
    for i, sx in enumerate((-7.2, -5.4, -3.6, 3.6, 5.4, 7.2)):
        taruh_inst(f"smt_{i}", me_sm, (sx, 5.2, -0.55), i * 52, (0.92, 0.92, 0.72))

    gedung_specs = [
        ((-14.5, 22.5, -0.55), 5.6, 4.4, 12.2, 4, "#E6DFD3", "#3D5E7A", 1),
        ((-8.2, 25.0, -0.55), 5.2, 4.4, 13.5, 4, "#DCD6CC", "#4F6B5D", 2),
        ((-1.8, 27.5, -0.55), 5.8, 4.6, 12.8, 4, "#EDE8DF", "#385270", 3),
        ((4.8, 26.2, -0.55), 5.4, 4.4, 14.8, 5, "#D8D3C9", "#5C4E42", 4),
        ((11.2, 24.0, -0.55), 5.6, 4.4, 12.6, 4, "#E2DDD4", "#3F6275", 5),
        ((17.0, 21.8, -0.55), 5.2, 4.2, 11.4, 4, "#EAE4DA", "#4C5E70", 6),
    ]
    for lok_g, wg, dg, hg, ltg, wd, wa, bn in gedung_specs:
        gedung_modern(lok_g, wg, dg, hg, ltg, wd, wa, bn)

    _tiang_lampu_plaza([(-6.4, 7.2), (0.0, 7.8), (6.4, 7.2)])
    rumput_depan_dof((-1.55, -5.6, -0.55), 1.45, 71)
    rumput_depan_dof((1.65, -5.4, -0.55), 1.38, 72)
    rumput_depan_dof((0.15, -6.1, -0.55), 1.15, 73)

    for cx, cy, cz, sc in ((-9, 30, 18, 1.3), (2, 36, 22, 1.6), (11, 31, 19.5, 1.2)):
        for dx, dz, r in ((-1.8, 0.0, 1.3), (0.0, 0.55, 1.7), (1.9, -0.05, 1.25)):
            aw = bola((cx + dx * sc, cy, cz + dz * sc), r * sc, AWAN, (1.25, 0.55, 0.68), seg=12)
            aw.visible_shadow = False

    matahari(9.2, "#FFD88E", (66, 0, 52), 1.4)

    cr_xy = []
    if not sepi:
        rng = random.Random(210)
        for row_y, n_row, x_span in ((3.95, 12, 7.6), (5.55, 14, 9.2)):
            for i in range(n_row):
                x = -x_span + (2 * x_span / max(1, n_row - 1)) * i + rng.uniform(-0.18, 0.18)
                if row_y < 4.9 and -2.45 <= x <= -0.75:
                    continue
                if row_y < 4.5 and abs(x) < 0.9:
                    continue
                cr_xy.append((x, row_y + rng.uniform(-0.15, 0.15), -0.55, rng.uniform(-8, 8)))
        if fg_crowd:
            # Baris penonton foreground (kiri & kanan, koridor tengah bersih untuk POV acara!)
            for fx, fy, fz in ((-2.85, -4.15, -0.55), (-2.15, -4.65, -0.55), (2.20, -4.55, -0.55), (2.92, -4.05, -0.55)):
                cr_xy.append((fx, fy, fz, rng.uniform(-10, 10)))

    debu = partikel_debu(35, ((-4.0, 4.0), (-3.0, 6.0), (0.4, 3.1)), "#FFF4CC", 3.5, 0.015, benih=11)
    pasang_atmosfer(
        kuat_bloom=0.28, batas=1.18, ukuran=0.44,
        lift=(0.95, 0.98, 1.04, 1.0), gamma=(1.01, 1.00, 0.99, 1.0), gain=(1.08, 1.02, 0.92, 1.0),
        mist_mulai=20.0, mist_dalam=48.0, mist_warna="#FFE4BE", mist_kuat=0.22,
    )

    if dua_crowd:
        c_cheer = sebar_kerumunan(cr_xy, "crowd_cheer", benih=21, nyala=0.08) if cr_xy else []
        c_kaget = sebar_kerumunan(cr_xy, "crowd_kaget", benih=21, nyala=0.08) if cr_xy else []
        for o, _, _ in c_kaget:
            o.hide_render = True
        return c_cheer, c_kaget, debu

    crowd = []
    if cr_xy:
        pref = "crowd_kaget" if crowd_mode == "kaget" else "crowd_cheer"
        crowd = sebar_kerumunan(cr_xy, pref, benih=21, nyala=0.08)
    return crowd, debu


def pohon_banir(lok, skala=1.0, benih=1, me_mahkota=None, me_sulur=None, rot_z=0.0):
    """Pohon banir bmesh utuh: batang melengkung halus + sirip banir cekung menyatu ke tanah (tanpa kaki tripod!)."""
    rng = random.Random(benih)
    BARK = bahan("bark-amz", "#4B3624", 0.90, "#2E2015", 16.0, 0.42, ao=0.68, kasar_var=0.22, lumut_atas="#3F6122")
    MOSS = bahan("moss-amz", "#3E5D22", 0.88, "#283E14", 14.0, 0.30, ao=0.58, kasar_var=0.18)
    g = kosong("pohon-banir", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0.0, 0.0, math.radians(rot_z))

    # Multi-ring loft batang + 5 sirip banir cekung menyatu (tertanam -0.06 m ke tanah!)
    alphas = [math.radians(i * 72 + rng.uniform(-12, 12)) for i in range(5)]
    zs = [-0.06, 0.0, 0.14, 0.30, 0.48, 0.70, 0.95, 1.25, 1.58, 1.95, 2.35, 2.75, 3.3, 4.0, 4.8, 5.7, 6.7, 7.8, 8.9, 9.9, 10.6, 11.2]
    nseg = 36
    bm = bmesh.new()
    rings = []
    for z in zs:
        zp = max(0.0, z)
        cx_t = 0.12 * math.sin(zp * 0.22 + benih)
        cy_t = 0.07 * math.cos(zp * 0.20 + benih)
        r_base = 0.48 - 0.14 * (zp / 11.2)
        flare = (max(0.0, 2.75 - zp) / 2.75) ** 2.35
        ring = []
        for s in range(nseg):
            theta = (2.0 * math.pi * s) / nseg
            rib = max((max(0.0, math.cos((theta - a) * 0.5)) ** 10) for a in alphas)
            bark_flute = 0.026 * math.sin(7.0 * theta + zp * 0.65)
            r = r_base + flare * (0.10 + 0.64 * rib) + bark_flute
            ring.append(bm.verts.new((cx_t + r * math.cos(theta), cy_t + r * math.sin(theta), z)))
        rings.append(ring)
    for iz in range(len(rings) - 1):
        r0, r1 = rings[iz], rings[iz + 1]
        for s in range(nseg):
            sn = (s + 1) % nseg
            bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
    bm.faces.new(list(reversed(rings[0])))
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    dari_bm(f"banir_trunk_{benih}", bm, BARK, induk=g, mulus=True)

    # Akar rambat rendah menyusuri tanah dari ujung tiap sirip banir + lumut di lembah akar (ujung masuk ke tanah!)
    for i, a in enumerate(alphas):
        cx, cy = math.cos(a), math.sin(a)
        r_pts = [
            (cx * 0.80, cy * 0.80, 0.12),
            (cx * 1.12 + cy * 0.07 * (1 if i % 2 == 0 else -1), cy * 1.12 - cx * 0.07 * (1 if i % 2 == 0 else -1), 0.05),
            (cx * 1.46 + cy * 0.12 * (1 if i % 2 == 0 else -1), cy * 1.46 - cx * 0.12 * (1 if i % 2 == 0 else -1), -0.06),
        ]
        tali(r_pts, 0.11, BARK, kecil=0.18, induk=g)
        ang_mid = a + math.radians(36)
        mx, my = math.cos(ang_mid) * 0.88, math.sin(ang_mid) * 0.88
        bola((mx, my, 0.06), 0.22, MOSS, (1.25, 0.95, 0.32), induk=g, seg=10)

    # Cabang atas melengkung alami
    for dx, dy, hz in ((-1.85, -0.45, 5.2), (1.92, 0.35, 5.8)):
        tali([(0.06, 0.04, hz), (dx * 0.52, dy * 0.52, hz + 1.15), (dx, dy, hz + 2.35)], 0.20, BARK, kecil=0.45, induk=g)
    if me_mahkota is not None:
        taruh_inst(f"mk_a_{benih}", me_mahkota, (0.0, 0.0, 7.8), rng.uniform(0, 360), (1.18, 1.18, 1.05), induk=g)
        taruh_inst(f"mk_b_{benih}", me_mahkota, (-1.6, -0.3, 6.8), rng.uniform(0, 360), (0.96, 0.96, 0.88), induk=g)
        taruh_inst(f"mk_c_{benih}", me_mahkota, (1.7, 0.2, 7.1), rng.uniform(0, 360), (0.98, 0.98, 0.90), induk=g)
    if me_sulur is not None:
        for si in range(2):
            ang_l = math.radians(rng.uniform(-160, 160))
            rad_l = rng.uniform(1.15, 1.75)
            sc_l = rng.uniform(0.95, 1.32)
            taruh_inst(f"sl_{benih}_{si}", me_sulur, (math.cos(ang_l) * rad_l, math.sin(ang_l) * rad_l, rng.uniform(4.8, 6.6)), rng.uniform(0, 360), (sc_l, sc_l, sc_l), induk=g)
    return g


def hutan_amazon(mode="pagi", nyala_matahari=None):
    """Lantai hutan Amazon PBR 5-lapis. mode: 'pagi' | 'mendung' | 'malam' | 'fajar'."""
    dasar._BAHAN.clear()
    if mode == "mendung":
        langit_fisik(elevasi_deg=11.0, putar_deg=68.0, kuat=0.065, udara=1.65, ozon=2.2, awan=(0.30, 0.62))
        e_sun = nyala_matahari if nyala_matahari is not None else 4.2
        c_sun, ang_sun = "#A9C4DB", (58, 0, 68)
        fill_e, fill_c = 85, "#8FAEC4"
        vol_c, vol_d = "#9EB3BF", 0.018
        lift, gamma, gain = (0.92, 0.96, 1.05, 1.0), (0.99, 1.00, 1.02, 1.0), (0.94, 0.98, 1.04, 1.0)
        mist_c, mist_k = "#8BA0AD", 0.34
        debu_c, debu_k = "#C8E4F8", 2.0
    elif mode == "malam":
        langit(atas="#153263", bawah="#2E5490", awan=(0.55, 0.85), kuat=1.35, benih=3.0)
        e_sun = nyala_matahari if nyala_matahari is not None else 6.2
        c_sun, ang_sun = "#A8C8FF", (54, 0, 62)
        fill_e, fill_c = 185, "#7EB0F5"
        vol_c, vol_d = "#5C85C8", 0.011
        lift, gamma, gain = (0.94, 0.98, 1.06, 1.0), (1.03, 1.04, 1.06, 1.0), (0.95, 1.02, 1.12, 1.0)
        mist_c, mist_k = "#3A5F99", 0.24
        debu_c, debu_k = "#C8FF9E", 6.2
    elif mode == "fajar":
        langit_fisik(elevasi_deg=8.0, putar_deg=56.0, kuat=0.14, udara=1.55, ozon=2.6, awan=(0.50, 0.78))
        e_sun = nyala_matahari if nyala_matahari is not None else 10.6
        c_sun, ang_sun = "#FFB870", (70, 0, 56)
        fill_e, fill_c = 120, "#C4DDF0"
        vol_c, vol_d = "#FFD5A0", 0.015
        lift, gamma, gain = (0.97, 0.98, 1.02, 1.0), (1.03, 1.01, 0.98, 1.0), (1.11, 1.01, 0.88, 1.0)
        mist_c, mist_k = "#EBD1B5", 0.30
        debu_c, debu_k = "#FFE0A0", 4.5
    else:
        langit_fisik(elevasi_deg=18.0, putar_deg=68.0, kuat=0.18, udara=1.22, ozon=1.8, awan=(0.55, 0.80))
        e_sun = nyala_matahari if nyala_matahari is not None else 12.0
        c_sun, ang_sun = "#FFD888", (56, 0, 68)
        fill_e, fill_c = 165, "#D8F2CE"
        vol_c, vol_d = "#FFEAB5", 0.011
        lift, gamma, gain = (0.96, 0.99, 1.02, 1.0), (1.04, 1.02, 0.99, 1.0), (1.10, 1.03, 0.92, 1.0)
        mist_c, mist_k = "#D2E4B8", 0.25
        debu_c, debu_k = "#FFEFA8", 4.6

    TANAH = bahan_tanah_serasah("tanah-serasah-amz", 0.22)
    BATU = bahan("batu-lumut", "#4F5A46", 0.84, "#3A4435", 10.0, 0.32, ao=0.60, kasar_var=0.22, lumut_atas="#3F6122")
    LOG = bahan("kayu-tumbang", "#44301E", 0.88, "#2C1E12", 12.0, 0.38, ao=0.64, kasar_var=0.22, lumut_atas="#3F6122")

    kotak((0, 9.0, -0.05), (60, 52, 0.1), TANAH, tumpul=0)  # top = 0.00
    probe_pantul_planar("refl-amz", (0.0, 2.0, 0.018), (10.0, 12.0, 1.0), 0.40)

    for bx, by, br, sc in ((-2.4, 2.2, 0.28, (1.3, 1.0, 0.62)), (2.5, 2.0, 0.32, (1.4, 1.05, 0.65)),
                           (-3.1, 4.8, 0.42, (1.5, 1.1, 0.7)), (3.3, 4.4, 0.36, (1.3, 1.0, 0.62)),
                           (-1.9, 5.9, 0.26, (1.2, 1.0, 0.58)), (2.1, 6.3, 0.30, (1.3, 1.0, 0.65))):
        bola((bx, by, br * 0.32), br, BATU, sc, seg=14)
    tabung((-3.6, 3.0, 0.16), (-1.95, 3.95, 0.14), 0.17, LOG, None, 12, 0.06, r2=0.14)
    tabung((2.2, 3.4, 0.15), (3.8, 4.6, 0.18), 0.16, LOG, None, 12, 0.06, r2=0.13)
    tabung((-2.8, 6.8, 0.18), (-0.9, 7.6, 0.15), 0.19, LOG, None, 12, 0.06, r2=0.14)

    me_semak = buat_mesh_semak_rimba()
    me_pakis = buat_mesh_pakis_detail()
    me_hel = buat_mesh_heliconia_detail()
    me_mahk = buat_mesh_mahkota_rimba()
    me_sulur = buat_mesh_sulur_daun()

    pohon_data = [
        (-3.6, 3.5, 1.02, 1), (3.8, 3.8, 1.08, 2), (-5.8, 7.8, 1.20, 3),
        (0.2, 10.6, 1.26, 4), (5.9, 8.2, 1.15, 5), (-2.8, 12.6, 1.22, 6),
        (3.4, 13.0, 1.20, 7), (-4.5, 16.0, 1.28, 8), (1.8, 16.5, 1.24, 9),
    ]
    for px, py, sc, bn in pohon_data:
        pohon_banir((px, py, 0.0), sc, bn, me_mahkota=me_mahk, me_sulur=me_sulur)

    BARK_BG = bahan("bark-bg-amz", "#3A2F24", 0.90, ao=0.55, kasar_var=0.18, lumut_atas="#355220")
    rng_bg = random.Random(502)
    for bi in range(16):
        bx = -8.5 + bi * 1.15 + rng_bg.uniform(-0.3, 0.3)
        by = rng_bg.uniform(7.5, 17.5)
        br = rng_bg.uniform(0.14, 0.28)
        tabung((bx, by, 0.0), (bx + rng_bg.uniform(-0.2, 0.2), by, 10.8), br, BARK_BG, None, 8, 0, r2=br * 0.72)

    rng_k = random.Random(509)
    for ki in range(24):
        if ki < 4:
            kx = (-3.0, -1.9, 1.9, 3.0)[ki]
            ky = rng_k.uniform(0.8, 2.2)
            kz = rng_k.uniform(4.7, 5.8)
            sc = rng_k.uniform(0.95, 1.18)
        else:
            kx = rng_k.uniform(-8.0, 8.0)
            ky = rng_k.uniform(3.2, 16.5)
            kz = rng_k.uniform(5.2, 7.6)
            sc = rng_k.uniform(1.12, 1.62)
        taruh_inst(f"mka_{ki}", me_mahk, (kx, ky, kz), rng_k.uniform(0, 360), (sc, sc, sc * 0.85))

    for i, (fx, fy, sc, rz) in enumerate((
        (-2.25, -1.75, 1.18, 22), (-1.92, -0.95, 1.02, 65), (-2.65, -0.80, 1.28, -15),
        (2.20, -1.80, 1.15, -24), (1.92, -1.00, 1.00, -60), (2.68, -0.85, 1.24, 18),
    )):
        taruh_inst(f"pkf_{i}", me_pakis, (fx, fy, 0.0), rz, (sc, sc, sc))

    hel_pos = [
        (-2.15, 1.20, 1.02, 18), (2.10, 1.35, 1.00, -24), (-3.15, 2.25, 1.15, 42), (3.05, 2.40, 1.12, -38),
        (-2.55, 4.10, 1.22, 12), (2.55, 4.35, 1.18, -15), (-4.10, 4.80, 1.25, 55), (4.05, 5.10, 1.20, -48),
        (-1.55, 6.20, 1.28, 8), (1.65, 6.60, 1.24, -12), (-3.45, 7.60, 1.30, 34), (3.55, 7.80, 1.28, -28),
    ]
    for i, (hx_, hy_, sc, rz) in enumerate(hel_pos):
        taruh_inst(f"hld_{i}", me_hel, (hx_, hy_, 0.0), rz, (sc, sc, sc))

    rng_s = random.Random(612)
    idx_s = 0
    for sx in (-6.2, -4.6, -3.2, -2.25, 2.25, 3.2, 4.6, 6.2):
        for sy in (0.4, 2.1, 3.9, 5.8):
            sc = rng_s.uniform(0.95, 1.38)
            me_use = me_semak if (idx_s % 3 != 0) else me_pakis
            taruh_inst(f"smk_{idx_s}", me_use, (sx + rng_s.uniform(-0.28, 0.28), sy + rng_s.uniform(-0.32, 0.32), 0.0), rng_s.uniform(0, 360), (sc, sc, sc))
            idx_s += 1
    for bx in (-2.8, -1.4, 0.0, 1.4, 2.8, -4.2, 4.2, -0.7, 0.9):
        by = rng_s.uniform(3.9, 8.8)
        sc = rng_s.uniform(1.12, 1.52)
        taruh_inst(f"smb_{idx_s}", me_semak, (bx, by, 0.0), rng_s.uniform(0, 360), (sc, sc, sc))
        idx_s += 1

    rumput_depan_dof((-1.25, -4.2, 0.0), 1.35, 81)
    rumput_depan_dof((1.30, -4.0, 0.0), 1.28, 82)
    rumput_depan_dof((-0.25, -4.6, 0.0), 1.10, 83)

    matahari(e_sun, c_sun, ang_sun, 1.6)
    lampu((-2.2, -3.8, 2.8), (0.2, 0.8, 1.2), fill_e, 4.0, fill_c)
    kabut_volumetrik(vol_c, rapat=vol_d, anisotropi=0.72, akhir=26.0, kotak_=((-14.0, -3.5, 0.05), (14.0, 19.0, 10.5)), bayangan=True)
    debu = partikel_debu(48 if mode == "malam" else 55, ((-4.5, 4.5), (-2.0, 9.0), (0.35, 4.5)), debu_c, debu_k, 0.022 if mode == "malam" else 0.018, benih=23)
    pasang_atmosfer(
        kuat_bloom=0.38 if mode == "malam" else 0.34, batas=1.05, ukuran=0.48,
        lift=lift, gamma=gamma, gain=gain,
        mist_mulai=8.0 if mode in ("malam", "mendung") else 9.0, mist_dalam=25.0, mist_warna=mist_c, mist_kuat=mist_k,
    )
    return debu

"""Modul properti lingkungan & arsitektur 3D HD (Blender 5.2 EEVEE, standar v5).

Menyediakan aset properti siap pakai untuk plaza, panggung, kota, dan papan layar 2x HD:
- `bahan_emisi_hd`, `bidang_cetak_hd`, `silinder_uv`, `bahan_hazard_silinder`
- `pot_tanaman_terakota` (pot bevel + tanah + semak HD)
- `gedung_hd` (dinding bertekstur, lis lantai, shutter biru, balkon besi tempa, atap genteng)
- `truss_panggung_x` (kolom & balok X-brace baja + opsi 4 lampu par-can)
- `panel_generator_hd` (kabinet kontrol ber-bezel, LED bar, e-stop berbingkai, kenop, kisi, kabel daya)
- `stanchion_pembatas` (tiang emas + tali menggantung)
- `bendera_segitiga_berangin` (terhubung ke `SistemAngin`)
"""
import math
import os
import bpy
import bmesh


def bahan_emisi_hd(dasar_mod, dir_spr, nama, berkas, kuat=0.96, transparan=False):
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(dir_spr, berkas), check_existing=True)
    img.alpha_mode = "STRAIGHT"
    tex.image = img
    tex.extension = "CLIP"
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = kuat
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    if transparan:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(tex.outputs["Alpha"], mx.inputs["Fac"])
        nt.links.new(tr.outputs["BSDF"], mx.inputs[1])
        nt.links.new(em.outputs["Emission"], mx.inputs[2])
        nt.links.new(mx.outputs["Shader"], out.inputs["Surface"])
        m.surface_render_method = "BLENDED"
    else:
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m


def bidang_cetak_hd(dasar_mod, dir_spr, nama, berkas, w, h, p=(0, 0, 0), rot=(0, 0, 0), nyala=0.96, transparan=False, induk=None):
    m = bahan_emisi_hd(dasar_mod, dir_spr, f"em_hd_{nama}", berkas, nyala, transparan)
    hw, hh = w * 0.5, h * 0.5
    bm = bmesh.new()
    vs = [bm.verts.new((-hw, 0, -hh)), bm.verts.new((hw, 0, -hh)), bm.verts.new((hw, 0, hh)), bm.verts.new((-hw, 0, hh))]
    f = bm.faces.new(vs)
    uv = bm.loops.layers.uv.new("UVMap")
    for lp, co in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uv].uv = co
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    o = dasar_mod.taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    o.location = p
    o.rotation_euler = [math.radians(a) for a in rot]
    return o


def silinder_uv(dasar_mod, nama, r, z0, z1, seg, mat, induk=None):
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    vb, vt = [], []
    for i in range(seg + 1):
        a = (2.0 * math.pi * i) / seg
        vb.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z0)))
        vt.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z1)))
    for i in range(seg):
        f = bm.faces.new((vb[i], vb[i + 1], vt[i + 1], vt[i]))
        f.smooth = True
        u0, u1 = i / seg, (i + 1) / seg
        for lp, co in zip(f.loops, ((u0, 0.0), (u1, 0.0), (u1, 1.0), (u0, 1.0))):
            lp[uv].uv = co
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = dasar_mod.taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    return o


def bahan_hazard_silinder(dasar_mod, dir_bot, nama="hazard-hd", ulang_x=4.0):
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(dir_bot, "kapsul_hazard_hd.png"), check_existing=True)
    tex.image = img
    tex.extension = "REPEAT"
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (ulang_x, 1.0, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = 0.36
    b.inputs["Metallic"].default_value = 0.25
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.38
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def pot_tanaman_terakota(dasar_mod, rig_mod, lok, me_semak, skala=1.0, idx=0):
    CLAY = dasar_mod.bahan("pot-terakota-hd", "#B85C3A", 0.68, "#8F4026", 14.0, 0.18, ao=0.52, kasar_var=0.16)
    TANAH = dasar_mod.bahan("pot-tanah-hd", "#382618", 0.92, "#24180F", 18.0, 0.28, ao=0.55)
    g = dasar_mod.kosong(f"pot_tmn_{idx}", None, lok)
    g.scale = (skala, skala, skala)
    dasar_mod.tabung((0, 0, 0.0), (0, 0, 0.46), 0.24, CLAY, g, 18, 0.01, r2=0.33)
    dasar_mod.tabung((0, 0, 0.43), (0, 0, 0.52), 0.36, CLAY, g, 18, 0.012, r2=0.35)
    dasar_mod.tabung((0, 0, 0.44), (0, 0, 0.48), 0.31, TANAH, g, 14, 0)
    o_sm = rig_mod.taruh_inst(f"pot_sm_{idx}", me_semak, (0.0, 0.0, 0.44), idx * 67, (0.58, 0.58, 0.56), induk=g)
    return g, o_sm


def gedung_hd(dasar_mod, lok, w, d, h, lantai, warna_dinding, warna_aksen, benih=1):
    """Gedung latar detail ala @GarisPustaka: dinding bertekstur, lis lantai, shutter biru, balkon besi, & atap genteng."""
    g = dasar_mod.kosong(f"gd_hd_{benih}", None, lok)
    DW = dasar_mod.bahan(f"gd_w_{benih}", warna_dinding, 0.78, "#C7C0B4", 9.0, 0.18, ao=0.52, kasar_var=0.16)
    AK = dasar_mod.bahan(f"gd_a_{benih}", warna_aksen, 0.58, "#1F4470", 12.0, 0.12, Coat_Weight=0.22, ao=0.45, kasar_var=0.14)
    KACA = dasar_mod.bahan(f"gd_k_{benih}", "#23496B", 0.10, "#142B42", 8.0, 0.03, Metallic=0.35, Coat_Weight=0.92, ao=0.25)
    ATAP = dasar_mod.bahan(f"gd_at_{benih}", "#A84A2E", 0.68, "#7D321D", 14.0, 0.24, ao=0.50, kasar_var=0.16)
    BESI = dasar_mod.bahan("gd-besi-blk", "#28303A", 0.42, Metallic=0.82, ao=0.40)

    dasar_mod.kotak((0, 0, h * 0.5), (w, d, h), DW, induk=g, tumpul=0.02)
    for lt in range(1, lantai + 1):
        zz = (h / lantai) * lt
        dasar_mod.kotak((0, -d * 0.5 - 0.08, zz), (w + 0.24, 0.22, 0.18), DW, induk=g, tumpul=0.01)
    dasar_mod.kotak((0, 0, h + 0.28), (w + 0.45, d + 0.45, 0.52), ATAP, induk=g, tumpul=0.02)

    n_kol = max(2, int(w // 1.75))
    for lt in range(lantai):
        zz = (lt + 0.52) * (h / lantai)
        for ik in range(n_kol):
            xx = -w * 0.34 + (w * 0.68 / max(1, n_kol - 1)) * ik
            dasar_mod.kotak((xx, -d * 0.5 - 0.02, zz), (0.98, 0.08, 1.38), KACA, induk=g, tumpul=0)
            dasar_mod.kotak((xx - 0.58, -d * 0.5 - 0.05, zz), (0.28, 0.06, 1.42), AK, induk=g, tumpul=0.01)
            dasar_mod.kotak((xx + 0.58, -d * 0.5 - 0.05, zz), (0.28, 0.06, 1.42), AK, induk=g, tumpul=0.01)
            dasar_mod.kotak((xx, -d * 0.5 - 0.12, zz - 0.72), (1.42, 0.24, 0.08), DW, induk=g, tumpul=0.01)
            if lt >= 1 and ik % 2 == 0:
                dasar_mod.kotak((xx, -d * 0.5 - 0.22, zz - 0.28), (1.36, 0.04, 0.04), BESI, induk=g, tumpul=0)
                for rx in (-0.56, -0.28, 0.0, 0.28, 0.56):
                    dasar_mod.kotak((xx + rx, -d * 0.5 - 0.22, zz - 0.50), (0.03, 0.03, 0.44), BESI, induk=g, tumpul=0)
    return g


def truss_panggung_x(dasar_mod, x_kiri=-3.1, x_kanan=3.1, y=2.85, z_bawah=-0.55, z_atas=5.12, lampu_sorot=True):
    """Struktur truss panggung baja diagonal X-brace + opsi 4 lampu sorot par-can."""
    STEEL = dasar_mod.bahan("truss-steel-hd", "#BECAD6", 0.24, Metallic=0.88, ao=0.38, kasar_var=0.10)
    DARK_M = dasar_mod.bahan("truss-dark-hd", "#222933", 0.36, Metallic=0.78, ao=0.46)
    CYAN_LED = dasar_mod.bahan_nyala("truss-cyan-led", "#00E5FF", 4.5)
    PUTIH = dasar_mod.bahan_nyala("truss-putih-led", "#F8FCFF", 1.08, 0.84)

    for sx in (x_kiri, x_kanan):
        ox = sx + (0.30 if sx < 0 else -0.30)
        dasar_mod.tabung((sx, y, z_bawah), (sx, y, z_atas + 0.08), 0.085, STEEL, None, 10, 0)
        dasar_mod.tabung((ox, y, z_bawah), (ox, y, z_atas + 0.08), 0.065, STEEL, None, 10, 0)
        n_seg = max(4, int((z_atas - z_bawah) / 0.70))
        dz = (z_atas - z_bawah - 0.10) / n_seg
        for zi in range(n_seg):
            z0 = z_bawah + 0.10 + zi * dz
            z1 = z0 + dz
            dasar_mod.tabung((sx, y, z0), (ox, y, z1), 0.022, STEEL, None, 6, 0)
            dasar_mod.tabung((ox, y, z0), (sx, y, z1), 0.022, STEEL, None, 6, 0)

    dasar_mod.tabung((x_kiri - 0.15, y, z_atas), (x_kanan + 0.15, y, z_atas), 0.09, STEEL, None, 10, 0)
    dasar_mod.tabung((x_kiri - 0.15, y, z_atas - 0.28), (x_kanan + 0.15, y, z_atas - 0.28), 0.065, STEEL, None, 10, 0)
    n_bx = max(6, int((x_kanan - x_kiri) / 0.60))
    dx = (x_kanan - x_kiri - 0.20) / n_bx
    for xi in range(n_bx):
        x0 = x_kiri + 0.10 + xi * dx
        x1 = x0 + dx
        dasar_mod.tabung((x0, y, z_atas - 0.28), (x1, y, z_atas), 0.020, STEEL, None, 6, 0)
        dasar_mod.tabung((x1, y, z_atas - 0.28), (x0, y, z_atas), 0.020, STEEL, None, 6, 0)

    if lampu_sorot:
        for lx in (-2.2, -0.9, 0.9, 2.2):
            dasar_mod.tabung((lx, y - 0.13, z_atas - 0.34), (lx, y - 0.37, z_atas - 0.54), 0.09, DARK_M, None, 12, 0.01, r2=0.115)
            lns = dasar_mod.bola((lx, y - 0.37, z_atas - 0.54), 0.085, CYAN_LED if abs(lx) > 1.5 else PUTIH, (1, 1, 0.3), seg=10)
            lns.visible_shadow = False


def panel_generator_hd(dasar_mod, lok=(-2.25, 2.15, 0.42), target_kabel=None):
    """Box generator/panel kontrol panggung dengan bezel logam, LED bar, e-stop, kenop, kisi, & kabel daya."""
    bx, by, bz = lok
    STEEL = dasar_mod.bahan("gen-steel-hd", "#BECAD6", 0.24, Metallic=0.88, ao=0.38, kasar_var=0.10)
    DARK_M = dasar_mod.bahan("gen-dark-hd", "#222933", 0.36, Metallic=0.78, ao=0.46)
    GOLD = dasar_mod.bahan("gen-gold-hd", "#ECBA2A", 0.26, Metallic=0.42, ao=0.32, kasar_var=0.10)
    KABEL = dasar_mod.bahan("gen-kabel-hd", "#181C22", 0.52, ao=0.40)
    CYAN_LED = dasar_mod.bahan_nyala("gen-cyan-hd", "#00E5FF", 4.5)
    RED_LED = dasar_mod.bahan_nyala("gen-red-hd", "#FF3B30", 4.2)

    g = dasar_mod.kosong("panel_gen_hd", None, lok)
    dasar_mod.kotak((0, 0, 0), (0.86, 0.56, 0.84), DARK_M, induk=g, tumpul=0.02)
    dasar_mod.kotak((0, -0.28, 0.14), (0.68, 0.03, 0.27), STEEL, induk=g, tumpul=0.008)
    dasar_mod.kotak((0, -0.295, 0.14), (0.60, 0.02, 0.20), CYAN_LED, induk=g, tumpul=0)
    for dx in (-0.22, 0.0, 0.22):
        dasar_mod.kotak((dx, -0.305, 0.32), (0.14, 0.02, 0.03), GOLD if dx == 0.0 else CYAN_LED, induk=g, tumpul=0)
    dasar_mod.kotak((0.23, -0.29, -0.15), (0.14, 0.03, 0.14), STEEL, induk=g, tumpul=0.006)
    dasar_mod.bola((0.23, -0.315, -0.15), 0.044, RED_LED, (1.0, 0.65, 1.0), induk=g, seg=12)
    for kx in (-0.17, -0.01):
        dasar_mod.tabung((kx, -0.28, -0.08), (kx, -0.32, -0.08), 0.028, STEEL, g, 10, 0)
    for vy in (-0.26, -0.20, -0.14):
        dasar_mod.kotak((-0.15, -0.295, vy), (0.30, 0.025, 0.022), STEEL, induk=g, tumpul=0)

    cables = []
    if target_kabel is not None:
        tx, ty, tz = target_kabel
        cables.append(dasar_mod.tali([(bx + 0.43, by - 0.07, bz - 0.28), (bx + 0.80, by - 0.17, 0.03), (tx - 0.30, ty + 0.07, 0.03), (tx, ty, tz)], 0.028, KABEL))
        cables.append(dasar_mod.tali([(bx + 0.43, by + 0.07, bz - 0.32), (bx + 0.87, by + 0.01, 0.03), (tx - 0.27, ty + 0.24, 0.03), (tx + 0.06, ty + 0.10, tz - 0.02)], 0.022, GOLD))
    return g, cables


def stanchion_pembatas(dasar_mod, daftar_x=(-3.6, -1.8, 0.0, 1.8, 3.6), y=-2.55, z_lantai=-0.55):
    GOLD = dasar_mod.bahan("stanchion-gold-hd", "#ECBA2A", 0.26, Metallic=0.42, ao=0.32, kasar_var=0.10)
    posts = []
    for i, sx in enumerate(daftar_x):
        g = dasar_mod.kosong(f"stanchion_{i}", None, (sx, y, z_lantai))
        dasar_mod.tabung((0, 0, 0.0), (0, 0, 0.83), 0.032, GOLD, g, 10, 0)
        dasar_mod.bola((0, 0, 0.85), 0.052, GOLD, induk=g, seg=10)
        posts.append((g, (sx, y, z_lantai), (1.0, 1.0, 1.0)))
    ropes = []
    for x1, x2 in zip(daftar_x, daftar_x[1:]):
        ropes.append(dasar_mod.tali([(x1, y, z_lantai + 0.75), ((x1 + x2) * 0.5, y, z_lantai + 0.57), (x2, y, z_lantai + 0.75)], 0.018, GOLD))
    return posts, ropes


def bendera_segitiga_berangin(dasar_mod, angin, p1, p2, jumlah=12):
    warna = ("#FFD23F", "#E8403A", "#1E96EC", "#28C46E")
    mats = [dasar_mod.bahan(f"bnd-hd-{i}", w, 0.54, ao=0.20, kasar_var=0.12) for i, w in enumerate(warna)]
    TALI_M = dasar_mod.bahan("tali-bnd-hd", "#2A3240", 0.65)
    p1v, p2v = dasar_mod.V(p1), dasar_mod.V(p2)
    pts = []
    for i in range(jumlah + 1):
        u = i / jumlah
        pt = p1v.lerp(p2v, u)
        pt.z -= 0.28 * math.sin(u * math.pi)
        pts.append(pt)
    dasar_mod.tali([tuple(p) for p in pts], 0.014, TALI_M)
    for i in range(jumlah):
        a, b = pts[i], pts[i + 1]
        mid = (a + b) * 0.5
        piv = dasar_mod.kosong(f"pen_piv_{i}", None, tuple(mid))
        bm = bmesh.new()
        v1 = bm.verts.new(tuple(a.lerp(b, 0.10) - mid))
        v2 = bm.verts.new(tuple(a.lerp(b, 0.90) - mid))
        v3 = bm.verts.new((0.0, 0.0, -0.34))
        bm.faces.new((v1, v2, v3))
        dasar_mod.dari_bm(f"pennant_hd_{i}", bm, mats[i % len(mats)], induk=piv, mulus=False)
        angin.daftar_bendera(piv, kuat=1.0, fase=i * 0.42)

"""Rig 2D-in-3D v2: Turnaround 3 sudut (depan, samping, belakang), pakaian bermotif,
pivot sendi penuh (halus 30 fps), + helper instancing skala massal & latar kampung hidup 5-lapis.
"""
import os, math, random
import bpy, bmesh
from mathutils import Euler, Vector
import dasar
from dasar import *

SPR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sprites")
SKALA_PX = 0.001875  # skala dewasa seragam (~1,65 m)


def bahan_sprite(nama, berkas, nyala=0.22, transparan=True):
    if nama in dasar._BAHAN:
        return dasar._BAHAN[nama]
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(SPR, berkas), check_existing=True)
    img.alpha_mode = "STRAIGHT"
    tex.image = img
    tex.extension = "CLIP"
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = 0.88
    b.inputs["Specular IOR Level"].default_value = 0.06
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    if nyala > 0:
        b.inputs["Emission Strength"].default_value = nyala
        nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
    if transparan:
        nt.links.new(tex.outputs["Alpha"], b.inputs["Alpha"])
        m.surface_render_method = "BLENDED"
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    dasar._BAHAN[nama] = m
    return m


def bahan_emisi_murni(nama, berkas, kuat=1.05):
    """Papan/surat/layar yang warnanya tetap tajam dan tidak pudar terkena lampu warna (merah/biru)."""
    if nama in dasar._BAHAN:
        return dasar._BAHAN[nama]
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(SPR, berkas), check_existing=True)
    tex.image = img
    tex.extension = "CLIP"
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = kuat
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    dasar._BAHAN[nama] = m
    return m


def bidang_pivot(nama, w_px, h_px, piv_x, piv_y, m, induk=None, lok=(0, 0, 0), skala_px=SKALA_PX):
    x0 = -piv_x * skala_px
    x1 = (w_px - piv_x) * skala_px
    z0 = -(h_px - piv_y) * skala_px
    z1 = piv_y * skala_px
    bm = bmesh.new()
    v1 = bm.verts.new((x0, 0, z0))
    v2 = bm.verts.new((x1, 0, z0))
    v3 = bm.verts.new((x1, 0, z1))
    v4 = bm.verts.new((x0, 0, z1))
    f = bm.faces.new((v1, v2, v3, v4))
    uv = bm.loops.layers.uv.new("UVMap")
    for loop, co in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        loop[uv].uv = co
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    o = taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    o.location = lok
    return o


class Tokoh2D:
    """Karakter 2D bold-outline dengan pivot sendi + dukungan 3 sudut (depan, samping, belakang)."""

    HIP_Z = (398 - 24) * SKALA_PX  # 0.70125 m — sol sepatu tepat menapak lantai z=0!

    def __init__(self, nama="hero", jenis="hero", alas="sepatu", prop_r=None, prop_l=None, skala=1.0, nyala=0.20):
        self.nama = nama
        self.jenis = jenis
        self.skala = skala
        self.akar = kosong(f"{nama}_akar")
        self.akar.scale = (skala, skala, skala)

        mb = bahan_nyala(f"{nama}_bay", "#0B0E14", 0.0, 0.30)
        self.bay = bola((0, 0, 0.004), 0.30, mb, (1.15, 0.48, 0.01), induk=self.akar, seg=18)

        self.pinggul = kosong(f"{nama}_pinggul", self.akar, (0, 0, self.HIP_Z))

        # Kaki depan & kaki belakang (tumit)
        k_dep = f"hero_kaki_{alas}.png" if jenis == "hero" else "warga_kaki.png"
        mk_d = bahan_sprite(f"m_{k_dep}", k_dep, nyala)
        self.kaki_r = kosong(f"{nama}_kr_piv", self.pinggul, (-0.078, 0.009, 0.0))
        self.kaki_l = kosong(f"{nama}_kl_piv", self.pinggul, (0.078, 0.009, 0.0))
        self.kr_dep = bidang_pivot(f"{nama}_kr_d", 150, 416, 75, 24, mk_d, self.kaki_r)
        self.kl_dep = bidang_pivot(f"{nama}_kl_d", 150, 416, 75, 24, mk_d, self.kaki_l)
        if jenis == "hero":
            k_bel = f"hero_kaki_belakang_{alas}.png"
            mk_b = bahan_sprite(f"m_{k_bel}", k_bel, nyala)
            self.kr_bel = bidang_pivot(f"{nama}_kr_b", 150, 416, 75, 24, mk_b, self.kaki_r)
            self.kl_bel = bidang_pivot(f"{nama}_kl_b", 150, 416, 75, 24, mk_b, self.kaki_l)
        else:
            self.kr_bel = self.kl_bel = None

        # Badan (depan, samping, belakang untuk hero; depan untuk warga)
        self.tubuh = kosong(f"{nama}_tubuh", self.pinggul, (0, 0, 0))
        self.badan = {}
        if jenis == "hero":
            self.badan["depan"] = bidang_pivot(f"{nama}_bd_d", 320, 340, 160, 268, bahan_sprite("m_hbd_d", "hero_badan_depan.png", nyala), self.tubuh)
            self.badan["samping"] = bidang_pivot(f"{nama}_bd_s", 300, 340, 150, 268, bahan_sprite("m_hbd_s", "hero_badan_samping.png", nyala), self.tubuh)
            self.badan["belakang"] = bidang_pivot(f"{nama}_bd_b", 320, 340, 160, 268, bahan_sprite("m_hbd_b", "hero_badan_belakang.png", nyala), self.tubuh)
        else:
            m = bahan_sprite(f"m_{jenis}_bd", f"{jenis}_badan.png", nyala)
            self.badan["depan"] = bidang_pivot(f"{nama}_bd_d", 320, 340, 160, 268, m, self.tubuh)

        # Bahu & lengan bermotif
        la_file = "hero_lengan_atas.png" if jenis == "hero" else f"{jenis}_lengan_atas.png"
        lb_file = "hero_lengan_bawah.png" if jenis == "hero" else "warga_lengan_bawah.png"
        mla = bahan_sprite(f"m_{la_file}", la_file, nyala)
        mlb = bahan_sprite(f"m_{lb_file}", lb_file, nyala)
        p_siku = (128 - 28) * SKALA_PX
        p_tangan = (134 - 26) * SKALA_PX

        self.bahu_r = kosong(f"{nama}_bahu_r", self.tubuh, (-0.162, -0.009, 0.342))
        bidang_pivot(f"{nama}_lar", 96, 156, 48, 28, mla, self.bahu_r)
        self.siku_r = kosong(f"{nama}_siku_r", self.bahu_r, (0, -0.002, -p_siku))
        bidang_pivot(f"{nama}_lbr", 96, 168, 48, 26, mlb, self.siku_r)
        self.tangan_r = kosong(f"{nama}_tangan_r", self.siku_r, (0, -0.006, -p_tangan))

        self.bahu_l = kosong(f"{nama}_bahu_l", self.tubuh, (0.162, 0.006, 0.342))
        bidang_pivot(f"{nama}_lal", 96, 156, 48, 28, mla, self.bahu_l)
        self.siku_l = kosong(f"{nama}_siku_l", self.bahu_l, (0, -0.002, -p_siku))
        bidang_pivot(f"{nama}_lbl", 96, 168, 48, 26, mlb, self.siku_l)
        self.tangan_l = kosong(f"{nama}_tangan_l", self.siku_l, (0, -0.006, -p_tangan))

        self.prop_r = self._pasang_prop(prop_r, self.tangan_r, "pr") if prop_r else None
        self.prop_l = self._pasang_prop(prop_l, self.tangan_l, "pl") if prop_l else None

        # Kepala multi-sudut & multi-ekspresi
        self.leher = kosong(f"{nama}_leher", self.tubuh, (0, -0.005, 0.435))
        self.kepala = {}
        if jenis == "hero":
            for mode in ("senyum", "kaget", "panik", "mikir", "senang", "kedip"):
                self.kepala[("depan", mode)] = bidang_pivot(f"{nama}_kd_{mode}", 360, 320, 180, 290, bahan_sprite(f"m_hkd_{mode}", f"hero_kepala_{mode}.png", nyala), self.leher)
            for mode in ("senyum", "panik", "senang"):
                self.kepala[("samping", mode)] = bidang_pivot(f"{nama}_ks_{mode}", 360, 320, 180, 290, bahan_sprite(f"m_hks_{mode}", f"hero_kepala_samping_{mode}.png", nyala), self.leher)
            self.kepala[("belakang", "diam")] = bidang_pivot(f"{nama}_kb", 360, 320, 180, 290, bahan_sprite("m_hkb", "hero_kepala_belakang.png", nyala), self.leher)
        else:
            for mode in ("senang", "kedip"):
                f = f"{jenis}_kepala_{mode}.png"
                self.kepala[("depan", mode)] = bidang_pivot(f"{nama}_kd_{mode}", 360, 320, 180, 290, bahan_sprite(f"m_{f}", f, nyala), self.leher)

    def _pasang_prop(self, spec, induk, tag):
        kunci_p, sc = (spec, 1.0) if isinstance(spec, str) else spec
        ukuran = {
            "surat": ("prop_surat.png", 240, 170, 120, 85, 0.00145),
            "hp": ("prop_hp.png", 130, 220, 65, 110, 0.00125),
            "bakso": ("prop_bakso.png", 220, 170, 110, 118, 0.00165),
            "uang20k": ("prop_uang20k.png", 240, 124, 120, 62, 0.00130),
            "kopi": ("prop_kopi.png", 160, 180, 80, 108, 0.00128),
            "surat_robek": ("prop_surat_robek.png", 240, 170, 120, 85, 0.00145),
        }[kunci_p]
        fname, w, h, px, py, s_px = ukuran
        return bidang_pivot(f"{self.nama}_{tag}_{kunci_p}", w, h, px, py, bahan_sprite(f"m_{fname}", fname, 0.28), induk, (0, -0.016, 0), s_px * sc)

    def atur(self, lok=(0, 0, 0), arah=0, hadapan="depan", balik_x=False, ekspresi="senyum", kedip=False,
             bahu_r=14, siku_r=12, bahu_l=-14, siku_l=-12,
             kaki_l=3, kaki_r=-3, kepala=0, napas=0.0, condong=0.0,
             rot_prop_r=0.0, rot_prop_l=0.0):
        self.akar.location = lok
        sx = -self.skala if balik_x else self.skala
        self.akar.scale = (sx, self.skala, self.skala)
        self.akar.rotation_euler = (0, 0, math.radians(arah))
        self.tubuh.location = (0, 0, napas)
        self.tubuh.rotation_euler = (0, math.radians(condong), 0)
        self.kaki_r.rotation_euler = (0, math.radians(kaki_r), 0)
        self.kaki_l.rotation_euler = (0, math.radians(kaki_l), 0)

        # Atur kedalaman lapis lengan sesuai sudut (depan / samping / belakang)
        h_eff = hadapan if hadapan in self.badan else "depan"
        if h_eff == "belakang":
            self.bahu_r.location = (-0.162, 0.006, 0.342)
            self.bahu_l.location = (0.162, 0.006, 0.342)
            self.leher.location = (0, -0.005, 0.435)
        elif h_eff == "samping":
            self.bahu_r.location = (-0.04, -0.011, 0.342)
            self.bahu_l.location = (0.05, 0.011, 0.342)
            self.leher.location = (0.01, -0.005, 0.435)
        else:
            self.bahu_r.location = (-0.162, -0.009, 0.342)
            self.bahu_l.location = (0.162, 0.006, 0.342)
            self.leher.location = (0, -0.005, 0.435)

        self.bahu_r.rotation_euler = (0, math.radians(bahu_r), 0)
        self.siku_r.rotation_euler = (0, math.radians(siku_r), 0)
        self.bahu_l.rotation_euler = (0, math.radians(bahu_l), 0)
        self.siku_l.rotation_euler = (0, math.radians(siku_l), 0)
        self.leher.rotation_euler = (0, math.radians(kepala), 0)
        if self.prop_r:
            self.prop_r.rotation_euler = (0, math.radians(-(bahu_r + siku_r) + rot_prop_r), 0)
            self.prop_r.hide_render = (h_eff == "belakang")
        if self.prop_l:
            self.prop_l.rotation_euler = (0, math.radians(-(bahu_l + siku_l) + rot_prop_l), 0)
            self.prop_l.hide_render = (h_eff == "belakang")

        for k, o in self.badan.items():
            o.hide_render = o.hide_viewport = (k != h_eff)

        is_bel = (h_eff == "belakang" and self.kr_bel is not None)
        self.kr_dep.hide_render = self.kl_dep.hide_render = is_bel
        if self.kr_bel:
            self.kr_bel.hide_render = self.kl_bel.hide_render = (not is_bel)

        if h_eff == "belakang":
            key_kep = ("belakang", "diam")
        elif h_eff == "samping":
            m_s = ekspresi if ("samping", ekspresi) in self.kepala else ("panik" if ekspresi in ("kaget", "panik") else "senyum")
            key_kep = ("samping", m_s)
        else:
            m_d = "kedip" if (kedip and ("depan", "kedip") in self.kepala) else (ekspresi if ("depan", ekspresi) in self.kepala else "senyum")
            key_kep = ("depan", m_d)
            if key_kep not in self.kepala:
                key_kep = next(iter(self.kepala))

        for k, o in self.kepala.items():
            o.hide_render = o.hide_viewport = (k != key_kep)


def ayun_jalan(t, freq=2.8, amp=26.0):
    s = math.sin(t * freq * 2 * math.pi)
    c = abs(math.cos(t * freq * math.pi))
    return dict(
        kaki_r=amp * s,
        kaki_l=-amp * s,
        bahu_r=-amp * 0.9 * s + 12,
        siku_r=28 + 10 * max(0, -s),
        bahu_l=amp * 0.9 * s - 12,
        siku_l=-28 - 10 * max(0, s),
        napas=0.024 * c,
    )


def ayun_bahu(t, t0, t1, a0, a1, d_naik=0.42, d_turun=0.42, goyang=6.0, freq=2.2):
    u = halus(t0, t0 + d_naik, t) * (1.0 - halus(t1 - d_turun, t1, t))
    w = goyang * math.sin((t - t0) * freq * 2 * math.pi) * u
    return a0 + (a1 - a0) * u + w


def kedip_otomatis(t, offset=0.0, jeda=2.9):
    f = (t + offset) % jeda
    return 1.15 < f < 1.28


# -------------------- HELPER INSTANCING SKALA MASSAL --------------------
def buat_mesh_palet_uang(nx=4, ny=3, nz=12, nama="mesh-palet-uang"):
    mu = bahan("uang-merah", "#C63D47", 0.54, "#9A2730", 16, 0.12, ao=0.52, ao_jarak=0.38)
    mp = bahan("uang-pita", "#F4EFE6", 0.65, ao=0.35)
    mk = bahan("palet-kayu", "#8B633B", 0.78, "#5A3D21", 12, 0.25, ao=0.55)
    rk = Rakit()
    bw, bd, bh, gap = 0.34, 0.18, 0.11, 0.014
    w_m, w_p, w_k = hx("#D14953"), hx("#F5F0E6"), hx("#996F44")

    def add(cx, cy, cz, sx, sy, sz, col, bm):
        hx_, hy_, hz_ = sx / 2, sy / 2, sz / 2
        pts = [(cx-hx_,cy-hy_,cz-hz_),(cx+hx_,cy-hy_,cz-hz_),(cx+hx_,cy+hy_,cz-hz_),(cx-hx_,cy+hy_,cz-hz_),
               (cx-hx_,cy-hy_,cz+hz_),(cx+hx_,cy-hy_,cz+hz_),(cx+hx_,cy+hy_,cz+hz_),(cx-hx_,cy+hy_,cz+hz_)]
        rk.tambah(pts, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], col, bm)

    # Palet kayu dasar
    pw, pd = nx * (bw + gap) + 0.08, ny * (bd + gap) + 0.08
    add(0, 0, 0.06, pw, pd, 0.12, w_k, 2)
    ox, oy = -(nx - 1) * (bw + gap) / 2, -(ny - 1) * (bd + gap) / 2
    for ix in range(nx):
        for iy in range(ny):
            for iz in range(nz):
                cx, cy, cz = ox + ix * (bw + gap), oy + iy * (bd + gap), 0.12 + (iz + 0.5) * bh
                add(cx, cy, cz, bw, bd, bh - 0.004, w_m, 0)
                add(cx, cy, cz, 0.068, bd + 0.008, bh + 0.002, w_p, 1)
    o, _ = rk.jadi(nama, [mu, mp, mk], mulus=False)
    me = o.data
    bpy.data.objects.remove(o, do_unlink=True)
    return me


def taruh_inst(nama, me, lok, rot_z=0.0, skala=(1, 1, 1), induk=None):
    o = taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    o.location = lok
    o.rotation_euler = (0, 0, math.radians(rot_z))
    o.scale = skala
    return o


def sebar_uang_lantai(jumlah=70, rentang=((-3.5, 3.5), (-1.5, 4.5)), benih=42):
    """Menyebar lembaran uang merah berserakan di lantai menggunakan 1 mesh ringan."""
    rng = random.Random(benih)
    mu = bahan("uang-cecer", "#D44B55", 0.58, ao=0.3)
    rk = Rakit()
    col = hx("#D44B55")
    for _ in range(jumlah):
        cx, cy = rng.uniform(*rentang[0]), rng.uniform(*rentang[1])
        a = rng.uniform(0, 2 * math.pi)
        cs, sn = math.cos(a), math.sin(a)
        cz = rng.uniform(0.006, 0.016)
        hw, hh = 0.085, 0.042
        pts = [(cx + dx*cs - dy*sn, cy + dx*sn + dy*cs, cz) for dx, dy in ((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh))]
        rk.tambah(pts, [(0, 1, 2, 3)], col, 0)
    o, _ = rk.jadi("uang-berserakan", [mu], mulus=False)
    return o


def buat_mesh_crowd(berkas, h_m=1.66, nyala=0.18):
    w_m = h_m * (380 / 720)
    bm = bmesh.new()
    v1 = bm.verts.new((-w_m / 2, 0, 0))
    v2 = bm.verts.new((w_m / 2, 0, 0))
    v3 = bm.verts.new((w_m / 2, 0, h_m))
    v4 = bm.verts.new((-w_m / 2, 0, h_m))
    f = bm.faces.new((v1, v2, v3, v4))
    uv = bm.loops.layers.uv.new("UVMap")
    for loop, co in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        loop[uv].uv = co
    me = bpy.data.meshes.new(f"me_{berkas}")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(bahan_sprite(f"m_{berkas}", berkas, nyala, True))
    return me


def sebar_kerumunan(daftar_xy, prefiks="crowd_bakso", benih=7, nyala=0.16):
    """Menyebar puluhan warga instanced bermotif warna-warni. Mengembalikan list (obj, base_z, ph)."""
    mes = [buat_mesh_crowd(f"{prefiks}_{i}.png", 1.66, nyala) for i in range(1, 5)]
    rng = random.Random(benih)
    out = []
    for i, (x, y, z, rz) in enumerate(daftar_xy):
        sc = rng.uniform(0.95, 1.04)
        o = taruh_inst(f"cr_{i}", mes[i % 4], (x, y, z), rz, (sc, sc, sc))
        out.append((o, z, rng.uniform(0, 6.28)))
    return out


# -------------------- PROPERTI LOKAL INDONESIA (ANTI-LATAR KOSONG) --------------------
def bidang_cetak(nama, berkas, w, h, p=(0, 0, 0), rot=(0, 0, 0), nyala=0.35, transparan=False, murni=False, induk=None):
    m = bahan_emisi_murni(f"em_{berkas}", berkas, nyala) if murni else bahan_sprite(f"m_{berkas}", berkas, nyala, transparan)
    o = bidang_pivot(nama, 1000, int(1000 * h / w), 500, int(500 * h / w), m, induk, p, w / 1000.0)
    o.rotation_euler = [math.radians(a) for a in rot]
    return o


def rumah_kampung(lok, rot_z=0.0, warna_tembok="#EADCC3", atap="#BA4B32", warung=False):
    g = kosong("rumah-kampung", None, lok)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    TW = bahan(f"tm_{warna_tembok}", warna_tembok, 0.85, "#CFC0A5", 6.0, 0.16, ao=0.6)
    AT = bahan(f"at_{atap}", atap, 0.72, "#8E3420", 12.0, 0.30, ao=0.55)
    KS = bahan("kusen-kmp", "#4E341F", 0.65, ao=0.5)
    KC = bahan("jendela-kmp", "#1D354D", 0.15, Coat_Weight=0.9)
    kotak((0, 0, 1.55), (4.2, 3.2, 3.1), TW, induk=g, tumpul=0.02)
    # Atap miring dua sisi terakota
    a1 = kotak((0, -0.95, 3.35), (4.7, 2.35, 0.14), AT, induk=g, tumpul=0.015)
    a1.rotation_euler = (math.radians(-24), 0, 0)
    a2 = kotak((0, 0.95, 3.35), (4.7, 2.35, 0.14), AT, induk=g, tumpul=0.015)
    a2.rotation_euler = (math.radians(24), 0, 0)
    # Pintu & jendela
    kotak((-0.9, -1.62, 1.05), (0.95, 0.08, 2.1), KS, induk=g, tumpul=0.01)
    kotak((0.9, -1.62, 1.55), (1.05, 0.08, 0.95), KC, induk=g, tumpul=0.01)
    if warung:
        KN = bahan("kanopi-biru", "#1E66A8", 0.65, "#154D82", 8.0, 0.18, ao=0.45)
        kn = kotak((0, -2.35, 2.35), (4.3, 1.55, 0.08), KN, induk=g, tumpul=0.01)
        kn.rotation_euler = (math.radians(-14), 0, 0)
        for sx in (-1.9, 1.9):
            tabung((sx, -2.95, 0.0), (sx, -2.95, 2.18), 0.045, KS, g, 10, 0)
        bidang_cetak("sp-warung", "warung_spanduk.png", 3.2, 0.75, p=(0, -3.02, 2.48), nyala=0.22, induk=g)
        bidang_cetak("renc-1", "rencengan.png", 0.65, 1.30, p=(-1.45, -2.92, 1.52), nyala=0.16, transparan=True, induk=g)
        bidang_cetak("renc-2", "rencengan.png", 0.65, 1.30, p=(1.45, -2.92, 1.52), nyala=0.16, transparan=True, induk=g)
    return g


def tiang_kabel(p_list, z=4.8):
    BT = bahan("tiang-listrik-k", "#3A404A", 0.58, Metallic=0.55, ao=0.5)
    for x, y in p_list:
        tabung((x, y, 0.0), (x, y, z), 0.075, BT, seg=12, tumpul=0)
        kotak((x, y, z - 0.18), (0.85, 0.08, 0.08), BT, tumpul=0)
    for (x1, y1), (x2, y2) in zip(p_list, p_list[1:]):
        for dz in (-0.18, -0.34):
            xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
            tali([(x1, y1, z + dz), (xm, ym, z + dz - 0.52), (x2, y2, z + dz)], 0.014, BT)


def pakis_foreground(lok, skala=1.0, benih=1):
    rng = random.Random(benih)
    DN = bahan("pakis-hijau", "#2B6E36", 0.72, "#1D4D25", 10, 0.22, ao=0.5)
    g = kosong("pakis", None, lok)
    g.scale = (skala, skala, skala)
    for i in range(6):
        ang = i * 60 + rng.uniform(-12, 12)
        d = bola((0.28 * math.cos(math.radians(ang)), 0.28 * math.sin(math.radians(ang)), 0.24), 0.16, DN, (2.2, 0.55, 0.18), induk=g, seg=10)
        d.rotation_euler = (0, math.radians(-26), math.radians(ang))
    return g


def buat_mesh_panel_surya(nama="mesh-panel-surya"):
    """Panel surya miring biru-tua mengilap berbingkai aluminium + kaki baja untuk instancing PLTS."""
    SEL = bahan("plts-sel", "#0F2F5E", 0.14, "#0A1E3D", 14, 0.08, Metallic=0.35, Coat_Weight=0.95, ao=0.35)
    ALU = bahan("plts-alu", "#C9D1DA", 0.30, Metallic=0.88, ao=0.4)
    BESI = bahan("plts-kaki", "#444C56", 0.48, Metallic=0.78, ao=0.5)
    rk = Rakit()
    w_s, w_a, w_b = hx("#123970"), hx("#D1D8E0"), hx("#4A525C")

    def add_rot(cx, cy, cz, sx, sy, sz, tilt_deg, col, bm):
        hx_, hy_, hz_ = sx / 2, sy / 2, sz / 2
        a = math.radians(tilt_deg)
        cs, sn = math.cos(a), math.sin(a)
        pts = []
        for dx, dy, dz in ((-hx_,-hy_,-hz_),(hx_,-hy_,-hz_),(hx_,hy_,-hz_),(-hx_,hy_,-hz_),
                           (-hx_,-hy_,hz_),(hx_,-hy_,hz_),(hx_,hy_,hz_),(-hx_,hy_,hz_)):
            ry = dy * cs - dz * sn
            rz = dy * sn + dz * cs
            pts.append((cx + dx, cy + ry, cz + rz))
        rk.tambah(pts, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], col, bm)

    # 2 kaki baja depan-belakang
    for sx in (-0.62, 0.62):
        add_rot(sx, 0.25, 0.55, 0.08, 0.08, 1.10, 0, w_b, 2)
        add_rot(sx, -0.35, 0.34, 0.08, 0.08, 0.68, 0, w_b, 2)
    # Rangka aluminium & panel biru miring 28 derajat menghadap depan (-Y)
    add_rot(0, 0, 0.88, 1.88, 1.24, 0.07, 28, w_a, 1)
    add_rot(0, -0.015, 0.90, 1.74, 1.10, 0.06, 28, w_s, 0)
    # Garis kisi aluminium tipis di permukaan panel
    for gx in (-0.43, 0.0, 0.43):
        add_rot(gx, -0.03, 0.92, 0.03, 1.10, 0.04, 28, w_a, 1)
    add_rot(0, -0.03, 0.92, 1.74, 0.03, 0.04, 28, w_a, 1)
    o, _ = rk.jadi(nama, [SEL, ALU, BESI], mulus=False)
    me = o.data
    bpy.data.objects.remove(o, do_unlink=True)
    return me


def buat_mesh_kardus_sembako(nama="mesh-kardus-sembako"):
    """Tumpukan 2x2x3 kardus bantuan sembako lengkap pita hijau/merah & lakban cokelat."""
    KARDUS = bahan("kardus-sb", "#C2925A", 0.78, "#9C703E", 10, 0.20, ao=0.52)
    PITA_H = bahan("kardus-hijau", "#1F8A52", 0.45, ao=0.35)
    LAKBAN = bahan("kardus-lakban", "#784F2A", 0.42, ao=0.3)
    rk = Rakit()
    w_k, w_h, w_l = hx("#C99960"), hx("#208F55"), hx("#825830")

    def add(cx, cy, cz, sx, sy, sz, col, bm):
        hx_, hy_, hz_ = sx / 2, sy / 2, sz / 2
        pts = [(cx-hx_,cy-hy_,cz-hz_),(cx+hx_,cy-hy_,cz-hz_),(cx+hx_,cy+hy_,cz-hz_),(cx-hx_,cy+hy_,cz-hz_),
               (cx-hx_,cy-hy_,cz+hz_),(cx+hx_,cy-hy_,cz+hz_),(cx+hx_,cy+hy_,cz+hz_),(cx-hx_,cy+hy_,cz+hz_)]
        rk.tambah(pts, [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], col, bm)

    bw, bd, bh = 0.56, 0.42, 0.36
    for ix in (0, 1):
        for iy in (0, 1):
            for iz in range(3):
                cx = (ix - 0.5) * (bw + 0.03)
                cy = (iy - 0.5) * (bd + 0.03)
                cz = (iz + 0.5) * bh
                add(cx, cy, cz, bw, bd, bh - 0.01, w_k, 0)
                add(cx, cy - bd / 2 - 0.005, cz, bw * 0.72, 0.012, 0.09, w_h, 1)
                add(cx, cy, cz + bh / 2 - 0.004, bw + 0.002, 0.07, 0.01, w_l, 2)
    o, _ = rk.jadi(nama, [KARDUS, PITA_H, LAKBAN], mulus=False)
    me = o.data
    bpy.data.objects.remove(o, do_unlink=True)
    return me

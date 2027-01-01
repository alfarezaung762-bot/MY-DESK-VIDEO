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

    def __init__(self, nama="hero", jenis="hero", alas="sepatu", prop_r=None, prop_l=None, skala=1.0, nyala=0.20, kotor=False):
        self.nama = nama
        self.jenis = jenis
        self.kotor = kotor
        self.skala = skala
        self.akar = kosong(f"{nama}_akar")
        self.akar.scale = (skala, skala, skala)

        mb = bahan_nyala(f"{nama}_bay", "#0B0E14", 0.0, 0.30)
        self.bay = bola((0, 0, 0.012), 0.30, mb, (1.15, 0.48, 0.01), induk=self.akar, seg=18)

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
            sfx_k = "_kotor" if kotor else ""
            self.badan["depan"] = bidang_pivot(f"{nama}_bd_d", 320, 340, 160, 268, bahan_sprite(f"m_hbd_d{sfx_k}", f"hero_badan{'_kotor' if kotor else '_depan'}.png", nyala), self.tubuh)
            self.badan["samping"] = bidang_pivot(f"{nama}_bd_s", 300, 340, 150, 268, bahan_sprite(f"m_hbd_s{sfx_k}", f"hero_badan_samping{sfx_k}.png", nyala), self.tubuh)
            self.badan["belakang"] = bidang_pivot(f"{nama}_bd_b", 320, 340, 160, 268, bahan_sprite(f"m_hbd_b{sfx_k}", f"hero_badan_belakang{sfx_k}.png", nyala), self.tubuh)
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
                fk = f"hero_kepala_kotor_{mode}.png" if (kotor and mode != "mikir") else f"hero_kepala_{mode}.png"
                tag_k = f"m_hkd_{mode}{'_kt' if (kotor and mode != 'mikir') else ''}"
                self.kepala[("depan", mode)] = bidang_pivot(f"{nama}_kd_{mode}", 360, 320, 180, 290, bahan_sprite(tag_k, fk, nyala), self.leher)
            for mode in ("senyum", "panik", "senang"):
                self.kepala[("samping", mode)] = bidang_pivot(f"{nama}_ks_{mode}", 360, 320, 180, 290, bahan_sprite(f"m_hks_{mode}", f"hero_kepala_samping_{mode}.png", nyala), self.leher)
            self.kepala[("belakang", "diam")] = bidang_pivot(f"{nama}_kb", 360, 320, 180, 290, bahan_sprite("m_hkb", "hero_kepala_belakang.png", nyala), self.leher)
        else:
            modes = ("senang", "licik", "kaget", "kedip") if jenis == "profesor" else ("senang", "kedip")
            for mode in modes:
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
            "remote": ("prop_remote.png", 140, 200, 70, 118, 0.00145),
            "tongkat": ("prop_tongkat.png", 90, 240, 45, 130, 0.00220),
            "corong": ("prop_corong_daun.png", 200, 220, 100, 132, 0.00190),
            "sepatu_merah": ("prop_sepatu_merah.png", 240, 170, 120, 88, 0.00180),
            "jam15": ("prop_jam_15.png", 200, 200, 100, 100, 0.00135),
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


def buat_mesh_kanopi_amazon(nama="mesh-kanopi-amazon"):
    """Kumpulan tajuk brokoli multi-warna (#163018, #2D5E24, #6C9A32) sesuai foto referensi aerial Amazon."""
    M_GELAP = bahan("kanopi-gelap", "#163018", 0.90, "#0E2010", 6.0, 0.28, ao=0.58)
    M_MID = bahan("kanopi-mid", "#2D5E24", 0.85, "#1E4218", 7.0, 0.26, ao=0.45)
    M_TERANG = bahan("kanopi-terang", "#6C9A32", 0.78, "#4A7520", 8.0, 0.22, ao=0.35)
    g = kosong("tmp_knp_grp")
    blobs = [
        (0.0, 0.0, 0.8, 1.45, (1.1, 1.0, 0.75), M_MID),
        (-1.1, -0.5, 0.55, 1.15, (1.0, 0.95, 0.70), M_GELAP),
        (1.05, 0.45, 0.65, 1.22, (1.05, 1.0, 0.72), M_MID),
        (-0.35, 0.95, 1.05, 1.05, (1.0, 0.95, 0.72), M_TERANG),
        (0.55, -0.85, 0.92, 0.98, (1.0, 0.95, 0.68), M_TERANG),
        (0.05, 0.12, 1.35, 0.82, (1.05, 1.0, 0.62), M_TERANG),
    ]
    objs = []
    for px, py, pz, r, sc, m in blobs:
        o = bola((px, py, pz), r, m, sc, induk=g, seg=12)
        objs.append(o)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    me = joined.data
    me.name = nama
    bpy.data.objects.remove(joined, do_unlink=True)
    bpy.data.objects.remove(g, do_unlink=True)
    return me


def buat_mesh_heliconia(nama="mesh-heliconia"):
    """Rumpun daun pisang hutan / Heliconia lebar mengilap + braktea capit udang merah-kuning (ref Google Images #5)."""
    M_BT = bahan("hl-batang", "#3E6B24", 0.72, "#2A4D17", 10.0, 0.18, ao=0.45)
    M_DN = bahan("hl-daun", "#266B2C", 0.34, "#4D8F32", 12.0, 0.14, Coat_Weight=0.65, ao=0.35)
    M_TUL = bahan("hl-tulang", "#A8D465", 0.42, ao=0.2)
    M_MRH = bahan("hl-bunga-mrh", "#D9231E", 0.36, Coat_Weight=0.6)
    M_KNG = bahan("hl-bunga-kng", "#F5C518", 0.36, Coat_Weight=0.6)
    objs = []
    for i, ang_d in enumerate((-55, -18, 22, 62, 145, -145)):
        ang = math.radians(ang_d)
        cx, cy = math.cos(ang), math.sin(ang)
        h_s = 1.05 + (i % 3) * 0.28
        st = tabung((0, 0, 0.0), (cx * 0.34, cy * 0.34, h_s), 0.036, M_BT, seg=8, tumpul=0, r2=0.022)
        lf = bola((cx * 0.72, cy * 0.72, h_s + 0.18), 0.24, M_DN, (2.35, 0.78, 0.07), seg=12)
        lf.rotation_euler = (0, math.radians(-24), ang)
        tul = kotak((cx * 0.72, cy * 0.72, h_s + 0.195), (0.98, 0.032, 0.022), M_TUL, tumpul=0)
        tul.rotation_euler = (0, math.radians(-24), ang)
        objs += [st, lf, tul]
    # Tangkai bunga capit udang (lobster-claw) merah berujung kuning
    tg = tabung((0.05, -0.08, 0.0), (0.14, -0.22, 1.38), 0.025, M_BT, seg=8, tumpul=0)
    objs.append(tg)
    for bi in range(4):
        bz = 0.92 + bi * 0.13
        bx = 0.14 + (0.09 if bi % 2 == 0 else -0.09)
        br = bola((bx, -0.24, bz), 0.055, M_MRH, (1.85, 0.55, 0.55), seg=10)
        br.rotation_euler = (0, math.radians(22 if bi % 2 == 0 else -22), 0)
        tp = bola((bx + (0.07 if bi % 2 == 0 else -0.07), -0.24, bz - 0.02), 0.030, M_KNG, (1.4, 0.5, 0.5), seg=8)
        objs += [br, tp]
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    me = joined.data
    me.name = nama
    bpy.data.objects.remove(joined, do_unlink=True)
    return me






# -------------------- FOLIAGE 3D PBR REALIS (TRANSLUCENT + DITHERED) & TANAH BASAH --------------------
def bahan_daun_3d(nama, berkas, kasar=0.42, nyala=0.02, tint=None, tembus=0.34):
    """Daun PBR semi-realistis (API Blender 5.2): roughness variation + coat basah + backlit Translucent BSDF."""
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

    col_out = tex.outputs["Color"]
    if tint is not None:
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        mx.blend_type = "MULTIPLY"
        mx.inputs["Factor"].default_value = 0.32
        mx.inputs[7].default_value = (*hx(tint), 1.0)
        nt.links.new(tex.outputs["Color"], mx.inputs[6])
        col_out = mx.outputs[2]

    # Roughness variation daun lembap tropis
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 9.0
    nz.inputs["Detail"].default_value = 5
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = max(0.20, kasar - 0.16)
    mr.inputs["To Max"].default_value = min(0.75, kasar + 0.16)
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.25
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.24
    nt.links.new(col_out, b.inputs["Base Color"])
    nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    if nyala > 0:
        b.inputs["Emission Strength"].default_value = nyala
        nt.links.new(col_out, b.inputs["Emission Color"])

    # Backlit translucency agar cahaya matahari tembus hangat lewat daun!
    tl = nt.nodes.new("ShaderNodeBsdfTranslucent")
    mx_t = nt.nodes.new("ShaderNodeMix")
    mx_t.data_type = "RGBA"
    mx_t.blend_type = "MULTIPLY"
    mx_t.inputs["Factor"].default_value = 0.45
    mx_t.inputs[7].default_value = (*hx("#D9FF7A"), 1.0)
    nt.links.new(col_out, mx_t.inputs[6])
    nt.links.new(mx_t.outputs[2], tl.inputs["Color"])

    mx_sh = nt.nodes.new("ShaderNodeMixShader")
    mx_sh.inputs["Fac"].default_value = tembus
    nt.links.new(b.outputs["BSDF"], mx_sh.inputs[1])
    nt.links.new(tl.outputs["BSDF"], mx_sh.inputs[2])

    # Cut-off alpha tegas (DITHERED) untuk bayangan gobo berbintik & bebas noise
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    gt = nt.nodes.new("ShaderNodeMath")
    gt.operation = "GREATER_THAN"
    gt.inputs[1].default_value = 0.45
    nt.links.new(tex.outputs["Alpha"], gt.inputs[0])

    mx_a = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(gt.outputs["Value"], mx_a.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx_a.inputs[1])
    nt.links.new(mx_sh.outputs["Shader"], mx_a.inputs[2])

    m.surface_render_method = "DITHERED"
    nt.links.new(mx_a.outputs["Shader"], out.inputs["Surface"])
    dasar._BAHAN[nama] = m
    return m


def bahan_tanah_serasah(nama="tanah-serasah-amz", skala_uv=0.22):
    """Tekstur lantai hutan ber-Wet/Dry Puddle Mask (kering kasar 0.84, genangan basah gelap 0.04)."""
    if nama in dasar._BAHAN:
        return dasar._BAHAN[nama]
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (skala_uv, skala_uv, 1.0)
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(SPR, "tanah_serasah.png"), check_existing=True)
    tex.image = img
    tex.extension = "MIRROR"

    # Wet/Dry puddle mask (object space)
    nz_p = nt.nodes.new("ShaderNodeTexNoise")
    nz_p.inputs["Scale"].default_value = 0.30
    nz_p.inputs["Detail"].default_value = 5.0
    nz_p.inputs["Roughness"].default_value = 0.55
    cr_p = nt.nodes.new("ShaderNodeValToRGB")
    cr_p.color_ramp.elements[0].position, cr_p.color_ramp.elements[0].color = 0.50, (0, 0, 0, 1)
    cr_p.color_ramp.elements[1].position, cr_p.color_ramp.elements[1].color = 0.58, (1, 1, 1, 1)
    nt.links.new(tc.outputs["Object"], nz_p.inputs["Vector"])
    nt.links.new(nz_p.outputs["Fac"], cr_p.inputs["Fac"])

    # Gelapkan albedo di area genangan basah (* 0.42)
    mx_d = nt.nodes.new("ShaderNodeMix")
    mx_d.data_type = "RGBA"
    mx_d.blend_type = "MULTIPLY"
    mx_d.inputs["Factor"].default_value = 0.58
    mx_d.inputs[7].default_value = (0.42, 0.42, 0.42, 1.0)
    nt.links.new(tex.outputs["Color"], mx_d.inputs[6])

    mx_c = nt.nodes.new("ShaderNodeMix")
    mx_c.data_type = "RGBA"
    mx_c.blend_type = "MIX"
    nt.links.new(cr_p.outputs["Color"], mx_c.inputs["Factor"])
    nt.links.new(tex.outputs["Color"], mx_c.inputs[6])
    nt.links.new(mx_d.outputs[2], mx_c.inputs[7])

    # AO lantai agar akar/batu/sepatu tampak menapak kuat
    nao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    nao.samples = 12
    nao.inputs["Distance"].default_value = 0.55
    mx_ao = nt.nodes.new("ShaderNodeMix")
    mx_ao.data_type = "RGBA"
    mx_ao.blend_type = "MULTIPLY"
    mx_ao.inputs["Factor"].default_value = 0.55
    nt.links.new(mx_c.outputs[2], mx_ao.inputs[6])
    nt.links.new(nao.outputs["AO"], mx_ao.inputs[7])

    # Roughness: kering 0.84 -> genangan licin 0.04
    mr_r = nt.nodes.new("ShaderNodeMapRange")
    mr_r.inputs["To Min"].default_value = 0.84
    mr_r.inputs["To Max"].default_value = 0.04
    nt.links.new(cr_p.outputs["Color"], mr_r.inputs["Value"])

    # Bump: serasah kasar di area kering, rata licin di genangan basah!
    inv_p = nt.nodes.new("ShaderNodeMath")
    inv_p.operation = "SUBTRACT"
    inv_p.inputs[0].default_value = 1.0
    nt.links.new(cr_p.outputs["Color"], inv_p.inputs[1])
    mul_b = nt.nodes.new("ShaderNodeMath")
    mul_b.operation = "MULTIPLY"
    mul_b.inputs[1].default_value = 0.42
    nt.links.new(inv_p.outputs["Value"], mul_b.inputs[0])

    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Distance"].default_value = 0.04
    nt.links.new(mul_b.outputs["Value"], bp.inputs["Strength"])
    nt.links.new(tex.outputs["Color"], bp.inputs["Height"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    if "Coat Weight" in b.inputs:
        nt.links.new(cr_p.outputs["Color"], b.inputs["Coat Weight"])
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    nt.links.new(mx_ao.outputs[2], b.inputs["Base Color"])
    nt.links.new(mr_r.outputs["Result"], b.inputs["Roughness"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    dasar._BAHAN[nama] = m
    return m


def gedung_modern(lok, w=5.6, d=4.4, h=16.0, lantai=5, warna_dinding="#E6DFD3", warna_aksen="#4A6B8A", benih=1):
    """Gedung kampus/modern berdetail nyata (BUKAN kotak polos): dinding plester, lis lantai, jendela kaca reflektif berlatar ruang dalam/lampu, kanopi, AC atap, antena."""
    rng = random.Random(benih)
    g = kosong(f"gedung_{benih}", None, lok)
    WD = bahan(f"gd_d_{warna_dinding}", warna_dinding, 0.78, "#C7BEB0", 7.0, 0.14, ao=0.55, kasar_var=0.18)
    WA = bahan(f"gd_a_{warna_aksen}", warna_aksen, 0.56, "#365068", 6.0, 0.10, ao=0.50, kasar_var=0.14)
    LIS = bahan("gd_lis", "#D4CCC0", 0.68, "#B8AFA2", 8.0, 0.12, ao=0.52, kasar_var=0.16)
    KACA = bahan("gd_kaca", "#1D3852", 0.04, "#132638", 4.0, 0.0, Metallic=0.18, Coat_Weight=1.0, ao=0.25, kasar_var=0.03)
    LAMPU_R = bahan_nyala("gd_lampu_rm", "#FFE2A8", 1.8)
    BESI = bahan("gd_besi", "#5E6873", 0.42, "#414A54", 8.0, 0.08, Metallic=0.72, ao=0.45)

    # Massa utama + dasar plinth
    kotak((0, 0, h / 2.0), (w, d, h), WD, induk=g, tumpul=0.04)
    kotak((0, 0, 0.6), (w + 0.14, d + 0.14, 1.2), WA, induk=g, tumpul=0.03)

    # Pilaster vertikal di sudut & tengah
    for px in (-w / 2.0 + 0.24, 0.0, w / 2.0 - 0.24):
        kotak((px, -d / 2.0 - 0.04, h / 2.0), (0.34, 0.16, h), WA if abs(px) > 0.1 else LIS, induk=g, tumpul=0.02)

    # Lis beton horizontal & deretan jendela kaca reflektif di tiap lantai
    t_lantai = (h - 2.0) / lantai
    n_kol = max(3, int(w / 1.35))
    lebar_j = (w - 0.9) / n_kol
    for li in range(lantai):
        zl = 1.6 + li * t_lantai
        kotak((0, -d / 2.0 - 0.06, zl + t_lantai * 0.88), (w + 0.22, 0.24, 0.18), LIS, induk=g, tumpul=0.02)
        for ki in range(n_kol):
            jx = -(w - 0.9) / 2.0 + (ki + 0.5) * lebar_j
            if abs(jx) < 0.26:
                continue
            # Bingkai + kaca + ruang dalam hangat sebagian
            kotak((jx, -d / 2.0 - 0.01, zl + t_lantai * 0.42), (lebar_j * 0.72, 0.12, t_lantai * 0.56), BESI, induk=g, tumpul=0.01)
            nyala_rm = rng.random() < 0.24
            mat_j = LAMPU_R if nyala_rm else KACA
            kotak((jx, -d / 2.0 - 0.045, zl + t_lantai * 0.42), (lebar_j * 0.62, 0.04, t_lantai * 0.48), mat_j, induk=g, tumpul=0)

    # Kanopi lantai dasar + 2 pilar
    kotak((0, -d / 2.0 - 0.58, 2.35), (w * 0.72, 1.15, 0.14), WA, induk=g, tumpul=0.02)
    for sx in (-w * 0.30, w * 0.30):
        tabung((sx, -d / 2.0 - 0.96, 0.0), (sx, -d / 2.0 - 0.96, 2.28), 0.075, BESI, g, 10, 0)

    # Atap berparapet + unit AC / chiller + antena tipis
    kotak((0, 0, h + 0.32), (w + 0.18, d + 0.18, 0.64), WA, induk=g, tumpul=0.03)
    kotak((-w * 0.22, 0.2, h + 0.95), (1.35, 1.15, 0.85), BESI, induk=g, tumpul=0.03)
    kotak((w * 0.20, -0.3, h + 0.85), (1.05, 0.95, 0.65), LIS, induk=g, tumpul=0.02)
    tabung((w * 0.34, 0.5, h + 0.6), (w * 0.34, 0.5, h + 3.4), 0.045, BESI, g, 8, 0, r2=0.015)
    return g


def rumput_depan_dof(lok, skala=1.0, benih=1):
    """Rumpun bilah rumput 3D tipis tanpa garis hitam untuk foreground bokeh 3-bidang."""
    rng = random.Random(benih)
    MR = bahan("rmp-dof", "#356B26", 0.56, "#66A33A", 10.0, 0.12, ao=0.35, kasar_var=0.18)
    g = kosong("rumput-dof", None, lok)
    g.scale = (skala, skala, skala)
    bm = bmesh.new()
    for i in range(14):
        ang = rng.uniform(0, 2 * math.pi)
        rad = rng.uniform(0.0, 0.28)
        bx, by = math.cos(ang) * rad, math.sin(ang) * rad
        tx, ty = bx + math.cos(ang) * rng.uniform(0.10, 0.24), by + math.sin(ang) * rng.uniform(0.08, 0.20)
        h_ = rng.uniform(0.32, 0.68)
        hw = rng.uniform(0.018, 0.032)
        px, py = -math.sin(ang) * hw, math.cos(ang) * hw
        v1 = bm.verts.new((bx - px, by - py, 0.0))
        v2 = bm.verts.new((bx + px, by + py, 0.0))
        v3 = bm.verts.new(((bx + tx) * 0.5 + px * 0.6, (by + ty) * 0.5 + py * 0.6, h_ * 0.55))
        v4 = bm.verts.new(((bx + tx) * 0.5 - px * 0.6, (by + ty) * 0.5 - py * 0.6, h_ * 0.55))
        v5 = bm.verts.new((tx, ty, h_))
        bm.faces.new((v1, v2, v3, v4))
        bm.faces.new((v4, v3, v5))
    dari_bm(f"rmp_mesh_{benih}", bm, MR, induk=g)
    return g


def _kartu_silang(nama, specs):
    """Gabung daftar kartu (w, h, lok, rot_deg, mat, seg_lengkung) ke satu mesh ber-UV penuh."""
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    mats = []
    mat_idx = {}
    for w, h, lok, rot_deg, mat, curve in specs:
        if mat.name not in mat_idx:
            mat_idx[mat.name] = len(mats)
            mats.append(mat)
        mi = mat_idx[mat.name]
        eul = Euler([math.radians(a) for a in rot_deg], "XYZ").to_matrix()
        lv = Vector(lok)
        hw = w / 2.0
        rows = 2 if curve != 0 else 1
        cols = 1
        grid = []
        for r in range(rows + 1):
            tv = r / rows
            z = tv * h
            y_bend = curve * (tv * tv)
            row = []
            for c in range(cols + 1):
                tu = c / cols
                x = -hw + tu * w
                co = eul @ Vector((x, y_bend, z)) + lv
                row.append((bm.verts.new(co), tu, tv))
            grid.append(row)
        for r in range(rows):
            for c in range(cols):
                v00, u00, w00 = grid[r][c]
                v10, u10, w10 = grid[r][c + 1]
                v11, u11, w11 = grid[r + 1][c + 1]
                v01, u01, w01 = grid[r + 1][c]
                f = bm.faces.new((v00, v10, v11, v01))
                f.material_index = mi
                f.smooth = True
                for lp, uv in zip(f.loops, ((u00, w00), (u10, w10), (u11, w11), (u01, w01))):
                    lp[uv_layer].uv = uv
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    for m in mats:
        me.materials.append(m)
    return me


def buat_mesh_semak_rimba(nama="mesh-semak-rimba"):
    m_sm = bahan_daun_3d("m3d-semak", "daun_semak.png", 0.64, 0.08)
    m_mn = bahan_daun_3d("m3d-monstera", "daun_monstera.png", 0.48, 0.08)
    specs = [
        (1.75, 1.35, (0.0, 0.0, -0.06), (8, 0, 0), m_sm, 0.14),
        (1.72, 1.30, (0.0, 0.0, -0.06), (10, 0, 58), m_sm, 0.16),
        (1.68, 1.28, (0.0, 0.0, -0.06), (10, 0, -56), m_sm, 0.16),
        (1.45, 1.18, (0.08, -0.18, -0.04), (16, 0, 22), m_mn, 0.22),
        (1.42, 1.15, (-0.12, -0.14, -0.04), (14, 0, -28), m_mn, 0.20),
    ]
    return _kartu_silang(nama, specs)


def buat_mesh_pakis_detail(nama="mesh-pakis-detail"):
    m_pk = bahan_daun_3d("m3d-pakis", "daun_pakis.png", 0.56, 0.09)
    m_mn = bahan_daun_3d("m3d-monstera", "daun_monstera.png", 0.48, 0.08)
    specs = []
    for i in range(6):
        specs.append((1.12, 0.96, (0.0, 0.0, -0.04), (24, 0, i * 60), m_pk, 0.28))
    specs.append((0.95, 0.85, (0.05, 0.0, -0.02), (18, 0, 28), m_mn, 0.22))
    specs.append((0.92, 0.82, (-0.06, 0.0, -0.02), (18, 0, -34), m_mn, 0.22))
    return _kartu_silang(nama, specs)


def buat_mesh_heliconia_detail(nama="mesh-heliconia-detail"):
    m_hl = bahan_daun_3d("m3d-heliconia", "daun_heliconia.png", 0.42, 0.08)
    specs = [
        (1.75, 1.80, (0.0, 0.0, -0.05), (4, 0, 0), m_hl, 0.14),
        (1.70, 1.72, (0.0, 0.0, -0.05), (6, 0, 52), m_hl, 0.18),
        (1.68, 1.68, (0.0, 0.0, -0.05), (6, 0, -52), m_hl, 0.18),
        (1.55, 1.58, (0.0, 0.0, -0.05), (8, 0, 130), m_hl, 0.16),
    ]
    return _kartu_silang(nama, specs)


def buat_mesh_mahkota_rimba(nama="mesh-mahkota-rimba"):
    m_kn = bahan_daun_3d("m3d-kanopi", "daun_kanopi.png", 0.68, 0.08)
    specs = [
        (4.3, 3.3, (0.0, 0.0, -1.6), (12, 0, 0), m_kn, 0.35),
        (4.1, 3.2, (0.0, 0.0, -1.5), (14, 0, 62), m_kn, 0.35),
        (4.1, 3.2, (0.0, 0.0, -1.5), (14, 0, -60), m_kn, 0.35),
        (3.8, 3.0, (0.4, -0.4, -1.2), (28, 10, 26), m_kn, 0.45),
        (3.8, 3.0, (-0.4, 0.3, -1.2), (28, -10, -30), m_kn, 0.45),
        (4.2, 3.4, (0.0, 0.0, -0.6), (52, 0, 15), m_kn, 0.32),
    ]
    return _kartu_silang(nama, specs)


def buat_mesh_sulur_daun(nama="mesh-sulur-daun"):
    m_sl = bahan_daun_3d("m3d-sulur", "daun_sulur.png", 0.58, 0.08)
    specs = [
        (0.76, 4.0, (0.0, 0.0, -4.0), (0, 0, 0), m_sl, 0.08),
        (0.76, 4.0, (0.0, 0.0, -4.0), (0, 0, 88), m_sl, 0.08),
    ]
    return _kartu_silang(nama, specs)


def buat_mesh_pohon_taman(nama="mesh-pohon-taman"):
    """Pohon taman cerah untuk latar panggung terbuka luar ruangan."""
    BAT = bahan("bt-taman", "#6B4C32", 0.85, "#4E3520", 10.0, 0.22, ao=0.5)
    m_sm = bahan_daun_3d("m3d-semak-cerah", "daun_semak.png", 0.62, 0.14, tint="#B8F07A")
    m_kn = bahan_daun_3d("m3d-kanopi-cerah", "daun_kanopi.png", 0.64, 0.14, tint="#A8E868")
    bt = tabung((0, 0, 0.0), (0, 0, 3.2), 0.19, BAT, seg=10, tumpul=0, r2=0.11)
    me_top = _kartu_silang(f"{nama}_top", [
        (3.1, 2.7, (0.0, 0.0, 1.9), (6, 0, 0), m_sm, 0.22),
        (3.0, 2.6, (0.0, 0.0, 1.9), (6, 0, 58), m_sm, 0.22),
        (3.0, 2.6, (0.0, 0.0, 1.9), (6, 0, -58), m_sm, 0.22),
        (3.2, 2.5, (0.0, 0.0, 2.4), (14, 0, 28), m_kn, 0.28),
        (3.1, 2.5, (0.0, 0.0, 2.4), (14, 0, -32), m_kn, 0.28),
        (2.8, 2.4, (0.0, 0.0, 2.9), (42, 0, 0), m_kn, 0.24),
    ])
    o_top = taut(bpy.data.objects.new(f"{nama}_top_o", me_top))
    bpy.ops.object.select_all(action="DESELECT")
    o_top.select_set(True)
    bt.select_set(True)
    bpy.context.view_layer.objects.active = o_top
    bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    me = joined.data
    me.name = nama
    bpy.data.objects.remove(joined, do_unlink=True)
    return me






def buat_mesh_kanopi_aerial(nama="mesh-kanopi-aerial"):
    """Klaster tajuk brokoli halus multi-warna bertekstur mikro untuk aerial ketinggian tinggi (120+ m)."""
    M1 = bahan("ka-1", "#112914", 0.90, "#0A1B0C", 22.0, 0.32, ao=0.56, kasar_var=0.16)
    M2 = bahan("ka-2", "#1C451A", 0.86, "#123012", 24.0, 0.32, ao=0.50, kasar_var=0.16)
    M3 = bahan("ka-3", "#2D6022", 0.82, "#1D4616", 24.0, 0.30, ao=0.45, kasar_var=0.16)
    M4 = bahan("ka-4", "#497E28", 0.78, "#335E1B", 26.0, 0.28, ao=0.40, kasar_var=0.16)
    M5 = bahan("ka-5", "#72A434", 0.74, "#527F22", 26.0, 0.26, ao=0.34, kasar_var=0.16)
    blobs = [
        (0.0, 0.0, 0.85, 1.38, (1.08, 1.02, 0.70), M3),
        (-1.12, -0.45, 0.55, 1.08, (1.0, 0.96, 0.65), M1),
        (1.08, 0.42, 0.62, 1.12, (1.02, 0.98, 0.66), M2),
        (-0.42, 0.96, 0.95, 0.98, (1.0, 0.96, 0.66), M4),
        (0.62, -0.82, 0.88, 0.92, (0.98, 0.94, 0.64), M4),
        (-0.88, 0.52, 0.80, 0.82, (0.95, 0.95, 0.62), M2),
        (0.12, 0.15, 1.32, 0.78, (1.04, 1.0, 0.58), M5),
        (-0.35, -0.25, 1.24, 0.64, (1.0, 0.96, 0.58), M5),
    ]
    objs = [bola((px, py, pz), r, m, sc, seg=10) for px, py, pz, r, sc, m in blobs]
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    joined = bpy.context.view_layer.objects.active
    me = joined.data
    me.name = nama
    bpy.data.objects.remove(joined, do_unlink=True)
    return me


# -------------------- SATWA AMAZON 3D AKURAT (REF GOOGLE IMAGES) & STRUKTUR SURVIVAL --------------------
def _buat_mat_sayap(nama="mat-sayap-nyamuk", warna="#5E5D5A", alfa=0.40):
    if nama in dasar._BAHAN:
        return dasar._BAHAN[nama]
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    bs = nt.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*hx(warna), 1.0)
    bs.inputs["Alpha"].default_value = alfa
    bs.inputs["Roughness"].default_value = 0.22
    if "Specular IOR Level" in bs.inputs:
        bs.inputs["Specular IOR Level"].default_value = 0.6
    m.surface_render_method = "BLENDED"
    dasar._BAHAN[nama] = m
    return m


def buat_semut_peluru(lok=(0, 0, 0), skala=1.0, rot_z=0.0):
    """Paraponera clavata: hitam-kemerahan mengilap (#1B1110-#3E1C16), kepala kotak, mandibula bergerigi, node petiole tinggi."""
    CHITIN = bahan("ant-chitin", "#221412", 0.26, "#3E1C16", 18.0, 0.14, Metallic=0.18, Coat_Weight=0.85, ao=0.45, kasar_var=0.10, fresnel=0.35)
    LEG_M = bahan("ant-leg", "#2E1713", 0.34, "#190E0C", 16.0, 0.10, Coat_Weight=0.55, ao=0.40)
    EYE_M = bahan("ant-eye", "#0B0808", 0.08, Coat_Weight=1.0)
    g = kosong("semut-peluru", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    # Kepala kotak lebar + mata + mandibula sabit bergerigi + antena siku
    kotak((0.0, -0.34, 0.13), (0.19, 0.16, 0.13), CHITIN, induk=g, tumpul=0.04)
    for sx in (-0.095, 0.095):
        bola((sx, -0.36, 0.155), 0.022, EYE_M, (0.8, 1.0, 0.9), induk=g, seg=10)
        # Mandibula
        kapsul((sx * 0.55, -0.42, 0.115), (sx * 0.18, -0.54, 0.105), 0.020, 0.008, LEG_M, pipih=0.65, induk=g, seg=10)
        # Antena siku (scapus + funiculus)
        kapsul((sx * 0.48, -0.42, 0.16), (sx * 1.45, -0.52, 0.25), 0.009, 0.007, LEG_M, induk=g, seg=8)
        kapsul((sx * 1.45, -0.52, 0.25), (sx * 1.85, -0.68, 0.18), 0.007, 0.005, LEG_M, induk=g, seg=8)
    # Mesosoma (toraks memanjang bersegmen)
    bola((0.0, -0.10, 0.15), 0.085, CHITIN, (0.95, 2.05, 0.92), induk=g, seg=16)
    bola((0.0, -0.20, 0.165), 0.068, CHITIN, (1.0, 1.15, 0.95), induk=g, seg=12)
    # Petiole node tinggi khas Paraponera
    bola((0.0, 0.11, 0.165), 0.045, CHITIN, (0.85, 0.72, 1.45), induk=g, seg=12)
    # Gaster (abdomen besar berujung sengat)
    bola((0.0, 0.34, 0.15), 0.135, CHITIN, (0.95, 1.45, 0.92), induk=g, seg=18)
    kapsul((0.0, 0.50, 0.13), (0.0, 0.62, 0.11), 0.020, 0.004, bahan_nyala("ant-sting", "#FFB84D", 1.8), induk=g, seg=10)
    # 6 kaki bersegmen
    kaki_list = []
    for side in (-1, 1):
        for yi, (by, ky, fy) in enumerate(((-0.18, -0.26, -0.34), (-0.08, -0.06, -0.04), (0.03, 0.14, 0.26))):
            kp = kosong(f"ak_{side}_{yi}", g, (side * 0.07, by, 0.12))
            kapsul((0, 0, 0), (side * 0.16, (ky - by) * 0.8, 0.07), 0.012, 0.009, LEG_M, induk=kp, seg=8)
            kapsul((side * 0.16, (ky - by) * 0.8, 0.07), (side * 0.28, (fy - by), -0.10), 0.009, 0.005, LEG_M, induk=kp, seg=8)
            kaki_list.append((kp, side, yi))
    return g, kaki_list


def buat_piranha(lok=(0, 0, 0), skala=1.0, rot_z=0.0):
    """Pygocentrus nattereri: tubuh pipih oval-rhomboid, rahang bawah bulldog + gigi segitiga putih, perut merah-oranye menyala."""
    PUNGGUNG = bahan("pr-back", "#3B4042", 0.30, "#292E30", 14.0, 0.10, Metallic=0.55, Coat_Weight=0.80, ao=0.35, fresnel=0.25)
    SAMPING = bahan("pr-flank", "#98A0A6", 0.18, "#AEB5BA", 16.0, 0.06, Metallic=0.85, Coat_Weight=0.92, ao=0.28, fresnel=0.35)
    PERUT = bahan("pr-belly", "#D9381E", 0.26, "#E86F1C", 10.0, 0.08, Metallic=0.28, Coat_Weight=0.88, ao=0.20, fresnel=0.30)
    SIRIP_GLP = bahan("pr-fin-dk", "#232629", 0.36, "#32373B", 12.0, 0.06, Coat_Weight=0.6)
    MULUT = bahan("pr-mouth", "#D96B4A", 0.38, ao=0.35)
    GIGI = bahan("pr-tooth", "#F2EFE4", 0.22, Coat_Weight=0.8)
    IRIS = bahan("pr-iris", "#D44824", 0.12, "#C8A85A", 8.0, 0.0, Coat_Weight=1.0)
    PUPIL = bahan("pr-pupil", "#090A0C", 0.06, Coat_Weight=1.0)
    g = kosong("piranha", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    # Tubuh utama pipih (panjang sumbu Y menghadap -Y)
    bola((0.0, 0.0, 0.0), 0.38, SAMPING, (0.34, 1.38, 0.96), induk=g, seg=22)
    # Punggung gelap olive-slate & perut merah-oranye menyala
    bola((0.0, 0.02, 0.19), 0.27, PUNGGUNG, (0.40, 1.56, 0.68), induk=g, seg=18)
    bola((0.0, -0.05, -0.17), 0.28, PERUT, (0.40, 1.48, 0.72), induk=g, seg=18)
    # Rahang bawah bulldog menonjol + rongga mulut salmon + gigi segitiga putih
    bola((0.0, -0.45, -0.06), 0.14, PERUT, (0.68, 1.05, 0.52), induk=g, seg=14)
    kotak((0.0, -0.45, -0.005), (0.14, 0.12, 0.06), MULUT, induk=g, tumpul=0.01)
    for gx in (-0.052, -0.026, 0.0, 0.026, 0.052):
        tabung((gx, -0.50, -0.032), (gx, -0.50, 0.012), 0.012, GIGI, g, 6, 0, r2=0.001)
        tabung((gx, -0.48, 0.028), (gx, -0.48, -0.006), 0.010, GIGI, g, 6, 0, r2=0.001)
    # Mata merah-emas ganas
    for sx in (-0.11, 0.11):
        bola((sx, -0.32, 0.10), 0.048, IRIS, (0.62, 1.0, 1.0), induk=g, seg=12)
        bola((sx * 1.18, -0.325, 0.10), 0.026, PUPIL, (0.5, 1.0, 1.0), induk=g, seg=10)
    # Sirip punggung, sirip adiposa, sirip dubur merah bertepi hitam, sirip dada
    bm_d = bmesh.new()
    for p in ((0, -0.02, 0.34), (0, 0.28, 0.30), (0, 0.26, 0.48), (0, 0.02, 0.50)):
        bm_d.verts.new(p)
    bm_d.faces.new(bm_d.verts[:])
    dari_bm("pr_dorsal", bm_d, SIRIP_GLP, induk=g)
    bola((0.0, 0.38, 0.21), 0.055, SIRIP_GLP, (0.28, 1.1, 0.65), induk=g, seg=8)
    bola((0.0, 0.18, -0.32), 0.16, PERUT, (0.14, 1.65, 0.42), induk=g, seg=12)
    bola((0.0, 0.22, -0.38), 0.15, SIRIP_GLP, (0.12, 1.62, 0.18), induk=g, seg=10)
    for sx in (-0.12, 0.12):
        pd = bola((sx, -0.14, -0.18), 0.10, PERUT, (0.14, 1.35, 0.55), induk=g, seg=10)
        pd.rotation_euler = (0.0, math.radians(-18), math.radians(sx * 240))
    # Ekor bercabang (animated pivot)
    ekor = kosong("pr_ekor_piv", g, (0.0, 0.46, 0.0))
    bm_t = bmesh.new()
    for p in ((0, 0.0, 0.08), (0, 0.28, 0.28), (0, 0.18, 0.0), (0, 0.28, -0.28), (0, 0.0, -0.08)):
        bm_t.verts.new(p)
    bm_t.faces.new(bm_t.verts[:])
    dari_bm("pr_tail", bm_t, SIRIP_GLP, induk=ekor)
    return g, ekor


def buat_nyamuk_amazon(lok=(0, 0, 0), skala=1.0, rot_z=0.0):
    """Psorophora ciliata: toraks bungkuk bergaris emas #B89548, belalai dua-warna lurus 4mm, kaki jangkung berumbai hitam-putih."""
    DARK = bahan("ny-dark", "#22201C", 0.42, "#1A1918", 16.0, 0.14, ao=0.45, fresnel=0.35)
    GOLD = bahan("ny-gold", "#B89548", 0.36, "#D9C58B", 16.0, 0.10, Metallic=0.25, ao=0.30)
    IVORY = bahan("ny-ivory", "#ECEAE0", 0.40, ao=0.25)
    PROB = bahan("ny-prob", "#A98B45", 0.24, "#1C1B19", 10.0, 0.06, Metallic=0.45, Coat_Weight=0.8)
    TIP = bahan("ny-tip", "#1C1B19", 0.18, Metallic=0.72)
    WING = _buat_mat_sayap("ny-wing", "#6E6D68", 0.38)
    g = kosong("nyamuk-amazon", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    # Kepala + mata hitam + antena berbulu + palpus + belalai panjang lurus
    bola((0.0, -0.26, 0.22), 0.070, DARK, (1.05, 0.95, 0.95), induk=g, seg=14)
    # Belalai 4mm lurus dua-warna (panjang relatif ~60% tubuh)
    kapsul((0.0, -0.32, 0.20), (0.0, -0.84, 0.08), 0.012, 0.008, PROB, induk=g, seg=10)
    kapsul((0.0, -0.72, 0.105), (0.0, -0.88, 0.068), 0.009, 0.004, TIP, induk=g, seg=8)
    for sx in (-0.032, 0.032):
        kapsul((sx, -0.31, 0.21), (sx * 1.4, -0.44, 0.18), 0.011, 0.007, DARK, induk=g, seg=8)
        kapsul((sx * 1.1, -0.31, 0.25), (sx * 4.5, -0.46, 0.34), 0.006, 0.003, GOLD, induk=g, seg=8)
    # Toraks bungkuk tinggi + garis emas punggung + trim samping gading
    bola((0.0, -0.08, 0.29), 0.115, DARK, (0.86, 1.42, 1.12), induk=g, seg=16)
    bola((0.0, -0.08, 0.385), 0.046, GOLD, (0.78, 2.35, 0.45), induk=g, seg=12)
    for sx in (-0.088, 0.088):
        bola((sx, -0.08, 0.29), 0.025, IVORY, (0.45, 3.2, 0.45), induk=g, seg=10)
    # Abdomen panjang meruncing bersegmen (punggung gelap, perut krem-emas)
    for si in range(6):
        u = si / 5.0
        ay = 0.09 + u * 0.46
        az = 0.24 - u * 0.07
        rx = 0.082 * (1.0 - 0.56 * u)
        bola((0.0, ay, az), rx, DARK if si % 2 == 0 else GOLD, (0.95, 1.25, 0.85), induk=g, seg=12)
    # 2 sayap asap semi-transparan beranimasi
    sayap = []
    for side in (-1, 1):
        sw = kosong(f"ny_sw_{side}", g, (side * 0.06, -0.04, 0.34))
        w = bola((side * 0.26, 0.24, 0.02), 0.14, WING, (2.25, 0.62, 0.04), induk=sw, seg=12)
        w.rotation_euler = (0.0, 0.0, math.radians(side * -38))
        w.visible_shadow = False
        sayap.append((sw, side))
    # 6 kaki jangkung berbelang hitam-gading + rumbai lebat di kaki belakang terangkat!
    for side in (-1, 1):
        # Depan
        kapsul((side * 0.06, -0.18, 0.18), (side * 0.26, -0.34, 0.02), 0.011, 0.008, DARK, induk=g, seg=8)
        kapsul((side * 0.26, -0.34, 0.02), (side * 0.36, -0.52, -0.22), 0.008, 0.005, IVORY, induk=g, seg=8)
        # Tengah
        kapsul((side * 0.07, -0.06, 0.18), (side * 0.34, 0.02, 0.06), 0.011, 0.008, DARK, induk=g, seg=8)
        kapsul((side * 0.34, 0.02, 0.06), (side * 0.44, 0.12, -0.24), 0.008, 0.005, IVORY, induk=g, seg=8)
        # Belakang (panjang 2x tubuh, terangkat ke atas & belakang dengan rumbai!)
        kapsul((side * 0.07, 0.06, 0.19), (side * 0.28, 0.42, 0.34), 0.014, 0.010, DARK, induk=g, seg=8)
        kapsul((side * 0.28, 0.42, 0.34), (side * 0.38, 0.72, 0.42), 0.016, 0.011, DARK, induk=g, seg=8)
        # Cincin putih + rumbai bulu lebat hitam (ciri Psorophora ciliata)
        for p_ring, r_m in (((side * 0.32, 0.54, 0.37), IVORY), ((side * 0.35, 0.64, 0.40), DARK), ((side * 0.38, 0.74, 0.43), IVORY)):
            bola(p_ring, 0.022 if r_m == IVORY else 0.032, r_m, (1.1, 1.35, 1.1), induk=g, seg=10)
        kapsul((side * 0.38, 0.72, 0.42), (side * 0.44, 0.96, 0.32), 0.012, 0.005, DARK, induk=g, seg=8)
    return g, sayap


def buat_labalaba_brasil(lok=(0, 0, 0), skala=1.0, rot_z=0.0):
    """Phoneutria nigriventer: pose defensif mendongak, kaki depan V belang hitam-krem, chelicerae merah menyala #C83223."""
    BULU = bahan("sp-dorsal", "#7C644B", 0.72, "#9B8365", 20.0, 0.24, ao=0.50, kasar_var=0.18)
    GARIS = bahan("sp-mid", "#2D231B", 0.68, ao=0.45)
    HITAM = bahan("sp-blk", "#191715", 0.58, Coat_Weight=0.25, ao=0.45)
    KREM = bahan("sp-crm", "#DFD4B8", 0.62, ao=0.35)
    MERAH = bahan("sp-chel", "#C83223", 0.28, "#A32215", 14.0, 0.14, Coat_Weight=0.80, ao=0.30, fresnel=0.3)
    PALP = bahan("sp-palp", "#D4B675", 0.65, ao=0.35)
    MATA = bahan("sp-eye", "#0A0808", 0.05, Coat_Weight=1.0)
    g = kosong("labalaba-brasil", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    # Opisthosoma (abdomen belakang rendah)
    bola((0.0, 0.19, 0.13), 0.155, BULU, (0.94, 1.24, 0.88), induk=g, seg=18)
    bola((0.0, 0.19, 0.255), 0.025, GARIS, (0.65, 5.2, 0.4), induk=g, seg=10)
    # Prosoma (toraks mendongak ~60 derajat defensif)
    thor = kosong("sp_thor", g, (0.0, -0.02, 0.16))
    thor.rotation_euler = (math.radians(-42), 0.0, 0.0)
    bola((0.0, -0.10, 0.0), 0.135, BULU, (0.92, 1.18, 0.78), induk=thor, seg=16)
    bola((0.0, -0.10, 0.095), 0.020, GARIS, (0.55, 4.4, 0.4), induk=thor, seg=8)
    # 8 mata manik (baris 2-4-2 di muka)
    for ex, ey, ez, er in (
        (-0.026, -0.245, 0.045, 0.014), (0.026, -0.245, 0.045, 0.014),
        (-0.052, -0.238, 0.020, 0.013), (-0.018, -0.252, 0.018, 0.015), (0.018, -0.252, 0.018, 0.015), (0.052, -0.238, 0.020, 0.013),
        (-0.068, -0.220, 0.042, 0.011), (0.068, -0.220, 0.042, 0.011),
    ):
        bola((ex, ey, ez), er, MATA, induk=thor, seg=8)
    # Chelicerae MERAH menyala + pedipalps kuning keemasan berpinggir gelap
    for sx in (-0.036, 0.036):
        kapsul((sx, -0.23, -0.02), (sx * 0.9, -0.27, -0.115), 0.030, 0.020, MERAH, induk=thor, seg=12)
        kapsul((sx * 2.0, -0.20, -0.01), (sx * 2.8, -0.34, 0.05), 0.018, 0.014, PALP, induk=thor, seg=10)
        kapsul((sx * 2.8, -0.34, 0.05), (sx * 2.4, -0.42, -0.08), 0.014, 0.010, HITAM, induk=thor, seg=10)
    # Kaki depan I & II terangkat V tinggi dengan belang HITAM-KREM ventral yang ikonik!
    depan_pivs = []
    for side in (-1, 1):
        for li, (ang_y, len1, len2) in enumerate(((-0.22, 0.28, 0.26), (-0.10, 0.25, 0.23))):
            piv = kosong(f"sp_leg_{side}_{li}", thor, (side * 0.11, -0.15 + li * 0.07, -0.01))
            p1 = V((side * 0.16, -0.12 - li * 0.02, 0.22))
            p2 = V((side * 0.28, -0.24 - li * 0.03, 0.44))
            kapsul((0, 0, 0), p1 * 0.48, 0.024, 0.020, HITAM, induk=piv, seg=10)
            kapsul(p1 * 0.48, p1 * 0.86, 0.021, 0.018, KREM, induk=piv, seg=10)
            kapsul(p1 * 0.86, p1.lerp(p2, 0.36), 0.018, 0.015, HITAM, induk=piv, seg=10)
            kapsul(p1.lerp(p2, 0.36), p1.lerp(p2, 0.72), 0.015, 0.012, KREM, induk=piv, seg=10)
            kapsul(p1.lerp(p2, 0.72), p2, 0.012, 0.008, HITAM, induk=piv, seg=10)
            depan_pivs.append((piv, side, li))
    # Kaki penopang belakang III & IV menapak kuat di tanah
    for side in (-1, 1):
        for y0, xm, ym, xf, yf in ((0.0, 0.26, 0.05, 0.44, 0.12), (0.06, 0.24, 0.26, 0.38, 0.48)):
            kapsul((side * 0.10, y0, 0.14), (side * xm, ym, 0.20), 0.022, 0.017, BULU, induk=g, seg=10)
            kapsul((side * xm, ym, 0.20), (side * xf, yf, 0.02), 0.017, 0.009, BULU, induk=g, seg=10)
    return g, thor, depan_pivs


def buat_kapibara(lok=(0, 0, 0), skala=1.0, rot_z=0.0):
    """Hydrochoerus hydrochaeris: tubuh barel tanpa ekor, kepala membulat, 4 kaki ber-pivot jalan nyata & telinga goyang."""
    BULU = bahan("kp-fur", "#7A5236", 0.84, "#9A5C32", 26.0, 0.28, ao=0.52, kasar_var=0.18)
    PIPI = bahan("kp-cheek", "#B88B5A", 0.82, "#9A6E40", 22.0, 0.22, ao=0.45)
    MONC = bahan("kp-snout", "#2E2825", 0.65, "#1E1917", 18.0, 0.14, ao=0.40)
    TEL = bahan("kp-ear", "#3D3028", 0.78, ao=0.45)
    KAKI = bahan("kp-feet", "#362B24", 0.80, ao=0.50)
    MATA = bahan("kp-eye", "#1A1512", 0.16, Coat_Weight=0.85)
    g = kosong("kapibara", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    bola((0.0, 0.08, 0.44), 0.31, BULU, (0.96, 1.88, 0.94), induk=g, seg=22)
    bola((0.0, 0.42, 0.43), 0.28, BULU, (0.95, 1.05, 0.92), induk=g, seg=18)
    bola((0.0, -0.34, 0.48), 0.21, BULU, (0.95, 0.95, 0.96), induk=g, seg=16)
    kep = kosong("kp_kepala", g, (0.0, -0.48, 0.56))
    bola((0.0, -0.14, 0.02), 0.165, BULU, (0.94, 1.38, 0.84), induk=kep, seg=20)
    bola((0.0, -0.16, -0.02), 0.155, PIPI, (0.98, 1.15, 0.66), induk=kep, seg=18)
    bola((0.0, -0.34, 0.008), 0.105, MONC, (1.02, 0.56, 0.92), induk=kep, seg=16)
    for sx in (-0.048, 0.048):
        bola((sx, -0.395, 0.052), 0.014, bahan("kp-nostril", "#0E0B0A", 0.3), (1.0, 0.6, 0.8), induk=kep, seg=8)
    telinga_pivs = []
    for sx in (-0.132, 0.132):
        bola((sx, -0.08, 0.105), 0.028, MATA, (0.50, 1.35, 0.58), induk=kep, seg=12)
        tp = kosong(f"kp_tl_{'l' if sx < 0 else 'r'}", kep, (sx * 0.78, 0.06, 0.145))
        tl = bola((0.0, 0.0, 0.025), 0.048, TEL, (0.52, 0.88, 1.12), induk=tp, seg=12)
        tl.rotation_euler = (math.radians(-18), math.radians(sx * 95), 0.0)
        telinga_pivs.append((tp, -1 if sx < 0 else 1))
    # 4 kaki ber-pivot bahu/pinggul agar bisa melangkah diagonal alami!
    kaki_pivs = []
    for sx in (-0.17, 0.17):
        pf = kosong(f"kp_kf_{'l' if sx < 0 else 'r'}", g, (sx, -0.26, 0.32))
        tabung((0.0, 0.0, 0.0), (0.0, -0.02, -0.28), 0.072, BULU, pf, 12, 0.02, r2=0.055)
        bola((0.0, -0.05, -0.285), 0.058, KAKI, (0.95, 1.35, 0.52), induk=pf, seg=10)
        kaki_pivs.append((pf, 0.0 if sx < 0 else math.pi))
        pb = kosong(f"kp_kb_{'l' if sx < 0 else 'r'}", g, (sx, 0.34, 0.36))
        tabung((0.0, 0.0, 0.0), (0.0, 0.08, -0.20), 0.095, BULU, pb, 12, 0.02, r2=0.068)
        tabung((0.0, 0.08, -0.20), (0.0, 0.02, -0.32), 0.065, KAKI, pb, 12, 0.02, r2=0.052)
        bola((0.0, -0.03, -0.325), 0.062, KAKI, (0.98, 1.45, 0.54), induk=pb, seg=10)
        kaki_pivs.append((pb, math.pi if sx < 0 else 0.0))
    return g, kep, kaki_pivs, telinga_pivs


def buat_gubuk_daun(lok=(0, 0, 0), skala=1.0, rot_z=0.0, progres=1.0, selimut=False):
    """Atap miring daun palem/pisang hutan + alas ranting panggung di atas tanah becek."""
    KAYU = bahan("gb-kayu", "#593E25", 0.88, "#3B2816", 14.0, 0.30, ao=0.58)
    DAUN = bahan("gb-daun", "#2A6B29", 0.42, "#4B9435", 10.0, 0.18, Coat_Weight=0.45, ao=0.42, lumut_atas="#5DA33C")
    TUL = bahan("gb-tulang", "#8FCC58", 0.48, ao=0.25)
    g = kosong("gubuk-daun", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0, 0, math.radians(rot_z))
    # Tiang A-frame depan tinggi (2.18 m agar kepala Hero leluasa & tampak utuh!), belakang rendah (1.28 m)
    for sx in (-1.12, 1.12):
        tabung((sx, -0.78, 0.0), (sx, -0.78, 2.18), 0.055, KAYU, g, 10, 0, r2=0.042)
        tabung((sx, 0.96, 0.0), (sx, 0.96, 1.28), 0.052, KAYU, g, 10, 0, r2=0.040)
        tabung((sx, -0.92, 2.18), (sx, 1.12, 1.22), 0.048, KAYU, g, 10, 0, r2=0.036)
    tabung((-1.24, -0.78, 2.14), (1.24, -0.78, 2.14), 0.048, KAYU, g, 10, 0)
    tabung((-1.24, 0.96, 1.24), (1.24, 0.96, 1.24), 0.044, KAYU, g, 10, 0)
    # Alas ranting panggung (terangkat 18 cm dari tanah becek!)
    alas_list = []
    for yi in range(7):
        ry = -0.58 + yi * 0.21
        br = tabung((-1.02, ry, 0.18), (1.02, ry, 0.18), 0.036, KAYU, g, 8, 0, r2=0.032)
        alas_list.append(br)
    # Deretan daun palem/pisang lebar bertumpuk miring di atas kepala Hero
    daun_list = []
    for row in range(3):
        for col in range(5):
            dx = -0.92 + col * 0.46
            dy = -0.45 + row * 0.50
            dz = 2.08 - row * 0.24
            lf = bola((dx, dy, dz), 0.28, DAUN, (1.18, 1.65, 0.08), induk=g, seg=10)
            lf.rotation_euler = (math.radians(-22), 0.0, math.radians((col - 2) * 4))
            tul = kotak((dx, dy, dz + 0.025), (0.04, 0.72, 0.02), TUL, induk=g, tumpul=0)
            tul.rotation_euler = (math.radians(-22), 0.0, math.radians((col - 2) * 4))
            daun_list.append((lf, tul))
    # Tumpukan selimut daun tebal di atas alas ranting
    sel_objs = []
    if selimut:
        for sx, sy, rz in ((-0.28, -0.05, 14), (0.18, 0.02, -18), (-0.02, 0.12, 6), (0.05, -0.18, -8), (-0.36, 0.18, 28)):
            sf = bola((sx, sy, 0.36), 0.28, DAUN, (1.6, 1.15, 0.32), induk=g, seg=10)
            sf.rotation_euler = (0, 0, math.radians(rz))
            sel_objs.append(sf)
    return g, alas_list, daun_list, sel_objs


def buat_hujan(jumlah=95, rentang=((-4.5, 4.5), (-2.5, 7.5), (0.2, 6.2)), miring=10.0, benih=77):
    """Tetes hujan garis-tipis miring yang berkilau kena rim light (ringan untuk EEVEE)."""
    rng = random.Random(benih)
    M = bahan_nyala("tetes-hujan", "#C8E8FF", 2.2, 0.52)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=4, radius1=0.008, radius2=0.003, depth=0.38)
    me = bpy.data.meshes.new("me_hujan")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M)
    out = []
    for i in range(jumlah):
        o = taut(bpy.data.objects.new(f"hjn_{i}", me))
        bx = rng.uniform(*rentang[0])
        by = rng.uniform(*rentang[1])
        bz = rng.uniform(*rentang[2])
        o.location = (bx, by, bz)
        o.rotation_euler = (0.0, math.radians(miring), 0.0)
        o.visible_shadow = False
        out.append((o, bx, by, bz, rng.uniform(0.0, 1.0)))
    return out


def anim_hujan(tetes, t, z_min=0.1, z_max=6.2, kec=9.5):
    span = z_max - z_min
    for o, bx, by, bz, ph in tetes:
        z = z_min + ((bz - z_min - t * kec - ph * span) % span)
        o.location = (bx + (z - bz) * 0.16, by, z)


# -------------------- RIG MEKANIK PROSES 3D (ANTI PROP SULAPAN!) --------------------
_CORONG_NR = 14
_CORONG_NS = 16


def _bahan_daun_berurat(nama="dl-daun-urat"):
    if nama in dasar._BAHAN:
        return dasar._BAHAN[nama]
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    b = dasar._utama(nt)
    b.inputs["Roughness"].default_value = 0.34
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.45
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"], sep.inputs[0])
    # Tulang tengah terang di u = 0.5
    sub = nt.nodes.new("ShaderNodeMath")
    sub.operation = "SUBTRACT"
    sub.inputs[1].default_value = 0.5
    ab = nt.nodes.new("ShaderNodeMath")
    ab.operation = "ABSOLUTE"
    mr_mid = nt.nodes.new("ShaderNodeMapRange")
    mr_mid.inputs["From Min"].default_value = 0.010
    mr_mid.inputs["From Max"].default_value = 0.042
    mr_mid.inputs["To Min"].default_value = 0.85
    mr_mid.inputs["To Max"].default_value = 0.0
    nt.links.new(sep.outputs["X"], sub.inputs[0])
    nt.links.new(sub.outputs["Value"], ab.inputs[0])
    nt.links.new(ab.outputs["Value"], mr_mid.inputs["Value"])
    # Tulang daun menyamping halus alami (tanpa pola zebra moire!)
    add_v = nt.nodes.new("ShaderNodeMath")
    add_v.operation = "MULTIPLY_ADD"
    add_v.inputs[1].default_value = -0.45
    nt.links.new(ab.outputs["Value"], add_v.inputs[0])
    nt.links.new(sep.outputs["Y"], add_v.inputs[2])
    wv = nt.nodes.new("ShaderNodeTexWave")
    wv.wave_type = "BANDS"
    wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value = 4.2
    wv.inputs["Distortion"].default_value = 0.6
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(add_v.outputs["Value"], comb.inputs["Z"])
    nt.links.new(comb.outputs["Vector"], wv.inputs["Vector"])
    rp_v = nt.nodes.new("ShaderNodeValToRGB")
    rp_v.color_ramp.elements[0].position = 0.78
    rp_v.color_ramp.elements[0].color = (0.0, 0.0, 0.0, 1.0)
    rp_v.color_ramp.elements[1].position = 0.96
    rp_v.color_ramp.elements[1].color = (0.24, 0.24, 0.24, 1.0)
    nt.links.new(wv.outputs["Fac"], rp_v.inputs["Fac"])
    mx_v = nt.nodes.new("ShaderNodeMath")
    mx_v.operation = "MAXIMUM"
    nt.links.new(mr_mid.outputs["Result"], mx_v.inputs[0])
    nt.links.new(rp_v.outputs["Color"], mx_v.inputs[1])
    mx_c = nt.nodes.new("ShaderNodeMix")
    mx_c.data_type = "RGBA"
    mx_c.inputs[6].default_value = (*hx("#2A8A2E"), 1.0)
    mx_c.inputs[7].default_value = (*hx("#85D94A"), 1.0)
    nt.links.new(mx_v.outputs["Value"], mx_c.inputs["Factor"])
    nt.links.new(mx_c.outputs[2], b.inputs["Base Color"])
    if "Emission Color" in b.inputs:
        nt.links.new(mx_c.outputs[2], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = 0.22
    dasar._BAHAN[nama] = m
    return m


def buat_daun_corong_3d(lok=(0, 0, 0), skala=1.0):
    """Grid bmesh parametrik daun lebar 3D yang MENGGULUNG menjadi corong kerucut berongga nyata + air naik di dalam."""
    DAUN = _bahan_daun_berurat("dl-daun-urat")
    AIR = bahan_nyala("dl-air", "#42D4FF", 2.8, 0.92)
    RIM_A = bahan_nyala("dl-air-rim", "#B8F2FF", 3.6, 0.95)
    g = kosong("daun-corong-3d", None, lok)
    g.scale = (skala, skala, skala)

    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    grid = []
    for ir in range(_CORONG_NR + 1):
        row = []
        for is_ in range(_CORONG_NS + 1):
            row.append((bm.verts.new((0.0, 0.0, 0.0)), is_ / _CORONG_NS, ir / _CORONG_NR))
        grid.append(row)
    for ir in range(_CORONG_NR):
        for is_ in range(_CORONG_NS):
            v00, u00, w00 = grid[ir][is_]
            v10, u10, w10 = grid[ir][is_ + 1]
            v11, u11, w11 = grid[ir + 1][is_ + 1]
            v01, u01, w01 = grid[ir + 1][is_]
            f = bm.faces.new((v00, v10, v11, v01))
            f.smooth = True
            for lp, uv in zip(f.loops, ((u00, w00), (u10, w10), (u11, w11), (u01, w01))):
                lp[uv_layer].uv = uv
    me_daun = bpy.data.meshes.new("me_daun_corong")
    bm.to_mesh(me_daun)
    bm.free()
    me_daun.materials.append(DAUN)
    o_daun = taut(bpy.data.objects.new("daun_corong_mesh", me_daun))
    o_daun.parent = g
    mod = o_daun.modifiers.new("Solidify", "SOLIDIFY")
    mod.thickness = 0.010
    mod.offset = 0.0

    # Kerucut air + permukaan atas berkilau yang naik tepat di DALAM corong!
    air_in = kosong("dl_air_piv", g, (0.0, 0.0, 0.09))
    ak = tabung((0.0, 0.0, 0.0), (0.0, 0.0, 0.42), 0.015, AIR, air_in, 24, 0, r2=0.094)
    ak.visible_shadow = False
    rim = cincin((0.0, 0.0, 0.42), 0.091, 0.008, RIM_A, air_in, (0, 0, 1), 24)
    rim.visible_shadow = False
    air_in.scale = (0.001, 0.001, 0.001)
    air_in.hide_render = True
    update_daun_corong(me_daun, air_in, 0.0, 0.0)
    return g, me_daun, air_in


def update_daun_corong(me_daun, air_in, u_roll, u_isi):
    """u_roll: 0.0 (daun datar lebar) -> 1.0 (corong kerucut bundar tertutup); u_isi: 0.0 -> 1.0 (air naik)."""
    L = 0.56
    phi_max = 0.06 + (math.pi * 1.14 - 0.06) * u_roll
    idx = 0
    for ir in range(_CORONG_NR + 1):
        r = ir / _CORONG_NR
        W = 0.016 + 0.36 * (r ** 0.86)
        R = W / phi_max
        for is_ in range(_CORONG_NS + 1):
            s = -1.0 + 2.0 * (is_ / _CORONG_NS)
            ang = s * phi_max
            R_eff = R * (1.0 + 0.055 * s * u_roll)
            x = R_eff * math.sin(ang)
            y = -R_eff * (1.0 - math.cos(ang)) + R * u_roll
            z = r * L - 0.048 * (s * s) * (1.0 - 0.68 * u_roll)
            me_daun.vertices[idx].co = (x, y, z)
            idx += 1
    me_daun.update()
    if u_isi < 0.04:
        air_in.hide_render = True
        for c in air_in.children:
            c.hide_render = True
    else:
        air_in.hide_render = False
        for c in air_in.children:
            c.hide_render = False
        sc = 0.94 * min(1.0, u_isi)
        air_in.scale = (sc, sc, sc)


def buat_lapis_kulit_kain(lok=(0, 0, 0), skala=1.0):
    """L-SHAPED cutaway cross-section makro:
    - Kiri (x in [-1.25, +0.06]): platform kain utuh untuk keenam kaki nyamuk berdiri kokoh!
    - Kanan (x in [+0.06, +1.25], muka depan terbuka di local y=+0.01): irisan kain biru -> epidermis -> dermis + pembuluh darah!
    """
    KULIT = bahan("lk-kulit", "#EBB88C", 0.52, "#D49B6E", 16.0, 0.10, ao=0.35, kasar_var=0.14)
    DARAH = bahan("lk-dermis", "#C85A52", 0.65, "#9E3B35", 14.0, 0.12, ao=0.45)
    KAPIL = bahan_nyala("lk-kapiler", "#D9231E", 1.1, 1.0)
    KAIN = bahan("lk-kain", "#1F7A8C", 0.86, "#155563", 48.0, 0.28, ao=0.50, kasar_var=0.18)
    GARIS = bahan("lk-serat", "#F4EFE6", 0.82, ao=0.25)
    RIAK = bahan_nyala("lk-riak", "#FF2E2A", 6.5, 0.90)
    TITIK = bahan_nyala("lk-titik-sengat", "#FFD040", 9.0, 0.95)
    g = kosong("cutaway-kulit-kain", None, lok)
    g.scale = (skala, skala, skala)

    # Kiri: platform utuh (x: -1.25 .. +0.06, y: -0.45 .. +0.55)
    kotak((-0.595, 0.05, -0.18), (1.31, 1.00, 0.18), DARAH, induk=g, tumpul=0.015)
    kotak((-0.595, 0.05, 0.00), (1.31, 1.00, 0.18), KULIT, induk=g, tumpul=0.015)
    kotak((-0.595, 0.05, 0.125), (1.31, 1.00, 0.042), KAIN, induk=g, tumpul=0.010)
    for gx in (-0.98, -0.60, -0.22):
        kotak((gx, -0.455, 0.125), (0.042, 0.012, 0.044), GARIS, induk=g, tumpul=0)

    # Kanan: dinding irisan terbuka tepat di belakang bidang belalai nyamuk (local y=+0.01 .. +0.55!)
    kotak((0.655, 0.28, -0.18), (1.19, 0.54, 0.18), DARAH, induk=g, tumpul=0.008)
    kotak((0.655, 0.28, 0.00), (1.19, 0.54, 0.18), KULIT, induk=g, tumpul=0.008)
    kotak((0.655, 0.28, 0.125), (1.19, 0.54, 0.042), KAIN, induk=g, tumpul=0.006)
    for gx in (0.28, 0.58, 0.88):
        kotak((gx, 0.006, 0.125), (0.042, 0.012, 0.044), GARIS, induk=g, tumpul=0)
    # 2 garis kapiler darah merah tipis pada irisan dermis depan
    for cz in (-0.145, -0.215):
        tabung((0.08, 0.006, cz), (1.22, 0.006, cz + (0.012 if cz > -0.18 else -0.010)), 0.010, KAPIL, g, 8, 0)

    # Riak merah & titik sengat menghadap KAMERA (normal=(0,-1,0)) tepat di titik tusukan belalai!
    riak = cincin((0.41, -0.005, -0.061), 0.066, 0.008, RIAK, g, (0, -1, 0), 28)
    titik = bola((0.41, -0.008, -0.061), 0.018, TITIK, induk=g, seg=12)
    for o in (riak, titik):
        o.visible_shadow = False
        o.hide_render = True
    return g, riak, titik


def _buat_lembar_kepompong(nama, lebar, mat_daun, mat_tul, induk):
    """Satu lembar daun pisang lengkung bmesh yang terlipat dari belakang (+Y) menutupi tubuh berbaring (rot_x=0)."""
    bm = bmesh.new()
    n_arc = 14
    n_w = 4
    grid = []
    for ia in range(n_arc + 1):
        u = ia / n_arc
        # theta dari -18° (selip depan) melewati puncak +90° (atas tubuh) ke +168° (belakang engsel)
        th = math.radians(-18.0 + 186.0 * u)
        cy = 0.22 + 0.24 * math.cos(th)
        cz = 0.04 + 0.31 * math.sin(th)
        # Ujung depan agak meruncing seperti daun pisang alami
        w_eff = lebar * (0.86 + 0.14 * math.sin(u * math.pi))
        row = []
        for iw in range(n_w + 1):
            sw = -0.5 + (iw / n_w)
            px = sw * w_eff
            py = -cy + 0.014 * (1.0 - 4.0 * sw * sw)
            pz = cz + 0.012 * (1.0 - 4.0 * sw * sw)
            row.append(bm.verts.new((px, py, pz)))
        grid.append(row)
    for ia in range(n_arc):
        for iw in range(n_w):
            f = bm.faces.new((grid[ia][iw], grid[ia][iw + 1], grid[ia + 1][iw + 1], grid[ia + 1][iw]))
            f.smooth = True
    bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.012)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o_d = dari_bm(nama, bm, mat_daun, induk=induk, mulus=True)
    # Tulang tengah hijau muda mengikuti lengkung daun
    pts = [
        (0.0, -(0.22 + 0.24 * math.cos(math.radians(-16 + 180 * (i / 10)))) - 0.018, 0.04 + 0.31 * math.sin(math.radians(-16 + 180 * (i / 10))) + 0.016)
        for i in range(11)
    ]
    tali(pts, 0.006, mat_tul, kecil=0.65, induk=induk)
    return o_d


def buat_kepompong_daun_tidur(lok=(0, 0, 0), skala=1.0):
    """Kepompong tidur horizontal dari 7 lembar daun pisang lengkung bmesh + alas daun + bantal daun untuk kepala."""
    D1 = bahan("kp-d1", "#286C26", 0.38, "#4A9935", 12.0, 0.16, Coat_Weight=0.48, ao=0.38, Emission_Color="#35852E", Emission_Strength=0.14)
    D2 = bahan("kp-d2", "#34802C", 0.40, "#59AD3E", 14.0, 0.14, Coat_Weight=0.45, ao=0.36, Emission_Color="#3F9635", Emission_Strength=0.14)
    TUL = bahan("kp-tul", "#A4E660", 0.46, ao=0.20, Emission_Color="#8BD14B", Emission_Strength=0.12)
    BANTAL = bahan("kp-bantal", "#446D28", 0.78, "#2F4E1B", 16.0, 0.22, ao=0.45)

    g = kosong("kepompong-daun-tidur", None, lok)
    g.scale = (skala, skala, skala)
    # Alas daun tipis memanjang di bawah tubuh berbaring
    kotak((0.20, 0.02, 0.012), (1.76, 0.56, 0.024), D1, induk=g, tumpul=0.01)
    # Bantal daun-lumut empuk untuk kepala Hero (rendah agar pipi bawah & wajah 100% bebas!)
    bola((-0.48, 0.05, 0.052), 0.18, BANTAL, (1.15, 0.92, 0.28), induk=g, seg=14)

    # 7 lembar daun pisang lengkung ber-pivot engsel di tepi belakang (+Y) — melipat dari kaki (+0.76) ke bahu (-0.20), wajah 100% bebas!
    daun_pivs = []
    xs = (0.76, 0.60, 0.44, 0.28, 0.12, -0.04, -0.20)
    for i, dx in enumerate(xs):
        pv = kosong(f"kp_pv_{i}", g, (dx, 0.22, 0.08))
        lf = _buat_lembar_kepompong(f"kp_leaf_{i}", 0.34, D1 if i % 2 == 0 else D2, TUL, pv)
        lf.rotation_euler = (0.0, 0.0, math.radians(3.2 if i % 2 == 0 else -3.2))
        daun_pivs.append(pv)
    return g, daun_pivs


def buat_lumpur_wajah(hero, lok_tumpuk=(-0.82, 0.72, 0.26)):
    """Gundukan lumpur basah di dekat bahu/kepala + gumpalan di telapak + 3 olesan lumpur natural di pipi & dahi."""
    MUD = bahan("mud-wet", "#5C3B1E", 0.24, "#3A220E", 16.0, 0.24, Coat_Weight=0.72, ao=0.45, kasar_var=0.14)
    tumpuk = bola(lok_tumpuk, 0.20, MUD, (1.28, 0.92, 0.42), seg=14)
    mud_tangan = bola((0.0, -0.035, 0.0), 0.040, MUD, (1.15, 0.65, 0.95), induk=hero.tangan_r, seg=10)
    mud_tangan.visible_shadow = False
    mud_tangan.hide_render = True
    # 3 olesan lumpur lembut menempel rapi di pipi kiri, pipi kanan & dahi (tanpa keluar ke bantal!)
    b_l = bola((-0.078, -0.042, 0.175), 0.036, MUD, (0.95, 0.16, 0.58), induk=hero.leher, seg=10)
    b_r = bola((0.078, -0.042, 0.175), 0.036, MUD, (0.95, 0.16, 0.58), induk=hero.leher, seg=10)
    b_d = bola((0.008, -0.042, 0.312), 0.044, MUD, (1.05, 0.16, 0.46), induk=hero.leher, seg=10)
    for b in (b_l, b_r, b_d):
        b.visible_shadow = False
        b.hide_render = True
    return tumpuk, mud_tangan, b_l, b_r, b_d


def buat_daun_rontok(jumlah=14, pusat=(0.0, 0.72, 1.15), benih=91):
    """Daun hijau lepas yang beterbangan keluar saat semak bergoyang keras."""
    rng = random.Random(benih)
    D = bahan("dr-daun", "#3B8232", 0.45, "#60B042", 12.0, 0.12, Coat_Weight=0.45, ao=0.35)
    out = []
    for i in range(jumlah):
        o = bola(pusat, 0.055 * rng.uniform(0.7, 1.3), D, (1.9, 0.85, 0.14), seg=8)
        o.visible_shadow = False
        o.hide_render = True
        vx = rng.uniform(-0.85, 0.85)
        vy = rng.uniform(-0.65, 0.10)
        vz = rng.uniform(0.45, 1.15)
        out.append((o, V(pusat) + V((rng.uniform(-0.45, 0.45), rng.uniform(-0.18, 0.18), rng.uniform(-0.35, 0.45))), vx, vy, vz, rng.uniform(0, 6.28)))
    return out


def anim_daun_rontok(daun, t, mulai=0.35):
    for o, p0, vx, vy, vz, ph in daun:
        dt = t - mulai - (ph / 12.0)
        if dt <= 0:
            o.hide_render = True
            continue
        o.hide_render = False
        o.location = (
            p0.x + vx * dt + 0.12 * math.sin(dt * 7.0 + ph),
            p0.y + vy * dt,
            max(0.03, p0.z + vz * dt - 1.15 * dt * dt),
        )
        o.rotation_euler = (dt * 4.5 + ph, dt * 6.0, dt * 3.5 + ph)

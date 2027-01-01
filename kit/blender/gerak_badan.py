"""Modul karakter 2.5D berisi (single-sheet convex pillow bmesh) & penganimasian seluruh tubuh.

Fitur utama:
- `bidang_berisi`: jala 8x8 melengkung lembut ke arah kamera (y = -tebal * sin(pi*u) * sin(pi*v))
  TANPA modifier SOLIDIFY sehingga tidak pernah menimbulkan halo ganda pada sprite transparan.
- `TokohBerisi`: mendukung `hero` (3 sudut: depan, samping menghadap kanan +X, belakang) & `profesor`
  (depan) dengan sprite 2x HD berisi, micro fabric bump, & emission rendah (`nyala=0.045`) agar
  cahaya Opsi 2 benar-benar memahat volume badan.
- `tanam_kaki=True`: menghitung tinggi pinggul tepat dari `max(cos(kaki_r), cos(kaki_l))` agar
  sepatu kaki penumpu selalu menapak z=0.000 tanpa melayang/tenggelam.
- Helper akting murni berbasis waktu t (zero drift): `napas_berisi`, `ekspresi_bicara`,
  `siklus_jalan_berisi`, `siklus_lari_samping`, `reaksi_berisi`.
"""
import math
import os
import bpy
import bmesh

SKALA_PX_HD = 0.001875 / 2.0  # 0.0009375 m/px (tinggi dewasa ~1.65 m)


def bahan_sprite_hd(dasar_mod, dir_spr, nama, berkas, nyala=0.045, fabric_bump=0.055, rough=0.68):
    """Material sprite 2x HD bertekstur serat kain mikro + respons cahaya 3D alami."""
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(dir_spr, berkas), check_existing=True)
    img.alpha_mode = "STRAIGHT"
    tex.image = img
    tex.extension = "CLIP"

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.20
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    if nyala > 0:
        b.inputs["Emission Strength"].default_value = nyala
        nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
    if fabric_bump > 0:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 185.0
        nz.inputs["Detail"].default_value = 5.0
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = fabric_bump
        bp.inputs["Distance"].default_value = 0.004
        nt.links.new(tc.outputs["UV"], nz.inputs["Vector"])
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(tex.outputs["Alpha"], b.inputs["Alpha"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    m.surface_render_method = "BLENDED"
    return m


def bidang_berisi(
    dasar_mod,
    nama,
    w_px,
    h_px,
    piv_x,
    piv_y,
    mat,
    induk=None,
    lok=(0, 0, 0),
    skala_px=SKALA_PX_HD,
    tebal=0.034,
    seg_x=8,
    seg_z=8,
):
    """Bidang 2.5D bantal cembung tunggal (single-sheet) — tanpa SOLIDIFY, aman dari ghosting alpha."""
    x0 = -piv_x * skala_px
    x1 = (w_px - piv_x) * skala_px
    z0 = -(h_px - piv_y) * skala_px
    z1 = piv_y * skala_px
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    grid = []
    for iz in range(seg_z + 1):
        vf = iz / seg_z
        row = []
        for ix in range(seg_x + 1):
            uf = ix / seg_x
            x = x0 + (x1 - x0) * uf
            z = z0 + (z1 - z0) * vf
            y = -tebal * math.sin(math.pi * uf) * math.sin(math.pi * vf) if tebal > 0 else 0.0
            row.append((bm.verts.new((x, y, z)), uf, vf))
        grid.append(row)
    for iz in range(seg_z):
        for ix in range(seg_x):
            a, ua, va = grid[iz][ix]
            b, ub, vb = grid[iz][ix + 1]
            c, uc, vc = grid[iz + 1][ix + 1]
            d, ud, vd = grid[iz + 1][ix]
            f = bm.faces.new((a, b, c, d))
            f.smooth = True
            for lp, (uu, vv) in zip(f.loops, ((ua, va), (ub, vb), (uc, vc), (ud, vd))):
                lp[uv].uv = (uu, vv)
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = dasar_mod.taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    o.location = lok
    return o


class TokohBerisi:
    """Karakter 2.5D berisi (2x HD sprite + bmesh cembung + squash-stretch + foot planting)."""

    HIP_Z = 748 * SKALA_PX_HD  # 0.70125 m -> sol sepatu rata y=796 menapak tepat z=0.000!

    def __init__(
        self,
        dasar_mod,
        dir_spr,
        nama="hero",
        jenis="hero",
        prop_r=None,
        prop_l=None,
        skala=1.0,
        nyala=0.045,
        fabric_bump=0.055,
        dir_prop_fallback=None,
        kotor=False,
    ):
        self._dasar = dasar_mod
        self.nama = nama
        self.jenis = jenis
        self.kotor = bool(kotor)
        self.skala = float(skala)
        self.dir_spr = dir_spr
        self.dir_prop_fb = dir_prop_fallback or dir_spr

        def _pilih_sprite(nama_bersih, nama_kotor):
            if self.kotor and os.path.exists(os.path.join(dir_spr, nama_kotor)):
                return nama_kotor
            return nama_bersih

        self.akar = dasar_mod.kosong(f"{nama}_akar")
        self.akar.scale = (self.skala, self.skala, self.skala)

        mb = dasar_mod.bahan_nyala(f"{nama}_bay", "#090C11", 0.0, 0.34)
        self.bay = dasar_mod.bola((0.0, 0.0, 0.014), 0.32, mb, (1.22, 0.48, 0.01), induk=self.akar, seg=18)
        self.bay.visible_shadow = False

        self.pinggul = dasar_mod.kosong(f"{nama}_pinggul", self.akar, (0, 0, self.HIP_Z))

        # --- Kaki (tebal 0.012 m, zero-clip) ---
        self.kaki_r = dasar_mod.kosong(f"{nama}_kr_piv", self.pinggul, (-0.082, 0.014, 0.0))
        self.kaki_l = dasar_mod.kosong(f"{nama}_kl_piv", self.pinggul, (0.082, 0.014, 0.0))
        self.kaki_meshes = {}
        if jenis == "hero":
            m_fr = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kdr", "hero_hd_kaki_depan_r.png", nyala, fabric_bump * 0.7)
            m_fl = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kdl", "hero_hd_kaki_depan_l.png", nyala, fabric_bump * 0.7)
            m_bk = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kbk", "hero_hd_kaki_belakang.png", nyala, fabric_bump * 0.7)
            m_sr = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_ksr", "hero_hd_kaki_samping_kanan.png", nyala, fabric_bump * 0.7)
            self.kaki_meshes["depan"] = (
                bidang_berisi(dasar_mod, f"{nama}_kr_d", 300, 832, 150, 48, m_fr, self.kaki_r, tebal=0.012),
                bidang_berisi(dasar_mod, f"{nama}_kl_d", 300, 832, 150, 48, m_fl, self.kaki_l, tebal=0.012),
            )
            self.kaki_meshes["belakang"] = (
                bidang_berisi(dasar_mod, f"{nama}_kr_b", 300, 832, 150, 48, m_bk, self.kaki_r, tebal=0.012),
                bidang_berisi(dasar_mod, f"{nama}_kl_b", 300, 832, 150, 48, m_bk, self.kaki_l, tebal=0.012),
            )
            self.kaki_meshes["samping"] = (
                bidang_berisi(dasar_mod, f"{nama}_kr_s", 300, 832, 150, 48, m_sr, self.kaki_r, tebal=0.012),
                bidang_berisi(dasar_mod, f"{nama}_kl_s", 300, 832, 150, 48, m_sr, self.kaki_l, tebal=0.012),
            )
        else:
            m_fr = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kdr", "prof_hd_kaki_depan_r.png", nyala, fabric_bump * 0.7)
            m_fl = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kdl", "prof_hd_kaki_depan_l.png", nyala, fabric_bump * 0.7)
            self.kaki_meshes["depan"] = (
                bidang_berisi(dasar_mod, f"{nama}_kr_d", 300, 832, 150, 48, m_fr, self.kaki_r, tebal=0.012),
                bidang_berisi(dasar_mod, f"{nama}_kl_d", 300, 832, 150, 48, m_fl, self.kaki_l, tebal=0.012),
            )

        # --- Torso 2.5D cembung berisi (tebal 0.034 m -> y in [-0.034, 0.0]) ---
        self.tubuh = dasar_mod.kosong(f"{nama}_tubuh", self.pinggul, (0, 0, 0))
        self.badan = {}
        if jenis == "hero":
            self.badan["depan"] = bidang_berisi(
                dasar_mod, f"{nama}_bd_d", 640, 680, 320, 536,
                bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_bdd", _pilih_sprite("hero_hd_badan_depan.png", "hero_hd_badan_depan_kotor.png"), nyala, fabric_bump),
                self.tubuh, tebal=0.034,
            )
            self.badan["samping"] = bidang_berisi(
                dasar_mod, f"{nama}_bd_s", 600, 680, 300, 536,
                bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_bds", _pilih_sprite("hero_hd_badan_samping.png", "hero_hd_badan_samping_kotor.png"), nyala, fabric_bump),
                self.tubuh, tebal=0.034,
            )
            self.badan["belakang"] = bidang_berisi(
                dasar_mod, f"{nama}_bd_b", 640, 680, 320, 536,
                bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_bdb", _pilih_sprite("hero_hd_badan_belakang.png", "hero_hd_badan_belakang_kotor.png"), nyala, fabric_bump),
                self.tubuh, tebal=0.034,
            )
        else:
            self.badan["depan"] = bidang_berisi(
                dasar_mod, f"{nama}_bd_d", 640, 680, 320, 536,
                bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_bdd", "prof_hd_badan_depan.png", nyala, fabric_bump),
                self.tubuh, tebal=0.034,
            )

        # --- Lengan berisi (clears -0.034 chest bulge!) ---
        la_fn = "hero_hd_lengan_atas.png" if jenis == "hero" else "prof_hd_lengan_atas.png"
        lb_fn = "hero_hd_lengan_bawah.png" if jenis == "hero" else "prof_hd_lengan_bawah.png"
        mla = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_la", la_fn, nyala, fabric_bump * 0.8)
        mlb = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_lb", lb_fn, nyala, fabric_bump * 0.6)
        p_siku = 186 * SKALA_PX_HD    # sedikit naik agar siku tumpang tindih mulus tanpa celah
        p_tangan = 204 * SKALA_PX_HD

        self.bahu_r = dasar_mod.kosong(f"{nama}_bahu_r", self.tubuh, (-0.150, -0.042, 0.336))
        bidang_berisi(dasar_mod, f"{nama}_lar", 192, 312, 96, 56, mla, self.bahu_r, tebal=0.012, seg_x=6, seg_z=6)
        self.siku_r = dasar_mod.kosong(f"{nama}_siku_r", self.bahu_r, (0, -0.004, -p_siku))
        bidang_berisi(dasar_mod, f"{nama}_lbr", 192, 336, 96, 52, mlb, self.siku_r, tebal=0.012, seg_x=6, seg_z=6)
        self.tangan_r = dasar_mod.kosong(f"{nama}_tangan_r", self.siku_r, (0, -0.008, -p_tangan))

        self.bahu_l = dasar_mod.kosong(f"{nama}_bahu_l", self.tubuh, (0.150, -0.040, 0.336))
        bidang_berisi(dasar_mod, f"{nama}_lal", 192, 312, 96, 56, mla, self.bahu_l, tebal=0.012, seg_x=6, seg_z=6)
        self.siku_l = dasar_mod.kosong(f"{nama}_siku_l", self.bahu_l, (0, -0.004, -p_siku))
        bidang_berisi(dasar_mod, f"{nama}_lbl", 192, 336, 96, 52, mlb, self.siku_l, tebal=0.012, seg_x=6, seg_z=6)
        self.tangan_l = dasar_mod.kosong(f"{nama}_tangan_l", self.siku_l, (0, -0.008, -p_tangan))

        self.prop_r = self._pasang_prop(prop_r, self.tangan_r, "pr") if prop_r else None
        self.prop_l = self._pasang_prop(prop_l, self.tangan_l, "pl") if prop_l else None

        # --- Kepala 2.5D cembung berisi (tebal 0.042 m, y=-0.018 di depan kerah) ---
        self.leher = dasar_mod.kosong(f"{nama}_leher", self.tubuh, (0, -0.018, 0.435))
        self.kepala = {}
        if jenis == "hero":
            for mode in ("senyum", "kaget", "panik", "mikir", "senang", "kedip"):
                fn_k = _pilih_sprite(f"hero_hd_kepala_depan_{mode}.png", f"hero_hd_kepala_depan_{mode}_kotor.png")
                mk = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kd_{mode}", fn_k, nyala, 0.008, rough=0.62)
                self.kepala[("depan", mode)] = bidang_berisi(dasar_mod, f"{nama}_kd_{mode}", 720, 640, 360, 580, mk, self.leher, tebal=0.042)
            for mode in ("senyum", "panik", "senang"):
                mk = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_ks_{mode}", f"hero_hd_kepala_samping_{mode}.png", nyala, 0.008, rough=0.62)
                self.kepala[("samping", mode)] = bidang_berisi(dasar_mod, f"{nama}_ks_{mode}", 720, 640, 360, 580, mk, self.leher, tebal=0.042)
            mk_b = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_kb", "hero_hd_kepala_belakang.png", nyala, 0.012, rough=0.62)
            self.kepala[("belakang", "diam")] = bidang_berisi(dasar_mod, f"{nama}_kb", 720, 640, 360, 580, mk_b, self.leher, tebal=0.042)
        else:
            for mode in ("senang", "licik", "kaget", "kedip"):
                mk = bahan_sprite_hd(dasar_mod, dir_spr, f"m_{nama}_pd_{mode}", f"prof_hd_kepala_depan_{mode}.png", nyala, 0.008, rough=0.62)
                self.kepala[("depan", mode)] = bidang_berisi(dasar_mod, f"{nama}_pd_{mode}", 720, 640, 360, 580, mk, self.leher, tebal=0.042)

    def _pasang_prop(self, spec, induk, tag):
        kunci_p, sc = (spec, 1.0) if isinstance(spec, str) else spec
        # Utamakan prop HD 2x di dir_spr bila ada
        hd_map = {
            "remote": ("prop_remote_hd.png", 280, 400, 140, 236, 0.000725),
            "tongkat": ("prop_tongkat_hd.png", 180, 480, 90, 260, 0.00110),
        }
        if kunci_p in hd_map and os.path.exists(os.path.join(self.dir_spr, hd_map[kunci_p][0])):
            fn, w, h, px, py, s_px = hd_map[kunci_p]
            m = bahan_sprite_hd(self._dasar, self.dir_spr, f"m_{self.nama}_{tag}_{kunci_p}", fn, 0.14, 0.025, rough=0.42)
            return bidang_berisi(self._dasar, f"{self.nama}_{tag}_{kunci_p}", w, h, px, py, m, induk, (0, -0.018, 0), s_px * sc, tebal=0.008, seg_x=4, seg_z=4)
        fb_map = {
            "remote": ("prop_remote.png", 140, 200, 70, 118, 0.00145),
            "tongkat": ("prop_tongkat.png", 90, 240, 45, 130, 0.00220),
            "jam15": ("prop_jam_15.png", 200, 200, 100, 100, 0.00135),
            "sepatu_merah": ("prop_sepatu_merah.png", 240, 170, 120, 88, 0.00180),
        }
        fn, w, h, px, py, s_px = fb_map[kunci_p]
        m = bahan_sprite_hd(self._dasar, self.dir_prop_fb, f"m_{self.nama}_{tag}_{kunci_p}", fn, 0.16, 0.02, rough=0.52)
        return bidang_berisi(self._dasar, f"{self.nama}_{tag}_{kunci_p}", w, h, px, py, m, induk, (0, -0.018, 0), s_px * sc, tebal=0.008, seg_x=4, seg_z=4)

    def atur(
        self,
        lok=(0, 0, 0),
        arah=0,
        hadapan="depan",
        balik_x=False,
        ekspresi="senyum",
        kedip=False,
        bahu_r=14,
        siku_r=12,
        bahu_l=-14,
        siku_l=-12,
        kaki_l=3,
        kaki_r=-3,
        kepala=0,
        napas=0.0,
        condong=0.0,
        skala_badan=(1.0, 1.0),
        bahu_angkat=0.0,
        geser_x=0.0,
        pinggul_dz=0.0,
        tanam_kaki=True,
        rot_prop_r=0.0,
        rot_prop_l=0.0,
    ):
        self.akar.location = lok
        sx_a = -self.skala if balik_x else self.skala
        self.akar.scale = (sx_a, self.skala, self.skala)
        self.akar.rotation_euler = (0, 0, math.radians(arah))

        if tanam_kaki:
            c_r = math.cos(math.radians(abs(kaki_r)))
            c_l = math.cos(math.radians(abs(kaki_l)))
            hip_z = self.HIP_Z * max(c_r, c_l) + pinggul_dz
        else:
            hip_z = self.HIP_Z + pinggul_dz
        self.pinggul.location = (geser_x, 0.0, hip_z)

        # Skala bayangan kontak mengikuti ketinggian badan
        h_air = max(0.0, float(lok[2]) + pinggul_dz)
        bay_k = max(0.65, 1.0 - h_air * 0.45)
        self.bay.scale = (1.22 * bay_k, 0.48 * bay_k, 0.01)

        bsx, bsz = float(skala_badan[0]), float(skala_badan[1])
        self.tubuh.location = (0.0, 0.0, napas)
        self.tubuh.rotation_euler = (0.0, math.radians(condong), 0.0)
        self.tubuh.scale = (bsx, 1.0, bsz)

        # Kompensasi kepala 60% agar kepala tetap proporsional namun ikut kenyal lembut!
        h_sx = 1.0 + (1.0 / max(0.75, bsx) - 1.0) * 0.60
        h_sz = 1.0 + (1.0 / max(0.75, bsz) - 1.0) * 0.60
        self.leher.scale = (h_sx, 1.0, h_sz)

        h_eff = hadapan if hadapan in self.badan else "depan"
        if h_eff == "samping":
            self.kaki_r.location = (0.010, -0.026, 0.0)
            self.kaki_l.location = (-0.010, 0.022, 0.0)
            self.bahu_r.location = (-0.032, -0.046, 0.336 + bahu_angkat)
            self.bahu_l.location = (0.032, 0.022, 0.336 + bahu_angkat)
            self.leher.location = (0.020, -0.018, 0.438)
        elif h_eff == "belakang":
            self.kaki_r.location = (-0.082, 0.014, 0.0)
            self.kaki_l.location = (0.082, 0.014, 0.0)
            self.bahu_r.location = (-0.150, 0.016, 0.336 + bahu_angkat)
            self.bahu_l.location = (0.150, 0.016, 0.336 + bahu_angkat)
            self.leher.location = (0.0, -0.012, 0.435)
        else:
            self.kaki_r.location = (-0.082, 0.014, 0.0)
            self.kaki_l.location = (0.082, 0.014, 0.0)
            self.bahu_r.location = (-0.150, -0.042, 0.336 + bahu_angkat)
            self.bahu_l.location = (0.150, -0.040, 0.336 + bahu_angkat)
            self.leher.location = (0.0, -0.018, 0.435)

        self.kaki_r.rotation_euler = (0.0, math.radians(kaki_r), 0.0)
        self.kaki_l.rotation_euler = (0.0, math.radians(kaki_l), 0.0)
        self.bahu_r.rotation_euler = (0.0, math.radians(bahu_r), 0.0)
        self.siku_r.rotation_euler = (0.0, math.radians(siku_r), 0.0)
        self.bahu_l.rotation_euler = (0.0, math.radians(bahu_l), 0.0)
        self.siku_l.rotation_euler = (0.0, math.radians(siku_l), 0.0)
        self.leher.rotation_euler = (0.0, math.radians(kepala), 0.0)

        if self.prop_r:
            self.prop_r.rotation_euler = (0, math.radians(-(bahu_r + siku_r) + rot_prop_r), 0)
            self.prop_r.hide_render = (h_eff == "belakang")
        if self.prop_l:
            self.prop_l.rotation_euler = (0, math.radians(-(bahu_l + siku_l) + rot_prop_l), 0)
            self.prop_l.hide_render = (h_eff == "belakang")

        for k, o in self.badan.items():
            o.hide_render = o.hide_viewport = (k != h_eff)

        for k, (or_, ol_) in self.kaki_meshes.items():
            semb = (k != h_eff)
            or_.hide_render = or_.hide_viewport = semb
            ol_.hide_render = ol_.hide_viewport = semb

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


# ---------------- HELPER GERAK SELURUH TUBUH (MURNI BERBASIS WAKTU t) ----------------
def napas_berisi(t, freq=0.45, amp=0.022, fase=0.0):
    """Napas dada volume-preserving: tarik napas mengembang & bahu sedikit terangkat."""
    s = math.sin((t * freq * 2.0 * math.pi) + fase)
    sz = 1.0 + amp * s
    sx = 1.0 / math.sqrt(sz)
    return dict(
        napas=0.010 * (s * 0.5 + 0.5),
        skala_badan=(sx, sz),
        bahu_angkat=0.008 * (s * 0.5 + 0.5),
    )


def ekspresi_bicara(t, fase=0.0, intensitas=1.0, condong_dasar=0.0):
    """Gaya bicara hidup: condong badan, squash-stretch dada, bahu aktif, kepala follow-through."""
    w = t * 2.0 * math.pi + fase
    k = float(intensitas)
    sz = 1.0 + 0.024 * k * math.sin(w * 1.15)
    sx = 1.0 / math.sqrt(sz)
    return dict(
        condong=condong_dasar + 3.6 * k * math.sin(w * 0.55),
        skala_badan=(sx, sz),
        bahu_angkat=0.010 * k * (0.5 + 0.5 * math.sin(w * 0.90)),
        kepala=4.8 * k * math.sin(w * 0.55 - 0.52),
        napas=0.012 * k * abs(math.sin(w * 0.55)),
    )


def siklus_jalan_berisi(t, freq=2.4, amp=21.0, waddle=3.5):
    """Siklus jalan 2.5D hidup dengan waddle pinggul, squash kontak, & kepala follow-through."""
    w = t * freq * 2.0 * math.pi
    s = math.sin(w)
    sz = 1.0 + 0.028 * math.sin(2.0 * w - 0.35)
    sx = 1.0 / math.sqrt(sz)
    return dict(
        kaki_r=amp * s,
        kaki_l=-amp * s,
        bahu_r=-amp * 0.85 * s + 10.0,
        siku_r=26.0 + 10.0 * max(0.0, -s),
        bahu_l=amp * 0.85 * s - 10.0,
        siku_l=-26.0 - 10.0 * max(0.0, s),
        condong=waddle * s,
        geser_x=0.018 * s,
        pinggul_dz=0.012 * abs(s),
        skala_badan=(sx, sz),
        bahu_angkat=0.008 * abs(s),
        kepala=-2.8 * math.sin(w - 0.45),
        tanam_kaki=True,
    )


def siklus_lari_samping(t, freq=2.7, amp_kaki=26.0):
    """Lari samping ke KANAN (+X) biomekanis: condong depan, siku menekuk berlawanan, kaki menapak."""
    w = t * freq * 2.0 * math.pi
    s = math.sin(w)
    sz = 1.0 + 0.042 * math.sin(2.0 * w - 0.35)
    sx = 1.0 / math.sqrt(sz)
    return dict(
        kaki_r=amp_kaki * s,
        kaki_l=-amp_kaki * s,
        bahu_r=-34.0 * s + 6.0,
        siku_r=-46.0 - 18.0 * max(0.0, s),
        bahu_l=34.0 * s + 6.0,
        siku_l=-46.0 - 18.0 * max(0.0, -s),
        condong=7.5 + 2.2 * math.sin(2.0 * w),
        pinggul_dz=0.022 * max(0.0, math.sin(2.0 * w - 0.5)),
        skala_badan=(sx, sz),
        bahu_angkat=0.012 * abs(s),
        kepala=3.0 + 4.5 * math.sin(2.0 * (w - 0.55)),
        tanam_kaki=True,
    )


def reaksi_berisi(t, t0, jenis="kaget"):
    """Anticipation, impact squash & overshoot recovery murni dari selisih waktu dt = t - t0."""
    dt = t - t0
    if dt < 0.0:
        return dict(skala_badan=(1.0, 1.0), condong=0.0, bahu_angkat=0.0, pinggul_dz=0.0)
    if jenis == "rem":
        # Pengereman mendadak: condong belakang -6°, squash dalam 0.90 -> pulih kenyal!
        env = math.exp(-dt * 4.5)
        osc = math.cos(dt * 12.0) * env
        sz = 1.0 - 0.10 * osc
        sx = 1.0 / math.sqrt(max(0.75, sz))
        return dict(
            skala_badan=(sx, sz),
            condong=-6.0 * env,
            bahu_angkat=0.024 * env,
            pinggul_dz=-0.018 * max(0.0, osc),
        )
    if jenis == "panik":
        # Bahu terangkat tinggi + getar dada cepat panik
        sh = math.sin(t * 26.0)
        sz = 1.0 + 0.025 * sh
        return dict(
            skala_badan=(1.0 / math.sqrt(sz), sz),
            bahu_angkat=0.026 + 0.006 * abs(sh),
            condong=4.5 + 2.5 * math.sin(t * 14.0),
            pinggul_dz=0.010 * abs(math.sin(t * 13.0)),
        )
    if jenis == "loncat":
        # Anticipation squash 0.12s -> stretch lompat -> mendarat kenyal
        if dt < 0.12:
            u = dt / 0.12
            sz = 1.0 - 0.08 * math.sin(u * math.pi)
            return dict(skala_badan=(1.0 / math.sqrt(sz), sz), bahu_angkat=-0.010 * u, pinggul_dz=0.0, condong=-2.5 * u)
        dl = dt - 0.12
        env = math.exp(-dl * 4.8)
        sz = 1.0 + 0.09 * math.sin(dl * 14.0) * env
        return dict(
            skala_badan=(1.0 / math.sqrt(sz), sz),
            bahu_angkat=0.022 * env,
            pinggul_dz=0.055 * math.sin(min(math.pi, dl * 7.5)) * env,
            condong=-4.0 * env,
        )
    # Default: "kaget" (lonjakan kaget + recoil mundur)
    env = math.exp(-dt * 4.2)
    sz = 1.0 + 0.08 * math.sin(dt * 15.0) * env
    return dict(
        skala_badan=(1.0 / math.sqrt(sz), sz),
        bahu_angkat=0.028 * env,
        condong=-4.8 * env,
        pinggul_dz=0.026 * max(0.0, math.sin(min(math.pi, dt * 8.0))) * env,
    )

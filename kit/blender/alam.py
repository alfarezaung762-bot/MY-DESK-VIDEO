"""Modul ekosistem angin organik, pencahayaan Opsi 2 High-Key (Khronos PBR Neutral),
& botani 3D sprig HD 1024px (Blender 5.2 EEVEE).

Pembaruan v5:
- Pencahayaan pagi/siang default: Opsi 2 — Pagi Segar High-Key (Khronos PBR Neutral,
  look="None", nol kabut/mist agar sangat jernih seperti @GarisPustaka).
- WAJIB panggil `terapkan_view(bpy.context.scene)` SETELAH `dasar.siapkan(...)` karena
  `dasar.siapkan(...)` menimpa `view_transform` kembali ke AgX.
- Botani 3D berbasis tekstur 1024x1024 edge-bled (explore/cache/botani_hd/) yang dipasang
  pada lembar ranting/pelepah 3D lengkung (bmesh) — bukan poligon daun raksasa kaku!
- Shader cutout alpha + translucent anti-bug: Principled(Alpha=1.0) + Translucent -> MixShader 1,
  lalu dipotong BsdfTransparent lewat Math(GREATER_THAN, tex.Alpha, 0.45) + surface_render_method="DITHERED".
"""
import math
import os
import random
import bpy
import bmesh
from mathutils import Euler, Vector

ROOT_KIT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEFAULT_BOT_DIR = os.path.join(ROOT_KIT, "explore", "cache", "botani_hd")


class SistemAngin:
    """Penggerak angin lembut multi-frekuensi berbeda fase spasial (tanpa menggeser akar/posisi)."""

    def __init__(self, benih=17):
        self._items = []
        self._rng = random.Random(benih)

    def _base_euler(self, obj):
        r = obj.rotation_euler
        return (float(r[0]), float(r[1]), float(r[2]))

    def _fase_otomatis(self, obj, fase):
        base = self._rng.uniform(0.0, 6.283) if fase is None else float(fase)
        loc = obj.location
        return base + float(loc[0]) * 0.28 + float(loc[1]) * 0.22

    def daftar_tajuk(self, obj, kuat=1.0, fase=None):
        """Tajuk pohon & kanopi atas pemancar bayangan dappled real-time."""
        if obj is not None:
            self._items.append((obj, self._base_euler(obj), "tajuk", float(kuat), self._fase_otomatis(obj, fase)))

    def daftar_semak(self, obj, kuat=1.0, fase=None):
        """Semak, pakis, monstera, heliconia, dan rumpun rumput berakar di tanah."""
        if obj is not None:
            self._items.append((obj, self._base_euler(obj), "semak", float(kuat), self._fase_otomatis(obj, fase)))

    def daftar_sulur(self, obj, kuat=1.0, fase=None):
        """Sulur gantung ber-pivot di atas (ayunan pendulum lambat)."""
        if obj is not None:
            self._items.append((obj, self._base_euler(obj), "sulur", float(kuat), self._fase_otomatis(obj, fase)))

    def daftar_bendera(self, obj, kuat=1.0, fase=None):
        """Bendera/pennant panggung berkibar serempak mengikuti arah angin."""
        if obj is not None:
            self._items.append((obj, self._base_euler(obj), "bendera", float(kuat), self._fase_otomatis(obj, fase)))

    def __len__(self):
        return len(self._items)

    def perbarui(self, t, kekuatan=1.0):
        """Perbarui rotasi semua elemen terdaftar secara murni dari waktu t (zero drift)."""
        k_g = float(kekuatan)
        for obj, (rx0, ry0, rz0), jenis, kuat, fase in self._items:
            k = k_g * kuat
            gust = 0.68 + 0.32 * math.sin(t * 0.65 + fase * 0.40)
            w1 = math.sin(t * 1.55 + fase)
            w2 = 0.34 * math.sin(t * 3.65 + fase * 1.73)
            sway = (w1 + w2) * gust * k

            if jenis == "tajuk":
                drx = math.radians(2.6 * sway)
                dry = math.radians(3.2 * (0.7 * w1 - 0.3 * w2) * gust * k)
                drz = math.radians(1.6 * math.sin(t * 1.12 + fase * 0.85) * gust * k)
            elif jenis == "semak":
                drx = math.radians(3.4 * sway)
                dry = math.radians(4.4 * (0.8 * math.sin(t * 1.85 + fase + 0.6) + 0.25 * w2) * gust * k)
                drz = math.radians(1.3 * w1 * gust * k)
            elif jenis == "sulur":
                lag = fase - 0.55
                ps = (math.sin(t * 1.18 + lag) + 0.28 * math.sin(t * 2.55 + lag * 1.4)) * gust * k
                drx = math.radians(5.4 * ps)
                dry = math.radians(6.2 * math.sin(t * 0.96 + lag + 0.8) * gust * k)
                drz = 0.0
            else:
                fl = (math.sin(t * 3.40 + fase) + 0.42 * math.sin(t * 6.80 + fase * 1.3)) * gust * k
                drx = math.radians(8.2 * fl)
                dry = math.radians(2.4 * math.sin(t * 2.20 + fase) * gust * k)
                drz = math.radians(5.6 * math.cos(t * 2.95 + fase * 0.9) * gust * k)

            obj.rotation_euler = (rx0 + drx, ry0 + dry, rz0 + drz)


def buat_matahari_visual(
    dasar_mod,
    azim_deg=34.0,
    elev_deg=21.0,
    jarak=145.0,
    radius=6.8,
    warna="#FFFDF8",
    kuat=10.0,
):
    """Piringan matahari lembut di langit atas untuk memicu bloom/halation tipis natural."""
    az = math.radians(azim_deg)
    el = math.radians(elev_deg)
    hor = jarak * math.cos(el)
    pos = (hor * math.sin(az), hor * math.cos(az), jarak * math.sin(el))
    m_sun = dasar_mod.bahan_nyala("sun-orb-vis", warna, kuat, 1.0)
    orb = dasar_mod.bola(pos, radius, m_sun, seg=18)
    orb.visible_shadow = False
    return orb


def _pasang_bloom_netral(kuat=0.18, batas=1.28, ukuran=0.48):
    """Compositor Opsi 2 High-Key bersih: Glare Fog Glow lembut tanpa tint ColorBalance/mist."""
    sc = bpy.context.scene
    sc.use_nodes = True
    ng = bpy.data.node_groups.new("CompOpsi2", "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    sc.compositing_node_group = ng
    rl = ng.nodes.new("CompositorNodeRLayers")
    gl = ng.nodes.new("CompositorNodeGlare")
    for k, v in (("Type", "Fog Glow"), ("Quality", "Medium"), ("Threshold", batas), ("Strength", kuat), ("Size", ukuran)):
        if k in gl.inputs:
            gl.inputs[k].default_value = v
    out = ng.nodes.new("NodeGroupOutput")
    ng.links.new(rl.outputs["Image"], gl.inputs["Image"])
    ng.links.new(gl.outputs["Image"], out.inputs["Image"])


def _tandai_view(vt, look, exp):
    sc = bpy.context.scene
    sc["alam_vt"] = vt
    sc["alam_look"] = look
    sc["alam_exp"] = float(exp)
    terapkan_view(sc, vt, look, exp)


def terapkan_view(sc=None, vt=None, look=None, exp=None):
    """Terapkan color management yang disimpan `pasang_cahaya_natural`.

    PENTING: Panggil fungsi ini TEPAT SETELAH `dasar.siapkan(...)` karena `dasar.siapkan(...)`
    selalu menimpa `view_transform` kembali ke AgX dan exposure ke 0.22.
    """
    if sc is None:
        sc = bpy.context.scene
    vt_u = vt if vt is not None else sc.get("alam_vt", "Khronos PBR Neutral")
    look_u = look if look is not None else sc.get("alam_look", "None")
    exp_u = float(exp if exp is not None else sc.get("alam_exp", 0.20))
    sc.view_settings.view_transform = vt_u
    try:
        sc.view_settings.look = look_u
    except TypeError:
        sc.view_settings.look = "None"
    sc.view_settings.exposure = exp_u
    return vt_u, look_u, exp_u


def pasang_cahaya_natural(dasar_mod, mode="siang_cerah", nyala_matahari=None, matahari_visual=True):
    """Preset pencahayaan Opsi 2 High-Key (Khronos PBR Neutral, nol kabut) & mode suasana lain.

    Mode cerah default (Khronos PBR Neutral, nol kabut/mist):
    - "rimba_pagi"   : persis Opsi 2 yang disetujui pemilik (exp=0.20, sun=7.4, #FFFDF8 + #CFE8FF)
    - "siang_cerah"  : plaza luar ruangan terbuka (exp=0.08, sun=6.2 — putih tidak pecah/blowout!)
    - "aerial_cerah" : shot top-down kanopi Amazon (exp=0.12, sun=6.6)
    Mode suasana dramatis (AgX - Punchy): "mendung", "malam", "fajar".
    """
    if mode == "rimba_pagi":
        dasar_mod.langit(atas="#62B2F5", bawah="#EDF7FF", awan=(0.56, 0.78), kuat=1.35, benih=2.0)
        e_sun = 7.4 if nyala_matahari is None else nyala_matahari
        dasar_mod.matahari(e_sun, "#FFFDF8", (46, 0, 48), 1.4)
        dasar_mod.lampu((-2.2, -3.8, 3.4), (0.2, 0.8, 1.2), 120.0, 5.0, "#CFE8FF")
        _pasang_bloom_netral(kuat=0.18, batas=1.28, ukuran=0.48)
        _tandai_view("Khronos PBR Neutral", "None", 0.20)
        return dict(mode=mode, vt="Khronos PBR Neutral", look="None", exp=0.20,
                    debu_warna="#F8FDFF", debu_kuat=2.8, debu_skala=0.013)

    if mode == "siang_cerah":
        dasar_mod.langit(atas="#56A8F4", bawah="#E8F5FF", awan=(0.54, 0.78), kuat=1.12, benih=1.5)
        e_sun = 6.2 if nyala_matahari is None else nyala_matahari
        dasar_mod.matahari(e_sun, "#FFFDF6", (48, 0, 46), 1.5)
        dasar_mod.lampu((-3.5, -5.5, 5.2), (0.0, 1.5, 1.2), 95.0, 6.0, "#CBE6FF")
        if matahari_visual:
            buat_matahari_visual(dasar_mod, azim_deg=34.0, elev_deg=21.0, jarak=145.0, radius=6.4, warna="#FFFDF8", kuat=10.0)
        _pasang_bloom_netral(kuat=0.15, batas=1.32, ukuran=0.46)
        _tandai_view("Khronos PBR Neutral", "None", 0.08)
        return dict(mode=mode, vt="Khronos PBR Neutral", look="None", exp=0.08,
                    debu_warna="#F8FCFF", debu_kuat=2.2, debu_skala=0.012)

    if mode == "aerial_cerah":
        dasar_mod.langit(atas="#62B2F5", bawah="#EDF7FF", awan=(0.52, 0.80), kuat=1.15, benih=2.0)
        e_sun = 6.6 if nyala_matahari is None else nyala_matahari
        dasar_mod.matahari(e_sun, "#FFFDF8", (50, 0, 56), 1.4)
        _pasang_bloom_netral(kuat=0.16, batas=1.28, ukuran=0.44)
        _tandai_view("Khronos PBR Neutral", "None", 0.12)
        return dict(mode=mode, vt="Khronos PBR Neutral", look="None", exp=0.12,
                    debu_warna="#F8FCFF", debu_kuat=1.8, debu_skala=0.012)

    if mode == "mendung":
        dasar_mod.langit_fisik(elevasi_deg=14.0, putar_deg=66.0, kuat=0.08, udara=1.60, ozon=2.2, awan=(0.30, 0.62))
        e_sun = 4.6 if nyala_matahari is None else nyala_matahari
        dasar_mod.matahari(e_sun, "#B8D0E6", (56, 0, 66), 2.2)
        dasar_mod.lampu((-2.2, -3.8, 3.0), (0.2, 0.8, 1.2), 105.0, 4.5, "#A6C4DD")
        dasar_mod.kabut_volumetrik("#AEC4D4", rapat=0.014, anisotropi=0.68, akhir=26.0, kotak_=((-14.0, -3.5, 0.05), (14.0, 19.0, 10.5)), bayangan=True)
        dasar_mod.pasang_atmosfer(
            kuat_bloom=0.26, batas=1.12, ukuran=0.44,
            lift=(0.93, 0.97, 1.05, 1.0), gamma=(1.00, 1.01, 1.02, 1.0), gain=(0.96, 1.00, 1.04, 1.0),
            mist_mulai=9.0, mist_dalam=25.0, mist_warna="#9AB0BF", mist_kuat=0.30,
        )
        _tandai_view("AgX", "AgX - Punchy", 0.22)
        return dict(mode=mode, vt="AgX", look="AgX - Punchy", exp=0.22,
                    debu_warna="#D6E9FA", debu_kuat=2.2, debu_skala=0.015)

    if mode == "malam":
        dasar_mod.langit(atas="#153263", bawah="#2E5490", awan=(0.55, 0.85), kuat=1.35, benih=3.0)
        e_sun = 6.2 if nyala_matahari is None else nyala_matahari
        dasar_mod.matahari(e_sun, "#A8C8FF", (54, 0, 62), 1.6)
        dasar_mod.lampu((-2.2, -3.8, 2.8), (0.2, 0.8, 1.2), 185.0, 4.0, "#7EB0F5")
        dasar_mod.kabut_volumetrik("#5C85C8", rapat=0.011, anisotropi=0.72, akhir=26.0, kotak_=((-14.0, -3.5, 0.05), (14.0, 19.0, 10.5)), bayangan=True)
        dasar_mod.pasang_atmosfer(
            kuat_bloom=0.38, batas=1.05, ukuran=0.48,
            lift=(0.94, 0.98, 1.06, 1.0), gamma=(1.03, 1.04, 1.06, 1.0), gain=(0.95, 1.02, 1.12, 1.0),
            mist_mulai=8.0, mist_dalam=25.0, mist_warna="#3A5F99", mist_kuat=0.24,
        )
        _tandai_view("AgX", "AgX - Punchy", 0.22)
        return dict(mode=mode, vt="AgX", look="AgX - Punchy", exp=0.22,
                    debu_warna="#C8FF9E", debu_kuat=6.2, debu_skala=0.022)

    if mode == "fajar":
        dasar_mod.langit_fisik(elevasi_deg=10.0, putar_deg=56.0, kuat=0.14, udara=1.50, ozon=2.5, awan=(0.50, 0.78))
        e_sun = 10.6 if nyala_matahari is None else nyala_matahari
        dasar_mod.matahari(e_sun, "#FFC485", (68, 0, 56), 1.6)
        dasar_mod.lampu((-2.2, -3.8, 2.8), (0.2, 0.8, 1.2), 125.0, 4.2, "#C4DDF0")
        dasar_mod.kabut_volumetrik("#FFDDB5", rapat=0.012, anisotropi=0.72, akhir=26.0, kotak_=((-14.0, -3.5, 0.05), (14.0, 19.0, 10.5)), bayangan=True)
        dasar_mod.pasang_atmosfer(
            kuat_bloom=0.34, batas=1.08, ukuran=0.48,
            lift=(0.96, 0.98, 1.03, 1.0), gamma=(1.02, 1.01, 0.99, 1.0), gain=(1.08, 1.01, 0.92, 1.0),
            mist_mulai=9.0, mist_dalam=25.0, mist_warna="#EAD9C4", mist_kuat=0.26,
        )
        _tandai_view("AgX", "AgX - Punchy", 0.22)
        return dict(mode=mode, vt="AgX", look="AgX - Punchy", exp=0.22,
                    debu_warna="#FFE4B0", debu_kuat=4.0, debu_skala=0.017)

    raise ValueError(f"Mode cahaya tidak dikenal: {mode!r}")


# ---------------- MATERIAL PBR HD (BOTANI CUTOUT, KULIT KAYU, TANAH, PAVING, BATU) ----------------
def _load_img(path, colorspace="sRGB", alpha_mode="STRAIGHT"):
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Tekstur HD belum ada: {path}\nJalankan: uv run kit/blender/buat_tekstur_botani.py"
        )
    img = bpy.data.images.load(path, check_existing=True)
    img.alpha_mode = alpha_mode
    try:
        img.colorspace_settings.name = colorspace
    except TypeError:
        pass
    return img


def bahan_sprig_botani(
    dasar_mod,
    nama,
    albedo_path,
    bump_path=None,
    rough=0.32,
    coat=0.55,
    trans=0.24,
    tip_trans="#B8F050",
    hue_var=0.025,
    val_var=0.20,
    sat=1.04,
):
    """Shader cutout daun 1024px anti-bug (Translucent + Transparent terpisah, DITHERED)."""
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = _load_img(albedo_path, "sRGB", "STRAIGHT")
    tex.extension = "CLIP"

    # Variasi hue & value halus antar objek lewat ObjectInfo.Random
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    mr_h = nt.nodes.new("ShaderNodeMapRange")
    mr_h.inputs["To Min"].default_value = 0.5 - hue_var
    mr_h.inputs["To Max"].default_value = 0.5 + hue_var
    nt.links.new(oi.outputs["Random"], mr_h.inputs["Value"])

    mr_v = nt.nodes.new("ShaderNodeMapRange")
    mr_v.inputs["To Min"].default_value = 1.0 - val_var
    mr_v.inputs["To Max"].default_value = 1.0 + val_var
    nt.links.new(oi.outputs["Random"], mr_v.inputs["Value"])

    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = sat
    nt.links.new(mr_h.outputs["Result"], hsv.inputs["Hue"])
    nt.links.new(mr_v.outputs["Result"], hsv.inputs["Value"])
    nt.links.new(tex.outputs["Color"], hsv.inputs["Color"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Alpha"].default_value = 1.0  # PENTING: alpha dikendalikan MixShader 2 di bawah!
    b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.45
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.22
    nt.links.new(hsv.outputs["Color"], b.inputs["Base Color"])

    tl = nt.nodes.new("ShaderNodeBsdfTranslucent")
    mx_t = nt.nodes.new("ShaderNodeMix")
    mx_t.data_type = "RGBA"
    mx_t.blend_type = "MULTIPLY"
    mx_t.inputs["Factor"].default_value = 0.35
    mx_t.inputs[7].default_value = (*dasar_mod.hx(tip_trans), 1.0)
    nt.links.new(hsv.outputs["Color"], mx_t.inputs[6])
    nt.links.new(mx_t.outputs[2], tl.inputs["Color"])

    if bump_path and os.path.exists(bump_path):
        tb = nt.nodes.new("ShaderNodeTexImage")
        tb.image = _load_img(bump_path, "Non-Color", "NONE")
        tb.extension = "CLIP"
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = 0.28
        bp.inputs["Distance"].default_value = 0.015
        nt.links.new(tb.outputs["Color"], bp.inputs["Height"])
        nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        nt.links.new(bp.outputs["Normal"], tl.inputs["Normal"])

    # MixShader 1: Principled + Translucent -> leaf_surface
    mx_leaf = nt.nodes.new("ShaderNodeMixShader")
    mx_leaf.inputs["Fac"].default_value = trans
    nt.links.new(b.outputs["BSDF"], mx_leaf.inputs[1])
    nt.links.new(tl.outputs["BSDF"], mx_leaf.inputs[2])

    # MixShader 2: Transparent (slot 1) vs leaf_surface (slot 2) dipotong alpha > 0.45
    gt = nt.nodes.new("ShaderNodeMath")
    gt.operation = "GREATER_THAN"
    gt.inputs[1].default_value = 0.45
    nt.links.new(tex.outputs["Alpha"], gt.inputs[0])

    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx_cut = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(gt.outputs["Value"], mx_cut.inputs["Fac"])
    nt.links.new(tr.outputs["BSDF"], mx_cut.inputs[1])
    nt.links.new(mx_leaf.outputs["Shader"], mx_cut.inputs[2])
    nt.links.new(mx_cut.outputs["Shader"], out.inputs["Surface"])

    m.surface_render_method = "DITHERED"
    m.use_backface_culling = False
    return m


def bahan_kulit_kayu_hd(dasar_mod, nama="bark-hd", dir_bot=None, skala_uv=(2.8, 5.2, 2.8), lumut_atas="#2F7226"):
    """Kulit kayu beralur dalam 1024px seamless REPEAT + bump 0.42 + AO + lumut sisi atas."""
    dir_b = dir_bot or DEFAULT_BOT_DIR
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = skala_uv
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    t_col = nt.nodes.new("ShaderNodeTexImage")
    t_col.image = _load_img(os.path.join(dir_b, "kulit_kayu.png"), "sRGB", "NONE")
    t_col.projection = "BOX"
    t_col.projection_blend = 0.25
    t_col.extension = "REPEAT"
    nt.links.new(mp.outputs["Vector"], t_col.inputs["Vector"])

    t_bmp = nt.nodes.new("ShaderNodeTexImage")
    t_bmp.image = _load_img(os.path.join(dir_b, "kulit_kayu_bump.png"), "Non-Color", "NONE")
    t_bmp.projection = "BOX"
    t_bmp.projection_blend = 0.25
    t_bmp.extension = "REPEAT"
    nt.links.new(mp.outputs["Vector"], t_bmp.inputs["Vector"])

    c_out = t_col.outputs["Color"]
    if lumut_atas:
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.elements[0].position, rp.color_ramp.elements[0].color = 0.58, (0, 0, 0, 1)
        rp.color_ramp.elements[1].position, rp.color_ramp.elements[1].color = 0.85, (1, 1, 1, 1)
        mx_m = nt.nodes.new("ShaderNodeMix")
        mx_m.data_type = "RGBA"
        mx_m.inputs[7].default_value = (*dasar_mod.hx(lumut_atas), 1.0)
        nt.links.new(geo.outputs["Normal"], sep.inputs[0])
        nt.links.new(sep.outputs["Z"], rp.inputs[0])
        nt.links.new(rp.outputs["Color"], mx_m.inputs["Factor"])
        nt.links.new(c_out, mx_m.inputs[6])
        c_out = mx_m.outputs[2]

    nao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    nao.samples = 10
    nao.inputs["Distance"].default_value = 0.55
    mx_ao = nt.nodes.new("ShaderNodeMix")
    mx_ao.data_type = "RGBA"
    mx_ao.blend_type = "MULTIPLY"
    mx_ao.inputs["Factor"].default_value = 0.55
    nt.links.new(c_out, mx_ao.inputs[6])
    nt.links.new(nao.outputs["AO"], mx_ao.inputs[7])

    mr_r = nt.nodes.new("ShaderNodeMapRange")
    mr_r.inputs["To Min"].default_value = 0.72
    mr_r.inputs["To Max"].default_value = 0.92
    nt.links.new(t_bmp.outputs["Color"], mr_r.inputs["Value"])

    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.62
    bp.inputs["Distance"].default_value = 0.045
    nt.links.new(t_bmp.outputs["Color"], bp.inputs["Height"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(mx_ao.outputs[2], b.inputs["Base Color"])
    nt.links.new(mr_r.outputs["Result"], b.inputs["Roughness"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def bahan_tanah_hutan_hd(dasar_mod, nama="tanah-hutan-hd", dir_bot=None, skala_tile=0.22):
    """Tanah hutan tropis 1024px seamless REPEAT + bump + roughness genangan cermin (NOL mirror seam!)."""
    dir_b = dir_bot or DEFAULT_BOT_DIR
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (skala_tile, skala_tile, skala_tile)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    t_col = nt.nodes.new("ShaderNodeTexImage")
    t_col.image = _load_img(os.path.join(dir_b, "tanah_hutan_hd.png"), "sRGB", "NONE")
    t_col.extension = "REPEAT"
    nt.links.new(mp.outputs["Vector"], t_col.inputs["Vector"])

    t_bmp = nt.nodes.new("ShaderNodeTexImage")
    t_bmp.image = _load_img(os.path.join(dir_b, "tanah_hutan_hd_bump.png"), "Non-Color", "NONE")
    t_bmp.extension = "REPEAT"
    nt.links.new(mp.outputs["Vector"], t_bmp.inputs["Vector"])

    t_rgh = nt.nodes.new("ShaderNodeTexImage")
    t_rgh.image = _load_img(os.path.join(dir_b, "tanah_hutan_hd_rough.png"), "Non-Color", "NONE")
    t_rgh.extension = "REPEAT"
    nt.links.new(mp.outputs["Vector"], t_rgh.inputs["Vector"])

    nao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    nao.samples = 10
    nao.inputs["Distance"].default_value = 0.65
    mx_ao = nt.nodes.new("ShaderNodeMix")
    mx_ao.data_type = "RGBA"
    mx_ao.blend_type = "MULTIPLY"
    mx_ao.inputs["Factor"].default_value = 0.48
    nt.links.new(t_col.outputs["Color"], mx_ao.inputs[6])
    nt.links.new(nao.outputs["AO"], mx_ao.inputs[7])

    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.34
    bp.inputs["Distance"].default_value = 0.025
    nt.links.new(t_bmp.outputs["Color"], bp.inputs["Height"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = 0.52
    if "Coat Weight" in b.inputs:
        # Genangan air mengilap alami (roughness rendah)
        mr_c = nt.nodes.new("ShaderNodeMapRange")
        mr_c.inputs["From Min"].default_value = 0.08
        mr_c.inputs["From Max"].default_value = 0.45
        mr_c.inputs["To Min"].default_value = 0.85
        mr_c.inputs["To Max"].default_value = 0.05
        nt.links.new(t_rgh.outputs["Color"], mr_c.inputs["Value"])
        nt.links.new(mr_c.outputs["Result"], b.inputs["Coat Weight"])
        b.inputs["Coat Roughness"].default_value = 0.04
    nt.links.new(mx_ao.outputs[2], b.inputs["Base Color"])
    nt.links.new(t_rgh.outputs["Color"], b.inputs["Roughness"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def bahan_paving_plaza_hd(dasar_mod, nama="plaza-paving-hd"):
    """Paving block batu interlocking @GarisPustaka dengan celah mortar gelap & micro-grain bump."""
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0, 1.0, 1.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])

    brk = nt.nodes.new("ShaderNodeTexBrick")
    brk.offset = 0.5
    brk.squash = 1.0
    brk.inputs["Color1"].default_value = (*dasar_mod.hx("#CEC5B8"), 1.0)
    brk.inputs["Color2"].default_value = (*dasar_mod.hx("#B9B2A8"), 1.0)
    brk.inputs["Mortar"].default_value = (*dasar_mod.hx("#5D646D"), 1.0)
    brk.inputs["Scale"].default_value = 2.65
    brk.inputs["Mortar Size"].default_value = 0.022
    brk.inputs["Mortar Smooth"].default_value = 0.16
    brk.inputs["Bias"].default_value = 0.0
    brk.inputs["Brick Width"].default_value = 0.65
    brk.inputs["Row Height"].default_value = 0.34
    nt.links.new(mp.outputs["Vector"], brk.inputs["Vector"])

    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 42.0
    nz.inputs["Detail"].default_value = 8.0
    nz.inputs["Roughness"].default_value = 0.68
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])

    mx_g = nt.nodes.new("ShaderNodeMix")
    mx_g.data_type = "RGBA"
    mx_g.blend_type = "MULTIPLY"
    mx_g.inputs["Factor"].default_value = 0.22
    nt.links.new(brk.outputs["Color"], mx_g.inputs[6])
    nt.links.new(nz.outputs["Color"], mx_g.inputs[7])

    nao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    nao.samples = 10
    nao.inputs["Distance"].default_value = 0.65
    mx_ao = nt.nodes.new("ShaderNodeMix")
    mx_ao.data_type = "RGBA"
    mx_ao.blend_type = "MULTIPLY"
    mx_ao.inputs["Factor"].default_value = 0.45
    nt.links.new(mx_g.outputs[2], mx_ao.inputs[6])
    nt.links.new(nao.outputs["AO"], mx_ao.inputs[7])

    # Mortar rendah, batu menonjol + butiran pasir halus
    inv_m = nt.nodes.new("ShaderNodeMath")
    inv_m.operation = "SUBTRACT"
    inv_m.inputs[0].default_value = 1.0
    nt.links.new(brk.outputs["Fac"], inv_m.inputs[1])
    add_h = nt.nodes.new("ShaderNodeMath")
    add_h.operation = "MULTIPLY_ADD"
    add_h.inputs[1].default_value = 0.24
    nt.links.new(nz.outputs["Fac"], add_h.inputs[0])
    nt.links.new(inv_m.outputs["Value"], add_h.inputs[2])

    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.30
    bp.inputs["Distance"].default_value = 0.025
    nt.links.new(add_h.outputs["Value"], bp.inputs["Height"])

    mr_r = nt.nodes.new("ShaderNodeMapRange")
    mr_r.inputs["To Min"].default_value = 0.36
    mr_r.inputs["To Max"].default_value = 0.62
    nt.links.new(nz.outputs["Fac"], mr_r.inputs["Value"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    if "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = 0.22
        b.inputs["Coat Roughness"].default_value = 0.28
    nt.links.new(mx_ao.outputs[2], b.inputs["Base Color"])
    nt.links.new(mr_r.outputs["Result"], b.inputs["Roughness"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def bahan_batu_hd(dasar_mod, nama="batu-granit-hd"):
    """Batu granit bertekstur retakan Voronoi halus + lumut zamrud di sisi atas."""
    m = bpy.data.materials.new(nama)
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")

    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 9.0
    nz.inputs["Detail"].default_value = 9.0
    nz.inputs["Roughness"].default_value = 0.66
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])

    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = "DISTANCE_TO_EDGE"
    vor.inputs["Scale"].default_value = 7.5
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])

    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[0].color = 0.25, (*dasar_mod.hx("#3D4540"), 1.0)
    cr.color_ramp.elements[1].position, cr.color_ramp.elements[1].color = 0.78, (*dasar_mod.hx("#6F776E"), 1.0)
    nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"])

    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[0].color = 0.56, (0, 0, 0, 1)
    rp.color_ramp.elements[1].position, rp.color_ramp.elements[1].color = 0.80, (1, 1, 1, 1)
    mx_m = nt.nodes.new("ShaderNodeMix")
    mx_m.data_type = "RGBA"
    mx_m.inputs[7].default_value = (*dasar_mod.hx("#347528"), 1.0)
    nt.links.new(geo.outputs["Normal"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], rp.inputs[0])
    nt.links.new(rp.outputs["Color"], mx_m.inputs["Factor"])
    nt.links.new(cr.outputs["Color"], mx_m.inputs[6])

    nao = nt.nodes.new("ShaderNodeAmbientOcclusion")
    nao.samples = 10
    nao.inputs["Distance"].default_value = 0.5
    mx_ao = nt.nodes.new("ShaderNodeMix")
    mx_ao.data_type = "RGBA"
    mx_ao.blend_type = "MULTIPLY"
    mx_ao.inputs["Factor"].default_value = 0.52
    nt.links.new(mx_m.outputs[2], mx_ao.inputs[6])
    nt.links.new(nao.outputs["AO"], mx_ao.inputs[7])

    add_h = nt.nodes.new("ShaderNodeMath")
    add_h.operation = "MULTIPLY_ADD"
    add_h.inputs[1].default_value = 0.35
    nt.links.new(vor.outputs["Distance"], add_h.inputs[0])
    nt.links.new(nz.outputs["Fac"], add_h.inputs[2])

    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.38
    bp.inputs["Distance"].default_value = 0.03
    nt.links.new(add_h.outputs["Value"], bp.inputs["Height"])

    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = 0.78
    nt.links.new(mx_ao.outputs[2], b.inputs["Base Color"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


# ---------------- PEMBANGUN MESH BOTANI 3D LENGKUNG (BMESH SPRIGS) ----------------
def _tambah_lembar_lengkung(bm, uv_layer, pos, rot_eul, w, h, lengkung_z=0.14, lengkung_x=0.05, seg_u=2, seg_v=3, uv_box=(0.0, 0.0, 1.0, 1.0), mi=0, pangkal_bawah=True):
    """Satu lembar ranting/daun 3D melengkung halus (grid seg_u x seg_v) agar kaya dimensi."""
    mat_r = rot_eul.to_matrix()
    p0 = Vector(pos)
    u0, v0, u1, v1 = uv_box
    grid = []
    for iv in range(seg_v + 1):
        vf = iv / seg_v
        row = []
        for iu in range(seg_u + 1):
            uf = iu / seg_u
            lx = (uf - 0.5) * w
            lz = (vf * h) if pangkal_bawah else ((vf - 0.5) * h)
            # Kelengkungan parabolis alami + lekuk V ringan di tengah
            ly = -lengkung_z * (vf * vf) - lengkung_x * abs(uf - 0.5) * 2.0
            co = p0 + mat_r @ Vector((lx, ly, lz))
            row.append((bm.verts.new(co), u0 + (u1 - u0) * uf, v0 + (v1 - v0) * vf))
        grid.append(row)
    for iv in range(seg_v):
        for iu in range(seg_u):
            a, ua, va = grid[iv][iu]
            b, ub, vb = grid[iv][iu + 1]
            c, uc, vc = grid[iv + 1][iu + 1]
            d, ud, vd = grid[iv + 1][iu]
            f = bm.faces.new((a, b, c, d))
            f.material_index = mi
            f.smooth = True
            for lp, (uu, vv) in zip(f.loops, ((ua, va), (ub, vb), (uc, vc), (ud, vd))):
                lp[uv_layer].uv = (uu, vv)


def buat_mesh_tajuk_hd(nama, mat_sprig, n_sprig=42, rad=1.85, skala_sprig=1.22, seed=11):
    """Mahkota pohon 3D padat dari 42 ranting 1024px (~1.200+ helai daun tajam berurat!)."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    for _ in range(n_sprig):
        th = rng.uniform(0.0, 2.0 * math.pi)
        phi = math.acos(rng.uniform(-0.32, 0.96))
        rr = rad * rng.uniform(0.28, 0.88)
        px = rr * math.sin(phi) * math.cos(th)
        py = rr * math.sin(phi) * math.sin(th)
        pz = rr * 0.72 * math.cos(phi)
        yaw = math.atan2(-px, py) + rng.uniform(-0.55, 0.55)
        pitch = rng.uniform(-0.95, 0.55)
        roll = rng.uniform(-0.65, 0.65)
        sz = skala_sprig * rng.uniform(0.84, 1.24)
        _tambah_lembar_lengkung(
            bm, uv, (px, py, pz), Euler((pitch, roll, yaw), "XYZ"),
            sz, sz, lengkung_z=sz * 0.22, lengkung_x=sz * 0.08, seg_u=2, seg_v=2,
        )
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_sprig)
    return me


def buat_mesh_monstera_hd(nama, mat_mon, mat_btg, n_pelepah=8, seed=21):
    """Rumpun Monstera fenestrasi 3D dengan tangkai melengkung & helai daun 1024px."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(n_pelepah):
        ang = (2.0 * math.pi * i) / n_pelepah + rng.uniform(-0.22, 0.22)
        pitch = rng.uniform(0.32, 0.82)
        L_stem = rng.uniform(0.55, 0.92)
        sz = rng.uniform(0.82, 1.22)
        ca, sa = math.cos(ang), math.sin(ang)
        tip = Vector((ca * L_stem * math.sin(pitch), sa * L_stem * math.sin(pitch), L_stem * math.cos(pitch)))
        _tambah_lembar_lengkung(
            bm, uv, (0, 0, 0.02), Euler((math.pi * 0.5 - pitch, 0, ang - math.pi * 0.5), "XYZ"),
            0.055, L_stem, lengkung_z=0.05, lengkung_x=0.01, seg_u=1, seg_v=2, mi=1,
        )
        _tambah_lembar_lengkung(
            bm, uv, tip - Vector((0, 0, 0.06)),
            Euler((rng.uniform(0.65, 1.15), rng.uniform(-0.25, 0.25), ang - math.pi * 0.5), "XYZ"),
            sz * 0.88, sz, lengkung_z=sz * 0.28, lengkung_x=sz * 0.09, seg_u=2, seg_v=3, mi=0,
        )
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_mon)
    me.materials.append(mat_btg)
    return me


def buat_mesh_pakis_hd(nama, mat_pakis, n_tangkai=12, seed=31):
    """Rumpun pakis 3D dari 12 pelepah melengkung (12 x 34 pasang = ~800 anak daun halus!)."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(n_tangkai):
        ang = (2.0 * math.pi * i) / n_tangkai + rng.uniform(-0.18, 0.18)
        h_f = rng.uniform(0.88, 1.32)
        w_f = h_f * rng.uniform(0.56, 0.68)
        tilt = rng.uniform(0.55, 1.05)
        _tambah_lembar_lengkung(
            bm, uv, (0, 0, 0.01), Euler((tilt, rng.uniform(-0.16, 0.16), ang - math.pi * 0.5), "XYZ"),
            w_f, h_f, lengkung_z=h_f * 0.42, lengkung_x=w_f * 0.08, seg_u=2, seg_v=4, mi=0,
        )
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_pakis)
    return me


def buat_mesh_semak_bunga_hd(nama, mat_sprig, mat_bunga_merah, mat_bunga_kuning, seed=41):
    """Semak tropis padat dari 16 ranting sprig + 6 tangkai bunga Heliconia 3D merah-kuning."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(16):
        th = (2.0 * math.pi * i) / 16.0 + rng.uniform(-0.22, 0.22)
        rr = rng.uniform(0.06, 0.34)
        sz = rng.uniform(0.68, 0.96)
        _tambah_lembar_lengkung(
            bm, uv, (rr * math.cos(th), rr * math.sin(th), rng.uniform(0.02, 0.18)),
            Euler((rng.uniform(0.32, 0.92), rng.uniform(-0.35, 0.35), th - math.pi * 0.5), "XYZ"),
            sz, sz * 0.95, lengkung_z=sz * 0.24, lengkung_x=sz * 0.07, seg_u=2, seg_v=2, mi=0,
        )
    # 6 tangkai braktea Heliconia merah-oranye-kuning cerah
    for i in range(6):
        th = (2.0 * math.pi * i) / 6.0 + rng.uniform(-0.25, 0.25)
        rr = rng.uniform(0.14, 0.38)
        bx, by = rr * math.cos(th), rr * math.sin(th)
        bz = rng.uniform(0.42, 0.78)
        for k in range(4):
            side = 1.0 if k % 2 == 0 else -1.0
            _tambah_lembar_lengkung(
                bm, uv, (bx, by, bz + k * 0.095),
                Euler((0.85, side * 0.22, th - math.pi * 0.5 + side * 0.75), "XYZ"),
                0.085, 0.23 - k * 0.022, lengkung_z=-0.04, lengkung_x=0.025,
                seg_u=1, seg_v=2, mi=(1 if k < 3 else 2),
            )
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_sprig)
    me.materials.append(mat_bunga_merah)
    me.materials.append(mat_bunga_kuning)
    return me


def buat_mesh_rumput_hd(nama, mat_rumput, n_lapis=5, lebar=0.78, tinggi=0.52, seed=51):
    """Rumpun rumput bintang 3D dari 5 lembar melengkung (~200 bilah rumput + bunga liar mikro!)."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(n_lapis):
        yaw = (math.pi * i) / n_lapis + rng.uniform(-0.18, 0.18)
        sc = rng.uniform(0.86, 1.16)
        _tambah_lembar_lengkung(
            bm, uv, (rng.uniform(-0.08, 0.08), rng.uniform(-0.08, 0.08), 0.0),
            Euler((rng.uniform(-0.12, 0.16), 0.0, yaw), "XYZ"),
            lebar * sc, tinggi * sc, lengkung_z=0.10 * sc, lengkung_x=0.03, seg_u=2, seg_v=2, mi=0,
        )
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_rumput)
    return me


def buat_mesh_sulur_hd(nama, mat_sulur, panjang=3.6, seed=61):
    """Sulur gantung ivy 3D ber-pivot tepat di z=0 atas agar mengayun seperti pendulum."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    for i in range(2):
        yaw = i * (math.pi * 0.5) + rng.uniform(-0.15, 0.15)
        _tambah_lembar_lengkung(
            bm, uv, (0, 0, -panjang),
            Euler((0.0, 0.0, yaw), "XYZ"),
            0.52, panjang, lengkung_z=0.18, lengkung_x=0.04, seg_u=1, seg_v=4, mi=0, pangkal_bawah=True,
        )
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_sulur)
    return me


def sebar_detail_lantai_hutan(dasar_mod, mat_daun_gugur, jumlah_daun=200, jumlah_kerikil=60, jumlah_jamur=18, seed=77):
    """Micro-partikel lantai hutan: 200 daun gugur berurat + 60 kerikil & ranting + 18 jamur hutan."""
    rng = random.Random(seed)
    # 1. 200 daun gugur 3D melengkung sampling atlas 2x2
    bm_d = bmesh.new()
    uv_d = bm_d.loops.layers.uv.new("UVMap")
    quads = ((0.0, 0.5, 0.5, 1.0), (0.5, 0.5, 1.0, 1.0), (0.0, 0.0, 0.5, 0.5), (0.5, 0.0, 1.0, 0.5))
    for i in range(jumlah_daun):
        px = rng.uniform(-4.0, 4.0)
        py = rng.uniform(-2.6, 5.8)
        sz = rng.uniform(0.14, 0.25)
        box = quads[i % 4]
        _tambah_lembar_lengkung(
            bm_d, uv_d, (px, py, 0.014 + rng.uniform(0.0, 0.012)),
            Euler((rng.uniform(1.38, 1.62), rng.uniform(-0.22, 0.22), rng.uniform(0, 6.28)), "XYZ"),
            sz * 0.85, sz, lengkung_z=sz * 0.16, lengkung_x=sz * 0.05, seg_u=2, seg_v=2, uv_box=box, pangkal_bawah=False,
        )
    me_d = bpy.data.meshes.new("me_daun_gugur_hd")
    bm_d.to_mesh(me_d)
    bm_d.free()
    me_d.materials.append(mat_daun_gugur)
    o_d = dasar_mod.taut(bpy.data.objects.new("daun_gugur_hd", me_d))

    # 2. 60 kerikil granit berlumut & ranting kayu patah
    m_k = dasar_mod.bahan("kerikil-hd", "#5C6058", 0.82, "#3C403A", 18.0, 0.28, ao=0.50, kasar_var=0.18, lumut_atas="#3A752A")
    m_r = dasar_mod.bahan("ranting-hd", "#4E3724", 0.88, "#332316", 16.0, 0.30, ao=0.52, kasar_var=0.18)
    for i in range(jumlah_kerikil):
        px = rng.uniform(-3.6, 3.6)
        py = rng.uniform(-2.2, 5.6)
        if i % 3 == 0:
            ang = rng.uniform(0, 6.28)
            L = rng.uniform(0.18, 0.48)
            dasar_mod.tabung((px, py, 0.018), (px + math.cos(ang) * L, py + math.sin(ang) * L, 0.022), rng.uniform(0.012, 0.024), m_r, seg=7, tumpul=0, r2=0.008)
        else:
            rr = rng.uniform(0.025, 0.068)
            dasar_mod.bola((px, py, rr * 0.42), rr, m_k, (rng.uniform(0.9, 1.5), rng.uniform(0.8, 1.3), 0.55), seg=8)

    # 3. 18 jamur hutan kecil berkelompok dekat akar & kayu
    m_st = dasar_mod.bahan("jamur-btg", "#E8DEC8", 0.72, ao=0.35, kasar_var=0.12)
    m_cp = dasar_mod.bahan("jamur-tpi", "#C4622A", 0.48, "#E89B4A", 14.0, 0.14, Coat_Weight=0.35, ao=0.30, kasar_var=0.14)
    spots = ((-2.05, 1.95), (2.22, 1.85), (-2.35, 3.35), (2.35, 3.45), (-1.75, 4.05), (1.95, 4.15))
    for i in range(jumlah_jamur):
        bx, by = spots[i % len(spots)]
        px = bx + rng.uniform(-0.32, 0.32)
        py = by + rng.uniform(-0.32, 0.32)
        hh = rng.uniform(0.07, 0.15)
        dasar_mod.tabung((px, py, 0.0), (px + rng.uniform(-0.02, 0.02), py, hh), 0.013, m_st, seg=7, tumpul=0, r2=0.010)
        dasar_mod.bola((px, py, hh), rng.uniform(0.032, 0.058), m_cp, (1.15, 1.15, 0.48), seg=10)
    return o_d


def buat_daun_terbang(dasar_mod, mat_daun_gugur, jumlah=14, rentang=((-3.5, 3.5), (-1.5, 6.5), (0.8, 4.2)), seed=91):
    """Daun 3D kecil berurat melayang tertiup angin di udara (shared mesh sangat ringan)."""
    rng = random.Random(seed)
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    _tambah_lembar_lengkung(
        bm, uv, (0, 0, 0), Euler((1.4, 0, 0), "XYZ"),
        0.13, 0.16, lengkung_z=0.03, lengkung_x=0.01, seg_u=2, seg_v=2,
        uv_box=(0.5, 0.0, 1.0, 0.5), pangkal_bawah=False,
    )
    me = bpy.data.meshes.new("me_daun_terbang")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat_daun_gugur)
    out = []
    for i in range(jumlah):
        o = dasar_mod.taut(bpy.data.objects.new(f"d_trb_{i}", me))
        bx = rng.uniform(*rentang[0])
        by = rng.uniform(*rentang[1])
        bz = rng.uniform(*rentang[2])
        sc = rng.uniform(0.75, 1.25)
        o.scale = (sc, sc, sc)
        o.location = (bx, by, bz)
        o.visible_shadow = False
        out.append((o, (bx, by, bz), rng.uniform(0, 6.28), rng.uniform(0.35, 0.75)))
    return out


def anim_daun_terbang(daftar, t):
    """Gerakan melayang turun-mengayun daun tertiup angin secara murni dari waktu t."""
    for o, (bx, by, bz), ph, spd in daftar:
        fall = ((t * spd * 0.42 + ph * 0.3) % 3.4)
        o.location = (
            bx + 0.55 * math.sin(t * spd * 1.4 + ph),
            by + 0.25 * math.cos(t * spd * 0.9 + ph),
            bz + 1.4 - fall,
        )
        o.rotation_euler = (
            0.8 * math.sin(t * 2.1 + ph),
            1.1 * math.cos(t * 1.7 + ph * 0.8),
            t * 1.3 * spd + ph,
        )


def paket_botani_opsi2(dasar_mod, dir_bot=None):
    """Muat paket lengkap aset botani 3D sprig 1024px Opsi 2 + kulit kayu + daun gugur."""
    db = dir_bot or DEFAULT_BOT_DIR
    m_kan = bahan_sprig_botani(
        dasar_mod, "sprig-kanopi-hd",
        os.path.join(db, "sprig_kanopi.png"), os.path.join(db, "sprig_kanopi_bump.png"),
        rough=0.30, coat=0.60, trans=0.25, tip_trans="#B8F050", hue_var=0.025, val_var=0.22,
    )
    m_ket = bahan_sprig_botani(
        dasar_mod, "sprig-ketapang-hd",
        os.path.join(db, "sprig_ketapang.png"), os.path.join(db, "sprig_kanopi_bump.png"),
        rough=0.32, coat=0.52, trans=0.22, tip_trans="#FFC46A", hue_var=0.02, val_var=0.18,
    )
    m_mon = bahan_sprig_botani(
        dasar_mod, "daun-monstera-hd",
        os.path.join(db, "daun_monstera.png"), os.path.join(db, "daun_monstera_bump.png"),
        rough=0.24, coat=0.72, trans=0.24, tip_trans="#A6EC56", hue_var=0.02, val_var=0.16,
    )
    m_pak = bahan_sprig_botani(
        dasar_mod, "daun-pakis-hd",
        os.path.join(db, "daun_pakis.png"), os.path.join(db, "daun_pakis_bump.png"),
        rough=0.32, coat=0.48, trans=0.26, tip_trans="#C0F468", hue_var=0.02, val_var=0.18,
    )
    m_rum = bahan_sprig_botani(
        dasar_mod, "rumput-halus-hd",
        os.path.join(db, "rumput_halus.png"), None,
        rough=0.36, coat=0.40, trans=0.24, tip_trans="#B4EE58", hue_var=0.02, val_var=0.18,
    )
    m_sul = bahan_sprig_botani(
        dasar_mod, "sulur-gantung-hd",
        os.path.join(db, "sulur_gantung.png"), os.path.join(db, "sulur_gantung_bump.png"),
        rough=0.32, coat=0.52, trans=0.24, tip_trans="#A8E858", hue_var=0.02, val_var=0.18,
    )
    m_gug = bahan_sprig_botani(
        dasar_mod, "daun-gugur-hd",
        os.path.join(db, "daun_gugur_atlas.png"), None,
        rough=0.42, coat=0.36, trans=0.12, tip_trans="#E8B86A", hue_var=0.02, val_var=0.16,
    )
    m_bark = bahan_kulit_kayu_hd(dasar_mod, "bark-hd-opsi2", db)
    m_btg = dasar_mod.bahan("btg-monstera-hd", "#2F6B22", 0.48, "#204A17", 12.0, 0.14, Coat_Weight=0.32, ao=0.45, kasar_var=0.14)
    m_bm = dasar_mod.bahan("bunga-hel-merah", "#E83C24", 0.30, "#BA2416", 10.0, 0.12, Coat_Weight=0.52, ao=0.30, kasar_var=0.10)
    m_bk = dasar_mod.bahan("bunga-hel-kuning", "#FFB42A", 0.30, "#F07A1E", 10.0, 0.12, Coat_Weight=0.52, ao=0.28, kasar_var=0.10)

    return dict(
        tajuk=buat_mesh_tajuk_hd("me_tjk_hd", m_kan, n_sprig=42, rad=1.88, skala_sprig=1.24, seed=11),
        tajuk_taman=buat_mesh_tajuk_hd("me_tjk_tmn_hd", m_kan, n_sprig=36, rad=1.62, skala_sprig=1.18, seed=12),
        tajuk_aksen=buat_mesh_tajuk_hd("me_tjk_aks_hd", m_ket, n_sprig=24, rad=1.28, skala_sprig=1.08, seed=13),
        tajuk_aerial=buat_mesh_tajuk_hd("me_tjk_aer_hd", m_kan, n_sprig=16, rad=2.15, skala_sprig=1.55, seed=14),
        monstera=buat_mesh_monstera_hd("me_mon_hd", m_mon, m_btg, n_pelepah=8, seed=21),
        pakis=buat_mesh_pakis_hd("me_pak_hd", m_pak, n_tangkai=12, seed=31),
        bunga=buat_mesh_semak_bunga_hd("me_bng_hd", m_kan, m_bm, m_bk, seed=41),
        rumput=buat_mesh_rumput_hd("me_rum_hd", m_rum, n_lapis=5, lebar=0.80, tinggi=0.54, seed=51),
        sulur=buat_mesh_sulur_hd("me_sul_hd", m_sul, panjang=3.6, seed=61),
        mat_bark=m_bark,
        mat_daun_gugur=m_gug,
        mat_sprig=m_kan,
    )


def pohon_taman_berangin(dasar_mod, rig_mod, angin, lok, skala=1.0, benih=1, me_mahkota=None, me_aksen=None, mat_bark=None):
    """Pohon taman 2-bagian: batang berkulit kayu beralur dalam + tajuk 1.000-daun bergoyang angin."""
    rng = random.Random(benih)
    BAT = mat_bark if mat_bark is not None else dasar_mod.bahan("bt-taman-v5", "#6B5039", 0.86, "#4A3423", 12.0, 0.24, ao=0.55, kasar_var=0.18)
    g = dasar_mod.kosong(f"pohon_v5_{benih}", None, lok)
    g.scale = (skala, skala, skala)
    g.rotation_euler = (0.0, 0.0, math.radians(rng.uniform(0.0, 360.0)))

    dasar_mod.tabung((0.0, 0.0, -0.06), (0.04, 0.02, 2.35), 0.18, BAT, g, 12, 0, r2=0.115)
    dasar_mod.tali([(0.02, 0.01, 1.70), (-0.44, -0.10, 2.40), (-0.82, -0.18, 2.95)], 0.09, BAT, kecil=0.45, induk=g)
    dasar_mod.tali([(0.03, 0.02, 1.80), (0.46, 0.12, 2.48), (0.86, 0.20, 3.05)], 0.085, BAT, kecil=0.45, induk=g)

    piv = dasar_mod.kosong(f"tajuk_piv_{benih}", g, (0.04, 0.02, 2.25))
    if me_mahkota is not None:
        rig_mod.taruh_inst(f"tjk_c_{benih}", me_mahkota, (0.0, 0.0, 1.15), rng.uniform(0, 360), (1.02, 1.02, 0.94), induk=piv)
        rig_mod.taruh_inst(f"tjk_l_{benih}", me_mahkota, (-0.88, -0.18, 0.65), rng.uniform(0, 360), (0.76, 0.76, 0.72), induk=piv)
        rig_mod.taruh_inst(f"tjk_r_{benih}", me_mahkota, (0.90, 0.22, 0.72), rng.uniform(0, 360), (0.78, 0.78, 0.74), induk=piv)
    if me_aksen is not None:
        rig_mod.taruh_inst(f"tjk_ak_{benih}", me_aksen, (0.58, -0.35, 0.88), rng.uniform(0, 360), (0.72, 0.72, 0.68), induk=piv)

    angin.daftar_tajuk(piv, kuat=rng.uniform(0.85, 1.18))
    return g

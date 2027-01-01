"""Koreografi animasi prosedural Blender 5.2 (daur ulang lintas proyek, stateless perbarui(t)).

Disarikan dari:
- @KalauBolehTau (f5WF9J6-cdI, 0:04+): pop-up bawah-ke-atas domino, lag properti sekunder ~0,12s,
  garis ukur CAD dari 1 titik ujung, & sapuan bidang transparan -> pill overshoot.
- @ManusiaArsitek (q_3N7ylR6UE): jatuh dari langit (sky-drop) + stretch/squash-bounce + debu darat,
  susun bertahap per lapisan, & garis batas menyala tumbuh berurutan.
- GitHub referensi:
  - https://github.com/mrachinskiy/commotion       (sort jarak/sumbu/acak & stagger offset)
  - https://github.com/8bit-euclid/Anima           (stagger.py & write-on bevel_factor_end)
  - https://github.com/al1brn/geonodes             (wave pop-in & spring bounce procedural)
  - https://github.com/JacquesLucke/animation_nodes (delay/falloff/overshoot patterns)

Aturan penting:
- `perbarui_susun_stagger` HANYA mengubah `location`, `scale`, & `hide_render` (tidak menyentuh
  `rotation_euler`) agar aman dipadukan dengan `SistemAngin`.
- Setelah `jatuh_dari_langit(..., rekursif=True)`, selalu set ulang `hide_render` pada layar/prop
  yang memang harus tersembunyi (mis. layar kapsul non-aktif).
"""
import math
import random
import bpy
import bmesh
from mathutils import Vector

from kamera import kurva

V = Vector


def _set_hide_rekursif(obj, hide, rekursif=False):
    obj.hide_render = hide
    if rekursif:
        for ch in obj.children_recursive:
            ch.hide_render = hide


def _clamp01(x):
    return max(0.0, min(1.0, float(x)))


def jatuh_dari_langit(
    obj,
    t,
    t_mulai,
    dur=0.62,
    tinggi_awal=10.5,
    z_akhir=0.0,
    squash=0.11,
    pantul=0.07,
    skala_dasar=(1.0, 1.0, 1.0),
    hide_sebelum=True,
    rekursif=True,
):
    """Turunkan hero prop dari langit dengan vertical stretch + impact squash-bounce.

    Mengembalikan (sudah_mendarat: bool, t_sejak_impact: float).
    Titik benturan tepat pada t_impact = t_mulai + 0.72 * dur.
    """
    sx0, sy0, sz0 = skala_dasar
    t_impact = t_mulai + 0.72 * dur
    if t < t_mulai:
        if hide_sebelum:
            _set_hide_rekursif(obj, True, rekursif=rekursif)
        obj.location[2] = z_akhir + tinggi_awal
        obj.scale = (sx0, sy0, sz0)
        return False, t - t_impact

    _set_hide_rekursif(obj, False, rekursif=rekursif)
    u = (t - t_mulai) / max(0.001, dur)
    if u < 0.72:
        uf = _clamp01(u / 0.72)
        obj.location[2] = z_akhir + tinggi_awal * (1.0 - (uf ** 2.4))
        sz = 1.0 + 0.16 * (uf ** 1.4)
        sxy = 1.0 / math.sqrt(sz)
        obj.scale = (sx0 * sxy, sy0 * sxy, sz0 * sz)
        return False, t - t_impact

    if u <= 1.0:
        ub = _clamp01((u - 0.72) / 0.28)
        sz = 1.0 - squash * math.exp(-ub * 5.2) * math.cos(ub * math.pi * 2.5)
        sxy = 1.0 / math.sqrt(max(0.75, sz))
        loncat = pantul * 0.45 * math.sin(ub * math.pi) * math.exp(-ub * 2.4)
        obj.location[2] = z_akhir + loncat
        obj.scale = (sx0 * sxy, sy0 * sxy, sz0 * sz)
        return True, t - t_impact

    obj.location[2] = z_akhir
    obj.scale = (sx0, sy0, sz0)
    return True, t - t_impact


def buat_efek_darat(
    dasar_mod,
    lok,
    nama="darat",
    radius=1.20,
    n_kepul=12,
    warna_debu="#D9CCB8",
    warna_cincin="#38F0FF",
    benih=19,
):
    """Buat root efek pendaratan (cincin kejut + kepulan debu radial) di z + 0.028 anti Z-fighting."""
    root = dasar_mod.kosong(f"{nama}_root", None, (lok[0], lok[1], lok[2] + 0.028))
    mat_ring = dasar_mod.bahan_nyala(f"{nama}_ring_mat", warna_cincin, 5.2)
    ring = dasar_mod.cincin((0.0, 0.0, 0.02), radius, 0.055, mat_ring, root, (0, 0, 1), 36)
    ring.visible_shadow = False
    ring.hide_render = True

    mat_debu = bpy.data.materials.new(f"{nama}_debu_mat")
    nt_d = dasar_mod._pohon(mat_debu)
    nt_d.nodes.clear()
    out_d = nt_d.nodes.new("ShaderNodeOutputMaterial")
    bsdf_d = nt_d.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf_d.inputs["Base Color"].default_value = (*dasar_mod.hx(warna_debu), 1.0)
    bsdf_d.inputs["Roughness"].default_value = 0.98
    if "Specular IOR Level" in bsdf_d.inputs:
        bsdf_d.inputs["Specular IOR Level"].default_value = 0.0
    lw = nt_d.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.42
    inv = nt_d.nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    mul = nt_d.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mul.inputs[1].default_value = 0.42
    nt_d.links.new(lw.outputs["Facing"], inv.inputs[1])
    nt_d.links.new(inv.outputs["Value"], mul.inputs[0])
    nt_d.links.new(mul.outputs["Value"], bsdf_d.inputs["Alpha"])
    nt_d.links.new(bsdf_d.outputs["BSDF"], out_d.inputs["Surface"])
    if hasattr(mat_debu, "surface_render_method"):
        mat_debu.surface_render_method = "BLENDED"
    rng = random.Random(benih)
    kepul = []
    for i in range(n_kepul):
        ang = (2.0 * math.pi * i) / max(1, n_kepul) + rng.uniform(-0.18, 0.18)
        r_mul = rng.uniform(0.86, 1.15)
        sz_mul = rng.uniform(0.95, 1.48)
        z_mul = rng.uniform(0.60, 1.32)
        p = dasar_mod.bola(
            (radius * 0.52 * r_mul * math.cos(ang), radius * 0.52 * r_mul * math.sin(ang), 0.14),
            0.34 * sz_mul,
            mat_debu,
            (1.32, 1.15, 0.68),
            induk=root,
            seg=12,
        )
        p.visible_shadow = False
        p.hide_render = True
        kepul.append((p, ang, r_mul, sz_mul, z_mul))

    return {"root": root, "ring": ring, "kepul": kepul, "radius": radius, "mat_debu": mat_debu, "alpha_node": mul}


def anim_efek_darat(efek, t, t_impact, dur=0.78):
    """Perbarui cincin kejut & kepulan debu radial sejak t_impact."""
    ring = efek["ring"]
    kepul = efek["kepul"]
    radius = efek["radius"]
    dt = t - t_impact
    if dt < 0.0 or dt > dur:
        ring.hide_render = True
        for p, *_ in kepul:
            p.hide_render = True
        return

    u = _clamp01(dt / max(0.001, dur))
    if u < 0.70:
        ur = kurva(u / 0.70, "ease_out")
        ring.hide_render = False
        sr = 0.35 + (1.95 - 0.35) * ur
        ring.scale = (sr, sr, 1.0)
    else:
        ring.hide_render = True

    up = kurva(u, "ease_out")
    alpha_node = efek.get("alpha_node")
    if alpha_node is not None:
        alpha_node.inputs[1].default_value = max(0.0, 0.44 * ((1.0 - u) ** 1.15))
    sk_env = 0.55 + 0.95 * kurva(u, "ease_out")
    for p, ang, r_mul, sz_mul, z_mul in kepul:
        if u > 0.96:
            p.hide_render = True
            continue
        p.hide_render = False
        rr = radius * (0.50 + (1.75 - 0.50) * up) * r_mul
        zz = 0.14 + 0.42 * up * z_mul
        p.location = (rr * math.cos(ang), rr * math.sin(ang), zz)
        sc = sk_env * sz_mul
        p.scale = (sc * 1.32, sc * 1.15, sc * 0.68)


def daftar_susun_stagger(
    items,
    mode_urut="jarak",
    asal=(0.0, 0.0, 0.0),
    t_mulai=0.0,
    t_rentang=2.4,
    dur_item=0.42,
    gaya="pop_puzzle",
    jarak_z=2.2,
    acak_jitter=0.08,
    benih=42,
    rekursif=False,
):
    """Susun daftar properti/pohon agar muncul bertahap (stagger puzzle / bangunan).

    Tiap elemen `items`: (obj, pos_akhir, skala_akhir) atau (obj, pos_akhir, skala_akhir, lag_sekunder).
    `mode_urut`: 'jarak', 'jarak_balik', 'depan_belakang', 'kiri_kanan', 'acak'.
    `gaya`: 'pop_puzzle', 'tumbuh_bawah', 'jatuh_langit'.
    """
    n = len(items)
    if n == 0:
        return []
    ax, ay = asal[0], asal[1]
    rng = random.Random(benih)

    kunci_urut = []
    for idx, entry in enumerate(items):
        obj, pos, sc = entry[0], entry[1], entry[2]
        lag = float(entry[3]) if len(entry) >= 4 else 0.0
        px, py = pos[0], pos[1]
        if mode_urut == "jarak":
            k = math.hypot(px - ax, py - ay)
        elif mode_urut == "jarak_balik":
            k = -math.hypot(px - ax, py - ay)
        elif mode_urut == "depan_belakang":
            k = py
        elif mode_urut == "kiri_kanan":
            k = px
        elif mode_urut == "acak":
            k = rng.random()
        else:
            raise ValueError(f"mode_urut tidak dikenal: {mode_urut!r}")
        kunci_urut.append((k, idx, obj, pos, sc, lag))

    kunci_urut.sort(key=lambda x: (x[0], x[1]))
    hasil = []
    for rank, (_, _, obj, pos, sc, lag) in enumerate(kunci_urut):
        frac = rank / max(1, n - 1) if n > 1 else 0.0
        jitter = rng.uniform(-acak_jitter, acak_jitter) if acak_jitter > 0.0 else 0.0
        t0 = max(t_mulai, t_mulai + frac * t_rentang + jitter) + lag
        hasil.append({
            "obj": obj,
            "pos": tuple(pos),
            "sc": tuple(sc),
            "t0": t0,
            "dur": max(0.05, float(dur_item)),
            "gaya": gaya,
            "jarak_z": float(jarak_z),
            "rekursif": bool(rekursif),
        })
    return hasil


def perbarui_susun_stagger(daftar, t):
    """Perbarui lokasi, skala, & visibilitas tanpa menyentuh rotation_euler (aman untuk SistemAngin)."""
    for d in daftar:
        obj = d["obj"]
        px, py, pz = d["pos"]
        sx, sy, sz = d["sc"]
        t0 = d["t0"]
        dur = d["dur"]
        gaya = d["gaya"]
        dz = d["jarak_z"]
        rek = d["rekursif"]

        if t < t0:
            _set_hide_rekursif(obj, True, rekursif=rek)
            obj.scale = (0.0001, 0.0001, 0.0001)
            continue

        _set_hide_rekursif(obj, False, rekursif=rek)
        u = (t - t0) / dur
        if u >= 1.0:
            obj.location = (px, py, pz)
            obj.scale = (sx, sy, sz)
            continue

        if gaya == "pop_puzzle":
            s_ov = max(0.001, kurva(u, "overshoot"))
            ue = kurva(u, "ease_out")
            obj.location = (px, py, pz - 0.35 * dz * (1.0 - ue))
            obj.scale = (sx * s_ov, sy * s_ov, sz * s_ov)
        elif gaya == "tumbuh_bawah":
            ue = kurva(u, "ease_out")
            s_ov = 0.15 + 0.91 * kurva(min(1.0, u / 0.72), "ease_out") if u < 0.72 else 1.06 - 0.06 * kurva((u - 0.72) / 0.28, "ease_in_out")
            obj.location = (px, py, pz - dz * (1.0 - ue))
            obj.scale = (sx * s_ov, sy * s_ov, sz * s_ov)
        elif gaya == "jatuh_langit":
            if u < 0.75:
                uf = u / 0.75
                obj.location = (px, py, pz + dz * (1.0 - (uf ** 2.2)))
                obj.scale = (sx, sy, sz)
            else:
                ub = (u - 0.75) / 0.25
                bounce = 0.10 * dz * math.sin(ub * math.pi) * math.exp(-ub * 2.5)
                sq = 1.0 - 0.08 * math.exp(-ub * 4.5) * math.cos(ub * math.pi * 2.0)
                sxy = 1.0 / math.sqrt(max(0.80, sq))
                obj.location = (px, py, pz + bounce)
                obj.scale = (sx * sxy, sy * sxy, sz * sq)
        else:
            raise ValueError(f"gaya stagger tidak dikenal: {gaya!r}")


def pop_overshoot(obj, t, t_mulai, dur=0.45, skala_akhir=(1.0, 1.0, 1.0), puncak=1.14, hide_sebelum=True):
    """Animasi pop-in pegas lembut (0 -> puncak -> 1) untuk badge, label, & papan."""
    sx, sy, sz = skala_akhir
    if t < t_mulai:
        if hide_sebelum:
            obj.hide_render = True
        obj.scale = (0.0001, 0.0001, 0.0001)
        return False

    obj.hide_render = False
    u = (t - t_mulai) / max(0.001, dur)
    if u >= 1.0:
        obj.scale = (sx, sy, sz)
        return True

    if u < 0.65:
        s = puncak * kurva(u / 0.65, "ease_out")
    else:
        s = puncak + (1.0 - puncak) * kurva((u - 0.65) / 0.35, "ease_in_out")
    s = max(0.001, s)
    obj.scale = (sx * s, sy * s, sz * s)
    return True


def kurva_tumbuh(curve_obj, t, t_mulai, dur, jenis="ease_out"):
    """Tumbuhkan objek CURVE Blender (0 -> 1) via bevel_factor_end."""
    if curve_obj is None or curve_obj.type != "CURVE":
        return
    u = kurva((t - t_mulai) / max(0.001, dur), jenis)
    if u <= 0.002:
        curve_obj.hide_render = True
        curve_obj.data.bevel_factor_end = 0.0
    else:
        curve_obj.hide_render = False
        curve_obj.data.bevel_factor_start = 0.0
        curve_obj.data.bevel_factor_end = min(1.0, u)


def _buat_area_sweep(dasar_mod, nama, cfg, induk):
    x0, x1 = cfg["x0"], cfg["x1"]
    y0, y1 = cfg["y0"], cfg["y1"]
    z = cfg.get("z", -0.06)
    warna = cfg.get("warna", "#FFE066")
    alfa = float(cfg.get("alfa", 0.16))

    m = bpy.data.materials.new(f"{nama}_sweep_mat")
    nt = dasar_mod._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    rgb = dasar_mod.hx(warna)
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.45
    if "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*rgb, 1.0)
        bsdf.inputs["Emission Strength"].default_value = float(cfg.get("emisi", 0.35))
    bsdf.inputs["Alpha"].default_value = alfa
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    if hasattr(m, "surface_render_method"):
        m.surface_render_method = "BLENDED"

    w = abs(x1 - x0)
    h = abs(y1 - y0)
    bm = bmesh.new()
    v0 = bm.verts.new((-0.5 * w, -0.5 * h, 0.0))
    v1 = bm.verts.new((0.5 * w, -0.5 * h, 0.0))
    v2 = bm.verts.new((0.5 * w, 0.5 * h, 0.0))
    v3 = bm.verts.new((-0.5 * w, 0.5 * h, 0.0))
    bm.faces.new((v0, v1, v2, v3))
    obj = dasar_mod.dari_bm(f"{nama}_sweep", bm, m, induk=induk, mulus=False)
    obj.location = (0.5 * (x0 + x1), 0.5 * (y0 + y1), z)
    obj.visible_shadow = False
    obj.hide_render = True
    return {"obj": obj, "x_mid": 0.5 * (x0 + x1), "y0": y0, "y1": y1, "z": z, "u_mulai": float(cfg.get("u_mulai", 0.46))}


class GarisUkurTitik:
    """Garis ukur / batas arsitektural yang tumbuh presisi dari 1 titik asal per segmen arc-length."""

    def __init__(
        self,
        dasar_mod,
        nama,
        titik_titik,
        tebal=0.16,
        warna="#FFD23F",
        kuat=7.2,
        panjang_tick=1.45,
        induk=None,
        area_sweep=None,
    ):
        if len(titik_titik) < 2:
            raise ValueError("titik_titik minimal berisi 2 titik 3D.")
        self.pts = [V(p) for p in titik_titik]
        self.tebal = float(tebal)
        mat = dasar_mod.bahan_nyala(f"{nama}_mat", warna, kuat)
        mat_tip = dasar_mod.bahan_nyala(f"{nama}_tip_mat", "#FFF6C8", kuat * 1.45)

        self.segs = []
        panjang_list = []
        for i in range(len(self.pts) - 1):
            a, b = self.pts[i], self.pts[i + 1]
            ln = (b - a).length
            panjang_list.append(max(0.001, ln))
            cd = bpy.data.curves.new(f"{nama}_seg_{i}", type="CURVE")
            cd.dimensions = "3D"
            cd.resolution_u = 2
            cd.bevel_depth = self.tebal
            cd.bevel_resolution = 3
            cd.use_fill_caps = True
            cd.bevel_factor_mapping_start = "SPLINE"
            cd.bevel_factor_mapping_end = "SPLINE"
            sp = cd.splines.new(type="POLY")
            sp.points.add(1)
            sp.points[0].co = (a.x, a.y, a.z, 1.0)
            sp.points[1].co = (b.x, b.y, b.z, 1.0)
            cd.materials.append(mat)
            ob = dasar_mod.taut(bpy.data.objects.new(f"{nama}_seg_{i}", cd))
            ob.parent = induk
            ob.visible_shadow = False
            ob.hide_render = True
            self.segs.append((ob, a, b))

        total = sum(panjang_list)
        acc = 0.0
        self.rentang = []
        for ln in panjang_list:
            f0 = acc / total
            acc += ln
            f1 = acc / total
            self.rentang.append((f0, f1))

        p0 = self.pts[0]
        self.titik_asal = dasar_mod.bola(tuple(p0), self.tebal * 2.1, mat_tip, seg=14, induk=induk)
        self.titik_asal.visible_shadow = False
        self.cincin_asal = dasar_mod.cincin(tuple(p0), self.tebal * 4.4, self.tebal * 0.58, mat, induk, (0, 0, 1), 28)
        self.cincin_asal.visible_shadow = False
        self.ujung_dot = dasar_mod.bola(tuple(p0), self.tebal * 2.25, mat_tip, seg=14, induk=induk)
        self.ujung_dot.visible_shadow = False

        self.titik_sudut = []
        for i in range(1, len(self.pts) - 1):
            sd = dasar_mod.bola(tuple(self.pts[i]), self.tebal * 1.45, mat, seg=12, induk=induk)
            sd.visible_shadow = False
            self.titik_sudut.append((sd, self.rentang[i - 1][1]))

        def _buat_tick(label, p_titik, arah_seg):
            d_xy = V((arah_seg.x, arah_seg.y, 0.0))
            if d_xy.length < 1e-4:
                d_xy = V((1.0, 0.0, 0.0))
            else:
                d_xy.normalize()
            perp = V((-d_xy.y, d_xy.x, 0.0)) * (panjang_tick * 0.5)
            tk_a, tk_b = p_titik - perp, p_titik + perp
            tk_cd = bpy.data.curves.new(label, type="CURVE")
            tk_cd.dimensions = "3D"
            tk_cd.bevel_depth = self.tebal * 0.95
            tk_cd.bevel_resolution = 2
            tk_cd.use_fill_caps = True
            tsp = tk_cd.splines.new(type="POLY")
            tsp.points.add(1)
            tsp.points[0].co = (tk_a.x, tk_a.y, tk_a.z, 1.0)
            tsp.points[1].co = (tk_b.x, tk_b.y, tk_b.z, 1.0)
            tk_cd.materials.append(mat)
            tk = dasar_mod.taut(bpy.data.objects.new(label, tk_cd))
            tk.parent = induk
            tk.visible_shadow = False
            tk.hide_render = True
            return tk

        self.tick_awal = _buat_tick(f"{nama}_tick_awal", self.pts[0], self.pts[1] - self.pts[0])
        self.tick_akhir = _buat_tick(f"{nama}_tick_akhir", self.pts[-1], self.pts[-1] - self.pts[-2])
        self.sweep = _buat_area_sweep(dasar_mod, nama, area_sweep, induk) if area_sweep else None

    def _hide_all(self):
        for ob, _, _ in self.segs:
            ob.hide_render = True
        for sd, _ in self.titik_sudut:
            sd.hide_render = True
        for o in (self.titik_asal, self.cincin_asal, self.ujung_dot, self.tick_awal, self.tick_akhir):
            o.hide_render = True
        if self.sweep:
            self.sweep["obj"].hide_render = True

    def perbarui(self, t, t_mulai, dur, jenis_kurva="ease_in_out"):
        if t < t_mulai:
            self._hide_all()
            return 0.0

        u = kurva((t - t_mulai) / max(0.001, dur), jenis_kurva)
        self.titik_asal.hide_render = False
        self.cincin_asal.hide_render = False
        self.tick_awal.hide_render = False
        sp = 1.0 + 0.34 * abs(math.sin((t - t_mulai) * 4.6))
        self.cincin_asal.scale = (sp, sp, 1.0)

        tip_pos = self.pts[0]
        for (ob, a, b), (f0, f1) in zip(self.segs, self.rentang):
            u_seg = _clamp01((u - f0) / max(1e-5, f1 - f0))
            if u_seg <= 0.002:
                ob.hide_render = True
                ob.data.bevel_factor_end = 0.0
            else:
                ob.hide_render = False
                ob.data.bevel_factor_start = 0.0
                ob.data.bevel_factor_end = u_seg
                if u_seg < 1.0 or f1 >= 0.999:
                    tip_pos = a.lerp(b, u_seg)

        for sd, f_corner in self.titik_sudut:
            sd.hide_render = u < f_corner

        if 0.005 < u < 0.995:
            self.ujung_dot.hide_render = False
            self.ujung_dot.location = tuple(tip_pos)
            ps = 1.0 + 0.25 * math.sin((t - t_mulai) * 14.0)
            self.ujung_dot.scale = (ps, ps, ps)
        else:
            self.ujung_dot.hide_render = True

        if u >= 0.95:
            self.tick_akhir.hide_render = False
            ut = _clamp01((u - 0.95) / 0.05)
            sc_t = 0.85 + 0.27 * math.sin(ut * math.pi) if ut < 1.0 else 1.0
            self.tick_akhir.scale = (sc_t, sc_t, 1.0)
        else:
            self.tick_akhir.hide_render = True

        if self.sweep:
            um = self.sweep["u_mulai"]
            if u <= um:
                self.sweep["obj"].hide_render = True
            else:
                wu = _clamp01((u - um) / max(0.01, 1.0 - um))
                so = self.sweep["obj"]
                if wu <= 0.005:
                    so.hide_render = True
                else:
                    so.hide_render = False
                    y0, y1 = self.sweep["y0"], self.sweep["y1"]
                    so.location = (self.sweep["x_mid"], y0 + 0.5 * (y1 - y0) * wu, self.sweep["z"])
                    so.scale = (1.0, wu, 1.0)
        return u

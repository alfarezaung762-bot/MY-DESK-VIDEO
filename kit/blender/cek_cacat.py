"""Auditor otomatis cacat frame 3D Blender 5.2 (daur ulang lintas proyek).

Memeriksa seluruh adegan secara matematis SEBELUM render penuh:
1. PENETRATE_FLOOR / FLOAT_FLOOR : telapak kaki karakter menembus atau melayang dari lantai/platform.
2. GHOST_INSIDE_POD              : karakter terlihat di area kapsul saat kapsul tersembunyi/masih di udara.
3. FOOT_CLIP_OBJECT / CLIP_OBJECT: kaki atau tubuh karakter menembus batang/akar, pintu, tiang, atau properti padat.
4. GHOST_SCREEN / ZFIGHT_FLOOR   : >1 layar kapsul aktif bersamaan atau 2 lantai datar sejajar terlalu rapat (<1.4 cm).
5. CHAR_CROPPED_EDGE / SIGN_CROPPED_OR_HEADER: karakter utama atau papan 3D terpotong tepi/menabrak header atas.
6. VIEW_TRANSFORM_MISMATCH       : color management scene tidak sesuai `sc["alam_vt"]`.

Pemakaian via Python Blender:
    from cek_cacat import audit_adegan, audit_daftar
    temuan = audit_daftar(ADEGAN_FULL_V6, out_json="qa_v6/audit.json")
"""
import json
import math
import os
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

V = Vector

_ABAI_SLAB = (
    "bay", "debu", "hujan", "cloud", "kabut", "mist", "sweep", "flash", "probe",
    "refl", "ring", "cincin", "scan", "daun_t", "tjk", "mk_", "kna_", "rmp_",
    "pak_", "mon_", "bng_", "sl_", "gobo", "fg_rm", "smt_", "sp-", "lbl-",
    "pin-", "ly-", "holo", "kaki", "badan", "kepala", "akar", "bahu", "siku",
    "leher", "tubuh", "pinggul",
)

_ABAI_RINTANGAN = (
    "bay", "debu", "hujan", "cloud", "kabut", "mist", "sweep", "flash", "probe",
    "refl", "ring", "cincin", "scan", "daun_t", "tjk", "mk_", "kna_", "rmp_",
    "pak_", "mon_", "bng_", "sl_", "gobo", "fg_rm", "smt_", "sp-", "lbl-",
    "pin-", "ly-", "holo", "darat", "awan", "puft", "bub", "pennant", "pen_piv",
    "tali", "kabel", "stanchion", "gd_hd_", "pot_sm", "kp_leaf", "kp_pv", "dr-",
    "pod-kaca", "pod-cyan", "pod-red", "pod-green", "pod-int", "pod-hazard",
)


def _world_aabb(obj):
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    xs = [p.x for p in pts]
    ys = [p.y for p in pts]
    zs = [p.z for p in pts]
    return (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))


def _overlap_1d(a0, a1, b0, b1):
    return max(0.0, min(a1, b1) - max(a0, b0))


def _is_hidden_any(obj):
    cur = obj
    while cur is not None:
        if cur.hide_render:
            return True
        cur = cur.parent
    return False


def _is_volume_obj(obj):
    """Deteksi volume box kabut_volumetrik agar tidak dianggap lantai/rintangan padat."""
    if obj.type != "MESH" or not obj.data.materials:
        return False
    for m in obj.data.materials:
        if m is None:
            continue
        ml = m.name.lower()
        if "kabut" in ml or "vol" in ml:
            return True
        if m.use_nodes and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == "VOLUME_SCATTER":
                    return True
    return False


def _banir_vertex_clips_foot(ob, cx, cy, sole_z, radius=0.22):
    mw = ob.matrix_world
    for v in ob.data.vertices:
        wp = mw @ v.co
        if sole_z <= wp.z <= sole_z + 0.55:
            if math.hypot(wp.x - cx, wp.y - cy) < radius:
                return True
    return False


def _matches_any(name_low, tokens):
    return any(tok in name_low for tok in tokens)


def _cari_permukaan_bawah(cx, cy, sole_z, slobs):
    """Kembalikan (z_permukaan, nama_objek) tertinggi yang berada dekat di bawah/sekitar kaki karakter."""
    best_z = None
    best_nm = None
    for nm, (x0, x1, y0, y1, z0, z1) in slobs:
        if not (x0 <= cx <= x1 and y0 <= cy <= y1):
            continue
        # Terima permukaan sampai +0.30 di atas sole_z (deteksi kaki tenggelam!) dan sampai -2.0 m di bawah
        if z1 <= sole_z + 0.30 and z1 >= sole_z - 2.0:
            if best_z is None or z1 > best_z:
                best_z = z1
                best_nm = nm
    return best_z, best_nm


def _is_in_obj_hierarchy(obj, root):
    cur = obj
    while cur is not None:
        if cur == root:
            return True
        cur = cur.parent
    return False


def audit_adegan(nama, perbarui, dur, sampel_t=None, abaikan_aturan=None):
    """Audit 1 adegan pada beberapa titik waktu t. Mengembalikan list dict temuan."""
    abaikan = set(abaikan_aturan or ())
    if sampel_t is None:
        sampel_t = [round(dur * f, 3) for f in (0.05, 0.25, 0.50, 0.75, 0.92)]

    sc = bpy.context.scene
    cam = sc.camera
    temuan = []

    def catat(t, level, kode, objek, detail):
        if kode in abaikan:
            return
        temuan.append({
            "adegan": nama,
            "t": round(float(t), 3),
            "level": level,
            "kode": kode,
            "objek": objek,
            "detail": detail,
        })

    # 6. Cek View Transform sekali sesudah scene siap
    exp_vt = sc.get("alam_vt")
    if exp_vt and sc.view_settings.view_transform != exp_vt:
        catat(0.0, "FAIL", "VIEW_TRANSFORM_MISMATCH", "scene", f"got={sc.view_settings.view_transform!r}, exp={exp_vt!r}")

    for t in sampel_t:
        perbarui(t)
        bpy.context.view_layer.update()

        meshes_vis = [o for o in bpy.data.objects if o.type == "MESH" and not _is_hidden_any(o) and not _is_volume_obj(o)]
        aabb_cache = {o.name: _world_aabb(o) for o in meshes_vis}

        # Kumpulkan slab lantai horizontal datar (untuk grounding & Z-fighting)
        slabs = []
        for o in meshes_vis:
            nl = o.name.lower()
            if _matches_any(nl, _ABAI_SLAB):
                continue
            x0, x1, y0, y1, z0, z1 = aabb_cache[o.name]
            sx, sy, sz = x1 - x0, y1 - y0, z1 - z0
            if sz <= 0.60 and sx >= 1.2 and sy >= 1.2:
                slabs.append((o.name, (x0, x1, y0, y1, z0, z1)))

        # 4a. GHOST_SCREEN: > 1 layar kapsul aktif bersamaan
        layar_aktif = [n for n in ("ly-siap-hd", "ly-merah-hd", "ly-hijau-hd") if n in bpy.data.objects and not _is_hidden_any(bpy.data.objects[n])]
        if len(layar_aktif) > 1:
            catat(t, "FAIL", "GHOST_SCREEN", ",".join(layar_aktif), f"{len(layar_aktif)} layar kapsul aktif bersamaan")

        # 4b. ZFIGHT_FLOOR: 2 slab datar luas bertumpuk terlalu rapat (< 1.4 cm)
        slabs_besar = [(n, b) for n, b in slabs if (b[1] - b[0]) >= 2.0 and (b[3] - b[2]) >= 2.0 and (b[5] - b[4]) <= 0.55]
        for i in range(len(slabs_besar)):
            n1, b1 = slabs_besar[i]
            for j in range(i + 1, len(slabs_besar)):
                n2, b2 = slabs_besar[j]
                if "pod" in n1.lower() and "pod" in n2.lower():
                    continue
                if _overlap_1d(b1[0], b1[1], b2[0], b2[1]) > 0.25 and _overlap_1d(b1[2], b1[3], b2[2], b2[3]) > 0.25:
                    dz_top = abs(b1[5] - b2[5])
                    if dz_top < 0.014:
                        catat(t, "FAIL", "ZFIGHT_FLOOR", f"{n1} vs {n2}", f"selisih top-Z={dz_top:.4f}m (<0.014m)")

        # Cek status kapsul waktu untuk GHOST_INSIDE_POD
        pod = bpy.data.objects.get("kapsul-waktu-hd")
        pod_hidden_or_air = False
        pod_xy = None
        if pod is not None:
            pod_xy = (pod.matrix_world.translation.x, pod.matrix_world.translation.y)
            pod_hidden_or_air = _is_hidden_any(pod) or (pod.matrix_world.translation.z > 0.25)

        # Kumpulkan karakter tegak yang terlihat
        chars = [o for o in bpy.data.objects if o.name.endswith("_akar") and not _is_hidden_any(o)]
        for ch in chars:
            # Skip jika sedang berbaring (mis. f3/f4 rot_y ≈ -84°)
            re = ch.rotation_euler
            if abs(math.degrees(re.x)) > 25.0 or abs(math.degrees(re.y)) > 25.0:
                continue
            pos = ch.matrix_world.translation
            cx, cy, sole_z = pos.x, pos.y, pos.z

            # 2. GHOST_INSIDE_POD
            if pod_hidden_or_air and pod_xy is not None:
                if math.hypot(cx - pod_xy[0], cy - pod_xy[1]) < 0.78 and sole_z >= 0.20:
                    catat(t, "FAIL", "GHOST_INSIDE_POD", ch.name, f"karakter terlihat z={sole_z:.3f} saat kapsul tersembunyi/di udara (pod_z={pod.matrix_world.translation.z:.2f}, hide={_is_hidden_any(pod)})")

            # 1. PENETRATE_FLOOR & FLOAT_FLOOR
            # Abaikan lantai dasar tipis untuk ccek ketika karakter melangkah ke dalam kapsul
            surf_z, surf_nm = _cari_permukaan_bawah(cx, cy, sole_z, slabs)
            # Khusus kapsul: jika pod terlihat & mendarat & kaki di dalam pod, acuan = 0.362
            if pod is not None and not pod_hidden_or_air and pod_xy is not None and math.hypot(cx - pod_xy[0], cy - pod_xy[1]) < 0.62:
                surf_z, surf_nm = 0.362, "kapsul-lantai"
            if surf_z is not None:
                dz = sole_z - surf_z
                if dz < -0.035:
                    catat(t, "FAIL", "PENETRATE_FLOOR", ch.name, f"kaki tenggelam {abs(dz)*100:.1f} cm di bawah {surf_nm} (sole_z={sole_z:.3f}, surf_z={surf_z:.3f})")
                elif dz > 0.22:
                    # Cek apakah sedang melompat sesaat di luar kapsul? Tandai sebagai FAIL agar dicek!
                    catat(t, "WARN", "FLOAT_FLOOR", ch.name, f"kaki melayang {dz*100:.1f} cm di atas {surf_nm} (sole_z={sole_z:.3f}, surf_z={surf_z:.3f})")

            # 3. FOOT_CLIP_OBJECT / CLIP_OBJECT terhadap pintu, pohon banir, & properti padat
            ch_box = (cx - 0.18, cx + 0.18, cy - 0.06, cy + 0.06, sole_z + 0.04, sole_z + 1.54)
            foot_box = (cx - 0.17, cx + 0.17, cy - 0.06, cy + 0.06, sole_z + 0.02, sole_z + 0.56)
            for ob in meshes_vis:
                if _is_in_obj_hierarchy(ob, ch):
                    continue
                nl = ob.name.lower()
                # Abaikan lantai dasar, daun, efek partikel, dan objek milik gubuk lantai/atap
                if _matches_any(nl, _ABAI_RINTANGAN):
                    continue
                # Fokus pada rintangan padat yang rawan ditembus kaki/badan
                if not any(k in nl for k in ("banir", "pohon", "pintu", "kotak", "tabung", "pot_tmn", "panel_gen")):
                    continue
                # Hindari menganggap slab lantai/rumput/dek sebagai rintangan
                ob_b = aabb_cache[ob.name]
                sx, sy, sz = ob_b[1] - ob_b[0], ob_b[3] - ob_b[2], ob_b[5] - ob_b[4]
                if sz <= 0.28 and max(sx, sy) >= 1.2:
                    continue
                # Abaikan atap gubuk / kusen tinggi di atas kepala
                if ob_b[4] > sole_z + 1.45:
                    continue
                # Abaikan cangkang belakang kapsul jika karakter memang sedang di dalam kapsul
                if "pod" in nl and pod_xy is not None and math.hypot(cx - pod_xy[0], cy - pod_xy[1]) < 0.62:
                    continue
                # Abaikan tiang lampu latar jauh & dinding gedung jauh
                if ob_b[2] > cy + 2.2:
                    continue

                if "banir" in nl:
                    if _banir_vertex_clips_foot(ob, cx, cy, sole_z, radius=0.22):
                        catat(t, "FAIL", "FOOT_CLIP_OBJECT", f"{ch.name}<->{ob.name}", f"kaki menembus akar/batang {ob.name} (char=({cx:.2f},{cy:.2f},z={sole_z:.2f}))")
                    continue

                if _overlap_1d(foot_box[0], foot_box[1], ob_b[0], ob_b[1]) > 0.05 and \
                   _overlap_1d(foot_box[2], foot_box[3], ob_b[2], ob_b[3]) > 0.04 and \
                   _overlap_1d(foot_box[4], foot_box[5], ob_b[4], ob_b[5]) > 0.08:
                    catat(t, "FAIL", "FOOT_CLIP_OBJECT", f"{ch.name}<->{ob.name}", f"kaki menembus {ob.name} (char=({cx:.2f},{cy:.2f},z={sole_z:.2f}), ob_y=[{ob_b[2]:.2f},{ob_b[3]:.2f}])")
                elif _overlap_1d(ch_box[0], ch_box[1], ob_b[0], ob_b[1]) > 0.06 and \
                     _overlap_1d(ch_box[2], ch_box[3], ob_b[2], ob_b[3]) > 0.05 and \
                     _overlap_1d(ch_box[4], ch_box[5], ob_b[4], ob_b[5]) > 0.14:
                    catat(t, "FAIL", "CLIP_OBJECT", f"{ch.name}<->{ob.name}", f"badan menembus {ob.name} (char=({cx:.2f},{cy:.2f},z={sole_z:.2f}))")

            # 5a. CHAR_CROPPED_EDGE (cek proyeksi badan & kepala ke bingkai kamera)
            if cam is not None:
                p_mid = Vector((cx, cy, sole_z + 0.95))
                uv_c = world_to_camera_view(sc, cam, p_mid)
                # Hanya periksa jika karakter berada di depan kamera
                if uv_c.z > 0.1 and -0.35 <= uv_c.x <= 1.35 and 0.05 <= uv_c.y <= 0.95:
                    if uv_c.x < 0.05 or uv_c.x > 0.95:
                        catat(t, "WARN", "CHAR_CROPPED_EDGE", ch.name, f"karakter terpotong tepi layar (u={uv_c.x:.3f}, v={uv_c.y:.3f})")

        # 5b. SIGN_CROPPED_OR_HEADER (papan 3D sp-* & lbl-*)
        if cam is not None:
            for ob in meshes_vis:
                nl = ob.name.lower()
                if not (nl.startswith("sp-") or nl.startswith("lbl-")):
                    continue
                if "panggung" in nl:
                    continue  # spanduk panggung besar memang bagian arsitektur latar
                b = aabb_cache[ob.name]
                corners = [
                    Vector((b[0], b[2], b[4])), Vector((b[1], b[2], b[4])),
                    Vector((b[0], b[3], b[5])), Vector((b[1], b[3], b[5])),
                ]
                proj = [world_to_camera_view(sc, cam, c) for c in corners]
                if any(p.z <= 0.1 for p in proj):
                    continue
                min_u = min(p.x for p in proj)
                max_u = max(p.x for p in proj)
                max_v = max(p.y for p in proj)
                if min_u < 0.01 or max_u > 0.99:
                    catat(t, "WARN", "SIGN_CROPPED_OR_HEADER", ob.name, f"papan keluar tepi horizontal (u=[{min_u:.3f},{max_u:.3f}])")
                elif max_v > 0.89:
                    catat(t, "WARN", "SIGN_CROPPED_OR_HEADER", ob.name, f"papan terlalu tinggi dekat search bar (max_v={max_v:.3f})")

    return temuan


def audit_daftar(reg_adegan, daftar_nama=None, out_json=None, modul_dasar=None, modul_alam=None):
    """Jalankan audit_adegan untuk banyak adegan & opsional simpan laporan JSON."""
    nama_list = list(reg_adegan.keys()) if daftar_nama is None else list(daftar_nama)
    semua = []
    for nama in nama_list:
        if modul_dasar is not None:
            modul_dasar.mulai()
        perbarui, dur = reg_adegan[nama]()
        if modul_dasar is not None:
            modul_dasar.siapkan(360, 640, 4)
        if modul_alam is not None:
            modul_alam.terapkan_view(bpy.context.scene)
        hasil = audit_adegan(nama, perbarui, dur)
        n_fail = sum(1 for x in hasil if x["level"] == "FAIL")
        n_warn = sum(1 for x in hasil if x["level"] == "WARN")
        status = "PASS" if n_fail == 0 else "FAIL"
        print(f"AUDIT {nama:4s} -> {status:4s} (FAIL={n_fail}, WARN={n_warn})", flush=True)
        for x in hasil:
            print(f"   [{x['level']}] t={x['t']:.2f}s {x['kode']} {x['objek']} :: {x['detail']}", flush=True)
        semua.extend(hasil)

    if out_json:
        os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
        ringkas = {
            "total_adegan": len(nama_list),
            "total_fail": sum(1 for x in semua if x["level"] == "FAIL"),
            "total_warn": sum(1 for x in semua if x["level"] == "WARN"),
            "temuan": semua,
        }
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(ringkas, f, indent=2, ensure_ascii=False)
        print(f"AUDIT_JSON_OK {out_json} FAIL={ringkas['total_fail']} WARN={ringkas['total_warn']}", flush=True)
    return semua

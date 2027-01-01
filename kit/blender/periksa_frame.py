"""Memeriksa SETIAP frame sebuah adegan secara hitungan, lalu memotret bukti tiap kesalahan.

    blender -b --factory-startup -P kit/blender/periksa_frame.py -- <adegan.py> <nama adegan> <folder laporan> [langkah]

langkah 1 = semua frame (bawaan), 2 = selang satu. Hasil: laporan.json, bukti-*.png, dan lembar-*.png untuk dilihat.
Kode keluar 1 kalau ada GAGAL. buat.mjs menolak render penuh kalau laporan tidak ada, basi, atau masih GAGAL.

Yang diperiksa
  TEMBUS     tubuh tokoh masuk ke benda, tubuh sendiri, atau tokoh lain (jala asli, bukan kotak)
  TENGGELAM  telapak di bawah lantai          MELAYANG   kedua telapak lama di udara
  MELUNCUR   telapak menapak tapi bergeser    TAK_SAMPAI tujuan tangan/kaki di luar jangkauan
  LEPAS      benda yang seharusnya dipegang atau tersambung ternyata berjarak
  LOMPAT     bagian tubuh atau benda pindah mendadak di tengah potongan
  MUNCUL     benda besar muncul/hilang mendadak di tengah potongan
  WAJAH      wajah tertutup atau keluar layar pada saat harus terlihat
  KAMERA     kamera menempel atau masuk ke benda      KECIL  tokoh terlalu kecil di layar terlalu lama
  BERKEDIP   dua permukaan mendatar bertumpuk di tinggi yang sama

Adegan memberi tahu maksudnya lewat atribut pada fungsi perbarui (semua opsional kecuali tokoh):
    pada.periksa = dict(
        tokoh=[o],
        potong=[2.3, 4.4],                                   # detik pergantian kamera di dalam adegan
        sambung=[("tangan-cangkir", fA, fB, 3.0, 9.5, 0.08)], # nama, titik A, titik B, dari, sampai, jarak wajar (m)
        wajah=[(4.4, 7.1, o)],                               # wajah harus terlihat
        boleh=[("tangan", "cangkir")],                       # potongan nama yang memang boleh bersentuhan
        lompat=[(8.0, 9.0)],                                 # melompat, terbang, atau sengaja melayang
        muncul=["uap"], abaikan=["debu"])
"""
import importlib.util
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from mathutils.bvhtree import BVHTree

V = Vector
TEMBUS, TENGGELAM, SELIP = 0.014, 0.008, 0.012  # meter


def tersembunyi(o):
    while o:
        if o.hide_render:
            return True
        o = o.parent
    return False


def kotak_dunia(o):
    p = [o.matrix_world @ V(c) for c in o.bound_box]
    return V([min(q[i] for q in p) for i in range(3)]), V([max(q[i] for q in p) for i in range(3)])


def beririsan(a, b, s=0.0):
    return all(a[0][i] - s <= b[1][i] and b[0][i] - s <= a[1][i] for i in range(3))


def tembus_pandang(o):
    return any(sl.material and (sl.material.surface_render_method == "BLENDED" or "kabut" in sl.material.name or "garis-tepi" in sl.material.name) for sl in o.material_slots)


class Benda:
    """Jala dunia yang disimpan selama bendanya tidak bergerak."""

    def __init__(s, o):
        s.o, s.kunci, s.v = o, None, None

    def segar(s, paksa=False):
        k = tuple(round(x, 5) for r in s.o.matrix_world for x in r)
        if paksa or k != s.kunci:
            s.kunci, m = k, s.o.matrix_world
            s.v = [m @ v.co for v in s.o.data.vertices]
            s.kotak = (V([min(v[i] for v in s.v) for i in range(3)]), V([max(v[i] for v in s.v) for i in range(3)]))
            s.bvh = BVHTree.FromPolygons(s.v, [p.vertices[:] for p in s.o.data.polygons])
        return s


def dalam(titik, benda, jauh=0.25):
    """Kedalaman titik di dalam benda tertutup (0 kalau di luar)."""
    q = benda.bvh.find_nearest(titik, jauh)
    if q[0] is None:
        return 0.0
    d = (titik - q[0]).dot(q[1])
    if d >= 0:
        return 0.0
    # pastikan benar di dalam: sinar ke atas dan ke samping harus sama-sama mengenai sisi dalam
    for arah in (V((0.12, 0.07, 1)), V((1, 0.13, 0.09))):
        h = benda.bvh.ray_cast(titik, arah.normalized())
        if h[0] is None or h[1].dot(arah) <= 0:
            return 0.0
    return -d


def periksa(pada, durasi, fps=30, langkah=1):
    c = dict(tokoh=[], potong=[], sambung=[], wajah=[], boleh=[], lompat=[], muncul=[], abaikan=[])
    c.update(getattr(pada, "periksa", {}))
    sc, dg = bpy.context.scene, bpy.context.view_layer
    selip = SELIP * 30 / fps  # batas geser telapak dihitung per detik, jadi 60 fps sama ketatnya
    pada(0.0)
    dg.update()
    kerja = {}
    potong = sorted(set([0.0, *c["potong"], durasi]))
    terdekat = lambda t: any(t - langkah / fps - 1e-6 < p <= t + 0.05 / fps for p in potong)  # ada potongan kamera sejak frame sebelumnya
    abai = lambda n: any(a in n for a in c["abaikan"])
    boleh = lambda a, b: any((x in a and y in b) or (x in b and y in a) for x, y in c["boleh"])
    tubuh = {}
    for o in c["tokoh"]:
        awal = f"tk_{o.nama}_"
        tubuh[o] = [Benda(x) for x in bpy.data.objects if x.type == "MESH" and x.name.startswith(awal) and not x.get("tepi") and not any(k in x.name for k in ("mata", "pupil", "kilau", "alis", "pipi", "mulut", "gigi", "lidah", "bibir", "kerah", "lis", "kancing", "saku", "jambul"))]
    lain = [Benda(x) for x in bpy.data.objects if x.type == "MESH" and not x.name.startswith("tk_") and not x.get("tepi") and not tembus_pandang(x) and len(x.data.polygons) and not abai(x.name)]
    temuan = {}

    def catat(kode, siapa, t, nilai, ket, level="GAGAL"):
        k = (kode, siapa)
        r = temuan.setdefault(k, dict(kode=kode, siapa=siapa, level=level, frame=0, terburuk=-1.0, detik=t, dari=t, sampai=t, ket=ket))
        r["frame"] += 1
        r["sampai"] = round(t, 3)
        if nilai > r["terburuk"]:
            r["terburuk"], r["detik"], r["ket"] = round(float(nilai), 4), round(t, 3), ket

    jejak, tampak, udara, kecil = {}, {}, {}, {}
    muka = periksa.muka = {}  # letak wajah di layar tiap 3 frame: [frame, kiri, atas, kanan, bawah], 0-1. Dipakai kit/setup1/label.mjs
    n = int(round(durasi * fps))
    for f in range(0, n, langkah):
        t = f / fps
        pada(t)
        dg.update()
        lepas = any(a <= t <= b for a, b in c["lompat"])
        aktif = [b.segar() for b in lain if not tersembunyi(b.o)]
        kam = sc.camera
        mata, muka_kam = kam.matrix_world.translation.copy(), -(kam.matrix_world.to_3x3() @ V((0, 0, 1)))
        baru_potong = terdekat(t)
        for b in aktif:
            if beririsan((mata, mata), b.kotak, 0.05):
                q = b.bvh.find_nearest(mata, 0.05)
                if q[0] is not None and (q[3] < 0.03 or dalam(mata, b) > 0):
                    catat("KAMERA", b.o.name, t, 0.05 - q[3], f"kamera {q[3] * 100:.0f} cm dari {b.o.name}")
        for o in c["tokoh"]:
            bagian = [b for b in tubuh[o] if not tersembunyi(b.o)]
            for b in bagian:
                b.segar(True)
            for b in bagian:
                nb = b.o.name
                alas = bool(b.o.get("telapak"))
                sasaran = [x for x in aktif if beririsan(b.kotak, x.kotak)]
                for p in c["tokoh"]:
                    if p is not o:
                        sasaran += [x for x in tubuh[p] if x.v and not tersembunyi(x.o) and beririsan(b.kotak, x.kotak)]
                if "telapak_tangan" in nb or "lengan" in nb:  # tangan ke kepala dan badan sendiri
                    sasaran += [x for x in bagian if "_muka" in x.o.name or ("_torso" in x.o.name and "telapak_tangan" in nb)]
                for x in sasaran:
                    if boleh(nb, x.o.name):
                        continue
                    vs = b.v[:: max(1, len(b.v) // 90)]
                    dlm = max((dalam(v, x) for v in vs if all(x.kotak[0][i] <= v[i] <= x.kotak[1][i] for i in range(3))), default=0.0)
                    if dlm <= 0 and min(x.kotak[1][i] - x.kotak[0][i] for i in range(3)) < 0.05 and b.bvh.overlap(x.bvh):
                        # benda tipis (papan, kaca, tali): menembus bisa tanpa ada titik di dalamnya
                        pr = [v for v in vs]
                        tp = min(range(3), key=lambda i: x.kotak[1][i] - x.kotak[0][i])
                        md = (x.kotak[0][tp] + x.kotak[1][tp]) / 2
                        dlm = min(max(v[tp] for v in pr) - md, md - min(v[tp] for v in pr))
                    if dlm > TEMBUS and not (alas and dlm < 0.02):
                        catat("TEMBUS", f"{nb} ke {x.o.name}", t, dlm, f"{nb} masuk {dlm * 100:.1f} cm ke {x.o.name}")
            # telapak
            tapak = {}
            for b in bagian:
                if b.o.get("telapak") and "sol" in b.o.name:
                    pusat = b.o.matrix_world.translation.copy()
                    rendah = min(v.z for v in b.v)
                    lt = None
                    for x in aktif:
                        if x.kotak[0].x <= pusat.x <= x.kotak[1].x and x.kotak[0].y <= pusat.y <= x.kotak[1].y:
                            h = x.bvh.ray_cast(V((pusat.x, pusat.y, rendah + 0.20)), V((0, 0, -1)), 3.0)
                            if h[0] is not None and h[1].z > 0.5 and (lt is None or h[0].z > lt[0]):
                                lt = (h[0].z, x.o.name)
                    if lt:
                        dz = rendah - lt[0]
                        tapak[b.o.name] = (pusat, dz)
                        if dz < -TENGGELAM:
                            catat("TENGGELAM", b.o.name, t, -dz, f"telapak {-dz * 100:.1f} cm di bawah {lt[1]}")
            if tapak and not lepas and all(d > 0.03 for _, d in tapak.values()):
                udara[o] = udara.get(o, 0) + langkah / fps
                if udara[o] > 0.4:
                    catat("MELAYANG", o.nama, t, min(d for _, d in tapak.values()), f"kedua telapak {min(d for _, d in tapak.values()) * 100:.0f} cm di atas lantai")
            else:
                udara[o] = 0
            for k, (p, d) in tapak.items():
                l = jejak.get(("tapak", k))
                if l and not baru_potong and d < 0.012 and l[1] < 0.012:
                    g = (p - l[0]).to_2d().length / langkah
                    if g > selip:
                        catat("MELUNCUR", k, t, g, f"telapak menapak tapi bergeser {g * 100:.1f} cm per frame")
                jejak["tapak", k] = (p, d)
            for k, v in getattr(o, "kurang", {}).items():
                if v > 0.015:
                    catat("TAK_SAMPAI", f"{o.nama} {k[0]} {'kiri' if k[1] > 0 else 'kanan'}", t, v, f"tujuan {v * 100:.0f} cm di luar jangkauan")
            # ukuran dan wajah di layar
            if f % 3 == 0 and (o.MK.to_3x3() @ V((0, -1, 0))).normalized().dot((mata - o.MK.translation).normalized()) > 0.1:
                q = [world_to_camera_view(sc, kam, o.MK @ V(o.muka(x, z, 0.012).tolist())) for x in (-0.13, 0, 0.13) for z in (-0.17, -0.03, 0.10)]
                x0, x1, y0, y1 = min(p.x for p in q), max(p.x for p in q), 1 - max(p.y for p in q), 1 - min(p.y for p in q)
                if min(p.z for p in q) > 0 and x1 > 0 and x0 < 1 and y1 > 0 and y0 < 1 and y1 - y0 > 0.02:
                    muka.setdefault(o.nama, []).append([f, *(round(v, 3) for v in (x0, y0, x1, y1))])
            kp = [world_to_camera_view(sc, kam, o.MK @ V((0, 0, z))) for z in (-0.29, 0.29)]
            tg = abs(kp[1].y - kp[0].y)
            if kp[0].z > 0 and tg < 0.055 and 0 < kp[0].x < 1:
                kecil[o] = kecil.get(o, 0) + langkah / fps
                if kecil[o] > 2.5:
                    catat("KECIL", o.nama, t, 0.055 - tg, f"kepala hanya {tg * 100:.1f}% tinggi layar lebih dari 2,5 detik", "LIHAT")
            else:
                kecil[o] = 0
            for a, b_, siapa in c["wajah"]:
                if siapa is o and a <= t <= b_:
                    tt = [o.MK @ V(o.muka(x, z, 0.012).tolist()) for x, z in ((-0.068, 0.02), (0.068, 0.02), (0, -0.11), (0, 0.02), (-0.10, -0.05), (0.10, -0.05))]
                    luar = sum(1 for p in tt if not (0.02 < world_to_camera_view(sc, kam, p).x < 0.98 and 0.02 < world_to_camera_view(sc, kam, p).y < 0.98))
                    halang = {}
                    for p in tt:
                        d = p - mata
                        for x in aktif + [y for q in c["tokoh"] for y in tubuh[q] if y.v and "_muka" not in y.o.name]:
                            h = x.bvh.ray_cast(mata, d.normalized(), d.length - 0.01)
                            if h[0] is not None:
                                halang[x.o.name] = halang.get(x.o.name, 0) + 1
                                break
                    balik = (o.MK.to_3x3() @ V((0, -1, 0))).normalized().dot((mata - o.MK.translation).normalized())
                    if luar >= 3 or balik < 0.1:
                        catat("WAJAH", o.nama + " keluar layar", t, luar, "wajah keluar layar atau membelakangi kamera")
                    elif sum(halang.values()) >= 3:
                        s = max(halang, key=halang.get)
                        catat("WAJAH", f"{o.nama} tertutup {s}", t, sum(halang.values()), f"{sum(halang.values())} dari 6 titik wajah tertutup, terutama {s}")
        for nama, A, B, a, b_, tol in c["sambung"]:
            if a <= t <= b_:
                d = (V(A()) - V(B())).length
                if d > tol:
                    catat("LEPAS", nama, t, d - tol, f"berjarak {d * 100:.1f} cm, wajarnya paling jauh {tol * 100:.0f} cm")
        # gerakan melompat dan benda yang tiba-tiba muncul
        lacak = {b.o.name: b.kotak for q in c["tokoh"] for b in tubuh[q] if b.v and any(k in b.o.name for k in ("_muka", "telapak_tangan", "_sol")) and not tersembunyi(b.o)}
        lacak.update({b.o.name: b.kotak for b in aktif})
        for k, kt in lacak.items():
            p = (kt[0] + kt[1]) / 2
            l = jejak.get(k)
            if l and not baru_potong and l[2] == f - langkah:
                v1 = p - l[0]
                if l[1] is not None and (v1 - l[1]).length > 0.16 * langkah and v1.length > 0.12 * langkah:
                    catat("LOMPAT", k, t, (v1 - l[1]).length, f"{k} pindah {v1.length * 100:.0f} cm dalam satu frame")
                jejak[k] = (p, v1, f)
            else:
                jejak[k] = (p, None, f)
        ada = {}
        for b in lain:
            h = not tersembunyi(b.o)
            ada[b.o.name] = h
            if b.o.name in tampak and tampak[b.o.name] != h and not baru_potong and not any(x in b.o.name for x in c["muncul"]):
                b.segar()
                u = [world_to_camera_view(sc, kam, V((x, y, z))) for x in (b.kotak[0].x, b.kotak[1].x) for y in (b.kotak[0].y, b.kotak[1].y) for z in (b.kotak[0].z, b.kotak[1].z)]
                L = max(0, min(1, max(q.x for q in u)) - max(0, min(q.x for q in u))) * max(0, min(1, max(q.y for q in u)) - max(0, min(q.y for q in u)))
                if all(q.z > 0 for q in u) and L > 0.015:
                    catat("MUNCUL", b.o.name, t, L, f"{b.o.name} {'muncul' if h else 'hilang'} mendadak, {L * 100:.0f}% layar")
        tampak = ada
    # permukaan mendatar bertumpuk
    dt = []
    for b in lain:
        if tersembunyi(b.o) or not b.v:
            continue
        atas = b.kotak[1].z
        luas = sum(p.area for p in b.o.data.polygons if (b.o.matrix_world.to_3x3() @ p.normal).normalized().z > 0.98 and abs((b.o.matrix_world @ p.center).z - atas) < 0.002)
        if luas > 0.05:
            dt.append((atas, b))
    dt.sort(key=lambda x: x[0])
    for i, (z1, a) in enumerate(dt):
        for z2, b in dt[i + 1:]:
            if z2 - z1 > 0.0025:
                break
            lx = min(a.kotak[1].x, b.kotak[1].x) - max(a.kotak[0].x, b.kotak[0].x)
            ly = min(a.kotak[1].y, b.kotak[1].y) - max(a.kotak[0].y, b.kotak[0].y)
            x0, y0 = max(a.kotak[0].x, b.kotak[0].x), max(a.kotak[0].y, b.kotak[0].y)
            kena = sum(1 for i in range(6) for j in range(6) for p in [V((x0 + lx * (i + 0.5) / 6, y0 + ly * (j + 0.5) / 6, z1))] if all((q.bvh.find_nearest(p, 0.003)[0]) is not None for q in (a, b))) if lx > 0.08 and ly > 0.08 else 0
            if kena >= 2:
                catat("BERKEDIP", f"{a.o.name} dan {b.o.name}", 0.0, lx * ly, f"permukaan atas sama tinggi (beda {(z2 - z1) * 1000:.1f} mm), akan berkedip")
    return sorted(temuan.values(), key=lambda r: (r["level"] != "GAGAL", -r["frame"])), potong


def waktu_lihat(pada, durasi, potong, fps=30, per=3, cepat=6):
    """Saat yang wajib dilihat mata: awal, tengah, akhir tiap potongan, ditambah saat gerakan paling cepat."""
    t = set()
    for a, b in zip(potong, potong[1:]):
        for i in range(per):
            t.add(round(a + (b - a) * (0.06 + 0.88 * i / max(1, per - 1)), 2))
    o = [x for x in getattr(pada, "periksa", {}).get("tokoh", [])]
    if o:
        g, l = [], None
        for f in range(0, int(durasi * fps), 2):
            pada(f / fps)
            p = [x.tangan[s].matrix_world.translation.copy() for x in o for s in (1, -1)]
            if l:
                g.append((sum((a - b).length for a, b in zip(p, l)), f / fps))
            l = p
        for _, x in sorted(g, reverse=True)[: cepat * 6: 6]:
            t.add(round(x, 2))
    return sorted(x for x in t if 0 <= x < durasi)


def utama():
    a = sys.argv[sys.argv.index("--") + 1:]
    berkas, nama, keluar, langkah = os.path.abspath(a[0]), a[1], os.path.abspath(a[2]), int(a[3]) if len(a) > 3 else 1
    os.makedirs(keluar, exist_ok=True)
    for x in os.listdir(keluar):
        if x.startswith(("bukti-", "lihat-", "laporan")):
            os.remove(os.path.join(keluar, x))
    sys.path.insert(0, os.path.dirname(berkas))
    sp = importlib.util.spec_from_file_location("adegan_periksa", berkas)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    import dasar
    dasar.mulai()
    pada, durasi = m.ADEGAN[nama]()
    dasar.siapkan(360, 640, 8)  # sebelum memeriksa: letak di layar dihitung terhadap layar tegak
    hasil, potong = periksa(pada, durasi, dasar.FPS, langkah)
    gagal = [r for r in hasil if r["level"] == "GAGAL"]
    print(f"PERIKSA {nama}: {int(durasi * dasar.FPS / langkah)} frame, GAGAL {len(gagal)}, LIHAT {len(hasil) - len(gagal)}")
    for r in hasil[:40]:
        print(f"  {r['level']:5} {r['kode']:10} detik {r['detik']:.2f} ({r['frame']} frame, {r['dari']:.2f}-{r['sampai']:.2f})  {r['ket']}")
    sc = bpy.context.scene

    def potret(t, nm):
        pada(t)
        bpy.context.view_layer.update()
        pada(t)  # bidikan yang mengikuti benda membaca letaknya dari panggilan pertama
        sc.render.filepath = os.path.join(keluar, nm)
        bpy.ops.render.render(write_still=True)

    if "--tanpa-gambar" not in sys.argv:
        for i, r in enumerate(hasil[:12]):
            potret(r["detik"], f"bukti-{i + 1:02d}-{r['kode']}-{r['detik']:.2f}.png")
        lt = waktu_lihat(pada, durasi, potong, dasar.FPS)
        for i, t in enumerate(lt):
            potret(t, f"lihat-{i + 1:03d}-{t:.2f}.png")
        print("LIHAT", len(lt), "gambar di", keluar)
    json.dump(dict(fps=dasar.FPS, potong=[round(x, 3) for x in potong[1:-1]], tokoh=periksa.muka), open(os.path.join(keluar, "wajah.json"), "w", encoding="utf-8"))
    json.dump(dict(adegan=nama, langkah=langkah, gagal=len(gagal), temuan=hasil), open(os.path.join(keluar, "laporan.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    sys.exit(1 if gagal else 0)


if __name__ == "__main__":
    utama()

"""Gambar uji suasana malam sebelum adegan dibuat. blender -b --factory-startup -P lihat_malam.py -- <halaman|kucing|alun> <keluaran.png> <lebar> <tinggi> <sampel> [detik]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from malam import *

ARG = sys.argv[sys.argv.index("--") + 1:]


def halaman_rumah():
    malam()
    kotak((0, 3, -.05), (40, 40, .1), bahan_foto("polyhaven:dirt_floor", 2.6, warna="#8A7358", campur=.35), tumpul=0).name = "tanah"
    kotak((0, .2, .006), (6.4, 5.4, .02), bahan_foto("polyhaven:brick_pavement_02", 1.7, warna="#C9A98A", campur=.45), tumpul=.004).name = "paving"
    rumah((-1.35, 2.9, 0)); kampung_jauh(10.5); tiang_listrik((3.1, 6.2, 0), [(-9, 9, 0), (12, 7, 0)])
    PG = bahan_foto("polyhaven:painted_plaster_wall", 2.0, warna="#7FB7A6", campur=.65)                     # tembok pagar rendah, tempat kucing duduk
    kotak((2.55, 1.4, .46), (.16, 5.2, .92), PG).name = "pagar"; kotak((2.55, 1.4, .95), (.26, 5.3, .07), bahan("lis-pagar", "#EFE5CF", .7)).name = "pagar_atas"
    def T_(a, p, z=0, **k): o = muat(a, putar=z, **k); o.location = p; return o
    T_("grab3d:bicycle", (-1.62, 1.25, .016), 68, tinggi=1.0); T_("polyhaven:plastic_monobloc_chair_01", (1.75, 1.15, .016), -28, tinggi=.86); T_("polyhaven:wooden_stool_01", (1.18, .72, .016), 10, tinggi=.42)
    T_("polyhaven:potted_plant_01", (.95, 2.35, .12), 40, tinggi=.95); T_("polyhaven:potted_plant_01", (-3.2, 1.4, .016), 0, tinggi=1.05); T_("polyhaven:planter_pot_clay", (1.45, 2.5, .016), 0, tinggi=.34); T_("polyhaven:wooden_bucket_02", (2.1, .35, .016), 0, tinggi=.34)
    T_("polyhaven:tree_small_02", (4.1, 4.6, 0), 30, tinggi=4.6); T_("polyhaven:Lantern_01", (1.18, .72, .436), 20, tinggi=.30); bola((1.18, .72, .53), .030, nyala("api-lentera", "#FFC061", 14), (1, 1, 1.5)); titik_lampu((1.18, .72, .60), 6, "#FFB04A", .04)
    W = ("#FFC46B", "#FF7D6B", "#7FD6FF", "#FFD98A", "#9BE38B"); lampu_gantung((-3.6, 1.7, 2.62), (2.34, -.95, 2.75), 14, .40, 7, W); lampu_gantung((-3.6, 1.7, 2.62), (2.7, 3.6, 2.9), 12, .35, 5, W)
    tabung((2.34, -.95, 0), (2.34, -.95, 2.8), .028, bahan("tiang-bambu", "#B89552", .6), seg=12)


def kembang_jauh():
    return [Mekar((3.4, 26, 11.5), 0.0, ("#FF5A46", "#FFC46B"), 3.6, 130, 2.6, "inti", 3, .045, 8), Mekar((-5.5, 30, 14.5), .35, ("#5BD6FF",), 3.0, 110, 2.6, "bola", 5, .045, 7), Mekar((-.8, 32, 9.2), .55, ("#7BE07B",), 2.2, 90, 2.6, "bola", 8, .045, 7)]


def adegan_halaman():
    halaman_rumah(); g, bara, li, J = panggangan((.78, -.62, .016), -14); o = baju_tema(os.environ.get("BAJU", "B")); F = kembang_jauh()
    a = AsapHalus((.78, -.60, .72)); k = Kamera(26, 3.2); lampu((-1.7, -3.2, 2.2), (-.2, -.4, 1.05), 44, 1.4, "#FFE6C8"); lampu((1.3, -1.9, .9), (-.2, -.4, 1.0), 9, .5, "#FF9A55"); lampu((1.2, 1.2, 2.5), (-.3, -.4, 1.2), 60, .6, "#7FA6FF")
    P = T((-.30, -.45, .016)) @ R(22, "Z")
    def f(v):
        o.atur(P.translation, 22, wajah="senyum", lirik=(.35, .55), kepala=(-9, 8, 4), kanan=P @ V((-.33, -.16, .47)), kiri=P @ V((.40, -.18, .72)))
        k.lihat((-.10, -4.45, 1.62), (.14, .2, 1.36), o.depan_muka()); a.perbarui(v, (-.10, -4.45, 1.62))
        for b in F: b.perbarui(v, (-.18, -4.55, 1.18))
    return f


def adegan_kucing():
    halaman_rumah(); c, _ = kucing_pita(); F = kembang_jauh() + [Mekar((-13.5, 19, 11.2), .1, ("#FFC46B", "#FF5A46"), 3.6, 140, 2.8, "inti", 11, .040, 8), Mekar((-9.0, 21, 12.8), .4, ("#FF7FD0",), 2.8, 120, 2.6, "bola", 12, .040, 7)]; k = Kamera(43, 2.2)
    m = (3.62, -1.02, 1.10); lampu((3.9, -.1, 2.0), (2.55, .4, 1.3), 30, .7, "#FFE0B8"); lampu((1.6, 1.2, 2.0), (2.55, .45, 1.3), 30, .5, "#FFB36B"); lampu((3.3, 1.9, 2.1), (2.55, .45, 1.3), 26, .5, "#7FA6FF"); lampu((3.1, -1.4, .9), (2.55, .3, 1.25), 5, .5, "#BFD2FF")
    M = T((2.55, .36, .985)) @ R(-72, "Z")
    def f(v):
        c.atur(M, ekor=v, kaget=.30, lirik=(-.05, .15), kepala=(-4, 20, 4), napas=v, angin=v); bpy.context.view_layer.update(); k.lihat(m, (2.50, .40, 1.36), c.kp.matrix_world.translation)
        for b in F: b.perbarui(v, m)
    return f


def adegan_alun(depan=False):
    malam(); kotak((0, 10, -.05), (90, 90, .1), bahan_foto("polyhaven:brick_pavement_02", 1.7, warna="#8D8478", campur=.4), tumpul=0).name = "tanah"
    rn = random.Random(7); J = {}
    for nm in ("kantor", "ibu", "anak", "pedagang", "gadis", "kakek", "pelari", "ibu2"):                    # tiap warga punya dua pose: menonton dan mengangkat tangan
        for q, pose in enumerate((dict(), dict(kiri=V((.30, -.12, 1.28)), kanan=V((-.30, -.14, 1.30))), dict(kanan=V((-.18, -.30, 1.16))))):
            o = warga(f"{nm}-{q}"); o.atur((0, 0, 0), 0, kepala=(-16, 0, 0), wajah="tawa", lirik=(0, .6), **pose); J[nm, q] = beku(o)
    K = list(J)
    for b in range(17):
        for i in range(-9, 10):
            x, y = i * .92 + rn.uniform(-.22, .22) + (.46 if b % 2 else 0), 1.35 + b * 1.02 + rn.uniform(-.2, .2)
            if depan: y = -y - .1
            if abs(x) < .55 and b < 1: continue
            n = rn.choice(K); patung(J[n], T((x, y, 0)) @ R(180 + rn.uniform(-14, 14), "Z") @ Matrix.Scale(rn.uniform(.92, 1.08), 4), f"warga_{n[0]}")
    for s in (-1, 1):
        for i in range(5): muat("grab3d:" + ("mixed-use-building", "apartment-building", "corner-shop", "cafe-building", "apartment-building")[i], tinggi=(8, 11, 7, 6, 12)[i], putar=90 * s).location = (-s * (13.5 + i % 2) * (.62 if depan else 1), (2 + i * 6.5) * (-1 if depan else 1), 0)
        T1 = muat("polyhaven:tree_small_02", tinggi=6.5, putar=40 * s); T1.location = (s * (5.2 if depan else 8.8), -9 if depan else 9, 0)
        for y in ((-4, -9, -15) if depan else (3, 10, 17)): tabung((s * 6.6, y, 0), (s * 6.6, y, 4.2), .05, bahan("tiang-gelap", "#22252E", .5), seg=12); bola((s * 6.6, y, 4.3), .20, nyala("lampu-taman", "#FFD9A0", 10)); titik_lampu((s * 6.6, y, 4.0), 120, "#FFC98A", .2)
    for y in ((-3, -6.5, -10.5) if depan else (4, 9, 14)): lampu_gantung((-6.6, y, 4.3), (6.6, y + 1.5, 4.3), 22, .9, 10, ("#FFC46B", "#FF7D6B", "#7FD6FF", "#FFE9A8"), 7)
    M = bahan("gapura", "#E9E2D2", .5)                                                                     # tugu di tengah alun-alun
    kotak((0, 24, .6), (4.5, 4.5, 1.2), M); tabung((0, 24, 1.2), (0, 24, 10.5), .95, M, r2=.42); bola((0, 24, 11.0), .62, nyala("puncak-tugu", "#FFC64A", 5)); lampu((0, 19, 1.0), (0, 24, 7), 900, 1.5, "#FFD9A0")
    F = [Mekar((0, 34, 31), 0, ("#FFE9A8", "#FF4A3D"), 17, 340, 3.4, "inti", 1, .105, 9), Mekar((-11.5, 36, 22.5), .26, ("#4BE08A",), 10, 230, 3.0, "bola", 2, .090, 8), Mekar((11.6, 37, 22), .36, ("#4BA8FF", "#BFE4FF"), 10, 230, 3.0, "bola", 3, .090, 8),
         Mekar((-9.0, 40, 44), .06, ("#FFC64A",), 14, 190, 3.6, "jurai", 4, .100, 8), Mekar((10.5, 40, 43), .44, ("#FF5FC8", "#FFD0F0"), 10, 210, 3.0, "inti", 5, .095, 8)]
    A = AsapLangit([(-6, 41, 22), (5, 42, 25), (0, 43, 17), (-10, 43, 15), (10, 43, 14), (1, 43, 34)], "#8C7FB0", 7.5, .085)
    o = baju_tema(os.environ.get("BAJU", "B")); P = T((0, .15, 0)) @ R(180, "Z"); k = Kamera(34 if depan else 17, 2.4 if depan else 5.6); W = 1 if depan else -1
    if depan: lampu((-2.6, 3.4, 4.2), (0, 0, 1.2), 150, 1.6, "#FF6A52"); lampu((2.6, 3.2, 3.8), (0, 0, 1.2), 120, 1.6, "#58B6FF"); lampu((.2, 4.2, 2.6), (0, 0, 1.2), 70, 1.4, "#FFE3B0"); lampu((0, -2.4, 3.4), (0, 0, 1.3), 90, 1, "#FFC36B"); lampu((0, 5, 7), (0, -4, 1), 420, 4, "#FFB98A")
    else: lampu((-2.4, -2.8, 2.8), (0, .2, 1), 62, 1.4, "#FFD9B0"); lampu((-5, 7, 7), (0, 2, 1.2), 520, 3, "#FF8A5A"); lampu((5, 7, 7), (0, 2, 1.2), 420, 3, "#6FB4FF"); lampu((2.2, -.8, 2.6), (0, .15, 1.3), 40, .6, "#FFC98A")
    def f(v):
        o.atur(P.translation, 180, wajah="tawa", kepala=(-15, 0, 0), kiri=P @ V((.36, -.10, 1.24)), kanan=P @ V((-.36, -.10, 1.26)), kaki_kiri=(.03, 0, 0), kaki_kanan=(-.03, 0, 0))
        m = (.42, 2.75, .98) if depan else (.25, -3.15, .62); k.lihat(m, (.02, 0, 1.36) if depan else (.0, 6, 5.35), o.depan_muka())
        for b in F: b.perbarui(v, m, 2600)
        A.perbarui(v, m)
    return f


def adegan_baju():
    """Dua pilihan baju, depan dan belakang, di halaman yang sama."""
    halaman_rumah(); F = kembang_jauh(); k = Kamera(33, 5.6); m = (.10, -5.3, 1.35); BL = os.environ.get("SISI") == "belakang"; O = [(baju_tema(p, f"h{p}"), x, a + (180 if BL else 0), -.85) for p, x, a in (("A", -.50, 8), ("B", .50, -8))]
    lampu((-1.7, -3.6, 2.4), (0, -.6, 1.0), 95, 1.8, "#FFE9CF"); lampu((2.2, -3.0, 2.0), (0, -.6, .9), 60, 1.2, "#FFE0C0"); lampu((0, 2.0, 2.7), (0, 0, 1), 60, 1.2, "#86ACFF")
    def f(v):
        for i, (o, x, a, y) in enumerate(O): o.atur((x, y, .016), a, wajah=("senyum", "tawa", "senyum", "senyum")[i], kepala=(-3, 0, 0))
        k.lihat(m, (.02, 0, .92), (0, -.85, 1))
        for b in F: b.perbarui(v, m)
    return f


def adegan_rambut():
    """Dua gaya rambut remaja berjajar; SUDUT memutar semuanya."""
    malam(); kotak((0, 6, -.05), (60, 60, .1), bahan("lantai-uji", "#3B4A74", .9), tumpul=0); k = Kamera(110, 6); m = (0, -5.2, 1.42); sd = float(os.environ.get("SUDUT", "0")); O = [(baju_tema("B", f"h{g}", g), x) for g, x in (("koma", -.45), ("belah", .45))]
    lampu((-1.7, -3.6, 2.4), (0, 0, 1.0), 110, 1.8, "#FFE9CF"); lampu((2.4, -3.0, 2.0), (0, 0, .9), 70, 1.2, "#FFE0C0"); lampu((0, 2.0, 2.7), (0, 0, 1), 80, 1.2, "#86ACFF")
    def f(v):
        for i, (o, x) in enumerate(O): o.atur((x, 0, .0), sd, wajah=("senyum", "tawa", "senyum")[i], kepala=(-3, 0, 0))
        k.lihat(m, (0, 0, 1.33), (0, 0, 1))
    return f


def adegan_ekspresi():
    """Semua ekspresi tokoh utama."""
    malam(); kotak((0, 6, -.05), (60, 60, .1), bahan("lantai-uji", "#3B4A74", .9), tumpul=0); k = Kamera(62, 6); m = (0, -7.4, 1.6); NM = ("datar", "senyum", "tawa", "kaget", "ngeri", "bingung", "kesal", "sedih"); O = [baju_tema("B", f"e{i}") for i in range(8)]
    lampu((-1.7, -3.6, 2.4), (0, 0, 1.0), 170, 1.8, "#FFE9CF"); lampu((2.4, -3.0, 2.0), (0, 0, .9), 110, 1.2, "#FFE0C0"); lampu((0, 2.0, 2.7), (0, 0, 1), 80, 1.2, "#86ACFF")
    def f(v):
        for i, o in enumerate(O): o.atur(((i % 4 - 1.5) * .82, .7 * (1 - i // 4), .74 * (1 - i // 4) - .45), 0, wajah=NM[i], kepala=(-3, 0, 0))
        k.lihat(m, (0, 0, 1.12), (0, 0, 1))
    return f


def adegan_pemeran():
    """Katalog semua pemeran 3D Real Setup 1. BARIS=1 tokoh utama dan kerabat, BARIS=2 warga; SUDUT memutar semuanya."""
    malam(); bpy.context.scene.world = None; bpy.context.scene.world = bpy.data.worlds.new("polos"); bpy.context.scene.world.color = (.55, .62, .74); D = bahan("dinding-uji", "#AFC0D8", .95); kotak((0, 4, 0), (40, .1, 20), D, tumpul=0); kotak((0, 0, -.05), (40, 9, .1), D, tumpul=0)
    sd = float(os.environ.get("SUDUT", "0")); HT = nyala("label-uji", "#16202C", .02); H = lambda n, **k: TokohBulat(n, **k)
    import pemeran as PM; br = os.environ.get("BARIS", "1"); O = []
    if br == "1": O = [("hoodie", PM.hero("hoodie", "p0", tulisan="2027")), ("jaket", PM.hero("jaket", "p1")), ("kaus", PM.hero("kaus", "p2")), ("piyama", PM.hero("piyama", "p3")), ("rambut koma", PM.hero("hoodie", "p4", "koma", warna="#3C8D5A")), ("gondrong", PM.warga("gondrong"))]
    if br == "2": O = [(n, PM.warga(n)) for n in ("kantor", "pelari", "gadis", "ibu", "ibu2", "kakek", "pedagang", "anak")]
    if br == "3":
        a, b = PM.kucing("persia"), PM.kucing("putih"); k = Kamera(62, 11); m = (0, -4.2, .75); lampu((-1.6, -3.0, 2.2), (0, 0, .4), 120, 1.6, "#FFF3E2"); lampu((2.0, -2.4, 1.6), (0, 0, .4), 60, 1.4, "#E4EEFF")
        for nm, x in (("persia", -.62), ("putih", .62)): tulisan(nm, (x, -.42, .045), .070, HT, (90, 0, 0), .002, None, HURUF)
        def f(v): a.atur(T((-.62, 0, 0)) @ R(sd - 90, "Z"), napas=v, angin=v); b.atur(T((.62, 0, .195)) @ R(sd - 90, "Z")); k.lihat(m, (0, 0, .36), (0, -.1, .4))
        return f
    j = .92; n = len(O); k = Kamera(50, 11); lb = n * j + .1; m = (0, -9.0, 1.15); k.o.data.sensor_fit = "HORIZONTAL"; k.o.data.lens = 36 * 9.0 / lb
    lampu((-3.4, -6, 4.2), (0, 0, .8), 900, 3.2, "#FFF3E2"); lampu((4.2, -5, 3.0), (0, 0, .8), 420, 3, "#E4EEFF"); lampu((0, 2.6, 4.2), (0, 0, 1), 260, 3, "#FFFFFF")
    for i, (nm, _) in enumerate(O): tulisan(nm, ((i - (n - 1) / 2) * j, -.62, .055), .092, HT, (90, 0, 0), .002, None, HURUF)
    def f(v):
        for i, (_, o) in enumerate(O): o.atur(((i - (n - 1) / 2) * j, 0, 0), sd, wajah="senyum")
        k.lihat(m, (0, 0, .80), (0, 0, 1))
    return f


def adegan_tangan():
    """Pilihan bentuk tangan berjajar, dengan pose yang sama."""
    malam(); bpy.context.scene.world = bpy.data.worlds.new("polos"); bpy.context.scene.world.color = (.55, .62, .74); D = bahan("dinding-uji", "#AFC0D8", .95); kotak((0, 4, 0), (40, .1, 20), D, tumpul=0); kotak((0, 0, -.05), (40, 9, .1), D, tumpul=0)
    HT = nyala("label-uji", "#16202C", .02); O = []; ps = os.environ.get("POSE", "berdiri")
    for i, gy in enumerate(("bola", "bulat", "jari", "sarung")): TokohBulat.GAYA_TANGAN = gy; O.append(baju_tema("B", f"t{i}")); tulisan(("SEKARANG", "A", "B", "C")[i], ((i - 1.5) * .98, -.62, .055), .11, HT, (90, 0, 0), .002, None, HURUF)
    k = Kamera(50, 11); lb = 4.0; m = (0, -9.0, 1.15); k.o.data.sensor_fit = "HORIZONTAL"; k.o.data.lens = 36 * 9.0 / lb; sd = float(os.environ.get("SUDUT", "0"))
    lampu((-3.4, -6, 4.2), (0, 0, .8), 900, 3.2, "#FFF3E2"); lampu((4.2, -5, 3.0), (0, 0, .8), 420, 3, "#E4EEFF"); lampu((0, 2.6, 4.2), (0, 0, 1), 260, 3, "#FFFFFF")
    PO = dict(berdiri=dict(wajah="senyum"), sorak=dict(wajah="tawa", kiri=(.405, -.15, 1.12), kanan=(-.405, -.15, 1.12), genggam=.1), tunjuk=dict(wajah="senyum", kanan=(-.33, -.30, 1.02), kiri=(.225, -.05, .60), genggam=(.8, 2), siku=(1, .55, -.1)), pegang=dict(wajah="kaget", kanan=(-.16, -.36, .72), kiri=(.16, -.36, .72), genggam=.95))[ps]
    def f(v):
        for i, o in enumerate(O): P = T(((i - 1.5) * .98, 0, 0)) @ R(sd, "Z"); o.atur(P.translation, sd, **{a: (P @ V(b) if a in ("kiri", "kanan") else b) for a, b in PO.items()})
        k.lihat(m, (0, 0, .80), (0, 0, 1))
    return f


mulai(); perbarui = dict(tangan=adegan_tangan, pemeran=adegan_pemeran, ekspresi=adegan_ekspresi, rambut=adegan_rambut, baju=adegan_baju, halaman=adegan_halaman, kucing=adegan_kucing, alun=adegan_alun, wajah=lambda: adegan_alun(True))[ARG[0]]()
v = float(ARG[5]) if len(ARG) > 5 else 1.1
perbarui(v); siapkan(int(ARG[2]), int(ARG[3]), int(ARG[4])); s = bpy.context.scene; s.render.filepath = os.path.abspath(ARG[1]); t = time.time(); bpy.ops.render.render(write_still=True); print("JADI", ARG[0], f"{time.time() - t:.1f} dtk")
for i in range(int(os.environ.get("ULANG", "0"))):                                                         # ukur waktu per frame sesudah pemanasan
    t = time.time(); perbarui(v + (i + 1) / FPS); s.render.filepath = os.path.join(os.environ["TEMP"], "ukur.png"); bpy.ops.render.render(write_still=True); print("FRAME", ARG[0], f"{time.time() - t:.2f} dtk")

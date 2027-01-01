"""Kota dan dapur di siang hari, dari video hentikan-waktu: jalan berderet toko, warga dalam kegiatannya, dan dapur pagi.

    from kota_siang import *
    kota(); H = patung_kota()          # jalannya memanjang ke +Y, trotoar setinggi 0,11 m
    latar = ruang(); ...; latar(w)     # dapur; latar(w) menggerakkan jam, tanaman, uap, dan debu
"""
from tempat import taruh
from bersama import *


def tanah_kota(x, y):
    """Tinggi tanah kota: jalan 0, trotoar 0,11 m."""
    return .11 if abs(x) > 2.54 else .0


def ruang(beku_=False):
    """Dapur pagi. Kembalikan fungsi latar(w, v)."""
    dalam_rumah()
    for p, u in (((1.98, -1.5, 1.4), (.06, 7, 3)), ((-1.98, -3.4, 1.4), (.06, 3, 3))): kotak(p, u, bahan("dinding-krem", "#F7EBD3", .9), tumpul=0).name = "dinding"
    d = muat("grab3d:kitchen", tinggi=2.95); d.location.z = -.211
    for o in d.children: o.name = "ruang_" + o.name
    kotak((0, -1.2, -.022), (9, 9, .03), bahan("lantai-ubin", "#F3EFE4", .16, Coat_Weight=.5)).name = "lantai"
    A, B = bahan("ubin-a", "#5FB3AE", .14, "#57A9A4", 3, Coat_Weight=.6), bahan("ubin-b", "#F6F1E4", .14, "#EDE6D6", 3, Coat_Weight=.6); r = {0: Rakit(), 1: Rakit()}; u = .42
    for i in range(-9, 9):
        for j in range(-12, 5): x, y, g = i * u, j * u, .006; r[(i + j) % 2].tambah([(x + g, y + g, .008), (x + u - g, y + g, .008), (x + u - g, y + u - g, .008), (x + g, y + u - g, .008)], [(0, 1, 2, 3)], (1, 1, 1))
    for k, m in ((0, A), (1, B)): r[k].jadi("ubin", [m], mulus=False)
    PL = bahan("plafon", "#FBF6EA", .9); kotak((0, -1, 2.86), (8, 8, .06), PL, tumpul=0).visible_shadow = False
    KY = bahan("balok", "#D9AE78", .6, "#C4935B", 4, .08, (1, 9, 9))
    for y in (1.2, .1, -1.0): o = kotak((0, y, 2.74), (7, .16, .18), KY); o.visible_shadow = False
    P = lambda a, l, **k: (lambda o: (setattr(o, "location", l), o)[1])(muat(a, **k))
    kotak((-.02, -.55, .013), (1.5, .95, .012), bahan_foto("polyhaven:quatrefoil_jacquard_fabric", .5, warna="#E9A23B", campur=.55), tumpul=.005).name = "karpet"
    tn = [P("polyhaven:potted_plant_02", (-.95, 1.52, .84), tinggi=.52), P("polyhaven:potted_plant_04", (.28, 1.62, 1.47), tinggi=.2)]
    lamp = P("polyhaven:modern_ceiling_lamp_01", (.55, -.35, 2.02), tinggi=.8)
    bingkai((1.94, -.9, 1.62), .42, .52, "#BFE3EE", -90, 0); bingkai((1.94, -1.6, 1.78), .34, .34, "#F6D9A8", -90, 1); bingkai((1.94, -1.62, 1.28), .30, .38, "#D9EBD0", -90, 2); bingkai((1.94, -.2, 1.7), .3, .4, "#F9D7CF", -90, 1)
    jam = Jam(T((.18, 1.775, 2.36)) @ R(90, "X"), .19)
    for x in (-.62, 0, .62): o = kotak((-3.9 + x * .7, -3.4 - x * .7, 3.0), (.07, .07, 3.0), PL, rot=45); o.visible_camera = False
    o = kotak((-3.9, -3.4, 2.9), (1.8, .07, .07), PL, rot=-45); o.visible_camera = False
    db, uap = Debu(((-1.6, -.75, .5), (1.6, 1.2, 2.5)), 60, .0026, kuat=1.3), Asap((.80, 1.40, 1.12), .55, .035, 3, .22)
    def latar(w, v=0.0, getar=0.0):
        db.perbarui(w); uap.perbarui(w); jam.atur(w, getar)
        for i, g in enumerate(tn): g.rotation_euler = (.025 * math.sin(w * 1.3 + i), .03 * math.sin(w * 1.1 + 2 * i), 0)
        lamp.rotation_euler = (.02 * math.sin(w * 1.5), .03 * math.sin(w * 1.2), 0)
    latar.jam = jam
    return latar


def rumah_hero(x, y):
    """Muka rumah tokoh: pintunya hijau seperti pintu dapur, dan terbuka."""
    g = kosong("rumah"); g.matrix_world = T((x, y, 0)) @ R(90, "Z"); K = lambda p, s, m, **k: kotak(p, s, m, induk=g, **k)
    M, PT = bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna="#F4C95D", campur=.75), bahan("lis-putih", "#FFFBF0", .6)
    K((-1.45, 1.5, 1.6), (1.9, 3, 3.2), M); K((1.45, 1.5, 1.6), (1.9, 3, 3.2), M); K((0, 1.5, 2.75), (1.0, 3, .9), M); K((0, 2.9, 1.2), (1.0, .1, 2.4), bahan("gelap-dalam", "#6B4A35", .9))
    K((0, 1.5, 3.28), (5.0, 3.3, .16), PT); K((0, -.35, 2.52), (1.7, .9, .08), bahan("atap-kecil", "#D9573F", .6), rot=12, sumbu="X")
    for s in (-1, 1): K((s * .53, -.02, 1.15), (.08, .12, 2.34), PT); K((s * 1.5, -.03, 1.45), (.95, .08, 1.05), PT); K((s * 1.5, -.07, 1.45), (.80, .05, .90), bahan("kaca-biru", "#8FD0EE", .08, Coat_Weight=.8)); K((s * 1.5, -.10, 1.45), (.05, .05, .9), PT); K((s * 1.5, -.16, .86), (1.05, .26, .16), bahan("pot-kayu", "#A8673B", .7))
    for s in (-1, 1):
        for i in range(7): o = bola((s * 1.5 + (i - 3) * .14, -.17, .99 + .03 * (i % 2)), .075, bahan(("bunga-a", "bunga-b")[i % 2], ("#EE6C7B", "#7CC16A")[i % 2], .7), induk=g, seg=14)
    p = kosong("pintu", g); p.matrix_basis = T((-.49, .0, 0)) @ R(100, "Z"); kotak((.48, 0, 1.13), (.94, .06, 2.2), bahan("pintu-hijau", "#57B894", .4), induk=p); bola((.86, -.06, 1.05), .035, bahan("gagang-emas", "#E9B949", .25, Metallic=.8), induk=p)
    K((0, -.42, .04), (1.3, .7, .18), bahan("teras", "#D8CDBB", .8)); kotak((0, -.45, .137), (.8, .42, .02), bahan("keset", "#8A5A35", .95), induk=g)
    return g


def kota(jauh=True, hujan_=1500, benih=4, pohon=True):
    """Jalan kota pagi hari yang ramai. Jalannya memanjang ke +Y; trotoar setinggi 0,11 m."""
    siang()
    AS, BT = bahan_foto("polyhaven:asphalt_02", 2.6, warna="#7F8892", campur=.35), bahan_foto("polyhaven:brick_pavement_02", 1.8, warna="#E3C9A8", campur=.45)
    kotak((0, 12, -.05), (5.2, 60, .1), AS, tumpul=0).name = "aspal"
    for s in (-1, 1): kotak((s * 4.6, 12, .03), (3.8, 60, .16), BT, tumpul=.02).name = "trotoar"; kotak((s * 2.62, 12, .035), (.16, 60, .17), bahan("kerb", "#F4EFE2", .7), tumpul=.02).name = "tepi_trotoar"
    kotak((0, 12, -.12), (70, 80, .1), bahan("tanah", "#A9C77F", .9), tumpul=0).name = "tanah"
    MK = bahan("marka", "#FBF8EE", .6)
    for i in range(18): kotak((0, -10 + i * 2.6, .003), (.13, 1.25, .010), MK, tumpul=0).name = "marka"
    for i in range(7): kotak((-2.1 + i * .7, 9.0, .009), (.38, 2.2, .010), MK, tumpul=0).name = "zebra"
    def deret(sisi, y, isi):
        for a, t in isi:
            o = muat("grab3d:" + a, tinggi=t, putar=90 * sisi); lx, ly, _ = o["ukuran"]; o.location = (-sisi * (4.35 + lx / 2), y + ly / 2, .09); y += ly + .25
            for c in o.children: c.name = "gedung_" + c.name
        return y
    rumah_hero(-4.5, -2.6)
    deret(1, .15, [("flower-shop", 5.2), ("cafe-building", 5.8), ("noodle-shop-front", 6.0), ("corner-shop", 7.2), ("mixed-use-building", 9)]); deret(1, -11.0, [("cafe-building", 5.4)])
    deret(-1, -9.5, [("mixed-use-building", 8.2), ("konbini-shop-front", 4.4), ("corner-shop", 7.4), ("flower-shop", 5.6), ("apartment-building", 10), ("cafe-building", 6.4)])
    o = muat("grab3d:apartment-building", tinggi=12); o.location = (0, 36, 0); o = muat("grab3d:apartment-building", tinggi=11, putar=180); o.location = (1, -19, 0); o = muat("grab3d:mixed-use-building", tinggi=9, putar=180); o.location = (-9.5, -18, 0); o = muat("grab3d:mixed-use-building", tinggi=9); o.location = (-10, 38, 0); o = muat("grab3d:mixed-use-building", tinggi=10); o.location = (11, 38, 0)
    if pohon:
        for y in (1.2, 7.4, 13.6, 20): taruh("grab3d:bush", (3.15, y, .08), y * 40, "pohon", tinggi=2.9)
        for y in (4.2, 11.6, 18): taruh("grab3d:bush", (-3.5, y, .08), y * 60, "pohon", tinggi=2.3)
    for y in (-1.2, 5.8, 13): taruh("polyhaven:street_lamp_01", (2.95, y, .11), 0, "tiang", tinggi=3.6)
    taruh("grab3d:traffic-light", (-2.95, 7.6, .11), 0, "tiang", tinggi=2.6); taruh("grab3d:fire-hydrant", (2.98, 3.2, .11), -90, "hidran", tinggi=.62)
    taruh("grab3d:1960s-compact-car", (1.35, 7.2, .008), 0, "mobil", tinggi=1.25); taruh("grab3d:food-truck", (1.45, 15.5, .008), 0, "mobil", tinggi=2.3); taruh("grab3d:1960s-compact-car", (-1.35, 19, .008), 180, "mobil", tinggi=1.25)
    taruh("grab3d:motorcycle", (-1.25, 11.8, .008), 180, "motor", tinggi=1.0); taruh("grab3d:bicycle", (-3.35, 2.9, .11), 75, "sepeda", tinggi=.95)
    taruh("grab3d:street-snack-cart", (3.45, -.2, .11), -90, "gerobak", tinggi=2.05)
    return taruh


def patung_kota(taruh=taruh):
    """Warga yang membeku di tengah kegiatannya. Kembalikan daftar (nama, mesh, matriks)."""
    H = []
    def jadi(o, M=None):
        bpy.context.view_layer.update(); A = o.A.copy(); m = beku(o); H.append((o.nama, m, A)); patung(m, A, "warga_" + o.nama); return A
    global KANTOR
    o = warga("kantor"); berjalan(o, (-1.0, 3.2, .008), 172, .20, 2.6, panjang=.24, wajah="ngeri", kanan=T((-1.0, 3.2, 0)) @ R(172, "Z") @ V((-.32, -.05, .52))); KANTOR = (o, o.MK.copy()); A = jadi(o); g = kosong("tas"); g.matrix_world = A @ T((-.33, -.05, .36)) @ R(14, "X"); kotak((0, 0, 0), (.09, .36, .25), bahan("tas", "#7A4A2A", .5), induk=g).name = "tas_isi"; cincin((0, 0, .14), .05, .010, bahan("tas", "#7A4A2A"), g, (1, 0, 0))
    o = warga("ibu"); P = T((-3.55, 1.0, .11)) @ R(12, "Z"); berjalan(o, P.translation, 12, .1, .8, wajah="senyum", kanan=P @ V((-.20, -.27, .98))); jadi(o); payung(P @ T((-.20, -.29, 1.62)) @ R(5, "Y"))
    o = warga("anak"); P = T((.55, 3.4, .42)) @ R(-25, "Z"); o.atur(P.translation, -25, wajah="tawa", kiri=P @ V((.30, -.16, 1.10)), kanan=P @ V((-.14, -.24, 1.16)), kaki_kiri=(0, .16, .10), kaki_kanan=(.02, -.12, .16), kepala=(-10, 0, 0)); jadi(o); b = bola(P @ V((.12, -.34, 1.42)), .13, bahan("bola", "#E5382C", .3, Coat_Weight=.6)); b.name = "bola_main"; cincin(b.location, .131, .012, bahan("putih-k", "#FFFDF6", .5), normal=(.4, .2, 1))
    o = warga("pedagang"); P = T((3.75, -1.15, .11)) @ R(-160, "Z"); o.atur(P.translation, -160, miring=6, wajah="senyum", kiri=P @ V((.20, -.34, .86)), kanan=P @ V((-.18, -.36, .84))); jadi(o)
    o = warga("gadis"); P = T((3.35, 4.7, .11)) @ R(-35, "Z"); o.atur(P.translation, -35, wajah="tawa", kanan=P @ V((-.22, -.36, 1.10)), samping=3, kepala=(0, 0, 8)); jadi(o); kotak(P @ V((-.22, -.40, 1.17)), (.085, .012, .16), bahan("hp-warga", "#2B2B30", .3), rot=-35).name = "hp_warga"
    o = warga("kakek"); P = T((-3.4, 6.2, .11)) @ R(25, "Z"); berjalan(o, P.translation, 25, .3, 1.4, .5, panjang=.12, wajah="datar", kanan=P @ V((-.27, -.24, .62))); jadi(o); tabung(P @ V((-.28, -.27, .01)), P @ V((-.27, -.25, .66)), .014, bahan("tongkat", "#7A4A2A", .5)).name = "tongkat"
    o = warga("pelari"); berjalan(o, (.4, 11.2, .06), -12, .02, 3, panjang=.26, wajah="senyum"); jadi(o)
    o = warga("ibu2"); berjalan(o, (-1.6, 9.0, .009), 88, .35, 1, wajah="datar"); jadi(o)
    return H

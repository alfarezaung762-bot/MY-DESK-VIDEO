"""Rumah tokoh dan kampungnya di Bekasi: kamar dengan jendela dua daun, halaman, pohon mangga, tetangga, dan gedung jauh. Jendela menghadap +Y."""
from salju import *
from baju import hero, warga, orang
from kampung import banner, perabot_kamar, rumah_warga, salju_ragam
JX, JZ0, JZ1, JW, DY = .35, .82, 1.92, 1.30, 1.90                                                          # jendela: tengah x, bawah, atas, lebar, letak dinding


def rumahku(luar=True, kasur=True, kipas=True, plafon=True, salju_=1.0):
    """Kamar tokoh, halamannya, dan kampung di sekelilingnya."""
    h = type("H", (), {})(); UB = bahan("ubin-kamar", "#D9C7A6", .22, "#CDB994", 3, Coat_Weight=.4); DD = bahan_foto("polyhaven:painted_plaster_wall", 2.2, warna="#BFD6D8", campur=.75); DL = bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna="#F3D9A6", campur=.7); KY = bahan("kusen", "#7A4B2C", .5, "#643C22", 6, .1, (1, 1, 8))
    kotak((0, 0, -.05), (4.6, 3.9, .1), UB, tumpul=0).name = "lantai"
    for i in range(-7, 8): kotak((i * .31, 0, .0012), (.010, 3.9, .0024), bahan("nat", "#A8936F", .8), tumpul=0).name = "nat"; kotak((0, i * .31 * .85, .0012), (4.6, .010, .0024), bahan("nat", "#A8936F", .8), tumpul=0).name = "nat_"
    x0, x1 = JX - JW / 2, JX + JW / 2
    def lap(x, w, z, t): kotak((x, DY + .03, z), (w, .06, t), DD, tumpul=0).name = "dinding"; kotak((x, DY + .13, z), (w, .14, t), DL, tumpul=0).name = "dinding_luar"
    lap((-2.3 + x0) / 2, x0 + 2.3, 1.4, 2.8); lap((2.3 + x1) / 2, 2.3 - x1, 1.4, 2.8); lap(JX, JW, JZ0 / 2, JZ0); lap(JX, JW, (JZ1 + 2.8) / 2, 2.8 - JZ1)
    for s in (-1, 1): kotak((s * 2.35, 0, 1.4), (.1, 4.0, 2.8), DD, tumpul=0).name = "dinding"
    kotak((0, -1.98, 1.4), (4.8, .1, 2.8), DD, tumpul=0).name = "dinding"
    if plafon: h.plafon = kotak((0, 0, 2.82), (4.8, 4.1, .05), bahan("plafon", "#EFE9DC", .9), tumpul=0); h.plafon.name = "plafon"
    for z in (JZ0 - .03, JZ1 + .03): kotak((JX, DY + .09, z), (JW + .16, .26, .07), KY).name = "kusen"
    for x in (x0 - .035, x1 + .035): kotak((x, DY + .09, (JZ0 + JZ1) / 2), (.07, .26, JZ1 - JZ0 + .12), KY).name = "kusen"
    h.ventilasi = [kotak((JX - .45 + i * .30, DY + .09, JZ1 + .24), (.20, .26, .13), bahan("lubang-angin", "#3A4650", .9), tumpul=0) for i in range(4)]; [setattr(q, "name", "ventilasi") for q in h.ventilasi]
    h.em, h.jari = bahan_embun("embun-kaca", (JX - .1, DY + .10, 1.0), skala=9); h.daun = []; KC = bahan("kaca", "#CFE4EE", .06, Alpha=.16, Coat_Weight=.8); KC.surface_render_method = "BLENDED"; w = JW / 2 - .01
    for s in (-1, 1):                                                                                      # dua daun jendela berengsel di sisi luar
        g = kosong("daun_jendela"); g.location = (JX + s * JW / 2, DY + .17, 0); K = lambda p, u, m, n="daun_jendela_": (lambda o: (setattr(o, "name", n), o)[1])(kotak(p, u, m, induk=g, tumpul=.004)); q = (JZ0 + JZ1) / 2; t = JZ1 - JZ0 - .02
        for x in (.03, w - .03): K((-s * x, 0, q), (.06, .04, t), KY)
        for z in (JZ0 + .04, q, JZ1 - .04): K((-s * w / 2, 0, z), (w, .04, .06), KY)
        a = K((-s * w / 2, 0, q), (w - .06, .008, t - .06), KC, "asap_kaca"); b = K((-s * w / 2, -.010, q), (w - .06, .002, t - .06), h.em, "asap_embun"); h.daun.append((g, s))
    h.buka = lambda q: [setattr(g.rotation_euler, "z", math.radians(-s * 118 * q)) for g, s in h.daun]; h.buka(0)
    if kasur:
        kotak((-1.52, .75, .22), (1.35, 2.1, .30), KY).name = "ranjang"; kotak((-1.52, .75, .44), (1.28, 2.02, .20), bahan("seprai", "#F4F1E8", .9), tumpul=.07).name = "kasur"; BN = bola((-1.52, 1.52, .605), .5, bahan("bantal", "#FFFFFF", .9), (.98, .44, .19), seg=48); BN.name = "bantal"; [setattr(q, "co", V((math.copysign(abs(q.co.x / .5) ** .62 * .5, q.co.x), math.copysign(abs(q.co.y / .5) ** .62 * .5, q.co.y), q.co.z))) for q in BN.data.vertices]; [q.data.polygons.foreach_set("use_smooth", [True] * len(q.data.polygons)) for q in bpy.data.objects if q.name == "kasur"]; h.selimut = kotak((-1.45, .30, .575), (1.36, 1.15, .12), bahan_pola("selimut-kamar", "#E2683C", "#F6E3C2", .10, .35), tumpul=.055); h.selimut.name = "selimut"
    perabot_kamar(JX, DY, kasur)
    if kipas:                                                                                              # kipas angin berdiri yang masih menyala pelan
        g = h.kipas = kosong("kipas"); g.matrix_world = T((1.62, 1.05, 0)) @ R(38, "Z"); PT, BR = bahan("kipas-putih", "#F2F2EE", .4), bahan("kipas-biru", "#4FA3D8", .35, Coat_Weight=.4); [setattr(q, "name", "kipas_") for q in (tabung((0, 0, 0), (0, 0, .05), .20, PT, g, 32), tabung((0, 0, .05), (0, 0, 1.0), .022, PT, g, 14), tabung((0, .10, 1.08), (0, -.02, 1.08), .075, PT, g, 24))]
        for r in (.10, .17, .24): cincin((0, -.10, 1.08), r, .0045, PT, g, (0, 1, 0)).name = "tali_kipas"
        for i in range(16): a = 2 * PI * i / 16; tabung((.05 * math.cos(a), -.11, 1.08 + .05 * math.sin(a)), (.24 * math.cos(a), -.10, 1.08 + .24 * math.sin(a)), .0035, PT, g, 6).name = "tali_kipas"
        h.bilah = kosong("bilah", g); h.bilah.location = (0, -.05, 1.08); [setattr(kotak((.115 * math.cos(a), 0, .115 * math.sin(a)), (.17, .008, .085), BR, -math.degrees(a), h.bilah, sumbu="Y"), "name", "kipas_bilah") for a in (0, 2.094, 4.189)]
    if not luar: return h
    # atap, halaman, tetangga
    G = bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna="#B5532F", campur=.35, normal=1.4); h.atap = []
    for s in (-1, 1): o = kotak((0, 0, 0), (5.6, 2.75, .10), G); o.matrix_world = T((0, s * 1.16, 3.42)) @ R(-s * 27, "X"); h.atap.append(o)
    kotak((0, 0, 4.03), (5.65, .22, .12), bahan("wuwungan", "#8E3E24", .8)).name = "wuwungan"; [kotak((s * 2.3, 0, 3.1), (.12, 3.9, .7), DL, tumpul=0) for s in (-1, 1)]
    TN = bahan_foto("polyhaven:dirt_floor", 2.6, warna="#8A7358", campur=.35); [setattr(kotak(p, u, TN, tumpul=0), "name", "tanah") for p, u in (((0, 47.1, -.015), (120, 90, .1)), ((0, -42.1, -.015), (120, 80, .1)), ((-32.42, 0, -.015), (60, 4.2, .1)), ((32.42, 0, -.015), (60, 4.2, .1)))]  # permukaannya di z = 0,035, tepat di bawah salju
    for i, (j, x, y, a) in enumerate((("kampung", -6.9, .4, 180), ("hijau", 7.0, .2, 180), ("gedek", -12.6, 1.2, 180), ("tingkat", 12.7, 1.0, 180), ("warung", -5.6, 17.6, 0), ("joglo", .4, 18.2, 0), ("tingkat", 6.4, 17.4, 0), ("hijau", -11.8, 17.8, 0), ("gedek", 12.6, 18, 0), ("kampung", -3.4, -8.5, 180), ("hijau", 3.6, -9.2, 180), ("kampung", -10, -9, 180), ("kampung", 10.4, -8.6, 180))): rumah_warga(j, (x, y + (1.5 if a else 0), 0), 4.6, a, i + 1, i)
    banner(T((1.72, DY + .235, 1.56)) @ R(180, "Z"), .56, bingkai=True, terang=.07)
    for x, y, t, p in ((-16, -34, 17, 180), (-4, -40, 22, 180), (9, -36, 18, 180), (21, -38, 24, 180), (-14, 44, 18, 0), (2, 48, 23, 0), (16, 44, 19, 0)): g = muat("grab3d:apartment-building", tinggi=t, putar=p); g.location = (x, y, 0); [setattr(c, "name", "gedung_" + c.name) for c in g.children]
    PG, LP = bahan_foto("polyhaven:painted_plaster_wall", 2.0, warna="#7FB7A6", campur=.65), bahan("lis-pagar", "#EFE5CF", .7); h.pagar = []
    for x, y, u in ((-4.35, 5.2, (.16, 6.2, .92)), (4.35, 5.2, (.16, 6.2, .92)), (-2.9, 8.3, (3.0, .16, .92)), (2.9, 8.3, (3.0, .16, .92))): kotak((x, y, .46), u, PG).name = "pagar"; q = kotak((x, y, .95 + .006 * (y > 8)), (u[0] + .10, u[1] + .10, .07), LP); q.name = "pagar_atas"; h.pagar.append(q)
    kotak((0, 11.4, .036), (70, 4.4, .02), bahan_foto("polyhaven:asphalt_02", 2.6, warna="#6A7280", campur=.4), tumpul=0).name = "aspal"; tiang_listrik((-5.2, 9.0, 0), [(8.5, 9.0, 0), (-20, 9.2, 0)]); tiang_listrik((8.5, 9.0, 0), [(24, 9.2, 0)])
    h.mangga = pohon_mangga((-2.75, 5.7, 0), 4.7); taruh("polyhaven:potted_plant_01", (2.2, 2.55, 0), 40, "pot", tinggi=.8); taruh("polyhaven:plastic_monobloc_chair_01", (-1.4, 3.0, 0), 200, "kursi", tinggi=.86); h.sp = Sepeda(); h.sp.parkir((2.95, 3.4, 0), 100)
    if salju_:
        bpy.context.view_layer.update(); bertutup(tebal=.17); salju_ragam(selimut, bahan_salju()); [selimut(q, .11, .02, 40 + i) for i, q in enumerate(h.pagar)]; h.tanah = hamparan(-24, 24, 2.12, 26, 0, .085, 3, bagi=.36); hamparan(-24, 24, -26, -2.1, 0, .085, 5, bagi=.5); [hamparan(a, b, -2.1, 2.14, 0, .085, 7 + k, bagi=.4) for k, (a, b) in enumerate(((-24, -2.45), (2.45, 24)))]
        for i, (x, y, r, t) in enumerate(((-2.75, 5.7, .8, .20), (3.6, 7.4, .9, .26), (-3.6, 2.7, .7, .24), (1.5, 7.9, .7, .18), (2.2, 2.6, .5, .15))): gundukan((x, y, .03), (r, r * .8), t, i)
        es_gantung((-2.6, 2.36, 2.80), (2.6, 2.36, 2.80), 30, (.10, .36), 4)
        h.kusen_salju = selimut(kotak((JX, DY + .25, JZ0 - .02), (JW + .14, .16, .05), KY), .075, .01, 21, .035, "salju_kusen")
    return h

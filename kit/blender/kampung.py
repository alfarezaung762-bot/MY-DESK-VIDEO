"""Kampung Indonesia untuk 3D Real Setup 1: enam jenis rumah, gapura gang, isi halaman, perabot kamar, dan banner kanal.

    from kampung import rumah_warga, gapura, banner, perabot_kamar, salju_ragam
    rumah_warga("joglo", (-5.2, 6.4, 0), arah=90)      # menghadap -Y sebelum diputar
Jenis: kampung (teras dua tiang), joglo (atap tumpang, tiang kayu), tingkat (dua lantai, atap dak, toren),
warung (toko kelontong), hijau (genteng hijau, gewel, parabola), gedek (anyaman bambu, amben, sangkar burung).
Gambarnya ada di .agents/skills/buat-video/pustaka/. Permintaan pemilik 31 Desember 2026: rumah dan perabot jangan seragam.
"""
import math
import os
import random

import bmesh
import bpy
import numpy as np
from aset import bahan_foto, muat
from dasar import PI, R, T, V, bahan, bola, cincin, dari_bm, hx, kosong, kotak, tabung, tali, taut, tulisan
from mathutils import Matrix, noise
from pemeran import HURUF
AKAR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
JENIS = ("kampung", "joglo", "tingkat", "warung", "hijau", "gedek")
CAT = ("#F3D9A6", "#C9D6E6", "#E8C3B0", "#BFD8C2", "#D8C6E0", "#F2B8A0", "#A9D3D8", "#F6E08E")
PINTU = ("#3F8F7A", "#A9502F", "#3E6F8F", "#7A4E2E", "#8A3B3B", "#2F7F8F")


def _nyala(nama, warna, kuat):
    m = bahan(nama, warna, .4); b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = (*hx(warna), 1), kuat; return m


def _anyaman(nama="anyaman-bambu", a="#E2C384", b="#B88C48", besar=13):
    """Dinding gedek: anyaman bambu kotak-kotak miring."""
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bahan(nama, a, .75); nt = m.node_tree; p = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); N, L = nt.nodes.new, nt.links.new; c, k, w, bp = N("ShaderNodeTexCoord"), N("ShaderNodeTexChecker"), N("ShaderNodeMapping"), N("ShaderNodeBump"); w.inputs["Rotation"].default_value = (0, math.radians(45), 0); k.inputs["Scale"].default_value = besar; k.inputs["Color1"].default_value, k.inputs["Color2"].default_value = (*hx(a), 1), (*hx(b), 1); L(c.outputs["Object"], w.inputs[0]); L(w.outputs[0], k.inputs[0]); L(k.outputs[0], p.inputs["Base Color"]); bp.inputs["Strength"].default_value = .4; bp.inputs["Distance"].default_value = .01; L(k.outputs[1], bp.inputs["Height"]); L(bp.outputs[0], p.inputs["Normal"]); return m


def _limas(g, bawah, atas, y, m, tebal=.09):
    """Atap limas terpancung. bawah/atas: (lebar, dalam, tinggi)."""
    bm = bmesh.new(); Q = []
    for w, d, z in ((bawah[0], bawah[1], bawah[2] - tebal), bawah, atas): Q.append([bm.verts.new((sx * w / 2, sy * d / 2, z)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    bm.faces.new(Q[0][::-1]); bm.faces.new(Q[2]); [bm.faces.new((a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i])) for a, b in zip(Q, Q[1:]) for i in range(4)]; o = dari_bm("atap_limas", bm, m, induk=g, mulus=False); o.matrix_basis = T((0, y, 0)); o["limas"] = [*bawah, *atas]; return o


class _Tukang:
    """Alat kecil untuk membangun satu rumah dalam koordinat lokal: muka rumah di y = 0, teras ke arah -Y."""

    def __init__(s, g, L, D, cat, pintu, benih):
        s.g, s.L, s.D, s.b, s.rn = g, L, D, L / 2, random.Random(benih); s.K = lambda q, u, m, **k: kotak(q, u, m, induk=g, **k); s.TB = lambda a, b, r, m, **k: tabung(a, b, r, m, g, **k)
        s.M = bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna=cat, campur=.7); s.PT, s.KY = bahan("lis-putih", "#F6EFDF", .6), bahan("kusen", "#6B4229", .55, "#58351F", 6, .1, (1, 1, 8)); s.KB = bahan("kabel", "#17181C", .7); s.pintu_ = pintu

    def pintu(s, x, w=.92, h=2.12, ganda=False):
        P = bahan("pintu" + s.pintu_, s.pintu_, .45); s.K((x, -.02, h / 2 + .11), (w + .14, .06, h + .12), s.KY); EM = bahan("gagang-emas", "#E9B949", .25, Metallic=.8)
        for k in ((-1, 1) if ganda else (0,)):
            u = w / 2 if ganda else w; s.K((x + k * w / 4, -.05, h / 2 + .09), (u - .03, .06, h), P)
            for z in (.62, 1.52): s.K((x + k * w / 4, -.085, z), (u - .24, .02, .70), s.KY)
        bola((x + (.05 if ganda else w * .38), -.12, 1.05), .032, EM, induk=s.g)

    def jendela(s, x, z=1.42, w=1.04, h=1.0, teralis=None, y=0.0):
        J, TR = _nyala("jendela-malam", "#FFC777", 2.6), _nyala("tirai-malam", "#FF9E57", 1.5); s.K((x, y - .02, z), (w + .16, .05, h + .16), s.KY); s.K((x, y - .05, z), (w, .03, h), J)
        for k in (-1, 1):
            for i in range(5): s.TB((x + k * (w / 2 - .03 - i * .045), y - .066, z - h / 2 + .02), (x + k * (w / 2 - .03 - i * .038), y - .066, z + h / 2 - .02), .023, TR, seg=10)
        s.K((x, y - .085, z), (.045, .03, h), s.KY); s.K((x, y - .085, z), (w, .03, .045), s.KY)
        if teralis:
            for i in range(1, 8): s.TB((x - w / 2 + w * i / 8, y - .11, z - h / 2), (x - w / 2 + w * i / 8, y - .11, z + h / 2), .009, teralis, seg=8)
            for q in (-.3, .3): cincin((x, y - .115, z + q * h), .11, .009, teralis, s.g, (0, 1, 0))

    def pelana(s, G, z=3.42, lebih=.9):
        for k in (-1, 1): o = s.K((0, 0, 0), (s.L + lebih, s.D / 2 + 1.15, .10), G); o.matrix_basis = T((0, s.D / 2 + k * (s.D / 4 + .28), z)) @ R(-k * 27, "X")
        s.K((0, s.D / 2, z + .57), (s.L + lebih + .05, .22, .12), bahan("wuwungan", "#8E3E24", .8))

    def lantai(s, d=1.5, warna="#C9B79A"): s.K((0, -d / 2, .06), (s.L, d, .12), bahan_foto("polyhaven:concrete_floor_02", 1.6, warna=warna, campur=.4))

    def pot(s, x, y, i=0):
        w = ("#C96F43", "#E9E2D2", "#3E6F8F", "#F2C14E")[i % 4]; r = .13 + .03 * (i % 3); s.TB((x, y, .10), (x, y, .10 + r * 1.7), r * .72, bahan("pot" + w, w, .7), seg=22, r2=r); D1 = bahan(f"daun-pot{i % 3}", ("#3F8F4A", "#5FA04A", "#2F7A54")[i % 3], .6)
        for k in range(7): a = k * 2.4 + i; h = .20 + .09 * (k % 3); p = V((x, y, .10 + r * 1.6)); q = p + V((.17 * math.cos(a), .17 * math.sin(a), h)); s.TB(p, q, .010, D1, seg=6); bola(q, .075, D1, (1.0, .9, .55 + .2 * (k % 2)), s.g, 12)
        if i % 2: [bola((x + .11 * math.cos(k * 2.1 + i), y + .11 * math.sin(k * 2.1 + i), .10 + r * 1.6 + .26 + .03 * k), .034, bahan(f"kembang-pot{i % 4}", ("#E9477A", "#F2C14E", "#E9477A", "#F28A3C")[i % 4], .6), induk=s.g, seg=12) for k in range(4)]


def _kampung(s, v):
    G = bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna=("#B5532F", "#8E4A2E", "#C76A3C")[v % 3], campur=.35, normal=1.4); s.K((0, s.D / 2, 1.45), (s.L, s.D, 2.9), s.M); s.K((0, -.02, .22), (s.L + .02, .06, .44), bahan("plint", "#8C5A44", .8)); s.pelana(G); s.lantai(); o = s.K((0, 0, 0), (s.L + .6, 1.75, .07), G); o.matrix_basis = T((0, -.72, 2.70)) @ R(13, "X"); [s.TB((k * (s.b - .25), -1.32, .12), (k * (s.b - .25), -1.32, 2.52), .055, s.PT, seg=20) for k in (-1, 1)]; s.pintu(-.55); s.jendela(.95); s.pot(-1.75, -1.15, v); s.pot(1.72, -1.15, v + 1); KR = bahan("kursi-teras", "#3E8FC0", .4, Coat_Weight=.4)
    for x in (.55, 1.35): s.K((x, -.62, .50), (.44, .42, .05), KR); s.K((x, -.42, .78), (.44, .05, .52), KR); [s.TB((x + a * .18, -.62 + b * .17, .12), (x + a * .18, -.62 + b * .17, .49), .018, KR, seg=8) for a in (-1, 1) for b in (-1, 1)]


def _joglo(s, v):
    JT, JG = bahan("papan-jati", "#8A5530", .55, "#6B3E22", 7, .15, (1, 1, 6)), bahan("jati-gelap", "#5A3018", .5, "#45230F", 7, .12, (1, 1, 7)); G = bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna="#9A4A2C", campur=.4, normal=1.4); s.K((0, s.D / 2, 1.40), (s.L, s.D, 2.8), JT); [s.K((-s.b + .15 + i * .30, -.03, 1.40), (.045, .05, 2.75), JG) for i in range(int(s.L / .30))]; s.K((0, -.95, .10), (s.L + .5, 1.9, .20), bahan_foto("polyhaven:concrete_floor_02", 1.6, warna="#B08D74", campur=.5))
    s.pintu(0, 1.25, 2.15, True); s.jendela(-1.42, 1.45, .74, 1.15); s.jendela(1.42, 1.45, .74, 1.15); UM = bahan("umpak", "#C9C3B6", .85); EM = bahan("ukir-emas", "#D9A63C", .4, Metallic=.5)
    for x in (-s.b + .1, -.85, .85, s.b - .1): s.K((x, -1.72, .30), (.26, .26, .22), UM); s.K((x, -1.72, 1.42), (.15, .15, 2.1), JG); s.K((x, -1.72, 2.32), (.34, .17, .10), EM)
    s.K((0, -1.72, 2.50), (s.L + .3, .16, .16), JG); y = s.D / 2 - .85; _limas(s.g, (s.L + 1.2, s.D + 2.7, 2.62), (s.L * .56, s.D * .62, 3.45), y, G); _limas(s.g, (s.L * .57, s.D * .63, 3.50), (s.L * .36, .10, 4.75), y, G, .02); s.K((0, y, 4.78), (s.L * .38, .16, .12), bahan("wuwungan", "#8E3E24", .8)); [bola((k * s.L * .19, y, 4.90), .09, EM, (.8, .8, 1.5), s.g, 16) for k in (-1, 1)]
    s.TB((0, -.95, 2.60), (0, -.95, 2.28), .010, s.KB, seg=8); s.TB((0, -.95, 1.98), (0, -.95, 2.28), .11, _nyala("jendela-malam-joglo", "#FFC777", 2.2), seg=6, r2=.07); s.pot(-2.05, -1.45, v + 2); s.pot(2.05, -1.45, v)


def _tingkat(s, v):
    DK, BT, HT = bahan("dak-beton", "#DAD7D0", .85), bahan("batu-alam", "#77726C", .9, "#4F4B47", 9, .7), bahan("besi-hitam", "#22242A", .4, Metallic=.4); s.K((0, s.D / 2, 1.42), (s.L, s.D, 2.84), s.M); W2, D2 = s.L * .84, s.D * .86; s.K((.12, s.D / 2 + .22, 4.15), (W2, D2, 2.5), bahan_foto("polyhaven:painted_plaster_wall", 2.4, warna="#F4F1EA", campur=.7)); q = s.K((0, -.42, 2.92), (s.L + .16, 1.25, .16), DK); q["papan"] = True; q = s.K((.12, s.D / 2 + .15, 5.48), (W2 + .5, D2 + .75, .16), DK); q["papan"] = True; s.K((-s.b + .42, -.04, 1.42), (.80, .10, 2.80), BT); s.K((1.35, .16, 4.15), (.62, .10, 2.48), BT)
    s.lantai(1.3, "#B9B6AE"); s.pintu(.02); s.jendela(1.38, 1.42, 1.30, 1.30); y2 = s.D / 2 + .22 - D2 / 2; s.jendela(-.62, 4.05, 1.40, 1.70, y=y2)
    for i in range(int(s.L / .13)): s.TB((-s.b + .06 + i * .13, -.98, 3.0), (-s.b + .06 + i * .13, -.98, 3.78), .011, HT, seg=6)
    for z in (3.10, 3.80): s.K((0, -.98, z), (s.L + .06, .04, .045), HT)
    for k in (-1, 1): s.K((k * (s.b + .02), -.52, 3.80), (.04, .94, .045), HT)
    TR = bahan("toren", ("#F28A3C", "#2F7FD1")[v % 2], .45); s.TB((1.0, s.D * .62, 5.56), (1.0, s.D * .62, 6.62), .44, TR, seg=30); s.TB((1.0, s.D * .62, 6.62), (1.0, s.D * .62, 6.80), .40, TR, seg=30, r2=.16); [cincin((1.0, s.D * .62, z), .445, .018, TR, s.g) for z in (5.8, 6.1, 6.4)]
    s.K((1.78, y2 - .16, 3.35), (.70, .28, .50), bahan("ac-luar", "#EDEDE8", .5)); cincin((1.72, y2 - .31, 3.35), .17, .016, HT, s.g, (0, 1, 0)); cincin((1.72, y2 - .31, 3.35), .09, .010, HT, s.g, (0, 1, 0)); s.pot(-1.75, -.95, v); s.pot(-1.35, -1.05, v + 1); s.pot(-1.2, -.62 + .0, v + 2)


def _warung(s, v, nama="WARUNG BU SRI"):
    SG = bahan("seng", "#8FA9B8", .32, Metallic=.45, Coat_Weight=.2); s.K((0, s.D / 2, 1.45), (s.L, s.D, 2.9), s.M)
    for k in (-1, 1):
        o = s.K((0, 0, 0), (s.L + .7, s.D / 2 + 1.0, .06), SG); o.matrix_basis = T((0, s.D / 2 + k * (s.D / 4 + .22), 3.28)) @ R(-k * 20, "X"); o["papan"] = True
    s.lantai(1.3, "#BDB5A6"); s.pintu(-1.72, .78, 2.0); J = _nyala("jendela-malam", "#FFC777", 2.6); s.K((.45, -.01, 1.62), (3.05, .05, 1.72), s.KY); s.K((.45, -.035, 1.62), (2.90, .03, 1.58), J); rn = s.rn; WN = ("#E5382C", "#F2C14E", "#2F7FD1", "#43A85B", "#D9417A", "#FFFFFF", "#8C5BC2", "#F28A3C"); BR = [bahan("dagangan" + w, w, .5) for w in WN]
    for z in (1.18, 1.62, 2.06):
        s.K((.45, -.10, z - .02), (2.86, .16, .03), s.KY)
        for i in range(13): h = rn.uniform(.14, .27); s.K((-.86 + i * .215, -.11, z + h / 2), (.15, .10, h), rn.choice(BR), tumpul=.02)
    for i in range(9):                                                                                       # renteng saset yang digantung
        x = -.80 + i * .31; m = rn.choice(BR); [s.K((x, -.62, 2.30 - .125 * j), (.115, .012, .11), m, tumpul=.004) for j in range(rn.randint(4, 6))]
    s.K((.45, -.52, .55), (2.75, .46, .86), bahan("etalase", "#DDE7EA", .2, Coat_Weight=.6)); s.K((.45, -.52, 1.00), (2.85, .54, .05), s.KY); [(s.TB((x, -.52, 1.02), (x, -.52, 1.26), .085, bahan(f"toples{i % 3}", ("#E9A92B", "#C9743C", "#F3E3B8")[i % 3], .15, Coat_Weight=1), seg=20), s.TB((x, -.52, 1.26), (x, -.52, 1.31), .090, BR[i % 4], seg=20)) for i, x in enumerate((-.65, -.38, -.11, 1.05, 1.32))]
    o = s.K((0, 0, 0), (s.L + .15, 1.45, .045), bahan("terpal-merah", "#D8352C", .6)); o.matrix_basis = T((.05, -.78, 2.58)) @ R(13, "X"); o["papan"] = True; n = 16
    for i in range(n): s.K((.05 - (s.L + .15) / 2 + (i + .5) * (s.L + .15) / n, -1.49, 2.33), ((s.L + .15) / n - .01, .022, .20), bahan("terpal-merah", "#D8352C", .6) if i % 2 else s.PT, tumpul=.008)
    [s.TB((k * (s.b - .1), -1.42, .12), (k * (s.b - .1), -1.42, 2.42), .028, s.PT, seg=12) for k in (-1, 1)]; s.K((.45, -1.50, 2.76), (2.5, .05, .42), bahan("papan-nama", "#FFF3CF", .5)); tulisan(nama, (.45, -1.532, 2.755), .235, bahan("huruf-warung", "#1F6B4F", .5), (90, 0, 0), .004, s.g, HURUF)
    GS, AQ = bahan("gas-melon", "#5FB04A", .4, Coat_Weight=.4), bahan("galon", "#5AA9DA", .1, Coat_Weight=1); [(s.TB((x, -1.12, .12), (x, -1.12, .40), .125, GS, seg=20, tumpul=.35), cincin((x, -1.12, .47), .07, .013, GS, s.g), s.TB((x, -1.12, .40), (x, -1.12, .47), .03, GS, seg=10)) for x in (-1.20, -.92)]; [(s.TB((x, -1.10, .12), (x, -1.10, .48), .13, AQ, seg=20, tumpul=.2), s.TB((x, -1.10, .48), (x, -1.10, .58), .10, AQ, seg=16, r2=.035)) for x in (1.62, 1.92)]; s.K((.45, -1.12, .46), (1.25, .26, .05), s.KY); [s.K((.45 + k * .5, -1.12, .28), (.06, .22, .33), s.KY) for k in (-1, 1)]


def _hijau(s, v):
    w = ("#3F7A5A", "#3E6F9A")[v % 2]; G = bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna=w, campur=.75, normal=1.4); s.K((0, s.D / 2, 1.45), (s.L, s.D, 2.9), s.M); KR = bahan("keramik-dinding", "#A9604A", .25, "#8E4B38", 5, Coat_Weight=.5); s.K((0, -.03, .45), (s.L + .03, .07, .90), KR); [s.K((-s.b + i * .30, -.068, .45), (.012, .01, .9), s.PT, tumpul=0) for i in range(1, int(s.L / .30) + 1)]; s.pelana(G, 3.42); s.lantai(1.5, "#C98F76"); s.pintu(-.62, .95, 2.12); TL = bahan("teralis", "#F7F4EC", .4); s.jendela(1.05, 1.52, 1.25, 1.05, TL)
    xg = -.62; bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in ((xg - 1.02, -1.42, 2.62), (xg + 1.02, -1.42, 2.62), (xg, -1.42, 3.42))]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .10, 0), verts=[q for q in r["geom"] if isinstance(q, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); dari_bm("gewel", bm, s.M, induk=s.g, mulus=False); cincin((xg, -1.44, 2.94), .15, .02, s.PT, s.g, (0, 1, 0))
    for k in (-1, 1): o = s.K((0, 0, 0), (1.42, 1.95, .08), G); o.matrix_basis = T((xg + k * .60, -.62, 3.04)) @ R(k * 38, "Y"); s.K((xg + k * .92, -1.36, 1.37), (.20, .20, 2.5), s.PT); s.K((xg + k * .92, -1.36, .24), (.30, .30, .26), KR)
    s.K((xg, -.68, 2.64), (2.1, 1.50, .06), s.PT); HB = bahan("parabola", "#B9BEC4", .5, Metallic=.3); P = V((1.55, .55, 3.75)); s.TB(P - V((0, 0, .75)), P, .03, HB, seg=10); g2 = kosong("parabola", s.g); g2.matrix_basis = T(P) @ R(-50, "X") @ R(20, "Y"); tabung((0, 0, 0), (0, 0, .17), .06, HB, g2, 30, r2=.52); [tabung((.44 * math.cos(a), .44 * math.sin(a), .15), (0, 0, .58), .008, HB, g2, 6) for a in (0, 2.1, 4.2)]; bola((0, 0, .58), .05, HB, induk=g2, seg=12); s.pot(.55, -1.18, v + 1); s.pot(1.12, -1.22, v); s.pot(1.70, -1.15, v + 3)


def _gedek(s, v):
    G = bahan_foto("polyhaven:clay_roof_tiles_02", 1.9, warna="#7E4430", campur=.45, normal=1.4); AN, BB = _anyaman(), bahan("bambu", "#CDA85A", .5, "#A9823C", 5, .1, (1, 1, 6)); s.K((0, s.D / 2, 1.45), (s.L, s.D, 2.9), AN); BT = bahan_foto("polyhaven:brick_pavement_02", 1.1, warna="#B5654A", campur=.55); s.K((0, -.03, .36), (s.L + .04, .10, .72), BT); [s.TB((x, -.05, .1), (x, -.05, 2.85), .045, BB, seg=14) for x in (-s.b + .04, -1.12, .02, s.b - .04)]; [s.TB((-s.b, -.055, z), (s.b, -.055, z), .036, BB, seg=12) for z in (.76, 2.42)]; s.pelana(G, 3.38); s.K((0, -.75, .05), (s.L + .2, 1.6, .10), bahan("tanah-teras", "#A98A68", .95, "#957652", 3, .2)); s.pintu(-.55); s.jendela(1.10, 1.58, 1.05, .86)
    o = s.K((0, 0, 0), (s.L + .5, 1.65, .06), G); o.matrix_basis = T((0, -.70, 2.68)) @ R(12, "X"); [s.TB((k * (s.b - .15), -1.38, .1), (k * (s.b - .15), -1.38, 2.52), .05, BB, seg=14) for k in (-1, 1)]; [s.K((1.05, -.80 + .075 * i, .50), (1.55, .055, .035), BB) for i in range(-3, 4)]; [s.TB((1.05 + a * .68, -.80 + b * .22, .1), (1.05 + a * .68, -.80 + b * .22, .49), .032, BB, seg=10) for a in (-1, 1) for b in (-1, 1)]
    C = V((-1.55, -1.05, 2.02)); s.TB(C + V((0, 0, .30)), C + V((0, 0, .58)), .006, s.KB, seg=6); s.TB(C - V((0, 0, .20)), C - V((0, 0, .17)), .15, BB, seg=20); [s.TB(C + V((.145 * math.cos(a), .145 * math.sin(a), -.18)), C + V((.145 * math.cos(a), .145 * math.sin(a), .12)), .0055, BB, seg=6) for a in np.linspace(0, 2 * PI, 16, endpoint=False)]; s.TB(C + V((0, 0, .12)), C + V((0, 0, .30)), .155, bahan("tutup-sangkar", "#C8352F", .5), seg=20, r2=.02); bola(C + V((0, 0, -.06)), .05, bahan("burung-kecil", "#F2C14E", .6), (1.3, .8, 1), s.g, 14); bola(C + V((-.055, -.01, .0)), .032, bahan("burung-kecil", "#F2C14E", .6), induk=s.g, seg=12)
    P = V((-1.75, -1.95, .04)); [tali([P + V((.34 * math.cos(q) * math.cos(a), .34 * math.cos(q) * math.sin(a), .62 * math.sin(q))) for q in np.linspace(0, PI / 2, 9)], .009, BB, induk=s.g) for a in np.linspace(0, 2 * PI, 14, endpoint=False)]; [cincin(P + V((0, 0, .62 * math.sin(q))), .34 * math.cos(q), .009, BB, s.g) for q in (.05, .45, .85)]; s.TB((.42, -1.30, 2.30), (.42, -1.30, 1.88), .06, bahan("kentongan", "#7A4B2C", .5), seg=16)


_BANGUN = dict(kampung=_kampung, joglo=_joglo, tingkat=_tingkat, warung=_warung, hijau=_hijau, gedek=_gedek)


def rumah_warga(jenis, p, lebar=4.6, arah=0, cat=0, varian=0, dalam=3.0):
    """Satu rumah. cat: nomor warna dinding (CAT); varian: warna genteng, pot, dan toren. Kembalikan Empty-nya."""
    g = kosong("rumah"); g.matrix_world = T(p) @ R(arah, "Z"); s = _Tukang(g, lebar, dalam, CAT[cat % len(CAT)], PINTU[(cat + varian) % len(PINTU)], cat * 7 + varian); _BANGUN[jenis](s, varian); return g


def salju_ragam(selimut, bahan_salju, tebal=.17):
    """Salju tebal untuk atap yang bukan papan genteng: limas joglo, dak, seng, dan terpal. Panggil sesudah bertutup()."""
    bpy.context.view_layer.update(); L = [o for o in bpy.data.objects if o.get("papan")]; [selimut(o, tebal, .05, 60 + i, .22) for i, o in enumerate(L)]
    for i, o in enumerate([o for o in bpy.data.objects if o.get("limas")]):
        w, d, z, w2, d2, z2 = o["limas"]; bm = bmesh.new(); A, B = ([bm.verts.new((sx * a / 2, sy * b / 2, c)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, b, c in ((w + .12, d + .12, z - .03), (w2 + .06, d2 + .06, z2))); bm.faces.new(B); [bm.faces.new((A[k], A[(k + 1) % 4], B[(k + 1) % 4], B[k])) for k in range(4)]; bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=11, use_grid_fill=True); bm.normal_update()
        G = [(q, q.normal.copy(), tebal * min(1, .12 + (q.co.z - z + .03) / (z2 - z) * 7) * (1 + .45 * noise.noise(q.co * 1.3 + V((i * 5, 0, 0))))) for q in bm.verts]
        for q, n, t in G: q.co += n * t
        x = dari_bm("salju_atap", bm, bahan_salju); x.matrix_world = o.matrix_world.copy()


def gapura(p, nama="GANG MELATI", rt="RT 03 / RW 05", lebar=4.6, arah=0):
    """Gapura merah putih di mulut gang."""
    g = kosong("rumah_gapura"); g.matrix_world = T(p) @ R(arah, "Z"); MR, PT = bahan("gapura-merah", "#D22B2B", .5), bahan("gapura-putih", "#F7F4EC", .6); K = lambda q, u, m, **k: kotak(q, u, m, induk=g, **k)
    for k in (-1, 1):
        x = k * lebar / 2; K((x, 0, .25), (.62, .62, .50), bahan("batu-alam", "#77726C", .9, "#4F4B47", 9, .7)); K((x, 0, 1.75), (.42, .42, 2.6), PT); [K((x, 0, z), (.45, .45, .26), MR) for z in (.80, 1.50, 2.20)]; q = K((x, 0, 3.12), (.60, .60, .12), MR); q["papan"] = True; tabung((x, 0, 3.18), (x, 0, 3.62), .20, PT, g, 4, r2=.02); tabung((x, 0, 3.6), (x, 0, 4.35), .014, bahan("tiang-bendera", "#C9CED4", .4), g, 8); K((x + .23, 0, 4.24), (.44, .012, .13), MR); K((x + .23, 0, 4.11), (.44, .012, .13), PT)
    q = K((0, 0, 3.02), (lebar - .3, .30, .62), MR); q["papan"] = True; K((0, -.16, 3.02), (lebar - .62, .03, .46), PT); tulisan(nama, (0, -.182, 3.09), .27, MR, (90, 0, 0), .004, g, HURUF); tulisan(rt, (0, -.182, 2.88), .125, bahan("huruf-gelap", "#22242A", .6), (90, 0, 0), .004, g, HURUF); return g


def banner(M, lebar=.9, gambar=None, tali_=True, bingkai=False, terang=.10):
    """Banner kanal ZTX ALFA (atau gambar lain) sebagai benda di latar. M: letak tengahnya, menghadap -Y. Sengaja kecil dan tidak menyala."""
    f = os.path.abspath(gambar or os.path.join(AKAR, "kit/assets/banner/ztx-alfa.jpg")); im = bpy.data.images.load(f, check_existing=True); t = lebar * im.size[1] / im.size[0]; g = kosong("banner"); g.matrix_world = M; n = 14; me = bpy.data.meshes.new("banner_kain"); W = [(-lebar / 2 + lebar * i / n, 0 if bingkai else .010 * math.sin(i * 1.7) * lebar, -t / 2 + t * j) for i in range(n + 1) for j in (0, 1)]; me.from_pydata(W, [], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]); uv = me.uv_layers.new(name="uv"); uv.data.foreach_set("uv", [c for i in range(n) for c in (i / n, 0, (i + 1) / n, 0, (i + 1) / n, 1, i / n, 1)]); me.polygons.foreach_set("use_smooth", [True] * n)
    m = bpy.data.materials.get("banner-kanal") or bahan("banner-kanal", "#FFFFFF", .7)
    if not any(q.type == "TEX_IMAGE" for q in m.node_tree.nodes): x = m.node_tree.nodes.new("ShaderNodeTexImage"); x.image = im; b = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED"); m.node_tree.links.new(x.outputs[0], b.inputs["Base Color"]); m.node_tree.links.new(x.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = terang
    me.materials.append(m); o = taut(bpy.data.objects.new("banner_kain", me)); o.parent = g; bk = kotak((0, .016, 0), (lebar + .03, .012, t + .03), bahan("banner-tepi", "#2A2420", .6), induk=g); bk.name = "banner_belakang"
    if bingkai: [setattr(kotak(p, u, bahan("banner-bingkai", "#4A3020", .5), induk=g), "name", "banner_bingkai") for p, u in (((0, -.004, t / 2 + .012), (lebar + .07, .04, .035)), ((0, -.004, -t / 2 - .012), (lebar + .07, .04, .035)), ((lebar / 2 + .014, -.004, 0), (.035, .04, t + .05)), ((-lebar / 2 - .014, -.004, 0), (.035, .04, t + .05)))]
    elif tali_: BB = bahan("bambu", "#CDA85A", .5, "#A9823C", 5, .1, (1, 1, 6)); [(setattr(tabung((k * (lebar / 2 + .05), .02, -t / 2 - .75), (k * (lebar / 2 + .05), .02, t / 2 + .10), .020, BB, g, 12), "name", "banner_tiang"), [setattr(tali([(k * lebar / 2, .01, z), (k * (lebar / 2 + .05), .02, z)], .005, bahan("tali-putih", "#FBFAF5", .7), induk=g), "name", "banner_tali") for z in (t / 2 - .02, -t / 2 + .02)]) for k in (-1, 1)]
    return g


def perabot_kamar(JX, DY, kasur=True, banner_=True):
    """Isi kamar sederhana: sandaran ranjang, guling, nakas, jam, kalender, lemari, rak buku, foto, dan gorden. Semua bahannya berawalan 'prabot' supaya tidak tertutup salju."""
    KY, KG, PT = bahan("prabot-kayu", "#9A6238", .5, "#7C4B28", 5, .1, (1, 1, 6)), bahan("prabot-gelap", "#5A3420", .5, "#45230F", 6, .1, (1, 1, 6)), bahan("prabot-putih", "#F7F4EC", .7); rn = random.Random(6); y = DY - .012; W = [bahan("prabot" + w, w, .6) for w in ("#D8352C", "#2F7FD1", "#F2C14E", "#43A85B", "#8C5BC2", "#F28A3C")]
    def K(p, u, m, n, **k): o = kotak(p, u, m, **k); o.name = n; return o
    if kasur:
        K((-1.52, 1.845, .72), (1.36, .06, .80), KY, "ranjang_sandaran"); [K((-1.52 + i * .22, 1.812, .92), (.05, .02, .34), KG, "ranjang_sandaran") for i in range(-2, 3)]; [K((-1.52 + k * .68, 1.84, .62), (.09, .09, 1.24), KG, "ranjang_tiang") for k in (-1, 1)]; [setattr(bola((-1.52 + k * .68, 1.84, 1.28), .058, KG, seg=16), "name", "ranjang_tiang") for k in (-1, 1)]
        setattr(tabung((-2.02, 1.08, .655), (-2.02, 1.72, .655), .10, PT, seg=26, tumpul=.7), "name", "bantal_guling")
        X = V((-.60, 1.66, 0)); K(X + V((0, 0, .25)), (.34, .36, .50), KY, "prabot_nakas"); K(X + V((0, -.185, .34)), (.27, .02, .16), KG, "prabot_nakas"); setattr(bola(X + V((0, -.205, .34)), .018, W[2], seg=10), "name", "prabot_nakas"); setattr(tabung(X + V((-.04, .02, .50)), X + V((-.04, .02, .68)), .022, W[2], seg=14), "name", "prabot_lampu"); setattr(tabung(X + V((-.04, .02, .66)), X + V((-.04, .02, .84)), .13, bahan("prabot-kap", "#F6E3C2", .8, Emission_Color="#FFD9A0", Emission_Strength=.35), seg=24, r2=.085), "name", "prabot_lampu"); setattr(tabung(X + V((.10, -.08, .50)), X + V((.10, -.08, .59)), .034, W[1], seg=16), "name", "prabot_gelas")
        if banner_: banner(T((-.62, y - .02, 1.44)), .40, bingkai=True, terang=.05)
    # dinding jendela: kalender dan jam di atas ranjang
    C = V((-1.30, y, 1.80)); K(C, (.36, .010, .46), PT, "prabot_kalender"); K(C + V((0, -.006, .165)), (.36, .010, .13), W[0], "prabot_kalender"); q = tulisan("JANUARI", C + V((0, -.013, .163)), .070, PT, (90, 0, 0), .001, None, HURUF); q.name = "prabot_kalender"
    for i in range(31): c, b = (i + 3) % 7, (i + 3) // 7; q = tulisan(str(i + 1), C + V((-.145 + c * .048, -.007, .062 - b * .056)), .036, W[0] if c == 0 else KG, (90, 0, 0), 0, None, HURUF); q.name = "prabot_kalender"
    J = V((-1.92, y - .02, 1.98)); setattr(tabung(J + V((0, .02, 0)), J + V((0, -.012, 0)), .155, W[1], seg=36), "name", "prabot_jam"); setattr(tabung(J + V((0, .0, 0)), J + V((0, -.016, 0)), .132, PT, seg=36), "name", "prabot_jam"); [K(J + V((.112 * math.sin(a), -.018, .112 * math.cos(a))), (.012, .004, .026), KG, "prabot_jam", rot=math.degrees(a), sumbu="Y") for a in np.linspace(0, 2 * PI, 12, endpoint=False)]
    for a, l, w in ((180, .062, .016), (0, .092, .011)): K(J + V((l / 2 * math.sin(math.radians(a)), -.020, l / 2 * math.cos(math.radians(a)))), (w, .004, l), KG, "prabot_jam", rot=a, sumbu="Y")
    # gorden di kiri dan kanan jendela
    KN = bahan("prabot-gorden", "#E9B65A", .85, Sheen_Weight=.3); setattr(tabung((JX - .84, y - .07, 2.03), (JX + .84, y - .07, 2.03), .014, KG, seg=12), "name", "prabot_gorden"); [setattr(bola((JX + k * .86, y - .07, 2.03), .030, KG, seg=14), "name", "prabot_gorden") for k in (-1, 1)]
    for k in (-1, 1):
        n = 26; q = np.linspace(0, 1, n); z = np.linspace(0, 1, 9); P = [((JX + k * (.655 + .155 * a * (1 - .35 * math.exp(-((b - .62) / .16) ** 2)) + .02), y - .07 + .022 * math.sin(a * 26), 2.01 - 1.32 * b)) for a in q for b in z]; me = bpy.data.meshes.new("prabot_gorden"); me.from_pydata(P, [], [(9 * i + j, 9 * i + j + 1, 9 * (i + 1) + j + 1, 9 * (i + 1) + j) for i in range(n - 1) for j in range(8)]); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.materials.append(KN); taut(bpy.data.objects.new("prabot_gorden", me))
    # dinding belakang (terlihat dari luar jendela): rak buku, foto, dan meja
    B = -1.93; K((.30, B + .14, 1.52), (1.30, .24, .035), KY, "prabot_rak"); K((.30, B + .14, 1.98), (1.30, .24, .035), KY, "prabot_rak")
    for z in (1.54, 2.0):
        x = -.30
        while x < .86:
            w = rn.uniform(.035, .07); h = rn.uniform(.20, .31)
            if rn.random() < .86: K((x + w / 2, B + .13, z + h / 2), (w - .004, .16, h), rn.choice(W), "prabot_buku", tumpul=.004)
            x += w
    tp = V((.78, B + .15, 1.54)); setattr(tabung(tp, tp + V((0, 0, .05)), .045, KG, seg=16), "name", "prabot_piala"); setattr(tabung(tp + V((0, 0, .05)), tp + V((0, 0, .20)), .018, W[2], seg=16, r2=.065), "name", "prabot_piala")
    for x, z, u, m in ((-.72, 1.72, (.36, .28), W[3]), (1.30, 1.80, (.30, .38), W[5])): K((x, B, z), (u[0], .03, u[1]), KG, "prabot_foto"); K((x, B + .018, z), (u[0] - .06, .008, u[1] - .06), PT, "prabot_foto"); K((x, B + .024, z - .02), (u[0] - .12, .006, u[1] - .14), m, "prabot_foto")
    # lemari pakaian di sudut kanan belakang
    L = V((2.02, -1.30, 0)); K(L + V((0, 0, .98)), (.56, 1.05, 1.96), KY, "prabot_lemari"); [K(L + V((-.285, k * .26, 1.0)), (.02, .48, 1.78), KG, "prabot_lemari") for k in (-1, 1)]; K(L + V((-.298, .26, 1.18)), (.012, .30, 1.05), bahan("prabot-cermin", "#C9DCE4", .05, Metallic=.9), "prabot_lemari"); [setattr(bola(L + V((-.31, k * .045, .98)), .022, W[2], seg=10), "name", "prabot_lemari") for k in (-1, 1)]; [K(L + V((0, -.2 + .3 * i, 2.06)), (.40, .26, .20), W[(i * 2 + 1) % 6], "prabot_kardus") for i in range(2)]

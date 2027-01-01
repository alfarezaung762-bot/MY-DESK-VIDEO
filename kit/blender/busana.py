"""Warga berbusana khas Indonesia. Permintaan pemilik 31 Desember 2026: suasananya harus terasa di Indonesia, misalnya ada yang berkebaya.

    from busana import khas
    khas("kebaya")    ibu bersanggul, kebaya merah muda, selendang, kain jarik
    khas("kebaya2")   ibu berkerudung, kebaya hijau, kain jarik
    khas("peci")      bapak berpeci hitam, baju koko, sarung kotak
    khas("lurik")     pakde berblangkon, baju lurik, kain jarik
    khas("sekolah")   anak SD: topi merah, kemeja putih, dasi merah
Akhiran sesudah "-" membuat salinan bernama lain, sama seperti warga().
"""
import math
import os
import types

import bpy
import numpy as np
from mathutils import Matrix

import pemeran
from dasar import PI, R, T, V, bahan, bola, hx, tabung
from pemeran import KULIT_SAWO, KULIT_TERANG, RAMBUT_HERO, _ganti, _sandal_jepit, _tokoh
from tokoh_bulat import Jala, _bulat, _pipa, bahan_pola
BATIK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "batik")
def bahan_batik(motif, ubin=.34, lengan=None, kulit=KULIT_TERANG, nama=None):
    """Kain batik dari ubin gambar; motifnya mengikuti atribut 'pola' (meter), jadi ikut meliuk bersama badan. lengan: mulai bagian ini (0-1) menjadi kulit."""
    nama = nama or f"batik-{motif}" + ("-lengan" if lengan else ""); m = bpy.data.materials.get(nama)
    if m: return m
    m = bahan(nama, "#FFFFFF", .78, Sheen_Weight=.25); nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); N, L = nt.nodes.new, nt.links.new; a, k, g = N("ShaderNodeAttribute"), N("ShaderNodeVectorMath"), N("ShaderNodeTexImage"); a.attribute_name = "pola"; k.operation = "SCALE"; k.inputs["Scale"].default_value = 1 / ubin; g.image = bpy.data.images.load(os.path.abspath(os.path.join(BATIK, f"{motif}.png")), check_existing=True); L(a.outputs["Vector"], k.inputs[0]); L(k.outputs[0], g.inputs[0]); w = g.outputs[0]
    if lengan:
        s, x = N("ShaderNodeSeparateXYZ"), N("ShaderNodeMix"); q = N("ShaderNodeMath"); q.operation, q.inputs[1].default_value, x.data_type = "GREATER_THAN", lengan * .5, "RGBA"; x.inputs[7].default_value = (*hx(kulit), 1); L(a.outputs["Vector"], s.inputs[0]); L(s.outputs[1], q.inputs[0]); L(q.outputs[0], x.inputs[0]); L(w, x.inputs[6]); w = x.outputs[2]
    L(w, b.inputs["Base Color"]); return m


def hero_batik(nama="hero", rambut="belah", motif="parang"):
    """Tokoh utama berkemeja batik lengan pendek, celana gelap, dan sandal jepit (pilihan pemilik sejak 31 Desember 2026)."""
    B = bahan_batik(motif); bahan_batik(motif, nama="kerah-" + B.name); o = _tokoh(nama, "stikman", gaya_rambut=rambut, rambut=RAMBUT_HERO, baju=B, celana=bahan("celana-gelap", "#2C3142", .85, Sheen_Weight=.2)); _ganti(o, "lengan", bahan_batik(motif, lengan=.46)); _sandal_jepit(o, "#2F7FD1"); o.lentur = .94; o.atur(); return o


KHAS = ("kebaya", "kebaya2", "peci", "lurik", "sekolah")
EMAS = lambda: bahan("emas-busana", "#F2B632", .30, Metallic=.6, Coat_Weight=.5, Emission_Color="#FFB52E", Emission_Strength=.12)


def _kain(o, m, panjang=.085, mekar=1.0):
    """Kain panjang (jarik atau sarung) yang membungkus kaki dan mengikuti langkahnya."""
    n, r = 56, 16; a = np.linspace(0, 2 * PI, n, endpoint=False); ca, sa = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .9, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .9
    pol = np.stack([np.repeat((a * .20)[None], r, 0), np.repeat((np.linspace(0, .50, r))[:, None], n, 1)], -1); j = Jala(f"tk_{o.nama}_kain", np.zeros((r, n, 3)) + np.linspace(0, .5, r)[:, None, None], m, None, o.tebal, pol, tutup=(False, False)); lama = o.atur
    lipat = np.exp(-((a - 1.5 * PI - .30) / .10) ** 2)                                                       # lipatan wiru di depan
    for x in (o.pinggul.o, o.pinggul.g): x.hide_render = True                                                # seluruhnya tertutup kain
    def atur(self, *p, **k):
        lama(*p, **k); A = np.array(o.A); Ai = np.linalg.inv(A); W = Ai @ np.array(o.W); K = []
        for x in (1, -1):
            v = np.empty(len(o.tungkai[x].o.data.vertices) * 3, np.float32); o.tungkai[x].o.data.vertices.foreach_get("co", v); v = v.reshape(o.N, 20, 3).mean(1); K.append(v @ Ai[:3, :3].T + Ai[:3, 3])
        K = np.stack(K); zb = max(.02, K[:, -1, 2].min() - .062 + panjang); C = np.zeros((r, n, 3)); hx_, hy_ = float(o._w(np.array([.24]))[0]) + .012, (float(o._w(np.array([.24]))[0])) * .76 + .012
        atas = np.stack([hx_ * ca, hy_ * sa, np.full(n, .47 + .42 * .25), np.ones(n)], -1) @ W.T
        n_ = np.stack([np.cos(a), np.sin(a)], -1); z0 = atas[:, 2].mean(); H = np.zeros((r, n, 2)); titik = K.reshape(-1, 3)
        for i in range(r):                                                                                  # selubung cembung kedua kaki di tiap ketinggian, jadi lutut dan betis tidak pernah keluar
            u = i / (r - 1); z = z0 * (1 - u) + zb * u; q = titik[np.abs(titik[:, 2] - z) < .045]; q = q if len(q) else titik[np.argsort(np.abs(titik[:, 2] - z))[:2]]; w = np.exp(60 * (q[:, :2] @ n_.T)); w /= w.sum(0); H[i] = w.T @ q[:, :2] + n_ * (.094 * mekar + .012 * u)
            t = atas[:, :2].mean(0) * (1 - u) + (q[:, :2].min(0) + q[:, :2].max(0)) / 2 * u; E = t + np.stack([hx_ * (1 - .28 * u) * ca, hy_ * (1 - .22 * u) * sa], -1); d = ((E - H[i]) * n_).sum(1, keepdims=True); k = 1 / (1 + np.exp(-np.clip(d, -.2, .2) * 120)); H[i] = H[i] * (1 - k) + E * k
        for _ in range(2): h = H.copy(); H[1:-1] = (H[:-2] + 2 * H[1:-1] + H[2:]) / 4; H += n_ * np.maximum(0, ((h - H) * n_).sum(-1, keepdims=True))
        for i in range(r):
            u = i / (r - 1); g = (.020 * lipat * min(1, u * 3) + .004 * np.sin(a * 7 + 1) * u)[:, None]; w = min(1, u * 4); q = np.roll(H[i] + n_ * g, -(3 * n // 4), 0); q = np.vstack([q, q[:1]]); pj = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); f = np.linspace(0, pj[-1], n, endpoint=False); q = np.roll(np.stack([np.interp(f, pj, q[:, 0]), np.interp(f, pj, q[:, 1])], -1), 3 * n // 4, 0); b = np.concatenate([q, np.full((n, 1), z0 * (1 - u) + zb * u)], 1);  # titiknya dibagi rata menurut keliling supaya motif tidak melar
            C[i] = atas[:, :3] * (1 - w) + b * w
        j.atur(C @ A[:3, :3].T + A[:3, 3])
    o.atur = types.MethodType(atur, o); return j


def _tempel_kepala(o, nama, P, m, pola=None, tutup=(False, True), tebal=None): return Jala(f"tk_{o.nama}_{nama}", P, m, o.kepala, tebal or o.tebal, pola, tutup=tutup)


def _sanggul(o, bunga="#FFFFFF"):
    H = o.rambut[0].o.data.materials[0]; j = _tempel_kepala(o, "sanggul", _bulat((.150, .100, .118), 40, 26), H, tutup=(True, True))
    for x in (j.o, j.g): x.matrix_basis = T((0, .300, .045)) @ R(-12, "X")
    for z, q in ((.075, .10), (.0, .145), (-.07, .11)): _tempel_kepala(o, "sanggul_lilit", _pipa(np.array([(q * math.sin(t), .300 + .108 * math.cos(t) * q / .145, .045 + z) for t in np.linspace(-1.5, 1.5, 24)]), np.full(24, .016), 12), H, tebal=.007)
    for s in (-1, 1): bola((s * .286, .0, -.105), .019, EMAS(), induk=o.kepala, seg=16).name = f"tk_{o.nama}_anting"
    tabung((.10, .33, .135), (.265, .25, .215), .010, EMAS(), o.kepala, 12).name = f"tk_{o.nama}_tusuk"; bola((.272, .247, .219), .026, EMAS(), induk=o.kepala, seg=18).name = f"tk_{o.nama}_tusuk"
    MB = bahan("melati" + bunga, bunga, .7)
    for i in range(6): a = i * PI / 3; bola(V((-.232, .175, .185)) + V((-.012, .030 * math.cos(a), .034 * math.sin(a))), .023, MB, (.7, 1, 1), o.kepala, 14).name = f"tk_{o.nama}_bunga"
    bola((-.254, .175, .185), .016, EMAS(), induk=o.kepala, seg=12).name = f"tk_{o.nama}_bunga"


def _kebaya(o, kemben, tepi=None):
    n = o.nama; E = tepi or EMAS(); o._tempel_dada(f"tk_{n}_kemben", [(-.058, .985), (.058, .985), (.036, .80), (.004, .62), (-.004, .62), (-.036, .80)], bahan("kemben" + kemben, kemben, .75), .0100)
    for s in (-1, 1): o._tempel_dada(f"tk_{n}_renda", [(s * .056, .995), (s * .090, .995), (s * .060, .79), (s * .018, .58), (s * .014, .24), (s * -.004, .24), (s * -.002, .60), (s * .034, .80)], E, .0145)
    for q in (.55, .43, .31): o._tempel_dada(f"tk_{n}_bros", [(.016 * math.cos(b), q + .036 * math.sin(b)) for b in np.linspace(0, 2 * PI, 14, endpoint=False)], E, .022)


def _peci(o):
    m = bahan("beludru-hitam", "#15151A", .92, Sheen_Weight=.6); u = np.linspace(0, 2 * PI, 72, endpoint=False); L = [(1.00, .115), (1.012, .125), (1.0, .19), (.965, .275), (.935, .325), (.88, .336), (.45, .334), (.02, .333)]
    P = np.array([[(.294 * k * math.sin(t), -.286 * k * math.cos(t) + .008, z + .030 * math.cos(t) * (1 if k > .5 else .4)) for t in u] for k, z in L]); _tempel_kepala(o, "rambut_peci", P, m)


def _blangkon(o):
    B = bahan_batik("parang", .30, nama="batik-blangkon"); u = np.linspace(0, 2 * PI, 96, endpoint=False); t = np.linspace(0, 1, 18); d = np.abs((u + PI) % (2 * PI) - PI); bawah = np.interp(d, [0, .5, 1.2, PI], [.52, .44, .20, .02])
    V_ = bawah[None] + (PI / 2 * .985 - bawah[None]) * t[:, None]; tb = .052 * np.clip(t * 10, .25, 1)[:, None] ** .5 * (1 + .05 * np.sin(6 * PI * t[:, None])); U = np.repeat(u[None], 18, 0); _tempel_kepala(o, "rambut_blangkon", o._kulit(U, V_, tb), B, np.stack([U * .28, V_ * .28], -1))
    j = _tempel_kepala(o, "blangkon_mondol", _bulat((.075, .060, .065), 28, 18), B, tutup=(True, True)); [setattr(x, "matrix_basis", T((0, .300, .030))) for x in (j.o, j.g)]
    K = bahan("lis-blangkon", "#2A1A12", .8); _tempel_kepala(o, "rambut_lis", _pipa(np.array([o._kulit(np.array(a), np.interp(abs(a), [0, .5, 1.2, PI], [.52, .44, .20, .02]) + .02, .054) for a in np.linspace(-3.05, 3.05, 90)]), np.full(90, .013), 10), K, tebal=.006)
    for s in (-1, 1): _tempel_kepala(o, "rambut_lis", _pipa(np.array([o._kulit(np.array(s * (.02 + .62 * q)), np.array(1.02 - .55 * q ** .8), .060) for q in np.linspace(0, 1, 20)]), np.full(20, .010), 10), K, tebal=.006)


def khas(nama, **k):
    """Tokoh berbusana khas. Kata kunci lain menimpa cirinya, sama seperti warga()."""
    d = nama.split("-")[0]; bk = lambda n, w, w2: bahan_pola("brokat-" + n, w, w2, .040, .34, "titik"); PT = bahan("kain-putih", "#F7F6F1", .8, Sheen_Weight=.2)
    ciri = dict(
        kebaya=lambda: dict(gaya_rambut="pendek", rambut="#1C1416", baju=bk("mawar", "#D0236F", "#F7A8C8"), celana=bahan("jarik-dalam", "#4A2A1A", .8), kerah=False, kulit=KULIT_SAWO, alas="#F2B632"),
        kebaya2=lambda: dict(gaya_rambut="jilbab", kain="#F1E3C0", baju=bk("zamrud", "#15795A", "#86D3B4"), celana=bahan("jarik-dalam", "#4A2A1A", .8), kerah=False, alas="#F2B632"),
        peci=lambda: dict(gaya_rambut="pendek", rambut="#1C1416", baju=PT, celana=bahan("sarung-dalam", "#234B3C", .8), kerah=False, kulit=KULIT_SAWO, alas="#3A2A22"),
        lurik=lambda: dict(gaya_rambut="pendek", rambut="#DAD6CF", baju=bahan_pola("lurik", "#3A2A4E", "#D9A24A", .034, .30), celana=bahan("jarik-dalam", "#4A2A1A", .8), kerah=False, kulit="#D9A67C", alas="#3A2A22"),
        sekolah=lambda: dict(gaya_rambut="topi", kain="#D22B2B", skala=.78, baju=PT, celana=bahan("celana-sd", "#C4262A", .8), kerah=False, kulit=KULIT_SAWO, alas="#1D1D22"),
    )
    o = _tokoh(nama, "stikman", **{**ciri[d](), **k}); o.lentur = .94; n = o.nama
    if d == "kebaya": _sanggul(o); _kebaya(o, "#F6D77A"); o._tempel_dada(f"tk_{n}_selendang", [(.088, .995), (.150, .985), (.166, .60), (.150, .235), (.082, .235), (.096, .60)], bahan_batik("kawung", .22), .0215); _kain(o, bahan_batik("parang", .30, nama="jarik-parang"))
    if d == "kebaya2": _kebaya(o, "#F1E3C0"); _kain(o, bahan_batik("kawung", .26, nama="jarik-kawung"))
    if d == "peci":
        _peci(o); o._tempel_dada(f"tk_{n}_bordir", [(-.030, .985), (.030, .985), (.030, .36), (0, .31), (-.030, .36)], bahan("bordir", "#2E7D5B", .7), .011); [o._tempel_dada(f"tk_{n}_kancing", [(.010 * math.cos(b), q + .024 * math.sin(b)) for b in np.linspace(0, 2 * PI, 12, endpoint=False)], EMAS(), .017) for q in (.88, .74, .60, .46)]; o._tempel_dada(f"tk_{n}_kerah", [(-.075, 1.0), (.075, 1.0), (.070, .955), (-.070, .955)], bahan("bordir", "#2E7D5B", .7), .014)
        _kain(o, bahan_pola("sarung-hijau", "#1F6B4F", "#F0E2B6", .085, .22, "kotak", "#C8352F"), mekar=1.10)
    if d == "lurik": _blangkon(o); o._tempel_dada(f"tk_{n}_lis", [(-.006, .99), (.006, .99), (.006, .22), (-.006, .22)], bahan("lis-lurik", "#1E1428", .8), .010); [o._tempel_dada(f"tk_{n}_kancing", [(.012 * math.cos(b), q + .028 * math.sin(b)) for b in np.linspace(0, 2 * PI, 12, endpoint=False)], EMAS(), .016) for q in (.86, .68, .50, .32)]; _kain(o, bahan_batik("kawung", .26, nama="jarik-kawung"))
    if d == "sekolah":
        M = bahan("dasi-sd", "#C4262A", .7); o._tempel_dada(f"tk_{n}_dasi", [(-.018, .93), (.018, .93), (.032, .50), (0, .42), (-.032, .50)], M, .019); [o._tempel_dada(f"tk_{n}_kerah", [(s * .010, .995), (s * .105, 1.0), (s * .115, .90), (s * .045, .82)], bahan("kerah-sd", "#FFFFFF", .8), .016) for s in (-1, 1)]; o._tempel_dada(f"tk_{n}_saku", [(.055, .72), (.13, .72), (.13, .56), (.0925, .53), (.055, .56)], bahan("saku-sd", "#ECEAE2", .8), .009); _ganti(o, "lengan", pemeran._manset("lengan-sd", "#F7F6F1", KULIT_SAWO, .46))
    else: _sandal_jepit(o, {"kebaya": "#E9A92B", "kebaya2": "#D9417A"}.get(d, "#2F7FD1"), k.get("kulit", KULIT_SAWO if d != "kebaya2" else KULIT_TERANG))
    o.atur(); return o

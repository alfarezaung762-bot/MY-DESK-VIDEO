# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow", "numpy"]
# ///
"""Toolkit generator sprite 2x HD berisi (Hero 3 sudut + Profesor Gila) & papan/HUD 2x HD.

Standar v5 (selaras dengan `kit/blender/gerak_badan.py` -> `TokohBerisi`):
- Outline cokelat espresso hangat (#2A1F1A) + inner-edge AO shading lembut ala @GarisPustaka.
- Rambut Catmull-Rom bergores helaian individual + sheen lembut (alpha=42).
- Anggota tubuh berisi (~25-30% lebih tebal: kaki 88 px, lengan 74 px).
- Sepatu samping `hero_hd_kaki_samping_kanan.png` menghadap KANAN (+X), sol rata tepat y=796!
- Jas lab putih-sejuk lembut (#E5ECF2 base -> zero blowout di bawah matahari Opsi 2 High-Key).

Pemakaian CLI:
    uv run kit/blender/buat_sprite_hd.py --out explore/cache/sprites_hd_demo
Atau impor fungsinya langsung di skrip proyek baru (`buat_paket_hero_hd`, `buat_paket_profesor_hd`,
`make_spanduk_sunburst_hd`, `make_layar_hud_hd`, dll.).
"""
import argparse
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUTLINE = (42, 31, 26, 255)   # #2A1F1A espresso hangat
SS = 2                        # supersampling 2x ekstra halus

ROOT_KIT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEFAULT_OUT = os.path.join(ROOT_KIT, "explore", "cache", "sprites_hd_demo")


def cari_font(size, bold=True):
    cands = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/calibrib.ttf"]
        if bold else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for p in cands:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _new(w, h):
    return Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))


def _save(img, out_dir, w, h, name, registry=None):
    os.makedirs(out_dir, exist_ok=True)
    res = img.resize((w, h), Image.Resampling.LANCZOS)
    p = os.path.join(out_dir, name)
    res.save(p, "PNG")
    if registry is not None:
        registry[name] = res
    print(f"SPRITE_OK {name} ({w}x{h})")
    return res


def catmull(pts, n=8):
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[(i - 1) % m], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    return out


def fabric_noise(w, h, amp=8.0, seed=42):
    rng = np.random.default_rng(seed)
    n = rng.normal(0.0, 1.0, (h, w))
    yy = np.arange(h)[:, None]
    xx = np.arange(w)[None, :]
    weave = np.sin(yy * 0.92) * 0.55 + np.sin(xx * 0.92) * 0.55
    return (n * 0.45 + weave * 0.55) * amp


def clip_composite(base_img, overlay_img, mask_l):
    """Kompositkan overlay RGBA terpotong bersih di dalam mask_l (anti alpha overwrite)."""
    oa = np.array(overlay_img, dtype=np.float32)
    oa[..., 3] *= (np.array(mask_l, dtype=np.float32) / 255.0)
    return Image.alpha_composite(base_img, Image.fromarray(oa.astype(np.uint8), "RGBA"))


def shaded_skin(w, h, cx, cy, rx, ry, blush_pts=()):
    s = SS
    arr = np.zeros((h * s, w * s, 4), dtype=np.float32)
    yy, xx = np.mgrid[0:h * s, 0:w * s]
    dist = np.clip(np.sqrt(((xx - cx * s) / (rx * s)) ** 2 + ((yy - cy * s) / (ry * s)) ** 2), 0.0, 1.35)
    t = np.clip(dist / 1.12, 0.0, 1.0)
    arr[..., 0] = 253 * (1 - t) + 196 * t
    arr[..., 1] = 225 * (1 - t) + 136 * t
    arr[..., 2] = 192 * (1 - t) + 92 * t
    for bx, by, brx, bry in blush_pts:
        bl = np.exp(-(((xx - bx * s) / (brx * s)) ** 2 + ((yy - by * s) / (bry * s)) ** 2))
        arr[..., 0] = np.clip(arr[..., 0] + bl * 12, 0, 255)
        arr[..., 1] = np.clip(arr[..., 1] - bl * 24, 0, 255)
        arr[..., 2] = np.clip(arr[..., 2] - bl * 18, 0, 255)
    edge_ao = np.clip((dist - 0.78) / 0.35, 0.0, 1.0) * 0.14
    arr[..., :3] *= (1.0 - edge_ao[..., None])
    arr[..., 3] = 255.0
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


def draw_hair_strands(
    hair_layer,
    hair_mask,
    poly,
    n_strands=34,
    base_col=(104, 76, 56, 175),
    alt_col=(74, 52, 38, 150),
    arc_box=(220, 74, 520, 224),
    arc_col=(168, 134, 102, 42),
):
    s = SS
    strands = Image.new("RGBA", hair_layer.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(strands)
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    x0, x1, y0 = min(xs), max(xs), min(ys)
    for i in range(n_strands):
        ox = x0 + (x1 - x0) * (i / max(1, n_strands - 1))
        oy = y0 + ((i % 4) * 14 * s)
        col = base_col if i % 3 == 0 else alt_col
        pts = catmull([(ox - 16 * s, oy + 128 * s), (ox + 10 * s, oy + 54 * s), (ox + 42 * s, oy + 14 * s), (ox + 72 * s, oy + 30 * s)], n=4)[:12]
        sd.line(pts, fill=col, width=(4 if i % 2 == 0 else 3) * s)
    ax0, ay0, ax1, ay1 = arc_box
    for dx in range(3):
        sd.arc([ax0 * s, (ay0 + dx * 6) * s, ax1 * s, (ay1 + 22 + dx * 6) * s], 215, 325, fill=arc_col, width=4 * s)
    out = clip_composite(hair_layer, strands, hair_mask)
    ImageDraw.Draw(out).line(poly + [poly[0]], fill=OUTLINE, width=20 * s, joint="curve")
    return out


def make_leg_hd(out_dir, name, shoe_mode="right", col_shoe=(224, 58, 44, 255), col_pants=(46, 54, 66, 255), col_hi=(108, 122, 142, 195), registry=None):
    """Kaki celana silinder berisi (88 px) + sepatu rata menapak tepat di y=796."""
    w, h, s = 300, 832, SS
    img = _new(w, h)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([106 * s, 26 * s, 194 * s, 742 * s], radius=44 * s, fill=col_pants, outline=OUTLINE, width=18 * s)
    d.line([(164 * s, 70 * s), (164 * s, 712 * s)], fill=col_hi, width=10 * s)
    d.line([(128 * s, 70 * s), (128 * s, 712 * s)], fill=(22, 26, 34, 145), width=7 * s)
    d.rounded_rectangle([100 * s, 686 * s, 200 * s, 720 * s], radius=12 * s, fill=tuple(max(0, c - 8) for c in col_pants[:3]) + (255,), outline=OUTLINE, width=10 * s)

    if shoe_mode == "right":
        pts = [(102 * s, 760 * s), (104 * s, 708 * s), (148 * s, 696 * s), (200 * s, 708 * s), (252 * s, 738 * s), (260 * s, 766 * s), (102 * s, 766 * s)]
        d.polygon(pts, fill=col_shoe)
        d.polygon([(142 * s, 704 * s), (194 * s, 714 * s), (226 * s, 734 * s), (144 * s, 730 * s)], fill=tuple(min(255, c + 28) for c in col_shoe[:3]) + (200,))
        d.pieslice([208 * s, 728 * s, 262 * s, 782 * s], 250, 360, fill=(248, 248, 245, 255))
        for lx, ly in ((168, 706), (186, 712), (202, 720)):
            d.line([(lx * s, ly * s), ((lx - 6) * s, (ly + 14) * s)], fill=(248, 248, 245, 255), width=5 * s)
        d.line(pts, fill=OUTLINE, width=14 * s, joint="curve")
        d.rounded_rectangle([94 * s, 756 * s, 266 * s, 798 * s], radius=18 * s, fill=(246, 246, 243, 255), outline=OUTLINE, width=12 * s)
        d.line([(110 * s, 774 * s), (252 * s, 774 * s)], fill=(204, 208, 214, 255), width=4 * s)
    elif shoe_mode == "front_r":
        d.pieslice([66 * s, 698 * s, 206 * s, 818 * s], 180, 360, fill=col_shoe, outline=OUTLINE, width=13 * s)
        d.pieslice([68 * s, 718 * s, 148 * s, 804 * s], 180, 290, fill=(248, 248, 245, 255), outline=OUTLINE, width=7 * s)
        d.rounded_rectangle([62 * s, 756 * s, 210 * s, 798 * s], radius=18 * s, fill=(246, 246, 243, 255), outline=OUTLINE, width=12 * s)
    elif shoe_mode == "front_l":
        d.pieslice([94 * s, 698 * s, 234 * s, 818 * s], 180, 360, fill=col_shoe, outline=OUTLINE, width=13 * s)
        d.pieslice([152 * s, 718 * s, 232 * s, 804 * s], 250, 360, fill=(248, 248, 245, 255), outline=OUTLINE, width=7 * s)
        d.rounded_rectangle([90 * s, 756 * s, 238 * s, 798 * s], radius=18 * s, fill=(246, 246, 243, 255), outline=OUTLINE, width=12 * s)
    else:
        d.rounded_rectangle([94 * s, 704 * s, 206 * s, 774 * s], radius=32 * s, fill=col_shoe, outline=OUTLINE, width=14 * s)
        d.rounded_rectangle([88 * s, 756 * s, 212 * s, 798 * s], radius=18 * s, fill=(246, 246, 243, 255), outline=OUTLINE, width=12 * s)
    return _save(img, out_dir, w, h, name, registry)


def make_arm_upper_hd(out_dir, name, sleeve_col=(32, 146, 162, 255), cuff_col=(22, 108, 124, 255), plaid=True, inner_col=(42, 34, 30, 255), registry=None):
    w, h, s = 192, 312, SS
    img = _new(w, h)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([59 * s, 42 * s, 133 * s, 276 * s], radius=37 * s, fill=inner_col, outline=OUTLINE, width=14 * s)
    hi_c = (112, 102, 94, 170) if inner_col[0] < 100 else (255, 255, 255, 190)
    d.line([(110 * s, 118 * s), (110 * s, 256 * s)], fill=hi_c, width=8 * s)
    d.rounded_rectangle([33 * s, 24 * s, 159 * s, 166 * s], radius=48 * s, fill=sleeve_col, outline=OUTLINE, width=18 * s)
    if plaid:
        d.line([(96 * s, 42 * s), (96 * s, 146 * s)], fill=(238, 244, 246, 200), width=6 * s)
        d.line([(50 * s, 96 * s), (142 * s, 96 * s)], fill=(242, 216, 128, 210), width=5 * s)
    d.rounded_rectangle([33 * s, 126 * s, 159 * s, 166 * s], radius=16 * s, fill=cuff_col, outline=OUTLINE, width=14 * s)
    return _save(img, out_dir, w, h, name, registry)


def make_arm_lower_hd(out_dir, name, inner_col=(42, 34, 30, 255), skin_col=(242, 196, 152, 255), registry=None):
    w, h, s = 192, 336, SS
    img = _new(w, h)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([59 * s, 26 * s, 133 * s, 252 * s], radius=37 * s, fill=inner_col, outline=OUTLINE, width=14 * s)
    hi_c = (112, 102, 94, 170) if inner_col[0] < 100 else (255, 255, 255, 190)
    d.line([(110 * s, 56 * s), (110 * s, 216 * s)], fill=hi_c, width=8 * s)
    d.ellipse([40 * s, 212 * s, 152 * s, 324 * s], fill=skin_col, outline=OUTLINE, width=16 * s)
    hi_l = _new(w, h)
    ImageDraw.Draw(hi_l).ellipse([66 * s, 232 * s, 124 * s, 282 * s], fill=(255, 232, 206, 125))
    img = Image.alpha_composite(img, hi_l)
    return _save(img, out_dir, w, h, name, registry)


def _flannel_base(tw, th, seed=7):
    s = SS
    base = np.zeros((th, tw, 4), dtype=np.float32)
    base[..., 0], base[..., 1], base[..., 2], base[..., 3] = 28.0, 132.0, 148.0, 255.0
    yy, xx = np.mgrid[0:th, 0:tw]
    checker = (((xx // (56 * s)) + (yy // (56 * s))) % 2 == 0).astype(np.float32)
    base[..., 0] += checker * 16.0
    base[..., 1] += checker * 28.0
    base[..., 2] += checker * 24.0
    w_line = ((xx % (56 * s) < 5 * s) | (yy % (56 * s) < 5 * s)).astype(np.float32)
    g_line = (((xx + 28 * s) % (56 * s) < 3 * s) | ((yy + 28 * s) % (56 * s) < 3 * s)).astype(np.float32)
    base[..., 0] = base[..., 0] * (1 - w_line * 0.72) + 238 * (w_line * 0.72)
    base[..., 1] = base[..., 1] * (1 - w_line * 0.72) + 244 * (w_line * 0.72)
    base[..., 2] = base[..., 2] * (1 - w_line * 0.72) + 246 * (w_line * 0.72)
    base[..., 0] = base[..., 0] * (1 - g_line * 0.65) + 242 * (g_line * 0.65)
    base[..., 1] = base[..., 1] * (1 - g_line * 0.65) + 216 * (g_line * 0.65)
    base[..., 2] = base[..., 2] * (1 - g_line * 0.65) + 128 * (g_line * 0.65)
    fn = fabric_noise(tw, th, amp=8.0, seed=seed)
    base[..., :3] = np.clip(base[..., :3] + fn[..., None], 0, 255)
    return base, fn, yy, xx


def _draw_strap(img, t_mask, p_tl, p_tr, p_br, p_bl):
    s = SS
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(layer)
    poly = [(p_tl[0] * s, p_tl[1] * s), (p_tr[0] * s, p_tr[1] * s), (p_br[0] * s, p_br[1] * s), (p_bl[0] * s, p_bl[1] * s)]
    sd.polygon(poly, fill=(84, 54, 38, 255))
    sd.line(poly + [poly[0]], fill=OUTLINE, width=7 * s)
    for i in range(14):
        u0 = 0.06 + i * 0.064
        u1 = u0 + 0.032
        for side in (0.18, 0.82):
            ax = (p_tl[0] + (p_tr[0] - p_tl[0]) * side) + (p_bl[0] - p_tl[0]) * u0
            ay = (p_tl[1] + (p_tr[1] - p_tl[1]) * side) + (p_bl[1] - p_tl[1]) * u0
            bx = (p_tl[0] + (p_tr[0] - p_tl[0]) * side) + (p_bl[0] - p_tl[0]) * u1
            by = (p_tl[1] + (p_tr[1] - p_tl[1]) * side) + (p_bl[1] - p_tl[1]) * u1
            sd.line([(ax * s, ay * s), (bx * s, by * s)], fill=(246, 239, 226, 240), width=4 * s)
    return clip_composite(img, layer, t_mask)


def buat_paket_hero_hd(out_dir, registry=None):
    """Bangun seluruh paket 2x HD Hero (depan, samping +X, belakang + semua ekspresi + kaki/lengan berisi)."""
    s = SS

    # --- Kepala depan (6 ekspresi) ---
    for mode in ("senyum", "kaget", "panik", "mikir", "senang", "kedip"):
        w, h = 720, 640
        img = _new(w, h)
        d = ImageDraw.Draw(img)
        for ex0, ex1 in ((108, 206), (514, 612)):
            d.ellipse([ex0 * s, 286 * s, ex1 * s, 412 * s], fill=(234, 184, 140, 255), outline=OUTLINE, width=22 * s)
        d.arc([132 * s, 316 * s, 180 * s, 382 * s], 100, 270, fill=(176, 118, 82, 255), width=8 * s)
        d.arc([540 * s, 316 * s, 588 * s, 382 * s], 270, 80, fill=(176, 118, 82, 255), width=8 * s)
        fbox = [156 * s, 108 * s, 564 * s, 560 * s]
        fmask = Image.new("L", img.size, 0)
        ImageDraw.Draw(fmask).rounded_rectangle(fbox, radius=184 * s, fill=255)
        img.paste(shaded_skin(w, h, 330, 290, 240, 270, blush_pts=((242, 410, 56, 34), (478, 410, 56, 34))), (0, 0), fmask)
        d.rounded_rectangle(fbox, radius=184 * s, outline=OUTLINE, width=24 * s)
        hpoly = catmull([
            (158 * s, 326 * s), (144 * s, 208 * s), (178 * s, 106 * s), (274 * s, 60 * s),
            (376 * s, 52 * s), (476 * s, 66 * s), (552 * s, 114 * s), (576 * s, 212 * s),
            (560 * s, 326 * s), (534 * s, 246 * s), (496 * s, 198 * s), (434 * s, 196 * s),
            (378 * s, 180 * s), (318 * s, 202 * s), (252 * s, 196 * s), (206 * s, 218 * s),
            (182 * s, 266 * s),
        ], n=8)
        hl = _new(w, h)
        ImageDraw.Draw(hl).polygon(hpoly, fill=(46, 32, 24, 255))
        hm = Image.new("L", img.size, 0)
        ImageDraw.Draw(hm).polygon(hpoly, fill=255)
        img = Image.alpha_composite(img, draw_hair_strands(hl, hm, hpoly, n_strands=36, arc_box=(210, 74, 514, 210)))
        d = ImageDraw.Draw(img)
        if mode == "kedip":
            d.arc([234 * s, 304 * s, 320 * s, 360 * s], 15, 165, fill=OUTLINE, width=16 * s)
            d.arc([400 * s, 304 * s, 486 * s, 360 * s], 15, 165, fill=OUTLINE, width=16 * s)
            d.line([(230 * s, 264 * s), (324 * s, 256 * s)], fill=OUTLINE, width=15 * s)
            d.line([(396 * s, 256 * s), (490 * s, 264 * s)], fill=OUTLINE, width=15 * s)
            d.arc([294 * s, 386 * s, 426 * s, 468 * s], 20, 160, fill=OUTLINE, width=16 * s)
        elif mode == "kaget":
            d.arc([226 * s, 228 * s, 326 * s, 286 * s], 200, 340, fill=OUTLINE, width=16 * s)
            d.arc([394 * s, 228 * s, 494 * s, 286 * s], 200, 340, fill=OUTLINE, width=16 * s)
            for cx_e in (278, 442):
                d.ellipse([(cx_e - 42) * s, 284 * s, (cx_e + 42) * s, 382 * s], fill=(252, 253, 255, 255), outline=OUTLINE, width=11 * s)
                d.ellipse([(cx_e - 14) * s, 316 * s, (cx_e + 14) * s, 348 * s], fill=(32, 24, 22, 255))
                d.ellipse([(cx_e - 5) * s, 321 * s, (cx_e + 4) * s, 330 * s], fill=(255, 255, 255, 255))
            d.ellipse([322 * s, 404 * s, 398 * s, 488 * s], fill=(108, 38, 38, 255), outline=OUTLINE, width=13 * s)
        elif mode == "panik":
            d.line([(228 * s, 244 * s), (326 * s, 272 * s)], fill=OUTLINE, width=16 * s)
            d.line([(492 * s, 244 * s), (394 * s, 272 * s)], fill=OUTLINE, width=16 * s)
            for cx_e in (278, 442):
                d.ellipse([(cx_e - 44) * s, 284 * s, (cx_e + 44) * s, 384 * s], fill=(252, 253, 255, 255), outline=OUTLINE, width=11 * s)
                d.ellipse([(cx_e - 11) * s, 322 * s, (cx_e + 11) * s, 346 * s], fill=(32, 24, 22, 255))
                d.ellipse([(cx_e - 4) * s, 325 * s, (cx_e + 3) * s, 332 * s], fill=(255, 255, 255, 255))
            d.rounded_rectangle([294 * s, 412 * s, 426 * s, 486 * s], radius=24 * s, fill=(252, 252, 250, 255), outline=OUTLINE, width=12 * s)
            d.line([(304 * s, 449 * s), (416 * s, 449 * s)], fill=OUTLINE, width=8 * s)
            d.polygon([(512 * s, 248 * s), (490 * s, 304 * s), (512 * s, 322 * s), (534 * s, 304 * s)], fill=(108, 206, 252, 255))
            d.ellipse([490 * s, 280 * s, 534 * s, 324 * s], fill=(108, 206, 252, 255), outline=OUTLINE, width=7 * s)
            d.line([(512 * s, 248 * s), (492 * s, 296 * s)], fill=OUTLINE, width=6 * s)
            d.line([(512 * s, 248 * s), (532 * s, 296 * s)], fill=OUTLINE, width=6 * s)
            d.ellipse([500 * s, 290 * s, 511 * s, 303 * s], fill=(238, 253, 255, 235))
        elif mode == "mikir":
            d.line([(230 * s, 268 * s), (324 * s, 266 * s)], fill=OUTLINE, width=15 * s)
            d.arc([396 * s, 236 * s, 490 * s, 290 * s], 195, 345, fill=OUTLINE, width=15 * s)
            for cx_e in (278, 442):
                d.ellipse([(cx_e - 28) * s, 296 * s, (cx_e + 28) * s, 368 * s], fill=(38, 30, 26, 255))
                d.ellipse([(cx_e - 2) * s, 304 * s, (cx_e + 16) * s, 324 * s], fill=(255, 255, 255, 255))
            d.line([(316 * s, 448 * s), (414 * s, 434 * s)], fill=OUTLINE, width=16 * s)
        elif mode == "senang":
            d.arc([228 * s, 236 * s, 324 * s, 290 * s], 195, 345, fill=OUTLINE, width=15 * s)
            d.arc([396 * s, 236 * s, 492 * s, 290 * s], 195, 345, fill=OUTLINE, width=15 * s)
            d.arc([234 * s, 306 * s, 320 * s, 364 * s], 195, 345, fill=OUTLINE, width=16 * s)
            d.arc([400 * s, 306 * s, 486 * s, 364 * s], 195, 345, fill=OUTLINE, width=16 * s)
            d.pieslice([282 * s, 364 * s, 438 * s, 496 * s], 0, 180, fill=(252, 251, 248, 255), outline=OUTLINE, width=13 * s)
            d.line([(288 * s, 432 * s), (432 * s, 432 * s)], fill=OUTLINE, width=11 * s)
        else:
            d.line([(230 * s, 264 * s), (324 * s, 256 * s)], fill=OUTLINE, width=15 * s)
            d.line([(396 * s, 256 * s), (490 * s, 264 * s)], fill=OUTLINE, width=15 * s)
            for cx_e in (278, 442):
                d.ellipse([(cx_e - 28) * s, 296 * s, (cx_e + 28) * s, 368 * s], fill=(38, 30, 26, 255))
                d.ellipse([(cx_e + 1) * s, 305 * s, (cx_e + 18) * s, 326 * s], fill=(255, 255, 255, 255))
            d.arc([292 * s, 382 * s, 428 * s, 472 * s], 18, 162, fill=OUTLINE, width=16 * s)
        _save(img, out_dir, w, h, f"hero_hd_kepala_depan_{mode}.png", registry)

    # --- Kepala samping menghadap KANAN (+X) (3 ekspresi) ---
    for mode in ("senyum", "panik", "senang"):
        w, h = 720, 640
        img = _new(w, h)
        d = ImageDraw.Draw(img)
        d.ellipse([132 * s, 272 * s, 232 * s, 402 * s], fill=(235, 184, 140, 255), outline=OUTLINE, width=22 * s)
        d.arc([158 * s, 300 * s, 206 * s, 368 * s], 90, 290, fill=(176, 118, 82, 255), width=9 * s)
        fbox = [166 * s, 112 * s, 578 * s, 560 * s]
        fmask = Image.new("L", img.size, 0)
        ImageDraw.Draw(fmask).rounded_rectangle(fbox, radius=182 * s, fill=255)
        img.paste(shaded_skin(w, h, 415, 295, 240, 265, blush_pts=((456, 406, 66, 38),)), (0, 0), fmask)
        d.rounded_rectangle(fbox, radius=182 * s, outline=OUTLINE, width=24 * s)
        hpoly = catmull([
            (164 * s, 326 * s), (154 * s, 212 * s), (192 * s, 118 * s), (296 * s, 66 * s),
            (430 * s, 62 * s), (534 * s, 108 * s), (594 * s, 192 * s), (576 * s, 232 * s),
            (524 * s, 200 * s), (484 * s, 218 * s), (434 * s, 192 * s), (372 * s, 208 * s),
            (308 * s, 196 * s), (284 * s, 266 * s), (242 * s, 274 * s), (226 * s, 344 * s),
            (188 * s, 356 * s),
        ], n=8)
        hl = _new(w, h)
        ImageDraw.Draw(hl).polygon(hpoly, fill=(46, 32, 24, 255))
        hm = Image.new("L", img.size, 0)
        ImageDraw.Draw(hm).polygon(hpoly, fill=255)
        img = Image.alpha_composite(img, draw_hair_strands(hl, hm, hpoly, n_strands=30, arc_box=(230, 84, 528, 218)))
        d = ImageDraw.Draw(img)
        if mode == "panik":
            for cx_e, cy_e, rx, ry in ((384, 304, 34, 42), (492, 304, 31, 40)):
                d.ellipse([(cx_e - rx) * s, (cy_e - ry) * s, (cx_e + rx) * s, (cy_e + ry) * s], fill=(252, 253, 255, 255), outline=OUTLINE, width=10 * s)
                px, py = (cx_e + 11) * s, (cy_e + 2) * s
                d.ellipse([px - 10 * s, py - 11 * s, px + 10 * s, py + 11 * s], fill=(32, 26, 24, 255))
                d.ellipse([px - 3 * s, py - 7 * s, px + 3 * s, py - 1 * s], fill=(255, 255, 255, 255))
            d.line([(338 * s, 244 * s), (416 * s, 258 * s)], fill=OUTLINE, width=14 * s)
            d.line([(456 * s, 258 * s), (528 * s, 240 * s)], fill=OUTLINE, width=14 * s)
            d.rounded_rectangle([392 * s, 392 * s, 502 * s, 466 * s], radius=24 * s, fill=(112, 42, 42, 255), outline=OUTLINE, width=11 * s)
            d.rounded_rectangle([404 * s, 400 * s, 490 * s, 424 * s], radius=8 * s, fill=(252, 251, 248, 255))
            d.polygon([(286 * s, 266 * s), (264 * s, 326 * s), (286 * s, 344 * s), (308 * s, 326 * s)], fill=(112, 206, 250, 255))
            d.ellipse([264 * s, 300 * s, 308 * s, 344 * s], fill=(112, 206, 250, 255), outline=OUTLINE, width=7 * s)
            d.line([(286 * s, 266 * s), (266 * s, 316 * s)], fill=OUTLINE, width=6 * s)
            d.line([(286 * s, 266 * s), (306 * s, 316 * s)], fill=OUTLINE, width=6 * s)
            d.ellipse([274 * s, 310 * s, 286 * s, 324 * s], fill=(235, 252, 255, 235))
        elif mode == "senang":
            d.arc([346 * s, 288 * s, 422 * s, 344 * s], 195, 345, fill=OUTLINE, width=14 * s)
            d.arc([456 * s, 288 * s, 524 * s, 344 * s], 195, 345, fill=OUTLINE, width=14 * s)
            d.line([(342 * s, 248 * s), (420 * s, 242 * s)], fill=OUTLINE, width=13 * s)
            d.line([(454 * s, 242 * s), (524 * s, 250 * s)], fill=OUTLINE, width=13 * s)
            d.pieslice([388 * s, 368 * s, 514 * s, 476 * s], 0, 180, fill=(252, 251, 248, 255), outline=OUTLINE, width=11 * s)
            d.line([(394 * s, 422 * s), (508 * s, 422 * s)], fill=OUTLINE, width=10 * s)
        else:
            for cx_e, rx, ry in ((384, 24, 34), (488, 21, 31)):
                d.ellipse([(cx_e - rx) * s, (306 - ry) * s, (cx_e + rx) * s, (306 + ry) * s], fill=(38, 30, 26, 255))
                d.ellipse([(cx_e + 4) * s, 282 * s, (cx_e + 16) * s, 298 * s], fill=(255, 255, 255, 255))
            d.line([(344 * s, 250 * s), (416 * s, 244 * s)], fill=OUTLINE, width=13 * s)
            d.line([(458 * s, 246 * s), (520 * s, 254 * s)], fill=OUTLINE, width=13 * s)
            d.arc([394 * s, 382 * s, 502 * s, 464 * s], 18, 162, fill=OUTLINE, width=14 * s)
        _save(img, out_dir, w, h, f"hero_hd_kepala_samping_{mode}.png", registry)

    # --- Kepala belakang ---
    w, h = 720, 640
    img = _new(w, h)
    d = ImageDraw.Draw(img)
    for ex0, ex1 in ((108, 206), (514, 612)):
        d.ellipse([ex0 * s, 286 * s, ex1 * s, 412 * s], fill=(214, 162, 118, 255), outline=OUTLINE, width=22 * s)
    d.rounded_rectangle([156 * s, 108 * s, 564 * s, 560 * s], radius=184 * s, fill=(224, 174, 130, 255), outline=OUTLINE, width=24 * s)
    hpoly = catmull([
        (164 * s, 424 * s), (144 * s, 256 * s), (168 * s, 118 * s), (268 * s, 60 * s),
        (364 * s, 52 * s), (464 * s, 62 * s), (554 * s, 118 * s), (576 * s, 256 * s),
        (556 * s, 424 * s), (484 * s, 458 * s), (360 * s, 468 * s), (236 * s, 458 * s),
    ], n=8)
    hl = _new(w, h)
    ImageDraw.Draw(hl).polygon(hpoly, fill=(44, 30, 22, 255))
    hm = Image.new("L", img.size, 0)
    ImageDraw.Draw(hm).polygon(hpoly, fill=255)
    img = Image.alpha_composite(img, draw_hair_strands(hl, hm, hpoly, n_strands=42, arc_box=(210, 82, 514, 240)))
    _save(img, out_dir, w, h, "hero_hd_kepala_belakang.png", registry)

    # --- Badan depan / samping / belakang ---
    for angle, w, seed in (("depan", 640, 7), ("samping", 600, 8), ("belakang", 640, 9)):
        h = 680
        img = _new(w, h)
        d = ImageDraw.Draw(img)
        nx0 = 268 if w == 640 else 248
        d.rounded_rectangle([nx0 * s, 24 * s, (nx0 + 104) * s, 128 * s], radius=28 * s, fill=(214, 162, 118, 255) if angle == "belakang" else (238, 190, 146, 255), outline=OUTLINE, width=20 * s)
        tbox = [132 * s, 96 * s, (w - 132) * s, 548 * s] if w == 640 else [136 * s, 96 * s, 464 * s, 548 * s]
        tmask = Image.new("L", img.size, 0)
        ImageDraw.Draw(tmask).rounded_rectangle(tbox, radius=136 * s, fill=255)
        base, fn, yy, xx = _flannel_base(w * s, h * s, seed=seed)
        if angle == "depan":
            inner = (xx >= 256 * s) & (xx <= 384 * s) & (yy >= 96 * s) & (yy <= 458 * s)
            fold = np.sin((xx - 256 * s) * 0.085 / s) * 11.0
            for ch, off in ((0, 236), (1, 240), (2, 245)):
                base[..., ch] = np.where(inner, np.clip(off + fold + fn * 0.5, 0, 255), base[..., ch])
        elif angle == "samping":
            shirt = (xx >= 352 * s) & (xx <= 454 * s) & (yy >= 100 * s) & (yy <= 458 * s)
            fold = np.sin((xx - 352 * s) * 0.08 / s) * 10.0
            for ch, off in ((0, 238), (1, 242), (2, 246)):
                base[..., ch] = np.where(shirt, np.clip(off + fold + fn * 0.5, 0, 255), base[..., ch])
        belt = (yy >= 444 * s) & (yy < 468 * s)
        pants = yy >= 468 * s
        p_rgb = (40, 48, 62) if angle == "belakang" else (44, 52, 66)
        b_rgb = (76, 48, 32) if angle == "belakang" else (82, 52, 34)
        for ch in range(3):
            base[..., ch] = np.where(belt, b_rgb[ch], np.where(pants, np.clip(p_rgb[ch] + fn * 0.4, 0, 255), base[..., ch]))
        cx_s = 335 if angle == "samping" else 320
        nx = (xx - cx_s * s) / (210 * s)
        shade = np.clip(1.06 - 0.30 * (nx ** 2), 0.72, 1.07)
        base[..., :3] = np.clip(base[..., :3] * shade[..., None], 0, 255)
        img.paste(Image.fromarray(base.astype(np.uint8), "RGBA"), (0, 0), tmask)
        d = ImageDraw.Draw(img)
        if angle == "depan":
            d.line([(256 * s, 108 * s), (256 * s, 444 * s)], fill=OUTLINE, width=10 * s)
            d.line([(384 * s, 108 * s), (384 * s, 444 * s)], fill=OUTLINE, width=10 * s)
            d.polygon([(246 * s, 104 * s), (274 * s, 178 * s), (218 * s, 160 * s)], fill=(20, 102, 118, 255), outline=OUTLINE, width=7 * s)
            d.polygon([(394 * s, 104 * s), (366 * s, 178 * s), (422 * s, 160 * s)], fill=(20, 102, 118, 255), outline=OUTLINE, width=7 * s)
            d.rounded_rectangle([398 * s, 232 * s, 474 * s, 310 * s], radius=10 * s, fill=(22, 116, 132, 220), outline=OUTLINE, width=6 * s)
            img = _draw_strap(img, tmask, (186, 110), (228, 102), (434, 424), (390, 438))
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([292 * s, 436 * s, 348 * s, 476 * s], radius=8 * s, fill=(238, 192, 68, 255), outline=OUTLINE, width=7 * s)
        elif angle == "samping":
            d.line([(352 * s, 108 * s), (352 * s, 444 * s)], fill=OUTLINE, width=10 * s)
            d.rounded_rectangle([208 * s, 224 * s, 292 * s, 304 * s], radius=10 * s, fill=(24, 118, 134, 210), outline=OUTLINE, width=6 * s)
            img = _draw_strap(img, tmask, (186, 118), (228, 106), (416, 424), (372, 440))
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([356 * s, 436 * s, 412 * s, 476 * s], radius=8 * s, fill=(238, 192, 68, 255), outline=OUTLINE, width=7 * s)
        else:
            d.arc([148 * s, 152 * s, 492 * s, 224 * s], 10, 170, fill=(18, 86, 102, 220), width=7 * s)
            d.line([(320 * s, 470 * s), (320 * s, 542 * s)], fill=(26, 30, 38, 220), width=7 * s)
            img = _draw_strap(img, tmask, (420, 98), (464, 90), (236, 444), (192, 456))
            d = ImageDraw.Draw(img)
        d.rounded_rectangle(tbox, radius=136 * s, outline=OUTLINE, width=22 * s)
        _save(img, out_dir, w, h, f"hero_hd_badan_{angle}.png", registry)

    make_leg_hd(out_dir, "hero_hd_kaki_samping_kanan.png", "right", registry=registry)
    make_leg_hd(out_dir, "hero_hd_kaki_depan_r.png", "front_r", registry=registry)
    make_leg_hd(out_dir, "hero_hd_kaki_depan_l.png", "front_l", registry=registry)
    make_leg_hd(out_dir, "hero_hd_kaki_belakang.png", "back", registry=registry)
    make_arm_upper_hd(out_dir, "hero_hd_lengan_atas.png", plaid=True, registry=registry)
    make_arm_lower_hd(out_dir, "hero_hd_lengan_bawah.png", registry=registry)
    buat_varian_kotor_hd(out_dir, registry=registry)


def buat_varian_kotor_hd(out_dir, registry=None):
    """Buat varian sprite 2x HD penuh lumpur & lecet (_kotor) langsung dari sprite bersih di out_dir.

    Masking ketat hanya menempel pada piksel buram (alpha > 140) dan menjauhi mata/mulut pada wajah.
    """
    os.makedirs(out_dir, exist_ok=True)
    rng = np.random.default_rng(2026)

    def _stamp_smudges(base_rgba, smudges):
        arr = np.array(base_rgba, dtype=np.float32)
        h, w = arr.shape[:2]
        opaque = arr[..., 3] > 140.0
        yy, xx = np.mgrid[0:h, 0:w]
        overlay = np.zeros((h, w, 4), dtype=np.float32)
        for cx, cy, rx, ry, col, strength, ang_deg in smudges:
            ang = math.radians(ang_deg)
            ca, sa = math.cos(ang), math.sin(ang)
            dx = xx - cx
            dy = yy - cy
            ux = (ca * dx + sa * dy) / max(1.0, rx)
            uy = (-sa * dx + ca * dy) / max(1.0, ry)
            d2 = ux * ux + uy * uy
            wob = 0.22 * np.sin(dx * 0.14 + cy * 0.07) * np.cos(dy * 0.12 - cx * 0.05)
            m = np.clip((1.05 + wob - np.sqrt(np.maximum(0.0, d2))) * 2.2, 0.0, 1.0)
            a_add = np.where(opaque, m * strength, 0.0)
            # Blend mud color smoothly over previous layer
            for ch in range(3):
                overlay[..., ch] = overlay[..., ch] * (1.0 - a_add) + col[ch] * a_add
            overlay[..., 3] = np.clip(overlay[..., 3] + a_add * (1.0 - overlay[..., 3]), 0.0, 1.0)
        al = overlay[..., 3:4]
        arr[..., :3] = arr[..., :3] * (1.0 - al) + overlay[..., :3] * al
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

    mud_warm = (96.0, 62.0, 34.0)
    mud_dark = (72.0, 44.0, 22.0)
    scuff = (48.0, 36.0, 28.0)

    # 1. Badan depan, samping, belakang (noda lumpur dada, keliman kemeja, & celana + sedikit lecet)
    body_specs = {
        "hero_hd_badan_depan.png": [
            (225, 290, 56, 36, mud_warm, 0.68, -18),
            (395, 348, 64, 42, mud_dark, 0.72, 22),
            (318, 405, 88, 34, mud_warm, 0.60, -8),
            (256, 512, 72, 34, mud_dark, 0.74, 14),
            (402, 502, 60, 28, mud_warm, 0.64, -12),
            (196, 396, 36, 18, scuff, 0.45, 28),
            (448, 260, 28, 14, scuff, 0.42, -32),
        ],
        "hero_hd_badan_samping.png": [
            (248, 315, 58, 36, mud_warm, 0.68, -14),
            (360, 385, 62, 38, mud_dark, 0.70, 18),
            (296, 508, 78, 34, mud_dark, 0.74, 10),
            (218, 420, 34, 18, scuff, 0.45, -24),
        ],
        "hero_hd_badan_belakang.png": [
            (242, 275, 64, 42, mud_dark, 0.72, 16),
            (398, 336, 68, 46, mud_warm, 0.70, -20),
            (312, 424, 92, 38, mud_dark, 0.72, 8),
            (270, 515, 76, 34, mud_warm, 0.68, -10),
            (392, 508, 64, 30, mud_dark, 0.72, 12),
        ],
    }
    for fn, sm in body_specs.items():
        p_in = os.path.join(out_dir, fn)
        if not os.path.exists(p_in):
            continue
        im = Image.open(p_in).convert("RGBA")
        # Tambahkan percikan lumpur mikro acak deterministik
        extras = [
            (float(rng.uniform(165, im.size[0] - 165)), float(rng.uniform(170, 520)),
             float(rng.uniform(8, 18)), float(rng.uniform(6, 13)),
             mud_dark if rng.random() > 0.5 else mud_warm, float(rng.uniform(0.45, 0.68)),
             float(rng.uniform(-45, 45)))
            for _ in range(10)
        ]
        out_im = _stamp_smudges(im, sm + extras)
        out_name = fn.replace(".png", "_kotor.png")
        out_im.save(os.path.join(out_dir, out_name), "PNG")
        if registry is not None:
            registry[out_name] = out_im
        print(f"SPRITE_OK {out_name} ({out_im.size[0]}x{out_im.size[1]})")

    # 2. Kepala depan 6 ekspresi (noda pipi luar, pelipis/dahi tepi, & rambut tepi — BEBAS area mata/mulut!)
    head_smudges = [
        (232, 366, 36, 22, mud_warm, 0.66, -16),  # pipi kiri luar
        (488, 372, 38, 22, mud_dark, 0.68, 18),   # pipi kanan luar
        (256, 206, 34, 18, mud_warm, 0.58, -22),  # tepi dahi kiri
        (468, 198, 28, 15, mud_dark, 0.55, 24),   # tepi dahi kanan
        (312, 118, 42, 18, mud_warm, 0.42, -10),  # percikan tipis di tepi rambut
        (218, 342, 12, 9, mud_dark, 0.60, 12),
        (508, 354, 13, 9, mud_warm, 0.58, -14),
    ]
    for mode in ("senyum", "kaget", "panik", "mikir", "senang", "kedip"):
        fn = f"hero_hd_kepala_depan_{mode}.png"
        p_in = os.path.join(out_dir, fn)
        if not os.path.exists(p_in):
            continue
        im = Image.open(p_in).convert("RGBA")
        out_im = _stamp_smudges(im, head_smudges)
        out_name = fn.replace(".png", "_kotor.png")
        out_im.save(os.path.join(out_dir, out_name), "PNG")
        if registry is not None:
            registry[out_name] = out_im
        print(f"SPRITE_OK {out_name} ({out_im.size[0]}x{out_im.size[1]})")


def buat_paket_profesor_hd(out_dir, registry=None):
    """Bangun seluruh paket 2x HD Profesor Gila (jas lab #E5ECF2 anti-blowout + 4 ekspresi)."""
    w, h, s = 640, 680, SS
    img = _new(w, h)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([268 * s, 24 * s, 372 * s, 128 * s], radius=28 * s, fill=(236, 186, 142, 255), outline=OUTLINE, width=20 * s)
    tbox = [126 * s, 96 * s, 514 * s, 558 * s]
    tmask = Image.new("L", img.size, 0)
    ImageDraw.Draw(tmask).rounded_rectangle(tbox, radius=136 * s, fill=255)
    fn = fabric_noise(w * s, h * s, amp=5.5, seed=19)
    yy, xx = np.mgrid[0:h * s, 0:w * s]
    nx = (xx - 320 * s) / (215 * s)
    shade = np.clip(1.02 - 0.24 * (nx ** 2), 0.74, 1.03)
    base = np.zeros((h * s, w * s, 4), dtype=np.float32)
    for ch, off in ((0, 229), (1, 236), (2, 242)):
        base[..., ch] = np.clip((off + fn * 0.6) * shade, 0, 255)
    base[..., 3] = 255.0
    vest = (xx >= 238 * s) & (xx <= 402 * s) & (yy >= 100 * s) & (yy <= 468 * s)
    pants = yy >= 468 * s
    for ch, vc, pc in ((0, 44, 38), (1, 60, 46), (2, 106, 58)):
        base[..., ch] = np.where(vest, np.clip((vc + fn * 0.5) * shade, 0, 255), np.where(pants, np.clip(pc + fn * 0.4, 0, 255), base[..., ch]))
    img.paste(Image.fromarray(base.astype(np.uint8), "RGBA"), (0, 0), tmask)
    d = ImageDraw.Draw(img)
    d.polygon([(256 * s, 98 * s), (320 * s, 188 * s), (384 * s, 98 * s)], fill=(236, 240, 246, 255), outline=OUTLINE, width=9 * s)
    d.polygon([(320 * s, 146 * s), (274 * s, 120 * s), (274 * s, 174 * s)], fill=(214, 48, 40, 255), outline=OUTLINE, width=8 * s)
    d.polygon([(320 * s, 146 * s), (366 * s, 120 * s), (366 * s, 174 * s)], fill=(214, 48, 40, 255), outline=OUTLINE, width=8 * s)
    d.ellipse([306 * s, 132 * s, 334 * s, 160 * s], fill=(242, 82, 68, 255), outline=OUTLINE, width=7 * s)
    for by in (242, 318, 394):
        d.ellipse([309 * s, by * s, 331 * s, (by + 22) * s], fill=(242, 198, 72, 255), outline=OUTLINE, width=5 * s)
    d.polygon([(236 * s, 102 * s), (258 * s, 238 * s), (186 * s, 198 * s)], fill=(214, 224, 234, 255), outline=OUTLINE, width=8 * s)
    d.polygon([(404 * s, 102 * s), (382 * s, 238 * s), (454 * s, 198 * s)], fill=(214, 224, 234, 255), outline=OUTLINE, width=8 * s)
    d.rounded_rectangle([404 * s, 282 * s, 476 * s, 358 * s], radius=8 * s, fill=(210, 220, 232, 255), outline=OUTLINE, width=6 * s)
    d.rounded_rectangle([418 * s, 234 * s, 434 * s, 290 * s], radius=6 * s, fill=(22, 212, 248, 255), outline=OUTLINE, width=5 * s)
    d.rounded_rectangle([442 * s, 246 * s, 458 * s, 290 * s], radius=6 * s, fill=(224, 52, 42, 255), outline=OUTLINE, width=5 * s)
    d.line([(238 * s, 110 * s), (238 * s, 466 * s)], fill=OUTLINE, width=10 * s)
    d.line([(402 * s, 110 * s), (402 * s, 466 * s)], fill=OUTLINE, width=10 * s)
    d.rounded_rectangle(tbox, radius=136 * s, outline=OUTLINE, width=22 * s)
    _save(img, out_dir, w, h, "prof_hd_badan_depan.png", registry)

    for mode in ("senang", "licik", "kaget", "kedip"):
        hw, hh = 720, 640
        img = _new(hw, hh)
        d = ImageDraw.Draw(img)
        spikes = [
            (106 * s, 342 * s), (44 * s, 268 * s), (128 * s, 240 * s), (70 * s, 152 * s),
            (174 * s, 166 * s), (162 * s, 56 * s), (262 * s, 120 * s), (324 * s, 24 * s),
            (376 * s, 108 * s), (454 * s, 26 * s), (470 * s, 128 * s), (582 * s, 68 * s),
            (546 * s, 174 * s), (654 * s, 154 * s), (590 * s, 248 * s), (678 * s, 278 * s),
            (600 * s, 346 * s),
        ]
        d.polygon(spikes, fill=(226, 232, 240, 255), outline=OUTLINE, width=20 * s)
        for ex0, ex1 in ((108, 206), (514, 612)):
            d.ellipse([ex0 * s, 294 * s, ex1 * s, 418 * s], fill=(232, 182, 140, 255), outline=OUTLINE, width=22 * s)
        fbox = [160 * s, 124 * s, 560 * s, 564 * s]
        fmask = Image.new("L", img.size, 0)
        ImageDraw.Draw(fmask).rounded_rectangle(fbox, radius=178 * s, fill=255)
        img.paste(shaded_skin(hw, hh, 336, 300, 238, 265, blush_pts=((242, 414, 52, 30), (478, 414, 52, 30))), (0, 0), fmask)
        d.rounded_rectangle(fbox, radius=178 * s, outline=OUTLINE, width=24 * s)
        poni = catmull([(168 * s, 236 * s), (222 * s, 124 * s), (360 * s, 114 * s), (498 * s, 124 * s), (552 * s, 236 * s), (464 * s, 186 * s), (360 * s, 192 * s), (256 * s, 186 * s)], n=6)
        d.polygon(poni, fill=(234, 240, 246, 255))
        d.line(poni + [poni[0]], fill=OUTLINE, width=16 * s, joint="curve")
        gy = 304 if mode != "kaget" else 284
        for cx_e in (282, 438):
            d.ellipse([(cx_e - 68) * s, (gy - 68) * s, (cx_e + 68) * s, (gy + 68) * s], fill=(154, 236, 252, 165), outline=(48, 58, 72, 255), width=18 * s)
            d.arc([(cx_e - 48) * s, (gy - 48) * s, (cx_e + 36) * s, (gy + 36) * s], 205, 290, fill=(255, 255, 255, 200), width=8 * s)
        d.line([(350 * s, gy * s), (370 * s, gy * s)], fill=(48, 58, 72, 255), width=16 * s)
        if mode == "kedip":
            d.arc([248 * s, (gy - 10) * s, 316 * s, (gy + 30) * s], 15, 165, fill=OUTLINE, width=13 * s)
            d.arc([404 * s, (gy - 10) * s, 472 * s, (gy + 30) * s], 15, 165, fill=OUTLINE, width=13 * s)
            d.arc([296 * s, 416 * s, 424 * s, 488 * s], 18, 162, fill=OUTLINE, width=15 * s)
        elif mode == "licik":
            for cx_e in (282, 438):
                d.ellipse([(cx_e - 18) * s, (gy - 18) * s, (cx_e + 18) * s, (gy + 18) * s], fill=OUTLINE)
                d.ellipse([(cx_e + 2) * s, (gy - 12) * s, (cx_e + 13) * s, (gy - 1) * s], fill=(255, 255, 255, 255))
            d.pieslice([286 * s, 386 * s, 438 * s, 492 * s], 350, 175, fill=(252, 251, 248, 255), outline=OUTLINE, width=13 * s)
            d.line([(292 * s, 438 * s), (434 * s, 428 * s)], fill=OUTLINE, width=11 * s)
        elif mode == "kaget":
            for cx_e in (282, 438):
                d.ellipse([(cx_e - 30) * s, 276 * s, (cx_e + 30) * s, 336 * s], fill=(252, 253, 255, 255), outline=OUTLINE, width=9 * s)
                d.ellipse([(cx_e - 11) * s, 295 * s, (cx_e + 11) * s, 317 * s], fill=OUTLINE)
            d.ellipse([322 * s, 410 * s, 398 * s, 498 * s], fill=(108, 38, 38, 255), outline=OUTLINE, width=13 * s)
        else:
            for cx_e in (282, 438):
                d.ellipse([(cx_e - 19) * s, (gy - 19) * s, (cx_e + 19) * s, (gy + 19) * s], fill=OUTLINE)
                d.ellipse([(cx_e + 2) * s, (gy - 12) * s, (cx_e + 13) * s, (gy - 1) * s], fill=(255, 255, 255, 255))
            d.arc([292 * s, 398 * s, 428 * s, 482 * s], 15, 165, fill=OUTLINE, width=15 * s)
        d.line([(218 * s, 224 * s), (326 * s, 214 * s)], fill=(242, 246, 250, 255), width=24 * s)
        d.line([(394 * s, 214 * s), (502 * s, 224 * s)], fill=(242, 246, 250, 255), width=24 * s)
        _save(img, out_dir, hw, hh, f"prof_hd_kepala_depan_{mode}.png", registry)

    make_leg_hd(out_dir, "prof_hd_kaki_depan_r.png", "front_r", col_shoe=(96, 58, 36, 255), col_pants=(38, 44, 54, 255), col_hi=(92, 102, 118, 185), registry=registry)
    make_leg_hd(out_dir, "prof_hd_kaki_depan_l.png", "front_l", col_shoe=(96, 58, 36, 255), col_pants=(38, 44, 54, 255), col_hi=(92, 102, 118, 185), registry=registry)
    make_arm_upper_hd(out_dir, "prof_hd_lengan_atas.png", sleeve_col=(226, 234, 242, 255), cuff_col=(204, 214, 226, 255), plaid=False, inner_col=(222, 230, 238, 255), registry=registry)
    make_arm_lower_hd(out_dir, "prof_hd_lengan_bawah.png", inner_col=(222, 230, 238, 255), skin_col=(238, 190, 148, 255), registry=registry)


def make_spanduk_sunburst_hd(out_dir, berkas, judul, subjudul, registry=None):
    w, h = 2048, 480
    img = Image.new("RGBA", (w, h), (246, 192, 34, 255))
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = w // 2, int(h * 1.15)
    for i in range(18):
        a0 = math.pi + i * (math.pi / 18.0)
        a1 = a0 + (math.pi / 36.0)
        d.polygon([(cx, cy), (cx + math.cos(a0) * 1800, cy + math.sin(a0) * 1800), (cx + math.cos(a1) * 1800, cy + math.sin(a1) * 1800)], fill=(255, 220, 74, 155))
    d.rounded_rectangle([18, 18, w - 18, h - 18], radius=34, outline=(18, 52, 86, 255), width=22)
    d.rounded_rectangle([42, 42, w - 42, h - 42], radius=20, outline=(255, 255, 255, 190), width=6)
    d.rounded_rectangle([260, 318, w - 260, 426], radius=54, fill=(14, 62, 108, 255), outline=(255, 255, 255, 255), width=8)
    f_big, f_sub = cari_font(146, True), cari_font(58, True)
    d.text((w // 2 + 8, 196), judul, font=f_big, anchor="mm", fill=(16, 42, 74, 210))
    d.text((w // 2, 188), judul, font=f_big, anchor="mm", fill=(255, 255, 255, 255), stroke_width=8, stroke_fill=(16, 52, 88, 255))
    d.text((w // 2, 372), subjudul, font=f_sub, anchor="mm", fill=(255, 226, 98, 255))
    for gx, gy in ((64, 64), (w - 64, 64), (64, h - 64), (w - 64, h - 64)):
        d.ellipse([gx - 18, gy - 18, gx + 18, gy + 18], fill=(196, 206, 216, 255), outline=(42, 52, 64, 255), width=6)
        d.ellipse([gx - 8, gy - 8, gx + 8, gy + 8], fill=(32, 42, 52, 255))
    return _save(img, out_dir, w, h, berkas, registry)


def make_layar_hud_hd(out_dir, berkas, judul, pil, sub, tema="biru", registry=None):
    pal = {
        "biru":  ((10, 26, 44, 255), (12, 34, 58, 255), (0, 229, 255, 255), (0, 178, 214, 255), (8, 26, 42, 255), (124, 228, 255, 255)),
        "merah": ((44, 10, 12, 255), (56, 10, 12, 255), (255, 58, 48, 255), (238, 44, 38, 255), (255, 255, 255, 255), (255, 214, 72, 255)),
        "hijau": ((10, 42, 22, 255), (14, 58, 30, 255), (56, 232, 126, 255), (38, 196, 98, 255), (8, 34, 18, 255), (214, 255, 228, 255)),
    }[tema]
    bg, panel, border, pill_bg, pill_fg, sub_fg = pal
    w, h = 1200, 600
    img = Image.new("RGBA", (w, h), bg)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([18, 18, w - 18, h - 18], radius=40, fill=panel, outline=border, width=20)
    d.text((w // 2, 136), judul, font=cari_font(112, True), anchor="mm", fill=(255, 250, 248, 255))
    d.rounded_rectangle([120, 218, w - 120, 388], radius=42, fill=pill_bg, outline=(255, 255, 255, 200), width=7)
    d.text((w // 2, 304), pil, font=cari_font(100, True), anchor="mm", fill=pill_fg)
    d.text((w // 2, 478), sub, font=cari_font(72, True), anchor="mm", fill=sub_fg)
    return _save(img, out_dir, w, h, berkas, registry)


def make_qa_sheet(out_dir, registry):
    items = [(k, v) for k, v in registry.items()][:16]
    tw, th, cols = 300, 300, 4
    rows = max(1, (len(items) + cols - 1) // cols)
    sheet = Image.new("RGB", (tw * cols, th * rows), (140, 148, 158))
    ds = ImageDraw.Draw(sheet)
    for idx, (label, im) in enumerate(items):
        gx, gy = (idx % cols) * tw, (idx // cols) * th
        for cy in range(0, th, 24):
            for cx in range(0, tw, 24):
                c = (182, 188, 196) if ((cx // 24 + cy // 24) % 2 == 0) else (156, 164, 174)
                ds.rectangle([gx + cx, gy + cy, gx + cx + 23, gy + cy + 23], fill=c)
        cp = im.copy()
        cp.thumbnail((tw - 18, th - 46), Image.Resampling.LANCZOS)
        sheet.paste(cp, (gx + (tw - cp.size[0]) // 2, gy + 36 + (th - 46 - cp.size[1]) // 2), cp.split()[3])
        ds.rectangle([gx, gy, gx + tw - 1, gy + 30], fill=(28, 32, 38))
        ds.text((gx + 8, gy + 8), label[:30], fill=(246, 250, 255))
    out_p = os.path.join(out_dir, "_qa_sprites_sheet.png")
    sheet.save(out_p, "PNG")
    print(f"QA_SHEET_OK {out_p}")


def main():
    ap = argparse.ArgumentParser(description="Generator sprite karakter & HUD 2x HD (standar v5)")
    ap.add_argument("--out", default=DEFAULT_OUT, help="Folder keluaran PNG sprite 2x HD")
    args = ap.parse_args()
    out_dir = os.path.abspath(args.out)
    reg = {}
    buat_paket_hero_hd(out_dir, reg)
    buat_paket_profesor_hd(out_dir, reg)
    make_spanduk_sunburst_hd(out_dir, "spanduk_panggung_hd.png", "UJI COBA MESIN WAKTU", "EKSPERIMEN TERBUKA  •  GRATIS", reg)
    make_layar_hud_hd(out_dir, "layar_siap_hd.png", "MESIN WAKTU", "SIAP UJI  •  05:00", "KAPSUL TELEPORTASI v2.1", "biru", reg)
    make_layar_hud_hd(out_dir, "layar_merah_hd.png", "PENDINGINAN!", "TUNGGU 24 JAM", "PINTU TERKUNCI", "merah", reg)
    make_layar_hud_hd(out_dir, "layar_hijau_hd.png", "SIAP PULANG!", "PINTU TERBUKA", "KOORDINAT TERKUNCI", "hijau", reg)
    make_qa_sheet(out_dir, reg)


if __name__ == "__main__":
    main()

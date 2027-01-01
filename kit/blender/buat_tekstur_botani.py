# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow", "numpy"]
# ///
"""Generator tekstur PBR 1024x1024 HD (botani, kulit kayu seamless, tanah hutan seamless, hazard kapsul).

Aturan mutu tinggi:
- Semua tekstur alpha-cutout botani melewati edge-color bleed 6 iterasi (_bleed_rgb_edges) agar
  EEVEE bilinear filtering tidak pernah memunculkan pinggiran hitam.
- Tekstur tileable (kulit_kayu.png, tanah_hutan_hd.png, kapsul_hazard_hd.png) dibuat 100% periodik
  (FFT spektrum 2D + stempel wrap modulo) sehingga bebas garis sambungan & bebas mirror seam.
- Keluaran default: explore/cache/botani_hd/ (atau path argumen CLI pertama).
"""
import math
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEFAULT_OUT = os.path.join(ROOT, "explore", "cache", "botani_hd")
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
os.makedirs(OUT, exist_ok=True)


def _bleed_rgb_edges(img_rgba, iters=6):
    """Pelebaran warna RGB daun ke piksel transparan tetangga agar tidak ada halo hitam di EEVEE."""
    arr = np.array(img_rgba, dtype=np.uint8)
    alpha_orig = arr[..., 3].copy()
    rgb = arr[..., :3].astype(np.float32)
    valid = alpha_orig > 18

    for _ in range(iters):
        if valid.all():
            break
        acc_rgb = np.zeros_like(rgb)
        acc_cnt = np.zeros(valid.shape, dtype=np.float32)
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)):
            v_shift = np.roll(np.roll(valid, dy, axis=0), dx, axis=1)
            r_shift = np.roll(np.roll(rgb, dy, axis=0), dx, axis=1)
            w = v_shift.astype(np.float32)
            acc_rgb += r_shift * w[..., None]
            acc_cnt += w
        fill_mask = (~valid) & (acc_cnt > 0)
        if not fill_mask.any():
            break
        rgb[fill_mask] = acc_rgb[fill_mask] / acc_cnt[fill_mask, None]
        valid = valid | fill_mask

    out = np.zeros_like(arr)
    out[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    out[..., 3] = alpha_orig
    return Image.fromarray(out, "RGBA")


def _periodic_fbm(w, h, octaves=(2, 4, 8, 16, 32, 64), weights=None, stretch_x=1.0, stretch_y=1.0, seed=11):
    """Noise fBm periodik sejati via sintesis spektrum FFT 2D (100% seamless pada sumbu X & Y)."""
    rng = np.random.default_rng(seed)
    fy = np.fft.fftfreq(h) * h
    fx = np.fft.fftfreq(w) * w
    FX, FY = np.meshgrid(fx * stretch_x, fy * stretch_y)
    rad = np.sqrt(FX * FX + FY * FY)
    spec = np.zeros((h, w), dtype=np.complex64)
    if weights is None:
        weights = [1.0 / (k ** 0.85) for k in octaves]
    for freq, wt in zip(octaves, weights):
        bw = max(1.2, freq * 0.48)
        env = np.exp(-0.5 * ((rad - freq) / bw) ** 2)
        phase = rng.uniform(0.0, 2.0 * np.pi, (h, w))
        amp = rng.normal(0.0, 1.0, (h, w))
        spec += (amp * np.exp(1j * phase)) * env * wt
    spec[0, 0] = 0.0
    field = np.fft.ifft2(spec).real
    lo, hi = np.percentile(field, 1.5), np.percentile(field, 98.5)
    return np.clip((field - lo) / max(1e-6, hi - lo), 0.0, 1.0).astype(np.float32)


def _save_rgba(img, name, bleed=True):
    final = _bleed_rgb_edges(img, iters=6) if bleed else img
    p = os.path.join(OUT, name)
    final.save(p, "PNG")
    print(f"TEX_OK {p} ({final.size[0]}x{final.size[1]})")
    return final


def _save_gray(arr_01, name):
    u8 = np.clip(arr_01 * 255.0, 0, 255).astype(np.uint8)
    img = Image.fromarray(u8, "L")
    p = os.path.join(OUT, name)
    img.save(p, "PNG")
    print(f"TEX_OK {p} ({img.size[0]}x{img.size[1]})")
    return img


def _lerp_rgb(c1, c2, t):
    t = max(0.0, min(1.0, float(t)))
    return (
        int(c1[0] * (1.0 - t) + c2[0] * t),
        int(c1[1] * (1.0 - t) + c2[1] * t),
        int(c1[2] * (1.0 - t) + c2[2] * t),
    )


def _draw_leaf_polygon(d_col, d_bmp, cx, cy, angle, length, width, col_base, col_tip, col_vein, serrate=False, flip_curve=0.0):
    """Gambar 1 helai daun tropis SOLID (alpha=255 penuh, gradasi mulus tanpa lubang transparan!)."""
    ca, sa = math.cos(angle), math.sin(angle)
    nx, ny = -sa, ca

    def pt(u, v):
        curve = flip_curve * length * (u * u)
        x = cx + ca * (u * length) + nx * (v * width * 0.5 + curve)
        y = cy + sa * (u * length) + ny * (v * width * 0.5 + curve)
        return (x, y)

    steps = 16
    left_pts, right_pts = [], []
    for i in range(steps + 1):
        u = i / steps
        w_env = math.sin(math.pi * (u ** 0.72)) * (1.0 - 0.12 * u)
        if serrate and 0.12 < u < 0.92 and i % 2 == 1:
            w_env *= 1.10
        left_pts.append(pt(u, w_env))
        right_pts.append(pt(u, -w_env))
    poly = left_pts + list(reversed(right_pts))

    dark_rgb = _lerp_rgb((0, 0, 0), col_base, 0.72)
    edge_col = (*_lerp_rgb((0, 0, 0), col_base, 0.58), 255)
    d_col.polygon(poly, fill=(*col_base, 255), outline=edge_col)
    if d_bmp is not None:
        d_bmp.polygon(poly, fill=145, outline=85)

    # Gradasi solid 16 pita (pangkal teduh -> tengah -> ujung muda cerah) + dua sisi V-crease!
    for i in range(steps):
        u0, u1 = i / steps, (i + 1) / steps
        um = (u0 + u1) * 0.5
        if um < 0.35:
            c_l = _lerp_rgb(dark_rgb, col_base, um / 0.35)
        else:
            c_l = _lerp_rgb(col_base, col_tip, (um - 0.35) / 0.65)
        c_r = _lerp_rgb(c_l, (min(255, c_l[0] + 24), min(255, c_l[1] + 22), min(255, c_l[2] + 18)), 0.55)
        m0, m1 = pt(u0, 0.0), pt(u1, 0.0)
        d_col.polygon([left_pts[i], m0, m1, left_pts[i + 1]], fill=(*c_l, 255))
        d_col.polygon([m0, right_pts[i], right_pts[i + 1], m1], fill=(*c_r, 255))
        if d_bmp is not None:
            d_bmp.polygon([m0, right_pts[i], right_pts[i + 1], m1], fill=165)

    # Tepi tipis rapi agar siluet daun tajam
    d_col.line(poly + [poly[0]], fill=edge_col, width=max(1, int(width * 0.018)))

    # Urat menyirip halus (opaque, pre-blended!)
    vw = max(2, int(width * 0.030))
    for k in range(1, 6):
        u0 = 0.14 + k * 0.135
        u1 = min(0.94, u0 + 0.14)
        w1 = math.sin(math.pi * (u1 ** 0.72)) * 0.80
        vc = (*_lerp_rgb(col_base, col_vein, 0.72), 255)
        for side in (-1.0, 1.0):
            d_col.line([pt(u0, 0.0), pt(u1, side * w1)], fill=vc, width=vw)
            if d_bmp is not None:
                d_bmp.line([pt(u0, 0.0), pt(u1, side * w1)], fill=215, width=max(2, vw))

    # Tulang tengah tajam menonjol (alpha=255 penuh)
    mid_pts = [pt(i / 10.0, 0.0) for i in range(11)]
    d_col.line(mid_pts, fill=(*col_vein, 255), width=max(3, int(width * 0.052)))
    if d_bmp is not None:
        d_bmp.line(mid_pts, fill=242, width=max(3, int(width * 0.06)))


def make_sprig_kanopi(palette="emerald", out_name="sprig_kanopi.png", bump_name="sprig_kanopi_bump.png", seed=101):
    """Ranting kayu bercabang membawa 30 helai daun tropis tajam berurat untuk mahkota 1.000+ daun."""
    W, H = 1024, 1024
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bmp = Image.new("L", (W, H), 0)
    dc = ImageDraw.Draw(img, "RGBA")
    db = ImageDraw.Draw(bmp)
    rng = np.random.default_rng(seed)

    if palette == "emerald":
        pal = [
            ((20, 75, 26), (56, 152, 42), (124, 212, 88)),
            ((30, 106, 34), (86, 188, 50), (146, 226, 102)),
            ((44, 138, 40), (126, 218, 60), (176, 240, 118)),
            ((24, 94, 32), (72, 174, 48), (136, 220, 94)),
        ]
        twig_c = (78, 54, 34, 255)
        twig_hi = (118, 86, 56, 255)
    else:
        pal = [
            ((142, 52, 22), (218, 98, 40), (246, 176, 96)),
            ((168, 68, 26), (234, 128, 48), (252, 198, 112)),
            ((192, 88, 32), (244, 162, 62), (255, 214, 130)),
            ((126, 46, 20), (196, 86, 36), (236, 158, 84)),
        ]
        twig_c = (86, 56, 36, 255)
        twig_hi = (128, 92, 62, 255)

    main_stem = [(512, 986), (506, 820), (518, 640), (504, 430), (514, 210)]
    branches = [
        [(508, 790), (360, 680), (215, 580)],
        [(512, 740), (670, 630), (810, 535)],
        [(514, 560), (335, 425), (185, 315)],
        [(510, 520), (685, 385), (835, 275)],
        [(508, 350), (370, 225), (275, 130)],
        [(510, 330), (648, 210), (745, 120)],
    ]

    leaves = []
    for br in branches:
        p0, p1, p2 = br
        for u in (0.35, 0.68, 0.96):
            if u < 0.5:
                t = u * 2.0
                x = p0[0] + (p1[0] - p0[0]) * t
                y = p0[1] + (p1[1] - p0[1]) * t
                ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
            else:
                t = (u - 0.5) * 2.0
                x = p1[0] + (p2[0] - p1[0]) * t
                y = p1[1] + (p2[1] - p1[1]) * t
                ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
            if u < 0.90:
                for side in (-1.0, 1.0):
                    a = ang + side * rng.uniform(0.55, 0.92)
                    L = rng.uniform(135, 195) * (1.0 - 0.16 * u)
                    leaves.append((0 if side < 0 else 1, x, y, a, L, L * rng.uniform(0.42, 0.54), rng.uniform(-0.10, 0.10)))
            else:
                L = rng.uniform(145, 185)
                leaves.append((2, x, y, ang + rng.uniform(-0.18, 0.18), L, L * rng.uniform(0.42, 0.52), rng.uniform(-0.08, 0.08)))

    for y_pos, side, L in (
        (850, -1, 170), (830, 1, 165), (675, -1, 185), (655, 1, 180),
        (465, -1, 175), (445, 1, 175), (275, -1, 155), (260, 1, 155),
    ):
        a = -math.pi * 0.5 + side * rng.uniform(0.62, 1.05)
        leaves.append((1, 512 + side * 6, y_pos, a, L, L * 0.48, side * 0.06))
    for da, L in ((-0.42, 150), (0.0, 170), (0.42, 150)):
        leaves.append((2, 512, 210, -math.pi * 0.5 + da, L, L * 0.46, 0.0))

    for layer, x, y, a, L, W_l, crv in leaves:
        if layer == 0:
            c0, c1, cv = pal[int(rng.integers(0, 2))]
            _draw_leaf_polygon(dc, db, x, y, a, L, W_l, c0, c1, cv, serrate=True, flip_curve=crv)

    dc.line(main_stem, fill=twig_c, width=18, joint="curve")
    dc.line([(p[0] + 3, p[1]) for p in main_stem], fill=twig_hi, width=6, joint="curve")
    db.line(main_stem, fill=210, width=18, joint="curve")
    for br in branches:
        dc.line(br, fill=twig_c, width=11, joint="curve")
        dc.line([(p[0] + 2, p[1] - 2) for p in br], fill=twig_hi, width=4, joint="curve")
        db.line(br, fill=190, width=11, joint="curve")

    for layer, x, y, a, L, W_l, crv in leaves:
        if layer >= 1:
            idx = int(rng.integers(1, len(pal))) if layer == 1 else 2
            c0, c1, cv = pal[idx]
            _draw_leaf_polygon(dc, db, x, y, a, L, W_l, c0, c1, cv, serrate=True, flip_curve=crv)

    bmp_f = bmp.filter(ImageFilter.GaussianBlur(radius=1.2))
    out_img = _save_rgba(img, out_name, bleed=True)
    if bump_name:
        _save_gray(np.array(bmp_f, dtype=np.float32) / 255.0, bump_name)
    return out_img


def make_monstera():
    """Daun Monstera tropis 1024x1024 dengan celah fenestrasi asli & tulang rusuk tajam."""
    W, H = 1024, 1024
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u = (950.0 - yy) / 890.0
    v = (xx - 512.0) / 420.0
    u_cl = np.clip(u, 0.0, 1.0)
    # Siluet hati membulat khas Monstera deliciosa (bukan segitiga tajam)
    half_w = (np.maximum(0.0, np.sin(np.pi * (u_cl ** 0.58))) ** 0.78) * (1.0 + 0.14 * np.exp(-((u_cl - 0.30) / 0.24) ** 2))
    inside = (u > 0.02) & (u < 1.0) & (np.abs(v) < half_w)

    slit_mask = np.zeros_like(inside)
    for us, ang_k, depth_k, w_k in (
        (0.24, 0.26, 0.36, 0.026),
        (0.41, 0.30, 0.28, 0.028),
        (0.58, 0.34, 0.24, 0.028),
        (0.74, 0.36, 0.22, 0.025),
        (0.87, 0.34, 0.34, 0.020),
    ):
        for side in (-1.0, 1.0):
            u_off = us + (0.028 if side > 0 else 0.0)
            av = v * side
            dist = np.abs((u - u_off) - ang_k * (av - depth_k))
            in_slit = (av > depth_k) & (dist < w_k * (0.65 + 0.85 * av))
            tip_d = np.sqrt(((av - depth_k) * 1.1) ** 2 + ((u - u_off) * 1.4) ** 2)
            slit_mask |= in_slit | (tip_d < w_k * 1.05)

    leaf = inside & (~slit_mask)
    stem = (yy >= 880) & (yy <= 1010) & (np.abs(xx - 512.0) < 16.0)
    mask = leaf | stem

    av_abs = np.abs(v)
    rib_phase = (u - 0.30 * av_abs) * 10.5 * np.pi
    ribs = np.exp(-((np.sin(rib_phase)) ** 2) / 0.05) * (av_abs > 0.04) * (av_abs < half_w * 0.95)
    midrib_w = 0.042 * (1.0 - 0.72 * u_cl) + 0.006
    midrib_f = np.exp(-((av_abs / np.maximum(0.005, midrib_w)) ** 2)) * np.clip((u + 0.05) * 8.0, 0, 1) * np.clip((0.98 - u) * 15.0, 0, 1)

    t_edge = np.clip(av_abs / np.maximum(0.08, half_w), 0.0, 1.0)
    mix_hi = np.clip(0.32 * t_edge + 0.48 * u_cl, 0.0, 1.0)
    lobe_shade = 0.90 + 0.14 * np.cos(rib_phase * 2.0)

    r = (24 * (1 - mix_hi) + 108 * mix_hi) * lobe_shade
    g = (100 * (1 - mix_hi) + 216 * mix_hi) * lobe_shade
    b = (34 * (1 - mix_hi) + 64 * mix_hi) * lobe_shade
    vein_boost = np.clip(midrib_f * 0.85 + ribs * 0.42, 0.0, 1.0)
    r = r * (1 - vein_boost) + 168 * vein_boost
    g = g * (1 - vein_boost) + 236 * vein_boost
    b = b * (1 - vein_boost) + 98 * vein_boost
    r = np.where(stem & (~leaf), 64, r)
    g = np.where(stem & (~leaf), 132, g)
    b = np.where(stem & (~leaf), 44, b)

    bump = np.clip(0.46 + 0.12 * np.cos(rib_phase * 2.0) + 0.36 * midrib_f + 0.20 * ribs, 0.0, 1.0) * mask.astype(np.float32)

    rgba = np.zeros((H, W, 4), dtype=np.uint8)
    rgba[..., 0] = np.clip(r, 0, 255).astype(np.uint8)
    rgba[..., 1] = np.clip(g, 0, 255).astype(np.uint8)
    rgba[..., 2] = np.clip(b, 0, 255).astype(np.uint8)
    rgba[..., 3] = np.array(Image.fromarray((mask.astype(np.uint8) * 255), "L").filter(ImageFilter.GaussianBlur(radius=0.8)))
    out = _save_rgba(Image.fromarray(rgba, "RGBA"), "daun_monstera.png", bleed=True)
    _save_gray(np.array(Image.fromarray((bump * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(radius=1.0)), dtype=np.float32) / 255.0, "daun_monstera_bump.png")
    return out


def make_pakis():
    """Pelepah pakis tropis 1024x1024 dengan tangkai tengah & 34 pasang anak daun bergerigi halus."""
    W, H = 1024, 1024
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bmp = Image.new("L", (W, H), 0)
    dc = ImageDraw.Draw(img, "RGBA")
    db = ImageDraw.Draw(bmp)

    def rachis(u):
        return 512.0 + 18.0 * math.sin(u * math.pi * 1.15), 1002.0 - u * 955.0

    pts_r = [rachis(i / 40.0) for i in range(41)]
    n_pairs = 34
    for i in range(n_pairs):
        u = 0.08 + (i / (n_pairs - 1)) * 0.89
        rx, ry = rachis(u)
        env = math.sin(math.pi * (u ** 0.78)) * (1.0 - 0.14 * u)
        L = max(24.0, 355.0 * env)
        w_p = max(12.0, L * 0.21)
        c_base = (int(28 + 30 * u), int(106 + 68 * u), int(34 + 22 * u))
        c_tip = (int(88 + 64 * u), int(196 + 44 * u), int(58 + 30 * u))
        c_vein = (int(134 + 52 * u), int(226 + 24 * u), int(86 + 30 * u))
        for side in (-1.0, 1.0):
            ang = (-math.pi * 0.5) + side * (1.26 - 0.42 * u)
            _draw_leaf_polygon(dc, db, rx, ry, ang, L, w_p, c_base, c_tip, c_vein, serrate=True, flip_curve=side * 0.08)

    tx, ty = rachis(0.975)
    _draw_leaf_polygon(dc, db, tx, ty, -math.pi * 0.5, 48, 16, (58, 174, 54), (152, 238, 88), (186, 248, 118))

    for i in range(len(pts_r) - 1):
        u = i / len(pts_r)
        w_st = max(3, int(13 * (1.0 - 0.78 * u)))
        dc.line([pts_r[i], pts_r[i + 1]], fill=(54, 112, 36, 255), width=w_st)
        dc.line([(pts_r[i][0] + 1, pts_r[i][1]), (pts_r[i + 1][0] + 1, pts_r[i + 1][1])], fill=(122, 188, 66, 220), width=max(1, w_st // 3))
        db.line([pts_r[i], pts_r[i + 1]], fill=235, width=w_st)

    out = _save_rgba(img, "daun_pakis.png", bleed=True)
    _save_gray(np.array(bmp.filter(ImageFilter.GaussianBlur(radius=1.0)), dtype=np.float32) / 255.0, "daun_pakis_bump.png")
    return out


def make_rumput():
    """42 bilah rumput ramping melengkung + 6 bunga liar mikro (1024x1024)."""
    W, H = 1024, 1024
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(img, "RGBA")
    rng = np.random.default_rng(303)

    for i in range(42):
        bx = 70 + (i / 41.0) * 884 + rng.uniform(-18, 18)
        by = 1018.0
        h_b = rng.uniform(360, 880)
        lean = rng.uniform(-220, 220)
        w0 = rng.uniform(18, 34)
        g_shift = rng.uniform(0.0, 1.0)
        c_bot = (int(22 + 12 * g_shift), int(78 + 20 * g_shift), int(26 + 8 * g_shift))
        c_top = (int(82 + 64 * g_shift), int(192 + 44 * g_shift), int(50 + 26 * g_shift))
        left_p, right_p = [], []
        segs = 14
        for s in range(segs + 1):
            u = s / segs
            cx = bx + lean * (u ** 1.65)
            cy = by - h_b * u
            hw = w0 * 0.5 * ((1.0 - u) ** 0.85)
            left_p.append((cx - hw, cy))
            right_p.append((cx + hw, cy))
        # Gradasi mulus per segmen dari akar gelap ke pucuk cerah (nol batas patah!)
        for s in range(segs):
            u_m = (s + 0.5) / segs
            col_s = (
                int(c_bot[0] * (1 - u_m) + c_top[0] * u_m),
                int(c_bot[1] * (1 - u_m) + c_top[1] * u_m),
                int(c_bot[2] * (1 - u_m) + c_top[2] * u_m),
                255,
            )
            dc.polygon([left_p[s], right_p[s], right_p[s + 1], left_p[s + 1]], fill=col_s)
        mid = [((a[0] + b[0]) * 0.5, a[1]) for a, b in zip(left_p, right_p)]
        dc.line(mid, fill=(min(255, c_top[0] + 30), min(255, c_top[1] + 22), min(255, c_top[2] + 20), 145), width=2)

    for fx, fy, r_fl, col_p in (
        (235, 760, 22, (255, 250, 232, 255)),
        (395, 690, 20, (255, 228, 92, 255)),
        (545, 745, 24, (255, 252, 240, 255)),
        (710, 680, 19, (255, 214, 78, 255)),
        (825, 775, 21, (255, 248, 235, 255)),
        (310, 845, 18, (255, 234, 112, 255)),
    ):
        dc.line([(fx, 1010), (fx + rng.uniform(-16, 16), fy)], fill=(42, 116, 36, 255), width=5)
        for p_i in range(5):
            pa = p_i * (2.0 * math.pi / 5.0)
            px = fx + math.cos(pa) * r_fl * 0.65
            py = fy + math.sin(pa) * r_fl * 0.65
            dc.ellipse([px - r_fl * 0.48, py - r_fl * 0.48, px + r_fl * 0.48, py + r_fl * 0.48], fill=col_p, outline=(190, 175, 130, 180), width=2)
        dc.ellipse([fx - r_fl * 0.32, fy - r_fl * 0.32, fx + r_fl * 0.32, fy + r_fl * 0.32], fill=(242, 168, 36, 255))

    return _save_rgba(img, "rumput_halus.png", bleed=True)


def make_sulur():
    """Sulur gantung liana 512x1024 dengan batang kayu melilit & 26 daun ivy berbentuk hati berurat."""
    W, H = 512, 1024
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bmp = Image.new("L", (W, H), 0)
    dc = ImageDraw.Draw(img, "RGBA")
    db = ImageDraw.Draw(bmp)
    rng = np.random.default_rng(404)

    pts = [(256.0 + 34.0 * math.sin(i * 0.24), i * (H / 48.0)) for i in range(49)]
    for k in range(26):
        u = 0.04 + (k / 25.0) * 0.91
        sx, sy = pts[min(48, int(u * 48))]
        side = -1.0 if k % 2 == 0 else 1.0
        ang = math.pi * 0.5 + side * rng.uniform(0.52, 1.05)
        L = rng.uniform(86, 132) * (1.0 - 0.18 * u)
        W_l = L * rng.uniform(0.68, 0.84)
        c0 = (int(26 + 22 * (k % 3) * 0.4), int(96 + 26 * (k % 3) * 0.5), int(34 + 12 * (k % 3) * 0.4))
        c1 = (int(78 + 38 * (k % 2)), int(186 + 32 * (k % 2)), int(56 + 18 * (k % 2)))
        px = sx + math.cos(ang) * 20
        py = sy + math.sin(ang) * 20
        dc.line([(sx, sy), (px, py)], fill=(72, 54, 34, 255), width=5)
        _draw_leaf_polygon(dc, db, px, py, ang, L, W_l, c0, c1, (156, 232, 108), serrate=False, flip_curve=side * 0.08)

    dc.line(pts, fill=(84, 60, 38, 255), width=11, joint="curve")
    dc.line([(p[0] + 2, p[1]) for p in pts], fill=(124, 94, 64, 255), width=4, joint="curve")
    db.line(pts, fill=215, width=11, joint="curve")

    out = _save_rgba(img, "sulur_gantung.png", bleed=True)
    _save_gray(np.array(bmp.filter(ImageFilter.GaussianBlur(radius=1.0)), dtype=np.float32) / 255.0, "sulur_gantung_bump.png")
    return out


def make_daun_gugur_atlas():
    """Atlas 2x2 (1024x1024) 4 helai daun gugur realistis berurat tajam."""
    W, H = 1024, 1024
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(img, "RGBA")
    specs = [
        (256, 470, (148, 86, 36), (192, 126, 54), (218, 162, 92), -0.08),
        (768, 470, (182, 124, 42), (222, 174, 72), (242, 204, 118), 0.09),
        (256, 980, (86, 54, 28), (124, 80, 42), (154, 112, 64), 0.06),
        (768, 980, (62, 114, 36), (118, 176, 54), (168, 214, 92), -0.07),
    ]
    for cx, cy, c0, c1, cv, crv in specs:
        dc.line([(cx, cy + 28), (cx, cy - 16)], fill=(76, 48, 26, 255), width=10)
        _draw_leaf_polygon(dc, None, cx, cy - 10, -math.pi * 0.5, 420, 240, c0, c1, cv, serrate=True, flip_curve=crv)
    return _save_rgba(img, "daun_gugur_atlas.png", bleed=True)


def make_kulit_kayu():
    """Kulit kayu beralur dalam 1024x1024 100% SEAMLESS (periodik) + bump + lumut & lichen tipis."""
    W, H = 1024, 1024
    ridge_hi = _periodic_fbm(W, H, octaves=(7, 14, 28, 56), weights=(1.2, 0.85, 0.50, 0.25), stretch_x=0.82, stretch_y=0.075, seed=501)
    ridge_lo = _periodic_fbm(W, H, octaves=(4, 8, 16), weights=(1.0, 0.65, 0.35), stretch_x=0.90, stretch_y=0.18, seed=502)
    micro = _periodic_fbm(W, H, octaves=(32, 64, 128), weights=(0.55, 0.45, 0.30), seed=503)
    moss_n = _periodic_fbm(W, H, octaves=(4, 8, 16), weights=(1.0, 0.6, 0.3), seed=504)
    lichen_n = _periodic_fbm(W, H, octaves=(6, 12, 24), weights=(0.8, 0.7, 0.4), seed=505)

    cracks = 1.0 - np.abs(2.0 * ridge_hi - 1.0)
    cracks = np.clip((cracks - 0.26) / 0.74, 0.0, 1.0) ** 1.85
    height = np.clip(0.68 * cracks + 0.22 * ridge_lo + 0.10 * micro, 0.0, 1.0)

    # Kontras alur kayu lebih tegas: retakan #1C140F -> mid #4E3E31 -> pelat #84725F
    r = 28 + 50 * np.clip(height * 1.25, 0, 1) + 54 * np.clip((height - 0.52) * 2.1, 0, 1)
    g = 20 + 42 * np.clip(height * 1.25, 0, 1) + 52 * np.clip((height - 0.52) * 2.1, 0, 1)
    b = 15 + 34 * np.clip(height * 1.25, 0, 1) + 46 * np.clip((height - 0.52) * 2.1, 0, 1)

    lich = np.clip((lichen_n - 0.72) / 0.18, 0.0, 1.0) * np.clip((height - 0.45) * 2.0, 0, 1) * 0.55
    r = r * (1 - lich) + 126 * lich
    g = g * (1 - lich) + 138 * lich
    b = b * (1 - lich) + 122 * lich

    moss = np.clip((moss_n - 0.66) / 0.20, 0.0, 1.0) * 0.62
    r = r * (1 - moss) + 46 * moss
    g = g * (1 - moss) + 104 * moss
    b = b * (1 - moss) + 38 * moss

    img = Image.fromarray(np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8), "RGB")
    p = os.path.join(OUT, "kulit_kayu.png")
    img.save(p, "PNG")
    print(f"TEX_OK {p} ({W}x{H})")
    _save_gray(height, "kulit_kayu_bump.png")
    return img


def make_tanah_hutan():
    """Tanah hutan tropis 1024x1024 100% SEAMLESS (periodik, NOL mirror seam!) + bump + roughness genangan."""
    W, H = 1024, 1024
    base_n = _periodic_fbm(W, H, octaves=(3, 6, 12, 24), weights=(1.0, 0.75, 0.5, 0.3), seed=601)
    fine_n = _periodic_fbm(W, H, octaves=(24, 48, 96, 160), weights=(0.8, 0.7, 0.55, 0.4), seed=602)
    moss_n = _periodic_fbm(W, H, octaves=(4, 8, 16, 32), weights=(1.0, 0.7, 0.45, 0.25), seed=603)
    pud_n = _periodic_fbm(W, H, octaves=(2, 4, 8), weights=(1.0, 0.55, 0.25), seed=604)

    t1 = np.clip(base_n * 0.7 + fine_n * 0.3, 0.0, 1.0)
    r = 52 + 65 * t1
    g = 36 + 52 * t1
    b = 24 + 35 * t1

    moss = np.clip((moss_n - 0.62) / 0.22, 0.0, 1.0) * 0.72
    r = r * (1 - moss) + 46 * moss
    g = g * (1 - moss) + 102 * moss
    b = b * (1 - moss) + 36 * moss

    puddle = np.clip((pud_n - 0.65) / 0.14, 0.0, 1.0)
    wet_dark = 1.0 - 0.46 * puddle
    r *= wet_dark
    g *= wet_dark
    b *= wet_dark

    img = Image.fromarray(np.stack([np.clip(r, 0, 255), np.clip(g, 0, 255), np.clip(b, 0, 255)], axis=-1).astype(np.uint8), "RGB")
    bmp_img = Image.fromarray((np.clip(0.55 * base_n + 0.45 * fine_n, 0.0, 1.0) * 255).astype(np.uint8), "L")
    dc = ImageDraw.Draw(img)
    db = ImageDraw.Draw(bmp_img)
    rng = np.random.default_rng(609)

    def wrap_draw(fn):
        for ox in (-W, 0, W):
            for oy in (-H, 0, H):
                fn(ox, oy)

    for _ in range(240):
        px, py = float(rng.uniform(0, W)), float(rng.uniform(0, H))
        rx, ry = float(rng.uniform(2.5, 7.5)), float(rng.uniform(2.0, 6.0))
        v = int(rng.integers(78, 138))
        col = (v, int(v * 0.92), int(v * 0.80))
        wrap_draw(lambda ox, oy: dc.ellipse([px + ox - rx, py + oy - ry, px + ox + rx, py + oy + ry], fill=col))
        wrap_draw(lambda ox, oy: db.ellipse([px + ox - rx, py + oy - ry, px + ox + rx, py + oy + ry], fill=215))

    for _ in range(85):
        px, py = float(rng.uniform(0, W)), float(rng.uniform(0, H))
        ang, L = float(rng.uniform(0, 2.0 * math.pi)), float(rng.uniform(18, 48))
        x2, y2 = px + math.cos(ang) * L, py + math.sin(ang) * L
        col = (int(rng.integers(72, 118)), int(rng.integers(48, 78)), int(rng.integers(26, 46)))
        wt = int(rng.integers(2, 5))
        wrap_draw(lambda ox, oy: dc.line([(px + ox, py + oy), (x2 + ox, y2 + oy)], fill=col, width=wt))
        wrap_draw(lambda ox, oy: db.line([(px + ox, py + oy), (x2 + ox, y2 + oy)], fill=195, width=wt))

    bump_final = np.array(bmp_img, dtype=np.float32) / 255.0
    bump_final = bump_final * (1.0 - 0.92 * puddle) + 0.50 * (0.92 * puddle)
    rough = np.clip((0.88 - 0.14 * moss) * (1.0 - puddle) + 0.05 * puddle, 0.04, 0.95)

    p = os.path.join(OUT, "tanah_hutan_hd.png")
    img.save(p, "PNG")
    print(f"TEX_OK {p} ({W}x{H})")
    _save_gray(bump_final, "tanah_hutan_hd_bump.png")
    _save_gray(rough, "tanah_hutan_hd_rough.png")
    return img


def make_kapsul_hazard():
    """Strip hazard kuning-hitam industri 1024x256 seamless horizontal dengan paku keling & lis baja."""
    W, H = 1024, 256
    yy, xx = np.mgrid[0:H, 0:W]
    phase = ((xx + yy) % 128) < 64
    rgb = np.zeros((H, W, 3), dtype=np.uint8)
    rgb[phase] = (244, 190, 42)
    rgb[~phase] = (28, 34, 42)
    rng = np.random.default_rng(707)
    rgb = np.clip(rgb.astype(np.float32) + rng.normal(0.0, 5.5, (H, W, 1)), 0, 255).astype(np.uint8)
    img = Image.fromarray(rgb, "RGB")
    dc = ImageDraw.Draw(img)
    dc.rectangle([0, 0, W, 24], fill=(42, 50, 62))
    dc.rectangle([0, H - 24, W, H], fill=(42, 50, 62))
    dc.line([(0, 24), (W, 24)], fill=(170, 184, 198), width=3)
    dc.line([(0, H - 25), (W, H - 25)], fill=(18, 22, 28), width=3)
    for rx in range(32, W, 64):
        for ry in (12, H - 12):
            dc.ellipse([rx - 6, ry - 6, rx + 6, ry + 6], fill=(168, 180, 192), outline=(22, 26, 32), width=2)
    p = os.path.join(OUT, "kapsul_hazard_hd.png")
    img.save(p, "PNG")
    print(f"TEX_OK {p} ({W}x{H})")
    return img


def make_qa_sheet(items):
    """Contact sheet 5x2 untuk inspeksi visual cepat semua tekstur HD."""
    TW, TH = 340, 340
    cols = 5
    rows = 2
    sheet = Image.new("RGB", (TW * cols, TH * rows), (76, 128, 178))
    ds = ImageDraw.Draw(sheet)
    for idx, (label, img) in enumerate(items[:cols * rows]):
        gx, gy = (idx % cols) * TW, (idx // cols) * TH
        for cy in range(0, TH, 24):
            for cx in range(0, TW, 24):
                c = (158, 206, 244) if ((cx // 24 + cy // 24) % 2 == 0) else (136, 188, 232)
                ds.rectangle([gx + cx, gy + cy, gx + cx + 23, gy + cy + 23], fill=c)
        thumb = img.copy()
        thumb.thumbnail((TW - 16, TH - 44), Image.Resampling.LANCZOS)
        ox = gx + (TW - thumb.size[0]) // 2
        oy = gy + 36 + (TH - 44 - thumb.size[1]) // 2
        if thumb.mode == "RGBA":
            sheet.paste(thumb, (ox, oy), thumb.split()[3])
        else:
            sheet.paste(thumb, (ox, oy))
        ds.rectangle([gx, gy, gx + TW - 1, gy + 30], fill=(22, 28, 36))
        ds.text((gx + 10, gy + 8), label, fill=(246, 250, 255))
    out_p = os.path.join(OUT, "_qa_botani_sheet.png")
    sheet.save(out_p, "PNG")
    print(f"QA_SHEET_OK {out_p}")


def main():
    t_kan = make_sprig_kanopi("emerald", "sprig_kanopi.png", "sprig_kanopi_bump.png", seed=101)
    t_ket = make_sprig_kanopi("ketapang", "sprig_ketapang.png", None, seed=102)
    t_mon = make_monstera()
    t_pak = make_pakis()
    t_rum = make_rumput()
    t_sul = make_sulur()
    t_gug = make_daun_gugur_atlas()
    t_ky = make_kulit_kayu()
    t_tn = make_tanah_hutan()
    t_hz = make_kapsul_hazard()
    make_qa_sheet([
        ("1. sprig_kanopi (30 daun)", t_kan),
        ("2. sprig_ketapang (aksen)", t_ket),
        ("3. daun_monstera (fenestrasi)", t_mon),
        ("4. daun_pakis (34 pasang)", t_pak),
        ("5. rumput_halus + bunga", t_rum),
        ("6. sulur_gantung (ivy)", t_sul),
        ("7. daun_gugur_atlas (4x)", t_gug),
        ("8. kulit_kayu (seamless)", t_ky),
        ("9. tanah_hutan (seamless)", t_tn),
        ("10. kapsul_hazard_hd", t_hz),
    ])


if __name__ == "__main__":
    main()

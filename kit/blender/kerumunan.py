"""Orang banyak dan drone: kerumunan yang melompat, dan ratusan titik cahaya yang menyusun tulisan. Dari malam-tahun-baru.

    from kerumunan import Massa, Drone
    M = Massa(); M.tata(kam, k, T0, T1, S); ...; M.perbarui(v, sorak)      # sorak 0 = menonton, 1 = melompat
"""
from tempat import *


class Massa:
    """Kerumunan ringan: patung yang memantul dan bergoyang dengan irama berbeda. sorak 0 = menonton, 1 = melompat."""

    def __init__(s, depan=12, belakang=8, kosongkan=1.05, benih=7):
        rn = random.Random(benih); s.G, J = [], {}
        for nm in ("kantor", "ibu", "anak", "pedagang", "gadis", "kakek", "pelari", "ibu2"):
            for q, pose in enumerate((dict(), dict(kiri=V((.30, -.12, 1.28)), kanan=V((-.30, -.14, 1.30))), dict(kanan=V((-.18, -.30, 1.16))))): o = warga(f"{nm}-{q}"); o.lentur = .92; o.atur((0, 0, 0), 0, kepala=(-15, 0, 0), wajah="tawa", lirik=(0, .6), **pose); J[nm, q] = beku(o)
        K = list(J)
        for sisi, baris in ((1, depan), (-1, belakang)):
            for b in range(baris):
                for i in range(-8, 9):
                    x, y = i * .92 + rn.uniform(-.2, .2) + (.46 if b % 2 else 0), sisi * (1.40 + b * 1.02) + rn.uniform(-.18, .18)
                    if b == 0 and abs(x) < kosongkan: continue
                    n = rn.choice(K); M = T((x, y, 0)) @ R(180 + rn.uniform(-14, 14), "Z") @ Matrix.Scale(rn.uniform(.92, 1.06) * (.78 if n[0] == "anak" else 1), 4); s.G.append((patung(J[n], M, f"warga_{n[0]}"), M, rn.uniform(0, 6.28), rn.uniform(.85, 1.15), b))
        s.J = J

    def perbarui(s, v, sorak=0.0):
        for g, M, f, l, b in s.G: h = sorak * .13 * abs(math.sin(v * 5.2 * l + f)) ** 1.3 + .008 * math.sin(v * 1.6 * l + f); g.matrix_world = T((0, 0, max(0, h))) @ M @ R((1.6 + 2.4 * sorak) * math.sin(v * 2.1 * l + f), "Y")

    def tata(s, kam, k, T0, T1, S, tokoh=V((0, 0, 1.0))):
        """Per potongan kamera, sembunyikan warga yang menghalangi pandangan ke tokoh. Tetap sepanjang potongan, jadi tidak ada yang muncul mendadak."""
        s.H, s.t, s.kini = [], [q[0] for q in S], None
        for i, q in enumerate(S):
            a, z, hs = q[0], S[i + 1][0] if i + 1 < len(S) else T1, set()
            for u in (0, .25, .5, .75, .999):
                kam(a + (z - a) * u); c = k.o.matrix_world.translation.copy(); d = tokoh - c
                for n, (g, M, f, l, b) in enumerate(s.G):
                    p = M.translation
                    if c.y > .5 and c.z < 3 and p.y > .3: hs.add(n); continue
                    if (p.xy - c.xy).length < 1.35 and c.z < 3.3: hs.add(n); continue
                    w = (V((p.x, p.y)) - c.xy).dot(d.xy) / max(1e-6, d.xy.length_squared)
                    if 0 < w < .97 and (c.xy + d.xy * w - p.xy).length < .85 and c.z + d.z * w < 1.85: hs.add(n)
            s.H.append(hs)

    def buka(s, v):
        i = max(j for j, t in enumerate(s.t) if t <= v + 1e-6 or j == 0)
        if i != s.kini:
            s.kini = i
            for n, (g, *_) in enumerate(s.G):
                for c in g.children: c.hide_render = n in s.H[i]


class Drone:
    """Ratusan titik cahaya yang naik lalu menyusun angka atau tulisan pendek."""

    def __init__(s, isi="2027", n=430, pusat=(0, 34, 23), lebar=21, benih=2):
        g = np.random.default_rng(benih); c = bpy.data.curves.new("a", "FONT"); c.body, c.align_x, c.align_y, c.font = isi, "CENTER", "CENTER", bpy.data.fonts.load(HURUF, check_existing=True); t = taut(bpy.data.objects.new("a", c)); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
        X = np.array([v.co for v in me.vertices]); TR = [tuple(p.vertices) for p in me.polygons]; A = np.array([abs(np.cross(X[t_[1]] - X[t_[0]], X[t_[2]] - X[t_[0]])[2]) if len(t_) >= 3 else 0 for t_ in TR]); Q = []
        while len(Q) < n * 14: i = g.choice(len(TR), 400, p=A / A.sum()); a, b = np.sqrt(g.uniform(size=400)), g.uniform(size=400); T3 = np.array([[X[k] for k in TR[j][:3]] for j in i]); Q += list((1 - a)[:, None] * T3[:, 0] + (a * (1 - b))[:, None] * T3[:, 1] + (a * b)[:, None] * T3[:, 2])
        Q = np.array(Q)[:, :2]; pilih = [0]; d = ((Q - Q[0]) ** 2).sum(1)
        for _ in range(n - 1): j = int(d.argmax()); pilih.append(j); d = np.minimum(d, ((Q - Q[j]) ** 2).sum(1))            # sebaran merata di dalam angka
        Q = Q[pilih]; k = lebar / (Q[:, 0].max() - Q[:, 0].min()); s.b = np.stack([Q[:, 0] * k, 0 * Q[:, 0], Q[:, 1] * k], -1) + np.array(pusat); s.dg = np.clip(((Q[:, 0] - Q[:, 0].min()) / (np.ptp(Q[:, 0]) + 1e-6) * 4).astype(int), 0, 3)
        kol = int(math.sqrt(n * 2.2)); i = np.arange(n); s.a = np.stack([(i % kol - kol / 2) * .55, 24 + (i // kol) * .55 + 0 * i, 0 * i + 2.0], -1).astype(float); u = np.argsort(s.b[:, 0] + g.normal(0, 3, n)); v = np.argsort(s.a[:, 0] + g.normal(0, .5, n)); q = np.empty_like(s.a); q[u] = s.a[v]; s.a = q; s.f = g.uniform(0, 1, n); s.n = n
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); s.V = np.array([w.co for w in bm.verts]); F_ = [tuple(w.index for w in f.verts) for f in bm.faces]; bm.free(); m = len(s.V); me = bpy.data.meshes.new("drone"); me.from_pydata(np.zeros((n * m, 3)).tolist(), [], [tuple(x + i * m for x in f) for i in range(n) for f in F_]); me.materials.append(bahan_kilau()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); s.o = taut(bpy.data.objects.new("drone", me)); s.o.visible_shadow = False

    def perbarui(s, v, naik, jadi, nyala_, kuat=1.0):
        """naik: detik mulai naik; jadi: detik angka terbentuk; nyala_: detik warna emas menyala."""
        u = np.clip((v - naik - .9 * s.f) / (jadi - naik - .9), 0, 1); u = u * u * (3 - 2 * u); tg = (s.a + s.b) / 2 + np.stack([3.0 * np.sin(s.f * 20), 0 * u, 3 + 2 * s.f], -1); P = ((1 - u) ** 2)[:, None] * s.a + (2 * u * (1 - u))[:, None] * tg + (u ** 2)[:, None] * s.b; P += np.stack([np.sin(v * 1.3 + s.f * 40), np.cos(v * 1.1 + s.f * 30), np.sin(v * 1.7 + s.f * 50)], -1) * .05
        e = max(0, min(1, (v - nyala_) / .5)); gl = np.clip((v - nyala_ - .26 * s.dg) / .16, 0, 1) if v > nyala_ else np.zeros(s.n); put, em, bir = np.array(hx("#DDEBFF")), np.array(hx("#FFC02E")), np.array(hx("#7CC4FF")); C = (bir[None] * (1 - u)[:, None] + put[None] * u[:, None]) * (1 - gl)[:, None] + em[None] * gl[:, None]; pl = 1 + .8 * np.exp(-((v - nyala_ - .26 * s.dg - .10) / .14) ** 2); h = np.clip((v - naik + .3 - .3 * s.f) / .3, 0, 1); r = (.115 + .055 * gl) * h * kuat
        s.o.data.vertices.foreach_set("co", (P[:, None] + s.V[None] * r[:, None, None]).astype(np.float32).ravel()); C = np.concatenate([C * (3.6 * pl * (.85 + .15 * np.sin(v * 12 + s.f * 60)))[:, None], np.ones((s.n, 1))], 1); s.o.data.color_attributes["warna"].data.foreach_set("color", np.repeat(C, len(s.V), 0).astype(np.float32).ravel()); s.o.data.update()

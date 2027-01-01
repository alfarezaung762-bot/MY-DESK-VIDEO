"""Tiga ubin motif batik klasik (parang, mega mendung, kawung), digambar dengan rumus sendiri. Ubinnya menyambung ke segala arah."""
import os
import numpy as np
from PIL import Image
N = 1024; D = os.path.dirname(os.path.abspath(__file__)); K = 2; y, x = (np.mgrid[0:N * K, 0:N * K] + .5) / (N * K); H = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], float)
def simpan(nm, dasar, lapis):
    g = np.broadcast_to(H(dasar), (N * K, N * K, 3)).copy()
    for m, w in lapis: g[m] = H(w)
    Image.fromarray(g.clip(0, 255).astype("uint8")).resize((N, N), Image.LANCZOS).save(os.path.join(D, nm + ".png"))
fr = lambda a: a - np.floor(a)
# parang: pita miring berisi lidah berbentuk S, dipisah garis mlinjon
s = fr(2 * (x + y)); t = 5 * (x - y); u = np.clip((s - .12) / .80, 0, 1); lk = .30 * np.sin(2 * np.pi * u) + .25 * u; d = np.abs(fr(t + lk) - .5); lb = .40 * np.clip(np.sin(np.pi * u), 0, 1) ** .55; dl = (s > .12) & (s < .92); ml = np.abs(fr(s + .48) - .5) / .060 + np.abs(fr(2 * t) - .5) / .42 < 1; gr = (np.abs(fr(s + .48) - .5) > .066) & (np.abs(fr(s + .48) - .5) < .088)
simpan("parang", "#3B1F12", [(gr, "#F3E3BF"), (ml, "#F3E3BF"), (dl & (d < lb), "#F3E3BF"), (dl & (d < lb - .11), "#B8712F"), (dl & (d < lb - .22), "#5A2F18")])
# mega mendung: awan bertumpuk dengan gradasi berlapis
def awan(cx, cy, k, cermin=1):
    f = np.full(x.shape, 9.0)
    for a, b, r in ((-.21, .02, .062), (-.12, -.035, .085), (0, -.055, .110), (.12, -.025, .085), (.21, .025, .060), (0, .035, .085), (-.10, .030, .060), (.10, .035, .060)):
        dx, dy = np.abs(fr(x - cx - cermin * a * k + .5) - .5), np.abs(fr(y - cy - b * k + .5) - .5); f = np.minimum(f, np.hypot(dx, dy) - r * k)
    return f
f = np.minimum(np.minimum(awan(.27, .22, 1.0), awan(.77, .72, 1.0, -1)), np.minimum(awan(.78, .22, .62), awan(.27, .72, .62, -1))); W = ("#FFF4DC", "#7E1220", "#A81C28", "#CC3530", "#E4604A", "#F2957A", "#FBCFB4", "#FFF4DC"); B = (.012, 0, -.014, -.028, -.042, -.056, -.070, -.084)
simpan("mega-mendung", "#5C0D1B", [(f < b, w) for b, w in zip(B, W)])
# kawung: empat biji lonjong mengelilingi titik
L = []; n = 4; a, b = fr(n * x) - .5, fr(n * y) - .5; p, q = (np.abs(a) + np.abs(b)) / np.sqrt(2), np.abs(np.abs(a) - np.abs(b)) / np.sqrt(2); e = ((p - .355) / .300) ** 2 + (q / .185) ** 2; r = np.hypot(a, b)
simpan("kawung", "#1E2A4A", [(e < 1, "#F4E6C4"), (e < .62, "#C98A34"), (e < .40, "#F4E6C4"), ((q < .020) & (np.abs(p - .355) < .13), "#1E2A4A"), (r < .050, "#F4E6C4"), (np.hypot(np.abs(a) - .5, np.abs(b)) < .038, "#C98A34"), (np.hypot(np.abs(a), np.abs(b) - .5) < .038, "#C98A34")])

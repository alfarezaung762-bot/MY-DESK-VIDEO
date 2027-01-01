# Peta bumi gaya kartun dari data Natural Earth (domain publik) untuk bola dunia di adegan fakta.
import json, sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
d = json.load(open(".agents/skills/vox/world.json", encoding="utf8")); W, H = 4096, 2048
P = lambda r: [((r[i] / 100 + 180) / 360 * W, (90 - r[i + 1] / 100) / 180 * H) for i in range(0, len(r) - 1, 2)]
m = Image.new("L", (W, H), 0); g = ImageDraw.Draw(m)
for r in d["land"]:
    if len(r) >= 6: g.polygon(P(r), fill=255)
for k in ("holes", "lakes"):
    for r in d.get(k, []):
        if len(r) >= 6: g.polygon(P(r), fill=0)
M = np.asarray(m, float) / 255; B = np.asarray(m.filter(ImageFilter.GaussianBlur(14)), float) / 255; lat = np.abs(np.linspace(90, -90, H))[:, None]
c = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], float); laut = c("#1E6FC4") * (1 - B[..., None]) + c("#4FB6E8") * B[..., None]
t = np.clip((lat - 12) / 20, 0, 1)[..., None] * np.clip((40 - lat) / 10, 0, 1)[..., None]; darat = c("#3FA24B") * (1 - t) + c("#C9B25E") * t; k = np.clip((lat - 60) / 10, 0, 1)[..., None]; darat = darat * (1 - k) + c("#F4F8FB") * k; darat = np.broadcast_to(darat, laut.shape)
Image.fromarray((laut * (1 - M[..., None]) + darat * M[..., None]).clip(0, 255).astype("uint8")).save(sys.argv[1], quality=92)

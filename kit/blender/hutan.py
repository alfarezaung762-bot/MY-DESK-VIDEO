"""Hutan pegunungan Jawa untuk 3D Real Setup 1: jalur setapak, cemara gunung, pohon rimbun, pakis, akar, batu, dan kabut.

Semua tumbuhan diam digabung menjadi beberapa jala besar (Tumpukan), bukan ratusan objek. Prosesor hampir tidak
bekerja tiap frame, jadi cocok juga untuk komputer awan yang prosesornya lambat. Yang bergerak hanya kabut, debu, dan daun dekat kamera.

    from hutan import *
    h = hutan(); KB = Kabut(); ...; KB.perbarui(v, mata)
Jalurnya memanjang ke +Y dan tengahnya di jalur_x(y). Permukaan jalur di z = 0.
"""
from salju import *
from cahaya import cahaya_hutan
from tokoh_bulat import Jala


def jalur_x(y): return .42 * math.sin(y * .17 + .2) * min(1, max(0, (y - 1.5) / 5)) if np.isscalar(y) else .42 * np.sin(y * .17 + .2) * np.clip((y - 1.5) / 5, 0, 1)
def _mulus(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)


def _riak(x, y, s=0.0):
    """Gundukan halus tanpa noise per titik, supaya cepat untuk ratusan ribu titik."""
    return .5 * np.sin(x * .83 + 1.7 * np.sin(y * .31 + s)) * np.cos(y * .57 + s) + .3 * np.sin(x * 1.9 + y * 1.3 + s) + .2 * np.cos(x * 3.1 - y * 2.3 + 2 * s)


def tinggi_tanah(x, y):
    """Tebing landai di kiri, lereng turun ke lembah di kanan."""
    d = x - jalur_x(y); k = _mulus(.62, 2.6, np.abs(d)); return k * (np.where(d < 0, .16 * np.abs(d) + .10, -.10 * np.abs(d) + .16) + .16 * _riak(x, y)) + (1 - k) * .012 * _riak(x * 4, y * 4)


# ------------------------------------------------------------ jala cepat
class Tumpukan:
    """Mengumpulkan segi empat berwarna dari banyak benda menjadi satu jala."""

    def __init__(s): s.v, s.c = [], []

    def tambah(s, P, C): s.v.append(np.asarray(P, np.float32).reshape(-1, 3)); s.c.append(np.asarray(C, np.float32).reshape(-1, 3))

    def taruh(s, bentuk, p, putar=0.0, k=1.0, gelap=1.0, miring=(0, 0)):
        P, C = bentuk; a, b = math.cos(putar), math.sin(putar); Q = P * k; Q = np.stack([Q[:, 0] * a - Q[:, 1] * b + Q[:, 2] * miring[0], Q[:, 0] * b + Q[:, 1] * a + Q[:, 2] * miring[1], Q[:, 2]], -1) + np.array(p, np.float32); s.tambah(Q, C * gelap)

    def jadi(s, nama, m, mulus=True):
        P, C = np.concatenate(s.v), np.concatenate(s.c); n = len(P); f = n // 4; me = bpy.data.meshes.new(nama); me.vertices.add(n); me.vertices.foreach_set("co", P.ravel()); me.loops.add(n); me.loops.foreach_set("vertex_index", np.arange(n, dtype=np.int32)); me.polygons.add(f); me.polygons.foreach_set("loop_start", np.arange(0, n, 4, dtype=np.int32)); me.polygons.foreach_set("use_smooth", np.full(f, mulus)); me.materials.append(m); a = me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.concatenate([C, np.ones((n, 1), np.float32)], 1).ravel()); me.update(); me.validate(); return taut(bpy.data.objects.new(nama, me))


def _helai(p, arah, lebar, sisi):
    """Daun wajik: pangkal, kiri, ujung, kanan. Semua masukan berbentuk (n, 3), lebar (n,)."""
    t = p + arah * .45; return np.stack([p, t - sisi * lebar[:, None], p + arah, t + sisi * lebar[:, None]], 1).reshape(-1, 3)


def _satuan(a): return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)


def _warna(g, n, *w):
    """Warna acak di antara beberapa hex, sama untuk satu daun."""
    W = np.array([hx(x) for x in w]); a, b = W[g.integers(0, len(W), n)], W[g.integers(0, len(W), n)]; u = g.random((n, 1)); return np.repeat((a * u + b * (1 - u)) * g.uniform(.78, 1.15, (n, 1)), 4, 0)


def bentuk_cemara(benih, h=9.0):
    """Cemara gunung: ranting berlapis yang menjuntai berbulu halus."""
    g = np.random.default_rng(benih); P, C = [], []
    for i in range(74):
        u = (i / 73) ** .9; z = h * (.24 + .74 * u); L = h * .21 * (1 - u) ** .75 + .22; a = i * 2.39996 + g.uniform(-.3, .3); m = 26; s = g.random(m) ** .8; ar = np.array([math.cos(a), math.sin(a), 0]); q = np.outer(s * L, ar); q[:, 2] = z + .22 * s * L - .42 * (s * L) ** 1.5 * .55
        for _ in range(4): d = _satuan(ar * g.uniform(.2, .9, (m, 1)) + g.normal(0, .55, (m, 3)) - np.array([0, 0, .55])); P.append(_helai(q + g.normal(0, .035, (m, 3)), d * g.uniform(.24, .46, (m, 1)), g.uniform(.014, .026, m), _satuan(np.cross(d, g.normal(size=(m, 3)))))); C.append(_warna(g, m, "#3F6B45", "#54814C", "#2D5440", "#6B8F55"))
    return np.concatenate(P).astype(np.float32), np.concatenate(C).astype(np.float32)


def bentuk_rimbun(benih, h=6.0):
    """Pohon berdaun lebar: beberapa gumpal tajuk yang rapat."""
    g = np.random.default_rng(benih); P, C = [], []; G = [(np.array([0, 0, h * .84]), h * .21)] + [(np.array([math.cos(a) * h * .20, math.sin(a) * h * .20, h * g.uniform(.60, .78)]), h * g.uniform(.13, .17)) for a in np.linspace(0, 2 * PI, 7, endpoint=False) + g.uniform(-.3, .3, 7)]
    for c, r in G: n = int(520 * (r / (h * .16)) ** 2); d = _satuan(g.normal(size=(n, 3))); q = c + d * r * g.uniform(.72, 1.05, (n, 1)); t = _satuan(d * (1, 1, .35) + np.array([0, 0, -.55]) + g.normal(0, .3, (n, 3))); P.append(_helai(q, t * g.uniform(.20, .32, (n, 1)), g.uniform(.05, .085, n), _satuan(np.cross(t, d)))); C.append(_warna(g, n, "#3E7A3C", "#5E9A45", "#2C5E38", "#86B04E") * (.72 + .42 * np.repeat(np.clip(d[:, 2:] * .5 + .5, 0, 1), 4, 0)))
    return np.concatenate(P).astype(np.float32), np.concatenate(C).astype(np.float32)


def bentuk_pakis(benih, L=.62):
    g = np.random.default_rng(benih); P, C = [], []
    for i in range(11):
        a = i * 2 * PI / 11 + g.uniform(-.25, .25); l = L * g.uniform(.75, 1.15); n = 20; s = np.linspace(.10, 1, n); ar = np.array([math.cos(a), math.sin(a), 0]); sm = np.array([-math.sin(a), math.cos(a), 0]); T_ = np.outer(l * s * .92, ar); T_[:, 2] = l * (1.15 * s - 1.05 * s ** 2.1) * g.uniform(.8, 1.1); w = l * .27 * np.sin(PI * np.clip(s * .88 + .10, 0, 1)) ** .8
        for k in (-1, 1): d = (sm * k + ar * .45)[None] * w[:, None]; d[:, 2] -= w * .28; P.append(_helai(T_, d, np.full(n, l * .024), np.tile(ar, (n, 1)))); C.append(_warna(g, n, "#4F8F3E", "#6FAE4A", "#3C7A3A"))
        B = T_; e = np.gradient(B, axis=0); P.append(np.stack([B[:-1] - sm * .004, B[1:] - sm * .003, B[1:] + sm * .003, B[:-1] + sm * .004], 1).reshape(-1, 3)); C.append(np.tile(np.array(hx("#6B7A3A")), ((n - 1) * 4, 1)))
    return np.concatenate(P).astype(np.float32), np.concatenate(C).astype(np.float32)


def bentuk_rumput(benih, h=.22):
    g = np.random.default_rng(benih); n = 26; a = g.uniform(0, 2 * PI, n); p = np.stack([np.cos(a), np.sin(a), 0 * a], -1) * g.uniform(0, .05, (n, 1)); d = _satuan(np.stack([np.cos(a) * .45, np.sin(a) * .45, g.uniform(.7, 1.3, n)], -1)) * g.uniform(.6, 1.2, (n, 1)) * h; return _helai(p, d, np.full(n, .006), np.stack([-np.sin(a), np.cos(a), 0 * a], -1)).astype(np.float32), _warna(g, n, "#6E9A46", "#8FB554", "#4F7F3C").astype(np.float32)


def bentuk_serasah(benih, n=60, r=.5):
    """Daun kering yang terserak rata di tanah."""
    g = np.random.default_rng(benih); a, q = g.uniform(0, 2 * PI, n), r * np.sqrt(g.random(n)); p = np.stack([q * np.cos(a), q * np.sin(a), g.uniform(.004, .022, n)], -1); b = g.uniform(0, 2 * PI, n); d = np.stack([np.cos(b), np.sin(b), g.uniform(-.12, .25, n)], -1) * g.uniform(.05, .10, (n, 1)); return _helai(p, d, g.uniform(.014, .026, n), _satuan(np.stack([-np.sin(b), np.cos(b), g.uniform(-.4, .4, n)], -1))).astype(np.float32), _warna(g, n, "#8A5A2E", "#A8743A", "#6B4526", "#B98B45").astype(np.float32)


def _batang(kumpul, p, r, h, g, warna=("#5A4636", "#6E5846", "#46392E")):
    """Batang pohon beralur dan melebar di pangkal."""
    n, k = 14, 12; a = np.linspace(0, 2 * PI, n, endpoint=False); z = np.linspace(0, 1, k) ** 1.4; L = g.uniform(-.03, .03, 2); R_ = r * (1 - .72 * z) * (1 + 1.1 * np.exp(-z * h / .34)); Q = np.stack([(R_[:, None] * (1 + .10 * np.sin(a * 5 + z[:, None] * 4)[...])) * np.cos(a) + (z * h * L[0])[:, None], (R_[:, None] * (1 + .10 * np.sin(a * 5 + z[:, None] * 4))) * np.sin(a) + (z * h * L[1])[:, None], np.repeat((z * h - .12)[:, None], n, 1)], -1) + np.array(p)
    A, B = Q[:-1], Q[1:]; kumpul.tambah(np.stack([A, np.roll(A, -1, 1), np.roll(B, -1, 1), B], 2).reshape(-1, 3), np.tile(_warna(g, n, *warna).reshape(n, -1), (k - 1, 1)).reshape((k - 1) * n * 4, -1) * np.repeat(np.repeat(1 - .35 * np.exp(-z[:-1] * h / .8), n), 4)[:, None]); return L


def _batu(kumpul, p, r, g):
    n, m = 12, 8; u, v = np.linspace(0, 2 * PI, n, endpoint=False), np.linspace(-PI / 2, PI / 2, m); f = g.uniform(0, 6, 3); U, W = np.meshgrid(u, v, indexing="xy"); q = 1 + .16 * np.sin(2 * U + f[0]) * np.cos(W) + .12 * np.sin(3 * U + 2 * W + f[1]); Q = np.stack([np.cos(W) * np.cos(U), np.cos(W) * np.sin(U) * .85, np.sin(W) * .62], -1) * q[..., None] * r + np.array(p); A, B = Q[:-1], Q[1:]; c = _warna(g, (m - 1) * n, "#7E7F7A", "#93938C", "#686B66"); at = np.repeat(np.repeat(np.linspace(0, 1, m - 1) > .62, n), 4); c[at] = c[at] * .35 + np.array(hx("#5E8A3E")) * .65; kumpul.tambah(np.stack([A, np.roll(A, -1, 1), np.roll(B, -1, 1), B], 2).reshape(-1, 3), c)


def _akar(kumpul, a, b, r, g):
    t = np.linspace(0, 1, 12)[:, None]; P = np.array(a) * (1 - t) + np.array(b) * t; d = np.array(b) - np.array(a); s = np.array([-d[1], d[0], 0]); s = s / np.linalg.norm(s); P = P + s * (np.sin(t * PI * g.uniform(1.5, 3)) * .07 * g.choice((-1, 1))); P[:, 2] += .020 * np.sin(t[:, 0] * PI) + r * .25; n = 7; w = np.linspace(0, 2 * PI, n, endpoint=False); R_ = r * (1 - .45 * np.abs(2 * t - 1) ** 2); Q = P[:, None] + R_[:, None] * (s[None, None] * np.cos(w)[None, :, None] + np.array([0, 0, 1.0]) * np.sin(w)[None, :, None]); A, B = Q[:-1], Q[1:]; kumpul.tambah(np.stack([A, np.roll(A, -1, 1), np.roll(B, -1, 1), B], 2).reshape(-1, 3), _warna(g, 11 * n, "#6B5440", "#7F6750", "#57432F"))


def hutan(y0=-9.0, y1=46.0, benih=7, rapat=1.0, bebas=()):
    """Bangun hutan di sepanjang jalur. bebas: daftar (x, y, jari) yang harus kosong dari tumbuhan."""
    g = np.random.default_rng(benih); h = type("Hutan", (), {})(); nx, ny = 130, 210; X, Y = np.meshgrid(np.sign(np.linspace(-1, 1, nx)) * np.abs(np.linspace(-1, 1, nx)) ** 1.7 * 26, np.linspace(y0 - 3, y1 + 6, ny), indexing="ij"); X = X + jalur_x(Y); Z = tinggi_tanah(X, Y); r = Rakit(); r.kisi(np.stack([X, Y, Z], -1), (1, 1, 1)); h.tanah, _ = r.jadi("tanah_hutan", [bahan_foto("polyhaven:dirt_floor", 2.3, warna="#5B5A38", campur=.55)])
    t = np.linspace(y0 - 2, y1 + 4, 260); q = np.linspace(-1, 1, 9); W_ = .60 + .10 * np.sin(t * 1.3) + .05 * np.sin(t * 3.7); PX = jalur_x(t)[:, None] + W_[:, None] * q; PY = np.repeat(t[:, None], 9, 1); r = Rakit(); r.kisi(np.stack([PX, PY, tinggi_tanah(PX, PY) + .010 * (1 - q ** 4) + .001], -1), (1, 1, 1)); h.jalur, _ = r.jadi("tanah_jalur", [bahan_foto("polyhaven:dirt_floor", 1.7, warna="#8C6E4C", campur=.45)])
    BT = bahan("batang-hutan", "#FFFFFF", .92, titik=True, benjol=.7, skala=11, regang=(1, 1, .25)); DN = bahan("daun-hutan", "#FFFFFF", .55, titik=True, Subsurface_Weight=.12, Subsurface_Scale=.05); KR = bahan("daun-kering", "#FFFFFF", .8, titik=True); BU = bahan("batu-hutan", "#FFFFFF", .88, titik=True, benjol=.5, skala=9)
    CM, RB, PK, RP, SR = [bentuk_cemara(i) for i in range(3)], [bentuk_rimbun(10 + i) for i in range(3)], [bentuk_pakis(20 + i) for i in range(4)], [bentuk_rumput(30 + i) for i in range(3)], [bentuk_serasah(40 + i) for i in range(3)]; kosong_ = lambda x, y, r=0.0: any(math.hypot(x - a, y - b) < c + r for a, b, c in bebas)
    B, D_, K, Q = Tumpukan(), Tumpukan(), Tumpukan(), Tumpukan(); TP = []; n = 0
    while n < int(120 * rapat):
        y = g.uniform(y0, y1); s = g.choice((-1, 1)); d = 1.75 + 13 * g.random() ** 1.5; x = jalur_x(y) + s * d
        if kosong_(x, y, .5) or any(math.hypot(x - a, y - b) < 1.25 for a, b in TP): n += .2; continue
        TP.append((x, y)); n += 1; z = float(tinggi_tanah(x, y)); jauh = d > 5; cm = g.random() < .62; k = g.uniform(.80, 1.25); H = (9.0 if cm else 6.0) * k; L = _batang(B, (x, y, z), (.17 if cm else .15) * k, H * (.96 if cm else .80), g); D_.taruh((CM if cm else RB)[g.integers(0, 3)], (x, y, z - .1), g.uniform(0, 6.28), k, .82 + .18 * (not jauh), L)
    h.pohon_ = TP
    for i in range(int(560 * rapat)):
        y = g.uniform(y0, y1); d = .78 + 6.5 * g.random() ** 1.6; x = jalur_x(y) + g.choice((-1, 1)) * d
        if not kosong_(x, y): D_.taruh(PK[g.integers(0, 4)], (x, y, float(tinggi_tanah(x, y)) - .02), g.uniform(0, 6.28), g.uniform(.55, 1.35), g.uniform(.8, 1.1))
    for i in range(int(1500 * rapat)):
        y = g.uniform(y0, y1); d = .56 + 4.5 * g.random() ** 1.5; x = jalur_x(y) + g.choice((-1, 1)) * d
        if not kosong_(x, y): D_.taruh(RP[g.integers(0, 3)], (x, y, float(tinggi_tanah(x, y)) - .01), g.uniform(0, 6.28), g.uniform(.6, 1.5))
    for i in range(int(420 * rapat)): y = g.uniform(y0, y1); x = jalur_x(y) + g.normal(0, 1.5); K.taruh(SR[g.integers(0, 3)], (x, y, float(tinggi_tanah(x, y)) + .012), g.uniform(0, 6.28), g.uniform(.8, 1.3))
    for i in range(int(130 * rapat)):
        y = g.uniform(y0, y1); d = .62 + 4 * g.random() ** 1.7; x = jalur_x(y) + g.choice((-1, 1)) * d; r_ = g.uniform(.05, .30) * (1 if d > 1 else .5)
        if not kosong_(x, y, r_): _batu(Q, (x, y, float(tinggi_tanah(x, y)) + r_ * .18), r_, g)
    for i in range(17): y = y0 + 3 + i * 3.1 + g.uniform(-.8, .8); s = g.choice((-1, 1)); c = jalur_x(y); _akar(B, (c - s * 1.3, y, .03), (c + s * g.uniform(.1, .9), y + g.uniform(-.5, .5), -.008), g.uniform(.024, .042), g)
    h.batang, h.daun, h.kering, h.batu = B.jadi("pohon_batang", BT), D_.jadi("pohon_daun", DN, False), K.jadi("daun_kering", KR, False), Q.jadi("batu_hutan", BU); return h


class Setapak:
    """Cabang jalur setapak melewati titik (x, y).

    S = Setapak(((.05, 3.2), (-1.5, 5.5), (-5.2, 8.1)))
    h = hutan(bebas=S.bebas(1.1)); S.gelar()          # kosongkan dulu, baru gelar jalurnya
    p = S.titik(meter); arah = S.arah(meter)          # untuk menaruh tokoh yang berjalan di atasnya
    """

    def __init__(s, titik):
        P = np.array(titik, float)
        for _ in range(4): P = np.concatenate([P[:1], np.stack([.75 * P[:-1] + .25 * P[1:], .25 * P[:-1] + .75 * P[1:]], 1).reshape(-1, 2), P[-1:]])
        s.P, s.L = P, np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s.panjang = float(s.L[-1])

    def _xy(s, m): return np.stack([np.interp(m, s.L, s.P[:, i]) for i in (0, 1)], -1)

    def titik(s, m): x, y = s._xy(float(m)); return V((x, y, float(tinggi_tanah(x, y)) + .018))

    def arah(s, m): d = s._xy(min(m + .25, s.panjang)) - s._xy(max(0, min(m, s.panjang - .1) - .25)); return math.degrees(math.atan2(d[0], -d[1]))

    def bebas(s, jari=1.1, jarak=.6): return tuple((*map(float, s._xy(m)), jari) for m in np.arange(0, s.panjang, jarak))

    def gelar(s, lebar=.50):
        m = np.linspace(0, s.panjang, 160); C = s._xy(m); d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); q = np.linspace(-1, 1, 9); w = lebar * (1 + .12 * np.sin(m * 1.9)) * np.clip((s.panjang - m) / 1.2, .25, 1); X, Y = C[:, 0, None] - d[:, 1, None] * w[:, None] * q, C[:, 1, None] + d[:, 0, None] * w[:, None] * q
        r = Rakit(); r.kisi(np.stack([X, Y, tinggi_tanah(X, Y) + .016 * (1 - q ** 4) + .002], -1), (1, 1, 1)); return r.jadi("tanah_cabang", [bahan_foto("polyhaven:dirt_floor", 1.7, warna="#8C6E4C", campur=.45)])[0]


def semak(titik, benih=70):
    """Gerombol semak rapat. titik: (x, y, tinggi). Dipakai untuk menutup jalur yang buntu."""
    t = Tumpukan()
    for i, (x, y, k) in enumerate(titik): P, C = bentuk_rimbun(benih + i % 4); z0 = float(P[:, 2].min()); k_ = k / float(P[:, 2].max() - z0); t.taruh((P - np.array((0, 0, z0 + .12 / k_), np.float32), C), (x, y, float(tinggi_tanah(x, y))), i * 1.7, k_, .92)
    return t.jadi("pohon_semak", bpy.data.materials["daun-hutan"], False)


def papan_jalur(x, y, arah=0):
    """Papan penunjuk jalan kayu tua. Tulisannya sudah luntur, jadi tidak membantu siapa pun."""
    KY, KT = bahan("kayu-papan", "#8A6A48", .9, benjol=.6, skala=14, regang=(1, 1, .2)), bahan("kayu-tiang", "#5E4733", .95, benjol=.5, skala=16); z = float(tinggi_tanah(x, y)); M = T((x, y, z)) @ R(arah, "Z"); tabung(M @ V((0, 0, -.1)), M @ V((0, 0, 1.25)), .042, KT, seg=10).name = "batang_papan"; LM = bahan("lumut-papan", "#6E8F4A", .95)
    for s, h, g in ((-1, 1.08, 5), (1, .80, -6)):
        b = bmesh.new(); Q = [(-.08, -.085), (.40, -.085), (.53, 0), (.40, .085), (-.08, .085)]; A = [b.verts.new((s * u, -.052, w)) for u, w in Q]; C = [b.verts.new((s * u, -.080, w)) for u, w in Q]; b.faces.new(A); b.faces.new(C); [b.faces.new((A[i], A[(i + 1) % 5], C[(i + 1) % 5], C[i])) for i in range(5)]; bmesh.ops.recalc_face_normals(b, faces=b.faces); dari_bm("batang_papan_arah", b, KY, M @ T((0, 0, h)) @ R(g, "Y"), False); bola(M @ V((s * .10, -.068, h + .086)), .05, LM, (1.6, .5, .35), None, 10).name = "batang_lumut"


# ------------------------------------------------------------ kabut
def _bahan_kabut(nama="kabut-lembut"):
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bahan_kilau(nama); return m


class TiraiKabut:
    """Lembaran kabut tegak yang membuat kedalaman: makin jauh makin pucat. Murah, tanpa volume."""

    def __init__(s, letak=(5, 8, 12, 17, 23, 30, 38), alfa=.20, warna="#DDE7E6", tinggi=9.0, lebar=44.0, z0=-2.5, lantai=None):
        s.q = []; nx, nz = 40, 14; s.w = hx(warna); s.lt = lantai  # lantai: 0-1, tinggi tanah pada tirai; kabutnya memudar ke sana supaya tidak ada garis potong
        for i, y in enumerate(letak):
            X, Z = np.meshgrid(np.linspace(-lebar / 2, lebar / 2, nx), np.linspace(0, 1, nz), indexing="ij"); P = np.stack([X, 0 * X, z0 + Z * tinggi * (1 + .10 * i)], -1).reshape(-1, 3); F = [(a * nz + b, (a + 1) * nz + b, (a + 1) * nz + b + 1, a * nz + b + 1) for a in range(nx - 1) for b in range(nz - 1)]; me = bpy.data.meshes.new("asap_kabut"); me.from_pydata(P.tolist(), [], F); me.materials.append(_bahan_kabut()); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); o = taut(bpy.data.objects.new("asap_kabut", me)); o.location = (0, y, 0); o.visible_shadow = False; s.q.append((o, X.ravel(), Z.ravel(), alfa * (1 + .06 * i), i))

    def perbarui(s, v, kuat=1.0):
        for o, X, Z, a, i in s.q:
            kk = 1 if s.lt is None else np.clip((Z - s.lt) / .34, 0, 1) ** 1.3 * 1.9
            n = .5 + .28 * np.sin(X * .35 + v * .16 + i * 2.1) * np.cos(Z * 3 + i) + .22 * np.sin(X * .81 - v * .11 + i); A = np.clip(a * (kuat[i] if hasattr(kuat, "__len__") else kuat) * (1 - Z) ** .9 * np.clip(Z * 12, .35, 1) * (.62 + .76 * n) * kk * np.clip((22 - np.abs(X)) / 4, 0, 1), 0, .97); C = np.empty((len(X), 4), np.float32); C[:, :3] = s.w; C[:, 3] = A; o.data.color_attributes["warna"].data.foreach_set("color", C.ravel()); o.data.update()


class GumpalKabut:
    """Gumpalan kabut besar yang bisa menyapu dan menelan benda. perbarui(v, mata, letak(i, v), alfa(i, v))."""

    def __init__(s, n=26, warna="#E9F0EF", benih=3):
        g = np.random.default_rng(benih); s.f = g.uniform(-1, 1, (n, 5)); m = 30; a = np.linspace(0, 2 * PI, m, endpoint=False); ring = (0, .22, .45, .68, .86, 1.0); X = [(0, 0, 0)] + [(k * c, k * d, 0) for k in ring[1:] for c, d in zip(np.cos(a), np.sin(a))]; muka = [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)] + [(1 + j * m + i, 1 + (j + 1) * m + i, 1 + (j + 1) * m + (i + 1) % m, 1 + j * m + (i + 1) % m) for j in range(4) for i in range(m)]; s.C = np.array([(*hx(warna), math.exp(-2.6 * k * k) * (1 - k ** 2)) for k in [0] + [k for k in ring[1:] for _ in range(m)]], np.float32); s.o = []; s.n = n
        for i in range(n): me = bpy.data.meshes.new("asap_gumpal"); me.from_pydata([tuple(map(float, x)) for x in X], [], muka); me.materials.append(_bahan_kabut()); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT"); o = taut(bpy.data.objects.new("asap_gumpal", me)); o.visible_shadow = False; s.o.append(o)

    def perbarui(s, v, mata, letak, alfa, jari=(1.2, 2.3)):
        for i, (o, f) in enumerate(zip(s.o, s.f)):
            a = float(alfa(i, v)); o.hide_render = a < .004
            if o.hide_render: continue
            p = V(letak(i, v)); r = jari[0] + (jari[1] - jari[0]) * (f[3] * .5 + .5); d = (p - V(mata)).length; a *= min(1, max(0, (d - .5) / .9)); o.matrix_world = T(p) @ (V(mata) - p).to_track_quat("Z", "Y").to_matrix().to_4x4() @ Matrix.Diagonal((r * 1.35, r, 1, 1)); C = s.C.copy(); C[:, 3] *= a; o.data.color_attributes["warna"].data.foreach_set("color", C.ravel()); o.data.update()


class KabutRendah:
    """Kabut tipis yang merayap setinggi lutut sejak awal adegan, supaya kabut tebal nanti terasa datang, bukan muncul tiba-tiba.

    KR = KabutRendah(); KR.perbarui(v, mata_kamera, kuat)      # kuat .5 tipis sekali, 1 terlihat, 2 mulai menutup kaki
    """

    def __init__(s, y=(2.2, 3.5, 5.0, 7.0), n=14, pusat=(0, 0), warna="#E3EBEA", benih=8): s.t = TiraiKabut(y, .13, warna, 1.25, z0=-.12, lantai=.15); s.g = GumpalKabut(n, warna, benih); s.p = V((*pusat, 0)); s.y = (y[0] - 1.6, y[-1] - 1.0)

    def perbarui(s, v, mata, kuat=1.0):
        f = s.g.f; s.t.perbarui(v * 1.6, kuat); a, b = s.y
        s.g.perbarui(v, mata, lambda i, v: s.p + V((2.4 * ((f[i, 0] + .11 * v * (1 if f[i, 4] > 0 else -.7) + 1) % 2 - 1), a + (b - a) * (.5 + .5 * f[i, 1]), .12 + .12 * (.5 + .5 * f[i, 2]) + .03 * math.sin(v * .7 + i))), lambda i, v: float(.085 * kuat * max(0, 1 - abs((f[i, 0] + .11 * v * (1 if f[i, 4] > 0 else -.7) + 1) % 2 - 1) ** 4)), (.45, .95))


def berkas_cahaya(titik, warna="#FFF3D0", alfa=.10, panjang=9.0, benih=2):
    """Sinar matahari miring yang menembus tajuk. titik: letak ujung bawahnya."""
    g = np.random.default_rng(benih); m = _bahan_kabut()
    for x, y in titik:
        w = g.uniform(.25, .6); a = np.array((x, y, 0.0)); b = a + np.array((-.42, .55, 1.0)) * panjang * .8; q = np.linspace(0, 1, 9)[:, None]; T_ = a * (1 - q) + b * q; P, C = [], []
        for k in (-1, -.5, 0, .5, 1): P.append(T_ + np.array((k * w, 0, 0)) * (1 + .5 * q)); C.append(np.concatenate([np.tile(hx(warna), (9, 1)), alfa * (1 - abs(k)) * np.sin(PI * np.clip(q * .9 + .08, 0, 1))], 1))
        me = bpy.data.meshes.new("asap_sinar"); me.from_pydata(np.concatenate(P).tolist(), [], [(9 * i + j, 9 * i + j + 1, 9 * (i + 1) + j + 1, 9 * (i + 1) + j) for i in range(4) for j in range(8)]); me.materials.append(m); me.color_attributes.new("warna", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.concatenate(C).astype(np.float32).ravel()); o = taut(bpy.data.objects.new("asap_sinar", me)); o.visible_shadow = False


class PakisDekat:
    """Beberapa rumpun pakis di dekat kamera yang bergoyang pelan."""

    def __init__(s, titik, benih=5):
        m = bpy.data.materials.get("daun-hutan"); s.q = []; g = random.Random(benih)
        for i, (x, y, k) in enumerate(titik): t = Tumpukan(); t.taruh(bentuk_pakis(60 + i), (0, 0, 0), g.uniform(0, 6), k); o = t.jadi("pohon_pakis_dekat", m, False); s.q.append((o, V((x, y, float(tinggi_tanah(x, y)) - .02)), g.uniform(0, 6)))

    def perbarui(s, v):
        for o, p, f in s.q: o.matrix_world = T(p) @ R(2.2 * math.sin(v * 1.5 + f) + 1.1 * math.sin(v * 3.1 + 2 * f), "X") @ R(1.8 * math.sin(v * 1.2 + f), "Y")

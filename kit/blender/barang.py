"""Benda dan tempat untuk cerita bertahan hidup di gunung (3D Real Setup 1): telepon, peluit, cincin bunyi, jas hujan, tenda, gubuk, padang rumput, peta mainan.

Semua kelas punya .atur(...) yang dipanggil tiap frame. Yang tidak terlihat disembunyikan sendiri.
"""
from hutan import *
from hutan import _batang
from cahaya import cahaya_malam, cahaya_senja
from pendaki import pendaki_utama, teman
from tokoh_bulat import garis_tepi
from pemeran import HURUF
JAUH = T((0, -80, -20))


def tampilkan(oo, ya):
    for o in oo: o.hide_render = not ya


def duduk(o, A, hd=0, naik=0.0, lutut=.29, **k):
    """Duduk di batu atau tumpukan daun setinggi 26 cm. lutut kecil = kaki dirapatkan ke badan."""
    M = T(V(A) + V((0, 0, naik))) @ R(hd, "Z"); k.setdefault("kiri", M @ V((.20, -.27, .37))); k.setdefault("kanan", M @ V((-.20, -.27, .37))); o.atur(V(A) + V((0, 0, naik)), hd, jongkok=.205 + k.pop("turun", 0), kaki_kiri=(.105, -lutut, 0), kaki_kanan=(-.105, -lutut, 0), **k); return M


def lapang(benih, bebas=(), **k):
    """Hutan tanpa jalur setapak: tempat ia bermalam."""
    h = hutan(benih=benih, bebas=bebas, **k); h.jalur.hide_render = True; return h


# ------------------------------------------------------------ telepon
class HP:
    """Telepon besar yang terbaca di layar HP penonton. Sumbu lokal: x kanan, y atas, z keluar dari layar."""

    def __init__(s):
        s.o = kosong("hp"); s.o.name = "hp"; q = kotak((0, 0, 0), (.150, .300, .016), bahan("hp-bodi", "#1B2030", .35, Coat_Weight=.5), induk=s.o, tumpul=.007); q.name = "hp_bodi"; garis_tepi(q, .0045).name = "hp_bodi_tepi"; s.ly = bahan_nyala("hp-layar", "#14264D", 1.0, 1); s.mt = bahan_nyala("hp-mati", "#05070C", 1.0, 1); P_, H, M_, A = bahan_nyala("hp-putih", "#F4F8FF", 1.5, 1), bahan_nyala("hp-hijau", "#35D07F", 1.6, 1), bahan_nyala("hp-merah", "#FF3B30", 1.9, 1), bahan_nyala("hp-abu", "#3A4A72", 1.0, 1); s.P = P_
        s.l = kotak((0, 0, .0086), (.136, .276, .002), s.ly, induk=s.o, tumpul=0); s.bar = [kotak((.026 + i * .0105, .1125 + .0032 * i, .0105), (.0075, .008 + .0064 * i, .001), P_, induk=s.o, tumpul=0) for i in range(4)]; s.kosong = [kotak((.026 + i * .0105, .1125 + .0032 * i, .0101), (.0075, .008 + .0064 * i, .001), A, induk=s.o, tumpul=0) for i in range(4)]
        s.bt = [kotak((-.044, .119, .0101), (.040, .019, .001), P_, induk=s.o, tumpul=0), kotak((-.0225, .119, .0101), (.004, .009, .001), P_, induk=s.o, tumpul=0), kotak((-.044, .119, .0106), (.035, .014, .001), s.ly, induk=s.o, tumpul=0)]; s.is_ = kotak((-.0595, .119, .0112), (.006, .011, .001), M_, induk=s.o, tumpul=0)
        s.d = [tulisan(c, ((i - 1) * .042, .035, .0110), .092, P_, (0, 0, 0), induk=s.o, huruf=HURUF) for i, c in enumerate("115")]; s.lb = tulisan("BASARNAS", (0, -.028, .0110), .024, P_, (0, 0, 0), induk=s.o, huruf=HURUF); s.tb = tabung((0, -.090, .0095), (0, -.090, .0120), .027, H, s.o, 36, 0); s.tl = tulisan("PANGGIL", (0, -.090, .0128), .0105, P_, (0, 0, 0), induk=s.o, huruf=HURUF)
        s.ps = tulisan("10%", (0, .010, .0110), .078, M_, (0, 0, 0), induk=s.o, huruf=HURUF); s.bb = [kotak((0, -.052, .0101), (.086, .040, .001), P_, induk=s.o, tumpul=0), kotak((.046, -.052, .0101), (.007, .018, .001), P_, induk=s.o, tumpul=0), kotak((0, -.052, .0106), (.079, .033, .001), s.ly, induk=s.o, tumpul=0), kotak((-.0345, -.052, .0112), (.008, .027, .001), M_, induk=s.o, tumpul=0)]
        s.sg = [kotak((-.042 + i * .028, -.030 + .013 * i, .0105), (.020, .026 + .026 * i, .001), H if i == 0 else A, induk=s.o, tumpul=0) for i in range(4)]; s.kr = [tulisan("KIRIM LOKASI", (0, -.088, .0128), .0145, P_, (0, 0, 0), induk=s.o, huruf=HURUF), kotak((0, -.088, .0101), (.112, .034, .002), H, induk=s.o, tumpul=.001)]; s.semua = [x for x in s.o.children]; [setattr(x, "name", "hp_" + x.name) for x in s.semua if not x.name.startswith("hp")]

    def atur(s, M, layar="telepon", digit=0, bar=4, tekan=0.0, u=1.0):
        """layar: telepon (1-1-5), batre (10%), sinyal (satu garis hijau), kirim, mati."""
        s.o.matrix_world = M; s.l.data.materials[0] = s.mt if layar == "mati" else s.ly; hidup = layar != "mati"
        tampilkan(s.bar, hidup); tampilkan(s.kosong + s.bt + [s.is_], hidup)
        for i, b in enumerate(s.bar): b.hide_render = not hidup or i >= bar
        for i, d in enumerate(s.d): g = layar == "telepon" and i < digit; d.hide_render = not g; d.scale = [max(.01, min(1.0, digit - i))] * 3 if g else [1] * 3
        tampilkan([s.lb], layar == "telepon" and digit >= 3.5); tampilkan([s.tb, s.tl], layar == "telepon"); tampilkan([s.ps, *s.bb], layar == "batre"); s.ps.scale = [u] * 3; tampilkan(s.sg, layar in ("sinyal", "kirim")); s.sg[0].scale = [1, max(.02, u), 1] if layar == "sinyal" else [1] * 3; tampilkan(s.kr, layar == "kirim"); s.tb.scale = [1 - .14 * tekan] * 2 + [1]


def layar_mata(titik, mata):
    """Matriks HP di `titik` yang layarnya tepat menghadap kamera di `mata`."""
    n = (V(mata) - V(titik)).normalized(); U = (V((0, 0, 1)) - n * n.z).normalized(); X = U.cross(n); return T(titik) @ Matrix((X, U, n)).transposed().to_4x4()


# ------------------------------------------------------------ peluit dan bunyi
class Peluit:
    """Peluit jingga bertali. Lokal: corong tiup ke +y, badan ke -y."""

    def __init__(s): O_, L_ = bahan("peluit-besar", "#FF7A1A", .32, Coat_Weight=.7), bahan("lubang-peluit", "#5A2408", .6); s.o = kosong("peluit"); a = tabung((-.021, -.030, 0), (.021, -.030, 0), .026, O_, s.o, 30, .15); b = kotak((0, .006, .013), (.030, .060, .017), O_, induk=s.o, tumpul=.005); [garis_tepi(x, .0035) for x in (a, b)]; kotak((0, -.012, .0235), (.017, .012, .003), L_, induk=s.o, tumpul=0); cincin((0, -.064, -.004), .010, .0025, bahan("cincin-besi", "#C9D2DC", .25, Metallic=1), s.o, (1, 0, 0), 20); s.tl = tali([(0, 0, 0)] * 14, .0042, bahan("tali-peluit", "#23304A", .7)); s.tl.name = "tali_peluit"; [setattr(x, "name", "peluit_" + x.name) for x in s.o.children]

    def atur(s, M, pangkal=None, k=1.0):
        s.o.matrix_world = M @ Matrix.Scale(k, 4); s.tl.hide_render = pangkal is None or M is JAUH
        if not s.tl.hide_render: a, b = M @ V((0, -.066 * k, -.004)), V(pangkal); atur_tali(s.tl, [a.lerp(b, t) - V((0, 0, .09 * math.sin(PI * t))) for t in np.linspace(0, 1, 14)])


class CincinBunyi:
    """Cincin bunyi yang membesar sambil menjauh. saat: daftar detik keluarnya tiap cincin."""

    def __init__(s, saat, warna="#FFE27A", lama=1.1, besar=1.7, laju=1.6, kuat=1.8, tebal=.013): s.q = []; s.lama, s.besar, s.laju, s.saat = lama, besar, laju, saat; [s.q.append((lambda m: (cincin((0, 0, 0), .5, tebal, m, seg=60), m))(bahan_nyala(f"bunyi{warna}{i}", warna, kuat, 0))) for i in range(len(saat))]; [setattr(c, "name", "asap_bunyi") or setattr(c, "visible_shadow", False) for c, _ in s.q]

    def perbarui(s, v, asal, arah, dari=.14):
        ar = V(arah).normalized(); Q = ar.to_track_quat("Z", "Y").to_matrix().to_4x4()
        for (c, m), t in zip(s.q, s.saat):
            u = (v - t) / s.lama; c.hide_render = not 0 < u < 1
            if 0 < u < 1: r = 2 * (dari + s.besar * u ** .8); c.matrix_world = T(V(asal) + ar * (s.laju * u)) @ Q @ Matrix.Diagonal((r, r, 1.4, 1)); atur_alfa(m, .95 * (1 - u) ** 1.1 * min(1, u * 9))


def pin(warna="#FF3B30"):
    """Penanda peta raksasa: bulatan dengan ujung lancip di bawah. Titik pusatnya di ujung lancip."""
    o = kosong("pin"); m = bahan("pin" + warna, warna, .35, Coat_Weight=.6, Emission_Color=(*hx(warna), 1), Emission_Strength=.25); a = bola((0, 0, .30), .125, m, induk=o, seg=32); b = tabung((0, 0, 0), (0, 0, .235), .004, m, o, 32, 0, .104); [garis_tepi(x, .009) for x in (a, b)]; bola((0, -.105, .31), .052, bahan("pin-putih", "#FFFFFF", .5), (1, .45, 1), o, 20); [setattr(x, "name", "pin_" + x.name) for x in o.children]; return o


# ------------------------------------------------------------ jas hujan, tenda, gubuk
class Terpal:
    """Jas hujan lebar yang bentuknya ditentukan empat sudut: A, B tepi atas, C, D tepi bawah (C di bawah A)."""

    def __init__(s, warna="#FF7A1F", n=22, nama="terpal", nyala=.07): m = bahan("terpal" + warna, warna, .42, Coat_Weight=.35, Subsurface_Weight=.15, Subsurface_Scale=.1, Emission_Color=(*hx(warna), 1), Emission_Strength=nyala); s.n = n; r = Rakit(); u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n), indexing="ij"); s.u, s.w = u, w; r.kisi(np.stack([u, w, 0 * u], -1), (1, 1, 1)); s.o, _ = r.jadi("kain_" + nama, [m]); s.o.name = "kain_" + nama

    def atur(s, A, B, C, D, turun=.06, angin=.0, v=0.0, kusut=.012):
        u, w = s.u[..., None], s.w[..., None]; A, B, C, D = (np.array(q, float) for q in (A, B, C, D)); P = (A * (1 - u) + B * u) * (1 - w) + (C * (1 - u) + D * u) * w; n = np.cross(B - A, C - A); n /= np.linalg.norm(n) + 1e-9; e = 4 * s.u * (1 - s.u) * 4 * s.w * (1 - s.w); h = angin * e * np.sin(v * 7 + s.u * 5 + s.w * 3) + kusut * e ** .3 * (np.sin(s.u * 17 + s.w * 5) + np.sin(s.w * 23 - s.u * 7)); geser_titik(s.o, P + n * h[..., None] - np.array([0, 0, 1.0]) * (turun * e)[..., None])


class Gubuk:
    """Tempat berlindung: dua pohon, jas hujan miring, tali sepatu merah, dua batu, dan alas daun. Bagian terbukanya menghadap -y."""
    XP, YP, ZA, YB = .98, 3.0, 1.62, 4.40

    def __init__(s, pohon=True, daun=True):
        g = np.random.default_rng(21); s.t = Terpal(nama="gubuk")
        if pohon:
            b, d = Tumpukan(), Tumpukan()
            for i, x in enumerate((-s.XP, s.XP)): L = _batang(b, (x, s.YP, 0), .125, 5.4, g, ("#6B5442", "#7E6550", "#55422F")); d.taruh(bentuk_rimbun(10 + i), (x, s.YP, .9), i * 2.0, 1.0, .95, L)
            b.jadi("pohon_gubuk_batang", bpy.data.materials["batang-hutan"]); d.jadi("pohon_gubuk", bpy.data.materials["daun-hutan"], False)
        M = bahan("tali-gubuk", "#E22B2B", .55, Sheen_Weight=.4); s.r = [tali([(0, 0, 0)] * 9, .012, M) for _ in range(2)]; s.c = [tali([(.145 * math.cos(a), .145 * math.sin(a), .012 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 25)[:-1]], .013, M, tutup=True) for _ in range(4)]; [setattr(c, "name", "tali_gubuk") for c in (*s.r, *s.c)]
        q = Tumpukan(); from hutan import _batu; _batu(q, (0, 0, 0), .15, g); w = Tumpukan(); _batu(w, (0, 0, 0), .16, g); s.b = [q.jadi("batu_tindih", bpy.data.materials["batu-hutan"]), w.jadi("batu_tindih", bpy.data.materials["batu-hutan"])]
        if daun:
            k = Tumpukan()
            for i in range(150): a, r = g.uniform(0, 6.28), math.sqrt(g.random()); k.taruh(bentuk_serasah(40 + i % 3), (.92 * r * math.cos(a), .10 + .62 * r * math.sin(a), .145 * (1 - r ** 2.2) * g.uniform(.25, 1)), g.uniform(0, 6), g.uniform(.45, .8), g.uniform(.85, 1.15), (g.uniform(-.1, .1), g.uniform(-.1, .1)))
            s.d = k.jadi("daun_alas", bpy.data.materials["daun-kering"], False); s.d.location = (0, s.YP, 0)
        else: s.d = None

    def atur(s, v=0.0, atas=1.0, bawah=1.0, batu=(1.0, 1.0), daun=1.0, tangan=None, angin=.012):
        """atas: sudut atas terikat di pohon. bawah: sudut bawah ditarik ke tanah. batu: jatuhnya tiap batu. tangan: dua titik asal kain sebelum diikat."""
        A1, B1 = V((-s.XP + .14, s.YP - .02, s.ZA)), V((s.XP - .14, s.YP - .02, s.ZA)); a0, b0 = (V(q) for q in tangan) if tangan else (A1, B1); A, B = a0.lerp(A1, atas) + V((0, 0, .25 * math.sin(PI * atas) if tangan else 0)), b0.lerp(B1, atas) + V((0, 0, .25 * math.sin(PI * atas) if tangan else 0)); C1, D1 = V((-1.02, s.YB, .03)), V((1.02, s.YB, .03)); gt = V((0, .06 + .05 * math.sin(v * 3), -1.18)); C, D = (A + gt).lerp(C1, bawah), (B + gt).lerp(D1, bawah); s.t.atur(A, B, C, D, .05 + .05 * (1 - bawah), angin + .05 * (1 - bawah), v)
        for i, (x, q) in enumerate(((-1, A), (1, B))): p = V((x * s.XP, s.YP - .02, s.ZA)); s.r[i].hide_render = atas < .9; atur_tali(s.r[i], [q.lerp(p, t) for t in np.linspace(0, 1, 9)]); [setattr(s.c[2 * i + j], "hide_render", atas < .97) for j in (0, 1)]; [setattr(s.c[2 * i + j], "matrix_world", T((x * s.XP, s.YP, s.ZA - .02 + .035 * j))) for j in (0, 1)]
        for i, (o, u, q) in enumerate(zip(s.b, batu, (C1, D1))): o.hide_render = u <= 0; o.location = q + V((0, -.04, .06 + 1.2 * (1 - min(1, u)) ** 2)); o.rotation_euler = (0, 0, i * 2 + 2 * (1 - min(1, u)))
        if s.d: s.d.hide_render = daun <= .01; s.d.scale = (min(1, .5 + .5 * daun), min(1, .5 + .5 * daun), max(.02, daun))


def tenda(p, warna, arah=0, k=1.0):
    """Tenda segitiga yang menyala hangat dari dalam."""
    M = T(p) @ R(arah, "Z") @ Matrix.Scale(k, 4); b = bmesh.new(); Q = [(-.95, -.8, 0), (.95, -.8, 0), (0, -.8, 1.35), (-.95, 1.0, 0), (.95, 1.0, 0), (0, 1.0, 1.35)]; W = [b.verts.new(q) for q in Q]; [b.faces.new([W[i] for i in f]) for f in ((0, 2, 5, 3), (1, 4, 5, 2), (3, 5, 4))]; bmesh.ops.recalc_face_normals(b, faces=b.faces); dari_bm("kain_tenda", b, bahan("tenda" + warna, warna, .6, Emission_Color=(*hx(warna), 1), Emission_Strength=.55), M, False); b = bmesh.new(); W = [b.verts.new(q) for q in ((-.30, -.81, 0), (.30, -.81, 0), (0, -.81, .95))]; b.faces.new(W); dari_bm("kain_tenda_pintu", b, bahan_nyala("tenda-dalam", "#FFD98A", 2.4, 1), M, False); [tali([M @ V((x * .95, y, 0)), M @ V((0, y, 1.36))], .020, bahan("rangka-tenda", "#2A3040", .6)) for x in (-1, 1) for y in (-.8, 1.0)]


# ------------------------------------------------------------ padang rumput dan lautan awan
def padang(B=(0, 0, 0), benih=31, siang=True, bebas=2.2):
    """Tempat terbuka di dekat gubuk: rumput, bunga, tepi hutan di kiri, lautan awan, dan puncak-puncak jauh ke arah +y. Kembalikan fungsi tinggi tanah."""
    g = np.random.default_rng(benih); B = V(B); tz = lambda x, y: .10 * np.sin(x * .5) * np.cos(y * .4) * np.clip((np.hypot(x, y - 1) - 1.5) / 3, 0, 1) - .055 * np.clip(y - 6, 0, 40) ** 1.7; X, Y = np.meshgrid(np.linspace(-20, 20, 90), np.linspace(-10, 15, 70), indexing="ij"); r = Rakit(); r.kisi(np.stack([X + B.x, Y + B.y, tz(X, Y) + B.z], -1), (1, 1, 1)); r.jadi("tanah_padang", [bahan_foto("polyhaven:dirt_floor", 2.6, warna="#6F9A42", campur=.74)])
    DN = bahan("daun-hutan", "#FFFFFF", .55, titik=True, Subsurface_Weight=.12, Subsurface_Scale=.05); BT = bahan("batang-hutan", "#FFFFFF", .92, titik=True); t, b = Tumpukan(), Tumpukan(); RP = [bentuk_rumput(30 + i) for i in range(3)]
    for i in range(3400):
        x, y = g.normal(0, 5.5), g.uniform(-5, 9.5)
        if math.hypot(x, y - 1.2) > .55: t.taruh(RP[i % 3], (x + B.x, y + B.y, float(tz(x, y)) + B.z - .01), g.uniform(0, 6), g.uniform(.55, 1.45) * (.55 if math.hypot(x, y - 1.2) < bebas else 1), g.uniform(.95, 1.25))
    for i in range(34):
        x = -g.uniform(4.6, 13) if i % 5 else g.uniform(7, 14); y = g.uniform(-4, 8); k_ = g.uniform(.6, 1.0); L = _batang(b, (x + B.x, y + B.y, float(tz(x, y)) + B.z), .15 * k_, 8.4 * k_, g); t.taruh(bentuk_cemara(i % 3) if i % 3 else bentuk_rimbun(10 + i % 2), (x + B.x, y + B.y, float(tz(x, y)) + B.z - .1), g.uniform(0, 6), k_, 1, L)
    t.jadi("pohon_padang", DN, False); b.jadi("pohon_padang_batang", BT); BG = [bahan("bunga" + w, w, .6, Emission_Color=(*hx(w), 1), Emission_Strength=.15) for w in ("#FFFFFF", "#FFD23F", "#F58FB2")]
    for i in range(70): x, y = g.normal(0, 3.6), g.uniform(-2.2, 7); bola((x + B.x, y + B.y, float(tz(x, y)) + B.z + g.uniform(.08, .18)), .022, BG[i % 3], (1, 1, .6), None, 8).name = "daun_bunga"
    AW = bahan("lautan-awan", "#FFFFFF", 1.0, Subsurface_Weight=.4, Subsurface_Scale=1.5, Emission_Color=(.75, .86, 1, 1), Emission_Strength=.28 if siang else .05); X, Y = np.meshgrid(np.linspace(-90, 90, 150), np.linspace(13, 150, 120), indexing="ij"); Z = sum(a * np.abs(np.sin(X * f + 2.1 * np.sin(Y * f * .7 + p)) * np.cos(Y * f * .8 + 1.7 * np.sin(X * f * .6 + 2 * p))) ** .7 for a, f, p in ((2.4, .11, 0), (1.3, .26, 2), (.6, .55, 4), (.28, 1.1, 1))) - 7.4; r = Rakit(); r.kisi(np.stack([X + B.x, Y + B.y, Z + B.z], -1), (1, 1, 1)); r.jadi("awan_lautan", [AW])
    for i, (x, y, h, w) in enumerate(((-34, 105, 26, 30), (16, 128, 34, 38), (52, 112, 21, 28), (-70, 130, 24, 34))): a = np.linspace(0, 2 * PI, 60); q = np.linspace(0, 1, 26); Rr = w * 1.15 * ((1 - q)[:, None] ** 1.65 + .02) * (1 + .16 * np.sin(a * 5 + i + 3 * q[:, None]) + .09 * np.sin(a * 11 + 3 * i - 7 * q[:, None]) + .05 * np.sin(a * 23 + i + 13 * q[:, None])); r = Rakit(); r.kisi(np.stack([B.x + x + Rr * np.cos(a), B.y + y + Rr * np.sin(a), B.z - 8 + (q[:, None] * h) + 0 * a], -1), (1, 1, 1)); r.jadi("gunung_jauh", [bahan(f"gunung-jauh{i}", ("#7F9AC0", "#93ABCB", "#8AA3C6", "#A5BAD4")[i], 1.0)])
    return lambda x, y: float(tz(x, y)) + B.z


# ------------------------------------------------------------ peta mainan
def peta(jx, jauh=(), n=120, benih=8, x=(-14, 16), y=(-10, 20)):
    """Maket hutan dilihat dari atas dengan jalur di jx(y). jauh: titik (x, y, jari) yang harus kosong."""
    g = np.random.default_rng(benih); X, Y = np.meshgrid(np.linspace(-17, 19, 60), np.linspace(-14, 24, 60), indexing="ij"); r = Rakit(); r.kisi(np.stack([X, Y, 0 * X - .02], -1), (1, 1, 1)); r.jadi("tanah_peta", [bahan_foto("polyhaven:dirt_floor", 3.4, warna="#5F7D42", campur=.72)]); yy = np.linspace(-14, 24, 160); q = np.linspace(-1, 1, 5); r = Rakit(); r.kisi(np.stack([np.array([jx(a) for a in yy])[:, None] + .62 * q, np.repeat(yy[:, None], 5, 1), 0 * q + np.full((160, 1), .004)], -1), (1, 1, 1)); r.jadi("tanah_jalur_peta", [bahan_foto("polyhaven:dirt_floor", 1.7, warna="#C9A777", campur=.7)])
    DN = bahan("daun-hutan", "#FFFFFF", .55, titik=True); BT = bahan("batang-hutan", "#FFFFFF", .92, titik=True); t, b = Tumpukan(), Tumpukan(); CM, RB = [bentuk_cemara(i) for i in range(3)], [bentuk_rimbun(10 + i) for i in range(2)]; TP = []; coba = 0
    while len(TP) < n and coba < 6000:
        coba += 1; a, c = g.uniform(*x), g.uniform(*y)
        if abs(a - jx(c)) < 1.35 or any(math.hypot(a - p, c - q) < r for p, q, r in jauh) or any(math.hypot(a - p, c - q) < 1.35 for p, q in TP): continue
        TP.append((a, c)); i = len(TP); cm = i % 3 > 0; k_ = g.uniform(.20, .27) * (1 if cm else 1.25); L = _batang(b, (a, c, 0), .06, (9 if cm else 5) * k_ * .9, g); t.taruh((CM[i % 3] if cm else RB[i % 2]), (a, c, -.02), g.uniform(0, 6), k_, 1, L)
    t.jadi("pohon_peta", DN, False); b.jadi("pohon_peta_batang", BT)

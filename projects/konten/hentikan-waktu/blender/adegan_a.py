"""Detik 0 sampai 27,3: dapur, kucing melompat, waktu berhenti."""
from bersama import *
TABRAK, HENTI = 9.45, 12.3
LAJU = [(TABRAK, 1), (9.9, .13), (11.8, .13), (HENTI, 0)]
W = lambda v: waktu_dunia(v, LAJU)
WE = W(99)
KULKAS = V((-1.42, 1.36, 0))
H0 = V((-.02, .06, KARPET))
CKNOCK = V((.04, -.49, .80))
TKC = V((-.50, -.42, .97))          # letak dada kucing saat menabrak


def tinggi_kulkas():
    bpy.context.view_layer.update(); h = bpy.context.scene.ray_cast(bpy.context.view_layer.depsgraph, V((KULKAS.x, KULKAS.y, 2.0)), V((0, 0, -1)))
    return h[1].z


def gunting_lantai(ruas=True):
    """Gunting terbuka yang bersandar pada gulungan benang, tepat di bawah jalur jatuh kucing."""
    g = kosong("benang"); g.location = (-.40, -.86, KARPET); m = bahan("benang", "#E9604F", .85, "#D24A3C", 40, .5, (1, 1, 6)); bola((0, 0, .085), .088, m, induk=g).name = "benang_isi"
    for i, (a, b) in enumerate(((20, 0), (70, 40), (110, 80), (150, 130), (40, 160))): o = cincin((0, 0, .085), .087, .0035, bahan("benang2", "#F07A66", .8), g, (math.sin(math.radians(a)) * math.cos(math.radians(b)), math.sin(math.radians(a)) * math.sin(math.radians(b)), math.cos(math.radians(a))))
    s = kosong("gunting"); LG, PL = bahan("baja", "#DDE4EA", .16, Metallic=1.0), bahan("gagang-gunting", "#2F7FD1", .35, Coat_Weight=.6)
    for x in (-1, 1):
        q = kosong("bilah", s); q.matrix_basis = R(19 * x, "Y")
        bm = bmesh.new(); t = [(-.013, 0, 0), (.013, 0, 0), (.010, 0, .13), (0, 0, .215), (-.010, 0, .13)]; A = [bm.verts.new((a, .0035, c)) for a, _, c in t]; B = [bm.verts.new((a, -.0035, c)) for a, _, c in t]
        bm.faces.new(A[::-1]); bm.faces.new(B)
        for i in range(5): bm.faces.new((A[i], A[(i + 1) % 5], B[(i + 1) % 5], B[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = dari_bm("gunting_bilah", bm, LG, T((0, .004 * x, 0)), mulus=False, induk=q)
        kapsul((0, 0, 0), (0, 0, -.07), .011, .010, PL, .7, q).name = "gunting_gagang"; cincin((-.012 * x, 0, -.108), .038, .0105, PL, q, (0, 1, 0))
    tabung((0, -.011, 0), (0, .011, 0), .010, LG, s, 20)
    s.matrix_world = T((-.33, -.78, KARPET + .155)) @ R(28, "Z") @ R(24, "X")
    return g, s


def kucing_lompat(kc, w, v, z0):
    """Mengintai di atas kulkas, bergoyang, lalu melompat. Mengikuti waktu dunia."""
    L0 = V((KULKAS.x, KULKAS.y, z0 + .203)); u = max(0, min(1, (w - 8.28) / (TABRAK - 8.28))); lj = halus(8.24, 8.5, w); intai = halus(7.0, 7.5, v) * (1 - lj)
    p = L0.lerp(TKC, u) + V((0, 0, .42 * 4 * u * (1 - u) * .5)) + (V((.55, -.14, -.12)) * max(0, w - TABRAK) * .5)
    d = kunci(w, (8.2, V((.72, -.70, -.02))), (8.6, V((.60, -.80, .22))), (9.0, V((.62, -.78, -.12))), (TABRAK, V((.93, -.22, -.08))))
    g = 7 * intai * math.sin(v * 25)
    M = T(p + V((0, 0, -.02 * intai))) @ d.to_track_quat("X", "Z").to_matrix().to_4x4() @ R(g, "X")
    kc.atur(M, lj, w * (2.2 + 7 * intai), kedip=kedip(v, 1.3, 3.4, 5.6), kaget=kunci(w, (6.6, 0), (7.4, .25), (8.3, .25), (TABRAK, .12), (TABRAK + .35, .75)), kepala=(kunci(v, (0, 8), (7, 8), (7.5, 14), (8.3, 0)), g * .5, kunci(v, (.4, 0), (1.1, 12), (2.2, -6), (6.8, 0))))
    return M


def dapur1(T0=0.0, T1=17.3):
    latar, o, kc, (cg, ck), cp = ruang(), hero(), putih(), cangkir(bahan("keramik", "#E2453A", .18, Coat_Weight=.8)), Cipratan(34)
    gunting_lantai(); z0 = tinggi_kulkas(); uap = Asap((0, 0, 0), .24, .014, 3, .34)
    JAM = V((.18, 1.70, 2.36)); PUSAT = V((-.02, -.32, 1.0)); kk = lambda v: kc.kp.matrix_world.translation
    kepala = lambda v: o.MK.translation + V((0, -.2, 0))
    def orbit(v):
        u = halus(13.5, 17.6, v); a = math.radians(-99 + 43 * u); r = 1.95 - .25 * u; return PUSAT + V((r * math.cos(a), r * math.sin(a), -.02 + .30 * u))
    S = [(0, (21, 24), 3.2, (-1.74, 1.69, 2.54), (-1.70, 1.65, 2.44), (-.42, .40, .66), (-.40, .38, .64), kepala, (3, 0)),
         (2.35, 42, 2.4, (.30, -1.55, .92), (.18, -1.32, .98), (-.02, -.10, 1.03), (-.02, -.12, 1.05), (0, -.35, .95), (-2, 1)),
         (4.35, (27, 33), 2.0, (.78, -1.62, 1.24), (.66, -1.42, 1.26), (-.18, .30, 1.10), (-.26, .40, 1.14), lambda v: kepala(v) if v < 6.15 else kk(v), (0, 0), "halus"),
         (7.10, (46, 58), 2.4, (-.62, .02, z0 + .30), (-.70, .16, z0 + .30), lambda v: kk(v) + V((0, 0, -.03)), lambda v: kk(v) + V((0, 0, -.02)), kk, (-3, 0)),
         (8.18, 23, 3.6, (.10, -2.55, 1.05), (-.06, -2.05, 1.05), (-.55, .35, 1.12), (-.12, -.15, 1.02), kk, (4, -2), "halus"),
         (9.72, 33, 3.2, (.42, -1.62, .90), (.04, -1.78, .98), (.05, -.22, 1.04), (.02, -.25, 1.03), (0, -.40, 1.0), (-6, 5), "lurus"),
         (12.26, (52, 60), 3.5, (.34, .42, 2.26), (.30, .52, 2.28), JAM, JAM, JAM, (3, 0)),
         (13.62, 31, 4.5, orbit, orbit, PUSAT, PUSAT, PUSAT, (-3, 3), "lurus")]
    kam, pot, k = syuting(T0, T1, S, [(TABRAK, .035, .5), (HENTI, .012, .4)])
    def pada(t):
        v = round(t + T0, 5); w = W(v); latar(w, v, 1.6 * math.sin(v * 40) * math.exp(-max(0, v - HENTI) * 3) * (v > HENTI)); fl = halus(TABRAK, TABRAK + .42, w)
        M = kucing_lompat(kc, w, v, z0); goy = math.sin(w * 2.6) * (1 - halus(4.2, 5.0, v))
        # cangkir: di dada, dihirup, diangkat ke mulut, lalu tersenggol
        C0, C1, C2 = V((0, -.28, .70)), V((0, -.33, .79)), V((0, -.292, .945))
        C = kunci(v, (.8, C0), (2.0, C1), (4.7, C1), (6.1, C2)) + V((.012 * goy, 0, .006 * math.sin(w * 5.2)))
        mr = kunci(v, (5.6, 0), (6.6, -13), (9.4, -16))
        Mc = T(C.lerp(CKNOCK, fl)) @ R(40 * fl, "Y") @ R(mr * (1 - fl), "X") @ R(200, "Z"); cg.matrix_world = Mc
        ck.hide_render = fl > .1; uap.perbarui(w, Mc @ V((0, 0, .11)), (1 - fl)); cp.atur(C.lerp(CKNOCK, fl) + V((.075, .01, .115)), 1.0 * halus(TABRAK + .02, WE + .10, w) * 1.35 if w > TABRAK + .02 else 0)
        # tubuh
        kn, kr = Mc @ V((0, 0, .055)) + V((-.112, .02, 0)), Mc @ V((0, 0, .055)) + V((.112, .02, 0))
        kn = kn.lerp(V((-.02, -.365, .84)), fl); kr = kr.lerp(V((.40, -.20, 1.06)), fl)
        mata = kunci(v, (13.9, V((-.05, -.45, 0))), (14.05, V((-.9, -.25, 0))), (14.9, V((-.9, -.25, 0))), (15.05, V((.8, -.1, 0))), (16.0, V((.8, -.1, 0))), (16.15, V((0, 0, 0)))) if v > 13.6 else V((-.25, -.4, 0)) * fl
        rp = rupa(v, (0, "senyum"), (1.7, "nikmat"), (3.9, "senyum"), (5.5, "nikmat")) if fl <= 0 else campur("nikmat", "kaget", fl * 1.6)
        ang = kunci(v, (.6, 4), (1.8, 12), (3.6, 10), (4.4, 0), (6.4, -7)); o.atur(H0, arah=kunci(v, (4.0, 0), (4.8, 9), (8.0, 9), (8.3, 0)) * (1 - fl) - 4 * fl, miring=-6 * fl, samping=2.4 * goy, gepeng=.012 * math.sin(w * 5.2) * (1 - fl), kepala=(ang * (1 - fl) + 4 * fl, 4 * fl, 4 * goy - 4 * fl), kiri=kr, kanan=kn, wajah=rp, lirik=mata.xy, kedip=kedip(v, .7, 14.5, 15.6, 16.6), siku=(.85, .45, -.3))
        kam(v)
    pada.periksa = cek(T0, pot, [o], wajah=[(2.5, 4.2, o), (4.5, 6.1, o), (10.0, 12.2, o), (14.4, 17.2, o)], boleh=[("tangan", "hw_putih"), ("muka", "cangkir")], abaikan=["hw_"], muncul=["cangkir_kopi"])
    return pada, T1 - T0


def dapur2(T0=17.3, T1=27.3):
    latar, o, kc, (cg, ck), cp = ruang(), hero(), putih(), cangkir(bahan("keramik", "#E2453A", .18, Coat_Weight=.8)), Cipratan(34)
    gunting_lantai(); z0 = tinggi_kulkas(); latar(WE); M = kucing_lompat(kc, WE, 20, z0); cp.atur(CKNOCK + V((.075, .01, .115)), halus(TABRAK + .02, WE + .10, WE) * 1.35); ck.hide_render = True; cg.matrix_world = T(CKNOCK) @ R(40, "Y") @ R(200, "Z")
    TT = V((.05, -.175, 1.0)); tt = bola(TT, .024, bahan("kopi-cair"), seg=32); tt.name = "kopi_tetes"; riak = [cincin((0, 0, 0), .03, .0008, bahan_nyala("riak", "#FFE9C9", 1.3, .6)) for _ in range(3)]
    kepala = lambda v: o.MK.translation + V((0, -.2, 0)); kpk = kc.kp.matrix_world.translation.copy()
    S = [(17.3, 34, 3.2, (.12, -2.30, 1.22), (.06, -1.80, 1.20), (-.02, .1, 1.06), (0, .3, 1.08), kepala, (0, 0)),
         (19.55, (44, 56), 2.6, (.02, -1.55, 1.18), (.02, -1.42, 1.17), (.01, .3, 1.16), (.01, .3, 1.15), kepala, (0, 7)),
         (21.2, (36, 43), 2.8, (-.02, -1.14, 1.56), (.02, -1.04, 1.50), (.05, -.06, 1.03), (.05, -.08, 1.02), TT, (-3, 2)),
         (23.72, 31, 3.6, (.10, -1.95, .90), (.02, -1.72, .98), (-.10, -.10, 1.06), (-.10, -.10, 1.08), kepala, (4, -2))]
    kam, pot, k = syuting(T0, T1, S)
    A, B, Cc = V((-.02, .06, KARPET)), V((.0, .42, .009)), V((.0, .25, .009))
    def pada(t):
        v = round(t + T0, 5); lk = loncat(v, 17.72, 18.08, A, B) if v < 21.2 else Cc if v < 23.72 else V((.06, .26, .009))
        arah = kunci(v, (17.5, -4), (18.2, 0)) - 18 * (v >= 23.72); P = T(lk) @ R(arah, "Z"); lep = halus(17.35, 17.75, v)
        kn, kr = V((-.02, -.365, .84)).lerp(P @ V((-.40, -.16, .92 + .02 * math.sin(v * 3))), lep), V((.40, -.20, 1.06)).lerp(P @ V((.40, -.16, .94 + .02 * math.sin(v * 3 + 1))), lep)
        garuk = halus(19.6, 19.95, v) * (1 - halus(20.9, 21.15, v)); kr = kr.lerp(P @ V((.372, -.05, 1.17 + .02 * math.sin(v * 22))), garuk)
        dekat = halus(21.35, 21.85, v) * (1 - halus(23.2, 23.6, v)); sentuh = TT + V((-.052, .035, -.028)) + V((-.05, .03, 0)) * (1 - halus(21.7, 21.95, v)); kn = kn.lerp(sentuh, dekat)
        lm = halus(23.95, 24.4, v); kn = kn.lerp(P @ V((-.20 + .08 * math.sin(v * 9), -.43, .93)), lm)
        geser = V((.012, -.004, .003)) * halus(21.93, 22.2, v); getar = .13 * math.sin((v - 21.93) * 26) * math.exp(-max(0, v - 21.93) * 3.2) * (v > 21.93)
        tt.hide_render = not 21.2 <= v < 23.72; tt.matrix_world = T(TT + geser) @ Matrix.Diagonal((1 + getar, 1 - getar * .5, 1 - getar, 1))
        for i, r in enumerate(riak):
            z = v - 21.95 - .20 * i; r.matrix_world = T(TT + geser) @ (V((0, -.9, .5)).normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()) @ Matrix.Scale(max(.0001, .7 + 3.6 * halus(0, .9, z)) if 0 < z < .9 else .0001, 4)
        mulut = rupa(v, (17.3, "kaget"), (18.9, "bingung"), (20.02, "kaget"), (20.75, "bingung"), (21.9, "kaget"), (22.7, "bingung"), (24.9, "kaget"), (26.4, "bingung"), lama=.14)
        if 20.05 < v < 20.75: mulut = campur("bingung", "kaget", .55 + .45 * math.sin((v - 20.05) * 17))
        lr = kunci(v, (18.0, V((-.1, -.4, 0))), (18.5, V((.7, 0, 0))), (18.95, V((-.7, 0, 0))), (19.5, V((0, 0, 0))), (21.3, V((.15, -.75, 0))), (23.2, V((.15, -.75, 0))), (23.9, V((-.5, -.1, 0))))
        o.atur(lk, arah, miring=kunci(v, (17.4, -6), (18.2, -3), (21.0, 0), (21.8, 4), (23.4, 3), (24.0, 7)), kepala=(kunci(v, (21.2, 0), (21.8, 9), (23.2, 9), (23.8, 2)), kunci(v, (18.3, 0), (18.6, 32), (19.1, -32), (19.5, 0)), kunci(v, (19.6, 0), (20.1, 12), (20.9, 10), (21.3, 0), (25.6, 0), (26.1, -9))), kiri=kr, kanan=kn, wajah=mulut, lirik=lr.xy, kedip=kedip(v, 17.9, 18.75, 19.4, 20.9, 22.5, 24.6, 26.0), siku=(.85, .45, -.3))
        kam(v)
    pada.periksa = cek(T0, pot, [o], wajah=[(17.6, 21.1, o), (24.4, 27.2, o)], boleh=[("tangan", "hw_putih"), ("telapak_tangan", "muka")], abaikan=["hw_"])
    return pada, T1 - T0

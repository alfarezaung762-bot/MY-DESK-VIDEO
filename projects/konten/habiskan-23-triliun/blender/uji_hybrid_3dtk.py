"""Uji animasi 3.5 detik (105 frame, 1080x1920, 30 fps) gaya HYBRID 2D-IN-3D di Blender 5.2 EEVEE:
Menggabungkan 3 referensi pemilik:
1. Kita Bedah (ohH_5i9g9Js): aspal basah PBR memantulkan cahaya, kabut malam biru dalam, lampu jalan & mobil lewat di belakang.
2. Segment Zero (t62JpTmUGNs): karakter 2D bold-outline stick-limb hidup di dalam dunia 3D PBR.
3. Garis Pustaka (xhEisGL4rRU): suasana Indonesia hangat penuh properti kecil (gerobak kayu, spanduk, kopi mengepul, gorengan, nasi kucing, jam 23:40 berkedip, kunang/debu hangat) + akting halus tanpa lip-sync.

Pakai:
  tools\\blender\\blender.exe -b --factory-startup --python-exit-code 1 -P projects\\konten\\habiskan-23-triliun\\blender\\uji_hybrid_3dtk.py -- <folder_frame> <W> <H> <sampel> <durasi>
"""
import os, sys, math, random, time
DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
import dasar
from dasar import *

SPR = os.path.join(DIR, "sprites_uji")


def bahan_gambar(nama, berkas, nyala=0.18, transparan=True):
    """Membuat bahan gambar PNG (dengan alpha tajam) untuk sprite 2D atau spanduk."""
    m = bpy.data.materials.new(nama)
    nt = dasar._pohon(m)
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(SPR, berkas), check_existing=True)
    img.alpha_mode = "STRAIGHT"
    tex.image = img
    tex.extension = "CLIP"
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    b.inputs["Roughness"].default_value = 0.88
    b.inputs["Specular IOR Level"].default_value = 0.08
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"])
    if nyala > 0:
        b.inputs["Emission Strength"].default_value = nyala
        nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
    if transparan:
        nt.links.new(tex.outputs["Alpha"], b.inputs["Alpha"])
        m.surface_render_method = "BLENDED"
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m


def bidang_gambar(nama, w, h, m, p=(0, 0, 0), rot=(90, 0, 0), induk=None):
    """Bidang tegak UV 0..1 menghadap -Y (pusat bawah di z=0 bila p=(0,0,0))."""
    bm = bmesh.new()
    v1 = bm.verts.new((-w / 2, -h / 2, 0))
    v2 = bm.verts.new((w / 2, -h / 2, 0))
    v3 = bm.verts.new((w / 2, h / 2, 0))
    v4 = bm.verts.new((-w / 2, h / 2, 0))
    f = bm.faces.new((v1, v2, v3, v4))
    uv = bm.loops.layers.uv.new("UVMap")
    for loop, co in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        loop[uv].uv = co
    me = bpy.data.meshes.new(nama)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    o = taut(bpy.data.objects.new(nama, me))
    o.parent = induk
    o.matrix_basis = T(p) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
    return o


def bangun_dunia():
    mulai(23)
    dasar._BAHAN.clear()
    langit("#081224", "#1A3256", awan=(0.55, 0.80), kuat=0.35)

    # 1. Aspal jalan basah realistis (roughness rendah di genangan agar memantulkan lampu seperti Kita Bedah!)
    ASPAL = bahan("aspal-hybrid", "#1C222B", 0.24, "#0E1319", 6.5, 0.26, regang=(1.0, 1.0, 1.0), ao=0.55, ao_jarak=0.65, kasar_var=0.22, Coat_Weight=0.72)
    MARKA = bahan("marka-jalan", "#DCD8CE", 0.55, "#B7B2A6", 12, 0.14, ao=0.35)
    TROTOAR = bahan("trotoar-hybrid", "#5B6470", 0.58, "#3B424C", 9.0, 0.24, ao=0.65, ao_jarak=0.55, kasar_var=0.20, Coat_Weight=0.25)
    TEMBOK = bahan("tembok-hybrid", "#303948", 0.86, "#1E2530", 5.5, 0.28, ao=0.68, ao_jarak=0.8)

    kotak((0, 1.0, -0.05), (36, 42, 0.1), ASPAL, tumpul=0)
    # Garis marka jalan putus-putus di depan
    for mx in range(-12, 16, 4):
        kotak((mx, -2.1, 0.004), (1.7, 0.14, 0.008), MARKA, tumpul=0)
    # Trotoar berubin + tembok kota belakang
    kotak((0, 1.75, 0.04), (32, 4.0, 0.16), TROTOAR, tumpul=0.02)
    kotak((0, 3.85, 1.9), (32, 0.35, 3.9), TEMBOK, tumpul=0)
    # Pagar / tiang listrik & kabel jalanan Indonesia di latar belakang
    TIANG = bahan("tiang-listrik", "#252B33", 0.48, Metallic=0.72, ao=0.5)
    for tx in (-2.9, 3.4):
        tabung((tx, 2.7, 0.1), (tx, 2.7, 5.2), 0.065, TIANG, seg=16, tumpul=0)
    kapsul((-2.9, 2.7, 4.85), (-2.1, 2.1, 4.95), 0.042, 0.032, TIANG, 1, None, 12)
    bola((-2.06, 2.06, 4.88), 0.095, bahan_nyala("lampu-jalan-h", "#9CD0FF", 16.0), seg=16)
    tali([(-2.9, 2.7, 4.5), (0.2, 2.85, 4.05), (3.4, 2.7, 4.5)], 0.012, TIANG)
    tali([(-2.9, 2.7, 4.3), (0.2, 2.85, 3.88), (3.4, 2.7, 4.3)], 0.010, TIANG)

    # Pohon bercabang organik (DhcMJ8itjJC fractal branching) di sisi kanan
    BATANG = bahan("batang-h", "#44301E", 0.88, "#291B10", 14, 0.38, regang=(1, 1, 6), ao=0.65)
    DAUN = bahan("daun-h", "#204A31", 0.78, "#14311F", 12, 0.24, ao=0.55)
    for p1, p2, r1, r2 in (
        ((2.15, 2.45, 0.1), (1.98, 2.28, 2.55), 0.16, 0.10),
        ((1.98, 2.28, 2.15), (1.28, 2.0, 3.15), 0.085, 0.035),
        ((1.98, 2.28, 2.35), (2.68, 2.1, 3.35), 0.08, 0.032),
        ((1.98, 2.28, 2.25), (1.92, 2.78, 3.25), 0.07, 0.03),
    ):
        kapsul(p1, p2, r1, r2, BATANG, 1, None, 16)
    for px, py, pz, r in (
        (1.22, 1.98, 3.22, 0.56), (1.78, 2.08, 3.45, 0.72),
        (2.58, 2.12, 3.38, 0.62), (2.02, 2.58, 3.32, 0.54),
        (1.48, 2.38, 2.95, 0.44), (2.25, 1.92, 2.98, 0.48),
    ):
        bola((px, py, pz), r, DAUN, (1.18, 0.96, 0.72), seg=16)

    # 2. Gerobak angkringan kayu kaya detail (Garis Pustaka micro-props!)
    g = kosong("angkringan-h", None, (0.0, 1.28, 0.12))
    KAYU_TUA = bahan("kayu-ang-h", "#7D4F2A", 0.70, "#462A14", 18, 0.34, regang=(1.4, 15.0, 1.4), ao=0.68, ao_jarak=0.45, kasar_var=0.22)
    KAYU_MEJA = bahan("kayu-meja-h", "#A87446", 0.56, "#6F4826", 16, 0.24, regang=(14.0, 1.4, 1.4), ao=0.58, ao_jarak=0.35, kasar_var=0.18)
    TERPAL = bahan("terpal-h", "#1D4D82", 0.74, "#13355C", 8, 0.18, regang=(2, 1, 2), ao=0.52, kasar_var=0.14)
    BESI = bahan("besi-h", "#20242A", 0.34, "#363D46", 16, 0.18, Metallic=0.86, ao=0.5)
    KERTAS = bahan("kertas-h", "#EAD8B3", 0.85, "#CEBD9A", 14, 0.12, ao=0.45)
    KERAMIK = bahan("gelas-h", "#F4F0E8", 0.20, Coat_Weight=0.75)
    KOPI = bahan("kopi-h", "#22130C", 0.06, Coat_Weight=1.0)
    BOHLAM = bahan_nyala("bohlam-h", "#FFBA52", 24.0)

    kotak((0, 0.0, 0.72), (1.82, 0.78, 0.56), KAYU_TUA, induk=g, tumpul=0.014)
    # Papan bilah depan agar terasa buatan tangan
    for i in range(5):
        kotak((0, -0.398, 0.49 + i * 0.112), (1.80, 0.018, 0.098), KAYU_MEJA if i % 2 else KAYU_TUA, induk=g, tumpul=0.004)
    kotak((0, 0.0, 1.025), (1.96, 0.90, 0.052), KAYU_MEJA, induk=g, tumpul=0.012)
    for sx in (-0.83, 0.83):
        for sy in (-0.31, 0.31):
            kotak((sx, sy, 0.22), (0.075, 0.075, 0.44), KAYU_TUA, induk=g, tumpul=0.008)
    # Roda besi berjari-jari
    for sy in (-0.44, 0.44):
        cincin((0.36, sy, 0.28), 0.265, 0.028, BESI, g, (0, 1, 0), 32)
        for a in range(0, 180, 30):
            kotak((0.36, sy, 0.28), (0.50, 0.022, 0.022), BESI, rot=a, induk=g, tumpul=0.004, sumbu="Y")
    # Tiang & atap terpal miring
    for sx in (-0.87, 0.87):
        for sy in (-0.39, 0.39):
            h = 1.22 if sy < 0 else 1.04
            kotak((sx, sy, 1.05 + h / 2), (0.056, 0.056, h), KAYU_TUA, induk=g, tumpul=0.006)
    atap = kotak((0, 0.02, 2.20), (2.34, 1.54, 0.05), TERPAL, induk=g, tumpul=0.015)
    atap.rotation_euler = (math.radians(-11), 0, 0)

    # Etalase rangka kayu terbuka dengan kaca bening (Alpha tipis — bebas noise!)
    KACA = bahan("kaca-h", "#E4F2FC", 0.05, Alpha=0.14, Coat_Weight=1.0, ao=0.0)
    KACA.surface_render_method = "BLENDED"
    kotak((0.55, 0.12, 1.22), (0.58, 0.36, 0.32), KACA, induk=g, tumpul=0.004)
    for sx in (0.27, 0.83):
        for sy in (-0.05, 0.29):
            kotak((sx, sy, 1.22), (0.03, 0.03, 0.34), KAYU_TUA, induk=g, tumpul=0.004)
    kotak((0.55, 0.12, 1.38), (0.60, 0.38, 0.03), KAYU_TUA, induk=g, tumpul=0.004)
    NAMPAN = bahan("nampan-h", "#9BA3AC", 0.28, Metallic=0.88)
    tabung((0.18, -0.15, 1.05), (0.18, -0.15, 1.08), 0.19, NAMPAN, g, 28, 0.1)
    GORENG = bahan("goreng-h", "#CA7A2A", 0.80, "#8E4B15", 22, 0.35)
    for dx, dy in ((-0.07, 0.02), (0.02, 0.05), (0.07, -0.04), (-0.03, -0.06)):
        kotak((0.18 + dx, -0.15 + dy, 1.105), (0.085, 0.06, 0.032), GORENG, rot=dx * 220, induk=g, tumpul=0.012)
    for i in range(4):
        kotak((0.49 + (i % 2) * 0.16, 0.04 + (i // 2) * 0.12, 1.095), (0.12, 0.085, 0.06), KERTAS, rot=(i - 1.5) * 10, induk=g, tumpul=0.016)
    # Teko besi mengilap + 2 cangkir kopi panas
    tabung((-0.56, -0.22, 1.05), (-0.56, -0.22, 1.30), 0.092, BESI, g, 28, 0.12, r2=0.072)
    for gx in (-0.16, 0.02):
        tabung((gx, -0.26, 1.05), (gx, -0.26, 1.16), 0.039, KERAMIK, g, 24, 0.1, r2=0.045)
        tabung((gx, -0.26, 1.152), (gx, -0.26, 1.16), 0.038, KOPI, g, 20, 0)

    # Bohlam gantung + bangku kayu panjang
    tali([(0.0, -0.22, 2.22), (0.0, -0.22, 1.92)], 0.006, BESI, induk=g)
    bola((0.0, -0.22, 1.87), 0.062, BOHLAM, induk=g, seg=20)
    kotak((-0.05, -0.94, 0.44), (1.82, 0.34, 0.056), KAYU_MEJA, induk=g, tumpul=0.01)
    for bx in (-0.75, 0.65):
        kotak((bx, -0.94, 0.21), (0.08, 0.28, 0.42), KAYU_TUA, induk=g, tumpul=0.008)

    # Spanduk kain cetak tajam PNG (Garis Pustaka signage feel!)
    m_sp = bahan_gambar("spanduk-png", "spanduk.png", nyala=0.42, transparan=False)
    bidang_gambar("spanduk", 1.72, 0.37, m_sp, p=(0.0, -0.45, 2.10), rot=(90, 0, 0), induk=g)

    # Jam digital "23:40" berkedip tanda ':' setiap 0.5 detik di bawah kiri spanduk
    m_jam_on = bahan_gambar("jam-on", "jam_on.png", nyala=2.6, transparan=False)
    m_jam_off = bahan_gambar("jam-off", "jam_off.png", nyala=2.6, transparan=False)
    jam_on = bidang_gambar("jam-on", 0.40, 0.156, m_jam_on, p=(-0.60, -0.46, 1.80), rot=(90, 0, 8), induk=g)
    jam_off = bidang_gambar("jam-off", 0.40, 0.156, m_jam_off, p=(-0.60, -0.46, 1.80), rot=(90, 0, 8), induk=g)

    # 3. KARAKTER 2D BOLD-OUTLINE DI DALAM DUNIA 3D (Segment Zero + Garis Pustaka!)
    mk_smile = bahan_gambar("k-smile", "kakek_smile.png", nyala=0.22, transparan=True)
    mk_blink = bahan_gambar("k-blink", "kakek_blink.png", nyala=0.22, transparan=True)
    mk_nod = bahan_gambar("k-nod", "kakek_nod.png", nyala=0.22, transparan=True)
    k_smile = bidang_gambar("kakek-smile", 0.96, 1.35, mk_smile, p=(-0.22, 1.62, 1.40), rot=(90, 0, 14))
    k_blink = bidang_gambar("kakek-blink", 0.96, 1.35, mk_blink, p=(-0.22, 1.62, 1.40), rot=(90, 0, 14))
    k_nod = bidang_gambar("kakek-nod", 0.96, 1.35, mk_nod, p=(-0.22, 1.62, 1.40), rot=(90, 0, 14))

    mh_wave = bahan_gambar("h-wave", "hero_wave.png", nyala=0.20, transparan=True)
    mh_blink = bahan_gambar("h-blink", "hero_blink.png", nyala=0.20, transparan=True)
    mh_idle = bahan_gambar("h-idle", "hero_idle.png", nyala=0.20, transparan=True)
    h_wave = bidang_gambar("hero-wave", 0.96, 1.80, mh_wave, p=(0.56, -0.14, 0.952), rot=(90, 0, -16))
    h_blink = bidang_gambar("hero-blink", 0.96, 1.80, mh_blink, p=(0.56, -0.14, 0.952), rot=(90, 0, -16))
    h_idle = bidang_gambar("hero-idle", 0.96, 1.80, mh_idle, p=(0.56, -0.14, 0.952), rot=(90, 0, -16))
    # Bayangan kontak lembut di bawah sepatu tokoh utama (biar menapak mantap!)
    m_bay = bahan_nyala("bay-kaki", "#0A0D14", 0.0, 0.30)
    bola((0.56, -0.14, 0.124), 0.32, m_bay, (1.1, 0.45, 0.01), seg=18)

    # 4. Uap kopi lembut naik terus (hidup!)
    m_uap = bahan_nyala("uap-hybrid", "#FFF2DF", 0.52, 0.04)
    uap_list = []
    for gx in (-0.16, 0.02):
        for i in range(6):
            o = bola((gx, 1.28 - 0.26, 1.32), 0.022, m_uap, (1.2, 0.8, 1.6), seg=10)
            uap_list.append((o, gx, i / 6.0))

    # 5. Debu / kunang hangat sangat halus di sekitar bohlam
    m_debu = bahan_nyala("debu-hangat", "#FFD98E", 3.2, 0.55)
    rng = random.Random(7)
    debu_list = []
    for i in range(14):
        p0 = V((rng.uniform(-1.0, 1.0), rng.uniform(0.3, 1.8), rng.uniform(1.0, 2.25)))
        o = bola(p0, rng.uniform(0.004, 0.008), m_debu, seg=8)
        debu_list.append((o, p0, rng.uniform(0, 6.28), rng.uniform(0.8, 1.8)))

    # 6. Sorotan lampu mobil melintas (tanpa badan mobil menghalangi kamera!)
    lampu_mobil = lampu((-8.0, -2.6, 0.75), (0.0, 1.2, 0.55), 0.0, 0.85, "#FFF0D4")
    lampu_rem = lampu((-8.0, -2.6, 0.65), (0.0, 1.2, 0.45), 0.0, 0.75, "#FF453A")

    # 7. Pencahayaan sinematik hangat vs biru malam + volumetric god ray + Fog Glow bloom!
    lamp_utama = lampu((0.0, 1.06, 1.96), (0.0, 1.1, 0.65), 340, 0.6, "#FFB452")
    lampu((0.0, -0.8, 1.45), (0.25, 0.5, 1.1), 85, 1.8, "#FFD7A3")   # fill lembut wajah
    lampu((-2.06, 2.06, 4.75), (-0.4, 0.6, 0.1), 360, 0.95, "#78B2FF") # lampu jalan biru dingin
    lampu((1.6, -2.3, 0.8), (0.0, -1.8, 0.1), 40, 1.4, "#4A78B8")      # pantulan biru jalan
    matahari(0.50, "#5982BD", (54, 0, -40), 6.0)

    kabut_air("#FFB968", rapat=0.011, akhir=14, kotak_=((-1.5, -0.1, 0.18), (1.5, 2.5, 2.4)))
    pasang_bloom(kuat=0.65, batas=0.92, ukuran=0.65)

    kam = Kamera(lensa=34, bukaan=3.2)

    def perbarui(t):
        # Jam 23:40 kedip setiap 0.5 dtk
        kedip_jam = (int(t * 2) % 2) == 0
        jam_on.hide_render = not kedip_jam
        jam_off.hide_render = kedip_jam

        # Gerak bernapas & akting halus karakter 2D (tanpa lip-sync!)
        skala_h = 1.0 + 0.015 * (0.5 + 0.5 * math.sin(t * 2.4))
        z_h = 0.127 + skala_h * 0.825
        napas_k = 0.014 * math.sin(t * 2.0 + 0.8)
        blink_h = (1.15 < t < 1.29) or (2.95 < t < 3.09)
        blink_k = (0.55 < t < 0.69) or (2.35 < t < 2.49)
        wave_h = 0.85 < t < 2.75
        nod_k = 1.45 < t < 2.40

        for o in (h_wave, h_blink, h_idle):
            o.location = (0.56, -0.14, z_h)
            o.scale = (1.0, skala_h, 1.0)
            o.rotation_euler = (math.radians(90), math.radians(0.6 * math.sin(t * 1.9)), math.radians(-16))
        h_blink.hide_render = not blink_h
        h_wave.hide_render = blink_h or (not wave_h)
        h_idle.hide_render = blink_h or wave_h

        for o in (k_smile, k_blink, k_nod):
            o.location = (-0.22, 1.62, 1.40 + napas_k)
            o.rotation_euler = (math.radians(90), math.radians(1.2 * math.sin(t * 1.6 + 1.1)), math.radians(14))
        k_blink.hide_render = not blink_k
        k_nod.hide_render = blink_k or (not nod_k)
        k_smile.hide_render = blink_k or nod_k

        # Bohlam sedikit berdenyut hangat (suasana hidup!)
        lamp_utama.data.energy = 340 + 18 * math.sin(t * 6.5) + 10 * math.sin(t * 13.0)

        # Uap kopi naik bergoyang
        for o, gx, ph in uap_list:
            u = (t * 0.42 + ph) % 1.0
            o.location = (gx + 0.032 * math.sin(u * 5.0 + ph * 6.28), 1.28 - 0.26, 1.30 + u * 0.46)
            sc_u = 0.65 + u * 1.45
            o.scale = (sc_u * 1.2, sc_u * 0.8, sc_u * 1.6)

        # Partikel debu hangat melayang
        for o, p0, ph, sp in debu_list:
            o.location = p0 + V((0.08 * math.sin(t * sp + ph), 0.06 * math.cos(t * 0.9 * sp + ph), 0.14 * ((t * 0.12 * sp + ph) % 1.0)))

        # Sapuan sorot lampu mobil melintas di aspal basah tanpa menghalangi tokoh!
        u_m = (t - 0.5) / 2.5
        if 0.0 <= u_m <= 1.0:
            fade = math.sin(u_m * PI)
            xm = -6.0 + u_m * 12.0
            lampu_mobil.matrix_world = T((xm, -2.6, 0.72)) @ (V((xm + 2.2, 1.2, 0.45)) - V((xm, -2.6, 0.72))).to_track_quat("-Z", "Y").to_matrix().to_4x4()
            lampu_mobil.data.energy = 260 * fade
            lampu_rem.matrix_world = T((xm - 1.6, -2.6, 0.62)) @ (V((xm - 0.2, 1.2, 0.35)) - V((xm - 1.6, -2.6, 0.62))).to_track_quat("-Z", "Y").to_matrix().to_4x4()
            lampu_rem.data.energy = 110 * fade
        else:
            lampu_mobil.data.energy = 0.0
            lampu_rem.data.energy = 0.0

        # Kamera dolly-in halus + sway lembut, menampilkan pantulan aspal basah di bawah!
        u = halus(0.0, 3.5, t)
        mata = V((-0.52, -5.12, 1.44)).lerp(V((-0.38, -4.48, 1.38)), u) + V((0.03 * math.sin(t * 1.1), 0, 0.015 * math.cos(t * 1.4)))
        target = V((0.12, 1.05, 1.24)).lerp(V((0.16, 1.05, 1.22)), u)
        kam.lihat(mata, target, fokus=(0.18, 0.65, 1.22))

    return perbarui


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    folder, W, H, sampel, durasi = os.path.abspath(a[0]), int(a[1]), int(a[2]), int(a[3]), float(a[4])
    os.makedirs(folder, exist_ok=True)
    perbarui = bangun_dunia()
    siapkan(W, H, sampel, pantulan=True)
    bpy.context.scene["terang"] = 0.34
    bpy.context.scene.view_settings.exposure = 0.34
    sc = bpy.context.scene
    t0 = time.time()
    n_frame = round(durasi * FPS)
    for f in range(n_frame):
        out = os.path.join(folder, f"{f + 1:04d}.png")
        if not os.path.exists(out):
            perbarui(f / FPS)
            sc.render.filepath = out
            bpy.ops.render.render(write_still=True)
    print(f"OK HYBRID {n_frame} frame ({W}x{H}, {sampel} spp) dalam {time.time() - t0:.1f} dtk", flush=True)

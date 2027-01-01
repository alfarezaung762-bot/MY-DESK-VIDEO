"""Semua cahaya 3D Real Setup 1 di satu tempat. Setiap suasana sudah dipakai di video yang jadi, jadi angkanya jangan dikarang ulang.

    from cahaya import suasana
    suasana("mendung bersalju")        # sama dengan memanggil pagi()

| Suasana | Fungsi | Pernah dipakai |
|---|---|---|
| siang cerah | siang() | hentikan-waktu |
| mendung bersalju | pagi() | indonesia-hujan-salju |
| hutan berkabut | cahaya_hutan() | tertinggal-di-gunung |
| senja | cahaya_senja() | tertinggal-di-gunung |
| malam hutan | cahaya_malam() | tertinggal-di-gunung |
| malam kampung | malam() | malam-tahun-baru |
| dalam rumah | dalam_rumah() | hentikan-waktu |
| diagram | studio() | indonesia-hujan-salju |

Panggil satu saja per adegan. Di malam hari, akhiri adegannya dengan hemat_bayangan([lampu_utama]): 17 lampu berbayang memakan 11,5 detik per frame, 2 lampu 4,5 detik.
"""
from aset import langit_foto
from dasar import *


# ------------------------------------------------------------ alat
def bloom(kuat=.5, batas=1.0, ukuran=.55):
    """Pendar di sekitar benda yang menyala, lewat compositor. Kuat paling banyak ,5."""
    sc = bpy.context.scene; ng = bpy.data.node_groups.new("bloom", "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor"); sc.compositing_node_group = ng; sc.render.hair_type = "STRIP"
    rl, gl, out = ng.nodes.new("CompositorNodeRLayers"), ng.nodes.new("CompositorNodeGlare"), ng.nodes.new("NodeGroupOutput")
    for k, v in (("Type", "Bloom"), ("Quality", "High"), ("Threshold", batas), ("Strength", kuat), ("Size", ukuran)):
        if k in gl.inputs:
            try: gl.inputs[k].default_value = v
            except TypeError: print("bloom:", k, "tidak menerima", v)
    ng.links.new(rl.outputs["Image"], gl.inputs["Image"]); ng.links.new(gl.outputs["Image"], out.inputs["Image"])


def titik_lampu(p, energi, warna="#FFB45E", jari=.06):
    """Satu bohlam kecil. Bayangannya hanya dihitung kalau energinya di atas 12."""
    a = bpy.data.lights.new("lampu", "POINT"); a.energy, a.color, a.shadow_soft_size = energi, hx(warna), jari; a.use_shadow = energi > 12  # bohlam kecil tanpa bayangan: jauh lebih ringan
    o = taut(bpy.data.objects.new("lampu", a)); o.location = p
    return o


def nyala(nama, warna, kuat):
    """Bahan yang bersinar sendiri dan tetap menerima cahaya: bohlam, lampu rem, jendela."""
    m = bahan(nama, warna, .4); b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = (*hx(warna), 1), kuat
    return m


def hemat_bayangan(utama=(), jauh=9.0, pusat=(0, 0, 0)):
    """Panggil di akhir pembuatan adegan. Hanya bulan dan lampu 'utama' yang berbayang: tiap lampu berbayang menambah
    sekitar setengah detik per frame. Benda yang jauh dari pusat tidak ikut dihitung bayangannya."""
    for o in bpy.data.objects:
        if o.type == "LIGHT": o.data.use_shadow = o.data.type == "SUN" or o in utama
        elif o.type == "MESH" and o.visible_shadow and (o.matrix_world.translation - V(pusat)).length > jauh and o.name.startswith(("warga", "rumah", "gedung", "patung")): o.visible_shadow = False


# ------------------------------------------------------------ siang
def siang():
    """Siang cerah di kota: langit foto berawan tipis, matahari hangat, dan cahaya isi kebiruan. Dari hentikan-waktu."""
    langit_foto("polyhaven:kloofendal_48d_partly_cloudy_puresky", .85, 200, "2k"); m = matahari(4.6, "#FFEBC8", (52, 0, 40), 1.4); lampu((-3, -5, 4), (0, 3, 1), 90, 4, "#E2F0FF"); bpy.context.scene["terang"] = .30; return m


def pagi(atas="#7F9CBC", bawah="#D5DFEA", kuat=.72, surya=1.9, warna="#F3F6FF", miring=(50, 0, 32), terang=.12):
    """Pagi bersalju: langit pucat, matahari lembut di balik awan, bayangan kebiruan."""
    langit(atas, bawah, (.30, .80), kuat, 3.0); m = matahari(surya, warna, miring, 9); bloom(.22, 1.25, .45); bpy.context.scene["terang"] = terang; bpy.context.scene.eevee.shadow_pool_size = "1024"
    return m


def cahaya_hutan(kuat=.95, surya=3.4, warna="#FFF1D6", atas="#8FB0BE", bawah="#E6EEEC", miring=(52, 0, 28), terang=.18):
    """Pagi berkabut: langit pucat, matahari hangat menembus daun."""
    langit(atas, bawah, None, kuat, 2.0); m = matahari(surya, warna, miring, 4); bloom(.20, 1.3, .5); bpy.context.scene["terang"] = terang; bpy.context.scene.eevee.shadow_pool_size = "1024"; return m


def dalam_rumah():
    """Pagi di dalam rumah: matahari hangat lewat jendela, dua lampu isi dari depan, satu dari belakang. Dari dapur hentikan-waktu.
    Hanya untuk ruangan berdinding tertutup, misalnya kota_siang.ruang(). Di luar ruangan hasilnya terlalu terang dan kuning."""
    langit_foto("polyhaven:garden_nook", .9, 200, "1k"); m = matahari(5.0, "#FFE2B4", (56, 0, -46), 1.2); lampu((-2.2, -2.9, 2.5), (0, 0, 1), 105, 3.2, "#FFF3E2"); lampu((2.4, -1.8, 2.3), (0, .2, 1), 46, 2.6, "#D6EAFF"); lampu((.3, 1.45, 2.4), (0, -.1, 1.1), 42, 1.6, "#FFF6E4"); bpy.context.scene["terang"] = .55; return m


# ------------------------------------------------------------ senja dan malam
def cahaya_senja(kuat=.62):
    """Senja: ufuk jingga, atas biru ungu. Kembalikan matahari rendah."""
    langit("#33406E", "#E79A66", None, kuat, 1.0); m = matahari(1.5, "#FFAE78", (76, 0, 62), 5); bloom(.22, 1.2, .5); sc = bpy.context.scene; sc["terang"] = .46; sc.eevee.shadow_pool_size = "1024"; return m


def malam(kuat=1.0, bulan=.9, ufuk="#4A4C86", tengah="#152A63", atas="#050B2A", bulan_dari=(50, 0, 152)):
    """Langit malam biru tua: gradasi dari cahaya kota di ufuk, bintang tajam di segala ukuran gambar, dan cahaya bulan."""
    w = bpy.data.worlds.new("langit-malam"); bpy.context.scene.world = w
    if not w.node_tree: w.use_nodes = True
    nt = w.node_tree; N, L = nt.nodes.new, nt.links.new; bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc, sx, rp = N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeValToRGB"); L(tc.outputs["Generated"], sx.inputs[0]); L(sx.outputs[2], rp.inputs[0])
    e = rp.color_ramp.elements; e[0].position, e[0].color = 0.0, (*hx(ufuk), 1); e[1].position, e[1].color = .75, (*hx(atas), 1); q = e.new(.24); q.color = (*hx(tengah), 1)
    jumlah = rp.outputs[0]
    for skala, batas, terang, benih in ((70, .050, 9.0, 0), (130, .075, 5.0, 7), (230, .11, 2.6, 13)):          # tiga lapis bintang: besar jarang sampai kecil rapat
        mp, vo, mr, wn, ml = N("ShaderNodeMapping"), N("ShaderNodeTexVoronoi"), N("ShaderNodeMapRange"), N("ShaderNodeMath"), N("ShaderNodeMath")
        mp.inputs["Location"].default_value = (benih, benih * .7, 0); vo.inputs["Scale"].default_value = skala; L(tc.outputs["Generated"], mp.inputs[0]); L(mp.outputs[0], vo.inputs["Vector"])
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value, mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = batas * 1.0, batas * .25, 0, terang; mr.clamp = True; L(vo.outputs["Distance"], mr.inputs["Value"])
        sp = N("ShaderNodeSeparateColor"); L(vo.outputs["Color"], sp.inputs[0]); wn.operation = "POWER"; wn.inputs[1].default_value = 3; L(sp.outputs[0], wn.inputs[0]); ml.operation = "MULTIPLY"; L(mr.outputs[0], ml.inputs[0]); L(wn.outputs[0], ml.inputs[1])
        mx = N("ShaderNodeMix"); mx.data_type, mx.blend_type = "RGBA", "ADD"; mx.inputs[0].default_value = 1; vm = N("ShaderNodeCombineColor")
        for i in range(3): L(ml.outputs[0], vm.inputs[i])
        L(jumlah, mx.inputs[6]); L(vm.outputs[0], mx.inputs[7]); jumlah = mx.outputs[2]
    L(jumlah, bg.inputs[0]); bg.inputs[1].default_value = kuat
    matahari(bulan, "#86A9FF", bulan_dari, 2.0); bloom(); bpy.context.scene.eevee.shadow_pool_size = "2048"  # banyak lampu: jatah bawaan penuh dan bayangan hilang
    bpy.context.scene["terang"] = .35


def cahaya_malam(kuat=1.0, bulan=1.5):
    """Malam di hutan: langit berbintang dan cahaya bulan kebiruan dari belakang.
    Wajah dekat: isi kamera 10, atau tambah satu lampu hangat lembut dari depan, misalnya lampu((-1.3, -2.5, 1.9), (0, 0, 1), 34, .9, "#FFE0B8")."""
    malam(kuat, bulan, "#2E3F72", "#16245A", "#060D2C", (48, 0, 150)); bpy.context.scene["terang"] = .55


# ------------------------------------------------------------ penjelasan dan perubahan cuaca
def studio(lantai="#CFE4F3", atas="#8FC3EA", bawah="#C4DDF0", kuat=.85, surya=2.6):
    """Latar polos untuk adegan penjelasan."""
    pagi(atas, bawah, kuat, surya, "#FFF6E6"); o = kotak((0, 0, -.05), (60, 60, .1), bahan("lantai-studio" + lantai, lantai, .75), tumpul=0); o.name = "lantai"; return o


def cuaca(ml, q, cerah=("#3F9BE0", "#CFEAF7", 1.0, 4.4, "#FFE9C4"), dingin=("#7F9CBC", "#D5DFEA", .72, 1.9, "#F3F6FF")):
    """Langit dan matahari di antara hari cerah (q=0) dan pagi bersalju (q=1)."""
    nt = bpy.context.scene.world.node_tree; r = next(n for n in nt.nodes if n.type == "VALTORGB" and n.color_ramp.elements[1].position > .5 and n.color_ramp.elements[0].position < .01); b = next(n for n in nt.nodes if n.type == "BACKGROUND"); C = lambda i: V(hx(cerah[i])).lerp(V(hx(dingin[i])), q); N = lambda i: cerah[i] + (dingin[i] - cerah[i]) * q
    r.color_ramp.elements[1].color, r.color_ramp.elements[0].color = (*C(0), 1), (*C(1), 1); b.inputs[1].default_value = N(2); ml.data.energy, ml.data.color = N(3), C(4)


# ------------------------------------------------------------ udara dan langit luas
def langit_terang(kali=1.3, bawah=None, atas=None):
    """Langit yang terlihat kamera lebih terang tanpa menambah cahaya di benda. bawah, atas: ganti warna cakrawala dan puncaknya."""
    nt = bpy.context.scene.world.node_tree; b = next(n for n in nt.nodes if n.type == "BACKGROUND"); p, m = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMapRange"); k = b.inputs[1].default_value; m.inputs["To Min"].default_value, m.inputs["To Max"].default_value = k, k * kali; nt.links.new(p.outputs["Is Camera Ray"], m.inputs["Value"]); nt.links.new(m.outputs[0], b.inputs[1])
    r = next(n for n in nt.nodes if n.type == "VALTORGB" and n.color_ramp.elements[1].position > .5 and n.color_ramp.elements[0].position < .01)
    for i, w in ((0, bawah), (1, atas)):
        if w: r.color_ramp.elements[i].color = (*hx(w), 1)


def pudar_jauh(dekat=70.0, jauh=520.0, paling=.80, warna="#D5DFEA", kuat=.74, kecuali=()):
    """Udara berkabut tipis: makin jauh dari kamera, makin menyatu dengan warna langit. Tanpa volume, jadi tidak menambah waktu render."""
    for m in bpy.data.materials:
        nt = m.node_tree
        if not nt or m.get("pudar") or m.surface_render_method == "BLENDED" or m.name.startswith(kecuali or ("//",)): continue
        o = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output), None)
        if not o or not o.inputs[0].links: continue
        N, L = nt.nodes.new, nt.links.new; c, r, e, x = N("ShaderNodeCameraData"), N("ShaderNodeMapRange"), N("ShaderNodeEmission"), N("ShaderNodeMixShader"); r.inputs["From Min"].default_value, r.inputs["From Max"].default_value, r.inputs["To Min"].default_value, r.inputs["To Max"].default_value = dekat, jauh, 0, 1; e.inputs[0].default_value, e.inputs[1].default_value = (*hx(warna), 1), kuat
        q, k = N("ShaderNodeMath"), N("ShaderNodeMath"); q.operation, q.inputs[1].default_value = "POWER", .72; k.operation, k.inputs[1].default_value = "MULTIPLY", paling; L(c.outputs["View Distance"], r.inputs["Value"]); L(r.outputs[0], q.inputs[0]); L(q.outputs[0], k.inputs[0]); s = o.inputs[0].links[0].from_socket; L(k.outputs[0], x.inputs[0]); L(s, x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m["pudar"] = True


SUASANA = {"siang cerah": siang, "mendung bersalju": pagi, "hutan berkabut": cahaya_hutan, "senja": cahaya_senja, "malam hutan": cahaya_malam, "malam kampung": malam, "dalam rumah": dalam_rumah, "diagram": studio}


def suasana(nama, **k):
    """Pilih cahaya dengan nama suasananya. Nama yang salah menyebutkan pilihannya."""
    if nama not in SUASANA: raise SystemExit(f"Suasana '{nama}' tidak ada. Pilihan: {', '.join(SUASANA)}")
    return SUASANA[nama](**k)

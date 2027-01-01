"""Motor matic, mobil, dan ban untuk adegan jalan licin. Semuanya menghadap -Y seperti tokoh."""
from jalan import *


def helm(o, warna="#D8322A"):
    """Helm setengah muka yang mengikuti kepala tokoh."""
    A, B_, C = o.KEPALA; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=28, radius=1); [bm.verts.remove(q) for q in list(bm.verts) if q.co.z < -.20 or (q.co.y < -.30 and q.co.z < .36)]; [setattr(q, "co", V((q.co.x * (A + .055), q.co.y * (B_ + .06), q.co.z * (C + .075)))) for q in bm.verts]
    n = f"tk_{o.nama}_helm"; h = dari_bm(n, bm, bahan("helm" + warna, warna, .18, Coat_Weight=1), induk=o.kepala); m = h.modifiers.new("t", "SOLIDIFY"); m.thickness = .022; return h


class Motor:
    """Motor matic yang bisa dinaiki. M = titik tanah di bawah motor."""
    SADEL, PEGANG, PIJAK = V((0, .25, .60)), V((.235, -.155, .80)), V((.085, -.13, .20))

    def __init__(s):
        s.g = muat("grab3d:scooter", tinggi=1.0); [setattr(c, "name", "motor_" + c.name) for c in s.g.children]; s.r = [(c, c.matrix_basis.copy()) for c in s.g.children if "wheel" in c.name]

    def atur(s, M, jarak=0.0):
        s.g.matrix_world = M
        for c, b in s.r: p = b.translation; c.matrix_basis = T(p) @ R(-math.degrees(jarak / .156), "X") @ T(-p) @ b

    def naiki(s, o, p, arah, miring=0.0, jarak=0.0, **k):
        M = T(V(p)) @ R(arah, "Z") @ R(miring, "Y"); s.atur(M, jarak); o.KAKI = .29; lk = s.SADEL - V((0, 0, .465)); A = M @ lk; pj = lambda x: tuple(V((s.PIJAK.x * x, s.PIJAK.y, s.PIJAK.z)) - lk - V((.105 * x, 0, .02))); pg = lambda x: M @ V((s.PEGANG.x * x, s.PEGANG.y, s.PEGANG.z)); o.atur(A, arah, samping=miring, miring=k.pop("condong", 6), kiri=pg(1), kanan=pg(-1), kaki_kiri=pj(1), kaki_kanan=pj(-1), siku=(.9, .3, -.5), genggam=.95, **k)


def mobil(rona=.5, jenuh=1.0, salju_=True, terang=1.0):
    """Mobil mungil; rona menggeser warna catnya (0,5 = asli). Kembalikan (empty, daftar roda)."""
    g = muat("grab3d:1960s-compact-car", tinggi=1.35); roda = []
    for c in g.children:
        c.name = "mobil_" + c.name
        if "wheel" in c.name: roda.append((c, c.matrix_basis.copy()))
        if "body" in c.name:
            c.data = c.data.copy(); m = c.data.materials[0].copy(); m.name = f"cat-mobil-{rona}"; c.data.materials[0] = m; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); w = b.inputs["Base Color"]; h = nt.nodes.new("ShaderNodeHueSaturation"); h.inputs["Hue"].default_value, h.inputs["Saturation"].default_value, h.inputs["Value"].default_value = rona, jenuh, terang
            if w.links: nt.links.new(w.links[0].from_socket, h.inputs["Color"])
            else: h.inputs["Color"].default_value = w.default_value[:]
            nt.links.new(h.outputs[0], w)
    if salju_:
        for p, r, t, i in (((0, .28, 1.31), (.52, .62), .17, 1), ((0, -1.10, .80), (.52, .42), .10, 2), ((0, 1.35, .80), (.50, .24), .10, 3)): q = gundukan(p, r, t, i, "salju_mobil"); q.parent = g
    LR = nyala("lampu-rem", "#FF2A1E", 6); LD = nyala("lampu-depan", "#FFF1C9", 7)
    for s in (-1, 1): bola((s * .53, 1.665, .62), .065, LR, (1, .35, 1), g, 16).name = "lampu_rem"; bola((s * .53, -1.655, .60), .075, LD, (1, .35, 1), g, 16).name = "lampu_depan"
    return g, roda


def putar_roda(roda, jarak):
    for c, b in roda: p = V([sum(f(q[i] for q in c.bound_box) for f in (min, max)) / 2 for i in range(3)]); p = b @ p; c.matrix_basis = T(p) @ R(-math.degrees(jarak / .26), "X") @ T(-p) @ b

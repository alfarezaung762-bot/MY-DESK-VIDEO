#!/usr/bin/env python3
"""Cari dan unduh aset 3D, tekstur, dan langit yang bebas dipakai (CC0). Tanpa akun, tanpa pustaka tambahan.

    uv run python kit/aset/cari_aset.py cari kettle                      semua jenis, semua sumber
    uv run python kit/aset/cari_aset.py cari "wood floor" --jenis tekstur
    uv run python kit/aset/cari_aset.py ambil polyhaven:vintage_electric_kettle
    uv run python kit/aset/cari_aset.py ambil polyhaven:kitchen_wood --res 2k
    uv run python kit/aset/cari_aset.py daftar                           aset yang sudah ada di komputer

Sumber dan lisensi:
    polyhaven   model, tekstur, langit HDRI   CC0   sebut "Poly Haven" di deskripsi (syarat memakai API-nya)
    ambientcg   tekstur                       CC0
    grab3d      model (sebagian dibantu AI)   CC0   periksa bentuknya sebelum dipakai
Hasil disimpan di explore/cache/aset/ (tidak masuk Git), dengan catatan lisensi di kredit.json.
"""
import argparse, hashlib, io, json, os, re, sys, time, urllib.parse, urllib.request, zipfile

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE = os.path.join(AKAR, "explore", "cache", "aset")
JENIS = {"model": "models", "tekstur": "textures", "langit": "hdris"}
BATAS_MB = 150


def ambil(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "kit-animasi/1.0"}), timeout=60) as r:
                return r.read()
        except Exception as e:
            galat = e
            time.sleep(1 + i)
    raise SystemExit(f"Gagal mengunduh {url}: {galat}")


def indeks(nama, url, umur=7 * 86400):
    p = os.path.join(CACHE, "indeks", nama + ".json")
    if not os.path.exists(p) or time.time() - os.path.getmtime(p) > umur:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(ambil(url))
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def _nama(x):
    return x.get("en") or next(iter(x.values()), "") if isinstance(x, dict) else str(x or "")


def katalog(jenis):
    """Daftar seragam: (id, nama, jenis, kata pencarian, keterangan)."""
    hasil = []
    for j, t in JENIS.items():
        if jenis in (None, j):
            for k, v in indeks("polyhaven-" + t, f"https://api.polyhaven.com/assets?t={t}").items():
                ket = f"{v['polycount']} poligon" if v.get("polycount") else ""
                hasil.append(("polyhaven:" + k, v["name"], j, " ".join([k, v["name"], *v.get("tags", []), *v.get("categories", [])]), ket))
    if jenis in (None, "model"):
        for m in indeks("grab3d", "https://grab3d.com/api/v1/models.json").get("models", []):
            if m.get("license") == "CC0-1.0":
                hasil.append(("grab3d:" + m["slug"], _nama(m["name"]), "model", " ".join([m["slug"], _nama(m["name"]), *m.get("tags", []), m.get("category") or ""]), f"{m.get('style') or ''} {m.get('tier') or ''}".strip()))
    return hasil


def cari(kata, jenis, n):
    kata = [k for k in re.split(r"\W+", kata.lower()) if k]
    nilai = []
    for a in katalog(jenis):
        nm, isi = set(re.split(r"\W+|_", a[1].lower())), set(re.split(r"\W+|_", a[3].lower()))
        s = sum(4 if k in nm else 2 if k in isi else 0.5 if any(k in x for x in isi) else -9 for k in kata)
        if s > 0:
            nilai.append((s + (0.3 if a[0].startswith("polyhaven") else 0), a))
    nilai.sort(key=lambda x: -x[0])
    for _, a in nilai[:n]:
        print(f"{a[2]:8} {a[0]:52} {a[1][:34]:34} {a[4]}")
    if jenis in (None, "tekstur"):
        d = json.loads(ambil("https://ambientcg.com/api/v2/full_json?type=Material&limit=6&q=" + urllib.parse.quote(" ".join(kata))))
        for x in d.get("foundAssets", []):
            print(f"{'tekstur':8} {'ambientcg:' + x['assetId']:52} {x.get('displayName', '')[:34]}")
    if not nilai:
        print("Tidak ada di model/HDRI. Coba kata Inggris yang lebih umum, atau buat sendiri dengan foto acuan.")


def tulis(p, data, md5=None):
    if md5 and hashlib.md5(data).hexdigest() != md5:
        raise SystemExit(f"Berkas rusak saat diunduh: {p}")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p + ".part", "wb") as f:
        f.write(data)
    os.replace(p + ".part", p)


def unduh(aset, res="1k"):
    """Kembalikan folder aset. Aman dipanggil berulang; yang sudah ada tidak diunduh lagi."""
    sumber, _, nm = aset.partition(":")
    if not re.fullmatch(r"[\w.-]+", nm):
        raise SystemExit("Tulis seperti polyhaven:nama_aset")
    tuju = os.path.join(CACHE, sumber, nm)
    tanda = os.path.join(tuju, f"lengkap-{res}")
    if os.path.exists(tanda):
        return tuju
    halaman = ""
    if sumber == "polyhaven":
        d = json.loads(ambil("https://api.polyhaven.com/files/" + nm))
        halaman = "https://polyhaven.com/a/" + nm
        if "hdri" in d:
            b = d["hdri"].get(res) or d["hdri"]["1k"]
            daftar = [(nm + ".hdr", b["hdr"])]
        elif "gltf" in d and "blend" in d and "Diffuse" not in d or ("gltf" in d and _model(nm)):
            g = (d["gltf"].get(res) or d["gltf"]["1k"])["gltf"]
            daftar = [(nm + ".gltf", g)] + list(g.get("include", {}).items())
        else:
            peta = {"Diffuse": "warna", "Rough": "kasar", "nor_gl": "normal", "AO": "ao", "Displacement": "tinggi"}
            daftar = [(v + ".jpg", (d[k].get(res) or d[k]["1k"])["jpg"]) for k, v in peta.items() if k in d and "jpg" in (d[k].get(res) or d[k].get("1k", {}))]
        total = sum(x["size"] for _, x in daftar) / 1e6
        if total > BATAS_MB:
            raise SystemExit(f"{aset} {total:.0f} MB, lebih dari batas {BATAS_MB} MB. Pilih --res lebih kecil.")
        for p, x in daftar:
            q = os.path.normpath(os.path.join(tuju, p))
            if not q.startswith(tuju):
                raise SystemExit("Jalur berkas tidak wajar")
            tulis(q, ambil(x["url"]), x.get("md5"))
    elif sumber == "ambientcg":
        halaman = "https://ambientcg.com/a/" + nm
        z = zipfile.ZipFile(io.BytesIO(ambil(f"https://ambientcg.com/get?file={nm}_{res.upper()}-JPG.zip")))
        for k, v in {"Color": "warna", "Roughness": "kasar", "NormalGL": "normal", "AmbientOcclusion": "ao", "Displacement": "tinggi", "Metalness": "logam", "Opacity": "alfa"}.items():
            f = next((x for x in z.namelist() if x.endswith(f"_{k}.jpg")), None)
            if f:
                tulis(os.path.join(tuju, v + ".jpg"), z.read(f))
    elif sumber == "grab3d":
        d = json.loads(ambil(f"https://grab3d.com/api/v1/models/{nm}.json"))
        halaman = "https://grab3d.com/" + nm
        url = next((u for u in re.findall(r'https://[^"\s]+?\.glb', json.dumps(d))), None)
        if not url:
            raise SystemExit("Berkas GLB tidak ditemukan untuk " + aset)
        tulis(os.path.join(tuju, nm + ".glb"), ambil(url))
    else:
        raise SystemExit("Sumber tidak dikenal: " + sumber)
    open(tanda, "w").close()
    kp = os.path.join(CACHE, "kredit.json")
    k = json.load(open(kp, encoding="utf-8")) if os.path.exists(kp) else {}
    k[aset] = {"lisensi": "CC0-1.0", "halaman": halaman, "diunduh": time.strftime("%Y-%m-%d")}
    tulis(kp, json.dumps(k, indent=1, ensure_ascii=False).encode())
    return tuju


def _model(nm):
    return nm in indeks("polyhaven-models", "https://api.polyhaven.com/assets?t=models")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cara", required=True)
    c = s.add_parser("cari"); c.add_argument("kata"); c.add_argument("--jenis", choices=list(JENIS)); c.add_argument("-n", type=int, default=12)
    c = s.add_parser("ambil"); c.add_argument("aset", nargs="+"); c.add_argument("--res", default="1k", choices=["1k", "2k", "4k"])
    s.add_parser("daftar")
    a = p.parse_args()
    if a.cara == "cari":
        cari(a.kata, a.jenis, a.n)
    elif a.cara == "ambil":
        for x in a.aset:
            t = unduh(x, a.res)
            mb = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(t) for f in fs) / 1e6
            print(f"{x} -> {os.path.relpath(t, AKAR)} ({mb:.1f} MB)")
    else:
        kp = os.path.join(CACHE, "kredit.json")
        for k, v in (json.load(open(kp, encoding="utf-8")) if os.path.exists(kp) else {}).items():
            print(f"{k:52} {v['lisensi']}  {v['halaman']}")

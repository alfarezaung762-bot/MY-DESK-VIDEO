"""Memeriksa kode Python kit tanpa Blender: salah tulis, impor yang putus, dan nama yang tidak ada di mana pun.

    uv run --no-project python kit/cek_py.py      (dipanggil oleh node kit/studio.mjs check)
Setiap baris keluaran adalah satu masalah. Kosong berarti bersih."""
import ast
import builtins
import glob
import os
import symtable
import sys

K = os.path.dirname(os.path.abspath(__file__)); LUAR = {"bpy", "bmesh", "mathutils", "bpy_extras", "numpy", "gpu", "PIL", "scipy", "soundfile", "cari_aset", "imageio_ffmpeg", "certifi"}
berkas = [f for d in ("blender", "audio", "aset", "template-setup1", "template-setup1/blender") for f in sorted(glob.glob(os.path.join(K, d, "*.py")))]
teks = {f: open(f, encoding="utf8").read().replace("{{DURASI}}", "4.0") for f in berkas}
modul = {os.path.basename(f)[:-3]: f for f in reversed(berkas) if "template" not in f}
salah, pohon, lengkap = [], {}, {}
nama = lambda f: os.path.relpath(f, os.path.dirname(K)).replace("\\", "/")
for f, s in teks.items():
    try: pohon[f] = ast.parse(s)
    except SyntaxError as e: salah.append(f"{nama(f)}:{e.lineno}: salah tulis, {e.msg}")


def atas(f, jalur=()):
    """Semua nama di tingkat teratas sebuah modul, termasuk yang masuk lewat import *."""
    if f in lengkap: return lengkap[f]
    if f not in pohon or f in jalur: return set()
    n = set()
    for x in ast.walk(pohon[f]):
        if isinstance(x, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)) and x in pohon[f].body: n.add(x.name)
        elif isinstance(x, ast.Global): n |= set(x.names)
    for x in [y for b in pohon[f].body if not isinstance(b, (ast.FunctionDef, ast.ClassDef)) for y in ast.walk(b)]:
        if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store): n.add(x.id)
        elif isinstance(x, ast.ExceptHandler) and x.name: n.add(x.name)
        elif isinstance(x, ast.Import): n |= {(a.asname or a.name).split(".")[0] for a in x.names}
        elif isinstance(x, ast.ImportFrom): n |= atas(modul[x.module], (*jalur, f)) if x.names[0].name == "*" and x.module in modul else {a.asname or a.name for a in x.names}
    if not jalur: lengkap[f] = n
    return n


def telusur(t, ada, f, sudah):
    """Nama global yang dipakai di dalam fungsi, tetapi tidak pernah dibuat."""
    for s in t.get_symbols():
        if s.is_global() and s.is_referenced() and s.get_name() not in ada and s.get_name() not in sudah:
            sudah.add(s.get_name()); salah.append(f"{nama(f)}: {t.get_name()}() memakai `{s.get_name()}` yang tidak ada")
    for c in t.get_children(): telusur(c, ada, f, sudah)


for f, p in pohon.items():
    for x in ast.walk(p):
        M = [x.module] if isinstance(x, ast.ImportFrom) and not x.level else [a.name for a in x.names] if isinstance(x, ast.Import) else []
        for m in M:
            if m in modul:
                if isinstance(x, ast.ImportFrom):
                    for a in x.names:
                        if a.name != "*" and a.name not in atas(modul[m]): salah.append(f"{nama(f)}:{x.lineno}: `{a.name}` tidak ada di {m}.py")
            elif m.split(".")[0] not in sys.stdlib_module_names | LUAR: salah.append(f"{nama(f)}:{x.lineno}: modul `{m}` tidak ada di kit")
    telusur(symtable.symtable(teks[f], f, "exec"), atas(f) | set(dir(builtins)) | {"__file__"}, f, set())
print("\n".join(salah))

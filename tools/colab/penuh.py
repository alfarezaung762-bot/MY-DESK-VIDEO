"""Render penuh semua adegan di Colab, beberapa proses sekaligus, terpisah dari sel notebook.

    python /content/repo/tools/colab/penuh.py projects/konten/<id> [proses=3] [adegan,adegan,...]

Sel notebook boleh dihentikan, rendernya tetap jalan. Kalau proses ini mati, jalankan lagi: gambar yang sudah jadi dilewati.
Hasil: /content/hasil/<adegan>.mp4, catatan: /content/hasil/penuh.txt. Klip dianggap jadi hanya kalau jumlah framenya pas.
"""
import glob, json, os, queue, shutil, subprocess, sys, threading, time

PROYEK, N = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3
R, H = os.environ.get("REPO", "/content/repo"), "/content/hasil"  # REPO=/content/render: salinan beku, supaya buka() tidak mengganggu render
A = json.load(open(f"{R}/{PROYEK}/jadwal.json", encoding="utf8"))
FPS, FRAME = A["fps"], {a["id"]: a["frame"] for a in A["adegan"]}
IDS = sys.argv[3].split(",") if len(sys.argv) > 3 else list(FRAME)
ENV = {**os.environ, "__EGL_VENDOR_LIBRARY_FILENAMES": "/tmp/10_nvidia.json", "EGL_PLATFORM": "surfaceless"}
# Sama dengan KE_VIDEO di kit/setup1/alat.mjs: klip bertanda bt709 dan dibulatkan teliti, supaya warnanya tidak bergeser
WARNA = "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp+bicubic,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
os.makedirs(H, exist_ok=True)
gembok = threading.Lock()


def log(s):
    with gembok, open(f"{H}/penuh.txt", "a") as f: f.write(time.strftime("%H.%M.%S ") + s + "\n")


def isi(klip):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", klip], capture_output=True, text=True).stdout.strip()
    return int(r) if r.isdigit() else 0


def buang_rusak(d):
    """PNG yang utuh selalu berakhir dengan IEND. Yang tidak, dibuat ulang."""
    for f in glob.glob(d + "/*.png"):
        with open(f, "rb") as b:
            b.seek(max(0, os.path.getsize(f) - 12)); ekor = b.read()
        if b"IEND" not in ekor: os.remove(f)
    return len(glob.glob(d + "/*.png"))


def adegan(id):
    klip, d, n, t = f"{H}/{id}.mp4", f"{H}/klip-{id}", FRAME[id], time.time()
    if os.path.exists(klip) and isi(klip) == n: return log(f"{id} sudah ada")
    os.makedirs(d, exist_ok=True); lama, macet = buang_rusak(d), 0
    while lama < n and macet < 5:
        r = subprocess.run(["/content/blender/blender", "-b", "--factory-startup", "-P", f"{R}/{PROYEK}/blender/adegan.py", "--", id, "gerak", d, "1080", "1920", "24"], capture_output=True, text=True, errors="replace", env=ENV)
        kini = buang_rusak(d); macet = 0 if kini > lama else macet + 1; lama = kini
        if kini < n: log(f"{id}: berhenti di frame {kini}, dilanjutkan. {(r.stdout + r.stderr)[-200:]!r}")
    if lama != n: return log(f"GAGAL {id}: {lama}/{n} frame")
    s = f"{H}/sementara-{id}.mp4"
    e = subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", d + "/%04d.png", "-vf", WARNA, "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-g", str(FPS // 2), s], capture_output=True, text=True)
    if e.returncode or isi(s) != n: return log(f"GAGAL menyandi {id}: {e.stderr[-300:]}")
    os.replace(s, klip); shutil.rmtree(d); log(f"{id} selesai ({n} frame, {(time.time() - t) / 60:.1f} menit)")


Q = queue.Queue()
for i in sorted(IDS, key=lambda i: -FRAME[i]): Q.put(i)  # yang panjang dulu, supaya ujungnya tidak menunggu satu adegan


def pekerja():
    while True:
        try: i = Q.get_nowait()
        except queue.Empty: return
        try: adegan(i)
        except Exception as x: log(f"GAGAL {i}: {x!r}")


log(f"mulai, {N} proses: {','.join(IDS)}")
W = [threading.Thread(target=pekerja) for _ in range(N)]
for w in W: w.start(); time.sleep(4)
for w in W: w.join()
log("SEMUA SELESAI" if all(os.path.exists(f"{H}/{i}.mp4") for i in IDS) else "berhenti, ada yang GAGAL")

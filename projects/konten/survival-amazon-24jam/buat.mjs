// Membuat video dari awal sampai akhir. Aman dihentikan dan dilanjutkan:
//   node projects/konten/survival-amazon-24jam/buat.mjs --mode=standar   (~80% performa, bawaan)
//   node projects/konten/survival-amazon-24jam/buat.mjs --mode=irit      (~50% performa, paling adem; alias --santai)
//   node projects/konten/survival-amazon-24jam/buat.mjs --mode=penuh     (100% performa, paling cepat)
// Mengulang satu adegan: hapus assets/video/<id>.mp4, lalu jalankan lagi.
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const P = path.dirname(fileURLToPath(import.meta.url));
const R = path.resolve(P, "../../..");
const SAMPEL = 16;

const modeArg = process.argv.find((a) => a.startsWith("--mode="))?.split("=")[1]?.toLowerCase();
let MODE = "standar";
if (modeArg === "irit" || process.argv.includes("--santai")) MODE = "irit";
else if (modeArg === "penuh") MODE = "penuh";

const CFG = {
  standar: { performa: 80, jedaAdegan: 20, prio: os.constants.priority.PRIORITY_BELOW_NORMAL },
  irit: { performa: 50, jedaAdegan: 45, prio: os.constants.priority.PRIORITY_LOW },
  penuh: { performa: 100, jedaAdegan: 10, prio: os.constants.priority.PRIORITY_NORMAL },
}[MODE];
const THREADS = CFG.performa === 100 ? 0 : Math.max(1, Math.round(os.cpus().length * (CFG.performa / 100)));
try { os.setPriority(process.pid, CFG.prio); } catch {}

const KUNCI = "renders/sedang-jalan.txt";
process.chdir(P);
fs.mkdirSync("renders", { recursive: true });
fs.mkdirSync("assets/video", { recursive: true });

try {
  const pid = fs.readFileSync(KUNCI, "utf8").trim();
  if (spawnSync("tasklist", ["/FI", `PID eq ${pid}`, "/FO", "CSV", "/NH"], { encoding: "utf8" }).stdout.includes("node.exe")) {
    console.log("Render masih berjalan. Tunggu saja.");
    process.exit(0);
  }
} catch {}

const tandai = () => fs.writeFileSync(KUNCI, String(process.pid));
tandai();
process.on("exit", () => fs.rmSync(KUNCI, { force: true }));

const log = (s) => {
  const b = `${new Date().toLocaleTimeString("id-ID")} ${s}`;
  console.log(b);
  fs.appendFileSync("renders/log.txt", b + "\n");
};

const jeda = (detik) => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, detik * 1000);
const jumlah = (d) => (fs.existsSync(d) ? fs.readdirSync(d).length : 0);

// Setelah restart/mati mendadak, berkas PNG terakhir atau nol-byte bisa rusak: buang supaya dirender ulang.
const bersihkan = (d) => {
  for (const f of fs.existsSync(d) ? fs.readdirSync(d) : []) {
    const p = path.join(d, f);
    const buf = fs.readFileSync(p);
    const ok = buf.length > 50000 && buf[0] === 0x89 && buf[1] === 0x50 && buf.subarray(-12).includes("IEND");
    if (!ok) fs.rmSync(p, { force: true });
  }
};

const utuh = (klip, frame) =>
  fs.existsSync(klip) &&
  +spawnSync("ffprobe", ["-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", klip], { encoding: "utf8" }).stdout.trim() === frame;

const { fps, adegan } = JSON.parse(fs.readFileSync("jadwal.json", "utf8"));
log(`mulai render Full [MODE ${MODE.toUpperCase()} ${CFG.performa}%, -t ${THREADS}] (${adegan.length} adegan, ${fps} fps, ${SAMPEL} spp)`);

const envBlender = { ...process.env, PERFORMA: String(CFG.performa) };

for (const { id, frame } of adegan) {
  const klip = `assets/video/${id}.mp4`, dir = path.join(P, "renders", id);
  if (utuh(klip, frame)) { log(`${id} sudah utuh (${frame} frame), dilewati`); continue; }
  fs.mkdirSync(dir, { recursive: true });
  bersihkan(dir);
  const awal = jumlah(dir);
  let r;
  for (let coba = 0; coba < 3 && jumlah(dir) < frame; coba++) {
    tandai();
    r = spawnSync(
      path.join(R, "tools/blender/blender.exe"),
      ["-b", "--factory-startup", "--python-exit-code", "1", "-t", String(THREADS), "-P", "blender/adegan.py", "--", id, "gerak", dir, "1080", "1920", String(SAMPEL)],
      { encoding: "utf8", maxBuffer: 1 << 28, env: envBlender }
    );
    bersihkan(dir);
  }
  if (jumlah(dir) < frame) {
    log(`GAGAL ${id}: ${jumlah(dir)}/${frame} frame ${(r?.stderr || r?.stdout || "").slice(-500)}`);
    process.exit(1);
  }
  const e = spawnSync("ffmpeg", ["-v", "error", "-y", "-framerate", String(fps), "-i", path.join(dir, "%04d.png"), "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "15", "renders/sementara.mp4"], { encoding: "utf8" });
  if (e.status) { log(`GAGAL menyandi ${id}: ${e.stderr}`); process.exit(1); }
  fs.renameSync("renders/sementara.mp4", klip);
  fs.rmSync(dir, { recursive: true, force: true });
  log(`${id} selesai (${frame} frame)`);
  if (frame - awal > 0) jeda(CFG.jedaAdegan);
}

jeda(10);
process.exit(spawnSync(process.execPath, ["rakit.mjs"], { stdio: "inherit" }).status ?? 1);

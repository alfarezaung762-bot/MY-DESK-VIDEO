// Fungsi bersama mesin 3D Real Setup 1. Perbaikan di sini langsung dipakai semua proyek yang dibuat dengan new-setup1.
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

export const AKAR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
export const BLENDER = path.join(AKAR, "tools/blender/blender.exe");

/** Buka proyek dari import.meta.url berkas pemanggilnya. */
export function proyek(url) {
  const dir = path.dirname(fileURLToPath(url)), id = path.basename(dir);
  process.chdir(dir);
  for (const d of ["renders", "assets/video"]) fs.mkdirSync(d, { recursive: true });
  const { adegan, fps, durasi } = JSON.parse(fs.readFileSync("jadwal.json", "utf8"));
  adegan.reduce((m, a) => ((a.mulai = +m.toFixed(6)), m + a.frame / fps), 0); // mulai dihitung dari jumlah frame, jadi tidak bisa bergeser
  const log = (s) => { const b = `${new Date().toLocaleTimeString("id-ID")} ${s}`; console.log(b); fs.appendFileSync("renders/log.txt", b + "\n"); };
  const gagal = (s) => { log(`GAGAL ${s}`); process.exit(1); };
  const jalan = (apa, c, a, o = {}) => {
    const r = spawnSync(c, a, { encoding: "utf8", maxBuffer: 1 << 28, ...o });
    if (r.status !== 0) gagal(`${apa}: ${(r.stderr || r.stdout || String(r.error)).slice(-600)}`);
    return `${r.stdout}\n${r.stderr}`.trim();
  };
  return { dir, id, adegan, fps, durasi, log, gagal, jalan };
}

export const klip = (id) => `assets/video/${id}.mp4`;
export const jumlahFrame = (f) => (fs.existsSync(f) ? +spawnSync("ffprobe", ["-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], { encoding: "utf8" }).stdout.trim() : 0);

/** Jumlah frame semua adegan harus sama dengan panjang suaranya, kalau tidak gambar dan suara bergeser. */
export function cekJadwal(p) {
  const ada = p.adegan.reduce((n, a) => n + a.frame, 0), harus = Math.round(p.durasi * p.fps);
  if (ada !== harus) p.gagal(`jadwal.json: jumlah frame ${ada}, harus ${harus} (${p.durasi} detik x ${p.fps})`);
}

/** Adegan yang tampil di detik t, dan detik ke berapa di dalam klipnya. */
export function adeganDi(p, t) {
  const a = p.adegan.find((x) => t < x.mulai + x.frame / p.fps - 1e-6);
  return a ? { ...a, di: Math.max(0, t - a.mulai) } : { ...p.adegan.at(-1), di: (p.adegan.at(-1).frame - 1) / p.fps };
}

// ------------------------------------------------------------ warna
// Gambar Blender (RGB) -> klip -> video akhir. Tanpa pembulatan teliti, hasilnya lebih gelap sekitar 1 dari 255.
const TELITI = "flags=accurate_rnd+full_chroma_int+full_chroma_inp+bicubic";
export const KE_VIDEO = `scale=out_color_matrix=bt709:out_range=tv:${TELITI},format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv`;
export const KE_RGB = (matriks) => `scale=in_color_matrix=${matriks}:in_range=tv:${TELITI},format=gbrp`;
/** Klip baru bertanda bt709. Klip lama dan klip dari ffmpeg polos tidak bertanda, dan isinya bt601. */
export const matriks = (f) => (spawnSync("ffprobe", ["-v", "error", "-select_streams", "v", "-show_entries", "stream=color_space", "-of", "csv=p=0", f], { encoding: "utf8" }).stdout.trim().startsWith("bt709") ? "bt709" : "bt601");

/** Gambar bernomor menjadi satu klip adegan. */
export const sandiKlip = (dir, fps, keluar) => spawnSync("ffmpeg", ["-v", "error", "-y", "-framerate", String(fps), "-i", path.join(dir, "%04d.png"), "-vf", KE_VIDEO, "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-g", String(fps / 2), keluar], { encoding: "utf8" });

// ------------------------------------------------------------ halaman caption dan label
/** Chrome tanpa layar. Panggil b.close() sesudah selesai. */
export async function chrome(lebar = 720, tinggi = 1280, skala = 1.5) {
  const butuh = createRequire(path.join(AKAR, "runtimes/hyperframes/package.json"));
  const m = await import(pathToFileURL(butuh.resolve("puppeteer-core")).href);
  const akar = path.join(os.homedir(), ".cache/hyperframes/chrome");
  const nama = process.platform === "win32" ? "chrome-headless-shell.exe" : "chrome-headless-shell";
  const exe = fs.readdirSync(akar, { recursive: true }).find((f) => path.basename(f) === nama && fs.statSync(path.join(akar, f)).isFile());
  const b = await (m.default ?? m).launch({ executablePath: path.join(akar, exe), headless: "shell", args: ["--allow-file-access-from-files", "--hide-scrollbars"] });
  const h = await b.newPage();
  await h.setViewport({ width: lebar, height: tinggi, deviceScaleFactor: skala });
  return { b, h };
}

/** index.html proyek dengan latar tembus pandang, siap dipotret per detik. */
export async function halaman(p) {
  const { b, h } = await chrome(), salah = [];
  h.on("pageerror", (e) => salah.push(e.message ?? String(e)));
  await h.goto(pathToFileURL(path.join(p.dir, "index.html")).href, { waitUntil: "load" });
  await h.addStyleTag({ content: "html,body,#root{background:transparent!important}#gambar{display:none!important}#main{visibility:visible!important;opacity:1!important}" });
  const siap = await h.evaluate(async () => {
    await Promise.all([document.fonts.load('700 40px "Fredoka"', "Aa"), document.fonts.load('800 23px "Nunito"', "Aa")]);
    return { huruf: document.fonts.check('700 40px "Fredoka"') && document.fonts.check('800 23px "Nunito"'), jalan: !!window.__timelines?.main };
  });
  if (!siap.jalan) { await b.close(); p.gagal(`app.js tidak jalan: ${salah.join("; ") || "Setup1.mulai() belum dipanggil"}`); }
  if (!siap.huruf) p.log("PERINGATAN: huruf caption tidak termuat");
  return { b, h };
}
export const geser = (h, t) => h.evaluate((t) => { window.__timelines.main.seek(t, false); }, t);

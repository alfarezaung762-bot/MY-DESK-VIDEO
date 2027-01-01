// Pratinjau cepat sebuah adegan: mencoba angle tanpa menunggu render penuh.
//   node kit/blender/lembar.mjs <adegan.py> <id> 0.3,1.2,2.8        lembar kecil, detik dihitung dari awal adegan
//   node kit/blender/lembar.mjs <adegan.py> <id> 1.2 --besar        1080x1920 mutu akhir, untuk melihat dari dekat
//   node kit/blender/lembar.mjs <adegan.py> <id> --hitung 5         hitung cacat tiap 5 frame, tanpa gambar
// Hasil: explore/umum/<proyek>/<id>/lembar.png. Sesudah angle-nya pas, tetap jalankan gerbang.mjs untuk setiap frame.
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const AKAR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const a = process.argv.slice(2), [adegan, id] = a, detik = a.find((x) => /^[\d.]+(,[\d.]+)*$/.test(x) && x !== a[a.indexOf("--hitung") + 1]);
const hitung = a.includes("--hitung") ? a[a.indexOf("--hitung") + 1] || "5" : null, besar = a.includes("--besar");
if (!adegan || !id || (!detik && !hitung)) { console.log(fs.readFileSync(fileURLToPath(import.meta.url), "utf8").split("\n").slice(0, 5).join("\n")); process.exit(1); }
const proyek = path.basename(path.resolve(adegan, "../..")), dir = path.join(AKAR, "explore/umum", proyek, id), blender = path.join(AKAR, "tools/blender/blender.exe");
fs.mkdirSync(dir, { recursive: true });
const jalan = (skrip, arg) => {
  const r = spawnSync(blender, ["-b", "--factory-startup", "-P", skrip, "--", ...arg], { encoding: "utf8", maxBuffer: 1 << 28 });
  const t = `${r.stdout}\n${r.stderr}`.split(/\r?\n/), galat = t.findIndex((x) => x.startsWith("Traceback"));
  if (galat >= 0) { console.log(t.slice(galat, galat + 25).join("\n")); process.exit(1); }
  return t;
};
if (hitung) {
  const hasil = jalan(path.join(AKAR, "kit/blender/periksa_frame.py"), [path.resolve(adegan), id, path.join(dir, "hitung"), hitung, "--tanpa-gambar"]);
  console.log(hasil.filter((x) => /^PERIKSA|^ +(GAGAL|LIHAT) /.test(x)).join("\n"));
  process.exit(0);
}
for (const f of fs.readdirSync(dir)) if (/^g-\d+\.png$/.test(f)) fs.rmSync(path.join(dir, f));
const [w, h, sampel] = besar ? ["1080", "1920", "24"] : ["270", "480", "8"];
const t = jalan(path.resolve(adegan), [id, "diam", path.join(dir, "g.png"), w, h, sampel, detik]);
if (t.some((x) => x.includes("Shadow buffer full"))) console.log("PERINGATAN: jatah bayangan habis, panggil hemat_bayangan([...]) atau perbesar shadow_pool_size");
const n = detik.split(",").length, kolom = Math.min(n, 8);
const e = spawnSync("ffmpeg", ["-v", "error", "-y", "-start_number", "1", "-i", path.join(dir, "g-%d.png"), "-vf", `tile=${kolom}x${Math.ceil(n / kolom)}:padding=4:color=white`, "-frames:v", "1", "-update", "1", path.join(dir, "lembar.png")], { encoding: "utf8" });
if (e.status) { console.log(e.stderr || String(e.error)); process.exit(1); }
console.log(`${path.relative(process.cwd(), path.join(dir, "lembar.png"))}  (${n} gambar, ${t.find((x) => x.startsWith("HASIL"))?.match(/waktu .*/)?.[0] ?? ""})`);

// Membuat video dari awal sampai akhir. Aman dihentikan dan dilanjutkan: node projects/konten/indonesia-hujan-salju/buat.mjs
// Mengulang satu adegan: hapus assets/video/<id>.mp4, lalu jalankan lagi.
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { pastikan } from "../../../kit/blender/gerbang.mjs";
const P = path.dirname(fileURLToPath(import.meta.url)), R = path.resolve(P, "../../.."), SAMPEL = 24, KUNCI = "renders/sedang-jalan.txt";
process.chdir(P);
fs.mkdirSync("renders", { recursive: true });
fs.mkdirSync("assets/video", { recursive: true });
try {
  const pid = fs.readFileSync(KUNCI, "utf8").trim();
  if (spawnSync("tasklist", ["/FI", `PID eq ${pid}`, "/FO", "CSV", "/NH"], { encoding: "utf8" }).stdout.includes("node.exe")) { console.log("Render masih berjalan. Tunggu saja."); process.exit(0); }
} catch {}
const tandai = () => fs.writeFileSync(KUNCI, String(process.pid));
tandai();
process.on("exit", () => fs.rmSync(KUNCI, { force: true }));
const log = (s) => { const b = `${new Date().toLocaleTimeString("id-ID")} ${s}`; console.log(b); fs.appendFileSync("renders/log.txt", b + "\n"); };
// Jeda supaya komputer sempat dingin.
const jeda = (detik) => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, detik * 1000);
const jumlah = (d) => (fs.existsSync(d) ? fs.readdirSync(d).length : 0);
// Setelah komputer mati mendadak, berkas terakhir bisa rusak: buang supaya dirender ulang.
const bersihkan = (d) => { for (const f of fs.existsSync(d) ? fs.readdirSync(d) : []) if (!fs.readFileSync(path.join(d, f)).subarray(-12).includes("IEND")) fs.rmSync(path.join(d, f)); };
const utuh = (klip, frame) => fs.existsSync(klip) && +spawnSync("ffprobe", ["-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", klip], { encoding: "utf8" }).stdout.trim() === frame;
const { adegan, fps } = JSON.parse(fs.readFileSync("jadwal.json", "utf8"));
// Gerbang: adegan yang belum jadi harus lolos pemeriksaan setiap frame dan lembar gambarnya sudah dilihat.
pastikan("blender/adegan.py", "renders/periksa", adegan.filter((a) => !utuh(`assets/video/${a.id}.mp4`, a.frame)).map((a) => a.id));
log("mulai render adegan");
for (const { id, frame } of adegan) {
  const klip = `assets/video/${id}.mp4`, dir = path.join(P, "renders", id);
  if (utuh(klip, frame)) continue;
  bersihkan(dir);
  const awal = jumlah(dir);
  // Blender kadang mati sendiri di tengah adegan. Selama masih ada frame baru, teruskan; menyerah setelah 8 kali tanpa kemajuan.
  let r;
  for (let coba = 0, macet = 0, lama = awal; macet < 8 && jumlah(dir) < frame; coba++) { if (coba) { bersihkan(dir); const kini = jumlah(dir); macet = kini > lama ? 0 : macet + 1; lama = kini; log(`${id}: Blender berhenti di frame ${kini}, dilanjutkan`); jeda(macet ? 15 : 3); } tandai(); r = spawnSync(path.join(R, "tools/blender/blender.exe"), ["-b", "--factory-startup", "-P", "blender/adegan.py", "--", id, "gerak", dir, "1080", "1920", String(SAMPEL)], { encoding: "utf8", maxBuffer: 1 << 28 }); }
  if (jumlah(dir) < frame) { log(`GAGAL ${id}: ${jumlah(dir)}/${frame} frame ${(r?.stderr || "").slice(-400)}`); process.exit(1); }
  const e = spawnSync("ffmpeg", ["-v", "error", "-y", "-framerate", String(fps), "-i", path.join(dir, "%04d.png"), "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-g", String(fps / 2), "renders/sementara.mp4"], { encoding: "utf8" });
  if (e.status) { log(`GAGAL menyandi ${id}: ${e.stderr}`); process.exit(1); }
  fs.renameSync("renders/sementara.mp4", klip);
  fs.rmSync(dir, { recursive: true });
  log(`${id} selesai (${frame} frame)`);
  if (frame - awal > 60) jeda(40);
}
jeda(60);
process.exit(spawnSync(process.execPath, ["rakit.mjs"], { stdio: "inherit" }).status ?? 1);

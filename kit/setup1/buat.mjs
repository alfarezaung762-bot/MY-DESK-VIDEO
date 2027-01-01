// Merender semua adegan, lalu memotret labelnya. Aman dihentikan dan dilanjutkan.
// Dipakai lewat buat.mjs di tiap proyek:  await buat(import.meta.url, { sampel: 24, jeda: 40 });
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { pastikan } from "../blender/gerbang.mjs";
import { BLENDER, cekJadwal, jumlahFrame, klip, proyek, sandiKlip } from "./alat.mjs";
import { potretLabel } from "./label.mjs";
import { rakit } from "./rakit.mjs";

const KUNCI = "renders/sedang-jalan.txt";
// Jeda supaya komputer sempat dingin.
const tunggu = (detik) => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, detik * 1000);
const jumlah = (d) => (fs.existsSync(d) ? fs.readdirSync(d).length : 0);
// Setelah komputer mati mendadak, berkas terakhir bisa rusak: buang supaya dirender ulang.
const bersihkan = (d) => { for (const f of fs.existsSync(d) ? fs.readdirSync(d) : []) if (!fs.readFileSync(path.join(d, f)).subarray(-12).includes("IEND")) fs.rmSync(path.join(d, f)); };

export async function buat(url, { sampel = 24, jeda = 40 } = {}) {
  const p = proyek(url), { adegan, fps, log, gagal } = p;
  try {
    const pid = fs.readFileSync(KUNCI, "utf8").trim();
    if (spawnSync("tasklist", ["/FI", `PID eq ${pid}`, "/FO", "CSV", "/NH"], { encoding: "utf8" }).stdout.includes("node.exe")) { console.log("Render masih berjalan. Tunggu saja."); return; }
  } catch {}
  const tandai = () => fs.writeFileSync(KUNCI, String(process.pid));
  tandai();
  process.on("exit", () => fs.rmSync(KUNCI, { force: true }));
  cekJadwal(p);
  const belum = adegan.filter((a) => jumlahFrame(klip(a.id)) !== a.frame);
  // Gerbang: adegan yang belum jadi harus lolos pemeriksaan setiap frame dan lembar gambarnya sudah dilihat.
  pastikan("blender/adegan.py", "renders/periksa", belum.map((a) => a.id));
  log(`mulai render, ${belum.length} dari ${adegan.length} adegan`);
  for (const [ke, { id, frame }] of belum.entries()) {
    const dir = path.join(p.dir, "renders", id);
    bersihkan(dir);
    const awal = jumlah(dir);
    let r;
    // Blender kadang mati sendiri di tengah adegan. Selama masih ada frame baru, teruskan; menyerah setelah 8 kali tanpa kemajuan.
    for (let coba = 0, macet = 0, lama = awal; macet < 8 && jumlah(dir) < frame; coba++) {
      if (coba) { bersihkan(dir); const kini = jumlah(dir); macet = kini > lama ? 0 : macet + 1; lama = kini; log(`${id}: Blender berhenti di frame ${kini}, dilanjutkan`); tunggu(macet ? 15 : 3); }
      tandai();
      r = spawnSync(BLENDER, ["-b", "--factory-startup", "-P", "blender/adegan.py", "--", id, "gerak", dir, "1080", "1920", String(sampel)], { encoding: "utf8", maxBuffer: 1 << 28 });
    }
    if (jumlah(dir) < frame) gagal(`${id}: ${jumlah(dir)}/${frame} frame ${(r?.stderr || "").slice(-400)}`);
    const e = sandiKlip(dir, fps, "renders/sementara.mp4");
    if (e.status) gagal(`menyandi ${id}: ${e.stderr}`);
    fs.renameSync("renders/sementara.mp4", klip(id));
    fs.rmSync(dir, { recursive: true });
    log(`${id} selesai (${frame} frame)`);
    if (frame - awal > 60 && ke < belum.length - 1) tunggu(jeda);
  }
  log("semua klip jadi");
  // Label sering baru ketahuan menutupi wajah setelah videonya dirakit. Karena itu semua label dilihat dulu.
  if (await potretLabel(p)) return;
  await rakit(url);
}

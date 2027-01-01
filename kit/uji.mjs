// Apakah perubahan di kit mengubah tampilan?
//   node kit/studio.mjs uji                 merender belasan gambar kecil (sekitar 1 menit) dan membandingkannya dengan kit/acuan/
//   node kit/studio.mjs uji kamar hutan     hanya yang disebut
//   node kit/studio.mjs uji simpan [nama]   menjadikan tampilan sekarang sebagai acuan baru, sesudah perubahannya memang disengaja
// Yang berubah dikumpulkan di explore/cache/uji-kit/beda.jpg: kiri acuan, tengah sekarang, kanan letak bedanya.
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { AKAR } from "./pustaka.mjs";

// nama: [pembuat gambar di kit/blender, jenis, detik]
const GAMBAR = {
  warga: ["lihat_pustaka", "khas", 0.5], berlari: ["lihat_pustaka", "khas", 1.5], rumah: ["lihat_pustaka", "rumah", 0.5], kamar: ["lihat_pustaka", "kamar", 0.5], jalan: ["lihat_pustaka", "jalan", 0.5],
  benda: ["lihat_pustaka", "benda", 0.5], kota: ["lihat_pustaka", "kota", 0.5], kota_salju: ["lihat_pustaka", "kota_salju", 0.5], senja: ["lihat_pustaka", "cahaya_senja", 0.5], malam: ["lihat_pustaka", "cahaya_malam_kampung", 0.5], dapur: ["lihat_pustaka", "cahaya_dalam_rumah", 0.5],
  pendaki: ["lihat_gerak", "pendaki", 0.5], hutan: ["lihat_gerak", "hutan", 0.5], jalan_maju: ["lihat_gerak", "jalan_maju", 2.5], menunjuk: ["lihat_gerak", "tunjuk_benda", 4.5],
};
const L = 360, B = 20, BATAS = 7, S = path.join(AKAR, "explore/cache/uji-kit"), ACUAN = path.join(AKAR, "kit/acuan"); // BATAS: beda rata-rata satu kotak 20 px, dari 255

const blender = (nama) => new Promise((ok) => {
  const [f, jenis, detik] = GAMBAR[nama], p = spawn(path.join(AKAR, "tools/blender/blender.exe"), ["-b", "--factory-startup", "-P", path.join(AKAR, `kit/blender/${f}.py`), "--", jenis, "diam", path.join(S, `${nama}.png`), String(L), String(L), "16", String(detik)]);
  let t = "";
  for (const s of [p.stdout, p.stderr]) s.on("data", (d) => (t += d));
  p.on("close", () => { const g = path.join(S, `${nama}-1.png`), i = t.indexOf("Traceback"); ok(fs.existsSync(g) && i < 0 ? null : t.slice(Math.max(0, i)).trim().split(/\r?\n/).slice(0, 14).join(" / ").slice(0, 400)); });
});
const piksel = (f) => spawnSync("ffmpeg", ["-v", "error", "-i", f, "-vf", `scale=${L}:${L}`, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], { maxBuffer: 1 << 26 }).stdout;
/** Kotak yang paling berbeda antara dua gambar, 0-255. */
function beda(a, b) {
  const n = L / B, k = new Float64Array(n * n);
  for (let i = 0; i < L * L; i++) { const q = Math.floor(Math.floor(i / L) / B) * n + Math.floor((i % L) / B); for (let c = 0; c < 3; c++) k[q] += Math.abs(a[i * 3 + c] - b[i * 3 + c]); }
  return Math.max(...k) / (B * B * 3);
}

export async function uji(args) {
  const simpan = args[0] === "simpan", pilih = args.slice(simpan ? 1 : 0), salah = pilih.filter((x) => !GAMBAR[x]);
  if (salah.length) { console.error(`Tidak dikenal: ${salah.join(", ")}. Pilihan: ${Object.keys(GAMBAR).join(", ")}`); process.exit(1); }
  if (/blender\.exe/i.test(spawnSync("tasklist", ["/FI", "IMAGENAME eq blender.exe"], { encoding: "utf8" }).stdout ?? "")) { console.error("Ada Blender yang sedang berjalan. Tunggu sampai selesai."); process.exit(1); }
  fs.rmSync(S, { recursive: true, force: true });
  for (const d of [S, ACUAN]) fs.mkdirSync(d, { recursive: true });
  const nama = pilih.length ? pilih : Object.keys(GAMBAR), antre = [...nama], gagal = new Map();
  await Promise.all([0, 1].map(async () => { for (let n; (n = antre.shift()); ) { const e = await blender(n); if (e) gagal.set(n, e); } }));
  const berubah = [];
  for (const n of nama) {
    const baru = path.join(S, `${n}-1.png`), lama = path.join(ACUAN, `${n}.jpg`);
    if (gagal.has(n)) { console.log(`RUSAK    ${n}: ${gagal.get(n)}`); continue; }
    if (simpan || !fs.existsSync(lama)) { spawnSync("ffmpeg", ["-v", "error", "-y", "-i", baru, "-q:v", "2", lama]); console.log(`disimpan ${n}`); continue; }
    const d = beda(piksel(lama), piksel(baru));
    console.log(`${d > BATAS ? "BERUBAH " : "sama    "} ${n.padEnd(12)} ${d.toFixed(1)}`);
    if (d > BATAS) berubah.push(n);
  }
  if (berubah.length) {
    const f = path.join(S, "beda.jpg"), baris = berubah.map((n, i) => `[${i * 2}]scale=${L}:${L},format=rgb24,split[a${i}][c${i}];[${i * 2 + 1}]scale=${L}:${L},format=rgb24,split[b${i}][d${i}];[c${i}][d${i}]blend=all_mode=difference,lutrgb=r=val*5:g=val*5:b=val*5[e${i}];[a${i}][b${i}][e${i}]hstack=3[r${i}]`).join(";");
    spawnSync("ffmpeg", ["-v", "error", "-y", ...berubah.flatMap((n) => ["-i", path.join(ACUAN, `${n}.jpg`), "-i", path.join(S, `${n}-1.png`)]), "-filter_complex", `${baris};${berubah.map((_, i) => `[r${i}]`).join("")}${berubah.length > 1 ? `vstack=${berubah.length}` : "copy"}`, "-frames:v", "1", "-q:v", "3", f]);
    console.log(`lihat gambar: ${f}\nKalau perubahannya memang disengaja: node kit/studio.mjs uji simpan ${berubah.join(" ")}`);
  }
  console.log(`${nama.length} gambar, ${berubah.length} berubah, ${gagal.size} rusak.`);
  if (berubah.length || gagal.size) process.exit(1);
}

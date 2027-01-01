// Memeriksa watermark kanal di proyek video. node kit/cek-watermark.mjs [id ...]
// Aturannya: .agents/skills/buat-video/gaya/watermark.md
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const AKAR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), K = path.join(AKAR, "projects/konten"), WM = "@ztxalfa";
const id = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(K).filter((x) => /tokoh_bulat|pemeran|3D Real Setup 1/.test(["blender/baju.py", "blender/bersama.py", "blender/pendaki.py", "brief.json"].map((f) => { try { return fs.readFileSync(path.join(K, x, f), "utf8"); } catch { return ""; } }).join("")));
let gagal = 0;
for (const x of id) {
  const d = path.join(K, x), baca = (f) => { try { return fs.readFileSync(path.join(d, f), "utf8"); } catch { return ""; } }, h = baca("index.html"), a = baca("app.js"), cacat = [];
  const c = baca("styles.css") + (h.includes("kit/setup1/caption.css") ? fs.readFileSync(path.join(AKAR, "kit/setup1/caption.css"), "utf8") : ""); // gaya bersama semua video dari new-setup1
  if (!h) { console.log(`BELUM ADA  ${x}: index.html belum dibuat. Salin dari proyek Setup 1 terbaru, watermark-nya ikut terbawa.`); continue; }
  const isi = h.match(/id="wm"[^>]*>([^<]*)</)?.[1]?.trim(), gaya = c.match(/#wm\s*\{([^}]*)\}/)?.[1] ?? "", atas = +(gaya.match(/top:\s*(\d+)px/)?.[1] ?? -1), hud = /id="hud"/.test(h);
  if (isi !== WM) cacat.push(`tulisannya "${isi ?? "tidak ada"}", harus ${WM}`);
  if (!gaya) cacat.push("gaya #wm tidak ada di styles.css");
  else if (atas < 142) cacat.push(`top ${atas}px tertutup kotak pencarian, pakai ${hud ? 202 : 146}px`);
  if (/["'#]#?wm["'][^\n]*(autoAlpha|opacity|display)/.test(a)) cacat.push("app.js menyembunyikan watermark di sebagian video");
  console.log(cacat.length ? `GAGAL      ${x}: ${cacat.join("; ")}` : `BAIK       ${x}: ${isi} di ${atas}px`);
  gagal += cacat.length;
}
process.exit(gagal ? 1 : 0);

// Gerbang sebelum render penuh: setiap frame diperiksa, lalu gambarnya harus benar-benar dilihat.
//   node kit/blender/gerbang.mjs periksa <adegan.py> <folder laporan> [id ...]   periksa adegan dan buat lembar gambar
//   node kit/blender/gerbang.mjs dilihat <folder laporan> <id> "<apa yang kamu lihat di lembarnya>"
//   node kit/blender/gerbang.mjs status  <adegan.py> <folder laporan> <id ...>
// Di buat.mjs:  import { pastikan } from "../../../kit/blender/gerbang.mjs"; pastikan("blender/adegan.py", "renders/periksa", daftarId);
// Laporan menjadi basi begitu adegan.py atau kit/blender berubah, jadi perbaikan selalu diperiksa ulang.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const KIT = path.dirname(fileURLToPath(import.meta.url)), AKAR = path.resolve(KIT, "../..");
const py = (d) => fs.readdirSync(d).filter((x) => x.endsWith(".py")).sort().map((x) => path.join(d, x));

// Adegan yang ditulis sebagai `def nama(T0=..., T1=...)` dihitung sendiri-sendiri: membetulkan satu adegan
// tidak membuat laporan adegan lain basi. Berkas bersama dan kit tetap memengaruhi semuanya.
export function sidik(adegan, id) {
  const h = createHash("sha256"), KECUALI = ["lihat_aset.py", "lihat_pustaka.py"];
  for (const f of new Set([...py(path.dirname(path.resolve(adegan))), ...py(KIT)])) {
    const nama = path.basename(f);
    if (KECUALI.includes(nama) || nama.startsWith("lihat_")) continue;
    const s = fs.readFileSync(f, "utf8").split(/^(?=def |class |if __name__)/m);
    for (const b of s) { const m = b.match(/^def (\w+)\(T0=/); if (!id || !m || m[1] === id) h.update(b); }
  }
  return h.digest("hex").slice(0, 16);
}

const baca = (f) => { try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return null; } };

export function status(adegan, laporan, id) {
  const l = baca(path.join(laporan, id, "laporan.json")), v = baca(path.join(laporan, id, "dilihat.json")), s = sidik(adegan, id);
  if (!l) return "belum diperiksa";
  if (l.sidik !== s) return "laporan basi, kodenya sudah berubah";
  if (l.langkah !== 1) return "baru diperiksa sebagian frame";
  if (l.gagal) return `${l.gagal} cacat belum dibetulkan`;
  if (v?.sidik !== s) return "lembar gambarnya belum dilihat";
  return null;
}

export function pastikan(adegan, laporan, ids) {
  const g = ids.map((id) => [id, status(adegan, laporan, id)]).filter((x) => x[1]);
  if (!g.length) return;
  console.error("RENDER PENUH DITOLAK\n" + g.map(([i, s]) => `  ${i}: ${s}`).join("\n"));
  console.error(`Jalankan: node kit/blender/gerbang.mjs periksa ${adegan} ${laporan} ${g.map((x) => x[0]).join(" ")}`);
  process.exit(2);
}

export function periksa(adegan, laporan, id) {
  const d = path.join(laporan, id), s = sidik(adegan, id);
  const r = spawnSync(path.join(AKAR, "tools/blender/blender.exe"), ["-b", "--factory-startup", "-P", path.join(KIT, "periksa_frame.py"), "--", adegan, id, d, "1"], { encoding: "utf8", maxBuffer: 1 << 28 });
  const l = baca(path.join(d, "laporan.json"));
  console.log((r.stdout || "").split(/\r?\n/).filter((x) => /^(PERIKSA|  GAGAL|  LIHAT)|Error|adegan.*line \d+/.test(x)).join("\n"));
  if (!l) { console.error(`Pemeriksaan ${id} tidak selesai: ${(r.stderr || "").slice(-300)}`); return false; }
  fs.writeFileSync(path.join(d, "laporan.json"), JSON.stringify({ ...l, sidik: s }, null, 1));
  // Gabungkan semua potret menjadi lembar 6 kolom supaya cepat dilihat.
  for (const j of ["bukti", "lihat"]) {
    const f = fs.readdirSync(d).filter((x) => x.startsWith(j + "-")).sort();
    for (let i = 0; i < f.length; i += 18) {
      const b = f.slice(i, i + 18), out = path.join(d, `lembar-${j}-${i / 18 + 1}.png`), kol = Math.min(6, b.length);
      const q = spawnSync("ffmpeg", ["-v", "error", "-y", ...b.flatMap((x) => ["-i", path.join(d, x)]), "-filter_complex", b.map((_, k) => `[${k}]scale=270:480[a${k}]`).join(";") + ";" + b.map((_, k) => `[a${k}]`).join("") + (b.length > 1 ? `xstack=inputs=${b.length}:layout=${b.map((_, k) => `${(k % kol) * 272}_${Math.floor(k / kol) * 482}`).join("|")}:fill=white` : "copy"), "-frames:v", "1", out], { encoding: "utf8" });
      console.log(q.status ? q.stderr : `  lihat gambar: ${out}`);
    }
  }
  return !l.gagal;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [cara, ...a] = process.argv.slice(2);
  if (cara === "periksa" && a.length >= 3) process.exit(a.slice(2).map((id) => periksa(a[0], a[1], id)).every(Boolean) ? 0 : 1);
  else if (cara === "status" && a.length >= 3) for (const id of a.slice(2)) console.log(`${id}: ${status(a[0], a[1], id) ?? "lolos"}`);
  else if (cara === "dilihat" && a.length >= 3) {
    const l = baca(path.join(a[0], a[1], "laporan.json"));
    if (!l || l.gagal) { console.error("Belum bisa: laporannya belum ada atau masih ada cacat."); process.exit(1); }
    if (a[2].trim().length < 60) { console.error("Tulis apa yang benar-benar terlihat di lembarnya: wajah, tangan, kaki, benda utama, latar."); process.exit(1); }
    fs.writeFileSync(path.join(a[0], a[1], "dilihat.json"), JSON.stringify({ sidik: l.sidik, catatan: a[2] }, null, 1));
    console.log(`${a[1]}: tercatat sudah dilihat`);
  } else { console.error("Lihat cara pakai di baris atas berkas ini."); process.exit(1); }
}

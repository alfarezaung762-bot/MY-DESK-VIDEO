// Pemeriksaan isi kit dan panduan, bagian dari: node kit/studio.mjs check
// Jalankan sesudah mengubah apa pun di kit atau panduan. Yang rusak ketahuan sekarang, bukan di tengah membuat video.
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { AKAR, INDEKS, SKILL, indeks, pindai } from "./pustaka.mjs";

const susuri = (d, cocok) => (fs.existsSync(path.join(AKAR, d)) ? fs.readdirSync(path.join(AKAR, d), { recursive: true }).map((f) => `${d}/${f.replaceAll("\\", "/")}`).filter((f) => cocok.test(f) && !/__pycache__|node_modules/.test(f)) : []);
const slug = (t) => t.toLowerCase().replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/[`*]/g, "").replace(/[^\p{L}\p{N}\s_-]/gu, "").trim().replace(/ /g, "-");

/** Tautan di semua panduan: berkasnya harus ada, dan judul yang dituju harus ada. */
function tautan() {
  const salah = [], teks = new Map(), isi = (f) => { if (!teks.has(f)) teks.set(f, fs.readFileSync(f, "utf8").replace(/```[\s\S]*?```/g, "")); return teks.get(f); };
  const judul = (f) => new Set([...isi(f).matchAll(/^#+ (.+)$/gm)].map((m) => slug(m[1])));
  for (const f of ["AGENTS.md", "README.md", "kit/README.md", "naskah-final/README.md", "projects/INDEX.md", ...susuri("docs", /\.md$/), ...susuri(".agents/skills/buat-video", /\.md$/)].filter((x) => fs.existsSync(path.join(AKAR, x)))) {
    for (const [, t] of isi(path.join(AKAR, f)).matchAll(/\]\(([^)\s]+)\)/g)) {
      if (/^(https?|mailto|#?$)/.test(t)) continue;
      const [a, h] = decodeURIComponent(t).split("#"), ke = a ? path.resolve(AKAR, path.dirname(f), a.replace(/:\d+$/, "")) : path.join(AKAR, f);
      if (path.relative(AKAR, ke).startsWith("explore")) continue; // hasil render tidak ikut Git
      if (!fs.existsSync(ke)) salah.push(`${f}: tautan ke ${t} putus`);
      else if (h && /\.md$/.test(ke) && !judul(ke).has(h)) salah.push(`${f}: judul #${h} tidak ada di ${path.basename(ke)}`);
    }
  }
  return salah;
}

/** { masalah, catatan } untuk seluruh kit dan panduan. */
export function cekKit() {
  const masalah = tautan(), catatan = [], P = pindai();
  for (const f of ["kit", "kit/setup1", "kit/blender", "kit/aset", "scripts"].flatMap((d) => (fs.existsSync(path.join(AKAR, d)) ? fs.readdirSync(path.join(AKAR, d)).filter((x) => /\.m?js$/.test(x)).map((x) => `${d}/${x}`) : [])).concat(["buat.mjs", "rakit.mjs", "app.js"].map((x) => `kit/template-setup1/${x}`))) {
    const r = spawnSync(process.execPath, ["--check", path.join(AKAR, f)], { encoding: "utf8" });
    if (r.status) masalah.push(`${f}: salah tulis, ${r.stderr.split("\n").find((x) => /Error/.test(x)) ?? ""}`);
  }
  const py = spawnSync("uv", ["run", "--no-project", "python", path.join(AKAR, "kit/cek_py.py")], { encoding: "utf8" });
  if (py.status) masalah.push(`kit/cek_py.py tidak jalan: ${(py.stderr || String(py.error)).slice(-200)}`);
  masalah.push(...(py.stdout ?? "").split(/\r?\n/).filter(Boolean));
  if (P.kosong.length) catatan.push(`belum ada keterangannya: ${P.kosong.map((x) => `${x.proyek}/${x.nama}`).join(", ")} - tulis docstring, lalu node kit/pustaka.mjs`);
  if (fs.readFileSync(INDEKS, "utf8") !== indeks(P)) catatan.push("indeks-otomatis.md sudah basi - jalankan: node kit/pustaka.mjs");
  const ajar = new Map(JSON.parse(fs.existsSync(path.join(SKILL, "belajar/video.json")) ? fs.readFileSync(path.join(SKILL, "belajar/video.json"), "utf8") : "[]").map((x) => [x.id, x])), K = path.join(AKAR, "projects/konten");
  for (const id of fs.readdirSync(K)) {
    if (!["project.json", "jadwal.json", "kata.js"].every((f) => fs.existsSync(path.join(K, id, f)))) continue;
    const { versi = 0 } = JSON.parse(fs.readFileSync(path.join(K, id, "project.json"), "utf8"));
    if (versi && ajar.get(id)?.versi !== versi) catatan.push(`konten/${id}: versi ${versi} belum jadi bahan belajar - jalankan: node kit/studio.mjs pelajari ${id}`);
  }
  return { masalah, catatan };
}

#!/usr/bin/env node
// Pelacak dan pengelola proyek video. Jalankan tanpa argumen untuk melihat bantuan.
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const KIT = path.join(ROOT, "kit");
const PROJECTS = path.join(ROOT, "projects");
const OUTPUT = "explore/video"; // satu-satunya tempat hasil render final
const KATEGORI = ["promo", "tutorial", "konten"];
const STATUS = ["draf", "review", "selesai", "rilis", "arsip"];
const KIT_PARTS = ["three", "dom"];
const HYPERFRAMES = path.join(ROOT, "runtimes/hyperframes/node_modules/hyperframes/bin/hyperframes.mjs");

const HELP = `Pemakaian: node kit/studio.mjs <perintah>   (atau: pnpm video <perintah>)

  list [kategori] [--status x]   daftar proyek
  check                          periksa semuanya: proyek, kode kit, tautan panduan, pustaka, dan bahan belajar
  index                          tulis ulang projects/INDEX.md
  new <kategori> <id> "<judul>"  proyek baru dari kit/template
  new-setup1 <id> "<judul>" [naskah-final/<folder>]
                                 proyek 3D Real Setup 1 (Blender); caption, jadwal, dan papan cerita terisi dari naskahnya
  uji [nama ...] [simpan]        apakah perubahan kit mengubah tampilan? Belasan gambar dibandingkan dengan acuan
  pelajari <id ...|semua>        jadikan video jadi sebagai bahan belajar (rakit.mjs menjalankannya sendiri)
  status <id> <status>           ubah status (${STATUS.join(", ")})
  render <id>                    render versi berikutnya ke ${OUTPUT}/ (tidak pernah menimpa)
  sync <id> [--force]            perbarui salinan kit/ di proyek

Kategori: ${KATEGORI.join(", ")}`;

const fail = (msg) => {
  console.error(msg);
  process.exit(1);
};
const dirs = (p) => (fs.existsSync(p) ? fs.readdirSync(p, { withFileTypes: true }).filter((e) => e.isDirectory()).map((e) => e.name) : []);
const files = (p, base = p) =>
  fs.readdirSync(p, { withFileTypes: true }).flatMap((e) => {
    const full = path.join(p, e.name);
    return e.isDirectory() ? files(full, base) : [path.relative(base, full).replaceAll("\\", "/")];
  });
const hash = (file) => createHash("sha1").update(fs.readFileSync(file, "utf8").replaceAll("\r\n", "\n")).digest("hex");
const readJson = (file) => JSON.parse(fs.readFileSync(file, "utf8"));
const writeJson = (file, data) => fs.writeFileSync(file, JSON.stringify(data, null, 2) + "\n");

/** projects/<kategori>/<id>/project.json — folder berawalan "_" bukan proyek. */
function findProjects() {
  const list = [];
  for (const kategori of dirs(PROJECTS)) {
    for (const id of dirs(path.join(PROJECTS, kategori))) {
      if (id.startsWith("_")) continue;
      const dir = path.join(PROJECTS, kategori, id);
      const metaFile = path.join(dir, "project.json");
      const meta = fs.existsSync(metaFile) ? readJson(metaFile) : { judul: "(tanpa project.json)", status: "?", versi: 0 };
      const htmlFile = path.join(dir, "index.html");
      const html = fs.existsSync(htmlFile) ? fs.readFileSync(htmlFile, "utf8") : "";
      const durasi = Number(/data-duration="([\d.]+)"/.exec(html)?.[1] ?? 0);
      list.push({ ...meta, id, kategori, dir, metaFile, durasi, adaMeta: fs.existsSync(metaFile), adaHtml: Boolean(html) });
    }
  }
  const order = (k) => (KATEGORI.indexOf(k) + 1 || 99);
  return list.sort((a, b) => order(a.kategori) - order(b.kategori) || a.id.localeCompare(b.id));
}

function getProject(id) {
  const found = findProjects().filter((p) => p.id === id);
  if (found.length !== 1) fail(found.length ? `ID "${id}" dipakai lebih dari sekali.` : `Proyek "${id}" tidak ada. Lihat: node kit/studio.mjs list`);
  return found[0];
}

function saveMeta(project, changes) {
  writeJson(project.metaFile, { ...readJson(project.metaFile), ...changes });
}

function writeIndex() {
  const lines = ["# Indeks proyek video", "", "Dibuat oleh `node kit/studio.mjs index`. Jangan diedit tangan; ubah `project.json` tiap proyek.", ""];
  const all = findProjects();
  for (const kategori of [...new Set(all.map((p) => p.kategori))]) {
    lines.push(`## ${kategori}`, "", "| ID | Judul | Status | Durasi | Versi | Render terakhir | Catatan |", "|---|---|---|---|---|---|---|");
    for (const p of all.filter((x) => x.kategori === kategori)) {
      const render = p.render ? `[${path.basename(p.render)}](../${p.render})` : "-";
      lines.push(`| [${p.id}](${kategori}/${p.id}/) | ${p.judul} | ${p.status} | ${p.durasi.toFixed(0)} dtk | v${p.versi} | ${render} | ${p.catatan || ""} |`);
    }
    lines.push("");
  }
  fs.mkdirSync(PROJECTS, { recursive: true });
  fs.writeFileSync(path.join(PROJECTS, "INDEX.md"), lines.join("\n"));
}

function list(args) {
  const status = args.includes("--status") ? args[args.indexOf("--status") + 1] : null;
  const kategori = args.find((a) => KATEGORI.includes(a));
  const rows = findProjects()
    .filter((p) => (!kategori || p.kategori === kategori) && (!status || p.status === status))
    .map((p) => [p.kategori, p.id, p.status, `v${p.versi}`, `${p.durasi.toFixed(0)}s`, p.render || "-"]);
  const table = [["KATEGORI", "ID", "STATUS", "VERSI", "DURASI", "RENDER TERAKHIR"], ...rows];
  const width = table[0].map((_, i) => Math.max(...table.map((r) => r[i].length)));
  for (const row of table) console.log(row.map((c, i) => c.padEnd(width[i])).join("  ").trimEnd());
}

/** Bandingkan salinan kit proyek dengan kit/ sumber. */
function kitState(dir) {
  const lockFile = path.join(dir, "kit/.kit-lock.json");
  if (!fs.existsSync(lockFile)) return null;
  const lock = readJson(lockFile);
  const behind = [];
  const edited = [];
  for (const part of KIT_PARTS) {
    for (const rel of files(path.join(KIT, part)).map((f) => `${part}/${f}`)) {
      const target = path.join(dir, "kit", rel);
      const mine = fs.existsSync(target) ? hash(target) : null;
      if (mine === hash(path.join(KIT, rel))) continue;
      (mine && mine !== lock[rel] ? edited : behind).push(rel);
    }
  }
  return { behind, edited };
}

async function check() {
  const { cekKit } = await import("./cek.mjs");
  const { masalah: problems, catatan: notes } = cekKit();
  const all = findProjects();
  const seen = new Set();
  for (const p of all) {
    const where = `${p.kategori}/${p.id}`;
    if (!KATEGORI.includes(p.kategori)) problems.push(`${where}: kategori tidak dikenal`);
    if (seen.has(p.id)) problems.push(`${where}: ID dipakai dua kali`);
    seen.add(p.id);
    if (!p.adaMeta) problems.push(`${where}: tidak ada project.json`);
    else if (!STATUS.includes(p.status)) problems.push(`${where}: status "${p.status}" tidak dikenal`);
    if (!p.adaHtml) problems.push(`${where}: tidak ada index.html`);
    if (p.render && !fs.existsSync(path.join(ROOT, p.render))) notes.push(`${where}: file render tidak ada di komputer ini (${p.render})`);
    const state = kitState(p.dir);
    if (state?.edited.length) notes.push(`${where}: kit diubah di proyek (${state.edited.join(", ")})`);
    if (state?.behind.length) notes.push(`${where}: kit tertinggal (${state.behind.join(", ")}) - jalankan: sync ${p.id}`);
  }
  for (const n of notes) console.log("catatan : " + n);
  for (const n of problems) console.log("MASALAH : " + n);
  console.log(`${all.length} proyek diperiksa, ${problems.length} masalah, ${notes.length} catatan.`);
  if (problems.length) process.exit(1);
}

function sync(dir, force) {
  const lockFile = path.join(dir, "kit/.kit-lock.json");
  const lock = fs.existsSync(lockFile) ? readJson(lockFile) : {};
  let copied = 0;
  const skipped = [];
  for (const part of KIT_PARTS) {
    for (const rel of files(path.join(KIT, part)).map((f) => `${part}/${f}`)) {
      const source = path.join(KIT, rel);
      const target = path.join(dir, "kit", rel);
      const mine = fs.existsSync(target) ? hash(target) : null;
      if (mine !== hash(source)) {
        if (mine && mine !== lock[rel] && !force) {
          skipped.push(rel);
          continue;
        }
        fs.mkdirSync(path.dirname(target), { recursive: true });
        fs.copyFileSync(source, target);
        copied++;
      }
      lock[rel] = hash(source);
    }
  }
  writeJson(lockFile, lock);
  return { copied, skipped };
}

function create([kategori, id, judul]) {
  if (!KATEGORI.includes(kategori) || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(id || "") || !judul) {
    fail(`Contoh: node kit/studio.mjs new konten tips-fokus "Tips fokus 30 detik"\nKategori: ${KATEGORI.join(", ")}; ID huruf kecil dipisah "-".`);
  }
  if (findProjects().some((p) => p.id === id)) fail(`ID "${id}" sudah dipakai.`);
  const dir = path.join(PROJECTS, kategori, id);
  fs.cpSync(path.join(KIT, "template"), dir, { recursive: true, errorOnExist: true });
  for (const name of files(dir)) {
    const file = path.join(dir, name);
    const text = fs.readFileSync(file, "utf8");
    if (text.includes("{{JUDUL}}")) {
      const safe = name.endsWith(".json") ? JSON.stringify(judul).slice(1, -1) : judul.replaceAll("<", "&lt;");
      fs.writeFileSync(file, text.replaceAll("{{JUDUL}}", () => safe));
    }
  }
  fs.cpSync(path.join(KIT, "vendor"), path.join(dir, "vendor"), { recursive: true });
  fs.cpSync(path.join(KIT, "assets"), path.join(dir, "assets"), { recursive: true });
  sync(dir, true);
  writeIndex();
  console.log(`Proyek dibuat: projects/${kategori}/${id}`);
}

/** Kalimat demi kalimat dari waktu-kata.json menjadi jadwal awal: satu adegan minimal 3 detik, tanpa sela, dan pas di frame. */
function jadwalAwal({ durasi, kata }, fps = 60) {
  const kelompok = [];
  let isi = [];
  for (const [i, k] of kata.entries()) {
    isi.push(k);
    if (i === kata.length - 1 || (/[.?!]["”]?$/.test(k.kata) && k.selesai - isi[0].mulai >= 3)) { kelompok.push(isi); isi = []; }
  }
  const sisa = kelompok.at(-1);
  if (kelompok.length > 1 && durasi - sisa[0].mulai < 3) kelompok.splice(-2, 2, [...kelompok.at(-2), ...sisa]); // kalimat terakhir yang terlalu pendek
  const awal = kelompok.map((q, i) => (i ? Math.round((q[0].mulai - 0.05) * fps) : 0)), akhir = Math.round(durasi * fps);
  return kelompok.map((q, i) => ({ id: `a${String(i + 1).padStart(2, "0")}`, mulai: +(awal[i] / fps).toFixed(3), frame: (awal[i + 1] ?? akhir) - awal[i], kalimat: q.map((k) => k.kata).join(" ") }));
}

/** Proyek 3D Real Setup 1. Modulnya dipakai langsung dari kit/blender/, jadi tidak ada yang disalin selain kerangkanya. */
function createSetup1([id, judul, naskah]) {
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(id || "") || !judul) {
    fail('Contoh: node kit/studio.mjs new-setup1 hujan-es "Hujan Es di Jakarta" naskah-final/009-hujan-es\nID huruf kecil dipisah "-". Folder naskahnya berisi waktu-kata.json dan suara-final.mp3.');
  }
  if (findProjects().some((p) => p.id === id)) fail(`ID "${id}" sudah dipakai.`);
  const folder = (naskah || "naskah-final/ISI-FOLDERNYA").replaceAll("\\", "/").replace(/\/+$/, "");
  let data = { durasi: 4, kata: [] };
  let adegan = [{ id: "contoh", mulai: 0, frame: 240, kalimat: "" }];
  if (naskah) {
    const file = path.join(ROOT, folder, "waktu-kata.json");
    if (!fs.existsSync(file)) fail(`Tidak ada ${folder}/waktu-kata.json. Buat dulu dengan scripts/waktu-kata.py, lalu ulangi.`);
    data = readJson(file);
    adegan = jadwalAwal(data);
  }
  const detik = (x) => String(+x.toFixed(2)).replace(".", ",");
  const isi = {
    ID: id, JUDUL: judul, DURASI: data.durasi, NASKAH: `${folder}/naskah.md`, NARASI: `${folder}/suara-final.mp3`,
    KATA: JSON.stringify(data.kata.map((k) => ({ k: k.kata, a: k.mulai, z: k.selesai }))),
    JADWAL: JSON.stringify({ fps: 60, durasi: data.durasi, adegan: adegan.map(({ id: i, mulai, frame }) => ({ id: i, mulai, frame })) }, null, 2),
    PAPAN: adegan.map((a) => `| ${a.id} | ${detik(a.mulai)}-${detik(a.mulai + a.frame / 60)} | ${a.kalimat.replaceAll("|", "/")} | | | | | |`).join("\n"),
  };
  const dir = path.join(PROJECTS, "konten", id);
  fs.cpSync(path.join(KIT, "template-setup1"), dir, { recursive: true, errorOnExist: true });
  for (const name of files(dir)) {
    const file = path.join(dir, name);
    const aman = (k, v) => (k !== "JUDUL" ? String(v) : name.endsWith(".json") ? JSON.stringify(v).slice(1, -1) : name.endsWith(".html") ? v.replaceAll("<", "&lt;") : v);
    fs.writeFileSync(file, fs.readFileSync(file, "utf8").replace(/\{\{([A-Z]+)\}\}/g, (x, k) => (k in isi ? aman(k, isi[k]) : x)));
  }
  writeIndex();
  console.log(`Proyek dibuat: projects/konten/${id} (${adegan.length} adegan, ${data.durasi} detik)`);
  console.log(`Berikutnya: isi brief.json dan papan-cerita.md, lalu ikuti .agents/skills/buat-video/PROTOKOL-SETUP-1.md mulai langkah 5.`);
  if (naskah) console.log("Jadwalnya baru dibagi per kalimat. Gabung, pecah, dan beri nama adegannya sesuai papan cerita; jumlah framenya harus tetap sama.");
}

function render(id) {
  const project = getProject(id);
  if (!fs.existsSync(HYPERFRAMES)) fail("HyperFrames belum terpasang: cd runtimes/hyperframes && npm ci");
  const pattern = new RegExp(`^${id}-v(\\d+)-1080p60\\.mp4$`);
  fs.mkdirSync(path.join(ROOT, OUTPUT), { recursive: true });
  const existing = fs.readdirSync(path.join(ROOT, OUTPUT)).map((f) => Number(pattern.exec(f)?.[1] ?? 0));
  const versi = Math.max(project.versi || 0, ...existing) + 1;
  const output = `${OUTPUT}/${id}-v${versi}-1080p60.mp4`;
  const args = [HYPERFRAMES, "render", project.dir, "--resolution", "portrait", "--fps", "60", "--quality", "high", "-o", path.join(ROOT, output)];
  const result = spawnSync(process.execPath, args, { stdio: "inherit", cwd: project.dir });
  if (result.status !== 0 || !fs.existsSync(path.join(ROOT, output))) fail("Render gagal; metadata tidak diubah.");
  saveMeta(project, { versi, render: output, status: "review" });
  writeIndex();
  console.log(`Selesai: ${output}`);
}

const [command, ...args] = process.argv.slice(2);
if (command === "list") list(args);
else if (command === "check") await check();
else if (command === "index") {
  writeIndex();
  console.log("projects/INDEX.md diperbarui.");
} else if (command === "new") create(args);
else if (command === "new-setup1") createSetup1(args);
else if (command === "uji") await (await import("./uji.mjs")).uji(args);
else if (command === "pelajari") {
  if (!args.length) fail("Contoh: node kit/studio.mjs pelajari hujan-es   (atau: pelajari semua)");
  const { pelajari } = await import("./pelajari.mjs");
  await pelajari(args).catch((e) => fail(e.message));
}
else if (command === "status") {
  const [id, status] = args;
  if (!STATUS.includes(status)) fail(`Status harus salah satu: ${STATUS.join(", ")}`);
  saveMeta(getProject(id), { status });
  writeIndex();
  console.log(`${id}: ${status}`);
} else if (command === "render") render(args[0]);
else if (command === "sync") {
  const project = getProject(args[0]);
  if (!fs.existsSync(path.join(project.dir, "kit")) && !args.includes("--force")) {
    fail("Proyek ini belum memakai kit (proyek lama). Pakai --force hanya bila kodenya sudah disesuaikan.");
  }
  const { copied, skipped } = sync(project.dir, args.includes("--force"));
  console.log(`${copied} file kit diperbarui.` + (skipped.length ? ` Dilewati karena diubah di proyek: ${skipped.join(", ")} (--force untuk menimpa).` : ""));
} else console.log(HELP);

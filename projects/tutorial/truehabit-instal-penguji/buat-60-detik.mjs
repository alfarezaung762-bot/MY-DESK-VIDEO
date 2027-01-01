// Membuat versi 1 menit dari video ini: node buat-60-detik.mjs <folder-sementara> [siap|suara|render <hasil.mp4>]
// Jeda diam narasi dipangkas, sisanya dipercepat rata, dan layar QR tetap 5 detik.
// Proyek sementaranya harus di luar repo, karena berisi foto layar yang tidak boleh masuk git.
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const DIR = path.dirname(fileURLToPath(import.meta.url));
const [TMP, step = "siap", output] = process.argv.slice(2);
if (!TMP) throw new Error("folder sementara wajib diisi");
const TOTAL = 60;
const SOURCE = 87.9;
const QR = 82.5; // dari sini kecepatannya normal
const QR_OUT = TOTAL - (SOURCE - QR);
const PAUSE = 0.1;

const run = (cmd, args) => {
  const r = spawnSync(cmd, args, { encoding: "utf8", maxBuffer: 1 << 28 });
  if (r.status !== 0) throw new Error(`${cmd}: ${(r.stderr || r.stdout).slice(-900)}`);
  return r.stderr + r.stdout;
};

/* Bagian bicara dan diam, dibaca langsung dari rekamannya */
const vo = path.join(DIR, "assets/voiceover.mp3");
const log = run("ffmpeg", ["-i", vo, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"]);
const starts = [...log.matchAll(/silence_start: ([\d.]+)/g)].map((m) => +m[1]);
const ends = [...log.matchAll(/silence_end: ([\d.]+)/g)].map((m) => +m[1]);
const parts = [];
let at = 0;
starts.forEach((s, i) => {
  parts.push({ a: at, b: s }, { a: s, b: ends[i] ?? QR, quiet: true });
  at = ends[i] ?? QR;
});
if (at < QR) parts.at(-1).b = QR; // ekor setelah kata terakhir
const spoken = parts.filter((p) => !p.quiet).reduce((n, p) => n + p.b - p.a, 0);
const speed = spoken / (QR_OUT - PAUSE * parts.filter((p) => p.quiet).length);
let out = 0;
for (const p of parts) {
  p.out = out;
  p.len = p.quiet ? PAUSE : (p.b - p.a) / speed;
  out += p.len;
}
const toOut = (t) => {
  if (t >= QR) return QR_OUT + t - QR;
  const p = parts.find((q) => t < q.b);
  return p.out + ((t - p.a) / (p.b - p.a)) * p.len;
};

/* Tempo gambar: sama dengan suaranya, tetapi pergantian kecepatannya dihaluskan */
const FPS = 60;
const n = Math.round(QR_OUT * FPS);
const rate = Array.from({ length: n }, (_, i) => {
  const t = (i + 0.5) / FPS;
  const p = parts.findLast((q) => q.out <= t);
  return (p.b - p.a) / p.len;
});
const sigma = 0.2 * FPS;
const smooth = rate.map((_, i) => {
  let sum = 0, w = 0;
  for (let j = Math.max(0, i - 40); j <= Math.min(n - 1, i + 40); j++) {
    const k = Math.exp(-((i - j) ** 2) / (2 * sigma * sigma));
    sum += rate[j] * k;
    w += k;
  }
  return sum / w;
});
const fix = QR / (smooth.reduce((a, b) => a + b, 0) / FPS);
const table = [0];
for (const r of smooth) table.push(table.at(-1) + (r * fix) / FPS);
while (table.length <= TOTAL * FPS) table.push(QR + (table.length - 1) / FPS - QR_OUT);
let worst = 0;
for (let i = 0; i <= n; i++) worst = Math.max(worst, Math.abs(toOut(Math.min(table[i], QR)) - i / FPS));
console.log(`suara ${speed.toFixed(2)}x, selisih gambar-suara terbesar ${(worst * 1000).toFixed(0)} ms, kecepatan gambar terbesar ${(Math.max(...smooth) * fix).toFixed(1)}x`);

const html = fs.readFileSync(path.join(DIR, "index.html"), "utf8");
if (step === "siap" || step === "render") {
  fs.mkdirSync(TMP, { recursive: true });
  for (const f of ["assets", "vendor"]) fs.cpSync(path.join(DIR, f), path.join(TMP, f), { recursive: true });
  fs.copyFileSync(path.join(DIR, "styles.css"), path.join(TMP, "styles.css"));
  fs.writeFileSync(path.join(TMP, "index.html"), html.replaceAll('data-duration="87.90"', 'data-duration="60.00"').replace(/^\s*<audio .*<\/audio>\r?\n/gm, ""));
  const app = fs.readFileSync(path.join(DIR, "app.js"), "utf8").replace('window.__timelines["main"] = tl;', `const SRC = [${table.map((v) => v.toFixed(4)).join(",")}];
const master = gsap.timeline({ paused: true });
master.fromTo(tl, { time: 0 }, { time: ${SOURCE}, duration: ${TOTAL}, ease: (p) => {
  const x = p * ${TOTAL * FPS}, i = Math.min(Math.floor(x), SRC.length - 2);
  return (SRC[i] + (SRC[i + 1] - SRC[i]) * (x - i)) / ${SOURCE};
} }, 0);
window.__timelines["main"] = master;`);
  if (!app.includes("const master")) throw new Error("penanda timeline tidak ditemukan");
  fs.writeFileSync(path.join(TMP, "app.js"), app);
}

if (step === "suara" || step === "render") {
  const f = [];
  parts.forEach((p, i) => {
    const mid = (p.a + p.b) / 2;
    const cut = p.quiet ? `atrim=${(mid - PAUSE / 2).toFixed(4)}:${(mid + PAUSE / 2).toFixed(4)},asetpts=PTS-STARTPTS` : `atrim=${p.a}:${p.b},asetpts=PTS-STARTPTS,atempo=${speed.toFixed(5)}`;
    f.push(`[v${i}]${cut},apad,atrim=duration=${p.len.toFixed(5)},afade=t=in:d=0.004,areverse,afade=t=in:d=0.004,areverse[s${i}]`);
  });
  f.unshift(`[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=${parts.length}${parts.map((_, i) => `[v${i}]`).join("")}`);
  f.push(`${parts.map((_, i) => `[s${i}]`).join("")}concat=n=${parts.length}:v=0:a=1[vo]`);
  f.push(`[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:${TOTAL},volume=0.10,afade=t=in:d=1.2,afade=t=out:st=${TOTAL - 2.4}:d=2.4[bgm]`);
  const sfx = [...html.matchAll(/src="(assets\/sfx\/[^"]+)"[^>]*data-start="([\d.]+)"[^>]*data-volume="([\d.]+)"/g)];
  sfx.forEach((m, i) => {
    const ms = Math.round(toOut(+m[2]) * 1000);
    f.push(`[${i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,volume=${m[3]},adelay=${ms}|${ms}[x${i}]`);
  });
  f.push(`[vo]apad,atrim=duration=${TOTAL}[vop];[vop][bgm]${sfx.map((_, i) => `[x${i}]`).join("")}amix=inputs=${sfx.length + 2}:normalize=0:duration=first,volume=8.8dB,aresample=192000,alimiter=limit=0.84:attack=5:release=60:level=disabled,aresample=48000[mix]`);
  run("ffmpeg", ["-y", "-i", vo, "-i", path.join(DIR, "assets/bgm.mp3"), ...sfx.flatMap((m) => ["-i", path.join(DIR, m[1])]), "-filter_complex", f.join(";"), "-map", "[mix]", path.join(TMP, "suara.wav")]);
  console.log("suara.wav siap");
}

if (step === "render") {
  if (!output || fs.existsSync(output)) throw new Error("nama hasil kosong atau sudah dipakai");
  const cli = path.resolve(DIR, "../../../runtimes/hyperframes/node_modules/hyperframes/dist/cli.js");
  const bisu = path.join(TMP, "bisu.mp4");
  run(process.execPath, [cli, "render", TMP, "--resolution", "portrait", "--fps", "60", "--quality", "high", "-o", bisu]);
  run("ffmpeg", ["-n", "-i", bisu, "-i", path.join(TMP, "suara.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", String(TOTAL), "-movflags", "+faststart", output]);
  console.log(`selesai: ${output}`);
}

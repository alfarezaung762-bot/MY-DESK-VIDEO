// Langkah akhir: gabung klip, suara, caption, dan label menjadi explore/video/*.mp4
//   node rakit.mjs                 semuanya
//   node rakit.mjs suara           hanya suaranya
//   node rakit.mjs uji 5.9,14.7    gambar uji di detik tertentu -> renders/uji-01.png, dst.
// Caption dan label dipotret transparan hanya saat berubah, lalu ditempel dengan ffmpeg. Ini jauh lebih ringan
// untuk SSD dan RAM daripada `studio.mjs render`, yang mengurai seluruh video menjadi ribuan gambar.
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const P = path.dirname(fileURLToPath(import.meta.url)), R = path.resolve(P, "../../.."), ID = path.basename(P), FPS = 60, DURASI = 83;
process.chdir(P);
fs.mkdirSync("renders", { recursive: true });
const { adegan } = JSON.parse(fs.readFileSync("jadwal.json", "utf8"));
const log = (s) => { const b = `${new Date().toLocaleTimeString("id-ID")} ${s}`; console.log(b); fs.appendFileSync("renders/log.txt", b + "\n"); };
const jalan = (apa, c, a, o = {}) => {
  const r = spawnSync(c, a, { encoding: "utf8", maxBuffer: 1 << 28, ...o });
  if (r.status !== 0) { log(`GAGAL ${apa}: ${(r.stderr || r.stdout || String(r.error)).slice(-600)}`); process.exit(1); }
  return `${r.stdout}\n${r.stderr}`.trim();
};
const nomor = (i) => `renders/label/${String(i + 1).padStart(5, "0")}.png`;

async function potret(waktu) {
  const butuh = createRequire(path.join(R, "runtimes/hyperframes/package.json"));
  const m = await import(pathToFileURL(butuh.resolve("puppeteer-core")).href);
  const akar = path.join(os.homedir(), ".cache/hyperframes/chrome");
  const exe = fs.readdirSync(akar, { recursive: true }).find((f) => f.endsWith("chrome-headless-shell.exe"));
  const b = await (m.default ?? m).launch({ executablePath: path.join(akar, exe), headless: "shell", args: ["--allow-file-access-from-files", "--hide-scrollbars"] });
  const h = await b.newPage();
  await h.setViewport({ width: 720, height: 1280, deviceScaleFactor: 1.5 });
  await h.goto(pathToFileURL(path.join(P, "index.html")).href, { waitUntil: "load" });
  await h.addStyleTag({ content: "html,body,#root{background:transparent!important}#gambar{display:none!important}#main{visibility:visible!important;opacity:1!important}" });
  const huruf = await h.evaluate(async () => { await Promise.all([document.fonts.load('700 40px "Fredoka"', "Aa"), document.fonts.load('800 23px "Nunito"', "Aa")]); return document.fonts.check('700 40px "Fredoka"') && document.fonts.check('800 23px "Nunito"'); });
  if (!huruf) log("PERINGATAN: huruf caption tidak termuat");
  const tanda = await h.evaluate((waktu) => {
    const tl = window.__timelines.main, e = [...document.querySelectorAll(".kata, .lbl")];
    return waktu.map((t) => { tl.seek(t, false); return e.map((x, i) => (x.style.visibility === "hidden" ? "" : i + x.style.cssText + x.textContent)).join(""); });
  }, waktu);
  fs.rmSync("renders/label", { recursive: true, force: true });
  fs.mkdirSync("renders/label", { recursive: true });
  let asal, n = 0;
  for (const [i, t] of waktu.entries()) {
    if (i && tanda[i] === tanda[i - 1]) { fs.linkSync(asal, nomor(i)); continue; }
    asal = nomor(i);
    await h.evaluate((t) => { window.__timelines.main.seek(t, false); }, t);
    await h.screenshot({ path: asal, type: "png", omitBackground: true, optimizeForSpeed: true });
    n++;
  }
  await b.close();
  return n;
}

if (process.argv[2] === "uji") {
  const waktu = process.argv[3].split(",").map(Number);
  await potret(waktu);
  waktu.forEach((t, i) => {
    let mulai = 0;
    const a = adegan.find((x) => { if (t < mulai + x.frame / 30) return true; mulai += x.frame / 30; return false; });
    jalan("gambar uji", "ffmpeg", ["-v", "error", "-y", "-ss", (t - mulai).toFixed(3), "-i", `assets/video/${a.id}.mp4`, "-i", nomor(i), "-filter_complex", "[0]scale=in_color_matrix=bt601,format=gbrp[v];[v][1]overlay=format=gbrp,format=rgb24", "-frames:v", "1", `renders/uji-${String(i + 1).padStart(2, "0")}.png`]);
  });
  process.exit(0);
}

const ukur = (f) => {
  const t = jalan("mengukur", "ffmpeg", ["-hide_banner", "-nostats", "-i", f, ...(f.endsWith(".mp4") ? ["-vf", "blackdetect=d=0.1"] : ["-vn"]), "-af", "ebur128=peak=true", "-f", "null", "-"]);
  const hitam = [...t.matchAll(/black_start:(\S+)/g)].map((x) => x[1]);
  return t.slice(t.lastIndexOf("Summary")).match(/I:\s+\S+ LUFS|Peak:\s+\S+ dBFS/g).join(", ").replace(/\s+/g, " ") + (hitam.length ? `, LAYAR HITAM di detik ${hitam.join(" ")}` : "");
};
jalan("efek suara", "uv", ["run", "efek.py"]);
jalan("mencampur suara", "ffmpeg", ["-v", "error", "-y", "-i", "assets/voiceover.mp3", "-i", "assets/sfx.wav", "-filter_complex", `[0]aresample=48000,aformat=channel_layouts=stereo[a];[1]aformat=channel_layouts=stereo,volume=0.8[b];[a][b]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.87:level=disabled,apad=whole_dur=${DURASI},atrim=0:${DURASI}`, "assets/suara.wav"]);
log(`suara campur ${ukur("assets/suara.wav")}`);
if (process.argv[2] === "suara") process.exit(0);

fs.writeFileSync("renders/daftar.txt", adegan.map((a) => `file '../assets/video/${a.id}.mp4'`).join("\n"));
jalan("menggabung klip", "ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "renders/daftar.txt", "-c", "copy", "assets/video/gambar.mp4"]);
log("memotret caption dan label");
log(`${await potret(Array.from({ length: DURASI * FPS }, (_, i) => i / FPS))} gambar caption selesai, menempelkan ke video`);
const meta = JSON.parse(fs.readFileSync("project.json", "utf8")), V = path.join(R, "explore/video");
const versi = Math.max(meta.versi || 0, ...fs.readdirSync(V).map((x) => +(x.match(new RegExp(`^${ID}-v(\\d+)-`))?.[1] ?? 0))) + 1;
const hasil = `explore/video/${ID}-v${versi}-1080p60.mp4`;
jalan("menempel caption", "ffmpeg", ["-v", "error", "-n", "-i", "assets/video/gambar.mp4", "-framerate", String(FPS), "-i", "renders/label/%05d.png", "-i", "assets/suara.wav", "-filter_complex",
  `[0:v]fps=${FPS},scale=in_color_matrix=bt601:in_range=tv,format=gbrp[v];[1:v]format=gbrap[l];[v][l]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[o]`,
  "-map", "[o]", "-map", "2:a", "-t", String(DURASI), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", String(FPS), "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", path.join(R, hasil)]);
fs.writeFileSync("project.json", JSON.stringify({ ...meta, versi, render: hasil }, null, 2) + "\n");
jalan("memperbarui daftar proyek", process.execPath, [path.join(R, "kit/studio.mjs"), "status", ID, "review"], { cwd: R });
fs.rmSync("renders/label", { recursive: true, force: true });
const info = jalan("memeriksa hasil", "ffprobe", ["-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames,color_space:format=duration,size", "-of", "csv=p=0", path.join(R, hasil)]).replace(/\s+/g, " | ");
log(`SELESAI ${hasil} | ${info} | ${ukur(path.join(R, hasil))}`);

// Langkah akhir: gabung klip, suara, caption, dan label menjadi explore/video/*.mp4
//   node rakit.mjs                 semuanya (menolak kalau labelnya belum dilihat)
//   node rakit.mjs label           potret semua label di atas klip jadi
//   node rakit.mjs dilihat "..."   catat bahwa lembar labelnya sudah dilihat
//   node rakit.mjs suara           hanya suaranya
//   node rakit.mjs uji 5.9,14.7    gambar uji di detik tertentu -> renders/uji-01.png, dst.
// Caption dan label dipotret transparan hanya saat berubah, lalu ditempel dengan ffmpeg. Ini jauh lebih ringan
// untuk SSD dan RAM daripada mengurai seluruh video menjadi ribuan gambar.
import fs from "node:fs";
import path from "node:path";
import { AKAR, KE_RGB, KE_VIDEO, adeganDi, cekJadwal, geser, halaman, jumlahFrame, klip, matriks, proyek } from "./alat.mjs";
import { bacaLabel, catatDilihat, kurangLabel, potretLabel } from "./label.mjs";

const nomor = (i) => `renders/label/${String(i + 1).padStart(5, "0")}.png`;

/** Potret lapisan caption dan label di tiap waktu. Gambar yang sama cukup sekali. */
async function potret(h, waktu) {
  const tanda = await h.evaluate((waktu) => {
    const tl = window.__timelines.main, e = [...document.querySelectorAll(".kata, .lbl, #kilat, [data-gerak]")];
    return waktu.map((t) => { tl.seek(t, false); return e.map((x, i) => (x.style.visibility === "hidden" ? "" : i + x.style.cssText + x.textContent)).join(""); });
  }, waktu);
  fs.rmSync("renders/label", { recursive: true, force: true });
  fs.mkdirSync("renders/label", { recursive: true });
  let asal, n = 0;
  for (const [i, t] of waktu.entries()) {
    if (i && tanda[i] === tanda[i - 1]) { fs.linkSync(asal, nomor(i)); continue; }
    asal = nomor(i);
    await geser(h, t);
    await h.screenshot({ path: asal, type: "png", omitBackground: true, optimizeForSpeed: true });
    n++;
  }
  return n;
}

async function uji(p, daftar) {
  const waktu = daftar.split(",").map(Number), { b, h } = await halaman(p);
  await potret(h, waktu);
  await b.close();
  for (const [i, t] of waktu.entries()) {
    const a = adeganDi(p, t), f = `renders/uji-${String(i + 1).padStart(2, "0")}.png`;
    p.jalan("gambar uji", "ffmpeg", ["-v", "error", "-y", "-ss", a.di.toFixed(3), "-i", klip(a.id), "-i", nomor(i), "-filter_complex", `[0]${KE_RGB(matriks(klip(a.id)))}[v];[v][1]overlay=format=gbrp,format=rgb24`, "-frames:v", "1", f]);
    console.log(`  lihat gambar: ${path.join(p.dir, f)}`);
  }
}

function ukur(p, f) {
  const t = p.jalan("mengukur", "ffmpeg", ["-hide_banner", "-nostats", "-i", f, ...(f.endsWith(".mp4") ? ["-vf", "blackdetect=d=0.1"] : ["-vn"]), "-af", "ebur128=peak=true", "-f", "null", "-"]);
  const hitam = [...t.matchAll(/black_start:(\S+)/g)].map((x) => x[1]);
  return t.slice(t.lastIndexOf("Summary")).match(/I:\s+\S+ LUFS|Peak:\s+\S+ dBFS/g).join(", ").replace(/\s+/g, " ") + (hitam.length ? `, LAYAR HITAM di detik ${hitam.join(" ")}` : "");
}

// Pemampat AAC dijalankan dengan -aac_tns 0: tanpa itu satu titik di video salju melonjak 3 dB di atas batas.
/** keras: berapa dB suara akhirnya dinaikkan dari campuran suara.py (-14,5 LUFS). 3 = permintaan pemilik 1 Januari 2027, hasilnya sekitar -11,7. */
export async function rakit(url, [cara, ...a] = [], { keras = 3 } = {}) {
  const p = proyek(url), { adegan, fps, durasi, id, log, gagal, jalan } = p;
  const campur = () => { const t = jalan("mencampur suara", "uv", ["run", "suara.py"]); if (cara === "suara") console.log(t); log(`suara campur ${ukur(p, "assets/suara.wav")}`); };
  if (cara === "uji") return uji(p, a[0]);
  if (cara === "label") { if (!(await potretLabel(p, { semua: a[0] === "semua" }))) console.log("Semua label sudah dilihat. Ulangi semuanya: node rakit.mjs label semua"); return; }
  if (cara === "dilihat") return catatDilihat(p, a.join(" "));
  if (cara === "suara") return campur();
  if (cara) gagal(`perintah "${cara}" tidak dikenal. Pilihan: label, dilihat, suara, uji, atau kosong`);

  cekJadwal(p);
  const belum = adegan.filter((x) => jumlahFrame(klip(x.id)) !== x.frame).map((x) => x.id);
  if (belum.length) gagal(`klip belum lengkap: ${belum.join(", ")}. Jalankan: node buat.mjs`);
  const wm = jalan("watermark", process.execPath, [path.join(AKAR, "kit/cek-watermark.mjs"), id]);
  const { b, h } = await halaman(p), kurang = kurangLabel(await bacaLabel(p, h));
  if (kurang.length) { await b.close(); gagal(`label belum boleh dirakit:\n  ${kurang.join("\n  ")}\nJalankan: node rakit.mjs label`); }
  log(wm.trim().replace(/\s+/g, " "));
  campur();

  // Semua klip disamakan ke bt709. Klip lama yang belum bertanda diubah dulu, tanpa menyentuh aslinya.
  fs.rmSync("renders/seragam", { recursive: true, force: true });
  const beda = adegan.filter((x) => matriks(klip(x.id)) !== "bt709"), serempak = beda.length === adegan.length;
  if (beda.length && !serempak) {
    fs.mkdirSync("renders/seragam", { recursive: true });
    for (const x of beda) jalan(`menyamakan warna ${x.id}`, "ffmpeg", ["-v", "error", "-y", "-i", klip(x.id), "-vf", `${KE_RGB("bt601")},${KE_VIDEO}`, "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-g", String(fps / 2), `renders/seragam/${x.id}.mp4`]);
    log(`warna disamakan: ${beda.map((x) => x.id).join(", ")}`);
  }
  fs.writeFileSync("renders/daftar.txt", adegan.map((x) => `file '${fs.existsSync(`renders/seragam/${x.id}.mp4`) ? `seragam/${x.id}.mp4` : `../${klip(x.id)}`}'`).join("\n"));
  jalan("menggabung klip", "ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "renders/daftar.txt", "-c", "copy", "assets/video/gambar.mp4"]);
  log("memotret caption dan label");
  log(`${await potret(h, Array.from({ length: Math.round(durasi * fps) }, (_, i) => i / fps))} gambar caption selesai, menempelkan ke video`);
  await b.close();
  const meta = JSON.parse(fs.readFileSync("project.json", "utf8")), V = path.join(AKAR, "explore/video");
  fs.mkdirSync(V, { recursive: true });
  const versi = Math.max(meta.versi || 0, ...fs.readdirSync(V).map((x) => +(x.match(new RegExp(`^${id}-v(\\d+)-`))?.[1] ?? 0))) + 1;
  const hasil = `explore/video/${id}-v${versi}-1080p${fps}.mp4`;
  jalan("menempel caption", "ffmpeg", ["-v", "error", "-n", "-i", "assets/video/gambar.mp4", "-framerate", String(fps), "-i", "renders/label/%05d.png", "-i", "assets/suara.wav", "-filter_complex",
    `[0:v]tpad=stop_mode=clone:stop_duration=1,fps=${fps},${KE_RGB(serempak ? "bt601" : "bt709")}[v];[1:v]format=gbrap[l];[v][l]overlay=format=gbrp,${KE_VIDEO}[o]`,
    "-map", "[o]", "-map", "2:a", "-t", String(durasi), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", String(fps), "-af", `aresample=192000,volume=${keras}dB,alimiter=limit=0.82:attack=3:release=80:level=disabled:latency=1,aresample=48000`, "-c:a", "aac", "-aac_tns", "0", "-b:a", "320k", "-movflags", "+faststart", path.join(AKAR, hasil)]);
  fs.writeFileSync("project.json", JSON.stringify({ ...meta, versi, render: hasil }, null, 2) + "\n");
  jalan("memperbarui daftar proyek", process.execPath, [path.join(AKAR, "kit/studio.mjs"), "status", id, "review"], { cwd: AKAR });
  for (const d of ["renders/label", "renders/seragam"]) fs.rmSync(d, { recursive: true, force: true });
  const info = jalan("memeriksa hasil", "ffprobe", ["-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames,color_space:format=duration,size", "-of", "csv=p=0", path.join(AKAR, hasil)]).replace(/\s+/g, " | ");
  log(`SELESAI ${hasil} | ${info} | ${ukur(p, path.join(AKAR, hasil))}`);
  // Video ini langsung menjadi bahan belajar agen berikutnya. Kalau bagian ini gagal, videonya tetap jadi.
  try { const { pelajari } = await import("../pelajari.mjs"); await pelajari([id], { log }); } catch (e) { log(`bahan belajar belum dibuat (${e.message}). Ulangi: node kit/studio.mjs pelajari ${id}`); }
  console.log("Berikutnya: PROTOKOL-SETUP-1.md langkah 13 (periksa MP4-nya), lalu bagian 9 (wariskan ke video berikutnya).");
}

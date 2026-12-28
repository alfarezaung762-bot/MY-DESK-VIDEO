// Membuat gambar perbandingan Opsi B (Blender 3D + grafik angka/HUD 2D tajam di atasnya)
// dari explore/foto/habiskan-23t-uji-01-ruang-uang.png -> explore/foto/habiskan-23t-uji-02-opsiB-overlay.png
import { createRequire } from "node:module";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const P = path.dirname(fileURLToPath(import.meta.url));
const PROJ = path.resolve(P, "..");
const ROOT = path.resolve(PROJ, "../../..");
const srcPng = path.join(ROOT, "explore/foto/habiskan-23t-uji-01-ruang-uang.png");
const outPng = path.join(ROOT, "explore/foto/habiskan-23t-uji-02-opsiB-overlay.png");

const imgB64 = fs.readFileSync(srcPng).toString("base64");
const fredokaB64 = fs.readFileSync(path.join(PROJ, "assets/fonts/fredoka.woff2")).toString("base64");
const nunitoB64 = fs.readFileSync(path.join(PROJ, "assets/fonts/nunito.woff2")).toString("base64");

const html = `<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8" />
<style>
  @font-face { font-family: "Fredoka"; src: url("data:font/woff2;base64,${fredokaB64}") format("woff2"); font-weight: 400 700; }
  @font-face { font-family: "Nunito"; src: url("data:font/woff2;base64,${nunitoB64}") format("woff2"); font-weight: 400 900; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { width: 720px; height: 1280px; overflow: hidden; position: relative; font-family: "Fredoka", sans-serif; background: #000; }
  .bg { position: absolute; inset: 0; width: 720px; height: 1280px; object-fit: cover; }

  /* Kartu saldo tetap di pojok atas (gaya Opsi B: angka 2D tajam + progress bar 30 hari) */
  .saldo-wrap {
    position: absolute; top: 54px; left: 32px; right: 32px;
    display: flex; justify-content: space-between; align-items: flex-start; gap: 12px;
  }
  .saldo-card {
    background: rgba(15, 23, 38, 0.86);
    border: 2.5px solid rgba(255, 210, 63, 0.88);
    border-radius: 18px;
    padding: 12px 18px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.45);
    backdrop-filter: blur(8px);
  }
  .saldo-label {
    font-family: "Nunito", sans-serif; font-weight: 800; font-size: 13px;
    letter-spacing: 1.4px; color: #FFD23F; text-transform: uppercase;
  }
  .saldo-angka {
    font-weight: 700; font-size: 31px; color: #FFFFFF; line-height: 1.1; margin-top: 2px;
    font-variant-numeric: tabular-nums;
  }
  .bar-track {
    width: 100%; height: 8px; border-radius: 99px; background: rgba(255,255,255,0.18);
    margin-top: 8px; overflow: hidden;
  }
  .bar-fill { width: 100%; height: 100%; background: linear-gradient(90deg, #FFD23F, #FF6B5A); }

  .hari-pill {
    background: #E03C31; color: #FFF; border-radius: 16px; padding: 10px 16px;
    border: 2.5px solid #FFF; box-shadow: 0 8px 22px rgba(0,0,0,0.42);
    text-align: center; transform: rotate(2.5deg);
  }
  .hari-pill small { display: block; font-family: "Nunito", sans-serif; font-size: 11px; font-weight: 900; letter-spacing: 1px; opacity: 0.9; }
  .hari-pill b { font-size: 26px; line-height: 1.05; }

  /* Label miring khas resep-kualitas — diletakkan rapi di atas papan Rp23 T */
  .callout {
    position: absolute; top: 156px; right: 32px;
    background: #FFD23F; color: #161B26;
    font-weight: 700; font-size: 20px; padding: 8px 16px;
    border-radius: 13px; border: 3px solid #161B26;
    box-shadow: 0 7px 0 rgba(22,27,38,0.85);
    transform: rotate(-2.5deg);
  }

  /* Kartu mini infografis transaksi — diletakkan di atas papan kiri agar Rp23 T tetap utuh! */
  .mini-chart {
    position: absolute; top: 156px; left: 32px;
    background: rgba(15, 23, 38, 0.84);
    border: 2px solid rgba(255,255,255,0.32);
    border-radius: 14px; padding: 8px 14px; width: 320px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.38);
    display: flex; gap: 14px; align-items: center;
  }
  .mini-item { display: flex; flex-direction: column; }
  .mini-item small { font-family: "Nunito", sans-serif; font-size: 10px; font-weight: 800; color: #9FD0FF; letter-spacing: 0.5px; text-transform: uppercase; }
  .mini-item b { font-family: "Fredoka", sans-serif; font-size: 16px; color: #FFD23F; }

  /* Tag opsi untuk perbandingan */
  .badge-opsi {
    position: absolute; bottom: 42px; left: 50%; transform: translateX(-50%);
    background: rgba(255,255,255,0.92); color: #151C28;
    font-family: "Nunito", sans-serif; font-weight: 900; font-size: 15px;
    padding: 6px 16px; border-radius: 99px; letter-spacing: 0.6px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.35);
  }

  /* Caption Fredoka 58 px (y 905–1030, sesuai resep-kualitas) */
  .caption {
    position: absolute; left: 28px; right: 28px; top: 945px;
    text-align: center;
    font-family: "Fredoka", sans-serif; font-weight: 700; font-size: 56px; line-height: 1.06;
    color: #FFFFFF;
    -webkit-text-stroke: 8px #141923;
    paint-order: stroke fill;
    text-shadow: 0 6px 18px rgba(0,0,0,0.55);
  }
  .caption .hl { color: #FFD23F; }
</style>
</head>
<body>
  <img class="bg" src="data:image/png;base64,${imgB64}" />

  <div class="saldo-wrap">
    <div class="saldo-card">
      <div class="saldo-label">Saldo tersisa</div>
      <div class="saldo-angka">Rp23.000.000.000.000</div>
      <div class="bar-track"><div class="bar-fill"></div></div>
    </div>
    <div class="hari-pill">
      <small>BATAS</small>
      <b>30 HARI</b>
    </div>
  </div>

  <div class="callout">DILARANG MENABUNG!</div>

  <div class="mini-chart">
    <div class="mini-item"><small>H1 Bakso</small><b>-5,8 T</b></div>
    <div class="mini-item"><small>M2 PLTS</small><b>-6,66 T</b></div>
    <div class="mini-item"><small>M3 Stadion+</small><b>-8,49 T</b></div>
  </div>

  <div class="caption">uang senilai <span class="hl">23 triliun</span></div>
  <div class="badge-opsi">OPSI B · BLENDER 3D + GRAFIS ANGKA 2D TAJAM</div>
</body>
</html>`;

const butuh = createRequire(path.join(ROOT, "runtimes/hyperframes/package.json"));
const puppeteer = await import(pathToFileURL(butuh.resolve("puppeteer-core")).href);
const akar = path.join(os.homedir(), ".cache/hyperframes/chrome");
const exe = fs.readdirSync(akar, { recursive: true }).find((f) => f.endsWith("chrome-headless-shell.exe"));
const browser = await (puppeteer.default ?? puppeteer).launch({
  executablePath: path.join(akar, exe),
  headless: "shell",
  args: ["--allow-file-access-from-files", "--hide-scrollbars"],
});
const page = await browser.newPage();
await page.setViewport({ width: 720, height: 1280, deviceScaleFactor: 1.5 });
await page.setContent(html, { waitUntil: "load" });
await page.evaluate(async () => {
  await Promise.all([
    document.fonts.load('700 56px "Fredoka"', "Aa23"),
    document.fonts.load('800 16px "Nunito"', "Aa"),
  ]);
});
await page.screenshot({ path: outPng, type: "png" });
await browser.close();
console.log("OK OPSI B ->", outPng);

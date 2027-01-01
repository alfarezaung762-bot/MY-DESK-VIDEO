// Gerbang label: semua label dipotret di atas klip jadi, dicek terhadap letak wajah, lalu harus dilihat sebelum video dirakit.
//   node rakit.mjs label                      memotret label yang belum dilihat -> renders/label-uji/lembar-*.jpg
//   node rakit.mjs dilihat "<yang terlihat>"  mencatat bahwa lembarnya sudah dilihat
// Label yang digeser, diganti waktunya, atau klipnya dirender ulang harus dilihat lagi. Yang tidak berubah tidak diulang.
// Letak wajah datang dari gerbang setiap frame (renders/periksa/<adegan>/wajah.json).
import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { KE_RGB, adeganDi, chrome, geser, halaman, klip, matriks } from "./alat.mjs";

const D = "renders/label-uji", BATAS = 0.06; // label boleh menyentuh paling banyak 6% kotak wajah
const baca = (f, kalau) => { try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return kalau; } };
const detik = (t) => t.toFixed(2).replace(".", ",");

const selama = (p, l) => p.adegan.filter((x) => x.mulai < l.z && x.mulai + x.frame / p.fps > l.a); // adegan yang tampil selama label ada

/** Semua label beserta kotaknya (0-1 dari layar) dan sidik isinya. */
export async function bacaLabel(p, h) {
  const daftar = await h.evaluate(() => {
    const tl = window.__timelines.main;
    return window.Setup1.label.map(({ e, a, z, kls }) => {
      tl.seek((a + z) / 2, false);
      const r = e.getBoundingClientRect();
      return { teks: e.textContent.trim(), html: e.innerHTML, a, z, kls, kotak: [r.left / 720, r.top / 1280, r.right / 720, r.bottom / 1280].map((x) => +x.toFixed(4)) };
    });
  });
  for (const l of daftar) {
    const isi = selama(p, l).map((x) => (fs.existsSync(klip(x.id)) ? fs.statSync(klip(x.id)).size : 0));
    l.sidik = createHash("sha256").update(JSON.stringify([l.html, l.a, l.z, l.kls, l.kotak, isi])).digest("hex").slice(0, 12);
    l.tutup = tertutup(p, l);
  }
  return daftar;
}

/** Wajah yang paling tertutup selama label tampil, atau null. */
function tertutup(p, l) {
  if (/\bboleh\b/.test(l.kls)) return null; // ditulis di gaya label kalau memang sengaja
  let paling = null;
  for (const a of selama(p, l)) {
    const w = baca(`renders/periksa/${a.id}/wajah.json`, { tokoh: {} });
    for (const [tokoh, q] of Object.entries(w.tokoh)) for (const [f, x0, y0, x1, y1] of q) {
      const t = a.mulai + f / w.fps;
      if (t < l.a || t > l.z) continue;
      const luas = Math.max(0, Math.min(x1, l.kotak[2]) - Math.max(x0, l.kotak[0])) * Math.max(0, Math.min(y1, l.kotak[3]) - Math.max(y0, l.kotak[1]));
      const bagian = luas / ((x1 - x0) * (y1 - y0));
      if (bagian > BATAS && bagian > (paling?.bagian ?? 0)) paling = { tokoh, bagian, detik: +t.toFixed(2), wajah: [x0, y0, x1, y1] };
    }
  }
  return paling;
}

/** Saat yang dipotret: awal, tengah, akhir, sesudah tiap potongan kamera, dan saat paling menutupi wajah. */
function saat(p, l) {
  const t = l.z - l.a > 1.6 ? [l.a + 0.35, (l.a + l.z) / 2, l.z - 0.2] : [(l.a + l.z) / 2];
  for (const a of selama(p, l)) for (const q of [0, ...(baca(`renders/periksa/${a.id}/wajah.json`, {}).potong ?? [])]) if (a.mulai + q > l.a + 0.3 && a.mulai + q < l.z - 0.3) t.push(a.mulai + q + 0.05);
  if (l.tutup) t.push(Math.max(l.tutup.detik, Math.min(l.a + 0.35, (l.a + l.z) / 2))); // sesudah labelnya selesai membesar
  return [...new Set(t.map((x) => +x.toFixed(2)))].sort((x, y) => x - y);
}

/** Apa yang masih kurang sebelum video boleh dirakit. */
export function kurangLabel(daftar) {
  const v = baca(`${D}/dilihat.json`, {});
  return daftar.flatMap((l) => (l.tutup ? [`"${l.teks}" (${detik(l.a)}-${detik(l.z)}) menutupi ${Math.round(l.tutup.bagian * 100)}% wajah ${l.tutup.tokoh} di detik ${detik(l.tutup.detik)}`] : v[l.sidik] ? [] : [`"${l.teks}" (${detik(l.a)}-${detik(l.z)}) belum dilihat`]));
}

const ffmpeg = (a) => new Promise((ok, tidak) => { let g = ""; const r = spawn("ffmpeg", ["-v", "error", "-y", ...a]); r.stderr.on("data", (d) => (g += d)); r.on("close", (k) => (k ? tidak(new Error(g.slice(-400))) : ok())); });

/** Potret label yang belum dilihat. Kembalikan jumlahnya; 0 berarti boleh langsung dirakit. */
export async function potretLabel(p, { semua = false } = {}) {
  const { b, h } = await halaman(p), daftar = await bacaLabel(p, h), v = baca(`${D}/dilihat.json`, {});
  const perlu = daftar.filter((l) => semua || l.tutup || !v[l.sidik]);
  if (!perlu.length) { await b.close(); return 0; }
  fs.rmSync(`${D}/foto`, { recursive: true, force: true });
  for (const f of fs.existsSync(D) ? fs.readdirSync(D).filter((x) => x.startsWith("lembar-")) : []) fs.rmSync(path.join(D, f));
  fs.mkdirSync(`${D}/foto`, { recursive: true });
  const foto = perlu.flatMap((l) => saat(p, l).map((t) => ({ l, t }))), m = new Map();
  for (const [i, f] of foto.entries()) { f.nama = String(i + 1).padStart(3, "0"); await geser(h, f.t); await h.screenshot({ path: `${D}/foto/${f.nama}.png`, type: "png", omitBackground: true }); }
  await b.close();
  const antre = [...foto];
  await Promise.all(Array.from({ length: 4 }, async () => {
    for (let f; (f = antre.shift()); ) {
      const a = adeganDi(p, f.t), k = klip(a.id);
      if (!fs.existsSync(k)) continue;
      if (!m.has(a.id)) m.set(a.id, matriks(k));
      await ffmpeg(["-ss", a.di.toFixed(3), "-i", k, "-frames:v", "1", "-vf", `${KE_RGB(m.get(a.id))},scale=540:-2,format=rgb24`, "-q:v", "3", `${D}/foto/${f.nama}.jpg`]);
    }
  }));
  // Lembar 6 x 3 dengan teks dan detiknya, dan kotak merah di wajah yang tertutup.
  const { b: c, h: l } = await chrome(1860, 400, 1);
  for (let i = 0, n = 1; i < foto.length; i += 18, n++) {
    const isi = foto.slice(i, i + 18).map(({ l: q, t, nama }) => {
      const w = q.tutup && Math.abs(q.tutup.detik - t) < 0.4 ? q.tutup.wajah : null;
      return `<div class="k${q.tutup ? " salah" : ""}"><div class="g"><img src="foto/${nama}.jpg"><img src="foto/${nama}.png">${w ? `<i style="left:${w[0] * 100}%;top:${w[1] * 100}%;width:${(w[2] - w[0]) * 100}%;height:${(w[3] - w[1]) * 100}%"></i>` : ""}</div><p>${q.tutup ? "MENUTUPI WAJAH: " : ""}${q.html} <b>${detik(t)}</b></p></div>`;
    }).join("");
    fs.writeFileSync(`${D}/lembar.html`, `<meta charset="utf-8"><style>body{margin:0;padding:6px;background:#fff;font:600 17px Segoe UI,sans-serif;display:grid;grid-template-columns:repeat(6,300px);gap:10px 8px}.g{position:relative;width:300px;height:533px;background:#888}.g img{position:absolute;inset:0;width:100%;height:100%}.g i{position:absolute;border:3px solid red}p{margin:3px 0;max-height:44px;overflow:hidden}.salah p{color:#c00}b{color:#06c}</style>${isi}`);
    await l.goto(pathToFileURL(path.resolve(`${D}/lembar.html`)).href, { waitUntil: "load" });
    await l.screenshot({ path: `${D}/lembar-${n}.jpg`, type: "jpeg", quality: 85, fullPage: true });
    console.log(`  lihat gambar: ${path.join(p.dir, D, `lembar-${n}.jpg`)}`);
  }
  await c.close();
  fs.rmSync(`${D}/lembar.html`, { force: true });
  fs.writeFileSync(`${D}/laporan.json`, JSON.stringify(perlu.map(({ sidik, teks, a, z, tutup }) => ({ sidik, teks, a, z, tutup })), null, 1));
  const salah = perlu.filter((q) => q.tutup), buta = p.adegan.filter((a) => !fs.existsSync(`renders/periksa/${a.id}/wajah.json`)).map((a) => a.id);
  p.log(`${perlu.length} label dipotret (${foto.length} gambar), ${salah.length} menutupi wajah`);
  for (const q of salah) console.log(`  MENUTUPI WAJAH  "${q.teks}" ${detik(q.a)}-${detik(q.z)}: ${Math.round(q.tutup.bagian * 100)}% wajah ${q.tutup.tokoh} di detik ${detik(q.tutup.detik)}. Geser top atau waktunya di app.js.`);
  if (buta.length) console.log(`  Letak wajah belum tercatat di: ${buta.join(", ")}. Label di adegan itu harus dicek dengan mata.`);
  console.log(salah.length ? "Betulkan app.js, lalu: node rakit.mjs label" : 'Lihat semua lembarnya, lalu:\n  node rakit.mjs dilihat "<label mana di mana, apa yang ada di belakangnya>"\n  node rakit.mjs');
  return perlu.length;
}

/** Catat bahwa lembar terakhir sudah dilihat. */
export function catatDilihat(p, catatan) {
  const l = baca(`${D}/laporan.json`, null);
  if (!l) p.gagal("belum ada lembar label. Jalankan: node rakit.mjs label");
  const salah = l.filter((x) => x.tutup);
  if (salah.length) p.gagal(`label masih menutupi wajah: ${salah.map((x) => x.teks).join(", ")}`);
  if (catatan.trim().length < 60) p.gagal("tulis yang benar-benar terlihat di lembarnya: label mana di mana, dan apa yang ada di belakangnya (paling sedikit 60 huruf)");
  const v = baca(`${D}/dilihat.json`, {});
  for (const x of l) v[x.sidik] = catatan.trim();
  fs.writeFileSync(`${D}/dilihat.json`, JSON.stringify(v, null, 1));
  p.log(`${l.length} label tercatat sudah dilihat`);
}

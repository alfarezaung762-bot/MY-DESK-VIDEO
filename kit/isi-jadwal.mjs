// Menulis bagian <video> dan <audio> di index.html proyek dari dua tabel. Dipakai lewat buat-index.mjs di tiap proyek.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const LAMA = { tap: 0.14, pop: 0.2, whoosh: 0.45, lock: 0.28, unlock: 0.42, success: 0.7, alarm: 1.35, klakson: 0.34 };
const n2 = (x) => x.toFixed(2);

/**
 * KLIP  = [[id, berkas, mulai, lama, mulai dari detik ke- di berkasnya, kecepatan], ...]
 * BUNYI = [[jenis, detik, volume], ...]; yang bertumpuk pindah ke jalur berikutnya.
 */
export function isiJadwal(url, { KLIP, BUNYI }) {
  const file = path.join(path.dirname(fileURLToPath(url)), "index.html");
  const video = KLIP.map(([id, f, a, d, m, v]) => `      <video id="${id}" src="assets/video/${f}.mp4" muted playsinline data-track-index="2" data-start="${n2(a)}" data-duration="${n2(d)}"${m ? ` data-media-start="${n2(m)}"` : ""}${v ? ` data-playback-rate="${v}"` : ""}></video>`);
  const jalur = [];
  const audio = BUNYI.map(([k, t, v], i) => {
    const d = LAMA[k];
    let j = jalur.findIndex((akhir) => akhir <= t);
    if (j < 0) j = jalur.push(0) - 1;
    jalur[j] = t + d + 0.01;
    return `    <audio id="s-${String(i + 1).padStart(2, "0")}-${k}" src="assets/sfx/${k}.wav" data-track-index="${5 + j}" data-start="${n2(t)}" data-duration="${n2(d)}" data-volume="${n2(v)}"></audio>`;
  });
  let html = fs.readFileSync(file, "utf8").replaceAll("\r\n", "\n");
  for (const [nama, baris] of [["klip", video], ["bunyi", audio]]) {
    const [a, b] = [`<!-- ${nama} -->`, `<!-- /${nama} -->`];
    const i = html.indexOf(a), j = html.indexOf(b);
    if (i < 0 || j < i) throw new Error("Penanda tidak ada: " + nama);
    html = html.slice(0, i + a.length) + "\n" + baris.join("\n") + "\n" + html.slice(html.lastIndexOf("\n", j) + 1);
  }
  fs.writeFileSync(file, html);
  console.log(`${KLIP.length} klip, ${BUNYI.length} bunyi, ${jalur.length} jalur`);
}

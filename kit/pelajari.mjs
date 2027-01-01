// Menjadikan sebuah video jadi sebagai bahan belajar agen berikutnya: node kit/studio.mjs pelajari <id ...|semua>
// Hasilnya di .agents/skills/buat-video/belajar/: satu halaman dan gambar tiap video, daftar semua video, dan adegan.json untuk `pustaka.mjs mirip`.
// Semuanya dibaca dari yang sudah ada (jadwal, kata, kode, docstring, data.json), jadi aman diulang kapan saja. rakit.mjs menjalankannya sendiri.
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { KE_RGB, chrome, matriks } from "./setup1/alat.mjs";
import { ADEGAN, AKAR, SKILL, pindai } from "./pustaka.mjs";

const B = path.join(SKILL, "belajar"), K = path.join(AKAR, "projects/konten");
const baca = (f, kalau = null) => { try { return JSON.parse(fs.readFileSync(f, "utf8")); } catch { return kalau; } };
const koma = (x, n = 1) => String(+(+x).toFixed(n)).replace(".", ","), rapi = (s) => String(s).replace(/\|/g, "/").replace(/\s+/g, " ").trim();
const daftar = (L, kalau) => (L?.length ? L.map((x) => `- ${rapi(x)}`).join("\n") : `- ${kalau}`);
const ffmpeg = (a) => new Promise((ok, tidak) => { let g = ""; const r = spawn("ffmpeg", ["-v", "error", "-y", ...a]); r.stderr.on("data", (d) => (g += d)); r.on("close", (k) => (k ? tidak(new Error(g.slice(-300))) : ok())); });
const STATUS = { draf: "masih dikerjakan", review: "menunggu penilaian pemilik", selesai: "disetujui pemilik", rilis: "sudah tayang", arsip: "arsip" };
const CAHAYA = /\b(siang|pagi|malam|studio|cahaya_hutan|cahaya_senja|cahaya_malam|dalam_rumah|langit_foto|pasang_cahaya_natural)\(|suasana\(\s*["']([^"']+)/g;
const BIASA = new Set("semua batas muat kotak bola tabung bahan bahan_nyala kosong tali halus campur_titik lampu matahari langit rupa kedip berjalan atur syuting cek hero orang warga jalan rumahku siapkan jalankan mulai kembar tulisan taut campur dari_bm atur_alfa atur_tali tampilkan lihat Kamera Rakit V T R hx e a st pita wkt bising".split(" "));

/** Folder naskah-final milik proyek: dari brief.json, atau dari namanya. */
function folderNaskah(id) {
  const b = baca(path.join(K, id, "brief.json"), {}), N = path.join(AKAR, "naskah-final"), d = fs.readdirSync(N);
  const dari = b.naskah && !/ISI-FOLDERNYA/.test(b.naskah) ? path.basename(path.dirname(b.naskah)) : null;
  return [dari, d.find((x) => x.replace(/^\d+-/, "") === id), d.find((x) => x.replace(/^\d+-/, "").startsWith(id))].find((x) => x && fs.existsSync(path.join(N, x))) ?? null;
}

/** Semua yang diketahui tentang satu video. */
function kumpulkan(id, P) {
  const d = path.join(K, id), J = baca(path.join(d, "jadwal.json")), meta = baca(path.join(d, "project.json"), {});
  if (!J?.adegan?.length) throw new Error(`${id}: jadwal.json belum berisi adegan`);
  const KATA = JSON.parse(fs.readFileSync(path.join(d, "kata.js"), "utf8").match(/\[[\s\S]*\]/)[0]), folder = folderNaskah(id), data = folder ? baca(path.join(AKAR, "naskah-final", folder, "data.json"), {}) : {};
  // Proyek lama menulis adegannya di adegan.py tanpa T0/T1, jadi dicari langsung di berkasnya.
  const KET = baca(path.join(AKAR, "kit/pustaka-keterangan.json"), {}), py = fs.readdirSync(path.join(d, "blender")).filter((f) => f.endsWith(".py")).map((f) => [f, fs.readFileSync(path.join(d, "blender", f), "utf8").split(/\r?\n/)]);
  const cariLama = (n) => { for (const [f, L] of py) { const i = L.findIndex((x) => new RegExp(`^def (adegan_)?${n}\\(`).test(x)); if (i >= 0) { let j = i + 1; while (j < L.length && !/^\S/.test(L[j])) j++; return { berkas: `projects/konten/${id}/blender/${f}`, baris: i + 1, ket: L[i + 1]?.match(/"""(.*?)(?:"""|$)/)?.[1]?.trim() ?? "", isi: () => L.slice(i, j).join("\n") }; } } return null; };
  const milik = P.temuan.filter((x) => x.proyek === id), fungsi = new Map(milik.filter((x) => x.jenis !== "adegan").map((x) => [x.nama, x])), kit = new Set([...P.unik.values()].filter((x) => x.berkas.startsWith("kit/blender/")).map((x) => x.nama));
  const papan = new Map((fs.existsSync(path.join(d, "papan-cerita.md")) ? fs.readFileSync(path.join(d, "papan-cerita.md"), "utf8") : "").split(/\r?\n/).filter((x) => /^\|/.test(x)).map((x) => x.split("|").slice(1, -1).map((y) => y.trim())).map((x) => [x[0].replace(/`/g, ""), x]));
  let t = 0;
  const adegan = J.adegan.map((a) => {
    const mulai = t, selesai = (t += a.frame / J.fps), f = milik.find((x) => x.jenis === "adegan" && x.nama === a.id) ?? milik.find((x) => x.nama === a.id) ?? milik.find((x) => x.nama === `adegan_${a.id}`) ?? cariLama(a.id);
    const kalimat = KATA.filter((k) => (k.a + k.z) / 2 >= mulai && (k.a + k.z) / 2 < selesai).map((k) => k.k).join(" ");
    let isi = f?.isi() ?? "";
    for (const [n] of isi.matchAll(/\b[A-Za-z_]\w*(?=\()/g)) if (fungsi.has(n) && n !== a.id) isi += "\n" + fungsi.get(n).isi(); // satu lapis: fungsi pembantu di proyek itu sendiri
    const cahaya = [...new Set([...isi.matchAll(CAHAYA)].map((m) => m[2] ?? m[1]))], pakai = [...new Set([...isi.matchAll(/\b([A-Za-z_]\w*)\(/g)].map((m) => m[1]))].filter((n) => kit.has(n) && !BIASA.has(n) && !cahaya.includes(n));
    return { id: a.id, mulai, selesai, kalimat, isi: f?.ket || KET[`${id}/${a.id}`] || papan.get(a.id)?.[4] || "", cahaya, pakai, berkas: f?.berkas ?? `projects/konten/${id}/blender/`, baris: f?.baris ?? 1 };
  });
  return { id, d, fps: J.fps, durasi: t, adegan, meta, data, folder, milik, gaya: baca(path.join(d, "brief.json"), {}).gaya ?? (py.some(([, L]) => L.some((x) => /^from (pemeran|busana|tokoh_bulat|baju) import/.test(x))) ? "3D Real Setup 1" : "-") };
}

/** Lembar gambar: 12 adegan per lembar, tiga saat tiap adegan, dan satu strip pembuka 0-6 detik. */
async function gambar(v) {
  const jadi = v.meta.render && fs.existsSync(path.join(AKAR, v.meta.render)) ? path.join(AKAR, v.meta.render) : null, S = path.join(AKAR, "explore/cache/belajar", v.id);
  for (const f of fs.readdirSync(B).filter((x) => x.startsWith(`${v.id}-`) && /-(pembuka|\d+)\.jpg$/.test(x))) fs.rmSync(path.join(B, f));
  fs.rmSync(S, { recursive: true, force: true });
  fs.mkdirSync(S, { recursive: true });
  const sumber = (t) => { if (jadi) return [jadi, t]; const a = v.adegan.find((x) => t < x.selesai) ?? v.adegan.at(-1), k = path.join(v.d, "assets/video", `${a.id}.mp4`); return fs.existsSync(k) ? [k, t - a.mulai] : null; };
  const M = new Map(), antre = [];
  v.adegan.forEach((a, i) => [0.15, 0.5, 0.85].forEach((u, j) => antre.push([`${i}-${j}`, a.mulai + (a.selesai - a.mulai) * u])));
  for (let i = 0; i < 12; i++) antre.push([`p-${i}`, Math.min(0.05 + i * 0.53, v.durasi - 0.1)]);
  const ada = new Set();
  await Promise.all(Array.from({ length: 4 }, async () => {
    for (let q; (q = antre.shift()); ) {
      const s = sumber(q[1]);
      if (!s) continue;
      if (!M.has(s[0])) M.set(s[0], matriks(s[0]));
      await ffmpeg(["-ss", s[1].toFixed(3), "-i", s[0], "-frames:v", "1", "-vf", `${KE_RGB(M.get(s[0]))},scale=300:-2,format=rgb24`, "-q:v", "3", path.join(S, `${q[0]}.jpg`)]).then(() => ada.add(q[0]), () => {});
    }
  }));
  if (!ada.size) return { lembar: [], pembuka: null };
  const { b, h } = await chrome(1640, 300, 1), lembar = [], aman = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const potret = async (nama, lebar, isi) => {
    fs.writeFileSync(path.join(S, "lembar.html"), `<meta charset="utf-8"><style>body{margin:0;padding:6px;background:#fff;color:#111;font:13px/1.25 Segoe UI,sans-serif;width:${lebar}px;display:flex;flex-wrap:wrap;gap:8px}.k{width:400px}.k div{display:flex;gap:2px;height:235px;background:#ddd}.k img{width:132px;height:235px;object-fit:cover}.k p{margin:3px 0 0;height:50px;overflow:hidden}b{color:#06c}.p{width:196px}.p img{width:196px;height:348px;object-fit:cover;background:#ddd}.p p{margin:0}</style>${isi}`);
    await h.goto(pathToFileURL(path.join(S, "lembar.html")).href, { waitUntil: "load" });
    await h.screenshot({ path: path.join(B, nama), type: "jpeg", quality: 70, fullPage: true });
  };
  await h.setViewport({ width: 1240, height: 300, deviceScaleFactor: 1 });
  await potret(`${v.id}-pembuka.jpg`, 1226, Array.from({ length: 12 }, (_, i) => `<div class="p"><img src="p-${i}.jpg"><p><b>${koma(0.05 + i * 0.53, 1)} dtk</b></p></div>`).join(""));
  await h.setViewport({ width: 1640, height: 300, deviceScaleFactor: 1 });
  for (let i = 0; i < v.adegan.length; i += 12) {
    const nama = `${v.id}-${i / 12 + 1}.jpg`;
    await potret(nama, 1628, v.adegan.slice(i, i + 12).map((a, j) => `<div class="k"><div>${[0, 1, 2].map((q) => `<img src="${i + j}-${q}.jpg">`).join("")}</div><p><b>${i + j + 1}. ${a.id}</b> ${koma(a.mulai)}–${koma(a.selesai)} dtk. ${aman(a.kalimat.slice(0, 150))}</p></div>`).join(""));
    lembar.push(nama);
  }
  await b.close();
  fs.rmSync(S, { recursive: true, force: true });
  return { lembar, pembuka: `${v.id}-pembuka.jpg` };
}

/** Irama diukur dari video jadinya. Hasilnya disimpan supaya tidak dihitung ulang kalau videonya sama. */
function irama(v) {
  const f = v.meta.render && path.join(AKAR, v.meta.render);
  if (!f || !fs.existsSync(f)) return null;
  const t = spawnSync(process.execPath, [path.join(AKAR, "scripts/cek-tontonan.mjs"), f], { encoding: "utf8" }).stdout ?? "", q = (r) => t.match(r)?.[1]?.trim();
  if (!/potongan gambar/.test(t)) return null;
  return { potongan: +q(/potongan gambar\s*: (\d+)/), rata: +q(/rata-rata tiap ([\d.]+)/), awal: q(/potongan di 5 detik pertama\s*: (.*)/), lama: q(/lebih dari 6 dtk tanpa potongan\s*: (.*)/), diam: q(/nyaris diam[^:]*: (.*)/) };
}

function halaman(v, g, r) {
  const o = v.data.otomatis ?? {}, tautKode = (a) => `[${path.basename(a.berkas)}:${a.baris}](../../../../${a.berkas})`, h = v.data.hasil ?? {};
  const tayang = Object.entries({ "tayangan 24 jam": h.tayangan24Jam, "tayangan 7 hari": h.tayangan7Hari, "persen menonton": h.persenMenonton, "rata-rata detik ditonton": h.rataDetikDitonton, "detik banyak pergi": h.detikBanyakPergi }).filter((x) => x[1] != null).map(([k, x]) => `${k} ${x}`).join(", ");
  return `# ${v.data.judul ?? v.meta.judul ?? v.id}

Dibuat otomatis oleh \`node kit/studio.mjs pelajari ${v.id}\`. **Jangan diedit tangan:** pelajaran ditulis di ${v.folder ? `[data.json](../../../../naskah-final/${v.folder}/data.json)` : "data.json naskahnya"}, keterangan adegan di docstring kodenya.

\`${v.id}\` · ${rapi(v.gaya)} · ${koma(v.durasi, 0)} detik${o.jumlahKata ? ` · ${o.jumlahKata} kata (${koma(o.kataPerDetik, 2)} per detik)` : ""} · ${v.adegan.length} adegan · versi ${v.meta.versi ?? 0} · ${STATUS[v.meta.status] ?? v.meta.status ?? "-"}

## Naskahnya

**Pembuka:** ${rapi(o.pembuka ?? v.adegan[0].kalimat)}

**Penutup:** ${rapi(o.penutup ?? v.adegan.at(-1).kalimat)}

**Pola yang dipakai:**

${daftar(v.data.pola, "belum diisi di data.json")}

**Koreksi pemilik, jangan diulangi:**

${daftar(v.data.koreksiPemilik, "belum ada yang dicatat di data.json")}

**Hasil tayang:** ${tayang || "belum ada"}

## Iramanya

${r ? `${r.potongan} potongan kamera, rata-rata tiap ${koma(r.rata)} detik. Di 5 detik pertama: ${r.awal}. Lebih dari 6 detik tanpa potongan: ${r.lama}. Nyaris diam: ${r.diam}.` : "Belum diukur, karena video jadinya tidak ada di komputer ini."}

${g.pembuka ? `## Pembuka 0–6 detik\n\n![Pembuka ${v.id}](${g.pembuka})\n\n` : ""}## Adegannya

${g.lembar.map((x, i) => `![Adegan ${i * 12 + 1}–${Math.min(v.adegan.length, i * 12 + 12)}](${x})`).join("\n\n")}

| # | Adegan | Detik | Kalimat | Yang terlihat | Cahaya | Alat kit yang khas | Kode |
|---|---|---|---|---|---|---|---|
${v.adegan.map((a, i) => `| ${i + 1} | \`${a.id}\` | ${koma(a.mulai)}–${koma(a.selesai)} | ${rapi(a.kalimat) || "–"} | ${rapi(a.isi) || "–"} | ${a.cahaya.join(", ") || "–"} | ${a.khas.map((x) => `\`${x}\``).join(", ") || "–"} | ${tautKode(a)} |`).join("\n")}
`;
}

/** Daftar semua video, dari halaman yang sudah ada. */
function tulisDaftar(V) {
  const baris = V.map((v) => `| ${v.gambar ? `<img src="${v.gambar}" width="150">` : ""} | [${rapi(v.judul)}](${v.id}.md) | ${rapi(v.gaya)} | ${koma(v.durasi, 0)} dtk | ${v.tempo ? koma(v.tempo, 2) : "–"} | ${v.irama ? `${v.irama.potongan}, tiap ${koma(v.irama.rata)} dtk` : "–"} | ${rapi(v.pola ?? "–")} | ${v.status} |`);
  fs.writeFileSync(path.join(B, "README.md"), `# Belajar dari video yang sudah jadi

Dibuat otomatis oleh \`node kit/studio.mjs pelajari\`, dan bertambah sendiri setiap kali sebuah video selesai dirakit. **Jangan diedit tangan.**

## Cara memakainya, 5 menit sebelum mulai

1. **Cari video yang paling mirip** di tabel bawah, lalu buka halamannya. Baca "Koreksi pemilik" lebih dulu: itu kesalahan yang tidak boleh terulang.
2. **Lihat strip pembukanya.** Enam detik pertama menentukan videonya ditonton atau tidak.
3. **Untuk tiap kalimat naskahmu**, cari adegan yang pesannya mirip. Hasilnya menunjuk gambar, kalimat, dan kodenya:

   \`\`\`powershell
   node kit/pustaka.mjs mirip "kamu terpeleset di jalan yang licin"
   \`\`\`

4. **Tiru cara menggambarkannya, bukan adegannya.** Ceritanya, susunan gambarnya, dan leluconnya harus baru.

## Semua video

| Gambar | Video | Gaya | Panjang | Kata per detik | Potongan kamera | Pola pembukanya | Status |
|---|---|---|---|---|---|---|---|
${baris.join("\n")}
`);
}

export async function pelajari(ids, { log = console.log } = {}) {
  fs.mkdirSync(B, { recursive: true });
  const P = pindai(), semua = fs.readdirSync(K).filter((x) => fs.existsSync(path.join(K, x, "jadwal.json")) && fs.existsSync(path.join(K, x, "kata.js")));
  const pilih = ids[0] === "semua" ? semua : ids, simpan = path.join(B, "video.json"), V = new Map(baca(simpan, []).map((x) => [x.id, x]));
  let S = baca(ADEGAN, []);
  for (const id of pilih) {
    const v = kumpulkan(id, P), g = await gambar(v), r = irama(v);
    // Alat yang khas = yang jarang dipakai adegan lain.
    const pakai = P.adegan.map((x) => x.isi()), langka = (n) => pakai.filter((x) => x.includes(`${n}(`)).length;
    for (const a of v.adegan) a.khas = a.pakai.map((n) => [n, langka(n)]).sort((x, y) => x[1] - y[1]).slice(0, 6).map((x) => x[0]);
    fs.writeFileSync(path.join(B, `${id}.md`), halaman(v, g, r));
    S = S.filter((x) => x.proyek !== id).concat(v.adegan.map((a, i) => ({ proyek: id, id: a.id, mulai: +a.mulai.toFixed(2), selesai: +a.selesai.toFixed(2), kalimat: a.kalimat, isi: a.isi, berkas: a.berkas, baris: a.baris, lembar: g.lembar[Math.floor(i / 12)] ?? `${id}.md`, kotak: (i % 12) + 1 })));
    V.set(id, { id, judul: v.data.judul ?? v.meta.judul ?? id, gaya: v.gaya, durasi: v.durasi, tempo: v.data.otomatis?.kataPerDetik ?? null, irama: r, pola: v.data.pola?.[0] ?? null, status: STATUS[v.meta.status] ?? v.meta.status ?? "-", versi: v.meta.versi ?? 0, gambar: g.pembuka });
    log(`bahan belajar: .agents/skills/buat-video/belajar/${id}.md (${v.adegan.length} adegan, ${g.lembar.length} lembar)`);
    // Yang masih harus dikerjakan agen, supaya video ini benar-benar menambah kemampuan repo.
    const kurang = [], kitNama = new Set([...P.unik.values()].filter((x) => x.proyek === "kit").map((x) => x.nama)), baru = v.milik.filter((x) => x.jenis !== "adegan" && !kitNama.has(x.nama) && !fs.existsSync(path.join(AKAR, "kit/blender", path.basename(x.berkas))) && path.basename(x.berkas) !== "pembuka.py").map((x) => x.nama), polos = v.adegan.filter((a) => !a.isi).map((a) => a.id);
    if (!v.folder) kurang.push("brief.json belum menunjuk folder naskah-final");
    if (!v.data.pola?.length) kurang.push("isi `pola` di data.json: kenapa naskahnya menarik");
    if (!v.data.koreksiPemilik?.length) kurang.push("isi `koreksiPemilik` di data.json kalau pemilik pernah mengoreksi");
    if (polos.length) kurang.push(`adegan tanpa docstring: ${polos.join(", ")}`);
    if (baru.length) kurang.push(`angkat ke kit kalau bisa dipakai lagi: ${baru.slice(0, 14).join(", ")}${baru.length > 14 ? ` (+${baru.length - 14})` : ""}`);
    if (kurang.length) log(`  yang masih bisa ditambahkan dari ${id}:\n${kurang.map((x) => `    - ${x}`).join("\n")}`);
  }
  const urut = [...V.values()].filter((x) => semua.includes(x.id)).sort((a, b) => a.id.localeCompare(b.id));
  fs.writeFileSync(simpan, JSON.stringify(urut, null, 1) + "\n");
  fs.writeFileSync(ADEGAN, `[\n${S.filter((x) => semua.includes(x.proyek)).sort((a, b) => a.proyek.localeCompare(b.proyek) || a.mulai - b.mulai).map((x) => JSON.stringify(x)).join(",\n")}\n]\n`);
  tulisDaftar(urut);
}

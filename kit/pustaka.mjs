// Daftar semua tokoh, tempat, benda, efek, bunyi, adegan, dan aset unduhan yang ada di repo, dibaca langsung dari kodenya.
//   node kit/pustaka.mjs                       tulis ulang .agents/skills/buat-video/pustaka/indeks-otomatis.md
//   node kit/pustaka.mjs cari salju            cari satu kata: alat, bunyi, adegan, dan kalimat naskahnya
//   node kit/pustaka.mjs mirip "<kalimat>"     adegan jadi yang pesannya paling mirip dengan kalimat itu, beserta gambarnya
// Jalankan setiap kali sebuah video selesai. Isinya jangan diedit tangan.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const AKAR = path.resolve(path.dirname(fileURLToPath(import.meta.url)), ".."), SKILL = path.join(AKAR, ".agents/skills/buat-video");
export const INDEKS = path.join(SKILL, "pustaka/indeks-otomatis.md"), ADEGAN = path.join(SKILL, "belajar/adegan.json");
const LEWATI = new Set(["periksa_frame.py", "cek_cacat.py", "lihat_aset.py", "lihat_pustaka.py", "adegan.py"]);

/** Membaca semua fungsi, kelas, adegan, dan aset. */
export function pindai() {
  const folder = [["kit", "kit/blender"], ["kit", "kit/audio"]], KET = JSON.parse(fs.readFileSync(path.join(AKAR, "kit/pustaka-keterangan.json"), "utf8")); // keterangan untuk fungsi yang belum punya docstring
  for (const kat of fs.readdirSync(path.join(AKAR, "projects"), { withFileTypes: true })) if (kat.isDirectory()) for (const id of fs.readdirSync(path.join(AKAR, "projects", kat.name))) { const d = `projects/${kat.name}/${id}/blender`; if (fs.existsSync(path.join(AKAR, d))) folder.push([id, d]); }
  const temuan = [], aset = new Map();
  for (const [proyek, d] of folder) for (const f of fs.readdirSync(path.join(AKAR, d)).filter((x) => x.endsWith(".py")).sort()) {
    const teks = fs.readFileSync(path.join(AKAR, d, f), "utf8"), baris = teks.split(/\r?\n/);
    for (const m of teks.matchAll(/["'](grab3d|polyhaven):([\w-]+)["']/g)) { const k = `${m[1]}:${m[2]}`; if (!aset.has(k)) aset.set(k, new Set()); aset.get(k).add(proyek); }
    if (LEWATI.has(f) || f.startsWith("lihat_")) continue;
    baris.forEach((b, i) => {
      const m = b.match(/^(class|def) ([A-Za-z]\w*)(?:\((.*?)\))?\s*(?:->.*?)?:(.*)$/);
      if (!m) return;
      let ket = "", awal = m[3] ?? "", j = i + 1;
      for (let k = i; k < Math.min(i + 4, baris.length); k++) { const q = (k === i ? m[4] : baris[k]).match(/"""(.*?)(?:"""|$)/); if (q) { ket = q[1].trim(); break; } if (k > i && baris[k].trim() && !baris[k].trim().startsWith("#")) break; }
      if (!ket) { const q = b.match(/#\s*(.+)$/); if (q) ket = q[1]; }
      if (m[1] === "class") { const k = baris.slice(i + 1, i + 14).find((x) => /def __init__\(/.test(x)); awal = k ? k.match(/__init__\((.*?)\)\s*:/)?.[1].replace(/^(self|s|o),?\s*/, "") ?? "" : ""; }
      ket ||= KET[`${proyek}/${m[2]}`] ?? ""; // kunci: proyek/nama
      while (j < baris.length && !/^\S/.test(baris[j])) j++;
      const t = awal.match(/^T0=([\d.]+), T1=([\d.]+)$/);
      temuan.push({ jenis: t ? "adegan" : m[1], nama: m[2], par: awal, ket, proyek, berkas: `${d}/${f}`, baris: i + 1, t, isi: () => baris.slice(i, j).join("\n") });
    });
  }
  // Fungsi yang disalin antar proyek cukup disebut sekali: utamakan kit, lalu proyek yang paling banyak isinya.
  const banyak = (p) => (p === "kit" ? 1e9 : temuan.filter((x) => x.proyek === p).length), unik = new Map();
  for (const x of [...temuan].sort((a, b) => banyak(b.proyek) - banyak(a.proyek))) { if (x.jenis === "adegan") continue; const k = x.nama; if (!unik.has(k)) unik.set(k, { ...x, juga: [] }); else if (unik.get(k).proyek !== x.proyek && !unik.get(k).juga.includes(x.proyek)) unik.get(k).juga.push(x.proyek); if (!unik.get(k).ket && x.ket) unik.get(k).ket = x.ket; }
  const adegan = temuan.filter((x) => x.jenis === "adegan");
  return { temuan, unik, aset, adegan, banyak, kosong: [...unik.values(), ...adegan].filter((x) => !x.ket) };
}

/** Isi indeks-otomatis.md. */
export function indeks({ unik, aset, adegan, banyak }) {
  const rapi = (s) => s.replace(/\|/g, "\\|").replace(/\s+/g, " ").trim(), potong = (s, n) => (s.length > n ? s.slice(0, n - 1) + "…" : s), tautan = (x) => `[${path.basename(x.berkas)}:${x.baris}](../../../../${x.berkas})`;
  const kelompok = new Map(), urut = (k) => (k === "kit" ? 2e9 : k === "bunyi" ? 1.5e9 : banyak(k)), JUDUL = { kit: "Kit: dipakai semua proyek", bunyi: "Bunyi: kit/audio" };
  for (const x of unik.values()) { const k = x.berkas.startsWith("kit/audio/") ? "bunyi" : x.proyek; if (!kelompok.has(k)) kelompok.set(k, []); kelompok.get(k).push(x); }
  let o = `# Indeks otomatis\n\nDibuat oleh \`node kit/pustaka.mjs\`. **Jangan diedit tangan.** Mencari satu hal: \`node kit/pustaka.mjs cari kucing\`. Mencari adegan untuk sebuah kalimat: \`node kit/pustaka.mjs mirip "kamu terpeleset di jalan"\`.\nYang sudah ada gambarnya dijelaskan di [README.md](README.md). Nama yang disalin ke beberapa proyek ditulis sekali saja.\n\n`;
  o += `Isi: ${unik.size} alat, benda, dan bunyi, ${adegan.length} adegan, ${aset.size} aset unduhan.\n`;
  for (const [k, L] of [...kelompok].sort((a, b) => urut(b[0]) - urut(a[0]))) {
    o += `\n## ${JUDUL[k] ?? `Proyek ${k}`}\n\n| Panggilan | Untuk apa | Letak |\n|---|---|---|\n`;
    for (const x of L.sort((a, b) => a.berkas.localeCompare(b.berkas) || a.baris - b.baris)) o += `| \`${rapi(`${x.nama}(${potong(x.par, 90)})`)}\` | ${rapi(potong(x.ket || "-", 220))}${x.juga.length ? ` (juga di ${x.juga.join(", ")})` : ""} | ${tautan(x)} |\n`;
  }
  o += `\n## Semua adegan\n\nGambar dan kalimat tiap adegan ada di [belajar/](../belajar/README.md).\n\n| Adegan | Proyek | Detik | Isinya | Letak |\n|---|---|---|---|---|\n`;
  for (const x of [...adegan].sort((a, b) => a.proyek.localeCompare(b.proyek) || a.t[1] - b.t[1])) o += `| \`${x.nama}\` | ${x.proyek} | ${x.t[1]}–${x.t[2]} | ${rapi(potong(x.ket || "-", 200))} | ${tautan(x)} |\n`;
  o += `\n## Aset unduhan CC0 yang sudah pernah dipakai\n\nMuat dengan \`muat("sumber:nama", tinggi=meter)\`. Diunduh sendiri saat pertama dipakai.\n\n| Aset | Dipakai di |\n|---|---|\n`;
  for (const [k, v] of [...aset].sort()) o += `| \`${k}\` | ${[...v].join(", ")} |\n`;
  return o;
}

// ------------------------------------------------------------ mencari adegan yang pesannya mirip
const BUANG = new Set("yang di ke dari dan atau ini itu kamu aku dia kita mereka untuk pada dengan dalam adalah akan sudah bisa tidak bukan tapi karena jadi juga lagi saja aja pun sih kok loh nah ya kan satu sebuah para ada lebih sangat paling sampai saat waktu kalau jika sambil lalu kemudian seperti masih hanya cuma malah mau harus agar supaya begitu apa siapa mana kapan bagaimana kenapa tiba tetap semua setiap tiap antara oleh sebagai secara menjadi".split(" "));
/** Akar kata kasar: cukup supaya "menggigil", "gigil", dan "menggigilnya" bertemu. */
function akar(w) {
  w = w.replace(/(nya|mu|ku|lah|kah|pun)$/, "");
  const r = w.replace(/^(meng|peng|mem|pem|men|pen|ber|per|ter|me|pe|di|ke|se)(?=\w{4})/, "").replace(/(kan|an|i)$/, (x) => (w.length - x.length > 4 ? "" : x));
  return r.length >= 3 ? r : w;
}
/** "mancing", "memancing", dan "pancing" dianggap sama: cukup ujungnya yang cocok. */
const sama = (a, b) => a === b || (Math.min(a.length, b.length) >= 5 && (a.includes(b.slice(1)) || b.includes(a.slice(1))));
const kata = (s) => [...new Set((s.toLowerCase().match(/[a-zà-ÿ]{3,}/g) ?? []).filter((w) => !BUANG.has(w)).map(akar))];

/** Adegan dari semua video, diurutkan dari yang paling mirip. */
export function mirip(kalimat, n = 6) {
  const A = JSON.parse(fs.readFileSync(ADEGAN, "utf8")).map((x) => ({ ...x, k: kata(x.kalimat), i: kata(x.isi) })), q = kata(kalimat), ada = (L, w) => L.some((x) => sama(x, w));
  const idf = (w) => Math.log(1 + A.length / (1 + A.filter((x) => ada(x.k, w) || ada(x.i, w)).length));
  return A.map((x) => ({ ...x, nilai: q.reduce((s, w) => s + idf(w) * ((ada(x.i, w) ? 1.4 : 0) + (ada(x.k, w) ? 1 : 0)), 0) / Math.sqrt(8 + x.k.length) })).filter((x) => x.nilai > 0).sort((a, b) => b.nilai - a.nilai).slice(0, n);
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [cara, ...sisa] = process.argv.slice(2), q = sisa.join(" ").toLowerCase();
  const tulis = (x) => console.log(`${x.proyek}/${x.id}  detik ${x.mulai}-${x.selesai}  ${x.berkas}:${x.baris}\n    kalimat : ${x.kalimat.slice(0, 170)}\n    gambar  : ${x.isi.slice(0, 170)}\n    lihat   : .agents/skills/buat-video/belajar/${x.lembar} (kotak ${x.kotak})`);
  if (cara === "mirip") {
    const L = mirip(q);
    if (L.length) L.forEach(tulis); else console.log("Belum ada yang mirip. Ini kesempatan membuat adegan baru.");
  } else if (cara === "cari") {
    const P = pindai(), cocok = (x) => `${x.nama} ${x.ket} ${x.berkas}`.toLowerCase().includes(q);
    for (const x of [...P.unik.values()].filter(cocok)) console.log(`${x.nama}(${x.par.slice(0, 70)})  ${x.berkas}:${x.baris}  ${x.ket}`);
    for (const [k, v] of P.aset) if (k.includes(q)) console.log(`muat("${k}")  dipakai di ${[...v].join(", ")}`);
    const S = fs.existsSync(ADEGAN) ? JSON.parse(fs.readFileSync(ADEGAN, "utf8")) : [];
    S.filter((x) => `${x.id} ${x.isi} ${x.kalimat}`.toLowerCase().includes(q)).forEach(tulis);
  } else {
    const P = pindai();
    fs.writeFileSync(INDEKS, indeks(P));
    if (P.kosong.length) console.log(`Belum ada keterangannya (tulis docstring, atau isi kit/pustaka-keterangan.json): ${P.kosong.map((x) => `${x.proyek}/${x.nama}`).join(", ")}`);
    console.log(`${path.relative(AKAR, INDEKS)}: ${P.unik.size} alat, ${P.adegan.length} adegan, ${P.aset.size} aset`);
  }
}

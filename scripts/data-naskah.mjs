// Menghitung pola satu naskah final: node scripts/data-naskah.mjs naskah-final/001-mancing-tiga-tempat
// Bagian "otomatis" selalu dihitung ulang. Isian lain (judul, pola, hasil) tidak disentuh.
import fs from "node:fs";
import path from "node:path";

const d = process.argv[2];
if (!d) { console.error("Pakai: node scripts/data-naskah.mjs naskah-final/<nomor>-<id>"); process.exit(1); }
const naskah = fs.readFileSync(path.join(d, "naskah.md"), "utf8").match(/```text\r?\n([\s\S]*?)\r?\n```/)[1].trim();
const { durasi, kata } = JSON.parse(fs.readFileSync(path.join(d, "waktu-kata.json"), "utf8"));
const kalimat = naskah.replace(/\s+/g, " ").split(/(?<=[.?!])\s+/);
const bagian = [];
for (const k of kata) {
  const b = (bagian[k.paragraf] ??= { mulai: k.mulai, selesai: 0, kata: 0, teks: "" });
  b.selesai = k.selesai;
  b.kata++;
  b.teks += (b.teks ? " " : "") + k.kata;
}
const f = path.join(d, "data.json");
const kosong = {
  judul: null, tanggal: null, suara: null, video: null, pola: [], koreksiPemilik: [],
  hasil: { tautan: null, tanggalTayang: null, tayangan24Jam: null, tayangan7Hari: null, persenMenonton: null, rataDetikDitonton: null, detikBanyakPergi: null },
};
const data = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : kosong;
data.otomatis = {
  durasiDetik: durasi, jumlahKata: kata.length, kataPerDetik: +(kata.length / durasi).toFixed(2),
  jumlahKalimat: kalimat.length, kataPerKalimat: +(kata.length / kalimat.length).toFixed(1),
  pembuka: kalimat.slice(0, 2).join(" "), penutup: kalimat.at(-1), bagian: bagian.filter(Boolean),
};
fs.writeFileSync(f, JSON.stringify(data, null, 2) + "\n");
const { bagian: b, ...ringkas } = data.otomatis;
console.log(JSON.stringify(ringkas), `${b.length} bagian`);

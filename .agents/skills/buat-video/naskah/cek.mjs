#!/usr/bin/env node
// Pemeriksa naskah: jumlah kata, perkiraan durasi, dan hal yang sering membuat naskah lemah.
// Pakai: node .agents/skills/buat-video/naskah/cek.mjs <berkas.md> [--detik 60] [--maks 120] [--tempo 2.1]
// Yang diperiksa: blok ```text pertama di berkas itu.
import fs from "node:fs";

const args = process.argv.slice(2);
const angka = (nama, bawaan) => (args.includes(nama) ? Number(args[args.indexOf(nama) + 1]) : bawaan);
const berkas = args.find((a) => a.endsWith(".md"));
if (!berkas || !fs.existsSync(berkas)) {
  console.error("Pakai: node cek.mjs <berkas.md> [--detik 60] [--maks 120] [--tempo 2.1]");
  process.exit(1);
}
const target = angka("--detik", 60);
const maks = angka("--maks", target * 1.05); // batas atas dari pemilik; bawaan: target + 5%
const tempo = angka("--tempo", 2.1); // kata per detik suara Veda Sky, sudah termasuk jeda

const blok = /```text\r?\n([\s\S]*?)```/.exec(fs.readFileSync(berkas, "utf8"));
if (!blok) {
  console.error("Tidak ada blok ```text berisi naskah.");
  process.exit(1);
}
const naskah = blok[1].replace(/\[[^\]]*\]/g, " ").replace(/\s+/g, " ").trim(); // buang tag suara
const kata = naskah.split(" ").filter((k) => /[\p{L}\d]/u.test(k));
const kalimat = naskah.split(/(?<=[.!?…])\s+/).filter((k) => /\p{L}/u.test(k));
const hitung = (pola) => (naskah.match(pola) || []).length;
const jumlahKata = (k) => k.split(" ").filter((x) => /[\p{L}\d]/u.test(x)).length;
const durasi = kata.length / tempo;

const masalah = [];
const catatan = [];
if (durasi > maks) masalah.push(`kepanjangan: kurangi sekitar ${Math.ceil(kata.length - maks * tempo)} kata`);
if (durasi < target * 0.88) masalah.push(`kependekan: tambah sekitar ${Math.ceil(target * tempo - kata.length)} kata`);
for (const k of kalimat) if (jumlahKata(k) > 22) masalah.push(`kalimat ${jumlahKata(k)} kata, pecah: "${k.slice(0, 60)}..."`);
if (/\d/.test(naskah)) masalah.push("ada angka; tulis dengan huruf supaya suara tidak salah baca");
const basi = ["kita bongkar apa", "udah bikin", "jangan lupa like", "halo guys", "di video kali ini", "tahukah kamu", "tanpa basa-basi"];
for (const b of basi) if (naskah.toLowerCase().includes(b)) masalah.push(`frasa pasaran: "${b}"`);
if (jumlahKata(kalimat[0]) > 14) catatan.push(`kalimat pembuka ${jumlahKata(kalimat[0])} kata; usahakan kejutan muncul sebelum detik ke-5`);
if (hitung(/\b(tapi|masalahnya|sayangnya|eh)\b/gi) < Math.round(target / 30)) catatan.push("rintangan terlalu sedikit; cerita bisa terasa datar");
if (!kalimat.slice(-2).some((k) => k.endsWith("?"))) catatan.push("tidak ada pertanyaan di penutup");
if (durasi > 60) catatan.push("lebih dari 60 detik: jangan memakai musik berhak cipta, Shorts bisa diblokir");

console.log(`${kata.length} kata, ${kalimat.length} kalimat`);
console.log(`Perkiraan ${durasi.toFixed(0)} detik pada ${tempo} kata/detik (target ${target}, batas ${Math.round(maks)})`);
console.log(`kamu/-mu: ${hitung(/\bkamu\b|\p{L}{3,}mu\b/giu)} | rintangan: ${hitung(/\b(tapi|masalahnya|sayangnya|eh)\b/gi)} | jalan keluar: ${hitung(/\b(jadi|makanya|supaya|biar|untungnya)\b/gi)}`);
for (const c of catatan) console.log("catatan : " + c);
for (const m of masalah) console.log("MASALAH : " + m);
console.log(masalah.length ? `${masalah.length} masalah.` : "Lolos.");
process.exit(masalah.length ? 1 : 0);

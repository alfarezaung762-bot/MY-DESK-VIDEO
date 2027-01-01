// Caption per kata (kata.js dari waktu-kata.json) dan label penjelas. Waktu mengikuti suara Orus.
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s), AKHIR = 152.6;
const KUNING = /^(misi|kembang|api|megah|jagung|kawat|cesss|sepeda|sandal|jepit|cahaya|kucing|pita|merah|satu|dua|tiga|boom|telat|balkon|hijau|sama|persis|suara|seketika|detik|kilometer|petunjuk|jembatan|pasar|alun-alun|bakso|sebelas|lima|puluh|sembilan|berdebar|biru|emas|bintang|bersamaan|drone|ribu|tujuh|merinding|selesai|jagungku|ibu|gosong|hitam|menertawakanmu|tahun|baru|komentar)$/;
// Caption yang digeser sekian px (positif = naik): 3,34 dan 4,44 menghindari angka 2027 di dada, 71,04 menghindari tulisan RUMAHMU di peta.
const NAIK = { 3.34: -92, 4.44: -92, 71.04: 135 };
const baris = [];
let b = [];
for (const [i, k] of window.KATA.entries()) {
  b.push(k);
  const l = b.map((x) => x.k).join(" ").length, n = window.KATA[i + 1];
  if (!n || /[.,?!]"?$/.test(k.k) || b.length >= 3 || l + n.k.length > 17) { baris.push(b); b = []; }
}
baris.forEach((w, i) => {
  const e = document.createElement("div");
  e.className = "kata";
  e.innerHTML = w.map((x) => { const p = x.k.replace(/["]/g, "").replace(/[.,]$/, ""); return KUNING.test(p.toLowerCase().replace(/[?!]/g, "")) ? `<b>${p}</b>` : p; }).join(" ");
  $("#kata").appendChild(e);
  if (NAIK[w[0].a]) e.style.top = `${905 - NAIK[w[0].a]}px`;
  const a = Math.max(0, w[0].a - 0.04), z = Math.min(baris[i + 1] ? baris[i + 1][0].a - 0.04 : AKHIR, w[w.length - 1].z + 0.45);
  tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.84 }, { autoAlpha: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }, a);
  if (z < AKHIR) tl.set(e, { autoAlpha: 0 }, z);
});
function lbl(teks, a, z, top, kls = "", x = 0, putar = -2) {
  const e = document.createElement("div");
  e.className = "lbl " + kls;
  e.innerHTML = teks;
  e.style.top = (top < 400 ? top + 66 : top) + "px"; // label atas dimulai di bawah watermark @ztxalfa (146-164 px)
  $("#label").appendChild(e);
  tl.set(e, { xPercent: -50, x, autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.3, rotation: putar * 3 }, { autoAlpha: 1, scale: 1, rotation: putar, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }, a);
  if (z < AKHIR) tl.to(e, { autoAlpha: 0, scale: 0.85, duration: 0.12 }, z - 0.12);
  return e;
}
// Tanggalnya sudah berupa angka raksasa di langit (pembuka.py), jadi label pertama langsung misinya.
lbl("1 MISI!", 4.02, 4.92, 124, "merah besar", 0, -4); lbl("CARI YANG PALING MEGAH!", 5.5, 6.68, 124, "kuning kecil-judul");
lbl("JANGAN DITINGGAL!", 12.35, 13.75, 150, "merah");
lbl("TINGKAT 1: KAWAT", 15.95, 17.95, 140, "biru"); lbl("TINGKAT 2: AIR MANCUR", 29.25, 31.6, 140, "biru");
[["1", 45.16, 45.78], ["2", 45.82, 46.68], ["3", 46.72, 47.6], ["1", 55.5, 56.34], ["2", 56.4, 57.38], ["3", 57.44, 58.14]].forEach(([n, a, z]) => lbl(n, a, z, 120, "angka", 0, 0));
lbl("BOOM!", 48.5, 49.3, 160, "boom", 0, -5); lbl("BOOM!", 58.18, 59.0, 150, "boom", 0, 4);
lbl("CAHAYA", 60.7, 62.05, 470, "kuning", -190, -3); lbl("SUARA", 60.95, 62.05, 470, "biru", 95, 3);
lbl("CAHAYA: HAMPIR SEKETIKA", 64.1, 65.95, 120, "kuning kecil-judul"); lbl("3 DETIK<br>= 1 KM", 67.0, 69.75, 600, "biru", -220, -3);
lbl("3 DETIK = SEKITAR 1 KM", 73.1, 74.65, 120, "kuning");
lbl("TELAT 2 DETIK", 78.95, 80.4, 130, "biru"); lbl("TELAT 1 DETIK", 81.0, 82.1, 130, "kuning"); lbl("MAKIN DEKAT!", 83.0, 85.0, 120, "merah");
lbl("CAHAYA + SUARA BARENGAN", 109.1, 111.1, 120, "kuning kecil-judul");
lbl("RATUSAN DRONE", 113.4, 115.8, 130, "biru");
lbl("MISI SELESAI!", 125.7, 126.55, 150, "hijau"); lbl("JAGUNGKU!!!", 129.05, 130.3, 130, "boom sedang", 0, -4);
lbl("GOSONG TOTAL", 137.3, 138.85, 140, "gelap");
lbl("SELAMAT TAHUN BARU", 143.0, 145.2, 130, "kuning"); lbl("2027", 143.5, 145.2, 224, "merah besar", 0, 2);
lbl("NONTON DI MANA? SAMA SIAPA?", 148.3, AKHIR, 130, "kuning kecil-judul"); lbl("Tulis di komentar", 151.0, AKHIR, 216, "merah", 0, 2);
tl.set({}, {}, AKHIR);
window.__timelines = { main: tl };

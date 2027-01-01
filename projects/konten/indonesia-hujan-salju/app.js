// Caption per kata (kata.js dari waktu-kata.json) dan label penjelas. Waktu mengikuti suara Puck.
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s), AKHIR = 135;
const KUNING = /^(menggigil|berasap|berembun|melongo|mangga|putih|dingin|salju|bekasi|khatulistiwa|puncak|jaya|papua|habis|panas|mendadak|nol|derajat|heboh|jaket|sandal|jepit|boneka|foto-foto|antre|panjang|bakso|liburan|gratis|sebentar|kekacauan|licin|kaca|ban|tergelincir|macet|kabel|es|padam|berderit|kaget|banget|basah|berat|padat|atap|hujan|menumpuk|ambruk|padi|dua|puluh|tiga|lima|beku|kristal|merusak|sel|gagal|panen|ventilasi|pemanas|jangan|arang|beracunnya|berbahaya|matahari|mencair|lumpur|becek|baju|satu|mendung|jemuran|sudahlah|enak|indonesia|pertama|komentar)$/;
// Caption yang digeser sekian px (positif = naik), kunci = detik kata pertamanya.
const NAIK = {};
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
// Pengait: tempat dan suhunya langsung terbaca, jadi penonton bertanya-tanya sejak detik pertama.
lbl("BEKASI PAGI INI: \u22123\u00B0C", 0, 2.55, 112, "kecil-judul", 0, 0);
lbl("Cerita andai-andai, sainsnya nyata", 6.75, 9.6, 112, "kecil", 0, 0);
lbl("SATU BEKASI PUTIH!", 10.46, 12.2, 112, "biru"); lbl("INI SALJU?!", 15.62, 16.9, 112, "es"); lbl("DI BEKASI?!", 17.86, 18.5, 112, "merah");
lbl("GARIS KHATULISTIWA", 20.55, 21.6, 112, "merah", 0, 0); lbl("PUNCAK JAYA, PAPUA", 23.42, 24.84, 112, "es"); lbl("HAMPIR HABIS!", 25.3, 26.4, 112, "merah"); lbl("BUMI MAKIN PANAS", 26.62, 27.38, 112, "kuning");
lbl("30\u00B0C", 28.0, 29.9, 112, "kuning", 120, 3); lbl("\u22123\u00B0C", 31.28, 32.0, 112, "dingin", 60, -4);
lbl("JAKET TIPIS", 34.1, 34.8, 112, "kuning"); lbl("SANDAL JEPIT", 34.9, 35.6, 112, "biru", 0, 2);
lbl("CEKREK!", 37.4, 37.9, 112, "kuning", 0, -4); tl.fromTo("#kilat", { opacity: 0.85 }, { opacity: 0, duration: 0.28, ease: "power2.out", immediateRender: false }, 37.42);
lbl("ANTRE PANJANG BANGET", 39.95, 41.0, 112, "merah kecil-judul"); lbl("KUAH BAKSO PANAS", 41.8, 42.92, 112, "kuning");
lbl("LUAR NEGERI... GRATIS!", 44.7, 46.08, 112, "es kecil-judul");
lbl("TAPI...", 46.38, 47.68, 112, "merah besar", 0, -3);
lbl("LICIN SEPERTI KACA", 53.35, 54.38, 112, "es"); lbl("\u2717 BAN BIASA", 54.6, 57.28, 270, "merah kecil-judul", -170, -3); lbl("\u2713 BAN SALJU", 56.5, 57.28, 270, "hijau kecil-judul", 175, 3);
lbl("SREEET!", 58.22, 59.15, 112, "boom sedang", 0, -5); lbl("MACET TOTAL", 59.62, 60.28, 112, "merah");
lbl("KABEL MAKIN BERAT", 61.3, 62.9, 112, "es"); lbl("PADAM!", 65.1, 65.68, 300, "kuning", 0, 0);
lbl("KRIEEET...", 67.92, 69.5, 520, "gelap", 150, 5); lbl("BRUK!", 70.62, 71.08, 112, "boom", 0, -5);
lbl("SALJU KERING", 71.3, 75.08, 330, "es kecil-judul", -185, -3); lbl("SALJU BASAH", 71.95, 75.08, 330, "biru kecil-judul", 185, 3); lbl("LEBIH BERAT!", 73.3, 74.9, 112, "merah");
lbl("AIR HUJAN LANGSUNG TURUN", 77.5, 78.5, 112, "biru kecil-judul"); lbl("ES MALAH MENUMPUK", 79.15, 80.35, 112, "es kecil-judul"); lbl("BRUK!", 82.8, 83.58, 112, "boom", 0, 5);
lbl("PADI PALING COCOK<br>20\u201335\u00B0C", 87.76, 89.58, 112, "kuning"); lbl("0\u00B0C", 90.3, 90.98, 112, "dingin", 0, -4);
lbl("DI DALAM SEL TANAMAN", 91.05, 92.0, 112, "hijau kecil-judul"); lbl("KRISTAL ES MENUSUK!", 92.0, 93.18, 112, "es kecil-judul"); lbl("GAGAL PANEN", 95.66, 96.78, 112, "merah");
lbl("LUBANG ANGIN = DINGIN MASUK", 101.35, 102.34, 112, "biru kecil-judul"); lbl("PEMANAS? ADANYA CUMA INI", 102.5, 103.53, 112, "kuning kecil-judul");
lbl("JANGAN DITIRU!", 104.26, 105.7, 112, "merah"); lbl("GAS CO: TAK TERLIHAT, MEMATIKAN", 105.85, 107.18, 112, "gelap kecil-judul");
lbl("BEBERAPA HARI KEMUDIAN", 107.4, 109.2, 112, "gelap kecil-judul", 0, 0); lbl("BECEK DI MANA-MANA", 114.8, 116.45, 112, "kuning kecil-judul");
lbl("BARU SATU BAJU...", 120.9, 121.82, 112, "kuning kecil-judul"); lbl("MENDUNG LAGI?!", 123.2, 124.08, 112, "gelap"); lbl("SELAMATKAN JEMURAN!", 125.2, 127.05, 112, "merah kecil-judul");
lbl("PANAS TERIK LEBIH ENAK", 127.85, 128.98, 112, "kuning kecil-judul");
lbl("KALAU BESOK TURUN SALJU...", 130.0, 132.0, 112, "es kecil-judul"); lbl("KAMU BAKAL NGAPAIN?", 132.15, AKHIR, 112, "kuning kecil-judul"); lbl("Tulis di komentar", 134.05, AKHIR, 206, "merah", 0, 2);
tl.set({}, {}, AKHIR);
window.__timelines = { main: tl };

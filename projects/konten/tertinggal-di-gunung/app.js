// Caption per kata (kata.js dari waktu-kata.json) dan label penjelas. Waktu mengikuti suara Puck.
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s), AKHIR = 172.15;
const KUNING = /^(kabut|menghilang|lima|menit|sendirian|bercabang|kiri|habis|berteriak|angin|sungai|airnya|tahan|jurang|terjun|air|berhenti|duduk|napas|jangan|jauh|luas|disisir|penyelamat|jalur|ditemukan|satu|darurat|basarnas|sinyal|menghilang|baterai|sepuluh|persen|terhalang|pohon|dada|peluit|kecil|ada|tiga|kali|minta|tolong|gelap|berbahaya|harimau|penunggu|dingin|berlindung|tenda|jas|hujan|lebar|dua|tali|sepatumu|ikat|miring|tindih|batu|daun|kering|tebal|alas|panas|menggigil|hebat|ritsleting|hipotermia|tiba-tiba|bahaya|kacau|kedinginan|gerah|jaketnya|ngeri|baju|berlapis-lapis|sarung|leher|kepala|lutut|energi|pagi|terang|hilang|terbuka|garis|lokasi|mendengar|membalas|melongo|seratus|langkah|curam|tinggi|temanmu|meninggalkanmu|namanya|komentar)$/;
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
// Label: hanya kata yang memperjelas gambar. Semua mulai di bawah watermark @ztxalfa.
lbl("HILANG?!", 5.32, 6.16, 112, "boom sedang", 0, -4);
lbl("\u201CLIMA MENIT LAGI...\u201D", 8.62, 9.72, 112, "kuning", -40, -2); lbl("SENDIRIAN", 10.72, 11.66, 112, "gelap", 0, 0); lbl("KIRI ATAU KANAN?", 12.06, 13.26, 112, "kuning");
lbl("KIRI AJA!", 14.12, 14.6, 112, "biru", -60, -3); lbl("10 MENIT KEMUDIAN", 14.72, 15.84, 112, "gelap kecil-judul", 0, 0); lbl("BUNTU!", 16.24, 16.86, 112, "boom sedang", 0, 4);
lbl("WOOOI!", 17.2, 18.36, 112, "boom sedang", 0, -4); lbl("...", 18.74, 19.9, 112, "gelap", 0, 0); lbl("SUARA SUNGAI", 21.12, 21.76, 112, "biru", 60, 2);
lbl("IKUTI AIRNYA!", 23.74, 24.58, 720, "biru"); lbl("TAHAN!", 25.46, 26.1, 112, "boom", 0, -4); lbl("AIR TERJUN!", 28.56, 28.98, 112, "merah", 190, 2);
lbl("PALING EFEKTIF?", 30.36, 31.5, 112, "kuning"); lbl("BERHENTI", 33.1, 33.88, 112, "merah besar", 0, 0); lbl("TARIK NAPAS", 34.78, 35.56, 112, "hijau", 0, 0); lbl("JANGAN ASAL JALAN", 35.74, 36.86, 112, "merah kecil-judul");
lbl("MAKIN JAUH, MAKIN SUSAH DICARI", 38.92, 40.98, 112, "merah kecil-judul", 0, 0); lbl("TETAP DI JALUR", 42.24, 44.1, 1050, "hijau", 0, 0);
lbl("GAMPANG DITEMUKAN", 47.0, 48.1, 112, "hijau kecil-judul"); lbl("115 = BASARNAS", 51.0, 52.26, 112, "kuning"); lbl("SINYAL HILANG", 54.02, 54.82, 112, "merah"); lbl("HEMAT BATERAI", 57.9, 59.16, 112, "kuning"); lbl("TANPA TERHALANG POHON", 60.72, 61.76, 112, "hijau kecil-judul");
lbl("CEK TALI DADA TASMU", 64.28, 65.6, 112, "kuning kecil-judul"); lbl("ADA PELUITNYA!", 67.36, 67.98, 112, "hijau");
[["1", 68.5], ["2", 68.84], ["3", 69.18], ["1", 70.6], ["2", 70.94], ["3", 71.28]].forEach(([n, t], i) => lbl(n, t, i % 3 === 2 ? t + 0.42 : t + 0.33, 190, "angka", 0, i % 2 ? 4 : -4)); lbl("JEDA", 69.64, 70.24, 112, "gelap", 0, 0); lbl("3\u00D7 TIUP = MINTA TOLONG", 71.74, 72.86, 112, "merah kecil-judul", 0, 0);
lbl("BUKAN HARIMAU", 78.98, 79.66, 112, "kuning"); lbl("BUKAN PENUNGGU", 80.1, 81.06, 112, "kuning"); lbl("DINGIN!", 81.48, 82.56, 112, "dingin", 0, -3);
lbl("BUTUH TEMPAT BERLINDUNG", 83.66, 84.58, 112, "kuning kecil-judul"); lbl("TENDANYA DI MEREKA", 86.1, 87.48, 112, "merah kecil-judul"); lbl("SISA JAS HUJAN", 88.72, 89.86, 112, "kuning");
lbl("1. DUA POHON", 90.34, 91.72, 112, "kuning", 0, 0); lbl("2. LEPAS TALI SEPATU", 91.9, 93.24, 112, "merah kecil-judul", 0, 0); lbl("3. IKAT UJUNG ATAS", 93.56, 95.9, 112, "kuning kecil-judul", 0, 0); lbl("4. TARIK MIRING", 96.5, 97.96, 112, "biru", 0, 0); lbl("MENGHADANG ANGIN", 98.06, 98.98, 112, "es kecil-judul", 0, 0); lbl("5. TINDIH BATU", 99.18, 100.16, 112, "gelap", 0, 0);
lbl("6. ALAS DAUN KERING", 101.28, 103.2, 112, "kuning kecil-judul", 0, 0); lbl("TANAH MENYEDOT PANAS", 103.64, 105.2, 112, "biru kecil-judul", 0, 0); lbl("PAKAI ALAS", 105.44, 106.06, 112, "hijau", 0, 0);
lbl("TENGAH MALAM", 106.14, 107.3, 112, "gelap", 0, 0); lbl("TANDA AWAL HIPOTERMIA", 112.1, 113.9, 112, "merah kecil-judul", 0, 0); lbl("GETARNYA BERHENTI?", 115.06, 116.9, 112, "kuning kecil-judul", 0, 0); lbl("BAHAYA!", 117.5, 118.2, 112, "boom", 0, -4);
lbl("PIKIRAN KACAU", 118.9, 120.9, 112, "gelap", 0, 4); lbl("KOK GERAH?", 122.5, 123.5, 112, "kuning"); lbl("PADAHAL KEDINGINAN", 123.86, 124.84, 112, "merah kecil-judul");
lbl("BERLAPIS-LAPIS", 128.06, 129.06, 112, "hijau"); lbl("KEPALA DAN LEHER", 129.5, 131.3, 112, "kuning kecil-judul"); lbl("PELUK LUTUT", 131.94, 133.3, 112, "hijau"); lbl("HEMAT ENERGI", 134.76, 136.1, 112, "gelap", 0, 0);
lbl("KABUTNYA HILANG", 137.58, 139.1, 112, "es kecil-judul"); lbl("1 GARIS SINYAL!", 144.94, 145.96, 112, "hijau");
lbl("LOKASI TERKIRIM", 147.06, 148.0, 112, "hijau kecil-judul"); lbl("PRIIIT!", 148.72, 149.72, 112, "boom sedang", 0, -4); lbl("ADA YANG MEMBALAS!", 152.44, 153.34, 112, "biru kecil-judul"); 
lbl("JALURNYA SEDEKAT INI", 157.06, 159.98, 112, "kuning kecil-judul", 0, 0); lbl("UJUNG SUNGAINYA...", 161.0, 162.9, 112, "biru kecil-judul", 0, 0); lbl("AIR TERJUN!", 163.42, 165.9, 112, "merah besar", 0, -3);
lbl("SIAPA YANG BAKAL<br>NINGGALIN KAMU?", 168.44, 170.38, 112, "kuning kecil-judul", 0, 0); lbl("TULIS NAMANYA", 170.8, AKHIR, 112, "merah", 0, -2);
tl.set({}, {}, AKHIR);
window.__timelines = { main: tl };

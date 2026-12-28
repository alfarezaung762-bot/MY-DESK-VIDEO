// Caption per kata, label miring, dan HUD waktu untuk Terdampar 24 Jam di Hutan Amazon — Full (0 - 175.0 dtk).
const DURASI = 175.0;
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s);
const KUNING = /^(profesor|gila|mesin|waktu|kapsul|lima|menit|menghilang|penonton|terkejut|amazon|panik|merah|tunggu|dua|puluh|empat|jam|tertutup|takut|tahan|diam|aman|luas|tersesat|kehilangan|berburu|berminggu-minggu|makan|air|teduh|sungai|bakteri|parasit|daun|corong|hujan|ranting|semut|peluru|menyakitkan|tiga|sore|meredup|deras|api|unggun|atap|palem|pisang|becek|mitos|piranha|malam|nyamuk|belalainya|milimeter|menembus|selimut|lumpur|pagi|sepatumu|kocok|laba-laba|pengembara|brasil|kejang-kejang|merinding|hijau|terbuka|kapibara|santai|fyuh|lega|kembali|kotor|compang-camping|teleportasi|komentar)$/;

const kataBagian = window.KATA.filter((k) => k.a < DURASI - 0.05);
const baris = [];
let b = [];
for (const [i, k] of kataBagian.entries()) {
  b.push(k);
  const l = b.map((x) => x.k).join(" ").length, n = kataBagian[i + 1];
  if (!n || /[.,?!:]$/.test(k.k) || b.length >= 3 || l + n.k.length > 17) { baris.push(b); b = []; }
}
baris.forEach((w, i) => {
  const e = document.createElement("div");
  e.className = "kata";
  e.innerHTML = w.map((x) => {
    const p = x.k.replace(/[.,:]$/, "");
    const key = p.toLowerCase().replace(/[?!]/g, "");
    return KUNING.test(key) ? `<b>${p}</b>` : p;
  }).join(" ");
  $("#kata").appendChild(e);
  const a = Math.max(0, w[0].a - 0.04);
  const z = Math.min(baris[i + 1] ? baris[i + 1][0].a - 0.04 : DURASI - 0.08, w[w.length - 1].z + 0.35);
  tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.85 }, { autoAlpha: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }, a);
  tl.set(e, { autoAlpha: 0 }, z);
});

function lbl(teks, a, z, top, kls = "", x = 0, putar = -2) {
  const e = document.createElement("div");
  e.className = "lbl " + kls;
  e.innerHTML = teks;
  e.style.top = top + "px";
  $("#label").appendChild(e);
  tl.set(e, { xPercent: -50, x, autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.35, rotation: putar * 2.5 }, { autoAlpha: 1, scale: 1, rotation: putar, duration: 0.28, ease: "back.out(2.1)", immediateRender: false }, a);
  tl.to(e, { autoAlpha: 0, scale: 0.86, duration: 0.12 }, z - 0.12);
  return e;
}

function delta(teks, a, z) {
  const e = document.createElement("div");
  e.className = "dlt";
  e.textContent = teks;
  $("#delta").appendChild(e);
  tl.set(e, { xPercent: -50, autoAlpha: 0, y: -12 }, 0);
  tl.fromTo(e, { autoAlpha: 1, y: -6, scale: 0.7 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.24, ease: "back.out(2)", immediateRender: false }, a);
  tl.to(e, { autoAlpha: 0, y: -14, duration: 0.18 }, z - 0.18);
}

const hBox = $("#hud"), hAngka = $("#h-angka"), hLok = $("#h-lokasi");
tl.set(hBox, { className: "" }, 0);
tl.set(hAngka, { textContent: "05:00 MNT" }, 0);
tl.set(hLok, { textContent: "PANGGUNG UJI" }, 0);

tl.set(hLok, { textContent: "HUTAN AMAZON" }, 19.10);
tl.set(hBox, { className: "alert" }, 29.15);
tl.set(hAngka, { textContent: "24:00:00" }, 29.15);
delta("PENDINGINAN KAPSUL!", 29.10, 33.80);

tl.set(hAngka, { textContent: "18:00:00" }, 83.25);
tl.set(hLok, { textContent: "15:00 SORE" }, 83.25);
delta("MENDUNG • HUJAN!", 86.80, 91.50);

tl.set(hAngka, { textContent: "10:00:00" }, 105.35);
tl.set(hLok, { textContent: "MALAM AMAZON" }, 105.35);

tl.set(hAngka, { textContent: "03:00:00" }, 126.05);
tl.set(hLok, { textContent: "FAJAR AMAZON" }, 126.05);

tl.set(hBox, { className: "hijau" }, 139.85);
tl.set(hAngka, { textContent: "00:00:00" }, 139.85);
tl.set(hLok, { textContent: "SIAP PULANG!" }, 139.85);
delta("PINTU TERBUKA!", 141.60, 145.00);

tl.set(hLok, { textContent: "KEMBALI!" }, 156.90);

// Label miring aman dalam batas 720px (maks 46px, <=24 karakter)
lbl("UJI MESIN WAKTU", 0.35, 5.20, 145, "biru", 0, -2);
lbl("BALIK 5 MENIT LAGI!", 9.80, 13.70, 145, "kuning", 0, 2);
lbl("TERDAMPAR DI AMAZON!", 23.60, 26.10, 145, "merah besar", 0, -2);
lbl("TUNGGU 24 JAM!", 30.50, 34.50, 195, "merah besar", 0, 2);
lbl("DIAM DEKAT KAPSUL", 39.25, 43.30, 145, "merah", 0, -2);
lbl("±5,5–6 JUTA KM²", 45.60, 50.25, 145, "kuning", 0, 2);
lbl("TAK PERLU BERBURU!", 50.85, 54.60, 145, "hijau", 0, -2);
lbl("AIR & TEMPAT TEDUH", 55.60, 58.30, 145, "biru", 0, 2);
lbl("BAKTERI & PARASIT!", 59.50, 62.00, 145, "merah", 0, -2);
lbl("CORONG DAUN HUJAN", 63.30, 67.60, 145, "hijau", 0, 2);
lbl("CEK PAKAI RANTING", 70.20, 71.90, 145, "kuning", 0, -2);
lbl("SEMUT PELURU • 24 JAM", 73.20, 79.80, 145, "merah", 0, 2);
lbl("JAM 15:00 SORE", 83.80, 86.70, 195, "kuning", 0, -2);
lbl("LUPAKAN API UNGGUN", 90.40, 92.40, 145, "merah", 0, 2);
lbl("ATAP PALEM & ALAS", 93.40, 98.70, 145, "hijau", 0, -2);
lbl("MITOS PIRANHA!", 102.50, 105.10, 145, "biru", 0, 2);
lbl("BELALAI ± 4 MM!", 111.30, 115.60, 145, "merah besar", 0, -2);
lbl("SELIMUT DAUN TEBAL", 118.10, 122.00, 145, "hijau", 0, 2);
lbl("KOCOK SEPATUMU!", 129.90, 132.10, 145, "kuning", 0, -2);
lbl("LABA-LABA BRASIL!", 132.30, 138.90, 145, "merah", 0, 2);
lbl("KAPIBARA SANTAI!", 150.20, 152.70, 145, "hijau", 0, -2);
lbl("KAPSUL TELEPORTASI!", 165.40, 168.70, 145, "biru besar", 0, 2);
lbl("TULIS DI KOMENTAR!", 172.80, 174.80, 145, "kuning", 0, -2);

tl.set({}, {}, DURASI);
window.__timelines = { main: tl };

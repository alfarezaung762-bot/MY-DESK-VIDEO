// Caption per kata (kata.js dari waktu-kata.json) dan label penjelas. Waktu mengikuti suara Juan.
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s), AKHIR = 170.9;
const KUNING = /^(kopi|kucing|berhenti|melayang|patung|hujan|kaca|bernapas|gelembung|udara|keren|membisu|suara|getaran|molekul|membeku|sunyi|senyap|gelap|gulita|terang|foton|mata|diam|lapar|ponselmu|internet|kompor|api|apinya|oksigen|panas|dingin|tiga|bulan|jutaan|sendirian|introvert|siapa|sel|menua|umurmu|memohon|gunting|tertusuk|bantal|bergerak|selamat|happy|ending|kamu\?)$/;
const baris = [];
let b = [];
for (const [i, k] of window.KATA.entries()) {
  b.push(k);
  const l = b.map((x) => x.k).join(" ").length, n = window.KATA[i + 1];
  if (!n || /[.,?!]$/.test(k.k) || b.length >= 3 || l + n.k.length > 17) { baris.push(b); b = []; }
}
baris.forEach((w, i) => {
  const e = document.createElement("div");
  e.className = "kata";
  e.innerHTML = w.map((x) => { const p = x.k.replace(/[.,]$/, ""); return KUNING.test(p.toLowerCase().replace(/[?!]/g, "")) ? `<b>${p}</b>` : p; }).join(" ");
  $("#kata").appendChild(e);
  const a = Math.max(0, w[0].a - 0.04), z = Math.min(baris[i + 1] ? baris[i + 1][0].a - 0.04 : AKHIR, w[w.length - 1].z + 0.45);
  tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.84 }, { autoAlpha: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }, a);
  if (z < AKHIR) tl.set(e, { autoAlpha: 0 }, z);
});
function lbl(teks, a, z, top, kls = "", x = 0, putar = -2) {
  const e = document.createElement("div");
  e.className = "lbl " + kls;
  e.innerHTML = teks;
  e.style.top = top + "px";
  $("#label").appendChild(e);
  tl.set(e, { xPercent: -50, x, autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.3, rotation: putar * 3 }, { autoAlpha: 1, scale: 1, rotation: putar, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }, a);
  if (z < AKHIR) tl.to(e, { autoAlpha: 0, scale: 0.85, duration: 0.12 }, z - 0.12);
  return e;
}
lbl("WAKTU BERHENTI", 12.45, 13.58, 160, "merah");
lbl("GELEMBUNG UDARA", 40.75, 45.1, 150, "biru"); lbl("biru: oksigen &nbsp;&bull;&nbsp; jingga: karbon dioksida", 41.6, 45.1, 240, "kecil", 0, 0);
lbl("SUARA = GETARAN UDARA", 57.95, 60.45, 170, "kuning"); lbl("UDARA MEMBEKU", 60.65, 62.88, 160, "merah"); lbl("tidak ada yang bergetar, jadi tidak ada suara", 61.3, 62.88, 250, "kecil", 0, 0);
lbl("FOTON = PARTIKEL CAHAYA", 77.95, 80.7, 160, "kuning"); lbl("FOTON BERHENTI", 81.3, 82.92, 160, "merah");
lbl("ADA FOTON: TERANG", 83.12, 84.28, 160, "kuning"); lbl("TANPA FOTON: GELAP", 84.4, 86.32, 160, "gelap", 0, 2);
lbl("API BUTUH INI", 95.5, 97.5, 150, "kuning"); lbl("OKSIGEN", 97.6, 99.84, 170, "biru", -170); lbl("+ PANAS", 98.7, 99.84, 170, "merah", 165, 2);
lbl("OKSIGEN MEMBEKU", 100.02, 101.84, 160, "merah");
lbl("3 BULAN KEMUDIAN", 104.4, 107.2, 160, "kuning");
lbl("ITU KAMU!", 129.72, 131.22, 160, "merah besar");
lbl("DUNIA BERHENTI", 131.5, 133.28, 150, "biru"); lbl("SEL TUBUHMU JALAN TERUS", 132.0, 133.28, 640, "merah", 0, 2); lbl("SEL TETAP MENUA", 133.5, 135.2, 160, "merah");
lbl("UMURMU", 135.45, 137.72, 150, "kuning besar");
lbl("arah jatuhnya kucing", 150.9, 153.45, 170, "kecil", 0, 0);
lbl("WAKTU JALAN LAGI", 156.72, 158.0, 160, "hijau");
lbl("KAMU MAU NGAPAIN?", 168.55, AKHIR, 150, "kuning"); lbl("Tulis di komentar", 169.0, AKHIR, 246, "merah", 0, 2);
tl.set({}, {}, AKHIR);
window.__timelines = { main: tl };

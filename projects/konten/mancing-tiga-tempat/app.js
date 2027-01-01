// Caption per kata (kata.js dari waktu-kata.json) dan label. Waktu mengikuti suara.
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s);
const KUNING = /^(sandal|sampah|kail|umpan|umpannya|pemberat|cacing|mujair|nila|gabus|pemburu|jangkrik|kakap|putih|delapan|puluh|ribu|panjang|ril|udang|ombak|kerapu|mahal|lima|kilometer|tuna|cumi|tiga|kilo|setengah|juta|komentar)$/;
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
  const a = Math.max(0, w[0].a - 0.04), z = Math.min(baris[i + 1] ? baris[i + 1][0].a - 0.04 : 82.4, w[w.length - 1].z + 0.45);
  tl.set(e, { autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.84 }, { autoAlpha: 1, scale: 1, duration: 0.12, ease: "back.out(2)", immediateRender: false }, a);
  tl.set(e, { autoAlpha: 0 }, z);
});
function lbl(teks, a, z, top, kls = "", x = 0, putar = -2) {
  const e = document.createElement("div");
  e.className = "lbl " + kls;
  e.innerHTML = teks;
  e.style.top = top + "px";
  $("#label").appendChild(e);
  tl.set(e, { xPercent: -50, x, autoAlpha: 0 }, 0);
  tl.fromTo(e, { autoAlpha: 1, scale: 0.3, rotation: putar * 3 }, { autoAlpha: 1, scale: 1, rotation: putar, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }, a);
  tl.to(e, { autoAlpha: 0, scale: 0.85, duration: 0.12 }, z - 0.12);
  return e;
}
const KIRA = "harga perkiraan 2026, beda tiap daerah";
lbl("KAIL? TIDAK ADA", 9.94, 11.4, 170, "merah"); lbl("UMPAN? TIDAK ADA", 10.5, 11.4, 250, "merah", 0, 2);
lbl("PEMBERAT", 13.08, 15.2, 330, "", -205); lbl("KAIL", 12.44, 15.2, 560, "kuning", -215, 2); lbl("CACING", 13.84, 15.2, 760, "", 205, 2);
lbl("MUJAIR / NILA", 16.67, 18.4, 150, "kuning");
lbl("IKAN GABUS", 20.2, 22.55, 150, "kuning"); lbl("PEMBURU!", 22.6, 23.28, 150, "merah besar");
lbl("JANGKRIK HIDUP", 25.2, 28.3, 150, "kuning");
lbl("KAKAP PUTIH", 31.88, 35.2, 140, ""); lbl("Rp80.000/kg", 33.82, 35.2, 215, "kuning besar", 0, 2); lbl(KIRA, 33.82, 35.2, 342, "kecil", 0, 0);
lbl("LEBIH PANJANG", 40.3, 41.23, 150, "kuning"); lbl("RIL (REEL)", 41.86, 42.96, 150, "kuning"); lbl("UMPAN UDANG", 43.2, 44.13, 150, "kuning");
lbl("IKAN KERAPU", 50.4, 53.05, 140, ""); lbl("BISA LEBIH MAHAL", 51.7, 53.05, 218, "kuning", 0, 2);
const km = lbl("0 km", 57.6, 60.72, 140, "biru besar"), n = { v: 0, r: 0 };
tl.to(n, { v: 50, duration: 1.9, ease: "power1.inOut", onUpdate: () => (km.textContent = Math.round(n.v) + " km") }, 57.75);
lbl("TUNA SIRIP KUNING", 62.7, 65.6, 150, "kuning"); lbl("UMPAN CUMI", 67.4, 69.4, 150, "kuning");
lbl("30 KG", 72.5, 73.72, 150, "kuning besar");
const rp = lbl("Rp0", 74.9, 77.06, 150, "kuning besar");
tl.to(n, { r: 1500000, duration: 0.95, ease: "power2.out", onUpdate: () => (rp.textContent = "Rp" + (Math.round(n.r / 10000) * 10000).toLocaleString("id-ID")) }, 75.4);
lbl("per ekor, 30 kg", 76.2, 77.06, 278, "kecil", 0, 0);
lbl("KAMU BIASA DAPAT APA?", 78.1, 83, 120, "kuning"); lbl(KIRA, 79.7, 83, 284, "kecil", 0, 0); lbl("Tulis di komentar", 80.7, 83, 200, "merah", 0, 2);
tl.set({}, {}, 83);
window.__timelines = { main: tl };

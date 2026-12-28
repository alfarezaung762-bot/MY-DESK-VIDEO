// Caption per kata, label miring, dan papan saldo hidup untuk Habiskan Rp23 Triliun — FULL (0 - 177.0 dtk).
const DURASI = 177.0;
const tl = window.gsap.timeline({ paused: true }), $ = (s) => document.querySelector(s);
const KUNING = /^(triliun|miliar|penjara|bakso|gratis|jalan|rusak|kapal|pesiar|raja|ampat|gunung|panik|menabung|surat|listrik|surya|desa|pelosok|stadion|megah|internasional|rumah|sakit|sekolah|roket|orbit|gila|sembako|paket|angkringan|kopi|kakek|hangat|lega|rakus|komentar|bebas|nol|sepi|malam|30|23|29|290|134|96|100|444|790|20|79|3\.000|11:40|tiga|puluh|dua|ratus|sembilan|enam|seratus|empat|lima|delapan|tujuh|belas|juta|ribu|pertama|kedua|ketiga|rupiah|serupiah)$/;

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

// Papan saldo akurat: 23,00 T -> 17,20 -> 17,01 -> 16,59 -> 9,93 -> 5,43 -> 1,44 -> 79,0 M -> Rp0 -> TWIST Rp20.000! -> Rp0 BEBAS!
const sBox = $("#saldo"), sAngka = $("#s-angka"), sHari = $("#s-hari");
const fmtSaldo = (v) => {
  if (v <= 0.00001) return "Rp0";
  if (v < 0.0001) return "Rp20.000!";
  if (v < 1.0) return "Rp" + (v * 1000).toFixed(1).replace(".", ",") + " M";
  return "Rp" + v.toFixed(2).replace(".", ",") + " T";
};
const st = { v: 23.0 };
const upd = () => { sAngka.textContent = fmtSaldo(st.v); };
upd();

tl.set(sBox, { className: "" }, 0);
tl.set(sHari, { textContent: "HARI 1/30" }, 0);
tl.to(st, { v: 17.2, duration: 2.2, ease: "power2.out", onUpdate: upd }, 23.85);
delta("-Rp5,80 TRILIUN", 23.80, 27.60);

tl.set(sHari, { textContent: "HARI 2/30" }, 30.30);
tl.to(st, { v: 17.009, duration: 1.9, ease: "power2.out", onUpdate: upd }, 43.35);
delta("-Rp191 MILIAR", 43.25, 46.80);

tl.set(sHari, { textContent: "HARI 7/30" }, 49.55);
tl.to(st, { v: 16.589, duration: 1.9, ease: "power2.out", onUpdate: upd }, 59.35);
delta("-Rp420 MILIAR", 59.25, 62.20);

tl.set(sHari, { textContent: "MINGGU 2" }, 65.20);
tl.to(st, { v: 9.929, duration: 2.1, ease: "power2.out", onUpdate: upd }, 76.80);
delta("-Rp6,66 TRILIUN", 76.75, 80.50);

tl.set(sHari, { textContent: "MINGGU 3" }, 89.00);
tl.to(st, { v: 5.429, duration: 2.0, ease: "power2.out", onUpdate: upd }, 92.50);
delta("-Rp4,50 TRILIUN", 92.45, 95.80);

tl.to(st, { v: 1.439, duration: 2.0, ease: "power2.out", onUpdate: upd }, 100.00);
delta("-Rp3,99 TRILIUN", 99.95, 103.30);

tl.set(sHari, { textContent: "HARI 29/30" }, 105.65);
tl.to(st, { v: 0.079, duration: 2.0, ease: "power2.out", onUpdate: upd }, 112.50);
delta("-Rp1,36 TRILIUN", 112.45, 115.90);

tl.set(sHari, { textContent: "HARI 30/30" }, 120.00);
tl.to(st, { v: 0.0, duration: 1.8, ease: "power2.out", onUpdate: upd }, 135.80);
delta("-Rp78,99 MILIAR", 135.70, 139.00);

// Twist: sisa Rp20.000! (merah menyala)
tl.set(sBox, { className: "alert" }, 140.80);
tl.set(sAngka, { textContent: "Rp20.000!" }, 140.80);
tl.set(sHari, { textContent: "23:40 • 20 MNT" }, 140.80);
delta("TERTINGGAL DI SAKU!", 140.75, 144.20);

// Klimaks: lunas di angkringan -> Rp0 BEBAS! (hijau)
tl.set(sBox, { className: "hijau" }, 162.10);
tl.set(sAngka, { textContent: "Rp0 • BEBAS!" }, 162.10);
tl.set(sHari, { textContent: "00:00 • SELESAI" }, 162.10);
delta("-Rp20.000 KOPI!", 161.95, 165.40);

// Label miring sesuai detik kata kunci di waktu-kata.json
lbl("HABISKAN Rp23 TRILIUN?!", 0.35, 3.85, 195, "kuning");
lbl("30 HARI ATAU PENJARA!", 5.95, 9.50, 195, "merah", 0, 2);
lbl("DILARANG MENABUNG", 10.65, 13.00, 195, "merah", 0, -2);
lbl("HARI 1 • BAKSO GRATIS", 17.80, 21.25, 195, "kuning");
lbl("290 JUTA WARGA", 21.30, 23.55, 195, "biru besar", 0, 2);
lbl("HARI 2 • 134 RUAS JALAN", 37.60, 40.85, 195, "kuning");
lbl("96 KM DIPERBAIKI", 40.90, 43.00, 195, "hijau", 0, 2);
lbl("RAJA AMPAT • 100 KAPAL", 52.20, 55.50, 195, "biru");
lbl("3.000 WARGA BERLIBUR", 55.60, 58.95, 195, "kuning", 0, 2);
lbl("SISA Rp16,59 TRILIUN!", 61.75, 64.95, 195, "merah besar", 0, -2);

// Bagian 2 & 3
lbl("PLTS • 444 DESA PELOSOK", 71.40, 76.50, 195, "kuning", 0, -2);
lbl("Rp15 M/DESA • Rp6,66 T", 76.90, 81.40, 195, "hijau", 0, 2);
lbl("SISA ~Rp10 TRILIUN!", 85.00, 88.70, 195, "merah besar", 0, -2);
lbl("STADION INTERNASIONAL", 91.20, 96.50, 195, "biru", 0, 2);
lbl("1 RS + 9 SEKOLAH • Rp3,99 T", 97.60, 102.80, 195, "kuning", 0, -2);
lbl("HARI 29 • SISA 1 HARI!", 105.70, 109.10, 195, "merah", 0, 2);
lbl("ROKET BAKSO • Rp1,36 T", 111.50, 117.30, 195, "kuning", 0, -2);
lbl("HARI 30 • SISA Rp79 MILIAR!", 120.20, 129.80, 138, "merah", 0, 2);
lbl("790.000 PAKET SEMBAKO", 131.00, 135.45, 195, "hijau", 0, -2);
lbl("MASIH SISA Rp20.000!", 140.40, 143.45, 195, "merah besar", 0, 2);
lbl("PUKUL 23:40 • JALANAN SEPI", 145.00, 151.75, 138, "biru", 0, -2);
lbl("ANGKRINGAN KAKEK", 154.60, 161.60, 195, "kuning", 0, 2);
lbl("SALDO NOL • BEBAS!", 162.20, 166.20, 195, "hijau besar", 0, -2);

// Penutup CTA di ruang langit berbintang luas
lbl("KALAU PUNYA Rp23 T,<br>MAU DIPAKAI APA?", 172.80, 176.85, 250, "kuning", 0, -1);
lbl("TULIS DI KOMENTAR!", 174.60, 176.85, 395, "hijau", 0, 2);

tl.set({}, {}, DURASI);
window.__timelines = { main: tl };

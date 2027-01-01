/* TrueHabit — Panduan Instal untuk Penguji (kamera 2D + sorotan, HyperFrames/GSAP) */
const DURATION = 87.9;
const K = 460 / 720;            // skala screenshot 720x1600 -> layar ponsel 460x1022
const SX = 130, SY = 80;        // posisi layar ponsel di dalam panggung
const VX = 360, VY = 591;       // titik fokus kamera di kanvas 720x1280
const FADE = 0.22;

const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const $ = (s) => document.querySelector(s);
function el(tag, cls, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html != null) e.innerHTML = html;
  return e;
}

/* ---------------------------------------------------------------- DATA */
const SCENES = [
  { img: "s01_wa", t0: 4.2, t1: 8.95,
    spots: [{ t0: 5.0, t1: 8.7, box: [100, 436, 590, 275], r: 34, label: "Ketuk tautan grup", pos: "top" }],
    taps: [{ t: 7.9, x: 330, y: 652 }] },
  { img: "s02_group", t0: 8.75, t1: 12.7,
    spots: [{ t0: 9.1, t1: 12.5, box: [22, 294, 376, 84], r: 22, label: "Grup TrueHabit Testers", pos: "bottom" }] },
  { img: "s04_group_acc", t0: 12.5, t1: 15.0,
    spots: [{ t0: 12.8, t1: 14.9, box: [338, 186, 372, 212], r: 26, label: "Akun Google (pojok kanan atas)", pos: "bottom" }] },
  { img: "s03_accounts", t0: 14.8, t1: 16.85,
    spots: [{ t0: 15.0, t1: 16.75, box: [28, 284, 664, 250], r: 30, label: "Email yang kamu pakai", pos: "bottom" }] },
  { img: "s02_group", t0: 16.65, t1: 19.1,
    spots: [{ t0: 16.9, t1: 19.0, box: [412, 298, 272, 76], r: 22, label: "Gabung ke grup", pos: "bottom" }],
    taps: [{ t: 17.95, x: 546, y: 336 }] },
  { img: "s05_join", t0: 18.9, t1: 24.5,
    spots: [
      { t0: 19.1, t1: 21.4, box: [176, 626, 544, 106], r: 22, label: "Biarkan: Setiap email", pos: "top" },
      { t0: 21.5, t1: 24.3, box: [436, 904, 250, 92], r: 28, label: "Gabung ke grup", pos: "top" },
    ],
    taps: [{ t: 22.9, x: 560, y: 950 }] },
  { img: "s02_group", t0: 24.2, t1: 28.2,
    spots: [{ t0: 24.5, t1: 28.0, box: [28, 528, 664, 226], r: 24, label: "Pesan True Habit TESTER", pos: "top" }],
    taps: [{ t: 27.4, x: 300, y: 640 }] },
  { img: "s06_post", t0: 28.0, t1: 33.4,
    spots: [
      { t0: 28.3, t1: 30.4, box: [14, 414, 702, 212], r: 24, label: "Dari ZTX Alfa", pos: "top" },
      { t0: 30.5, t1: 33.2, box: [60, 1006, 648, 70], r: 20, label: "Tautan pendaftaran penguji", pos: "top" },
    ],
    taps: [{ t: 32.3, x: 300, y: 1040 }] },
  { img: "s07_become", t0: 33.2, t1: 41.5,
    spots: [{ t0: 33.5, t1: 39.3, box: [340, 168, 372, 84], r: 20, label: "Akun harus sama", pos: "bottom" }] },
  { img: "s02_group", t0: 41.3, t1: 43.9,
    spots: [{ t0: 41.6, t1: 43.8, box: [616, 190, 88, 88], r: 44, label: "Ketuk foto profil", pos: "bottom" }],
    taps: [{ t: 42.4, x: 660, y: 233 }] },
  { img: "s03_accounts", t0: 43.7, t1: 46.1,
    spots: [{ t0: 44.0, t1: 45.95, box: [28, 552, 664, 940], r: 30, label: "Ganti ke akun yang sama", pos: "top" }] },
  { img: "s07_become", t0: 45.9, t1: 49.6,
    spots: [{ t0: 46.2, t1: 49.4, box: [56, 1296, 324, 108], r: 54, label: "Become a tester", pos: "top" }],
    taps: [{ t: 48.75, x: 215, y: 1351 }] },
  { img: "s08_tester", t0: 49.2, t1: 52.7,
    spots: [{ t0: 49.5, t1: 52.6, box: [224, 728, 272, 90], r: 30, label: "You are a tester \u2713", pos: "bottom", color: "green" }] },
  { img: "s08_tester", t0: 52.5, t1: 56.6,
    spots: [{ t0: 52.9, t1: 56.4, box: [52, 1002, 640, 126], r: 28, label: "download it on Google Play", pos: "top" }],
    taps: [{ t: 55.6, x: 480, y: 1065 }] },
  { img: "s10_play", t0: 56.4, t1: 65.4,
    spots: [
      { t0: 56.7, t1: 59.3, box: [18, 746, 684, 330], r: 34, label: "TrueHabit di Play Store", pos: "top" },
      { t0: 59.5, t1: 61.2, box: [22, 1116, 676, 92], r: 46, label: "Ketuk Instal", pos: "top" },
      { t0: 61.4, t1: 64.9, box: [596, 75, 88, 88], r: 44, label: "Cek akun Play Store", pos: "bottom" },
    ],
    taps: [{ t: 60.45, x: 360, y: 1163 }] },
  { img: "h_home", t0: 65.0, t1: 70.7,
    spots: [{ t0: 67.9, t1: 70.5, box: [32, 1358, 100, 100], r: 50, label: "Ketuk tanda tanya (?)", pos: "top" }],
    taps: [{ t: 69.8, x: 82, y: 1407 }],
    badge: { t0: 65.2, t1: 67.8, text: "\u2713 TrueHabit terinstal" } },
  { img: "h_help", t0: 70.3, t1: 76.5,
    spots: [
      { t0: 70.6, t1: 73.8, box: [44, 529, 632, 520], r: 36, label: "Panduan TrueHabit", pos: "top" },
      { t0: 73.9, t1: 75.2, box: [80, 679, 560, 176], r: 30, label: "Tour Aplikasi", pos: "top" },
      { t0: 75.3, t1: 76.45, box: [80, 868, 560, 143], r: 30, label: "Video Tutorial", pos: "bottom" },
    ] },
];

/* Kamera: [mulai, durasi, fokusX(px gambar), fokusY(px gambar), skala] */
const CAMERA = [
  [4.8, 0.9, 395, 575, 1.5],
  [8.55, 0.8, 210, 336, 1.65],
  [12.3, 0.8, 500, 290, 1.65],
  [14.6, 0.8, 360, 420, 1.35],
  [16.5, 0.8, 546, 336, 1.65],
  [18.7, 0.8, 400, 680, 1.6],
  [21.2, 0.8, 540, 950, 1.65],
  [24.0, 0.8, 360, 640, 1.4],
  [27.8, 0.8, 380, 505, 1.5],
  [30.1, 0.8, 380, 1040, 1.65],
  [33.0, 0.8, 520, 210, 1.65],
  [39.2, 0.6, 360, 800, 1.0],
  [41.1, 0.8, 540, 250, 1.65],
  [43.5, 0.8, 360, 900, 1.12],
  [45.7, 0.8, 215, 1350, 1.6],
  [49.0, 0.8, 360, 770, 1.65],
  [52.3, 0.8, 380, 1065, 1.5],
  [56.2, 0.8, 360, 900, 1.25],
  [59.2, 0.8, 360, 1160, 1.65],
  [61.2, 0.8, 520, 110, 1.65],
  [64.9, 0.8, 360, 800, 1.0],
  [67.6, 0.8, 190, 1400, 1.65],
  [70.2, 0.8, 360, 790, 1.15],
  [73.6, 0.7, 360, 770, 1.65],
  [75.1, 0.6, 360, 940, 1.65],
  [76.3, 0.6, 360, 800, 1.0],
];

const KICKERS = [
  [4.3, 11.7, "Langkah 1 \u2022 Buka tautan"],
  [11.8, 24.2, "Langkah 2 \u2022 Gabung ke grup"],
  [24.2, 33.3, "Langkah 3 \u2022 Buka pesan penguji"],
  [33.3, 45.8, "Langkah 4 \u2022 Akun harus sama"],
  [45.9, 52.5, "Langkah 5 \u2022 Become a tester"],
  [52.6, 65.0, "Langkah 6 \u2022 Instal di Play Store"],
  [65.1, 76.4, "Langkah 7 \u2022 Buka panduan"],
];

const CAPTIONS = [
  [0.0, 4.41, "Ini cara singkat instal <b>TrueHabit</b> versi Akses Awal di <b>Google Play Store</b>."],
  [5.2, 11.45, "<b>Pertama,</b> ketuk tautan yang dibagikan untuk membuka halaman Google Grup <b>TrueHabit Testers.</b>"],
  [11.88, 16.45, "Pastikan akun Google di <b>pojok kanan atas</b> adalah email yang ingin kamu pakai,"],
  [16.74, 18.35, "lalu ketuk <b>Gabung ke grup.</b>"],
  [19.01, 21.2, "Biarkan <b>pilihan langganan</b> tetap bawaan,"],
  [21.43, 23.75, "lalu ketuk <b>Gabung ke grup</b> sekali lagi."],
  [24.34, 29.95, "Setelah berhasil masuk, buka pesan berjudul <b>True Habit Tester</b> dari <b>ZTX Alfa,</b>"],
  [30.32, 32.9, "lalu ketuk <b>tautan pendaftaran penguji</b> di dalamnya."],
  [33.36, 38.9, "<b>Penting:</b> pastikan akun Google di halaman ini <b>tetap sama</b> dengan akun yang tadi gabung grup."],
  [39.51, 41.28, "Kalau muncul tulisan <b>Not Found,</b>"],
  [41.45, 45.4, "cukup ketuk <b>foto profil</b> di pojok kanan atas dan <b>ganti ke akun yang sama.</b>"],
  [45.96, 52.2, "<b>Selanjutnya,</b> ketuk tombol biru <b>Become a Tester</b> hingga muncul status hijau <b>You are a tester!</b>"],
  [52.64, 56.15, "<b>Terakhir,</b> ketuk tautan biru <b>download it on Google Play.</b>"],
  [56.68, 59.2, "Kamu akan langsung diarahkan ke <b>Google Play Store,</b>"],
  [59.42, 60.85, "lalu tinggal ketuk <b>Instal.</b>"],
  [61.27, 64.65, "Pastikan akun <b>Play Store</b> kamu juga memakai <b>email yang sama</b> ya."],
  [65.16, 68.05, "Setelah aplikasi terinstal, buka <b>TrueHabit</b>"],
  [68.08, 72.9, "lalu ketuk tombol <b>tanda tanya</b> di pojok kiri bawah untuk mempelajari cara menggunakannya,"],
  [73.24, 76.1, "bisa lewat <b>Tour Aplikasi</b> atau <b>Video Tutorial.</b>"],
  [76.55, 80.1, "Biarkan <b>TrueHabit</b> tetap terinstal minimal <b>empat belas hari.</b>"],
  [80.52, 82.5, "<b>Terima kasih</b> sudah ikut menguji!"],
];

/* ------------------------------------------------------------ BANGUN DOM */
const screenEl = $("#screen");

SCENES.forEach((sc, i) => {
  const div = el("div", "scene");
  const img = el("img", "shot");
  img.src = `assets/images/shots/${sc.img}.jpg`;
  div.appendChild(img);

  (sc.spots || []).forEach((sp) => {
    const [bx, by, bw, bh] = sp.box;
    const spot = el("div", "spot" + (sp.color === "green" ? " green" : ""));
    spot.style.left = bx * K + "px";
    spot.style.top = by * K + "px";
    spot.style.width = bw * K + "px";
    spot.style.height = bh * K + "px";
    spot.style.borderRadius = sp.r * K + "px";
    const glow = el("div", "glow");
    spot.appendChild(glow);

    const lbl = el("div", "lbl", sp.label);
    const estW = sp.label.length * 8.6 + 30;
    const lblH = 33;
    const centerX = bx * K + (bw * K) / 2;
    const leftScreen = Math.max(8, Math.min(460 - 8 - estW, centerX - estW / 2));
    lbl.style.left = leftScreen - bx * K - 4 + "px";
    let pos = sp.pos;
    if (pos === "top" && by * K - lblH - 12 < 6) pos = "bottom";
    if (pos === "bottom" && (by + bh) * K + lblH + 12 > 1016) pos = "top";
    if (pos === "top") lbl.style.top = -(lblH + 10 + 4) + "px";
    else lbl.style.top = bh * K + 6 + "px";
    spot.appendChild(lbl);
    div.appendChild(spot);

    const dur = sp.t1 - sp.t0;
    tl.fromTo(spot, { autoAlpha: 0, scale: 1.06 }, { autoAlpha: 1, scale: 1, duration: 0.35, ease: "power3.out" }, sp.t0);
    tl.to(spot, { autoAlpha: 0, duration: 0.2, ease: "power2.in" }, sp.t1 - 0.2);
    tl.fromTo(glow, { opacity: 0.2 }, { opacity: 0.95, duration: 0.45, yoyo: true, repeat: Math.max(1, Math.floor(dur / 0.45)), ease: "sine.inOut" }, sp.t0);
  });

  (sc.taps || []).forEach((tp) => {
    const tap = el("div", "tap");
    tap.style.left = tp.x * K + "px";
    tap.style.top = tp.y * K + "px";
    const ring = el("div", "ring");
    const dot = el("div", "dot");
    tap.appendChild(ring);
    tap.appendChild(dot);
    div.appendChild(tap);
    gsap.set([ring, dot], { autoAlpha: 0 });
    tl.fromTo(dot, { autoAlpha: 0, scale: 1.7 }, { autoAlpha: 1, scale: 1, duration: 0.32, ease: "power2.out" }, tp.t - 0.42);
    tl.to(dot, { scale: 0.72, duration: 0.1, ease: "power2.in" }, tp.t - 0.06);
    tl.fromTo(ring, { autoAlpha: 0, scale: 0.35 }, { autoAlpha: 0.95, scale: 0.5, duration: 0.04, ease: "none" }, tp.t);
    tl.to(ring, { autoAlpha: 0, scale: 1.75, duration: 0.55, ease: "power2.out" }, tp.t + 0.04);
    tl.to(dot, { autoAlpha: 0, duration: 0.22, ease: "power1.in" }, tp.t + 0.22);
  });

  if (sc.badge) {
    const b = el("div", "badge", sc.badge.text);
    div.appendChild(b);
    tl.fromTo(b, { autoAlpha: 0, y: -14 }, { autoAlpha: 1, y: 0, duration: 0.4, ease: "back.out(1.6)" }, sc.badge.t0);
    tl.to(b, { autoAlpha: 0, duration: 0.25 }, sc.badge.t1);
  }

  screenEl.appendChild(div);
  tl.fromTo(div, { autoAlpha: 0 }, { autoAlpha: 1, duration: FADE, ease: "none" }, sc.t0);
  tl.to(div, { autoAlpha: 0, duration: 0.2, ease: "none" }, sc.t1);
});

/* Kicker langkah */
const kickBox = $("#kickers");
KICKERS.forEach(([a, b, text]) => {
  const k = el("div", "kicker", text);
  kickBox.appendChild(k);
  tl.fromTo(k, { autoAlpha: 0, y: 10, scale: 0.92 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.34, ease: "back.out(1.25)" }, a);
  tl.to(k, { autoAlpha: 0, duration: 0.2, ease: "power1.in" }, b - 0.05);
});

/* Teks narasi */
const capBox = $("#captions");
CAPTIONS.forEach(([a, b, html], i) => {
  const c = el("div", "caption", html);
  capBox.appendChild(c);
  tl.fromTo(c, { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: 0.3, ease: "power4.out" }, a);
  tl.to(c, { autoAlpha: 0, duration: 0.2, ease: "power1.in" }, b);
});

/* ------------------------------------------------------------ KAMERA */
gsap.set("#stage", { x: 0, y: 0, scale: 1, transformOrigin: "0 0", autoAlpha: 0 });
let cur = { x: 0, y: 0, scale: 1 };
CAMERA.forEach(([t, d, ix, iy, s]) => {
  const cx = SX + ix * K;
  const cy = SY + iy * K;
  const next = { x: VX - cx * s, y: VY - cy * s, scale: s };
  tl.fromTo("#stage", { ...cur }, { ...next, duration: d, ease: "power3.inOut", immediateRender: false }, t);
  cur = next;
});

/* Panggung muncul setelah intro, hilang saat penutup */
tl.to("#stage", { autoAlpha: 1, duration: 0.45, ease: "power2.out" }, 3.95);
tl.to("#stage", { autoAlpha: 0, duration: 0.4, ease: "power2.in" }, 76.4);

/* ------------------------------------------------------------ INTRO */
tl.fromTo("#intro .i-glow", { autoAlpha: 0, scale: 0.7 }, { autoAlpha: 1, scale: 1, duration: 0.9, ease: "power2.out" }, 0.05);
tl.fromTo("#intro .i-logo", { autoAlpha: 0, scale: 0.4, rotation: -10 }, { autoAlpha: 1, scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.6)" }, 0.1);
tl.fromTo("#intro .i-title", { autoAlpha: 0, y: 26 }, { autoAlpha: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.55);
tl.fromTo("#intro .i-pill", { autoAlpha: 0, y: 16, scale: 0.9 }, { autoAlpha: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.4)" }, 1.0);
tl.fromTo("#intro .i-sub", { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, duration: 0.45 }, 1.5);
tl.to("#intro", { autoAlpha: 0, duration: 0.5, ease: "power2.in" }, 4.0);

/* ------------------------------------------------------------ NOT FOUND */
tl.fromTo("#nf", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3, ease: "none" }, 39.45);
tl.fromTo("#nf .nf-card", { y: 40, scale: 0.92 }, { y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }, 39.45);
tl.fromTo("#nf .nf-fix", { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: 0.4 }, 40.35);
tl.to("#nf", { autoAlpha: 0, duration: 0.3, ease: "power1.in" }, 41.25);

/* ------------------------------------------------------------ PENUTUP */
tl.fromTo("#outro", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.45, ease: "power2.out" }, 76.4);
tl.fromTo("#outro .o-ringwrap .o-logo", { y: -20, autoAlpha: 0 }, { y: 0, autoAlpha: 1, duration: 0.5, ease: "back.out(1.5)" }, 76.6);
tl.to("#o-arc", { strokeDashoffset: 0, duration: 3.2, ease: "power1.inOut" }, 76.7);
tl.fromTo("#outro .o-num", { autoAlpha: 0, scale: 0.6 }, { autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)" }, 76.8);
tl.fromTo("#outro .o-days", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.4 }, 77.0);
tl.fromTo("#outro .o-text", { autoAlpha: 0, y: 18 }, { autoAlpha: 1, y: 0, duration: 0.5 }, 77.2);
tl.to("#outro .o-ringwrap", { autoAlpha: 0, scale: 0.94, duration: 0.35, ease: "power2.in" }, 80.15);
tl.fromTo("#outro .o-thanks", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3, ease: "none" }, 80.35);
tl.fromTo("#outro .o-logo2", { scale: 0.5, rotation: -8 }, { scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.6)", immediateRender: false }, 80.4);
tl.fromTo("#outro .o-big", { y: 24 }, { y: 0, duration: 0.5, immediateRender: false }, 80.55);
tl.fromTo("#outro .o-mid", { y: 18 }, { y: 0, duration: 0.5, immediateRender: false }, 80.75);
tl.fromTo("#outro .o-tag", { y: 14 }, { y: 0, duration: 0.5, immediateRender: false }, 80.95);

/* ------------------------------------------------------------ QR 5 DETIK */
const QR_AT = 82.5;
const COUNT_AT = QR_AT + 0.4; // QR sudah tampil penuh; 5 detik kemudian video selesai
tl.set("#qr", { autoAlpha: 1 }, QR_AT); // latarnya sama dengan penutup, jadi hanya isinya yang berganti
tl.fromTo("#qr > div", { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.3, ease: "none", immediateRender: false }, QR_AT);
tl.fromTo("#qr .q-card", { scale: 0.9 }, { scale: 1, duration: 0.4, ease: "back.out(1.4)", immediateRender: false }, QR_AT);
tl.fromTo("#q-arc", { strokeDashoffset: 0 }, { strokeDashoffset: 263.9, duration: 5, ease: "none", immediateRender: false }, COUNT_AT);
document.querySelectorAll("#qr .q-count b").forEach((num, i) => {
  gsap.set(num, { autoAlpha: i ? 0 : 1 });
  if (i) tl.set(num, { autoAlpha: 1 }, COUNT_AT + i);
  if (i < 4) tl.set(num, { autoAlpha: 0 }, COUNT_AT + i + 1);
});

/* ------------------------------------------------------------ PROGRES + JAM */
tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);

/* Pastikan durasi timeline = durasi komposisi */
tl.set({}, {}, DURATION);

gsap.set("#outro .o-thanks", { autoAlpha: 0 });
gsap.set("#outro", { autoAlpha: 0 });
gsap.set("#nf", { autoAlpha: 0 });
gsap.set("#qr", { autoAlpha: 0 });

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);

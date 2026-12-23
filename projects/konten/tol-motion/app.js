/* global gsap */
const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });

function intro(selector, at, vars = {}) {
  const { fromY = 18, fromOpacity = 0.78, duration = 0.42, ease = "power3.out" } = vars;
  tl.fromTo(
    selector,
    { opacity: fromOpacity, y: fromY },
    { opacity: 1, y: 0, duration, ease },
    at,
  );
}

function subIn(selector, at) {
  tl.fromTo(
    selector,
    { opacity: 0.82, y: 10 },
    { opacity: 1, y: 0, duration: 0.28, ease: "power2.out" },
    at + 0.01,
  );
}

function reveal(selector, at, vars = {}) {
  const { duration = 0.5, ease = "back.out(1.45)" } = vars;
  tl.to(selector, { opacity: 1, y: 0, scale: 1, duration, ease }, at);
}

/* Delayed cards/tiles start hidden; revealed once their phrase is spoken. */
gsap.set("[data-reveal]", { opacity: 0, y: 28, scale: 0.94 });

/* ---------- Background & progress (whole film, 80.14 s) ---------- */
tl.fromTo(
  ".orb-a",
  { x: -28, y: -12, scale: 0.96 },
  { x: 44, y: 52, scale: 1.14, duration: 80.14, ease: "sine.inOut" },
  0,
);
tl.fromTo(
  ".orb-b",
  { x: 26, y: 18, scale: 1.06 },
  { x: -38, y: -48, scale: 0.94, duration: 80.14, ease: "sine.inOut" },
  0,
);
tl.fromTo(
  ".orb-c",
  { x: -30, y: 40, opacity: 0.1 },
  { x: 26, y: -34, opacity: 0.24, duration: 80.14, ease: "sine.inOut" },
  0,
);
tl.fromTo(
  ".bg-route:not(.two)",
  { y: -18 },
  { y: 18, duration: 80.14, ease: "sine.inOut" },
  0,
);
tl.fromTo(
  ".bg-route.two",
  { y: 20 },
  { y: -16, duration: 80.14, ease: "sine.inOut" },
  0,
);
tl.fromTo(
  ".bg-grid",
  { backgroundPosition: "0px 0px" },
  { backgroundPosition: "104px 208px", duration: 80.14, ease: "none" },
  0,
);
tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: 80.1, ease: "none" }, 0);

/* ---------- Beat 01: Jalan tol mempercepat perjalanan (0.000 - 4.100) ---------- */
intro("#b1 .kicker", 0, { fromY: 14, duration: 0.36 });
intro("#b1 .headline", 0.04, { fromY: 20, duration: 0.44 });
subIn("#b1 .subtitle", 0);
tl.fromTo("#b1 .road-card", { opacity: 0.78, y: 24 }, { opacity: 1, y: 0, duration: 0.5 }, 0.1);
tl.fromTo(
  "#b1 .road-pill",
  { scale: 0.86, opacity: 0.7 },
  { scale: 1, opacity: 1, duration: 0.36, ease: "back.out(2)" },
  0.32,
);
tl.fromTo("#b1 .car-sprite", { x: -26 }, { x: 0, duration: 0.75, ease: "power3.out" }, 0.12);
tl.to("#b1 .car-sprite", { y: -2.5, duration: 0.34, repeat: 8, yoyo: true, ease: "sine.inOut" }, 0.9);
tl.fromTo(
  "#b1 .speed-streaks",
  { x: -18, opacity: 0.25 },
  { x: 24, opacity: 0.95, duration: 0.5, repeat: 6, ease: "none" },
  0.25,
);
tl.fromTo(
  "#b1 .road-dash",
  { opacity: 0.55 },
  { opacity: 0.95, duration: 0.7, stagger: 0.12, repeat: 4, yoyo: true, ease: "sine.inOut" },
  0.25,
);

/* ---------- Beat 02: Pelanggaran kecil bisa fatal (4.100 - 8.975) ---------- */
intro("#b2 .kicker", 4.1);
intro("#b2 .headline", 4.14);
subIn("#b2 .subtitle", 4.1);
tl.fromTo("#b2 .warn-panel", { opacity: 0.78, y: 24 }, { opacity: 1, y: 0, duration: 0.48 }, 4.2);
tl.fromTo(
  "#b2 .warn-icon",
  { scale: 0.8, rotate: -8 },
  { scale: 1, rotate: 0, duration: 0.55, ease: "back.out(1.8)" },
  4.26,
);
tl.fromTo(
  "#b2 .warn-ring",
  { scale: 0.55, opacity: 0.65 },
  { scale: 1.65, opacity: 0, duration: 1.7, stagger: 0.35, repeat: 1, ease: "power1.out" },
  4.3,
);
tl.fromTo(
  "#b2 .mini-tile",
  { opacity: 0.5, y: 18 },
  { opacity: 1, y: 0, duration: 0.38, stagger: 0.12, ease: "power3.out" },
  4.55,
);

/* ---------- Beat 03: Jangan parkir di bahu jalan (8.975 - 16.900) ---------- */
intro("#b3 .kicker", 8.975);
intro("#b3 .headline", 9.015);
intro("#b3 .lead", 9.07, { fromY: 14, duration: 0.36 });
subIn("#b3 .subtitle", 8.975);
tl.fromTo("#b3 .park-panel", { opacity: 0.78, y: 26 }, { opacity: 1, y: 0, duration: 0.48 }, 9.1);
tl.fromTo("#b3 .no-park", { scale: 0.92 }, { scale: 1, duration: 0.45, ease: "back.out(1.5)" }, 9.2);
tl.fromTo(
  "#b3 .big-slash",
  { scale: 0, rotate: -25 },
  { scale: 1, rotate: 0, duration: 0.5, ease: "back.out(1.9)" },
  9.55,
);
tl.fromTo(
  "#b3 .excuse",
  { opacity: 0.5, x: 22 },
  { opacity: 1, x: 0, duration: 0.4, stagger: 0.18, ease: "power3.out" },
  9.75,
);
tl.fromTo(
  "#b3 .excuse .slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.34, stagger: 0.18, ease: "back.out(2)" },
  10.08,
);
tl.fromTo("#b3 .side-note", { opacity: 0.5, y: 14 }, { opacity: 1, y: 0, duration: 0.38 }, 10.18);

/* ---------- Beat 04: Bahu jalan hanya untuk darurat (16.900 - 20.550) ---------- */
intro("#b4 .kicker", 16.9);
intro("#b4 .headline", 16.94);
intro("#b4 .lead", 17.0, { fromY: 14, duration: 0.36 });
subIn("#b4 .subtitle", 16.9);
tl.fromTo("#b4 .emerg-panel", { opacity: 0.78, y: 26 }, { opacity: 1, y: 0, duration: 0.48 }, 17.04);
tl.fromTo("#b4 .hazard-wrap", { scale: 0.8 }, { scale: 1, duration: 0.5, ease: "back.out(1.8)" }, 17.12);
tl.fromTo(
  "#b4 .hazard-ring",
  { scale: 0.6, opacity: 0.6 },
  { scale: 1.7, opacity: 0, duration: 1.6, stagger: 0.4, repeat: 1, ease: "power1.out" },
  17.15,
);
tl.fromTo(
  "#b4 .emerg-tags .tag",
  { opacity: 0.45, y: 14, scale: 0.92 },
  { opacity: 1, y: 0, scale: 1, duration: 0.36, stagger: 0.12, ease: "back.out(1.6)" },
  17.4,
);

/* ---------- Beat 05: Empat langkah saat mogok (20.550 - 30.450) ---------- */
intro("#b5 .kicker", 20.55);
intro("#b5 .headline", 20.59);
subIn("#b5 .subtitle", 20.55);
reveal("#b5 .step-1", 22.1);
reveal("#b5 .step-2", 23.8);
reveal("#b5 .step-3", 25.5);
reveal("#b5 .step-4", 27.2);

/* ---------- Beat 06: Jangan lakukan saat mengemudi (30.450 - 42.250) ---------- */
intro("#b6 .kicker", 30.45);
intro("#b6 .headline", 30.49);
subIn("#b6 .subtitle", 30.45);
reveal("#b6 .wc-1", 31.2);
reveal("#b6 .wc-2", 34.2);
reveal("#b6 .wc-3", 37.2);
tl.fromTo(
  "#b6 .wc-1 .slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2)" },
  31.42,
);
tl.fromTo(
  "#b6 .wc-2 .slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2)" },
  34.42,
);
tl.fromTo(
  "#b6 .wc-3 .slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2)" },
  37.42,
);

/* ---------- Beat 07: Mundur, putar balik, melawan arus (42.250 - 48.375) ---------- */
intro("#b7 .kicker", 42.25);
intro("#b7 .headline", 42.29);
subIn("#b7 .subtitle", 42.25);
reveal("#b7 .d1", 42.9);
reveal("#b7 .d2", 44.0);
reveal("#b7 .d3", 45.1);

/* ---------- Beat 08: Jangan menyalip lewat bahu jalan (48.375 - 52.500) ---------- */
intro("#b8 .kicker", 48.375);
intro("#b8 .headline", 48.415);
subIn("#b8 .subtitle", 48.375);
tl.fromTo(
  "#b8 .overtake-panel",
  { opacity: 0.78, y: 24 },
  { opacity: 1, y: 0, duration: 0.46 },
  48.47,
);
tl.fromTo("#b8 .tc-cyan", { y: 26 }, { y: 0, duration: 0.55, ease: "power3.out" }, 48.5);
tl.fromTo("#b8 .tc-ink", { y: -20 }, { y: 0, duration: 0.55, ease: "power3.out" }, 48.54);
tl.fromTo(
  "#b8 .tc-amber",
  { y: -78, opacity: 0 },
  { y: 0, opacity: 1, duration: 0.55, ease: "power3.out" },
  48.66,
);
tl.fromTo(
  "#b8 .road-slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.9)" },
  49.05,
);
tl.fromTo("#b8 .overtake-note", { opacity: 0.5, y: 12 }, { opacity: 1, y: 0, duration: 0.36 }, 49.12);
tl.to("#b8 .tc-amber", { y: 10, duration: 0.75, ease: "sine.inOut", yoyo: true, repeat: 1 }, 49.55);

/* ---------- Beat 09: Sampah & naik-turun penumpang (52.500 - 60.687) ---------- */
intro("#b9 .kicker", 52.5);
intro("#b9 .headline", 52.54);
subIn("#b9 .subtitle", 52.5);
reveal("#b9 .wc-1", 53.55);
reveal("#b9 .wc-2", 56.55);
tl.fromTo(
  "#b9 .wc-1 .slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2)" },
  53.77,
);
tl.fromTo(
  "#b9 .wc-2 .slash",
  { scale: 0, rotate: -30 },
  { scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2)" },
  56.77,
);

/* ---------- Beat 10: Gunakan rest area (60.687 - 63.312) ---------- */
intro("#b10 .kicker", 60.687);
intro("#b10 .headline", 60.727);
subIn("#b10 .subtitle", 60.687);
tl.fromTo("#b10 .rest-panel", { opacity: 0.78, y: 24 }, { opacity: 1, y: 0, duration: 0.46 }, 60.79);
tl.fromTo(
  "#b10 .rest-badge",
  { scale: 0.78, rotate: -10 },
  { scale: 1, rotate: 0, duration: 0.46, ease: "back.out(1.8)" },
  60.86,
);
tl.fromTo("#b10 .rest-title", { opacity: 0.7, y: 14 }, { opacity: 1, y: 0, duration: 0.4 }, 60.9);
tl.fromTo(
  "#b10 .rest-tile",
  { opacity: 0.35, y: 16, scale: 0.94 },
  { opacity: 1, y: 0, scale: 1, duration: 0.36, stagger: 0.11, ease: "back.out(1.6)" },
  60.98,
);

/* ---------- Beat 11: Patuhi rambu & petugas (63.312 - 67.687) ---------- */
intro("#b11 .kicker", 63.312);
intro("#b11 .headline", 63.352);
subIn("#b11 .subtitle", 63.312);
reveal("#b11 .tc-1", 63.82);
reveal("#b11 .tc-2", 65.42);

/* ---------- Beat 12: Pengguna yang dilarang masuk (67.687 - 75.100) ---------- */
intro("#b12 .kicker", 67.687);
intro("#b12 .headline", 67.727);
subIn("#b12 .subtitle", 67.687);
reveal("#b12 .uc-1", 68.4);
reveal("#b12 .uc-2", 69.6);
reveal("#b12 .uc-3", 70.8);
reveal("#b12 .ban-strip", 71.8, { duration: 0.42, ease: "back.out(1.3)" });

/* ---------- Beat 13: Utamakan keselamatan (75.100 - 80.140) ---------- */
intro("#b13 .kicker", 75.1);
intro("#b13 .headline", 75.14);
subIn("#b13 .subtitle", 75.1);
tl.fromTo("#b13 .safety-panel", { opacity: 0.78, y: 26 }, { opacity: 1, y: 0, duration: 0.5 }, 75.22);
tl.fromTo("#b13 .shield-wrap", { scale: 0.78 }, { scale: 1, duration: 0.58, ease: "back.out(1.6)" }, 75.28);
tl.fromTo(
  "#b13 .shield-ring",
  { scale: 0.55, opacity: 0.62 },
  { scale: 1.6, opacity: 0, duration: 1.7, stagger: 0.38, repeat: 1, ease: "power1.out" },
  75.32,
);
reveal("#b13 .safety-badge", 75.58);
tl.fromTo("#b13 .safety-sub", { opacity: 0.5, y: 12 }, { opacity: 1, y: 0, duration: 0.4 }, 75.74);
tl.fromTo("#b13 .safety-line", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power2.out" }, 75.8);

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0);

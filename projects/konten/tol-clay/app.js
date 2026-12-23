/* global gsap */
document.querySelectorAll("[data-clay]").forEach((el) => {
  const fn = window.CLAY[el.dataset.clay];
  if (fn) el.innerHTML = fn(el.dataset);
});

const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });

function intro(sel, at, vars = {}) {
  const { fromY = 20, fromOpacity = 0.75, duration = 0.44, ease = "back.out(1.4)", fromScale = 1 } = vars;
  tl.fromTo(
    sel,
    { opacity: fromOpacity, y: fromY, scale: fromScale },
    { opacity: 1, y: 0, scale: 1, duration, ease },
    at,
  );
}

function subIn(sel, at) {
  tl.fromTo(sel, { opacity: 0.75, y: 14, scale: 0.98 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "power2.out" }, at + 0.01);
}

function reveal(sel, at, vars = {}) {
  const { duration = 0.55, ease = "back.out(1.5)" } = vars;
  tl.to(sel, { opacity: 1, y: 0, scale: 1, duration, ease }, at);
}

function stageIn(sel, at, vars = {}) {
  const { y = 26, scale = 0.97, duration = 0.48 } = vars;
  tl.fromTo(
    sel,
    { opacity: 0.55, y, scale },
    { opacity: 1, y: 0, scale: 1, duration, ease: "back.out(1.25)" },
    at,
  );
}

function blink(sel, at, origin, scaleY = 0.12) {
  tl.to(sel, { scaleY, duration: 0.07, yoyo: true, repeat: 1, ease: "power1.inOut", svgOrigin: origin }, at);
}

function stamp(sel, at) {
  tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: 0.32, ease: "back.out(2)" }, at);
}

function spinCar(scope, at, { dur = 0.7, revs = 1, repeat = 0, ease = "none" } = {}) {
  tl.to(`${scope} .w-l`, { rotation: 360 * revs, duration: dur, ease, repeat, svgOrigin: "100 158" }, at);
  tl.to(`${scope} .w-r`, { rotation: 360 * revs, duration: dur, ease, repeat, svgOrigin: "260 158" }, at);
}

function spinTruck(scope, at, { dur = 0.7, revs = 1, repeat = 0 } = {}) {
  tl.to(`${scope} .w-l`, { rotation: 360 * revs, duration: dur, ease: "none", repeat, svgOrigin: "96 176" }, at);
  tl.to(`${scope} .w-r`, { rotation: 360 * revs, duration: dur, ease: "none", repeat, svgOrigin: "196 176" }, at);
  tl.to(`${scope} .w-f`, { rotation: 360 * revs, duration: dur, ease: "none", repeat, svgOrigin: "316 176" }, at);
}

function spinBike(scope, at, { dur = 0.6, revs = 1, repeat = 0 } = {}) {
  tl.to(`${scope} .w-l`, { rotation: 360 * revs, duration: dur, ease: "none", repeat, svgOrigin: "76 176" }, at);
  tl.to(`${scope} .w-r`, { rotation: 360 * revs, duration: dur, ease: "none", repeat, svgOrigin: "244 176" }, at);
}

/* Delayed cards/tiles start hidden and pop in as their phrase is spoken. */
gsap.set("[data-reveal]", { opacity: 0, y: 28, scale: 0.94 });

/* Initial SVG poses (gsap.set + tl.to keeps svgOrigin accurate; fromTo with svgOrigin drifts). */
gsap.set("#b9 .wc-2 .ch-arm-r", { rotation: -10, svgOrigin: "174 158" });
gsap.set("#b10 .rest-badge", { scale: 0.4, rotation: -70, svgOrigin: "70 72" });
gsap.set("#b11 .tc-2 .ch-arm-r", { rotation: -12, svgOrigin: "174 150" });
gsap.set("#b13 .b13-driver .ch-arm-r", { rotation: -14, svgOrigin: "173 158" });
gsap.set("#b13 .b13-officer .ch-arm-r", { rotation: -12, svgOrigin: "174 150" });

/* ---------- Background & progress (whole film, 80.14 s) ---------- */
tl.fromTo(".blob-a", { x: -22, y: -12, scale: 0.96 }, { x: 38, y: 34, scale: 1.08, duration: 80.14, ease: "sine.inOut" }, 0);
tl.fromTo(".blob-b", { x: 24, y: 16, scale: 1.04 }, { x: -32, y: -36, scale: 0.94, duration: 80.14, ease: "sine.inOut" }, 0);
tl.fromTo(".blob-c", { x: -24, y: 30, scale: 1 }, { x: 28, y: -24, scale: 1.06, duration: 80.14, ease: "sine.inOut" }, 0);
tl.fromTo(".blob-d", { x: 16, y: 12, scale: 0.94 }, { x: -20, y: -18, scale: 1.06, duration: 80.14, ease: "sine.inOut" }, 0);
tl.to(".dot-1", { y: 16, duration: 3.1, repeat: 24, yoyo: true, ease: "sine.inOut" }, 0);
tl.to(".dot-2", { x: -12, y: 10, duration: 2.7, repeat: 24, yoyo: true, ease: "sine.inOut" }, 0);
tl.to(".dot-3", { y: -14, duration: 3.4, repeat: 22, yoyo: true, ease: "sine.inOut" }, 0);
tl.to(".dot-4", { x: 10, y: -10, duration: 2.9, repeat: 24, yoyo: true, ease: "sine.inOut" }, 0);
tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: 80.1, ease: "none" }, 0);

/* ---------- Beat 01: Jalan tol mempercepat perjalanan (0 - 4.1) ---------- */
intro("#b1 .kicker", 0, { fromY: 14, duration: 0.34 });
intro("#b1 .headline", 0.03, { fromY: 22, duration: 0.46 });
subIn("#b1 .subtitle", 0);
stageIn("#b1 .stage", 0.06, { duration: 0.5 });
tl.fromTo("#b1 .b1-pill", { scale: 0.5, rotation: -8, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: 0.42, ease: "back.out(2)" }, 0.24);
tl.fromTo("#b1 .b1-sun", { scale: 0.4, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.9)" }, 0.08);
tl.fromTo("#b1 .b1-cloud1", { x: -12 }, { x: 12, duration: 4.1, ease: "sine.inOut" }, 0);
tl.fromTo("#b1 .b1-cloud2", { x: 10, y: 0 }, { x: -12, y: 6, duration: 4.1, ease: "sine.inOut" }, 0);
tl.fromTo("#b1 .b1-car", { x: -80, y: 8, opacity: 0.35, rotation: -2 }, { x: 0, y: 0, opacity: 1, rotation: 0, duration: 0.58, ease: "power3.out" }, 0.14);
tl.to("#b1 .b1-car", { y: -6, duration: 0.24, repeat: 5, yoyo: true, ease: "sine.inOut" }, 0.88);
spinCar("#b1", 0.18, { dur: 0.55, revs: 1, repeat: 3 });
tl.fromTo("#b1 .p1", { x: 14, scale: 0.4, opacity: 0 }, { x: -28, scale: 1, opacity: 0.9, duration: 0.7, repeat: 2, repeatDelay: 0.05, ease: "power1.out" }, 0.4);
tl.fromTo("#b1 .p2", { x: 12, scale: 0.35, opacity: 0 }, { x: -24, scale: 1, opacity: 0.85, duration: 0.62, repeat: 2, repeatDelay: 0.12, ease: "power1.out" }, 0.52);
tl.fromTo("#b1 .p3", { x: 10, scale: 0.3, opacity: 0 }, { x: -20, scale: 1, opacity: 0.8, duration: 0.55, repeat: 2, repeatDelay: 0.2, ease: "power1.out" }, 0.63);

/* ---------- Beat 02: Pelanggaran kecil bisa fatal (4.1 - 8.975) ---------- */
intro("#b2 .kicker", 4.1, { fromY: 14, duration: 0.34 });
intro("#b2 .headline", 4.13, { fromY: 22, duration: 0.46 });
subIn("#b2 .subtitle", 4.09);
stageIn("#b2 .stage", 4.15);
tl.fromTo("#b2 .b2-ring", { scale: 0.72, opacity: 0.75 }, { scale: 1.56, opacity: 0, duration: 1.5, ease: "power1.out", stagger: 0.38, repeat: 1 }, 4.32);
tl.fromTo("#b2 .b2-tri", { scale: 0.3, y: 18, rotation: -14, opacity: 0 }, { scale: 1, y: 0, rotation: 0, opacity: 1, duration: 0.6, ease: "back.out(1.9)" }, 4.26);
tl.to("#b2 .b2-tri", { rotation: -5, duration: 0.34, repeat: 5, yoyo: true, ease: "sine.inOut" }, 5.0);
tl.fromTo("#b2 .b2-driver", { x: 88, opacity: 0, y: 6 }, { x: 0, opacity: 1, y: 0, duration: 0.52, ease: "back.out(1.35)" }, 4.4);
tl.to("#b2 .b2-driver", { x: -3, duration: 0.08, repeat: 19, yoyo: true, ease: "sine.inOut" }, 5.08);
tl.to("#b2 .b2-driver .ch-head", { rotation: -4, duration: 0.45, repeat: 5, yoyo: true, ease: "sine.inOut", svgOrigin: "110 140" }, 5.1);
blink("#b2 .b2-driver .ch-eyes", 5.55, "110 88");
blink("#b2 .b2-driver .ch-eyes", 6.7, "110 88");
blink("#b2 .b2-driver .ch-eyes", 7.9, "110 88");
tl.fromTo("#b2 .b2-cone", { y: 34, scale: 0.7, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.5, ease: "back.out(1.8)" }, 4.54);
tl.to("#b2 .b2-cone", { y: -12, duration: 0.26, repeat: 5, yoyo: true, ease: "sine.inOut" }, 5.14);
tl.fromTo("#b2 .mini-chip", { y: 26, opacity: 0, scale: 0.85 }, { y: 0, opacity: 1, scale: 1, duration: 0.4, stagger: 0.11, ease: "back.out(1.6)" }, 4.62);

/* ---------- Beat 03: Jangan parkir di bahu jalan (8.975 - 16.9) ---------- */
intro("#b3 .kicker", 8.975, { fromY: 14, duration: 0.34 });
intro("#b3 .headline", 9.005, { fromY: 22, duration: 0.46 });
subIn("#b3 .subtitle", 8.97);
stageIn("#b3 .stage", 9.05);
tl.fromTo("#b3 .b3-label", { x: -18, opacity: 0 }, { x: 0, opacity: 1, duration: 0.38, ease: "back.out(1.6)" }, 9.16);
tl.fromTo("#b3 .b3-signp", { scale: 2.1, rotation: -16, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: 0.46, ease: "back.out(1.6)" }, 9.1);
tl.to("#b3 .b3-signp", { rotation: -4, duration: 0.9, repeat: 9, yoyo: true, ease: "sine.inOut" }, 10.0);
tl.fromTo("#b3 .ex1", { x: 56, opacity: 0, scale: 0.92 }, { x: 0, opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.5)" }, 9.7);
tl.fromTo("#b3 .ex2", { x: 56, opacity: 0, scale: 0.92 }, { x: 0, opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.5)" }, 9.88);
stamp("#b3 .ex1 .no-stamp i", 10.1);
stamp("#b3 .ex2 .no-stamp i", 10.28);
tl.fromTo("#b3 .b3-car", { x: 98, y: 26, rotation: 4, opacity: 0.35 }, { x: 0, y: 0, rotation: 0, opacity: 1, duration: 0.62, ease: "back.out(1.35)" }, 9.06);
tl.to("#b3 .b3-car", { y: 2, duration: 0.14, repeat: 22, yoyo: true, ease: "sine.inOut" }, 9.95);
tl.to("#b3 .b3-car", { rotation: -1.6, duration: 0.9, repeat: 7, yoyo: true, ease: "sine.inOut" }, 10.1);
tl.to("#b3 .ex1 .no-stamp", { scale: 1.12, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 10.43);
tl.to("#b3 .ex2 .no-stamp", { scale: 1.12, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 10.61);

/* ---------- Beat 04: Bahu jalan hanya untuk darurat (16.9 - 20.55) ---------- */
intro("#b4 .kicker", 16.9, { fromY: 14, duration: 0.34 });
intro("#b4 .headline", 16.93, { fromY: 22, duration: 0.44 });
subIn("#b4 .subtitle", 16.89);
stageIn("#b4 .stage", 16.96);
tl.fromTo("#b4 .b4-ring", { scale: 0.72, opacity: 0.72 }, { scale: 1.56, opacity: 0, duration: 1.4, ease: "power1.out", stagger: 0.3, repeat: 1 }, 17.22);
tl.fromTo("#b4 .b4-tri", { scale: 0.35, y: 18, rotation: -10, opacity: 0 }, { scale: 1, y: 0, rotation: 0, opacity: 1, duration: 0.55, ease: "back.out(1.9)" }, 17.08);
tl.to("#b4 .b4-tri", { rotation: 5, duration: 0.36, repeat: 5, yoyo: true, ease: "sine.inOut" }, 17.88);
tl.fromTo("#b4 .b4-car", { x: 140, y: 12, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power3.out" }, 17.04);
tl.to("#b4 .b4-car", { y: -5, duration: 0.2, repeat: 5, yoyo: true, ease: "sine.inOut" }, 17.66);
tl.fromTo("#b4 .hg-l", { opacity: 0.15, scale: 0.8 }, { opacity: 1, scale: 1.12, duration: 0.26, repeat: 5, yoyo: true, ease: "sine.inOut" }, 17.3);
tl.fromTo("#b4 .hg-r", { opacity: 0.15, scale: 0.8 }, { opacity: 1, scale: 1.12, duration: 0.26, repeat: 5, yoyo: true, ease: "sine.inOut" }, 17.56);
tl.fromTo("#b4 .mini-chip", { y: 24, opacity: 0, scale: 0.86 }, { y: 0, opacity: 1, scale: 1, duration: 0.36, stagger: 0.1, ease: "back.out(1.6)" }, 17.36);

/* ---------- Beat 05: Empat langkah saat mogok (20.55 - 30.45) ---------- */
intro("#b5 .kicker", 20.55, { fromY: 14, duration: 0.34 });
intro("#b5 .headline", 20.58, { fromY: 22, duration: 0.46 });
subIn("#b5 .subtitle", 20.54);
stageIn("#b5 .stage", 20.63);
reveal("#b5 .step-1", 22.1);
reveal("#b5 .step-2", 23.8);
reveal("#b5 .step-3", 25.5);
reveal("#b5 .step-4", 27.2);
tl.to("#b5 .step-1 .slot", { scale: 1.12, rotation: 4, duration: 0.3, repeat: 6, yoyo: true, ease: "sine.inOut" }, 22.7);
tl.to("#b5 .step-2 .slot", { rotation: 6, duration: 0.3, repeat: 6, yoyo: true, ease: "sine.inOut" }, 24.42);
tl.to("#b5 .step-3 .slot", { y: -8, duration: 0.3, repeat: 5, yoyo: true, ease: "sine.inOut" }, 26.12);
tl.to("#b5 .step-4 .slot", { rotation: 5, duration: 0.1, repeat: 15, yoyo: true, ease: "sine.inOut", transformOrigin: "50% 55%" }, 27.78);
tl.fromTo("#b5 .step-4 .phone-wave", { opacity: 0.35 }, { opacity: 1, duration: 0.32, repeat: 6, yoyo: true, ease: "sine.inOut" }, 27.9);

/* ---------- Beat 06: Jangan lakukan saat mengemudi (30.45 - 42.25) ---------- */
intro("#b6 .kicker", 30.45, { fromY: 14, duration: 0.34 });
intro("#b6 .headline", 30.48, { fromY: 22, duration: 0.46 });
subIn("#b6 .subtitle", 30.44);
reveal("#b6 .wc-1", 31.2);
reveal("#b6 .wc-2", 34.2);
reveal("#b6 .wc-3", 37.2);
stamp("#b6 .wc-1 .no-stamp i", 31.42);
stamp("#b6 .wc-2 .no-stamp i", 34.42);
stamp("#b6 .wc-3 .no-stamp i", 37.42);
tl.to("#b6 .wc-1 .no-stamp", { scale: 1.14, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 31.72);
tl.to("#b6 .wc-2 .no-stamp", { scale: 1.14, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 34.72);
tl.to("#b6 .wc-3 .no-stamp", { scale: 1.14, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 37.72);
tl.to("#b6 .wc-1 .slot", { rotation: 8, duration: 0.38, repeat: 10, yoyo: true, ease: "sine.inOut" }, 31.9);
tl.to("#b6 .wc-2 .slot", { rotation: 5, duration: 0.09, repeat: 21, yoyo: true, ease: "sine.inOut", transformOrigin: "50% 55%" }, 34.75);
tl.fromTo("#b6 .wc-2 .phone-wave", { opacity: 0.35 }, { opacity: 1, duration: 0.3, repeat: 10, yoyo: true, ease: "sine.inOut" }, 34.78);
tl.to("#b6 .wc-3 .slot", { rotation: 7, duration: 0.32, repeat: 10, yoyo: true, ease: "sine.inOut" }, 37.8);

/* ---------- Beat 07: Mundur, putar balik, melawan arus (42.25 - 48.375) ---------- */
intro("#b7 .kicker", 42.25, { fromY: 14, duration: 0.34 });
intro("#b7 .headline", 42.28, { fromY: 22, duration: 0.46 });
subIn("#b7 .subtitle", 42.24);
stageIn("#b7 .stage", 42.33);
reveal("#b7 .d1", 42.9);
reveal("#b7 .d2", 44.0);
reveal("#b7 .d3", 45.1);
tl.to("#b7 .d1 .slot", { rotation: -7, duration: 0.42, repeat: 6, yoyo: true, ease: "sine.inOut" }, 43.38);
tl.to("#b7 .d2 .slot", { x: -7, duration: 0.38, repeat: 6, yoyo: true, ease: "sine.inOut" }, 44.48);
tl.to("#b7 .d3 .slot", { x: 8, duration: 0.32, repeat: 7, yoyo: true, ease: "sine.inOut" }, 45.58);

/* ---------- Beat 08: Jangan menyalip lewat bahu jalan (48.375 - 52.5) ---------- */
intro("#b8 .kicker", 48.375, { fromY: 14, duration: 0.32 });
intro("#b8 .headline", 48.405, { fromY: 22, duration: 0.44 });
subIn("#b8 .subtitle", 48.37);
stageIn("#b8 .stage", 48.44, { duration: 0.44 });
tl.fromTo("#b8 .b8-sun", { scale: 0.4, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, 48.5);
tl.fromTo("#b8 .b8-cloud1", { x: -10 }, { x: 10, duration: 4.1, ease: "sine.inOut" }, 48.4);
tl.fromTo("#b8 .b8-cloud2", { x: 8 }, { x: -10, duration: 4.1, ease: "sine.inOut" }, 48.4);
tl.fromTo("#b8 .road-label", { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.3, stagger: 0.08, ease: "power2.out" }, 48.58);
tl.fromTo("#b8 .b8-teal", { x: 210, opacity: 0 }, { x: 0, opacity: 1, duration: 0.55, ease: "power3.out" }, 48.5);
tl.to("#b8 .b8-teal", { x: 18, duration: 2.9, ease: "none" }, 49.12);
spinCar("#b8 .b8-teal", 48.52, { dur: 0.55, revs: 1 });
spinCar("#b8 .b8-teal", 49.12, { dur: 0.8, revs: 1, repeat: 2 });
tl.fromTo("#b8 .b8-amber", { x: -56, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "power2.out" }, 48.55);
tl.to("#b8 .b8-amber", { x: 42, y: 328, rotation: 5, duration: 0.5, ease: "power2.inOut" }, 48.98);
tl.to("#b8 .b8-amber", { x: 222, rotation: 0, duration: 1.12, ease: "power1.out" }, 49.48);
spinCar("#b8 .b8-amber", 48.98, { dur: 0.5, revs: 1, ease: "power2.inOut" });
spinCar("#b8 .b8-amber", 49.48, { dur: 1.12, revs: 2, ease: "power1.out" });
tl.fromTo("#b8 .b8-note", { y: 18, opacity: 0, scale: 0.9 }, { y: 0, opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.7)" }, 49.08);
tl.fromTo("#b8 .note-x", { rotation: -30, scale: 0.4 }, { rotation: 0, scale: 1, duration: 0.32, ease: "back.out(2)" }, 49.22);
tl.fromTo("#b8 .b8-barrier", { x: 80, y: 8, opacity: 0, scale: 0.8 }, { x: 0, y: 0, opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.7)" }, 49.85);
tl.to("#b8 .b8-amber", { rotation: -4, duration: 0.07, repeat: 5, yoyo: true, ease: "sine.inOut" }, 50.64);
tl.to("#b8 .b8-amber", { y: "+=3", duration: 0.16, repeat: 5, yoyo: true, ease: "sine.inOut" }, 51.1);

/* ---------- Beat 09: Sampah & naik-turun penumpang (52.5 - 60.687) ---------- */
intro("#b9 .kicker", 52.5, { fromY: 14, duration: 0.34 });
intro("#b9 .headline", 52.53, { fromY: 22, duration: 0.46 });
subIn("#b9 .subtitle", 52.49);
stageIn("#b9 .stage", 52.56);
reveal("#b9 .wc-1", 53.55);
reveal("#b9 .wc-2", 56.55);
stamp("#b9 .wc-1 .no-stamp i", 53.77);
stamp("#b9 .wc-2 .no-stamp i", 56.77);
tl.to("#b9 .wc-1 .no-stamp", { scale: 1.14, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 54.07);
tl.to("#b9 .wc-2 .no-stamp", { scale: 1.14, duration: 0.16, yoyo: true, repeat: 1, ease: "sine.inOut" }, 57.07);
tl.fromTo("#b9 .wc-1 .paper-ball", { x: 6, y: -10, rotation: -18 }, { x: -16, y: -46, rotation: 30, duration: 0.55, yoyo: true, repeat: 6, ease: "sine.inOut" }, 54.08);
tl.to("#b9 .wc-1 .bin-body", { rotation: 3, duration: 0.5, yoyo: true, repeat: 8, ease: "sine.inOut", svgOrigin: "106 236" }, 54.18);
tl.to("#b9 .wc-2 .slot", { y: -5, duration: 0.28, yoyo: true, repeat: 8, ease: "sine.inOut" }, 57.08);
tl.to("#b9 .wc-2 .ch-arm-r", { rotation: 14, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut", svgOrigin: "174 158" }, 57.05);
tl.to("#b9 .wc-2 .ch-head", { rotation: 4, duration: 0.5, yoyo: true, repeat: 4, ease: "sine.inOut", svgOrigin: "110 140" }, 57.2);
blink("#b9 .wc-2 .ch-eyes", 57.0, "110 92");
blink("#b9 .wc-2 .ch-eyes", 58.65, "110 92");

/* ---------- Beat 10: Gunakan rest area (60.687 - 63.312) ---------- */
intro("#b10 .kicker", 60.687, { fromY: 14, duration: 0.3 });
intro("#b10 .headline", 60.72, { fromY: 22, duration: 0.42 });
subIn("#b10 .subtitle", 60.68);
stageIn("#b10 .stage", 60.74, { duration: 0.42 });
tl.fromTo("#b10 .b10-cloud1", { x: -8 }, { x: 10, duration: 2.6, ease: "sine.inOut" }, 60.7);
tl.fromTo("#b10 .b10-cloud2", { x: 8 }, { x: -8, duration: 2.6, ease: "sine.inOut" }, 60.7);
tl.fromTo("#b10 .b10-house", { y: 30, scale: 0.92, opacity: 0.5 }, { y: 0, scale: 1, opacity: 1, duration: 0.5, ease: "back.out(1.35)" }, 60.78);
tl.to("#b10 .rest-badge", { scale: 1, rotation: 0, duration: 0.55, ease: "back.out(2)", svgOrigin: "70 72" }, 60.95);
tl.to("#b10 .rest-tree", { rotation: 3, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut", svgOrigin: "440 270" }, 61.0);
tl.fromTo("#b10 .b10-car", { x: 190, opacity: 0 }, { x: 0, opacity: 1, duration: 0.58, ease: "power3.out" }, 60.98);
tl.to("#b10 .b10-car", { y: -5, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, 61.62);
spinCar("#b10", 61.0, { dur: 0.52, revs: 1, repeat: 1 });
tl.fromTo("#b10 .rest-tile", { y: 30, opacity: 0, scale: 0.86 }, { y: 0, opacity: 1, scale: 1, duration: 0.38, stagger: 0.1, ease: "back.out(1.6)" }, 61.02);

/* ---------- Beat 11: Patuhi rambu & petugas (63.312 - 67.687) ---------- */
intro("#b11 .kicker", 63.312, { fromY: 14, duration: 0.34 });
intro("#b11 .headline", 63.345, { fromY: 22, duration: 0.46 });
subIn("#b11 .subtitle", 63.3);
stageIn("#b11 .stage", 63.38);
reveal("#b11 .tc-1", 63.82);
reveal("#b11 .tc-2", 65.42);
tl.to("#b11 .tc-1 .slot", { rotation: -6, duration: 0.4, repeat: 6, yoyo: true, ease: "sine.inOut" }, 64.35);
tl.to("#b11 .tc-2 .ch-arm-r", { rotation: 12, duration: 0.34, yoyo: true, repeat: 7, ease: "sine.inOut", svgOrigin: "174 150" }, 65.92);
tl.to("#b11 .tc-2 .slot", { y: -4, duration: 0.28, repeat: 5, yoyo: true, ease: "sine.inOut" }, 65.95);
blink("#b11 .tc-2 .ch-eyes", 66.2, "110 92");
blink("#b11 .tc-2 .ch-eyes", 67.05, "110 92");

/* ---------- Beat 12: Pengguna yang dilarang masuk (67.687 - 75.1) ---------- */
intro("#b12 .kicker", 67.687, { fromY: 14, duration: 0.32 });
intro("#b12 .headline", 67.72, { fromY: 20, duration: 0.44 });
subIn("#b12 .subtitle", 67.68);
stageIn("#b12 .stage", 67.76, { duration: 0.45 });
reveal("#b12 .uc-1", 68.4);
reveal("#b12 .uc-2", 69.6);
reveal("#b12 .uc-3", 70.8);
stamp("#b12 .uc-1 .user-stamp i", 68.62);
stamp("#b12 .uc-2 .user-stamp i", 69.82);
stamp("#b12 .uc-3 .user-stamp i", 71.02);
tl.to("#b12 .uc-1 .leg-l", { rotation: 14, duration: 0.28, yoyo: true, repeat: 9, ease: "sine.inOut", svgOrigin: "78 178" }, 68.85);
tl.to("#b12 .uc-1 .leg-r", { rotation: -14, duration: 0.28, yoyo: true, repeat: 9, ease: "sine.inOut", svgOrigin: "112 178" }, 68.99);
tl.to("#b12 .uc-1 .slot", { y: -3, duration: 0.28, yoyo: true, repeat: 9, ease: "sine.inOut" }, 68.85);
spinBike("#b12 .uc-2", 69.82, { dur: 0.5, revs: 1, repeat: 4 });
tl.to("#b12 .uc-2 .slot", { rotation: -2, duration: 0.38, yoyo: true, repeat: 6, ease: "sine.inOut" }, 69.9);
blink("#b12 .uc-2 .ch-eyes", 70.55, "185 68");
spinTruck("#b12 .uc-3", 71.02, { dur: 0.55, revs: 1, repeat: 3 });
tl.to("#b12 .uc-3 .slot", { y: -4, duration: 0.22, yoyo: true, repeat: 7, ease: "sine.inOut" }, 71.12);
reveal("#b12 .ban-strip", 71.8, { duration: 0.46, ease: "back.out(1.4)" });
tl.to("#b12 .ban-strip", { scale: 1.035, duration: 0.22, yoyo: true, repeat: 3, ease: "sine.inOut" }, 72.5);

/* ---------- Beat 13: Utamakan keselamatan (75.1 - 80.14) ---------- */
intro("#b13 .kicker", 75.1, { fromY: 14, duration: 0.32 });
intro("#b13 .headline", 75.13, { fromY: 22, duration: 0.46 });
subIn("#b13 .subtitle", 75.09);
stageIn("#b13 .stage", 75.18, { duration: 0.48 });
tl.fromTo("#b13 .b13-cloud1", { x: -8 }, { x: 10, duration: 5, ease: "sine.inOut" }, 75.1);
tl.fromTo("#b13 .b13-cloud2", { x: 8 }, { x: -10, duration: 5, ease: "sine.inOut" }, 75.1);
tl.fromTo("#b13 .b13-ring", { scale: 0.55, opacity: 0.85 }, { scale: 1.62, opacity: 0, duration: 1.5, ease: "power1.out", stagger: 0.3, repeat: 1 }, 75.36);
tl.fromTo("#b13 .b13-shield", { scale: 0.42, y: 18, rotation: -8, opacity: 0 }, { scale: 1, y: 0, rotation: 0, opacity: 1, duration: 0.66, ease: "back.out(1.8)" }, 75.3);
tl.to("#b13 .b13-shield", { y: -6, duration: 0.34, repeat: 9, yoyo: true, ease: "sine.inOut" }, 76.05);
tl.to("#b13 .shield-body", { rotation: -2, duration: 0.7, repeat: 3, yoyo: true, ease: "sine.inOut", svgOrigin: "115 200" }, 75.95);
blink("#b13 .b13-shield .ch-eyes", 76.45, "115 106");
blink("#b13 .b13-shield .ch-eyes", 77.4, "115 106");
blink("#b13 .b13-shield .ch-eyes", 78.5, "115 106");
blink("#b13 .b13-shield .ch-eyes", 79.3, "115 106");
tl.fromTo("#b13 .b13-spark.s1", { rotation: -16, scale: 0.8 }, { rotation: 16, scale: 1.12, duration: 0.5, yoyo: true, repeat: 7, ease: "sine.inOut" }, 75.6);
tl.fromTo("#b13 .b13-spark.s2", { rotation: 14, scale: 0.85 }, { rotation: -14, scale: 1.1, duration: 0.46, yoyo: true, repeat: 8, ease: "sine.inOut" }, 75.72);
tl.fromTo("#b13 .b13-heart", { y: 8, opacity: 0.35, scale: 0.9 }, { y: -12, opacity: 1, scale: 1.05, duration: 0.46, yoyo: true, repeat: 5, ease: "sine.inOut", stagger: 0.12 }, 75.85);
reveal("#b13 .safety-badge", 75.62, { duration: 0.5, ease: "back.out(1.7)" });
tl.to("#b13 .safety-badge", { scale: 1.05, duration: 0.24, yoyo: true, repeat: 3, ease: "sine.inOut" }, 76.55);
tl.fromTo("#b13 .safety-sub", { opacity: 0.35, y: 12 }, { opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }, 75.82);
tl.fromTo("#b13 .safety-line", { scaleX: 0 }, { scaleX: 1, duration: 0.55, ease: "power2.out" }, 75.9);
tl.fromTo("#b13 .b13-driver", { x: -84, opacity: 0 }, { x: 0, opacity: 1, duration: 0.55, ease: "back.out(1.35)" }, 75.5);
tl.to("#b13 .b13-driver .ch-arm-r", { rotation: 12, duration: 0.34, yoyo: true, repeat: 7, ease: "sine.inOut", svgOrigin: "173 158" }, 76.12);
tl.to("#b13 .b13-driver", { y: -3, duration: 0.3, repeat: 5, yoyo: true, ease: "sine.inOut" }, 76.1);
blink("#b13 .b13-driver .ch-eyes", 76.9, "110 88");
blink("#b13 .b13-driver .ch-eyes", 78.2, "110 88");
blink("#b13 .b13-driver .ch-eyes", 79.25, "110 88");
tl.fromTo("#b13 .b13-officer", { x: 84, opacity: 0 }, { x: 0, opacity: 1, duration: 0.55, ease: "back.out(1.35)" }, 75.58);
tl.to("#b13 .b13-officer .ch-arm-r", { rotation: 12, duration: 0.36, yoyo: true, repeat: 7, ease: "sine.inOut", svgOrigin: "174 150" }, 76.2);
tl.to("#b13 .b13-officer", { y: -3, duration: 0.3, repeat: 5, yoyo: true, ease: "sine.inOut" }, 76.2);
blink("#b13 .b13-officer .ch-eyes", 77.0, "110 92");
blink("#b13 .b13-officer .ch-eyes", 78.3, "110 92");
blink("#b13 .b13-officer .ch-eyes", 79.3, "110 92");

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0);

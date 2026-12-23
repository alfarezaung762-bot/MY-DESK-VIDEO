import { createScene } from "./scene.js";
import { createMotion } from "./kit/dom/motion.js";

const DURATION = 10; // samakan dengan data-duration di index.html
const tl = window.gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });
const $ = (s) => document.querySelector(s);

// tunggu font sebelum tekstur 3D digambar
try {
  await Promise.all([document.fonts.load("700 48px Fredoka"), document.fonts.load("800 24px Nunito")]);
  await document.fonts.ready;
} catch (_e) {}

const scene3d = createScene($("#gl"));
const { H, pop, captions } = createMotion({ tl, world: $("#world") });

pop(H($("#world"), "Judul <em>besar</em>", 56, { size: 60 }), 0.2, 4.8);

const clock = { t: 0 };
tl.to(clock, { t: DURATION, duration: DURATION, ease: "none", onUpdate: () => scene3d.draw(clock.t) }, 0);

captions($("#captions"), [
  [0.2, 4.6, "Baris narasi pertama."],
  [5.0, 9.8, "Baris narasi <b>kedua</b>."],
]);

tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);
tl.set({}, {}, DURATION);
window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);
scene3d.draw(0);

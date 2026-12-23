import * as THREE from "three";
import { makeSkyTexture, makeGlowTexture, clamp } from "./lib.js";
import { initShared } from "./vehicles.js";
import { buildHighwayBase } from "./env.js";
import { makeBeat01, makeBeat02, makeBeat03, makeBeat04 } from "./beats-a.js";
import { makeBeat05, makeBeat06 } from "./beats-b.js";
import { makeBeat07, makeBeat08 } from "./beats-c.js";
import { makeBeat09, makeBeat10 } from "./beats-d.js";
import { makeBeat11, makeBeat12 } from "./beats-e.js";
import { makeBeat13 } from "./beats-f.js";

/* ============================================================
   Larangan di Jalan Tol — 3D WebGL film (13 beats, 80.14 s)
   Deterministic Three.js world driven by the GSAP master timeline.
   HyperFrames seeks the timeline frame-by-frame; the WebGL canvas
   is redrawn synchronously inside the timeline update.
   ============================================================ */

const DURATION = 80.14;
const W = 720, H = 1280;

/* fonts for canvas sign textures */
try {
  await Promise.all([
    document.fonts.load("700 80px Fredoka"),
    document.fonts.load("800 48px Nunito"),
    document.fonts.load("600 30px Fredoka"),
  ]);
  await document.fonts.ready;
} catch (_e) { /* fall back to system fonts */ }

/* ---------- renderer ---------- */
const canvas = document.getElementById("gl");
const renderer = new THREE.WebGLRenderer({
  canvas,
  antialias: true,
  alpha: false,
  powerPreference: "high-performance",
  preserveDrawingBuffer: true,
});
renderer.setPixelRatio(1.5);
renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.12;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(46, W / H, 0.1, 560);

/* ---------- sky, fog, shared helpers ---------- */
const glowTex = makeGlowTexture();
const skyTex = makeSkyTexture();
scene.background = skyTex;
scene.environment = skyTex;
scene.backgroundIntensity = 1.0;
scene.environmentIntensity = 0.62;
scene.fog = new THREE.Fog(0x4c5688, 68, 240);

initShared(glowTex);

/* ---------- lights ---------- */
const hemi = new THREE.HemisphereLight(0x8fb4ff, 0x2b2638, 1.0);
scene.add(hemi);

const sun = new THREE.DirectionalLight(0xffc78a, 2.5);
sun.position.set(-25, 25, 21);
sun.target.position.set(5, 0, -7);
scene.add(sun.target);
sun.castShadow = true;
sun.shadow.mapSize.set(1024, 1024);
sun.shadow.camera.left = -24;
sun.shadow.camera.right = 24;
sun.shadow.camera.top = 24;
sun.shadow.camera.bottom = -24;
sun.shadow.camera.near = 2;
sun.shadow.camera.far = 95;
sun.shadow.bias = -0.0006;
sun.shadow.normalBias = 0.045;
scene.add(sun);

const fill = new THREE.DirectionalLight(0x7ea6ff, 0.65);
fill.position.set(16, 14, -26);
scene.add(fill);

/* ---------- shared highway base (one world for all beats) ---------- */
const base = buildHighwayBase();
scene.add(base.group);

/* ---------- beats ---------- */
const beats = [
  makeBeat01(), makeBeat02(), makeBeat03(), makeBeat04(),
  makeBeat05(), makeBeat06(), makeBeat07(), makeBeat08(),
  makeBeat09(), makeBeat10(), makeBeat11(), makeBeat12(),
  makeBeat13(),
];
for (const b of beats) {
  b.group.visible = false;
  scene.add(b.group);
}

let activeBeat = null;
let activeHide = "";
function showBeat(b) {
  const key = b ? b.id + "|" + (b.hideBase || []).join(",") : "";
  if (activeBeat === b && activeHide === key) return;
  if (activeBeat && activeBeat !== b) activeBeat.group.visible = false;
  activeBeat = b;
  activeHide = key;
  if (!b) return;
  b.group.visible = true;
  const hide = new Set(b.hideBase || []);
  for (const [k, obj] of Object.entries(base.parts)) obj.visible = !hide.has(k);
}

/* ============================================================
   PER-FRAME UPDATE + RENDER (driven by timeline time)
   ============================================================ */
function drawFrame(t) {
  t = clamp(t, 0, DURATION);
  let b = beats[beats.length - 1];
  for (const it of beats) {
    if (t >= it.start && t < it.end) { b = it; break; }
  }
  showBeat(b);
  const lt = t - b.start;
  b.update(lt);
  b.camera(lt, camera);
  sun.target.position.set(camera.position.x * 0.45 + 2.5, 0, camera.position.z * 0.35 - 5.5);
  sun.position.set(sun.target.position.x - 25, 25, sun.target.position.z + 21);
  renderer.render(scene, camera);
}

/* ============================================================
   GSAP MASTER TIMELINE — UI overlay + WebGL clock
   ============================================================ */
gsap.registerPlugin();
const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });

const UI_BEATS = [
  { id: "b1", s: 0, e: 4.1, hl: { a: [1.75] } },
  { id: "b2", s: 4.1, e: 8.975, hl: { r: [2.6] } },
  { id: "b3", s: 8.975, e: 16.9, hl: { r: [1.66], a: [4.76] } },
  { id: "b4", s: 16.9, e: 20.55, hl: { r: [1.0] } },
  { id: "b5", s: 20.55, e: 30.45, hl: { a: [1.3] } },
  { id: "b6", s: 30.45, e: 42.25, hl: { r: [0.95, 6.9] } },
  { id: "b7", s: 42.25, e: 48.375, hl: { r: [0.8] } },
  { id: "b8", s: 48.375, e: 52.5, hl: { r: [0.7] } },
  { id: "b9", s: 52.5, e: 60.687, hl: { r: [1.35, 4.35] } },
  { id: "b10", s: 60.687, e: 63.312, hl: { t: [0.85] } },
  { id: "b11", s: 63.312, e: 67.687, hl: { a: [1.1] } },
  { id: "b12", s: 67.687, e: 75.1, hl: { r: [4.4] } },
  { id: "b13", s: 75.1, e: 80.14, hl: { t: [0.35] } },
];

const HL_COLOR = { r: "#e8503f", a: "#d98500", t: "#0f9b83" };

for (const u of UI_BEATS) {
  const sel = "#" + u.id;
  const beatEl = document.getElementById(u.id);
  tl.fromTo(`${sel} .hud`, { y: -26, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5 }, u.s + 0.02);
  tl.fromTo(`${sel} .kicker`, { y: 18, opacity: 0, scale: 0.88 }, { y: 0, opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.7)" }, u.s + 0.05);
  tl.fromTo(`${sel} .headline`, { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5 }, u.s + 0.09);
  tl.fromTo(`${sel} .subtitle`, { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45 }, u.s + 0.06);
  for (const cls of ["r", "a", "t"]) {
    const list = u.hl[cls] || [];
    const spans = beatEl.querySelectorAll(".subtitle ." + cls);
    spans.forEach((sp, i) => {
      const t = list[Math.min(i, list.length - 1)];
      tl.fromTo(sp, { color: "#4a3329" }, { color: HL_COLOR[cls], opacity: 1, duration: 0.18, ease: "power1.out" }, u.s + t);
    });
  }
}

// progress bar
tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);

// WebGL clock — redraws synchronously on every timeline seek
const clock = { t: 0 };
tl.to(clock, {
  t: DURATION,
  duration: DURATION,
  ease: "none",
  onUpdate: () => drawFrame(clock.t),
}, 0);

window.__timelines = window.__timelines || {};
window.__timelines["main"] = tl;
tl.seek(0, true);
drawFrame(0);

import * as THREE from "three";
import { clamp, loadImage, makeGlowTexture, makeStudioSkyTexture } from "./lib.js";
import { buildStudioBase } from "./env.js";
import { buildAllScreens } from "./screens.js";
import { makeBeat01, makeBeat02, makeBeat03, makeBeat04 } from "./beats-a.js";
import { makeBeat05, makeBeat06, makeBeat07, makeBeat08 } from "./beats-b.js";
import { makeBeat09, makeBeat10, makeBeat11, makeBeat12 } from "./beats-c.js";

const DURATION = 97.50;
const W = 720;
const H = 1280;

/* Load fonts & real TrueHabit images deterministically before frame 0 */
try {
  await Promise.all([
    document.fonts.load("700 64px Fredoka"),
    document.fonts.load("600 32px Fredoka"),
    document.fonts.load("800 32px Nunito"),
  ]);
  await document.fonts.ready;
} catch (_e) {}

const [
  logoImg, mascotImg, char1Img, char8Img, badge30Img, badge14Img, badge7Img, badgeBronzeImg,
  rHomeWarn, rHomeList, rHomeActive, rPermPopup, rPermTop, rPermDone,
  rCreateTop, rCreateBottom, rBlockerPage, rBlockerStep3, rCharGallery,
  rTimerRun, rTimerDone, rCampaignGrid, rCampaign30d, rHelpDialog,
  rSettingsPage, rLockTasksSheet,
] = await Promise.all([
  loadImage("assets/images/logo_icon.png"),
  loadImage("assets/images/mascot.png"),
  loadImage("assets/images/char_video_1.png"),
  loadImage("assets/images/char_video_8.png"),
  loadImage("assets/images/badge_streak_30.png"),
  loadImage("assets/images/badge_streak_14.png"),
  loadImage("assets/images/badge_streak_7.png"),
  loadImage("assets/images/badge_bronze.png"),
  loadImage("assets/images/real_screens/home_warn.jpg"),
  loadImage("assets/images/real_screens/home_list.jpg"),
  loadImage("assets/images/real_screens/home_active.jpg"),
  loadImage("assets/images/real_screens/perm_popup.jpg"),
  loadImage("assets/images/real_screens/perm_top.jpg"),
  loadImage("assets/images/real_screens/perm_done.jpg"),
  loadImage("assets/images/real_screens/create_top.jpg"),
  loadImage("assets/images/real_screens/create_bottom.jpg"),
  loadImage("assets/images/real_screens/blocker_page.jpg"),
  loadImage("assets/images/real_screens/blocker_step3.jpg"),
  loadImage("assets/images/real_screens/char_gallery.jpg"),
  loadImage("assets/images/real_screens/timer_run.jpg"),
  loadImage("assets/images/real_screens/timer_done.jpg"),
  loadImage("assets/images/real_screens/campaign_grid.jpg"),
  loadImage("assets/images/real_screens/campaign_30d.jpg"),
  loadImage("assets/images/real_screens/help_dialog.jpg"),
  loadImage("assets/images/real_screens/settings_page.jpg"),
  loadImage("assets/images/real_screens/lock_tasks_sheet.jpg"),
]);
const imgs = {
  logo: logoImg,
  mascot: mascotImg,
  char1: char1Img,
  char8: char8Img,
  badge30: badge30Img,
  badge14: badge14Img,
  badge7: badge7Img,
  badgeBronze: badgeBronzeImg,
  real: {
    homeWarn: rHomeWarn,
    homeList: rHomeList,
    homeActive: rHomeActive,
    permPopup: rPermPopup,
    permTop: rPermTop,
    permDone: rPermDone,
    createTop: rCreateTop,
    createBottom: rCreateBottom,
    blockerPage: rBlockerPage,
    blockerStep3: rBlockerStep3,
    charGallery: rCharGallery,
    timerRun: rTimerRun,
    timerDone: rTimerDone,
    campaignGrid: rCampaignGrid,
    campaign30d: rCampaign30d,
    helpDialog: rHelpDialog,
    settingsPage: rSettingsPage,
    lockTasksSheet: rLockTasksSheet,
  },
};

/* Renderer */
const canvas = document.getElementById("gl");
const renderer = new THREE.WebGLRenderer({
  canvas,
  antialias: true,
  alpha: false,
  powerPreference: "high-performance",
  preserveDrawingBuffer: true,
});
renderer.setPixelRatio(Math.max(1.5, Math.min(window.devicePixelRatio || 1.5, 2)));
renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.04;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, W / H, 0.1, 100);

const glowTex = makeGlowTexture();
const skyTex = makeStudioSkyTexture();
scene.background = skyTex;
scene.fog = new THREE.Fog(0xfff5e4, 15, 38);

/* Bright, clean, educative daylight studio lighting */
const hemi = new THREE.HemisphereLight(0xffffff, 0xffdfb8, 1.35);
scene.add(hemi);

const key = new THREE.DirectionalLight(0xfff8ed, 1.65);
key.position.set(4.5, 6.8, 6.4);
key.castShadow = true;
key.shadow.mapSize.set(1024, 1024);
key.shadow.camera.left = -6;
key.shadow.camera.right = 6;
key.shadow.camera.top = 6;
key.shadow.camera.bottom = -6;
key.shadow.bias = -0.0008;
scene.add(key);

const fill = new THREE.DirectionalLight(0xe3f2fd, 0.55);
fill.position.set(-5.0, 3.0, 4.0);
scene.add(fill);

const warmRim = new THREE.DirectionalLight(0xffb74d, 0.45);
warmRim.position.set(4.0, 2.0, -3.0);
scene.add(warmRim);

/* Studio base & screens */
const base = buildStudioBase(glowTex);
scene.add(base.group);

const screens = buildAllScreens(imgs);
const ctx = { screens, imgs, glowTex };

/* 12 Beats */
const beats = [
  makeBeat01(ctx), makeBeat02(ctx), makeBeat03(ctx), makeBeat04(ctx),
  makeBeat05(ctx), makeBeat06(ctx), makeBeat07(ctx), makeBeat08(ctx),
  makeBeat09(ctx), makeBeat10(ctx), makeBeat11(ctx), makeBeat12(ctx),
];
for (const b of beats) {
  b.group.visible = false;
  scene.add(b.group);
}

let activeBeat = null;
function showBeat(b) {
  if (activeBeat === b) return;
  if (activeBeat) activeBeat.group.visible = false;
  activeBeat = b;
  if (b) b.group.visible = true;
}

function drawFrame(t) {
  t = clamp(t, 0, DURATION);
  let b = beats[beats.length - 1];
  for (const it of beats) {
    if (t >= it.start && t < it.end) { b = it; break; }
  }
  showBeat(b);
  const lt = t - b.start;
  base.update(t);
  b.update(lt);
  b.camera(lt, camera);

  if (b.getMood) {
    const mood = b.getMood(lt);
    renderer.toneMappingExposure = mood.exposure;
    base.aura.material.opacity = mood.auraOpacity;
  } else {
    renderer.toneMappingExposure = 1.04;
    base.aura.material.opacity = 0.24;
  }

  renderer.render(scene, camera);
}

/* GSAP Master Timeline (LottieFiles + GSAP craft: expo/power4 deceleration, micro-stagger) */
const tl = gsap.timeline({ paused: true, defaults: { ease: "power4.out" } });

const UI_BEATS = [
  { id: "b1", s: 0, e: 8.46, hl: { a: [1.1, 4.5] } },
  { id: "b2", s: 8.46, e: 16.73, hl: { g: [1.4], r: [5.4] } },
  { id: "b3", s: 16.73, e: 26.98, hl: { a: [1.1], t: [5.6] } },
  { id: "b4", s: 26.98, e: 34.71, hl: { a: [0.4, 2.5] } },
  { id: "b5", s: 34.71, e: 45.63, hl: { a: [1.1, 6.4], r: [2.6] } },
  { id: "b6", s: 45.63, e: 50.71, hl: { r: [0.6], a: [3.2] } },
  { id: "b7", s: 50.71, e: 56.94, hl: { a: [1.8, 3.6] } },
  { id: "b8", s: 56.94, e: 65.04, hl: { a: [1.6, 5.2] } },
  { id: "b9", s: 65.04, e: 73.99, hl: { a: [3.6, 6.2] } },
  { id: "b10", s: 73.99, e: 83.41, hl: { t: [0.5], g: [6.0] } },
  { id: "b11", s: 83.41, e: 89.96, hl: { a: [1.6, 3.0] } },
  { id: "b12", s: 89.96, e: 97.50, hl: { t: [1.5], a: [5.8] } },
];

const HL_COLOR = { a: "#d96b00", r: "#d32f2f", t: "#0f8c80", g: "#2e7d32" };

for (const u of UI_BEATS) {
  const sel = "#" + u.id;
  const el = document.getElementById(u.id);
  tl.fromTo(`${sel} .kicker`, { y: 10, opacity: 0, scale: 0.92 }, { y: 0, opacity: 1, scale: 1, duration: 0.34, ease: "back.out(1.25)" }, u.s + 0.04);
  tl.fromTo(`${sel} .subtitle`, { y: 18, opacity: 0 }, { y: 0, opacity: 1, duration: 0.40, ease: "power4.out" }, u.s + 0.10);
  for (const cls of ["a", "r", "t", "g"]) {
    const list = u.hl[cls] || [];
    const spans = el.querySelectorAll(".subtitle ." + cls);
    spans.forEach((sp, i) => {
      const t = list[Math.min(i, list.length - 1)];
      tl.fromTo(sp, { color: "#2c2623" }, { color: HL_COLOR[cls], duration: 0.2, ease: "power1.out" }, u.s + t);
    });
  }
}

tl.fromTo(".progress-fill", { scaleX: 0 }, { scaleX: 1, duration: DURATION - 0.1, ease: "none" }, 0.05);

// Opening & closing brand wordmark ("TrueHabit / Small Things Make a Big Change")
tl.fromTo("#b1 .opening-brand .ob-title", { y: 24, scale: 0.88, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.36, ease: "back.out(1.6)" }, 0.08);
tl.fromTo("#b1 .opening-brand .ob-tagline", { y: 14, opacity: 0 }, { y: 0, opacity: 1, duration: 0.32, ease: "power3.out" }, 0.16);
tl.to("#b1 .opening-brand", { y: -24, opacity: 0, duration: 0.28, ease: "power2.in" }, 1.98);

tl.fromTo("#b12 .closing-brand .ob-title", { y: 26, scale: 0.88, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.46, ease: "back.out(1.6)" }, 94.65);
tl.fromTo("#b12 .closing-brand .ob-tagline", { y: 16, opacity: 0 }, { y: 0, opacity: 1, duration: 0.42, ease: "power3.out" }, 94.90);

// Beat 11 kinetic energetic PRO ACCESS 100% GRATIS! callout
tl.fromTo("#b11 .pc-pill", { y: 18, scale: 0.75, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.8)" }, 87.25);
tl.fromTo("#b11 .pc-title", { y: 22, scale: 0.72, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.40, ease: "back.out(1.9)" }, 87.55);
tl.fromTo("#b11 .pc-free", { y: 24, scale: 0.65, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.46, ease: "elastic.out(1, 0.58)" }, 87.85);
tl.to("#b11 .pc-free", { scale: 1.06, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, 88.6);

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

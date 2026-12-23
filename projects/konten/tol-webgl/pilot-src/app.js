import * as THREE from "three";
import { RoundedBoxGeometry } from "./vendor/RoundedBoxGeometry.js";

/* ============================================================
   Larangan di Jalan Tol — 3D WebGL pilot (Beat 03)
   Deterministic Three.js scene driven by the GSAP timeline:
   HyperFrames seeks the timeline frame-by-frame and we redraw
   the WebGL canvas synchronously inside the timeline update.
   ============================================================ */

const DURATION = 7.8;
const W = 720, H = 1280;

/* ---------- deterministic helpers ---------- */
let _seed = 20261219;
function rnd() {
  _seed = (_seed * 1664525 + 1013904223) >>> 0;
  return _seed / 4294967296;
}
const rr = (a, b) => a + (b - a) * rnd();
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const mod = (n, m) => ((n % m) + m) % m;
const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const easeInOutSine = (t) => -(Math.cos(Math.PI * t) - 1) / 2;
const easeInOutQuad = (t) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);

/* fonts for canvas sign textures */
try {
  await Promise.all([
    document.fonts.load('700 80px Fredoka'),
    document.fonts.load('800 48px Nunito'),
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
const camera = new THREE.PerspectiveCamera(46, W / H, 0.1, 520);

/* ============================================================
   PROCEDURAL TEXTURES
   ============================================================ */
function makeSkyTexture() {
  const c = document.createElement("canvas");
  c.width = 2048; c.height = 1024;
  const x = c.getContext("2d");
  const g = x.createLinearGradient(0, 0, 0, 1024);
  g.addColorStop(0.0, "#050a1d");
  g.addColorStop(0.18, "#0d1942");
  g.addColorStop(0.32, "#263576");
  g.addColorStop(0.42, "#6a4f96");
  g.addColorStop(0.472, "#d4788c");
  g.addColorStop(0.497, "#ffb673");
  g.addColorStop(0.512, "#8a5c74");
  g.addColorStop(0.575, "#333a63");
  g.addColorStop(0.75, "#101a36");
  g.addColorStop(1.0, "#070c1c");
  x.fillStyle = g;
  x.fillRect(0, 0, 2048, 1024);

  // warm sunset glow near horizon
  const rg = x.createRadialGradient(720, 520, 10, 720, 520, 460);
  rg.addColorStop(0, "rgba(255,212,146,0.95)");
  rg.addColorStop(0.26, "rgba(255,152,104,0.55)");
  rg.addColorStop(0.6, "rgba(180,86,120,0.2)");
  rg.addColorStop(1, "rgba(60,50,110,0)");
  x.fillStyle = rg;
  x.fillRect(0, 0, 2048, 1024);

  const rg2 = x.createRadialGradient(1620, 518, 4, 1620, 518, 320);
  rg2.addColorStop(0, "rgba(255,176,132,0.4)");
  rg2.addColorStop(1, "rgba(255,176,132,0)");
  x.fillStyle = rg2;
  x.fillRect(0, 0, 2048, 1024);

  // stars in the upper sky
  for (let i = 0; i < 300; i++) {
    const sx = rnd() * 2048;
    const sy = rnd() * rnd() * 400;
    const a = 0.2 + rnd() * 0.7;
    const r = 0.6 + rnd() * 1.4;
    x.fillStyle = `rgba(255,244,226,${a})`;
    x.beginPath(); x.arc(sx, sy, r, 0, Math.PI * 2); x.fill();
  }

  // soft cloud bands above horizon
  for (let i = 0; i < 16; i++) {
    const cx = rnd() * 2048;
    const cy = 360 + rnd() * 160;
    const rx = 130 + rnd() * 280;
    const ry = 8 + rnd() * 20;
    const cg = x.createRadialGradient(cx, cy, 0, cx, cy, rx);
    cg.addColorStop(0, `rgba(255,${150 + Math.floor(rnd() * 60)},150,${0.08 + rnd() * 0.1})`);
    cg.addColorStop(1, "rgba(255,160,150,0)");
    x.save();
    x.translate(cx, cy); x.scale(1, ry / rx); x.translate(-cx, -cy);
    x.fillStyle = cg;
    x.beginPath(); x.arc(cx, cy, rx, 0, Math.PI * 2); x.fill();
    x.restore();
  }

  const tex = new THREE.CanvasTexture(c);
  tex.mapping = THREE.EquirectangularReflectionMapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function makeAsphaltTexture() {
  const c = document.createElement("canvas");
  c.width = 256; c.height = 256;
  const x = c.getContext("2d");
  x.fillStyle = "#464d66";
  x.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 2800; i++) {
    const g = 58 + Math.floor(rnd() * 52);
    x.fillStyle = `rgba(${g},${g + 6},${g + 24},${0.16 + rnd() * 0.3})`;
    const s = 1 + rnd() * 2.2;
    x.fillRect(rnd() * 256, rnd() * 256, s, s);
  }
  for (let i = 0; i < 18; i++) {
    x.fillStyle = `rgba(16,20,36,${0.05 + rnd() * 0.06})`;
    x.fillRect(rnd() * 256, rnd() * 256, 26 + rnd() * 80, 4 + rnd() * 12);
  }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function makeGlowTexture() {
  const c = document.createElement("canvas");
  c.width = 128; c.height = 128;
  const x = c.getContext("2d");
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, "rgba(255,255,255,1)");
  g.addColorStop(0.2, "rgba(255,255,255,0.72)");
  g.addColorStop(0.5, "rgba(255,255,255,0.22)");
  g.addColorStop(1, "rgba(255,255,255,0)");
  x.fillStyle = g;
  x.fillRect(0, 0, 128, 128);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

function roundRectPath(x, rx, ry, w, h, r) {
  x.beginPath();
  x.moveTo(rx + r, ry);
  x.arcTo(rx + w, ry, rx + w, ry + h, r);
  x.arcTo(rx + w, ry + h, rx, ry + h, r);
  x.arcTo(rx, ry + h, rx, ry, r);
  x.arcTo(rx, ry, rx + w, ry, r);
  x.closePath();
}

function makeGantryTexture() {
  const c = document.createElement("canvas");
  c.width = 1024; c.height = 320;
  const x = c.getContext("2d");
  x.fillStyle = "#0f8a66";
  roundRectPath(x, 8, 8, 1008, 304, 36); x.fill();
  x.lineWidth = 14; x.strokeStyle = "#f4f8f0";
  roundRectPath(x, 26, 26, 972, 268, 26); x.stroke();
  x.fillStyle = "#ffffff";
  x.textAlign = "center"; x.textBaseline = "middle";
  x.font = '700 122px Fredoka, "Segoe UI", sans-serif';
  x.fillText("BAHU JALAN", 512, 122);
  x.font = '800 60px Nunito, "Segoe UI", sans-serif';
  x.fillStyle = "#ffe08a";
  x.fillText("KHUSUS DARURAT", 512, 234);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function makeNoParkTexture() {
  const c = document.createElement("canvas");
  c.width = 256; c.height = 256;
  const x = c.getContext("2d");
  x.clearRect(0, 0, 256, 256);
  x.fillStyle = "#1d5ed3";
  x.beginPath(); x.arc(128, 128, 122, 0, Math.PI * 2); x.fill();
  x.strokeStyle = "#f5f2e8";
  x.lineWidth = 10;
  x.beginPath(); x.arc(128, 128, 111, 0, Math.PI * 2); x.stroke();
  x.fillStyle = "#ffffff";
  x.font = '700 156px Fredoka, "Segoe UI", sans-serif';
  x.textAlign = "center"; x.textBaseline = "middle";
  x.fillText("P", 128, 136);
  x.strokeStyle = "#f04a3a";
  x.lineWidth = 34; x.lineCap = "round";
  x.beginPath(); x.moveTo(58, 58); x.lineTo(198, 198); x.stroke();
  x.strokeStyle = "#f5f2e8";
  x.lineWidth = 8;
  x.beginPath(); x.arc(128, 128, 122, 0, Math.PI * 2); x.stroke();
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function makeWindowsTexture() {
  const c = document.createElement("canvas");
  c.width = 64; c.height = 128;
  const x = c.getContext("2d");
  x.fillStyle = "#111a36";
  x.fillRect(0, 0, 64, 128);
  for (let row = 0; row < 16; row++) {
    for (let col = 0; col < 5; col++) {
      const lit = rnd() < 0.34;
      x.fillStyle = lit ? (rnd() < 0.75 ? "#ffd27a" : "#9fd8ff") : "#1d294b";
      x.globalAlpha = lit ? 0.6 + rnd() * 0.4 : 0.85;
      x.fillRect(6 + col * 11, 5 + row * 7.6, 6.5, 4.2);
    }
  }
  x.globalAlpha = 1;
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.colorSpace = THREE.SRGBColorSpace;
  t.magFilter = THREE.NearestFilter;
  return t;
}

const glowTex = makeGlowTexture();
const skyTex = makeSkyTexture();
scene.background = skyTex;
scene.environment = skyTex;
scene.backgroundIntensity = 1.0;
scene.environmentIntensity = 0.62;
scene.fog = new THREE.Fog(0x4c5688, 68, 240);

/* ============================================================
   LIGHTS
   ============================================================ */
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

/* ============================================================
   SHARED MATERIALS & GEOMETRY
   ============================================================ */
function rbox(w, h, d, r, seg = 2) {
  return new RoundedBoxGeometry(w, h, d, seg, r);
}

const G = {
  tyre: new THREE.CylinderGeometry(0.38, 0.38, 0.28, 18),
  hub: new THREE.CylinderGeometry(0.205, 0.205, 0.3, 12),
  tyreTruck: new THREE.CylinderGeometry(0.48, 0.48, 0.34, 18),
  hubTruck: new THREE.CylinderGeometry(0.26, 0.26, 0.36, 12),
};

const shared = {
  dark: new THREE.MeshStandardMaterial({ color: 0x151a26, roughness: 0.6, metalness: 0.25 }),
  glass: new THREE.MeshStandardMaterial({ color: 0x0c1526, roughness: 0.06, metalness: 0.62, envMapIntensity: 1.35 }),
  chrome: new THREE.MeshStandardMaterial({ color: 0xdfe6f2, roughness: 0.22, metalness: 0.9, envMapIntensity: 1.1 }),
  tyre: new THREE.MeshStandardMaterial({ color: 0x15171e, roughness: 0.94, metalness: 0.0 }),
  headOn: new THREE.MeshStandardMaterial({ color: 0xfff4da, emissive: 0xffdf9e, emissiveIntensity: 3.4, roughness: 0.3 }),
  tailOn: new THREE.MeshStandardMaterial({ color: 0xff5a44, emissive: 0xff2a16, emissiveIntensity: 2.8, roughness: 0.3 }),
  headOff: new THREE.MeshStandardMaterial({ color: 0x9aa0af, roughness: 0.35, metalness: 0.3 }),
  tailOff: new THREE.MeshStandardMaterial({ color: 0x5c1e1c, roughness: 0.4 }),
  hazard: new THREE.MeshStandardMaterial({ color: 0xffb040, emissive: 0xff8a12, emissiveIntensity: 3.2, roughness: 0.3 }),
  marker: new THREE.MeshStandardMaterial({ color: 0xffc35a, emissive: 0xff9a1e, emissiveIntensity: 2.2, roughness: 0.35 }),
};

const glowMats = {
  head: new THREE.SpriteMaterial({ map: glowTex, color: 0xffe3ac, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false }),
  tail: new THREE.SpriteMaterial({ map: glowTex, color: 0xff3a20, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false }),
  hazard: new THREE.SpriteMaterial({ map: glowTex, color: 0xffa026, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false }),
};

/* ============================================================
   ENVIRONMENT
   ============================================================ */
const asphaltTex = makeAsphaltTexture();
asphaltTex.repeat.set(4, 64);

function addGroundAndRoad() {
  // grass plain
  const grass = new THREE.Mesh(
    new THREE.PlaneGeometry(520, 520),
    new THREE.MeshStandardMaterial({ color: 0x233f37, roughness: 1.0, metalness: 0.0 })
  );
  grass.rotation.x = -Math.PI / 2;
  grass.position.set(0, -0.09, -70);
  grass.receiveShadow = true;
  scene.add(grass);

  // asphalt
  const road = new THREE.Mesh(
    new THREE.PlaneGeometry(15.5, 236),
    new THREE.MeshStandardMaterial({ map: asphaltTex, roughness: 0.8, metalness: 0.08, envMapIntensity: 0.5 })
  );
  road.rotation.x = -Math.PI / 2;
  road.position.set(1.35, 0, -72);
  road.receiveShadow = true;
  scene.add(road);

  // curbs
  const curbMat = new THREE.MeshStandardMaterial({ color: 0x8790a8, roughness: 0.9, metalness: 0.02 });
  for (const cx of [-6.53, 9.23]) {
    const curb = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.12, 236), curbMat);
    curb.position.set(cx, 0.04, -72);
    curb.receiveShadow = true;
    scene.add(curb);
  }

  // lane markings
  const lineMat = new THREE.MeshStandardMaterial({ color: 0xf1ecdd, roughness: 0.72, emissive: 0x24221c, emissiveIntensity: 1.0 });
  const amberLineMat = new THREE.MeshStandardMaterial({ color: 0xffc24a, roughness: 0.65, emissive: 0x3a2604, emissiveIntensity: 1.0 });

  // dashed dividers
  const dashGeo = new THREE.PlaneGeometry(0.16, 2.7);
  dashGeo.rotateX(-Math.PI / 2);
  const dashPos = [];
  for (const dx of [-1.7, 1.8]) {
    for (let z = 40; z > -184; z -= 7.0) dashPos.push([dx, 0.016, z]);
  }
  const dashes = new THREE.InstancedMesh(dashGeo, lineMat, dashPos.length);
  const m4 = new THREE.Matrix4();
  dashPos.forEach((p, i) => {
    m4.makeTranslation(p[0], p[1], p[2]);
    dashes.setMatrixAt(i, m4);
  });
  dashes.instanceMatrix.needsUpdate = true;
  dashes.frustumCulled = false;
  scene.add(dashes);

  // solid lines
  const solid = (x, w, mat) => {
    const g = new THREE.PlaneGeometry(w, 236);
    g.rotateX(-Math.PI / 2);
    const m = new THREE.Mesh(g, mat);
    m.position.set(x, 0.015, -72);
    scene.add(m);
  };
  solid(-5.15, 0.17, lineMat);
  solid(5.3, 0.21, amberLineMat);
  solid(8.95, 0.13, lineMat);

  // guardrails
  const railMat = new THREE.MeshStandardMaterial({ color: 0xb8c3d8, roughness: 0.34, metalness: 0.72, envMapIntensity: 0.9 });
  for (const rx of [-6.98, 9.64]) {
    const beam = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.34, 236), railMat);
    beam.position.set(rx, 0.64, -72);
    scene.add(beam);
    const beam2 = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.12, 236), railMat);
    beam2.position.set(rx, 0.34, -72);
    scene.add(beam2);
  }
  const postGeo = new THREE.BoxGeometry(0.12, 0.74, 0.15);
  const postMat = new THREE.MeshStandardMaterial({ color: 0x6b7892, roughness: 0.55, metalness: 0.55 });
  const posts = [];
  for (const rx of [-7.05, 9.71]) {
    for (let z = 42; z > -190; z -= 5.2) posts.push([rx, 0.35, z]);
  }
  const postInst = new THREE.InstancedMesh(postGeo, postMat, posts.length);
  posts.forEach((p, i) => {
    m4.makeTranslation(p[0], p[1], p[2]);
    postInst.setMatrixAt(i, m4);
  });
  postInst.instanceMatrix.needsUpdate = true;
  postInst.frustumCulled = false;
  scene.add(postInst);
}

function addLampPosts() {
  const poleMat = new THREE.MeshStandardMaterial({ color: 0x3b455b, roughness: 0.5, metalness: 0.5 });
  const headMat = new THREE.MeshStandardMaterial({ color: 0xfff2d2, emissive: 0xffdf9f, emissiveIntensity: 4.4, roughness: 0.3 });
  const glowMat = new THREE.SpriteMaterial({ map: glowTex, color: 0xffd193, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false });
  const poolMat = new THREE.MeshBasicMaterial({ map: glowTex, color: 0xffc680, transparent: true, opacity: 0.18, blending: THREE.AdditiveBlending, depthWrite: false, fog: false });
  const poolGeo = new THREE.PlaneGeometry(1, 1);

  function lamp(x, z, side) {
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.17, 8.6, 10), poleMat);
    pole.position.set(x, 4.3, z);
    scene.add(pole);
    const arm = new THREE.Mesh(new THREE.BoxGeometry(2.5, 0.1, 0.14), poleMat);
    arm.position.set(x - side * 1.15, 8.55, z);
    scene.add(arm);
    const hx = x - side * 2.3;
    const head = new THREE.Mesh(rbox(1.0, 0.16, 0.36, 0.07, 2), headMat);
    head.position.set(hx, 8.46, z);
    scene.add(head);
    const sp = new THREE.Sprite(glowMat);
    sp.position.set(hx, 8.36, z);
    sp.scale.set(4.8, 4.8, 1);
    scene.add(sp);
    const pool = new THREE.Mesh(poolGeo, poolMat);
    pool.rotation.x = -Math.PI / 2;
    pool.position.set(hx, 0.04, z);
    pool.scale.set(11.5, 11.5, 1);
    pool.renderOrder = 1;
    scene.add(pool);
  }

  for (const z of [16, -12, -40, -68, -96, -124, -152]) lamp(10.78, z, 1);
  for (const z of [2, -78, -106, -134]) lamp(-8.2, z, -1);
}

function addOverpass() {
  const conc = new THREE.MeshStandardMaterial({ color: 0x5f6a84, roughness: 0.92, metalness: 0.02 });
  const concLight = new THREE.MeshStandardMaterial({ color: 0x7c88a4, roughness: 0.9, metalness: 0.02 });
  const deck = new THREE.Mesh(new THREE.BoxGeometry(150, 1.0, 6.6), conc);
  deck.position.set(0, 8.5, -52);
  scene.add(deck);
  const under = new THREE.Mesh(new THREE.BoxGeometry(150, 0.3, 5.2), concLight);
  under.position.set(0, 7.88, -52);
  scene.add(under);
  for (const pz of [-48.9, -55.1]) {
    const parapet = new THREE.Mesh(new THREE.BoxGeometry(150, 0.72, 0.32), concLight);
    parapet.position.set(0, 9.36, pz);
    scene.add(parapet);
  }
  for (const px of [-32, -11, 11, 32]) {
    const pillar = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.12, 8.0, 16), conc);
    pillar.position.set(px, 4.0, -52);
    scene.add(pillar);
  }
}

function addGantry() {
  const poleMat = new THREE.MeshStandardMaterial({ color: 0x4a5369, roughness: 0.5, metalness: 0.6 });
  for (const px of [-7.45, 10.35]) {
    const post = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.2, 7.6, 12), poleMat);
    post.position.set(px, 3.8, -27);
    scene.add(post);
  }
  const beam = new THREE.Mesh(new THREE.BoxGeometry(18.2, 0.32, 0.32), poleMat);
  beam.position.set(1.45, 7.55, -27);
  scene.add(beam);
  const beam2 = new THREE.Mesh(new THREE.BoxGeometry(18.2, 0.16, 0.16), poleMat);
  beam2.position.set(1.45, 6.2, -27);
  scene.add(beam2);

  const gantryTex = makeGantryTexture();
  const boardMat = new THREE.MeshStandardMaterial({
    map: gantryTex,
    emissiveMap: gantryTex,
    emissive: 0xffffff,
    emissiveIntensity: 0.28,
    roughness: 0.55,
    metalness: 0.05,
  });
  const board = new THREE.Mesh(new THREE.PlaneGeometry(8.6, 2.68), boardMat);
  board.position.set(2.1, 7.25, -26.8);
  scene.add(board);
  const back = new THREE.Mesh(new THREE.BoxGeometry(8.72, 2.8, 0.12), poleMat);
  back.position.set(2.1, 7.25, -26.88);
  scene.add(back);
}

function addNoParkSign() {
  const poleMat = new THREE.MeshStandardMaterial({ color: 0x7a8498, roughness: 0.5, metalness: 0.55 });
  const post = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.07, 2.7, 10), poleMat);
  post.position.set(8.86, 1.35, -1.4);
  scene.add(post);
  const tex = makeNoParkTexture();
  const mat = new THREE.MeshStandardMaterial({
    map: tex,
    emissiveMap: tex,
    emissive: 0xffffff,
    emissiveIntensity: 0.32,
    roughness: 0.42,
    metalness: 0.05,
  });
  const disc = new THREE.Mesh(new THREE.CircleGeometry(0.62, 40), mat);
  disc.position.set(8.86, 3.08, -1.36);
  scene.add(disc);
  const backMat = new THREE.MeshStandardMaterial({ color: 0x566078, roughness: 0.5, metalness: 0.6 });
  const backDisc = new THREE.Mesh(new THREE.CircleGeometry(0.62, 40), backMat);
  backDisc.rotation.y = Math.PI;
  backDisc.position.set(8.86, 3.08, -1.38);
  scene.add(backDisc);
}

function addTrees() {
  const trunkMat = new THREE.MeshStandardMaterial({ color: 0x4a3a34, roughness: 0.95 });
  const leafMats = [
    new THREE.MeshStandardMaterial({ color: 0x1f5748, roughness: 0.95, flatShading: true }),
    new THREE.MeshStandardMaterial({ color: 0x276550, roughness: 0.95, flatShading: true }),
    new THREE.MeshStandardMaterial({ color: 0x2e7058, roughness: 0.95, flatShading: true }),
  ];
  const trunkGeo = new THREE.CylinderGeometry(0.13, 0.2, 1.25, 6);
  const blobGeo = new THREE.IcosahedronGeometry(1, 0);

  function tree(x, z, scale, castShadow) {
    const g = new THREE.Group();
    const trunk = new THREE.Mesh(trunkGeo, trunkMat);
    trunk.position.y = 0.62;
    trunk.castShadow = castShadow;
    g.add(trunk);
    const blobs = [
      [0, 1.8, 0, 1.25],
      [0.5, 1.35, 0.18, 0.86],
      [-0.42, 1.42, -0.22, 0.8],
    ];
    blobs.forEach((b, i) => {
      const leaf = new THREE.Mesh(blobGeo, leafMats[(i + Math.floor(rnd() * 3)) % 3]);
      leaf.position.set(b[0], b[1], b[2]);
      leaf.scale.setScalar(b[3]);
      leaf.rotation.set(rnd() * 3, rnd() * 3, rnd() * 3);
      leaf.castShadow = castShadow;
      g.add(leaf);
    });
    g.position.set(x, 0, z);
    g.scale.setScalar(scale);
    scene.add(g);
  }

  // left row
  for (let z = 30; z > -150; z -= 11.5) {
    tree(rr(-15.5, -10.0), z + rr(-2.5, 2.5), rr(0.85, 1.45), Math.abs(z + 2) < 14);
  }
  // right row
  for (let z = 26; z > -150; z -= 12.5) {
    tree(rr(13.0, 19.5), z + rr(-2.5, 2.5), rr(0.8, 1.35), Math.abs(z + 2) < 14);
  }
  // a few far background clusters
  for (let i = 0; i < 16; i++) {
    tree(rr(-55, 60), rr(-175, -120), rr(1.2, 1.9), false);
  }
  // explicit right-hand cluster framing the hero shoulder across the guardrail
  tree(14.4, 1.6, 1.5, false);
  tree(15.6, -12.4, 1.6, false);
  tree(20.2, 4.2, 1.72, false);
  tree(21.8, -15.0, 1.62, false);
  tree(12.9, -22.5, 1.3, false);
}

function addCity() {
  const winTex = makeWindowsTexture();
  winTex.repeat.set(2, 2);
  const bMat = new THREE.MeshStandardMaterial({
    map: winTex,
    emissiveMap: winTex,
    emissive: 0xffffff,
    emissiveIntensity: 0.6,
    roughness: 0.92,
    metalness: 0.0,
    color: 0x9fb0df,
  });
  const darkMat = new THREE.MeshStandardMaterial({ color: 0x232f57, roughness: 0.95 });
  for (let i = 0; i < 16; i++) {
    const w = rr(6, 12);
    const h = rr(8, 26);
    const d = rr(6, 11);
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), i % 3 === 0 ? darkMat : bMat);
    b.position.set(-52 + i * 7.2 + rr(-2, 2), h / 2, rr(-178, -160));
    scene.add(b);
  }
  // low ridges behind the city
  const ridgeMat = new THREE.MeshStandardMaterial({ color: 0x1b2547, roughness: 1 });
  for (const [rx, rz, rw, rh] of [[-70, -205, 120, 22], [35, -212, 150, 28], [120, -200, 100, 18]]) {
    const ridge = new THREE.Mesh(new THREE.ConeGeometry(rw, rh, 4, 1), ridgeMat);
    ridge.rotation.y = Math.PI / 4;
    ridge.position.set(rx, rh / 2 - 2, rz);
    scene.add(ridge);
  }
}

function makeBillboardTexture() {
  const c = document.createElement("canvas");
  c.width = 1024; c.height = 512;
  const x = c.getContext("2d");
  const g = x.createLinearGradient(0, 0, 0, 512);
  g.addColorStop(0, "#13285c");
  g.addColorStop(1, "#0a1638");
  x.fillStyle = g;
  x.fillRect(0, 0, 1024, 512);

  // amber header strip
  x.fillStyle = "#f7a600";
  x.fillRect(0, 0, 1024, 86);
  x.fillStyle = "#2a1a00";
  x.font = '700 54px Fredoka, "Segoe UI", sans-serif';
  x.textAlign = "left"; x.textBaseline = "middle";
  x.fillText("INGAT!", 46, 46);
  x.textAlign = "right";
  x.font = '800 36px Nunito, "Segoe UI", sans-serif';
  x.fillText("KESELAMATAN BERKENDARA", 978, 46);

  // main message
  x.textAlign = "center";
  x.fillStyle = "#ffffff";
  x.font = '700 130px Fredoka, "Segoe UI", sans-serif';
  x.fillText("BAHU JALAN", 512, 202);
  x.fillStyle = "#ffcc4d";
  x.font = '700 102px Fredoka, "Segoe UI", sans-serif';
  x.fillText("KHUSUS DARURAT", 512, 334);

  // footer line
  x.strokeStyle = "rgba(255,255,255,0.32)";
  x.lineWidth = 3;
  x.beginPath(); x.moveTo(130, 416); x.lineTo(894, 416); x.stroke();
  x.fillStyle = "#cfe0ff";
  x.font = '800 38px Nunito, "Segoe UI", sans-serif';
  x.fillText("DILARANG BERHENTI DI BAHU JALAN", 512, 460);

  // border
  x.strokeStyle = "#f4f8f0";
  x.lineWidth = 12;
  x.strokeRect(14, 14, 996, 484);

  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
}

function addRightSideScenery() {
  // roadside warning billboard facing the carriageway (backdrop for the orbit shot)
  const bbTex = makeBillboardTexture();
  const bb = new THREE.Group();
  const bbFace = new THREE.Mesh(
    new THREE.PlaneGeometry(6.4, 3.2),
    new THREE.MeshStandardMaterial({
      map: bbTex,
      emissiveMap: bbTex,
      emissive: 0xffffff,
      emissiveIntensity: 0.3,
      roughness: 0.6,
      metalness: 0.05,
    })
  );
  bbFace.position.set(0, 4.6, 0.14);
  bb.add(bbFace);
  const frameMat = new THREE.MeshStandardMaterial({ color: 0x2c354c, roughness: 0.6, metalness: 0.45 });
  const bbBack = new THREE.Mesh(new THREE.BoxGeometry(6.76, 3.56, 0.24), frameMat);
  bbBack.position.set(0, 4.6, 0);
  bb.add(bbBack);
  for (const sx of [-2.0, 2.0]) {
    const p = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.24, 4.6, 10), frameMat);
    p.position.set(sx, 2.3, -0.16);
    bb.add(p);
  }
  bb.position.set(52, 0, -9);
  bb.rotation.y = -Math.PI / 2 - 0.06;
  scene.add(bb);

  // low buildings behind the billboard
  const winTex = makeWindowsTexture();
  winTex.repeat.set(2, 1);
  const bldMat = new THREE.MeshStandardMaterial({
    map: winTex,
    emissiveMap: winTex,
    emissive: 0xffffff,
    emissiveIntensity: 0.34,
    roughness: 0.92,
    metalness: 0.0,
    color: 0x8294c2,
  });
  const blocks = [
    [66, 10, 10, 9, 8],
    [71, -11, 9, 11, 7],
    [68, -30, 8, 7, 7],
  ];
  for (const [bx, bz, bw, bh, bd] of blocks) {
    const b = new THREE.Mesh(new THREE.BoxGeometry(bw, bh, bd), bldMat);
    b.position.set(bx, bh / 2, bz);
    scene.add(b);
  }

  // right-hand hills closing the horizon when the camera faces east
  const hillMat = new THREE.MeshStandardMaterial({ color: 0x33456e, roughness: 1.0, flatShading: true });
  const hills = [
    [118, 0, 60, 15],
    [126, -70, 64, 18],
    [104, 70, 46, 11],
  ];
  for (const [hx, hz, hr, hh] of hills) {
    const hill = new THREE.Mesh(new THREE.ConeGeometry(hr, hh, 4, 1), hillMat);
    hill.rotation.y = Math.PI / 4;
    hill.position.set(hx, hh / 2 - 2.2, hz);
    scene.add(hill);
  }
}

/* ============================================================
   VEHICLES
   ============================================================ */
function buildCar({ color, roofColor = color, parked = false }) {
  const g = new THREE.Group();
  const paint = new THREE.MeshStandardMaterial({ color, roughness: 0.33, metalness: 0.3, envMapIntensity: 1.05 });
  const roofPaint = new THREE.MeshStandardMaterial({ color: roofColor, roughness: 0.33, metalness: 0.3, envMapIntensity: 1.05 });
  const add = (mesh, x, y, z, cast = true) => {
    mesh.position.set(x, y, z);
    mesh.castShadow = cast;
    g.add(mesh);
    return mesh;
  };

  add(new THREE.Mesh(rbox(1.86, 0.62, 4.15, 0.24, 3), paint), 0, 0.72, 0);
  add(new THREE.Mesh(rbox(1.6, 0.58, 2.15, 0.25, 3), shared.glass), 0, 1.27, 0.16);
  add(new THREE.Mesh(rbox(1.44, 0.11, 1.58, 0.055, 2), roofPaint), 0, 1.585, 0.2);
  add(new THREE.Mesh(rbox(1.88, 0.3, 0.36, 0.13, 2), shared.dark), 0, 0.5, -2.0, false);
  add(new THREE.Mesh(rbox(1.88, 0.3, 0.36, 0.13, 2), shared.dark), 0, 0.5, 2.0, false);
  add(new THREE.Mesh(rbox(0.16, 0.11, 0.28, 0.05, 2), paint), -1.0, 1.14, -0.52, false);
  add(new THREE.Mesh(rbox(0.16, 0.11, 0.28, 0.05, 2), paint), 1.0, 1.14, -0.52, false);
  add(new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.14, 0.03), shared.chrome), 0, 0.6, 2.085, false);
  add(new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.14, 0.03), shared.chrome), 0, 0.6, -2.085, false);

  const hlM = parked ? shared.headOff : shared.headOn;
  const tlM = parked ? shared.tailOff : shared.tailOn;
  for (const sx of [-1, 1]) {
    add(new THREE.Mesh(rbox(0.42, 0.15, 0.1, 0.06, 2), hlM), sx * 0.58, 0.84, -2.06, false);
    add(new THREE.Mesh(rbox(0.46, 0.14, 0.1, 0.06, 2), tlM), sx * 0.6, 0.9, 2.06, false);
  }

  const hazardGlows = [];
  if (!parked) {
    for (const sx of [-1, 1]) {
      const hs = new THREE.Sprite(glowMats.head);
      hs.position.set(sx * 0.58, 0.84, -2.24);
      hs.scale.set(1.6, 1.6, 1);
      g.add(hs);
      const ts = new THREE.Sprite(glowMats.tail);
      ts.position.set(sx * 0.6, 0.9, 2.24);
      ts.scale.set(1.25, 1.25, 1);
      g.add(ts);
    }
  } else {
    for (const sx of [-1, 1]) {
      add(new THREE.Mesh(rbox(0.2, 0.13, 0.1, 0.05, 2), shared.hazard), sx * 0.65, 0.94, -2.06, false);
      add(new THREE.Mesh(rbox(0.2, 0.13, 0.1, 0.05, 2), shared.hazard), sx * 0.69, 0.99, 2.06, false);
      const fsp = new THREE.Sprite(glowMats.hazard);
      fsp.position.set(sx * 0.65, 0.94, -2.24);
      fsp.scale.set(1.35, 1.35, 1);
      g.add(fsp);
      hazardGlows.push(fsp);
      const rsp = new THREE.Sprite(glowMats.hazard);
      rsp.position.set(sx * 0.69, 0.99, 2.22);
      rsp.scale.set(1.5, 1.5, 1);
      g.add(rsp);
      hazardGlows.push(rsp);
    }
  }

  const wheels = [];
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      const pivot = new THREE.Group();
      pivot.position.set(sx * 0.9, 0.4, sz * 1.33);
      const tyre = new THREE.Mesh(G.tyre, shared.tyre);
      tyre.rotation.z = Math.PI / 2;
      tyre.castShadow = true;
      pivot.add(tyre);
      const hub = new THREE.Mesh(G.hub, shared.chrome);
      hub.rotation.z = Math.PI / 2;
      pivot.add(hub);
      g.add(pivot);
      wheels.push(pivot);
    }
  }
  return { group: g, wheels, hazardGlows, wheelR: 0.38 };
}

function buildTruck() {
  const g = new THREE.Group();
  const paint = new THREE.MeshStandardMaterial({ color: 0x1fa28c, roughness: 0.36, metalness: 0.25, envMapIntensity: 0.95 });
  const cargoM = new THREE.MeshStandardMaterial({ color: 0xefe8d6, roughness: 0.48, metalness: 0.12, envMapIntensity: 0.85 });
  const add = (mesh, x, y, z, cast = true) => {
    mesh.position.set(x, y, z);
    mesh.castShadow = cast;
    g.add(mesh);
    return mesh;
  };

  add(new THREE.Mesh(rbox(2.1, 0.36, 6.6, 0.1, 2), shared.dark), 0, 0.62, -0.1, false);
  add(new THREE.Mesh(rbox(2.25, 2.05, 2.25, 0.3, 3), paint), 0, 1.55, -2.35);
  add(new THREE.Mesh(rbox(1.85, 0.78, 0.14, 0.1, 2), shared.glass), 0, 1.98, -3.44, false);
  add(new THREE.Mesh(rbox(2.0, 0.45, 0.22, 0.1, 2), shared.dark), 0, 0.72, -3.42, false);
  add(new THREE.Mesh(rbox(2.4, 2.6, 5.1, 0.2, 3), cargoM), 0, 1.95, 1.25);
  add(new THREE.Mesh(rbox(2.44, 0.62, 4.2, 0.1, 2), paint), 0, 1.32, 1.25, false);
  add(new THREE.Mesh(rbox(2.0, 2.0, 0.1, 0.08, 2), cargoM), 0, 1.95, 3.84, false);

  for (const sx of [-1, 1]) {
    add(new THREE.Mesh(rbox(0.44, 0.2, 0.1, 0.06, 2), shared.headOn), sx * 0.74, 0.92, -3.48, false);
    add(new THREE.Mesh(rbox(0.34, 0.16, 0.1, 0.06, 2), shared.tailOn), sx * 0.85, 0.82, 3.86, false);
    const hs = new THREE.Sprite(glowMats.head);
    hs.position.set(sx * 0.74, 0.92, -3.66);
    hs.scale.set(2.0, 2.0, 1);
    g.add(hs);
    const ts = new THREE.Sprite(glowMats.tail);
    ts.position.set(sx * 0.85, 0.82, 4.0);
    ts.scale.set(1.35, 1.35, 1);
    g.add(ts);
  }
  for (const mx of [-0.55, 0, 0.55]) {
    add(new THREE.Mesh(rbox(0.2, 0.1, 0.14, 0.04, 2), shared.marker), mx, 2.62, -3.0, false);
  }

  const wheels = [];
  for (const sx of [-1, 1]) {
    for (const wz of [-2.3, 0.55, 2.55]) {
      const pivot = new THREE.Group();
      pivot.position.set(sx * 1.06, 0.48, wz);
      const tyre = new THREE.Mesh(G.tyreTruck, shared.tyre);
      tyre.rotation.z = Math.PI / 2;
      tyre.castShadow = true;
      pivot.add(tyre);
      const hub = new THREE.Mesh(G.hubTruck, shared.chrome);
      hub.rotation.z = Math.PI / 2;
      pivot.add(hub);
      g.add(pivot);
      wheels.push(pivot);
    }
  }
  return { group: g, wheels, hazardGlows: [], wheelR: 0.48 };
}

/* parked hero car */
const parked = buildCar({ color: 0xefe7d6, roofColor: 0xe25345, parked: true });
parked.group.position.set(7.15, 0, -6.0);
parked.group.traverse((o) => { if (o.isMesh) o.receiveShadow = false; });
scene.add(parked.group);

const hazardLight = new THREE.PointLight(0xff9a2e, 0, 9, 2.0);
hazardLight.position.set(7.15, 1.25, -3.0);
scene.add(hazardLight);

/* traffic */
const vehicles = [];
function addVehicle(built, laneX, speed, phase) {
  built.group.position.set(laneX, 0, 40);
  scene.add(built.group);
  vehicles.push({ ...built, laneX, speed, phase });
}

addVehicle(buildTruck(), 0.05, 14, 53);
addVehicle(buildCar({ color: 0x3f6fe0, roofColor: 0xdde6f8 }), 3.55, 22, 145);
addVehicle(buildCar({ color: 0xece2cf, roofColor: 0x1fa28c }), 3.55, 19, 157.95);
addVehicle(buildCar({ color: 0xe8523f, roofColor: 0x2a2f42 }), 0.05, 22, 179.2);
addVehicle(buildCar({ color: 0x2f9e73, roofColor: 0xece2cf }), -3.425, 18, 20);

/* ============================================================
   ROADSIDE PROPS (cones, warning triangle)
   ============================================================ */
const coneMat = new THREE.MeshStandardMaterial({ color: 0xf4672a, roughness: 0.52, metalness: 0.05, envMapIntensity: 0.7 });
const coneBaseMat = new THREE.MeshStandardMaterial({ color: 0xb8451b, roughness: 0.75, metalness: 0.05 });
const coneBandMat = new THREE.MeshStandardMaterial({ color: 0xf6f0e4, roughness: 0.32, metalness: 0.05, emissive: 0x3a3830, emissiveIntensity: 0.6, envMapIntensity: 0.8 });
const coneBodyGeo = new THREE.ConeGeometry(0.21, 0.8, 18, 1, false);
const coneBandGeo = new THREE.CylinderGeometry(0.074, 0.118, 0.16, 18, 1, true);
const coneBaseGeo = rbox(0.56, 0.09, 0.56, 0.04, 2);

function addCone(x, z, rotY = 0) {
  const g = new THREE.Group();
  const base = new THREE.Mesh(coneBaseGeo, coneBaseMat);
  base.position.y = 0.045;
  base.castShadow = true;
  base.receiveShadow = true;
  g.add(base);
  const body = new THREE.Mesh(coneBodyGeo, coneMat);
  body.position.y = 0.49;
  body.castShadow = true;
  g.add(body);
  const band = new THREE.Mesh(coneBandGeo, coneBandMat);
  band.position.y = 0.555;
  g.add(band);
  g.position.set(x, 0, z);
  g.rotation.y = rotY;
  scene.add(g);
}

addCone(5.95, -1.7, 0.2);
addCone(5.88, 0.2, -0.15);
addCone(5.82, 2.1, 0.3);
addCone(5.78, 4.0, -0.1);

function addWarningTriangle(x, z) {
  const g = new THREE.Group();
  const red = new THREE.MeshStandardMaterial({ color: 0xf23c2e, roughness: 0.42, metalness: 0.12, emissive: 0x4a0d07, emissiveIntensity: 0.6 });
  const inner = new THREE.MeshStandardMaterial({ color: 0xffc061, roughness: 0.3, emissive: 0xff8a2a, emissiveIntensity: 0.9, side: THREE.DoubleSide });
  const side = 1.08;
  const R = side / Math.sqrt(3);
  const v = [
    new THREE.Vector2(0, R),
    new THREE.Vector2(-side / 2, -R / 2),
    new THREE.Vector2(side / 2, -R / 2),
  ];
  const barGeo = new THREE.CylinderGeometry(0.075, 0.075, side + 0.02, 10);
  for (let i = 0; i < 3; i++) {
    const a = v[i], b = v[(i + 1) % 3];
    const bar = new THREE.Mesh(barGeo, red);
    bar.position.set((a.x + b.x) / 2, (a.y + b.y) / 2, 0);
    bar.rotation.z = Math.atan2(b.y - a.y, b.x - a.x) - Math.PI / 2;
    bar.castShadow = true;
    g.add(bar);
  }
  const shape = new THREE.Shape();
  const innerScale = 0.6;
  shape.moveTo(v[0].x * innerScale, v[0].y * innerScale);
  shape.lineTo(v[1].x * innerScale, v[1].y * innerScale);
  shape.lineTo(v[2].x * innerScale, v[2].y * innerScale);
  shape.closePath();
  const plate = new THREE.Mesh(new THREE.ShapeGeometry(shape), inner);
  plate.position.z = 0.012;
  g.add(plate);

  // legs / stand
  const legMat = new THREE.MeshStandardMaterial({ color: 0x30364a, roughness: 0.6, metalness: 0.45 });
  for (const sx of [-1, 1]) {
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.62, 8), legMat);
    leg.position.set(sx * 0.34, -R / 2 - 0.24, 0.02);
    leg.rotation.z = sx * 0.3;
    leg.castShadow = true;
    g.add(leg);
  }
  g.position.set(x, 0.78, z);
  scene.add(g);
}

addWarningTriangle(6.55, -2.55);

/* ============================================================
   BUILD STATIC WORLD
   ============================================================ */
addGroundAndRoad();
addLampPosts();
addOverpass();
addGantry();
addNoParkSign();
addTrees();
addCity();
addRightSideScenery();

/* ============================================================
   CAMERA SHOTS — four different viewpoints
   ============================================================ */
const RAD = Math.PI / 180;
const orbitA = { target: new THREE.Vector3(7.15, 0.85, -6.0), angle: 204 * RAD, radius: 6.9, height: 1.28, fov: 47 };
const orbitB = { target: new THREE.Vector3(7.0, 2.33, -5.8), angle: 334 * RAD, radius: 12.0, height: 5.1, fov: 43.5 };
const ORBIT_BULGE = 2.4;

const SHOTS = [
  {
    // 1 — high aerial establishing shot, drifting down toward the shoulder
    t0: 0.0, t1: 1.9,
    posA: [15.5, 17.2, 27.5], posB: [9.5, 8.3, 18.2],
    lookA: [0.4, 0.0, -22.0], lookB: [4.8, 0.7, -8.4],
    fovA: 47, fovB: 44, ease: easeInOutSine,
  },
  {
    // 2 — low tracking shot skimming the asphalt, oncoming traffic whooshes by
    t0: 1.9, t1: 3.9,
    posA: [-5.78, 0.62, 15.8], posB: [-4.88, 0.56, 8.4],
    lookA: [4.3, 1.15, -7.0], lookB: [5.9, 0.85, -6.1],
    fovA: 53, fovB: 50, ease: easeInOutSine,
  },
  {
    // 3 — top-down / oblique overhead showing lanes, shoulder, car & props
    t0: 3.9, t1: 5.5,
    posA: [7.6, 25.2, 1.6], posB: [4.9, 23.2, -2.2],
    lookA: [4.9, 0.0, -4.7], lookB: [5.6, 0.0, -5.2],
    fovA: 50, fovB: 48, ease: easeInOutSine,
  },
  {
    // 4 — low orbit around the parked car rising to a rear three-quarter hero
    t0: 5.5, t1: 7.8,
    orbit: true,
  },
];

const _posA = new THREE.Vector3();
const _posB = new THREE.Vector3();
const _lookA = new THREE.Vector3();
const _lookB = new THREE.Vector3();
let lastFov = 46;

function updateCamera(t) {
  let shot = SHOTS[SHOTS.length - 1];
  for (const s of SHOTS) {
    if (t >= s.t0 && t < s.t1) { shot = s; break; }
  }
  if (shot.orbit) {
    const u = clamp((t - shot.t0) / (shot.t1 - shot.t0), 0, 1);
    const e = easeInOutSine(u);
    const target = _lookA.copy(orbitA.target).lerp(orbitB.target, e);
    const ang = lerp(orbitA.angle, orbitB.angle, e);
    const radius = lerp(orbitA.radius, orbitB.radius, e) + ORBIT_BULGE * Math.sin(Math.PI * u);
    const height = lerp(orbitA.height, orbitB.height, e);
    camera.position.set(
      target.x + Math.sin(ang) * radius,
      height,
      target.z + Math.cos(ang) * radius
    );
    camera.lookAt(target);
    camera.fov = lerp(orbitA.fov, orbitB.fov, e);
  } else {
    const u = clamp((t - shot.t0) / (shot.t1 - shot.t0), 0, 1);
    const e = shot.ease(u);
    _posA.fromArray(shot.posA); _posB.fromArray(shot.posB);
    _lookA.fromArray(shot.lookA); _lookB.fromArray(shot.lookB);
    camera.position.copy(_posA.lerp(_posB, e));
    _lookA.lerp(_lookB, e);
    camera.lookAt(_lookA);
    camera.fov = lerp(shot.fovA, shot.fovB, e);
  }
  if (Math.abs(camera.fov - lastFov) > 0.0001) {
    camera.updateProjectionMatrix();
    lastFov = camera.fov;
  }
}

/* ============================================================
   PER-FRAME UPDATE + RENDER (driven by timeline time)
   ============================================================ */
const LOOP_LEN = 200;
const LOOP_START_Z = 40;

function drawFrame(t) {
  t = clamp(t, 0, DURATION);

  // traffic
  for (const v of vehicles) {
    const dist = v.phase + v.speed * t;
    v.group.position.z = LOOP_START_Z - mod(dist, LOOP_LEN);
    for (const w of v.wheels) w.rotation.x = -dist / v.wheelR;
  }

  // blinking hazard lights on the parked car
  const hb = 0.5 + 0.5 * Math.tanh(12 * Math.sin(2 * Math.PI * 1.35 * t));
  shared.hazard.emissiveIntensity = 0.1 + 3.4 * hb;
  glowMats.hazard.opacity = 0.03 + 0.84 * hb;
  hazardLight.intensity = 6 * hb;

  updateCamera(t);
  renderer.render(scene, camera);
}

/* ============================================================
   GSAP TIMELINE (overlay UI + WebGL clock)
   ============================================================ */
gsap.registerPlugin();
const tl = gsap.timeline({ paused: true, defaults: { ease: "power3.out" } });

tl.fromTo(".hud", { y: -26, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5 }, 0.05);
tl.fromTo(".kicker", { y: 18, opacity: 0, scale: 0.88 }, { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.7)" }, 0.12);
tl.fromTo(".headline", { y: 26, opacity: 0 }, { y: 0, opacity: 1, duration: 0.55 }, 0.18);
tl.fromTo(".subtitle", { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45 }, 0.36);

// subtitle word-emphasis sync with narration
tl.fromTo(".subtitle .r", { color: "#4a3329" }, { color: "#e8503f", duration: 0.18, ease: "power1.out" }, 1.66);
tl.fromTo(".subtitle .a", { color: "#4a3329" }, { color: "#d98500", duration: 0.18, ease: "power1.out" }, 4.76);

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

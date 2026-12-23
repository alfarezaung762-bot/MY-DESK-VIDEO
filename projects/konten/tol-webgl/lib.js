import * as THREE from "three";
import { RoundedBoxGeometry } from "./vendor/RoundedBoxGeometry.js";
export { THREE, RoundedBoxGeometry };

/* ============================================================
   Deterministic helpers
   ============================================================ */
let _seed = 20261219;
export function reseed(seed) { _seed = seed >>> 0; }
export function rnd() {
  _seed = (Math.imul(_seed, 1664525) + 1013904223) >>> 0;
  return _seed / 4294967296;
}
export const rr = (a, b) => a + (b - a) * rnd();
export const pick = (arr) => arr[Math.floor(rnd() * arr.length) % arr.length];
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const mod = (n, m) => ((n % m) + m) % m;
export const wrap = (v, a, b) => a + mod(v - a, b - a);
export const smooth = (t) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const smoother = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
export const easeInOutSine = (t) => -(Math.cos(Math.PI * clamp(t)) - 1) / 2;
export const easeInOutCubic = (t) => { t = clamp(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
export const easeInOutQuad = (t) => { t = clamp(t); return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; };
export const easeOutCubic = (t) => 1 - Math.pow(1 - clamp(t), 3);
export const easeOutQuint = (t) => 1 - Math.pow(1 - clamp(t), 5);
export const easeInQuad = (t) => { t = clamp(t); return t * t; };
export const easeOutBack = (t, s = 1.7) => {
  t = clamp(t);
  const c3 = s + 1;
  return 1 + c3 * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2);
};
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const RAD = Math.PI / 180;
export const sstep = (a, b, v) => smooth(seg(v, a, b));

/* deterministic generator for local recipes */
export function rng(seed) {
  let s = seed >>> 0;
  const f = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
  f.rr = (a, b) => a + (b - a) * f();
  f.pick = (arr) => arr[Math.floor(f() * arr.length) % arr.length];
  return f;
}

/* ============================================================
   Geometry + mesh helpers
   ============================================================ */
export function rbox(w, h, d, r = 0.1, seg = 2) {
  const maxR = Math.min(w, h, d) * 0.48;
  return new RoundedBoxGeometry(w, h, d, seg, Math.min(r, maxR));
}
export function std(color, opts = {}) {
  return new THREE.MeshStandardMaterial({ color, roughness: 0.55, metalness: 0.08, ...opts });
}
export function basic(color, opts = {}) {
  return new THREE.MeshBasicMaterial({ color, ...opts });
}
export function addMesh(parent, geo, mat, x = 0, y = 0, z = 0, o = {}) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(x, y, z);
  if (o.rx) m.rotation.x = o.rx;
  if (o.ry) m.rotation.y = o.ry;
  if (o.rz) m.rotation.z = o.rz;
  if (o.sx !== undefined || o.sy !== undefined || o.sz !== undefined) {
    m.scale.set(o.sx ?? 1, o.sy ?? 1, o.sz ?? 1);
  }
  m.castShadow = o.cast !== false;
  m.receiveShadow = o.recv === true;
  parent.add(m);
  return m;
}
export function addSprite(parent, mat, x, y, z, s = 1, sy = null) {
  const sp = new THREE.Sprite(mat);
  sp.position.set(x, y, z);
  sp.scale.set(s, sy ?? s, 1);
  parent.add(sp);
  return sp;
}
export function group(parent, x = 0, y = 0, z = 0) {
  const g = new THREE.Group();
  g.position.set(x, y, z);
  if (parent) parent.add(g);
  return g;
}

/* ============================================================
   Canvas textures + signs
   ============================================================ */
export function canvasTex(w, h, draw, o = {}) {
  const c = document.createElement("canvas");
  c.width = w; c.height = h;
  const x = c.getContext("2d");
  draw(x, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = o.aniso ?? 4;
  if (o.repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(o.repeat[0], o.repeat[1]); }
  if (o.nearest) t.magFilter = THREE.NearestFilter;
  return t;
}
export function roundRect(x, rx, ry, w, h, r) {
  x.beginPath();
  x.moveTo(rx + r, ry);
  x.arcTo(rx + w, ry, rx + w, ry + h, r);
  x.arcTo(rx + w, ry + h, rx, ry + h, r);
  x.arcTo(rx, ry + h, rx, ry, r);
  x.arcTo(rx, ry, rx + w, ry, r);
  x.closePath();
}
const FH = 'Fredoka, "Segoe UI", sans-serif';
const FB = 'Nunito, "Segoe UI", sans-serif';

export function makeGlowTexture() {
  return canvasTex(128, 128, (x) => {
    const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
    g.addColorStop(0, "rgba(255,255,255,1)");
    g.addColorStop(0.2, "rgba(255,255,255,0.72)");
    g.addColorStop(0.5, "rgba(255,255,255,0.22)");
    g.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = g; x.fillRect(0, 0, 128, 128);
  });
}

export function makeAsphaltTexture() {
  return canvasTex(256, 256, (x, w, h) => {
    x.fillStyle = "#464d66"; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 2800; i++) {
      const g = 58 + Math.floor(rnd() * 52);
      x.fillStyle = `rgba(${g},${g + 6},${g + 24},${0.16 + rnd() * 0.3})`;
      const s = 1 + rnd() * 2.2;
      x.fillRect(rnd() * w, rnd() * h, s, s);
    }
    for (let i = 0; i < 18; i++) {
      x.fillStyle = `rgba(16,20,36,${0.05 + rnd() * 0.06})`;
      x.fillRect(rnd() * w, rnd() * h, 26 + rnd() * 80, 4 + rnd() * 12);
    }
  }, { repeat: [1, 1] });
}

export function makeSkyTexture() {
  return canvasTex(2048, 1024, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0.0, "#050a1d"); g.addColorStop(0.16, "#0d1942");
    g.addColorStop(0.3, "#293878"); g.addColorStop(0.41, "#6d5098");
    g.addColorStop(0.468, "#dc7e8c"); g.addColorStop(0.496, "#ffbc78");
    g.addColorStop(0.512, "#8f5e76"); g.addColorStop(0.575, "#363d68");
    g.addColorStop(0.75, "#111c39"); g.addColorStop(1.0, "#070c1c");
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    const rg = x.createRadialGradient(720, 520, 10, 720, 520, 460);
    rg.addColorStop(0, "rgba(255,214,150,0.95)");
    rg.addColorStop(0.26, "rgba(255,152,104,0.55)");
    rg.addColorStop(0.6, "rgba(180,86,120,0.2)");
    rg.addColorStop(1, "rgba(60,50,110,0)");
    x.fillStyle = rg; x.fillRect(0, 0, w, h);
    const rg2 = x.createRadialGradient(1620, 518, 4, 1620, 518, 320);
    rg2.addColorStop(0, "rgba(255,180,136,0.42)");
    rg2.addColorStop(1, "rgba(255,180,136,0)");
    x.fillStyle = rg2; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 300; i++) {
      const sx = rnd() * w, sy = rnd() * rnd() * 400;
      x.fillStyle = `rgba(255,244,226,${0.2 + rnd() * 0.7})`;
      x.beginPath(); x.arc(sx, sy, 0.6 + rnd() * 1.4, 0, Math.PI * 2); x.fill();
    }
    for (let i = 0; i < 16; i++) {
      const cx = rnd() * w, cy = 360 + rnd() * 160, rx = 130 + rnd() * 280, ry = 8 + rnd() * 20;
      const cg = x.createRadialGradient(cx, cy, 0, cx, cy, rx);
      cg.addColorStop(0, `rgba(255,${150 + Math.floor(rnd() * 60)},150,${0.08 + rnd() * 0.1})`);
      cg.addColorStop(1, "rgba(255,160,150,0)");
      x.save(); x.translate(cx, cy); x.scale(1, ry / rx); x.translate(-cx, -cy);
      x.fillStyle = cg; x.beginPath(); x.arc(cx, cy, rx, 0, Math.PI * 2); x.fill(); x.restore();
    }
  });
}

export function makeWindowsTexture(repeat = [2, 2]) {
  return canvasTex(64, 128, (x) => {
    x.fillStyle = "#111a36"; x.fillRect(0, 0, 64, 128);
    for (let row = 0; row < 16; row++) for (let col = 0; col < 5; col++) {
      const lit = rnd() < 0.36;
      x.fillStyle = lit ? (rnd() < 0.75 ? "#ffd27a" : "#9fd8ff") : "#1d294b";
      x.globalAlpha = lit ? 0.6 + rnd() * 0.4 : 0.85;
      x.fillRect(6 + col * 11, 5 + row * 7.6, 6.5, 4.2);
    }
    x.globalAlpha = 1;
  }, { repeat, nearest: true });
}

/* --- round prohibition / speed signs --- */
export function signMat(tex, emissive = 0.3) {
  return new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0xffffff, emissiveIntensity: emissive, roughness: 0.5, metalness: 0.05 });
}

export function makeDiscSign(kind = "speed80") {
  return canvasTex(256, 256, (x) => {
    x.clearRect(0, 0, 256, 256);
    if (kind === "noPark") {
      // blue disc, red ring, red slash, white P
      x.beginPath(); x.arc(128, 128, 124, 0, Math.PI * 2); x.fillStyle = "#1956b8"; x.fill();
      x.lineWidth = 24; x.strokeStyle = "#e23d33"; x.beginPath(); x.arc(128, 128, 110, 0, Math.PI * 2); x.stroke();
      x.fillStyle = "#ffffff"; x.textAlign = "center"; x.textBaseline = "middle";
      x.font = `800 136px ${FB}`; x.fillText("P", 128, 132);
      x.strokeStyle = "#e23d33"; x.lineWidth = 26; x.lineCap = "round";
      x.beginPath(); x.moveTo(54, 54); x.lineTo(202, 202); x.stroke();
      return;
    }
    x.beginPath(); x.arc(128, 128, 124, 0, Math.PI * 2); x.fillStyle = "#f8f4e8"; x.fill();
    x.lineWidth = 26; x.strokeStyle = "#e23d33"; x.beginPath(); x.arc(128, 128, 108, 0, Math.PI * 2); x.stroke();
    x.fillStyle = "#ffffff";
    if (kind === "speed80" || kind === "speed60") {
      x.fillStyle = "#1a2233";
      x.textAlign = "center"; x.textBaseline = "middle";
      x.font = `700 112px ${FH}`;
      x.fillText(kind === "speed80" ? "80" : "60", 128, 118);
      x.font = `800 27px ${FB}`; x.fillText("KM/JAM", 128, 184);
    } else if (kind === "noentry") {
      x.fillStyle = "#e23d33"; x.beginPath(); x.arc(128, 128, 96, 0, Math.PI * 2); x.fill();
      x.fillStyle = "#ffffff"; roundRect(x, 42, 110, 172, 36, 10); x.fill();
    } else {
      // white disc with red slash + simple pictograms
      x.fillStyle = "#1d2638";
      if (kind === "pedestrian") {
        x.beginPath(); x.arc(130, 68, 18, 0, Math.PI * 2); x.fill();
        roundRect(x, 116, 88, 28, 62, 10); x.fill();
        x.lineWidth = 17; x.lineCap = "round"; x.strokeStyle = "#1d2638";
        x.beginPath(); x.moveTo(124, 145); x.lineTo(102, 194); x.moveTo(140, 146); x.lineTo(160, 192); x.stroke();
        x.beginPath(); x.moveTo(120, 102); x.lineTo(86, 132); x.moveTo(142, 102); x.lineTo(176, 126); x.stroke();
      } else if (kind === "bike") {
        x.lineWidth = 12; x.strokeStyle = "#1d2638";
        x.beginPath(); x.arc(80, 160, 36, 0, Math.PI * 2); x.stroke();
        x.beginPath(); x.arc(178, 160, 36, 0, Math.PI * 2); x.stroke();
        x.beginPath(); x.moveTo(80, 160); x.lineTo(118, 100); x.lineTo(160, 100); x.lineTo(178, 160);
        x.moveTo(118, 100); x.lineTo(140, 160); x.lineTo(80, 160); x.stroke();
      } else if (kind === "truck") {
        roundRect(x, 58, 118, 124, 62, 10); x.fill();
        roundRect(x, 174, 92, 50, 88, 10); x.fill();
        x.beginPath(); x.arc(92, 184, 22, 0, Math.PI * 2); x.fill();
        x.beginPath(); x.arc(182, 184, 22, 0, Math.PI * 2); x.fill();
      } else if (kind === "phone") {
        roundRect(x, 88, 62, 80, 132, 14); x.fill();
        x.fillStyle = "#f8f4e8"; roundRect(x, 100, 78, 56, 92, 6); x.fill();
      } else if (kind === "bottle") {
        roundRect(x, 108, 94, 40, 104, 12); x.fill();
        roundRect(x, 118, 58, 20, 40, 6); x.fill();
      }
      // red slash
      x.strokeStyle = "#e23d33"; x.lineWidth = 24; x.lineCap = "round";
      x.beginPath(); x.moveTo(52, 52); x.lineTo(204, 204); x.stroke();
    }
  });
}

export function makeRectSign(lines, o = {}) {
  const { w = 512, h = 256, bg = "#123f9c", fg = "#ffffff", accent = "#ffd257", border = "#f4f8f0", title = "", sub = "" } = o;
  return canvasTex(w, h, (x) => {
    x.fillStyle = bg; roundRect(x, 4, 4, w - 8, h - 8, Math.min(w, h) * 0.12); x.fill();
    x.lineWidth = Math.max(8, w * 0.018); x.strokeStyle = border;
    roundRect(x, 16, 16, w - 32, h - 32, Math.min(w, h) * 0.09); x.stroke();
    x.textAlign = "center"; x.textBaseline = "middle";
    let cy = h / 2;
    if (sub) {
      x.fillStyle = accent; x.font = `800 ${Math.floor(h * 0.15)}px ${FB}`;
      x.fillText(sub, w / 2, h * 0.24);
      cy = h * 0.58;
    }
    x.fillStyle = fg;
    const size = lines.length > 1 ? Math.floor(h * 0.23) : Math.floor(h * 0.32);
    x.font = `700 ${size}px ${FH}`;
    lines.forEach((ln, i) => x.fillText(ln, w / 2, cy + (i - (lines.length - 1) / 2) * size * 1.08));
  });
}

export function makeGantryTex(title, sub, o = {}) {
  const { bg = "#0f8a66", accent = "#ffe08a" } = o;
  return canvasTex(1024, 320, (x) => {
    x.fillStyle = bg; roundRect(x, 8, 8, 1008, 304, 36); x.fill();
    x.lineWidth = 14; x.strokeStyle = "#f4f8f0"; roundRect(x, 26, 26, 972, 268, 26); x.stroke();
    x.fillStyle = "#ffffff"; x.textAlign = "center"; x.textBaseline = "middle";
    x.font = `700 122px ${FH}`; x.fillText(title, 512, 122);
    x.font = `800 60px ${FB}`; x.fillStyle = accent; x.fillText(sub, 512, 234);
  });
}

export function makeBillboardTexture(main = "BAHU JALAN", second = "KHUSUS DARURAT", footer = "DILARANG BERHENTI DI BAHU JALAN", header = "INGAT!") {
  return canvasTex(1024, 512, (x) => {
    const g = x.createLinearGradient(0, 0, 0, 512);
    g.addColorStop(0, "#13285c"); g.addColorStop(1, "#0a1638");
    x.fillStyle = g; x.fillRect(0, 0, 1024, 512);
    x.fillStyle = "#f7a600"; x.fillRect(0, 0, 1024, 86);
    x.fillStyle = "#2a1a00"; x.font = `700 54px ${FH}`; x.textAlign = "left"; x.textBaseline = "middle";
    x.fillText(header, 46, 46);
    x.textAlign = "right"; x.font = `800 34px ${FB}`; x.fillText("KESELAMATAN BERKENDARA", 978, 46);
    x.textAlign = "center"; x.fillStyle = "#ffffff"; x.font = `700 124px ${FH}`; x.fillText(main, 512, 200);
    x.fillStyle = "#ffcc4d"; x.font = `700 98px ${FH}`; x.fillText(second, 512, 330);
    x.strokeStyle = "rgba(255,255,255,0.32)"; x.lineWidth = 3;
    x.beginPath(); x.moveTo(130, 416); x.lineTo(894, 416); x.stroke();
    x.fillStyle = "#cfe0ff"; x.font = `800 37px ${FB}`; x.fillText(footer, 512, 462);
    x.strokeStyle = "#f4f8f0"; x.lineWidth = 12; x.strokeRect(14, 14, 996, 484);
  });
}

export function textTex(drawFn, w = 1024, h = 512) {
  return canvasTex(w, h, (x) => {
    x.textAlign = "center"; x.textBaseline = "middle";
    drawFn(x, w, h, FH, FB);
  });
}

import * as THREE from "three";
import { RoundedBoxGeometry } from "./vendor/RoundedBoxGeometry.js";
export { THREE, RoundedBoxGeometry };

/* Deterministic math helpers */
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const mod = (n, m) => ((n % m) + m) % m;
export const smooth = (t) => { t = clamp(t); return t * t * (3 - 2 * t); };
export const easeInOutSine = (t) => -(Math.cos(Math.PI * clamp(t)) - 1) / 2;
export const easeInOutCubic = (t) => { t = clamp(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
export const easeInCubic = (t) => { t = clamp(t); return t * t * t; };
export const easeOutCubic = (t) => 1 - Math.pow(1 - clamp(t), 3);
export const easeOutQuart = (t) => 1 - Math.pow(1 - clamp(t), 4);
export const easeOutExpo = (t) => { t = clamp(t); return t === 1 ? 1 : 1 - Math.pow(2, -10 * t); };
export const easeOutBack = (t, s = 1.65) => {
  t = clamp(t);
  const c3 = s + 1;
  return 1 + c3 * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2);
};
export const easeOutBackSoft = (t) => easeOutBack(t, 1.15);
export const tapRecoil = (p) => (p <= 0 || p >= 1) ? 1 : 1 - Math.sin(p * Math.PI) * 0.022;
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const lerpRect = (a, b, t) => ({
  x: lerp(a.x, b.x, t),
  y: lerp(a.y, b.y, t),
  w: lerp(a.w, b.w, t),
  h: lerp(a.h, b.h, t),
  r: lerp(a.r ?? 22, b.r ?? 22, t),
});
export const screenToLocal = (px, py) => ({
  x: ((px / 540) - 0.5) * 1.99,
  y: (0.5 - (py / 1140)) * 4.30,
});
export const RAD = Math.PI / 180;

export function rng(seed) {
  let s = seed >>> 0;
  const f = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
  f.rr = (a, b) => a + (b - a) * f();
  return f;
}

export function rbox(w, h, d, r = 0.08, s = 3) {
  const maxR = Math.min(w, h, d) * 0.48;
  return new RoundedBoxGeometry(w, h, d, s, Math.min(r, maxR));
}

export function std(color, opts = {}) {
  return new THREE.MeshStandardMaterial({ color, roughness: 0.46, metalness: 0.08, ...opts });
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

export function loadImage(url) {
  return new Promise((resolve) => {
    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => resolve(img);
    img.onerror = () => resolve(null);
    img.src = url;
  });
}

export function roundRect(ctx, x, y, w, h, r) {
  const rr = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + rr, y);
  ctx.arcTo(x + w, y, x + w, y + h, rr);
  ctx.arcTo(x + w, y + h, x, y + h, rr);
  ctx.arcTo(x, y + h, x, y, rr);
  ctx.arcTo(x, y, x + w, y, rr);
  ctx.closePath();
}

export function canvasTex(w, h, draw, o = {}) {
  const s = o.scale ?? 1.5;
  const c = document.createElement("canvas");
  c.width = Math.round(w * s);
  c.height = Math.round(h * s);
  const ctx = c.getContext("2d");
  if (s !== 1) ctx.scale(s, s);
  draw(ctx, w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = o.aniso ?? 8;
  return t;
}

export function makeGlowTexture() {
  return canvasTex(128, 128, (ctx) => {
    const g = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
    g.addColorStop(0, "rgba(255,255,255,1)");
    g.addColorStop(0.25, "rgba(255,244,214,0.75)");
    g.addColorStop(0.55, "rgba(255,190,100,0.22)");
    g.addColorStop(1, "rgba(255,160,60,0)");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 128, 128);
  }, { scale: 1 });
}

export function makeStudioSkyTexture() {
  return canvasTex(1024, 1024, (ctx, w, h) => {
    const g = ctx.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0.0, "#fffdf9");
    g.addColorStop(0.32, "#fff8eb");
    g.addColorStop(0.66, "#fff1da");
    g.addColorStop(1.0, "#ffebd0");
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, w, h);

    // Delicate warm golden sunlit aura behind center
    const rg = ctx.createRadialGradient(w * 0.54, h * 0.48, 24, w * 0.54, h * 0.48, w * 0.50);
    rg.addColorStop(0, "rgba(255, 188, 92, 0.28)");
    rg.addColorStop(0.5, "rgba(255, 206, 132, 0.12)");
    rg.addColorStop(1, "rgba(255, 210, 145, 0)");
    ctx.fillStyle = rg;
    ctx.fillRect(0, 0, w, h);

    // Soft mint-teal fresh highlight at lower-left
    const tg = ctx.createRadialGradient(w * 0.18, h * 0.62, 10, w * 0.18, h * 0.62, w * 0.30);
    tg.addColorStop(0, "rgba(77, 182, 172, 0.12)");
    tg.addColorStop(1, "rgba(77, 182, 172, 0)");
    ctx.fillStyle = tg;
    ctx.fillRect(0, 0, w, h);
  }, { scale: 1 });
}

export function drawImageCover(ctx, img, x, y, w, h) {
  if (!img) return;
  const ir = img.width / img.height;
  const br = w / h;
  let sx = 0, sy = 0, sw = img.width, sh = img.height;
  if (ir > br) {
    sw = img.height * br;
    sx = (img.width - sw) / 2;
  } else {
    sh = img.width / br;
    sy = (img.height - sh) / 2;
  }
  ctx.drawImage(img, sx, sy, sw, sh, x, y, w, h);
}

export function drawImageContain(ctx, img, x, y, w, h) {
  if (!img) return;
  const s = Math.min(w / img.width, h / img.height);
  const dw = img.width * s;
  const dh = img.height * s;
  ctx.drawImage(img, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh);
}

// Tekstur canvas: jam dinding, langit jendela, feed HP generik (tanpa logo pihak ketiga), kain, lencana "!".
import * as THREE from "three";
import { clamp, lerp, seg, smooth } from "./util.js";

export function makeClockFaceTex() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const ctx = c.getContext("2d");
  ctx.clearRect(0, 0, 512, 512);
  ctx.fillStyle = "#fffdf8";
  ctx.beginPath();
  ctx.arc(256, 256, 248, 0, Math.PI * 2);
  ctx.fill();

  for (let i = 0; i < 60; i++) {
    const a = (i / 60) * Math.PI * 2 - Math.PI / 2;
    const major = i % 5 === 0;
    const r0 = major ? 200 : 218;
    const r1 = 236;
    ctx.strokeStyle = major ? "#2b2824" : "#b4ada2";
    ctx.lineWidth = major ? 10 : 4;
    ctx.lineCap = "round";
    ctx.beginPath();
    ctx.moveTo(256 + Math.cos(a) * r0, 256 + Math.sin(a) * r0);
    ctx.lineTo(256 + Math.cos(a) * r1, 256 + Math.sin(a) * r1);
    ctx.stroke();
  }

  ctx.fillStyle = "#2b2824";
  ctx.font = "700 52px Fredoka, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  const nums = [
    ["12", 0], ["3", Math.PI / 2], ["6", Math.PI], ["9", -Math.PI / 2],
  ];
  for (const [n, ang] of nums) {
    const a = ang - Math.PI / 2;
    ctx.fillText(n, 256 + Math.cos(a) * 158, 256 + Math.sin(a) * 158);
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  return tex;
}

/* Bright sunlit afternoon -> golden hour -> soft light-lavender dusk window sky */
export function makeSkyCanvas() {
  const c = document.createElement("canvas");
  c.width = 512;
  c.height = 512;
  const ctx = c.getContext("2d");
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;

  const rgb = (a, b, t) =>
    `rgb(${Math.round(lerp(a[0], b[0], t))},${Math.round(lerp(a[1], b[1], t))},${Math.round(lerp(a[2], b[2], t))})`;

  let lastP = -1;
  function update(p) {
    const q = Math.round(p * 100) / 100;
    if (q === lastP) return;
    lastP = q;

    const top = q < 0.55
      ? rgb([120, 198, 255], [244, 182, 142], q / 0.55)
      : rgb([244, 182, 142], [108, 128, 188], (q - 0.55) / 0.45);
    const bot = q < 0.55
      ? rgb([255, 246, 218], [255, 210, 142], q / 0.55)
      : rgb([255, 210, 142], [174, 186, 224], (q - 0.55) / 0.45);

    const g = ctx.createLinearGradient(0, 0, 0, 512);
    g.addColorStop(0, top);
    g.addColorStop(1, bot);
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, 512, 512);

    // Sun drifting downward across window pane
    const sunY = lerp(128, 430, clamp(q * 1.15, 0, 1));
    const sunX = lerp(142, 265, q);
    const sunOp = clamp(1 - seg(q, 0.72, 1.0), 0, 1);
    if (sunOp > 0.01) {
      ctx.save();
      ctx.globalAlpha = sunOp;
      const sg = ctx.createRadialGradient(sunX, sunY, 12, sunX, sunY, 110);
      sg.addColorStop(0, "rgba(255,250,224,1)");
      sg.addColorStop(0.42, "rgba(255,212,130,0.68)");
      sg.addColorStop(1, "rgba(255,212,130,0)");
      ctx.fillStyle = sg;
      ctx.fillRect(0, 0, 512, 512);
      ctx.restore();
    }

    // Soft puffy daytime clouds
    ctx.save();
    ctx.globalAlpha = lerp(0.86, 0.36, q);
    ctx.fillStyle = "#fffaf0";
    const drift = q * 58;
    const drawCloud = (cx, cy, s) => {
      ctx.beginPath();
      ctx.arc(cx, cy, 34 * s, 0, Math.PI * 2);
      ctx.arc(cx + 30 * s, cy - 10 * s, 30 * s, 0, Math.PI * 2);
      ctx.arc(cx + 62 * s, cy, 26 * s, 0, Math.PI * 2);
      ctx.fill();
    };
    drawCloud(270 + drift, 180, 0.9);
    drawCloud(68 + drift * 0.6, 290, 0.74);
    ctx.restore();

    // Soft crescent moon appearing gently as afternoon fades to dusk
    const moonA = smooth(seg(q, 0.60, 0.98));
    if (moonA > 0.01) {
      ctx.save();
      ctx.globalAlpha = moonA;
      ctx.fillStyle = "#fff8d6";
      ctx.beginPath();
      ctx.arc(380, 128, 36, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = top;
      ctx.beginPath();
      ctx.arc(395, 118, 31, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }
    tex.needsUpdate = true;
  }
  update(0);
  return { tex, update };
}

/* Crisp generic vertical short-video/photo feed screen (ZERO third-party logos!) */
export function makeFeedCanvas() {
  const c = document.createElement("canvas");
  c.width = 384;
  c.height = 768;
  const ctx = c.getContext("2d");
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;

  const cards = [
    ["#ff7e5f", "#feb47b", "Travel Vlog"],
    ["#667eea", "#764ba2", "Klip Lucu"],
    ["#11998e", "#38ef7d", "Resep Cepat"],
    ["#f953c6", "#b91d73", "Shorts Harian"],
    ["#2193b0", "#6dd5ed", "Tips Santai"],
  ];

  function drawCard(y, idx) {
    const [c1, c2, label] = cards[idx % cards.length];
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, y, 384, 768);

    ctx.fillStyle = c1;
    ctx.beginPath();
    ctx.arc(42, y + 66, 22, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#22242a";
    ctx.fillRect(78, y + 52, 138, 14);
    ctx.fillStyle = "#a0a6b2";
    ctx.fillRect(78, y + 74, 86, 10);

    const my = y + 104, mh = 512;
    const g = ctx.createLinearGradient(0, my, 384, my + mh);
    g.addColorStop(0, c1);
    g.addColorStop(1, c2);
    ctx.fillStyle = g;
    ctx.beginPath();
    ctx.roundRect(14, my, 356, mh, 24);
    ctx.fill();

    ctx.fillStyle = "rgba(255,255,255,0.18)";
    ctx.beginPath();
    ctx.arc(192, my + 240, 108, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "rgba(255,255,255,0.92)";
    ctx.beginPath();
    ctx.moveTo(166, my + 202);
    ctx.lineTo(234, my + 240);
    ctx.lineTo(166, my + 278);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = "rgba(0,0,0,0.38)";
    ctx.beginPath();
    ctx.roundRect(30, my + 22, 152, 38, 19);
    ctx.fill();
    ctx.fillStyle = "#ffffff";
    ctx.font = "700 20px Nunito, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(label, 106, my + 42);

    for (let i = 0; i < 3; i++) {
      ctx.fillStyle = "rgba(255,255,255,0.88)";
      ctx.beginPath();
      ctx.arc(334, my + 290 + i * 64, 18, 0, Math.PI * 2);
      ctx.fill();
    }

    ctx.fillStyle = "#ef5350";
    ctx.beginPath();
    ctx.arc(42, y + 648, 14, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#d0d5dd";
    ctx.beginPath();
    ctx.arc(88, y + 648, 14, 0, Math.PI * 2);
    ctx.arc(134, y + 648, 14, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = "#343742";
    ctx.fillRect(24, y + 682, 230, 14);
    ctx.fillStyle = "#9aa0ac";
    ctx.fillRect(24, y + 706, 165, 11);
    ctx.fillStyle = "#f1f3f6";
    ctx.fillRect(0, y + 744, 384, 24);
  }

  function drawPhoneChrome(clockStr) {
    ctx.fillStyle = "rgba(255,255,255,0.96)";
    ctx.fillRect(0, 0, 384, 38);
    ctx.fillStyle = "#22242a";
    ctx.font = "800 18px Nunito, sans-serif";
    ctx.textAlign = "left";
    ctx.textBaseline = "middle";
    ctx.fillText(clockStr, 22, 20);
    ctx.fillStyle = "#181a24";
    ctx.beginPath();
    ctx.arc(192, 19, 7, 0, Math.PI * 2);
    ctx.fill();
    // Battery indicator drains slightly over 2 hours!
    ctx.strokeStyle = "#22242a";
    ctx.lineWidth = 2;
    ctx.strokeRect(330, 12, 30, 15);
    ctx.fillStyle = clockStr.startsWith("17") ? "#ef5350" : "#43a047";
    const fillW = clockStr.startsWith("17") ? 7 : (clockStr.startsWith("16") ? 16 : 24);
    ctx.fillRect(332, 14, fillW, 11);
  }

  function update(scrollPos, totalMinutes = 0) {
    const idx = Math.floor(scrollPos);
    const frac = scrollPos - idx;
    const offY = -frac * 768;
    drawCard(offY, idx);
    drawCard(offY + 768, idx + 1);
    const mTotal = 15 * 60 + Math.round(clamp(totalMinutes, 0, 120));
    const hh = String(Math.floor(mTotal / 60)).padStart(2, "0");
    const mm = String(mTotal % 60).padStart(2, "0");
    drawPhoneChrome(`${hh}:${mm}`);
    tex.needsUpdate = true;
  }
  update(0, 0);
  return { tex, update };
}

export function makeFabricTex(baseHex, lineHex) {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  ctx.fillStyle = baseHex;
  ctx.fillRect(0, 0, 256, 256);
  ctx.strokeStyle = lineHex;
  ctx.lineWidth = 3;
  for (let i = 0; i < 256; i += 16) {
    ctx.beginPath();
    ctx.moveTo(0, i);
    ctx.lineTo(256, i);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(i, 0);
    ctx.lineTo(i, 256);
    ctx.stroke();
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(6, 5);
  return tex;
}

export function makeShockTex() {
  const c = document.createElement("canvas");
  c.width = 256;
  c.height = 256;
  const ctx = c.getContext("2d");
  ctx.clearRect(0, 0, 256, 256);
  ctx.fillStyle = "#ef5350";
  ctx.beginPath();
  ctx.arc(128, 128, 104, 0, Math.PI * 2);
  ctx.fill();
  ctx.lineWidth = 14;
  ctx.strokeStyle = "#ffffff";
  ctx.stroke();
  ctx.fillStyle = "#ffffff";
  ctx.font = "700 144px Fredoka, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText("!", 128, 134);
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

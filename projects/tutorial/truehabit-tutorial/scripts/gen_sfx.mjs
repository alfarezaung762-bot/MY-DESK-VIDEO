import fs from "node:fs";
import path from "node:path";

const SR = 44100;
const OUT_DIR = path.resolve("assets/sfx");
fs.mkdirSync(OUT_DIR, { recursive: true });

function writeWav(name, samples) {
  const n = samples.length;
  const buf = Buffer.alloc(44 + n * 2);
  buf.write("RIFF", 0);
  buf.writeUInt32LE(36 + n * 2, 4);
  buf.write("WAVE", 8);
  buf.write("fmt ", 12);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(1, 22);
  buf.writeUInt32LE(SR, 24);
  buf.writeUInt32LE(SR * 2, 28);
  buf.writeUInt16LE(2, 32);
  buf.writeUInt16LE(16, 34);
  buf.write("data", 36);
  buf.writeUInt32LE(n * 2, 40);
  let peak = 0;
  for (let i = 0; i < n; i++) peak = Math.max(peak, Math.abs(samples[i]));
  const gain = peak > 0.001 ? Math.min(1, 0.88 / peak) : 1;
  for (let i = 0; i < n; i++) {
    const v = Math.max(-1, Math.min(1, samples[i] * gain));
    buf.writeInt16LE(Math.round(v * 32767), 44 + i * 2);
  }
  const outPath = path.join(OUT_DIR, name);
  fs.writeFileSync(outPath, buf);
  console.log(`wrote ${name} (${(n / SR).toFixed(2)}s)`);
}

function makeBuf(sec) {
  return new Float32Array(Math.floor(SR * sec));
}

// Deterministic PRNG for noise whoosh
let seed = 1337;
function rnd() {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return (seed / 4294967296) * 2 - 1;
}

// 1. Soft filtered air whoosh (~0.45s)
{
  const b = makeBuf(0.45);
  let lp = 0, hp = 0, prev = 0;
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    const u = t / 0.45;
    const env = Math.sin(Math.PI * u) * Math.pow(Math.sin(Math.PI * u), 0.7);
    const n = rnd();
    const cut = 0.04 + 0.16 * Math.sin(Math.PI * u);
    lp += (n - lp) * cut;
    hp = lp - prev * 0.88;
    prev = lp;
    b[i] = hp * env * 0.9;
  }
  writeWav("whoosh.wav", b);
}

// 2. Crisp UI tap (~0.14s)
{
  const b = makeBuf(0.14);
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 48) * Math.min(1, t * 400);
    const f = 920 * Math.exp(-t * 14) + 260;
    b[i] = Math.sin(2 * Math.PI * f * t) * env * 0.8 + Math.sin(2 * Math.PI * 1850 * t) * Math.exp(-t * 95) * 0.25;
  }
  writeWav("tap.wav", b);
}

// 3. Warm marimba/bubble pop (~0.20s)
{
  const b = makeBuf(0.20);
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 24) * Math.min(1, t * 350);
    const f = 440 + 460 * (1 - Math.exp(-t * 32));
    b[i] = (Math.sin(2 * Math.PI * f * t) + 0.22 * Math.sin(4 * Math.PI * f * t)) * env;
  }
  writeWav("pop.wav", b);
}

// 4. Solid latch lock (~0.28s)
{
  const b = makeBuf(0.28);
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    const c1 = Math.exp(-t * 58) * Math.sin(2 * Math.PI * (340 - t * 280) * t);
    const t2 = t - 0.07;
    const c2 = t2 > 0 ? Math.exp(-t2 * 42) * Math.sin(2 * Math.PI * 220 * t2) * 0.9 : 0;
    const click = t2 > 0 ? Math.exp(-t2 * 140) * Math.sin(2 * Math.PI * 1600 * t2) * 0.35 : 0;
    b[i] = c1 * 0.75 + c2 + click;
  }
  writeWav("lock.wav", b);
}

// 5. Ascending bright unlock chime (~0.42s)
{
  const b = makeBuf(0.42);
  const notes = [
    { f: 587.33, t0: 0.0 },
    { f: 880.0, t0: 0.09 },
  ];
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    let s = 0;
    for (const n of notes) {
      const dt = t - n.t0;
      if (dt < 0) continue;
      const env = Math.exp(-dt * 10) * Math.min(1, dt * 260);
      s += (Math.sin(2 * Math.PI * n.f * dt) + 0.3 * Math.sin(4 * Math.PI * n.f * dt)) * env;
    }
    b[i] = s * 0.6;
  }
  writeWav("unlock.wav", b);
}

// 6. Gentle two-pulse TrueHabit alarm chime (~1.35s)
{
  const b = makeBuf(1.35);
  const pulses = [
    { t0: 0.0, f: 659.25 },
    { t0: 0.16, f: 880.0 },
    { t0: 0.66, f: 659.25 },
    { t0: 0.82, f: 880.0 },
  ];
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    let s = 0;
    for (const p of pulses) {
      const dt = t - p.t0;
      if (dt < 0) continue;
      const env = Math.exp(-dt * 6.5) * Math.min(1, dt * 240);
      s += (Math.sin(2 * Math.PI * p.f * dt) + 0.25 * Math.sin(4 * Math.PI * p.f * dt) + 0.08 * Math.sin(6 * Math.PI * p.f * dt)) * env;
    }
    b[i] = s * 0.5;
  }
  writeWav("alarm.wav", b);
}

// 7. Warm C-E-G-C sparkle success chord (~0.70s)
{
  const b = makeBuf(0.70);
  const notes = [
    { f: 523.25, t0: 0.0 },
    { f: 659.25, t0: 0.06 },
    { f: 783.99, t0: 0.12 },
    { f: 1046.5, t0: 0.18 },
  ];
  for (let i = 0; i < b.length; i++) {
    const t = i / SR;
    let s = 0;
    for (const n of notes) {
      const dt = t - n.t0;
      if (dt < 0) continue;
      const env = Math.exp(-dt * 5.2) * Math.min(1, dt * 220);
      s += (Math.sin(2 * Math.PI * n.f * dt) + 0.2 * Math.sin(4 * Math.PI * n.f * dt)) * env;
    }
    b[i] = s * 0.42;
  }
  writeWav("success.wav", b);
}

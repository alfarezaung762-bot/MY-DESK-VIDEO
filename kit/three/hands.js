// Anatomi tangan sebagai daftar kapsul meruncing (lihat sdf.js). Satu daftar = satu kulit utuh.
import { V } from "./util.js";
import { cone } from "./sdf.js";

// Ukuran dasar dibuat untuk HP berskala 0.72; k menskalakan posisi (ikut lebar HP), rk menskalakan tebal.
const WRIST = [0.3, -0.61, -0.085];
const BASE = [0.34, -0.425, -0.004];
const BONE = [0.19, 0.15]; // pangkal -> buku, buku -> ujung
const at = ([x, y, z], k) => V(x * k, y * k, z * k);

/** Pergelangan tangan yang memegang HP, dalam koordinat lokal HP. */
export const gripWrist = (k = 1) => at(WRIST, k);

/** Posisi buku jempol untuk ujung jempol tertentu (IK dua tulang, menekuk ke luar). */
export function thumbJoint(tip, k = 1) {
  const base = at(BASE, k);
  const l1 = BONE[0] * k, l2 = BONE[1] * k;
  const dir = tip.clone().sub(base);
  const d = Math.min(dir.length(), (l1 + l2) * 0.995);
  dir.normalize();
  const out = V(0.72, -0.1, 0.62);
  out.addScaledVector(dir, -out.dot(dir)).normalize();
  const a = (l1 ** 2 - l2 ** 2 + d * d) / (2 * d);
  const h = Math.sqrt(Math.max(l1 ** 2 - a * a, 0));
  return base.addScaledVector(dir, a).addScaledVector(out, h);
}

/**
 * Tangan kanan menggenggam HP dari belakang: telapak, 4 jari yang membungkus tepi kiri, dan jempol di layar.
 * tip = ujung jempol; armDir = arah dari pergelangan ke siku (keduanya lokal HP).
 */
export function gripShapes(tip, armDir, k = 1, rk = 1) {
  const P = (x, y, z) => V(x * k, y * k, z * k);
  const C = (p, q, r1, r2, blend) => cone(p, q, r1 * rk, r2 * rk, blend * rk);
  const w = gripWrist(k);
  const shapes = [
    // lengan bawah -> pergelangan (menimpa ujung lengan supaya tanpa sambungan)
    C(w.clone().addScaledVector(armDir, 0.16 * k), w, 0.079, 0.074, 0.03),
    C(w, P(0.225, -0.505, -0.086), 0.074, 0.08, 0.04),
  ];
  // telapak: empat tulang dari pergelangan ke buku-buku jari
  const knuckle = [0, 1, 2, 3].map((i) => [0.14 + i * 0.004, -0.228 - i * 0.07, -0.084]);
  for (const n of knuckle) shapes.push(C(P(0.235, -0.52, -0.086), P(...n), 0.064, 0.042, 0.035));
  // jari: lurus di belakang HP, lalu menekuk membungkus tepi kiri
  knuckle.forEach(([x, y, z], i) => {
    const s = i === 3 ? 0.9 : i === 0 ? 0.97 : 1;
    const root = P(x, y, z);
    const mid = P(x - 0.27 * s, y + 0.014, -0.08);
    const bend = P(x - 0.428 * s, y + 0.02, -0.06);
    const end = P(x - 0.452 * s, y + 0.02, -0.006);
    shapes.push(C(root, mid, 0.038 * s, 0.033 * s, 0.01), C(mid, bend, 0.033 * s, 0.031 * s, 0.006), C(bend, end, 0.031 * s, 0.027 * s, 0.006));
  });
  // pangkal jempol (daging telapak) lalu dua ruas jempol
  const base = at(BASE, k);
  const joint = thumbJoint(tip, k);
  shapes.push(
    C(P(0.27, -0.55, -0.05), P(0.33, -0.445, -0.016), 0.08, 0.062, 0.045),
    C(base, joint, 0.056, 0.042, 0.025),
    C(joint, tip, 0.042, 0.034, 0.012),
  );
  return shapes;
}

/** Tangan terbuka rileks: pergelangan di (0,0,0), jari mengarah +y. */
export function openShapes() {
  const shapes = [cone(V(0, -0.028, 0), V(0, 0, 0), 0.056, 0.056, 0.02), cone(V(0, 0, 0), V(0, 0.075, 0), 0.056, 0.05, 0.035)];
  [[-0.052, 0.92], [-0.017, 1.05], [0.019, 1], [0.054, 0.82]].forEach(([x, s]) => {
    const k = V(x * 0.9, 0.095, 0);
    const mid = V(x, 0.095 + 0.085 * s, 0.008);
    const end = V(x * 1.08, 0.095 + 0.14 * s, 0.026);
    shapes.push(cone(V(x * 0.4, 0.015, 0), k, 0.035, 0.026, 0.03), cone(k, mid, 0.022, 0.0185, 0.008), cone(mid, end, 0.0185, 0.016, 0.005));
  });
  shapes.push(cone(V(0.025, 0.01, 0.005), V(0.08, 0.06, 0.02), 0.038, 0.027, 0.03), cone(V(0.08, 0.06, 0.02), V(0.102, 0.128, 0.03), 0.026, 0.018, 0.008));
  return shapes;
}

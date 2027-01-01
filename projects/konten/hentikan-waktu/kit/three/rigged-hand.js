// Tangan bertulang (25 sendi). Data mesh: hand-data.js (WebXR generic-hand, MIT).
// Ruang tangan: jari +Y, telapak menghadap +Z, jempol +X (tangan kanan), asal di pergelangan, satuan meter.
import * as THREE from "three";
import { clamp } from "./util.js";
import { JOINTS, POSITION, NORMAL, SKIN_INDEX, SKIN_WEIGHT, INDEX } from "./hand-data.js";

const decode = (Type, b64) => new Type(Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)).buffer);
const CHAIN = ["metacarpal", "proximal", "intermediate", "distal", "tip"];
const at = Object.fromEntries(JOINTS.map(([name, x, y, z]) => [name, new THREE.Vector3(x, y, z)]));
const parentOf = (name) => {
  if (name === "wrist") return null;
  const [finger, part] = name.split("-");
  if (part === "metacarpal") return "wrist";
  const chain = CHAIN.filter((p) => at[`${finger}-${p}`]);
  return `${finger}-${chain[chain.indexOf(part) - 1]}`;
};

// sumbu putar tiap sendi: jari menekuk ke telapak (X) dan melebar (Z); jempol punya bidang tekuk sendiri
const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0), Z = new THREE.Vector3(0, 0, 1);
const thumbDir = at["thumb-tip"].clone().sub(at["thumb-proximal"]).normalize();
const thumbBack = new THREE.Vector3(0.67, -0.67, -0.31);
thumbBack.addScaledVector(thumbDir, -thumbBack.dot(thumbDir)).normalize();
const thumbFlex = thumbBack.clone().cross(thumbDir).normalize();
const dof = (finger) => (finger === "thumb"
  ? [
      ["thumb-metacarpal", X, -0.9, 0.9], ["thumb-metacarpal", Y, -1.4, 1.0], ["thumb-metacarpal", Z, -0.65, 0.9],
      ["thumb-proximal", thumbFlex, -0.2, 0.9], ["thumb-distal", thumbFlex, -0.25, 1.1],
    ]
  : [
      [`${finger}-proximal`, X, -0.35, 1.5], [`${finger}-proximal`, Z, -0.35, 0.35],
      [`${finger}-intermediate`, X, 0, 1.7], [`${finger}-distal`, X, 0, 1.2],
    ]);

/** mirror = true untuk tangan kiri. scale = satuan dunia per meter. */
export function createHand(material, { mirror = false, scale = 2.9 } = {}) {
  const geo = new THREE.BufferGeometry();
  geo.setAttribute("position", new THREE.BufferAttribute(decode(Float32Array, POSITION), 3));
  geo.setAttribute("normal", new THREE.BufferAttribute(decode(Float32Array, NORMAL), 3));
  geo.setAttribute("skinIndex", new THREE.BufferAttribute(decode(Uint8Array, SKIN_INDEX), 4));
  geo.setAttribute("skinWeight", new THREE.BufferAttribute(decode(Float32Array, SKIN_WEIGHT), 4));
  geo.setIndex(new THREE.BufferAttribute(decode(Uint16Array, INDEX), 1));

  const bones = {};
  for (const [name] of JOINTS) {
    bones[name] = new THREE.Bone();
    bones[name].name = name;
  }
  for (const [name] of JOINTS) {
    const p = parentOf(name);
    bones[name].position.copy(at[name]);
    if (p) {
      bones[name].position.sub(at[p]);
      bones[p].add(bones[name]);
    }
  }
  const group = new THREE.Group();
  const mesh = new THREE.SkinnedMesh(geo, material);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  mesh.frustumCulled = false;
  mesh.add(bones.wrist);
  const inverse = JOINTS.map(([name]) => new THREE.Matrix4().makeTranslation(-at[name].x, -at[name].y, -at[name].z));
  mesh.bind(new THREE.Skeleton(JOINTS.map(([name]) => bones[name]), inverse), new THREE.Matrix4());
  group.add(mesh);
  group.scale.set(mirror ? -scale : scale, scale, scale);

  const _q = new THREE.Quaternion();
  /** Putar sendi satu jari; q = sudut (rad) sesuai urutan dof(finger). */
  function bend(finger, q) {
    const joints = dof(finger);
    for (const [name] of joints) bones[name].quaternion.identity();
    joints.forEach(([name, axis], i) => bones[name].quaternion.multiply(_q.setFromAxisAngle(axis, q[i])));
  }

  // kinematika maju satu jari dalam ruang tangan (tanpa menyentuh scene): titik tiap sendi, terakhir ujungnya
  function points(finger, q, back) {
    const joints = dof(finger);
    const p = new THREE.Vector3(), r = new THREE.Quaternion(), out = [];
    for (const part of CHAIN) {
      const name = `${finger}-${part}`;
      if (!bones[name]) continue;
      p.add(bones[name].position.clone().applyQuaternion(r));
      out.push(p.clone());
      joints.forEach(([n, axis], i) => { if (n === name) r.multiply(_q.setFromAxisAngle(axis, q[i])); });
    }
    if (back) (finger === "thumb" ? back.copy(thumbBack) : back.set(0, 0, -1)).applyQuaternion(r);
    return out;
  }

  /**
   * Cari sudut sendi supaya ujung jari mencapai target (ruang tangan, meter). Levenberg-Marquardt.
   * rest    = pose alami yang didekati
   * backDir = arah punggung jari yang diinginkan
   * block   = (titik) => kedalaman tembus (meter, 0 bila aman) untuk ruas jari
   * starts  = beberapa titik awal, dipakai saat mencari pose dasar
   */
  function reach(finger, target, rest, { backDir = null, backWeight = 0.35, stiff = 0.05, block = null, starts = [rest] } = {}) {
    const joints = dof(finger), n = joints.length;
    const back = new THREE.Vector3();
    const residual = (a) => {
      const pts = points(finger, a, back);
      const p = pts[pts.length - 1];
      const r = [(p.x - target.x) * 100, (p.y - target.y) * 100, (p.z - target.z) * 100];
      if (backDir) r.push((back.x - backDir.x) * backWeight, (back.y - backDir.y) * backWeight, (back.z - backDir.z) * backWeight);
      if (block) {
        for (let i = 1; i < pts.length; i++) {
          for (const t of [0.25, 0.5, 0.75, 1]) r.push(block(pts[i - 1].clone().lerp(pts[i], t)) * 120);
        }
      }
      a.forEach((v, i) => r.push((v - rest[i]) * stiff));
      return r;
    };
    const dot = (a, b) => a.reduce((sum, v, m) => sum + v * b[m], 0);
    let best = null, bestCost = Infinity;
    for (const start of starts) {
      let q = start.slice(), r0 = residual(q), cost = dot(r0, r0), damp = 0.05;
      for (let it = 0; it < 40 && damp < 1e6; it++) {
        const J = q.map((_, i) => {
          const a = q.slice();
          a[i] += 1e-4;
          return residual(a).map((v, k) => (v - r0[k]) / 1e-4);
        });
        // (JtJ + damp I) dq = -Jt r, eliminasi Gauss
        const A = J.map((ji, i) => [...J.map((jk, k) => dot(ji, jk) + (i === k ? damp : 0)), -dot(ji, r0)]);
        for (let i = 0; i < n; i++) {
          for (let k = i + 1; k < n; k++) {
            const f = A[k][i] / A[i][i];
            for (let m = i; m <= n; m++) A[k][m] -= f * A[i][m];
          }
        }
        const d = new Array(n).fill(0);
        for (let i = n - 1; i >= 0; i--) {
          d[i] = A[i][n];
          for (let m = i + 1; m < n; m++) d[i] -= A[i][m] * d[m];
          d[i] /= A[i][i];
        }
        const next = q.map((v, i) => clamp(v + d[i], joints[i][2], joints[i][3]));
        const r1 = residual(next), c1 = dot(r1, r1);
        if (c1 < cost) {
          const done = cost - c1 < 1e-7;
          [q, r0, cost, damp] = [next, r1, c1, damp * 0.4];
          if (done) break;
        } else damp *= 4;
      }
      if (cost < bestCost) [best, bestCost] = [q, cost];
    }
    bend(finger, best);
    if (typeof window !== "undefined" && window.__reach) {
      const pts = points(finger, best);
      window.__reach.push(`${finger} meleset ${(pts[pts.length - 1].distanceTo(target) * 1000).toFixed(1)} mm  q=${best.map((v) => v.toFixed(2))}`);
    }
    return best;
  }

  /** Posisi ujung jari (ruang tangan) untuk sudut q tanpa mengubah pose. */
  const tipAt = (finger, q) => points(finger, q).pop();

  return { group, mesh, bones, bend, reach, tipAt };
}

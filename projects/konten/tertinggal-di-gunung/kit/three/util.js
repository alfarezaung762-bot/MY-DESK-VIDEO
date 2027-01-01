// Matematika animasi + pembantu mesh yang dipakai semua modul kit.
import * as THREE from "three";

export const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const seg = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
export const smooth = (t) => t * t * (3 - 2 * t);
export const easeOutQuart = (t) => 1 - Math.pow(1 - t, 4);
export const easeOutBack = (t) => {
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
};

export function std(hex, opts = {}) {
  return new THREE.MeshStandardMaterial({
    color: hex,
    roughness: opts.roughness ?? 0.65,
    metalness: opts.metalness ?? 0.04,
    emissive: opts.emissive ?? 0x000000,
    emissiveIntensity: opts.emissiveIntensity ?? 0,
    map: opts.map ?? null,
  });
}

export const V = (x, y, z) => new THREE.Vector3(x, y, z);

// keyframe track: smooth interpolation between [time, value] pairs
export function kf(t, k) {
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) {
    if (t < k[i][0]) return lerp(k[i - 1][1], k[i][1], smooth(seg(t, k[i - 1][0], k[i][0])));
  }
  return k[k.length - 1][1];
}

const _up = new THREE.Vector3(0, 1, 0);
const _limbDir = new THREE.Vector3();
/** Rentangkan silinder setinggi 1 dari titik `from` ke titik `to`. */
export function alignLimb(mesh, from, to) {
  _limbDir.subVectors(to, from);
  const len = _limbDir.length();
  mesh.position.copy(from).addScaledVector(_limbDir, 0.5);
  mesh.scale.set(1, len, 1);
  mesh.quaternion.setFromUnitVectors(_up, _limbDir.normalize());
}
export function part(parent, geo, mat) {
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = true;
  parent.add(m);
  return m;
}
export const ball = (parent, r, mat) => part(parent, new THREE.SphereGeometry(r, 22, 16), mat);
export const tube = (parent, r0, r1, mat) => part(parent, new THREE.CylinderGeometry(r1, r0, 1, 20), mat);

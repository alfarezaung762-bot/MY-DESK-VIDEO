import { THREE, clamp, lerp, easeInOutCubic, easeInOutSine, RAD } from "./lib.js";

const _pA = new THREE.Vector3(), _pB = new THREE.Vector3();
const _lA = new THREE.Vector3(), _lB = new THREE.Vector3();

export function aim(camera, px, py, pz, lx, ly, lz, fov) {
  camera.position.set(px, py, pz);
  camera.lookAt(lx, ly, lz);
  if (fov !== undefined && Math.abs(camera.fov - fov) > 0.0001) {
    camera.fov = fov;
    camera.updateProjectionMatrix();
  }
}

export function lerpShot(camera, lt, s) {
  const u = clamp((lt - s.t0) / Math.max(0.001, s.t1 - s.t0), 0, 1);
  const e = (s.ease || easeInOutCubic)(u);
  _pA.fromArray(s.posA); _pB.fromArray(s.posB);
  _lA.fromArray(s.lookA); _lB.fromArray(s.lookB);
  _pA.lerp(_pB, e); _lA.lerp(_lB, e);
  aim(camera, _pA.x, _pA.y, _pA.z, _lA.x, _lA.y, _lA.z, lerp(s.fovA ?? 40, s.fovB ?? s.fovA ?? 40, e));
}

export function orbitShot(camera, lt, s) {
  const u = clamp((lt - s.t0) / Math.max(0.001, s.t1 - s.t0), 0, 1);
  const e = (s.ease || easeInOutSine)(u);
  _lA.fromArray(s.targetA); _lB.fromArray(s.targetB || s.targetA);
  const tx = lerp(_lA.x, _lB.x, e), ty = lerp(_lA.y, _lB.y, e), tz = lerp(_lA.z, _lB.z, e);
  const ang = lerp(s.angA, s.angB, e) * RAD;
  const rad = lerp(s.radA, s.radB ?? s.radA, e);
  const h = lerp(s.hA, s.hB ?? s.hA, e);
  aim(camera, tx + Math.sin(ang) * rad, h, tz + Math.cos(ang) * rad, tx, ty, tz, lerp(s.fovA ?? 40, s.fovB ?? s.fovA ?? 40, e));
}

export function pickShot(shots, lt, camera) {
  let s = shots[shots.length - 1];
  for (const it of shots) if (lt >= it.t0 && lt < it.t1) { s = it; break; }
  if (s.orbit) orbitShot(camera, lt, s);
  else lerpShot(camera, lt, s);
}

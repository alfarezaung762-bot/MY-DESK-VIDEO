// Lengan sebagai satu selongsong kulit yang tumbuh dari tepi pergelangan mesh tangan sampai masuk ke lengan baju.
import * as THREE from "three";
import { lerp, smooth, clamp } from "./util.js";

/** Tepi tutup di pangkal mesh tangan: titik + normal kulit, urut mengelilingi pergelangan. */
function wristLoop(geo) {
  const pos = geo.attributes.position, nor = geo.attributes.normal, idx = geo.index;
  const point = (i) => new THREE.Vector3().fromBufferAttribute(pos, i);
  const keyOf = (i) => point(i).toArray().map((v) => v.toFixed(5)).join();
  const normals = new Map(); // titik -> normal yang paling menyamping (bukan normal tutup)
  for (let i = 0; i < pos.count; i++) {
    const n = new THREE.Vector3().fromBufferAttribute(nor, i), key = keyOf(i), old = normals.get(key);
    if (!old || Math.abs(n.y) < Math.abs(old.y)) normals.set(key, n);
  }
  const edges = new Map(), keep = [];
  for (let t = 0; t < idx.count; t += 3) {
    const v = [0, 1, 2].map((k) => idx.getX(t + k));
    const [a, b, d] = v.map(point);
    const n = b.clone().sub(a).cross(d.clone().sub(a)).normalize();
    if (n.y > -0.6 || Math.max(a.y, b.y, d.y) > 0.008) { keep.push(...v); continue; } // hanya segitiga tutup
    for (let k = 0; k < 3; k++) {
      const p = keyOf(v[k]), q = keyOf(v[(k + 1) % 3]), key = p < q ? `${p}|${q}` : `${q}|${p}`;
      edges.set(key, (edges.get(key) || 0) + 1);
    }
  }
  const rim = new Set();
  for (const [key, n] of edges) if (n === 1) key.split("|").forEach((p) => rim.add(p));
  if (rim.size < 6) throw new Error("tepi pergelangan tidak ditemukan");
  const pts = [...rim].map((key) => ({ p: new THREE.Vector3(...key.split(",").map(Number)), n: normals.get(key) }));
  const c = pts.reduce((sum, { p }) => sum.add(p), new THREE.Vector3()).divideScalar(pts.length);
  // normal bawaan di tepi tercampur dengan tutupnya (tampak sebagai garis): luruskan ke arah keluar, lalu buang tutupnya
  const outward = new Map();
  for (const it of pts) {
    it.n = new THREE.Vector3(it.p.x - c.x, 0, (it.p.z - c.z) * 1.6).normalize();
    outward.set(it.p.toArray().map((v) => v.toFixed(5)).join(), it.n);
  }
  for (let i = 0; i < pos.count; i++) {
    const n = outward.get(keyOf(i));
    if (n) nor.setXYZ(i, n.x, n.y, n.z);
  }
  geo.setIndex(keep);
  pts.sort((a, b) => Math.atan2(a.p.z - c.z, a.p.x - c.x) - Math.atan2(b.p.z - c.z, b.p.x - c.x));
  return { pts, c };
}

/**
 * radii = [setelah pergelangan, tengah lengan bawah, siku, pangkal lengan atas] dalam satuan dunia.
 * update(siku, bahu) dipanggil setelah posisi tangan frame ini final (matrixWorld terbaru).
 */
export function createArm(scene, material, hand, radii) {
  const { pts, c } = wristLoop(hand.mesh.geometry);
  const cols = pts.length, FORE = 20, BEND = 12, UP = 5, rings = FORE + BEND + UP + 1;
  const angle = pts.map(({ p }) => Math.atan2(p.z - c.z, p.x - c.x));
  const geo = new THREE.BufferGeometry();
  const pos = new THREE.BufferAttribute(new Float32Array(rings * cols * 3), 3);
  geo.setAttribute("position", pos);
  const index = [];
  const flip = hand.group.scale.x < 0;
  for (let i = 0; i < rings - 1; i++) {
    for (let k = 0; k < cols; k++) {
      const a = i * cols + k, b = i * cols + ((k + 1) % cols), d = a + cols, e = b + cols;
      if (flip) index.push(a, d, b, b, d, e);
      else index.push(a, b, d, b, e, d);
    }
  }
  geo.setIndex(index);
  const mesh = new THREE.Mesh(geo, material);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  mesh.frustumCulled = false;
  scene.add(mesh);

  const normalMatrix = new THREE.Matrix3();
  function update(elbow, shoulder) {
    const m = hand.group.matrixWorld;
    const e = m.elements;
    const ax = new THREE.Vector3(e[0], e[1], e[2]).normalize();
    const down = new THREE.Vector3(-e[4], -e[5], -e[6]).normalize();
    const start = c.clone().applyMatrix4(m);
    const corner = Math.min(0.14, elbow.distanceTo(shoulder) * 0.4);
    const inA = elbow.clone().addScaledVector(start.clone().sub(elbow).normalize(), corner);
    const inB = elbow.clone().addScaledVector(shoulder.clone().sub(elbow).normalize(), corner);
    const reach = start.distanceTo(inA);
    const fore = new THREE.CubicBezierCurve3(start, start.clone().addScaledVector(down, reach * 0.2), start.clone().lerp(inA, 0.4), inA) // lurus; tekukan hanya di pergelangan;
    const bend = new THREE.QuadraticBezierCurve3(inA, elbow, inB);

    let x = ax.clone(), prev = down.clone();
    const at = new THREE.Vector3(), dir = new THREE.Vector3(), z = new THREE.Vector3(), v = new THREE.Vector3();
    const turn = new THREE.Quaternion();
    for (let i = 0; i < rings; i++) {
      let r;
      if (i <= FORE) {
        const u = i / FORE;
        fore.getPoint(u, at); fore.getTangent(u, dir);
        r = u < 0.75 ? lerp(radii[0], radii[1], smooth(u / 0.75)) : lerp(radii[1], radii[2], smooth((u - 0.75) / 0.25));
      } else if (i <= FORE + BEND) {
        const u = (i - FORE) / BEND;
        bend.getPoint(u, at); bend.getTangent(u, dir);
        r = lerp(radii[2], (radii[2] + radii[3]) / 2, u);
      } else {
        const u = (i - FORE - BEND) / UP;
        at.lerpVectors(inB, shoulder, u); dir.subVectors(shoulder, inB).normalize();
        r = lerp((radii[2] + radii[3]) / 2, radii[3], u);
      }
      turn.setFromUnitVectors(prev, dir);
      x.applyQuaternion(turn).addScaledVector(dir, -x.dot(dir)).normalize();
      prev.copy(dir);
      z.crossVectors(x, dir).multiplyScalar(flip ? 1 : -1); // sumbu z tangan
      const blend = smooth(clamp(i / (FORE * 0.45), 0, 1));
      for (let k = 0; k < cols; k++) {
        const s = hand.group.scale.y, q = pts[k].p;
        const px = lerp((q.x - c.x) * s, Math.cos(angle[k]) * r, blend);
        const pz = lerp((q.z - c.z) * s, Math.sin(angle[k]) * r, blend);
        if (i === 0) v.copy(q).applyMatrix4(m);
        else v.copy(at).addScaledVector(x, px).addScaledVector(z, pz).addScaledVector(dir, -(q.y - c.y) * s * (1 - blend));
        pos.setXYZ(i * cols + k, v.x, v.y, v.z);
      }
    }
    pos.needsUpdate = true;
    geo.computeVertexNormals();
    // normal cincin pertama = normal mesh tangan, supaya bayangan menyambung mulus
    normalMatrix.getNormalMatrix(m);
    const nor = geo.attributes.normal;
    for (let i = 0; i < 4; i++) {
      for (let k = 0; k < cols; k++) {
        const own = v.fromBufferAttribute(nor, i * cols + k).clone();
        const n = pts[k].n.clone().applyMatrix3(normalMatrix).normalize().lerp(own, i / 4).normalize();
        nor.setXYZ(i * cols + k, n.x, n.y, n.z);
      }
    }
    nor.needsUpdate = true;
  }
  return { mesh, update };
}

// Bentuk organik satu permukaan: gabungan mulus "kapsul meruncing" yang dipoligonkan (surface nets).
// Dipakai untuk tangan dan selimut supaya tidak terlihat seperti bola dan tabung yang ditempel.
import * as THREE from "three";

/** Kapsul meruncing dari a (radius r1) ke b (radius r2). k = kehalusan sambungan dengan bentuk sebelumnya. */
export const cone = (a, b, r1, r2, k = 0.02) => ({ a, b, r1, r2, k });
/** Kotak bersudut bulat: pusat c, setengah ukuran h, radius sudut r. */
export const box = (c, h, r, k = 0.02) => ({ c, h, r, k });

function prepare(shapes, pad) {
  return shapes.map(({ a, b, r1, r2, k, c, h, r }) => {
    if (c) {
      const e = k + pad;
      return {
        box: true, cx: c.x, cy: c.y, cz: c.z, hx: h.x - r, hy: h.y - r, hz: h.z - r, r, k,
        x0: c.x - h.x - e, x1: c.x + h.x + e, y0: c.y - h.y - e, y1: c.y + h.y + e, z0: c.z - h.z - e, z1: c.z + h.z + e,
      };
    }
    const bx = b.x - a.x, by = b.y - a.y, bz = b.z - a.z;
    const l2 = Math.max(bx * bx + by * by + bz * bz, 1e-10);
    const rr = r1 - r2;
    const m = Math.max(r1, r2) + k + pad;
    return {
      ax: a.x, ay: a.y, az: a.z, bx, by, bz, r1, r2, k, l2, rr, a2: l2 - rr * rr, il2: 1 / l2,
      x0: Math.min(a.x, b.x) - m, x1: Math.max(a.x, b.x) + m,
      y0: Math.min(a.y, b.y) - m, y1: Math.max(a.y, b.y) + m,
      z0: Math.min(a.z, b.z) - m, z1: Math.max(a.z, b.z) + m,
    };
  });
}

// jarak bertanda ke gabungan semua bentuk (rumus round cone oleh Inigo Quilez)
function distance(list, x, y, z) {
  let d = 1;
  for (let i = 0; i < list.length; i++) {
    const s = list[i];
    if (x < s.x0 || x > s.x1 || y < s.y0 || y > s.y1 || z < s.z0 || z > s.z1) continue;
    let di;
    if (s.box) {
      const qx = Math.abs(x - s.cx) - s.hx, qy = Math.abs(y - s.cy) - s.hy, qz = Math.abs(z - s.cz) - s.hz;
      di = Math.hypot(Math.max(qx, 0), Math.max(qy, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qy, qz), 0) - s.r;
    } else {
      const px = x - s.ax, py = y - s.ay, pz = z - s.az;
      const q = px * s.bx + py * s.by + pz * s.bz;
      const w = q - s.l2;
      const ux = px * s.l2 - s.bx * q, uy = py * s.l2 - s.by * q, uz = pz * s.l2 - s.bz * q;
      const x2 = ux * ux + uy * uy + uz * uz;
      const y2 = q * q * s.l2, z2 = w * w * s.l2;
      const lim = Math.sign(s.rr) * s.rr * s.rr * x2;
      if (Math.sign(w) * s.a2 * z2 > lim) di = Math.sqrt(x2 + z2) * s.il2 - s.r2;
      else if (Math.sign(q) * s.a2 * y2 < lim) di = Math.sqrt(x2 + y2) * s.il2 - s.r1;
      else di = (Math.sqrt(x2 * s.a2 * s.il2) + q * s.rr) * s.il2 - s.r1;
    }
    const h = Math.max(s.k - Math.abs(d - di), 0) / s.k;
    d = Math.min(d, di) - h * h * s.k * 0.25;
  }
  return d;
}

/**
 * Mesh yang bisa dibentuk ulang tiap frame. cell = ukuran sel. min/max = kotak pembatas: beri ruang untuk
 * semua pose, karena bagian di luar kotak terpotong. uvScale > 0 memberi UV untuk tekstur kain.
 */
export function createSdfMesh(material, { min, max, cell, uvScale = 0 }) {
  const n = [0, 1, 2].map((i) => Math.ceil((max[i] - min[i]) / cell) + 1);
  const [nx, ny, nz] = n;
  const field = new Float32Array(nx * ny * nz);
  const cellVert = new Int32Array(nx * ny * nz);
  const stride = [1, nx, nx * ny];
  const mesh = new THREE.Mesh(new THREE.BufferGeometry(), material);
  mesh.castShadow = true;
  mesh.receiveShadow = true;
  mesh.frustumCulled = false;

  function build(shapes) {
    const list = prepare(shapes, cell * 3);
    for (let k = 0, i = 0; k < nz; k++) {
      for (let j = 0; j < ny; j++) {
        for (let h = 0; h < nx; h++, i++) field[i] = distance(list, min[0] + h * cell, min[1] + j * cell, min[2] + k * cell);
      }
    }

    // satu titik per sel yang dilewati permukaan: rata-rata titik potong di rusuk-rusuknya
    const pos = [];
    cellVert.fill(-1);
    const corner = new Array(8);
    const EDGES = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
    for (let k = 0; k < nz - 1; k++) {
      for (let j = 0; j < ny - 1; j++) {
        for (let h = 0; h < nx - 1; h++) {
          const base = h + nx * (j + ny * k);
          let inside = 0;
          for (let c = 0; c < 8; c++) {
            corner[c] = field[base + (c & 1) + (c & 2 ? nx : 0) + (c & 4 ? nx * ny : 0)];
            if (corner[c] < 0) inside++;
          }
          if (inside === 0 || inside === 8) continue;
          let sx = 0, sy = 0, sz = 0, count = 0;
          for (const [a, b] of EDGES) {
            if (corner[a] < 0 === corner[b] < 0) continue;
            const t = corner[a] / (corner[a] - corner[b]);
            sx += (a & 1) + ((b & 1) - (a & 1)) * t;
            sy += ((a >> 1) & 1) + (((b >> 1) & 1) - ((a >> 1) & 1)) * t;
            sz += ((a >> 2) & 1) + (((b >> 2) & 1) - ((a >> 2) & 1)) * t;
            count++;
          }
          cellVert[base] = pos.length / 3;
          pos.push(min[0] + (h + sx / count) * cell, min[1] + (j + sy / count) * cell, min[2] + (k + sz / count) * cell);
        }
      }
    }

    // sambung 4 titik di sekeliling tiap rusuk grid yang dipotong permukaan
    const index = [];
    const p = [0, 0, 0];
    for (p[2] = 0; p[2] < nz; p[2]++) {
      for (p[1] = 0; p[1] < ny; p[1]++) {
        for (p[0] = 0; p[0] < nx; p[0]++) {
          const i = p[0] + nx * (p[1] + ny * p[2]);
          for (let axis = 0; axis < 3; axis++) {
            const u = (axis + 1) % 3, v = (axis + 2) % 3;
            if (p[axis] >= n[axis] - 1 || p[u] < 1 || p[v] < 1 || p[u] >= n[u] - 1 || p[v] >= n[v] - 1) continue;
            const a = field[i] < 0, b = field[i + stride[axis]] < 0;
            if (a === b) continue;
            const q = [cellVert[i - stride[u] - stride[v]], cellVert[i - stride[v]], cellVert[i], cellVert[i - stride[u]]];
            if (a) index.push(q[0], q[1], q[2], q[0], q[2], q[3]);
            else index.push(q[0], q[2], q[1], q[0], q[3], q[2]);
          }
        }
      }
    }

    // normal halus dari gradien jarak
    const normal = new Float32Array(pos.length);
    const e = cell * 0.6;
    for (let i = 0; i < pos.length; i += 3) {
      const x = pos[i], y = pos[i + 1], z = pos[i + 2];
      const gx = distance(list, x + e, y, z) - distance(list, x - e, y, z);
      const gy = distance(list, x, y + e, z) - distance(list, x, y - e, z);
      const gz = distance(list, x, y, z + e) - distance(list, x, y, z - e);
      const len = Math.hypot(gx, gy, gz) || 1;
      normal.set([gx / len, gy / len, gz / len], i);
    }

    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3));
    geo.setAttribute("normal", new THREE.BufferAttribute(normal, 3));
    if (uvScale) {
      const uv = [];
      for (let i = 0; i < pos.length; i += 3) uv.push((pos[i] + 0.6 * pos[i + 1]) * uvScale, (pos[i + 2] + 0.6 * pos[i + 1]) * uvScale);
      geo.setAttribute("uv", new THREE.Float32BufferAttribute(uv, 2));
    }
    geo.setIndex(index);
    mesh.geometry.dispose();
    mesh.geometry = geo;
  }

  return { mesh, build };
}
